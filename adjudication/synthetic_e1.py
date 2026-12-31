"""Compare synthetic served-energy hindcasts. Never fit or score the real holdout."""

import argparse
import csv
from collections import defaultdict
from datetime import date
from decimal import Decimal
import hashlib
import json
from math import sqrt
from pathlib import Path

import numpy as np


SEAL = date(2023, 12, 1)
SEED = 20261231
REPLICATES = 128
SCENARIOS = ("N0 calendar only", "N1 trend", "N2 richer season", "N3 trend and richer season",
             "A1 temperature", "A2 temperature with ceiling", "A3 temperature cancelled in winter")


def inputs(directory):
    parent = Path(__file__).resolve().parents[1]
    contract = json.loads((parent / "mathematical-research/e1-m0/sources.json").read_text())
    present = defaultdict(set)
    older = defaultdict(set)
    temperature = {}
    for role in ("raw", "weather"):
        spec = contract["files"][role]
        path = directory / spec["name"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == spec["sha256"]
        with path.open(newline="") as source:
            for row in csv.DictReader(source):
                day = date.fromisoformat(row[spec["day"]])
                value = row[spec["value"]]
                if not value:
                    continue
                if role == "weather":
                    temperature[day] = float(value)
                else:
                    # In the sealed period, only multiplicity/presence can cross into the cohort.
                    fingerprint = hashlib.sha256(str(Decimal(value).normalize()).encode()).digest()
                    present[day].add(fingerprint)
                    if day < SEAL:
                        older[day].add(Decimal(value))
    days = sorted(day for day in present.keys() & temperature.keys() if len(present[day]) == 1)
    past = [float(next(iter(older[day]))) for day in days if day < SEAL]
    return days, np.array([temperature[day] for day in days]), np.array(past)


def make_design(days):
    days64 = np.asarray(days, dtype="datetime64[D]")
    elapsed = (days64 - np.datetime64("2013-01-01")).astype(int) / 365.25
    year = days64.astype("datetime64[Y]")
    cycle = 2 * np.pi * (days64 - year).astype(int) / ((year + 1).astype("datetime64[D]") - year).astype(int)
    weekday = np.eye(7)[[day.weekday() for day in days], :6]
    harmonic = np.column_stack([f(k * cycle) for k in (1, 2, 3) for f in (np.sin, np.cos)])
    common = np.column_stack([np.ones(len(days)), weekday])
    return np.column_stack([common, harmonic[:, :2]]), np.column_stack([common, elapsed, harmonic])


def synthetic_targets(days, temperature, past, enriched, rng):
    training = np.array([day < SEAL for day in days])
    assert training.sum() == len(past)
    history = enriched[training]
    coef = np.linalg.lstsq(history, past, rcond=None)[0]
    residuals = past - history @ coef
    residuals = np.clip(residuals, *np.quantile(residuals, [.005, .995]))
    phi = float(np.corrcoef(residuals[1:], residuals[:-1])[0, 1])
    scale = float(residuals.std())
    winter = np.array([day.month in (12, 1, 2) for day in days])
    month_year = np.array([day.year if day.month == 12 else day.year - 1 for day in days])
    calendar = enriched[:, :7] @ coef[:7] + enriched[:, 8:10] @ coef[8:10]
    growth = enriched[:, 7] * coef[7]
    richer = enriched[:, 10:] @ coef[10:]
    climate = enriched[:, [0, *range(8, 14)]]
    anomaly = temperature - climate @ np.linalg.lstsq(climate[training], temperature[training], rcond=None)[0]
    noise = rng.normal(0, scale * sqrt(1 - phi**2), (len(days), REPLICATES))
    noise[0] = rng.normal(0, scale, REPLICATES)
    for i in range(1, len(days)):
        noise[i] += phi * noise[i - 1]
    no_effect = (calendar + growth + richer)[:, None] + noise
    effect = no_effect - .3 * anomaly[:, None]
    ceiling = effect.copy()
    for year in np.unique(month_year[winter]):
        included = (month_year == year) & winter
        ceiling[included] = np.minimum(effect[included], np.quantile(effect[included], .6, axis=0))
    cases = [calendar[:, None] + noise, (calendar + growth)[:, None] + noise,
             (calendar + richer)[:, None] + noise, no_effect, effect, ceiling,
             effect + .3 * (anomaly * winter)[:, None]]
    return np.hstack(cases), {"adjacent_row_ar1": phi, "noise_sd": scale, "trend_GWh_per_year": float(coef[7])}


def errors(design, temperature, target, candidates, train, test):
    """Partial out the calendar columns for every candidate. Equivalent to augmented OLS."""
    x, z = design[train], design[test]
    y, actual = target[train], target[test]
    assert np.linalg.matrix_rank(x) == x.shape[1]
    inv = np.linalg.pinv(x)
    forecast = z @ (inv @ y)
    baseline = np.abs(actual - np.maximum(forecast, 0)).mean(axis=0)
    residual = y - x @ (inv @ y)
    train_temp, test_temp = temperature[train], temperature[test]
    loss = np.full((len(candidates), target.shape[1]), np.inf)
    for first in range(0, len(candidates), 24):
        cutoffs = candidates[first:first + 24]
        hinge = np.maximum(cutoffs - train_temp[:, None], 0)
        slope = inv @ hinge
        offset = hinge - x @ slope
        support = (cutoffs > train_temp.min()) & (cutoffs < train_temp.max())
        rank_ok = np.linalg.norm(offset, axis=0) > max(x.shape) * np.finfo(float).eps * (
            np.linalg.norm(x, ord=2) + np.linalg.norm(hinge, axis=0))
        good = support & rank_ok
        if good.any():
            increment = (offset[:, good].T @ residual) / np.sum(offset[:, good]**2, axis=0)[:, None]
            extra = np.maximum(cutoffs[good] - test_temp[:, None], 0) - z @ slope[:, good]
            predicted = forecast[None, :, :] + extra.T[:, :, None] * increment[:, None, :]
            loss[first + np.flatnonzero(good)] = np.abs(actual - np.maximum(predicted, 0)).mean(axis=1)
    return loss, baseline


def fold_losses(days, temperature, design, target):
    observed = np.asarray(days, dtype="datetime64[D]")
    start_dates = [np.datetime64(f"{y}-12-01") for y in range(2013, 2024)]
    # Candidate temperatures come from the earliest training window, before every inner holdout.
    candidates = np.unique(temperature[observed < start_dates[0]])
    assert np.all(np.diff(candidates) > 0)
    fold_errors = []
    for start in start_dates:
        end = np.datetime64(f"{str(start)[:4]}-12", "M") + np.timedelta64(3, "M")
        test = (observed >= start) & (observed < end)
        assert len(set(observed[test].astype("datetime64[M]"))) == 3
        fold_errors.append(errors(design, temperature, target, candidates, observed < start, test))
    deltas, base, counts = [], [], []
    objective = np.zeros_like(fold_errors[0][0])
    for fold, (augmented, baseline) in enumerate(fold_errors):
        if fold:
            criterion = np.where(np.isfinite(augmented), objective, np.inf)
            counts.append(int(np.isfinite(criterion[:, 0]).sum()))
            assert counts[-1]
            chosen = criterion.argmin(axis=0)
            deltas.append(augmented[chosen, np.arange(target.shape[1])] - baseline)
            base.append(baseline)
        objective += augmented
    return np.array(deltas), np.array(base), counts


def interval(count, n):
    p = count / n
    z = 1.95996398454
    center = (p + z*z / (2*n)) / (1 + z*z/n)
    radius = z * sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n)
    return [round(max(0, center - radius), 4), round(min(1, center + radius), 4)]


def summarize(delta, baseline):
    rows = {}
    for j, scenario in enumerate(SCENARIOS):
        s = slice(j*REPLICATES, (j+1)*REPLICATES)
        d, m = delta[:, s], baseline[:, s]
        relative = d.mean(0) / m.mean(0)
        directional = (d[-1] < 0) & (relative < 0)
        strict = (d[-1] < 0) & (relative < -.02) & ((d < 0).sum(0) >= 7)
        rows[scenario] = {
            "directional_passes": int(directional.sum()),
            "directional_pass_rate_95pct_wilson": interval(int(directional.sum()), REPLICATES),
            "claude_strict_sensitivity_passes": int(strict.sum()),
            "mean_change_GWh": round(float(d.mean()), 4),
            "mean_change_by_winter_GWh": [round(float(value), 4) for value in d.mean(1)],
            "mean_change_percent": round(float(100 * relative.mean()), 3),
        }
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    args = parser.parse_args()
    days, temperature, past = inputs(args.data)
    calendar, enriched = make_design(days)
    target, calibration = synthetic_targets(days, temperature, past, enriched, np.random.default_rng(SEED))
    report = {"replicates_per_case": REPLICATES, "seed": SEED, "cohort_days": len(days),
              "reserved_observed_final_winter_fitted_or_scored": False, "calibration": calibration,
              "outer_winter_start_year": list(range(2014, 2024)), "sign": "weather minus baseline",
              "scope": "synthetic directional rule on the provisional nominal cohort, without date-policy sensitivity"}
    for name, design in (("calendar", calendar), ("trend_plus_three_harmonics", enriched)):
        delta, baseline, candidates = fold_losses(days, temperature, design, target)
        report[name] = {"admissible_candidate_counts": candidates, "scenarios": summarize(delta, baseline)}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

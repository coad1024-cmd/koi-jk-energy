"""Deterministic counterexamples using V4's illustrative thermal fixture."""

import json
import math

import numpy as np


def simulate(starts, shares, base, pickup, decay, pre_oil, pre_winding, step):
    t = np.linspace(0, 24, int(24 / step) + 1)
    elapsed = t[:, None] - starts
    current = (np.where(elapsed >= 0, 1 + pickup * np.exp(-elapsed.clip(min=0) / decay), 0)
               @ shares) * base(t)
    e = elapsed[:, 0] >= 0
    oil = -5 + pre_oil
    winding = pre_winding
    peak = oil + winding
    equivalent_hours = 0
    for k, energized in zip(current[:-1], e[:-1]):
        target_oil = -5 + energized * 45 * ((1 + 5 * k*k) / 6) ** .8
        target_winding = 25 * k ** 1.6
        oil = target_oil + (oil - target_oil) * math.exp(-step / 3)
        winding = target_winding + (winding - target_winding) * math.exp(-step * 6)
        hot = oil + winding
        peak = max(peak, hot)
        equivalent_hours += step * math.exp(15000 / 383 - 15000 / (hot + 273))
    return dict(peak_current_relative_to_rated=round(float(max(current)), 6),
                satisfies_hypothetical_current_ceiling_at_rating=bool(np.all(current <= 1)),
                peak_hotspot_C=round(peak, 6),
                equivalent_ageing_hours=round(equivalent_hours, 6),
                block_delay_hours=float(sum(starts)))


def check(step):
    simultaneous = np.zeros(4)
    staggered = np.arange(4, dtype=float)
    # Common temperature rises after cooling, using V4's thermal constants and a one-hour outage.
    pre = (45 * math.exp(-1/3), 25 * math.exp(-6))
    constant = lambda t: np.ones_like(t)
    rising = lambda t: 1 + .15 * np.minimum(t, 3)
    outage_link = lambda starts: 2 * (1 - np.exp(-(1 + starts) / 6))
    settings = [
        ("no pickup", constant, lambda starts: np.zeros(4), .5),
        ("fixed pickup", constant, lambda starts: np.full(4, .5), .5),
        ("outage-dependent pickup", constant, outage_link, 6),
        ("rising base", rising, lambda starts: np.full(4, .3), .5),
    ]
    results = {name: {
        label: simulate(starts, np.full(4, .25), base, amplitude(starts), decay, *pre, step)
        for label, starts in (("simultaneous", simultaneous), ("staged", staggered))
    } for name, base, amplitude, decay in settings}
    # Unequal shares sum to the same rated base. Repeat with a common warm initial state.
    shares = np.arange(1, 5, dtype=float)
    shares /= shares.sum()
    for label, initial in (("cooled", pre), ("warm", (45., 25.))):
        results[f"unequal blocks, {label} transformer"] = {
            policy: simulate(starts, shares, constant, outage_link(starts), 6, *initial, step)
            for policy, starts in (("simultaneous", simultaneous), ("staged", staggered))
        }
    results["zero spacing control"] = simulate(
        0 * staggered, np.full(4, .25), constant, np.full(4, .5), .5, *pre, step
    )
    return results


if __name__ == "__main__":
    results = {str(minutes): check(minutes / 60) for minutes in (1, .5, .25)}
    fine = results["0.25"]
    assert fine["zero spacing control"] == fine["fixed pickup"]["simultaneous"]
    assert fine["no pickup"]["staged"]["peak_current_relative_to_rated"] == 1
    assert fine["fixed pickup"]["simultaneous"]["peak_current_relative_to_rated"] > fine["fixed pickup"]["staged"]["peak_current_relative_to_rated"]
    for name in ("outage-dependent pickup", "rising base"):
        assert fine[name]["staged"]["peak_current_relative_to_rated"] > fine[name]["simultaneous"]["peak_current_relative_to_rated"]
    print(json.dumps({"thermal_parameter_source": "Claude V4 / AGY illustrative fixture",
                      "steps_minutes": results}, indent=2))

"""Predict the box in designs/2-box.md with a CO2 sensor added, as in designs/3-box-with-co2.md. Writes results/box_co2.csv in about 15 seconds.

Each CO2 budget is (build sd, session sd) in vol%. Fat share uses RER 0.7 for all fat and 1.0 for all carbohydrate.
"""
from copy import deepcopy
from dataclasses import replace

import numpy as np

from budget import BOX
from run import WIN, save
from vo2sim import designs as D
from vo2sim.breathing import protocol
from vo2sim.instrument import NOMINAL, Rig, draw

two_gas = lambda name, sd, tau: replace(BOX, name=name, co2=True, co2_tau=tau, errors={**BOX.errors, "co2_bias": (sd, sd)})
BUILDS = [
    BOX,
    two_gas("Thermal CO2 (STC31-C), maker's breath accuracy", D.TC_CO2["co2_bias"][0], 1.5),   # D: 0.42 vol% at 2 sd
    two_gas("Infrared CO2 (ExplorIR), as delivered", 0.08, 3.5),                               # D: 70 ppm + 5% of 4.2% = 0.22 vol%, read as 2 sd
    two_gas("Either CO2 sensor, checked against known mixtures", D.NDIR_CO2["co2_bias"][0], 3.5),   # J
]


def trials(design, br, same_build=False, n=600, seed=7):
    """VO2 and RER errors, shape (trial, window). RER is NaN for an oxygen-only design."""
    rng, rig = np.random.default_rng(seed), Rig(design, br)
    build = {k: 0.0 for k in NOMINAL} if same_build else None
    vo2, rer = [], []
    for _ in range(n):
        e, _ = draw(design, rng, build)
        same = deepcopy(rng)        # both calls must see the same oxygen noise
        m = rig.measure(e, rng, WIN)
        r = rig.measure(e, same, WIN, rer=True) if design.co2 else dict.fromkeys(WIN, np.nan)
        true = {w: br.truth(w) for w in WIN}
        vo2.append([100 * (m[w] / true[w][0] - 1) for w in WIN])
        rer.append([r[w] - true[w][1] / true[w][0] for w in WIN])
    return np.array(vo2), np.array(rer)


if __name__ == "__main__":
    br, rows = protocol(), []
    rms = lambda x: float(np.sqrt((x ** 2).mean()))
    for d in BUILDS:
        (v, r), (vs, rs) = trials(d, br), trials(d, br, same_build=True)
        for i, w in enumerate(WIN):
            o2, co2 = br.truth(w)
            rows.append({"design": d.name, "window": w, "vo2_rmse_pct": rms(v[:, i]), "vo2_session_sd_pct": float(vs[:, i].std()),
                         "true_rer": float(co2 / o2), "rer_rmse": rms(r[:, i]), "rer_session_sd": float(rs[:, i].std()),
                         "fat_share_rmse_points": rms(r[:, i]) / 0.3 * 100})
    save("box_co2", rows)

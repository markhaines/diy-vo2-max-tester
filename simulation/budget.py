"""Predict the £200 build in designs/2-box.md and the options it rejected. Writes results/budget_build.csv in about a minute.

Design A with looser budgets, because a bucket replaces the 3 L syringe and cheaper climate sensors are used. All judgement.
"""
from dataclasses import replace

import numpy as np

from run import WIN, monte_carlo, save
from vo2sim import designs as D
from vo2sim.breathing import protocol

LOOSE = dict(flow_gain=(0.02, 0.01), leak=(0.0, 0.015), o2_span=(0.10, 0.04), o2_drift=(0.0, 0.05),
             rh_cell=(0.02, 0.02), t_cell=(0.5, 0.3), t_meter=(0.5, 0.7))
pick = lambda *k: {x: LOOSE[x] for x in k}
BOX = replace(D.A, name="Adopted: 3.7 L box, AO2, humidity corrected", chamber_l=3.7, errors={**D.A.errors, **LOOSE})
MASK = replace(D.COMPACT, name="On the mask, SEN0322, humidity corrected", errors={**D.COMPACT.errors, **pick("flow_gain", "leak")})
BUILDS = [
    BOX,
    replace(BOX, name="Adopted, same fixed power each time", errors={**BOX.errors, "rer": (0.083, 0.03)}),
    replace(BOX, name="Same box, no humidity correction", water_corrected=False),
    replace(BOX, name="Same box, SEN0322", o2_tau=D.COMPACT.o2_tau, o2_step=D.COMPACT.o2_step, errors={**BOX.errors, **D.SEN0322}),
    MASK,
    replace(MASK, name="On the mask, SEN0322, no correction, gas at 33 degC", water_corrected=False, t_cell=33),
    replace(D.MASK_CELL, name="On the mask, AO2, humidity corrected",
            errors={**D.MASK_CELL.errors, **pick("flow_gain", "leak", "o2_drift", "rh_cell")}),
]

if __name__ == "__main__":
    br, rows = protocol(), []
    for d in BUILDS:
        ab, rep = monte_carlo(d, br, 600), monte_carlo(d, br, 600, same_build=True)
        for i, w in enumerate(WIN):
            sd = float(rep[:, i].std())
            rows.append({"design": d.name, "window": w, "bias_pct": float(ab[:, i].mean()), "rmse_pct": float(np.sqrt((ab[:, i] ** 2).mean())),
                         "session_sd_pct": sd, "mdc95_with_3pct_biology": float(1.96 * np.sqrt(2 * (sd ** 2 + 9)))})
    save("budget_build", rows)

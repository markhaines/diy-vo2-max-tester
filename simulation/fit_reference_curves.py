"""Download two PhysioNet exercise datasets, verify them, and fit summary curves.

Outputs data/reference_curves.json. The raw files stay out of git: the Malaga set is CC BY-NC-SA 4.0.
  Malaga treadmill tests, n=992:  https://doi.org/10.13026/7ezk-j442
  ACTES cycling ramps, n=18:      https://doi.org/10.13026/2qs3-kh43
"""
import hashlib
import json
import pathlib
import urllib.request

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).parent
RAW = HERE / "data" / "raw"
FILES = {
    "malaga.csv": ("https://physionet.org/files/treadmill-exercise-cardioresp/1.0.1/test_measure.csv",
                   "3b5ed5586dc7412ccdfb26f804e29c06482a2a1df2060399c2731ebc68d4613d"),
    "actes.csv": ("https://physionet.org/files/actes-cycloergometer-exercise/1.0.0/test_measure.csv",
                  "14a9df027caf00ee1dc39f1493e708c27a7da88794ff69a59442326ef7aa0516"),
}


def fetch(name):
    url, sha = FILES[name]
    path = RAW / name
    if not path.exists():
        RAW.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(url, path)
    got = hashlib.sha256(path.read_bytes()).hexdigest()
    if got != sha:
        raise SystemExit(f"{name}: checksum {got} does not match {sha}")
    return path


def malaga():
    df = pd.read_csv(fetch("malaga.csv")).dropna(subset=["VO2", "VCO2", "RR", "VE"])
    df = df[(df.VO2 > 150) & (df.VCO2 > 100) & (df.VE > 3) & (df.RR.between(4, 90))]
    rows, scatter, peaks = [], [], []
    for _, g in df.groupby("ID_test"):
        g = g.sort_values("time")
        if len(g) < 100:
            continue
        s = g.rolling(15, on="time", center=True, min_periods=8)[["VO2", "VCO2", "VE", "RR"]].mean()
        peak = s.VO2.max()
        if not 2000 < peak < 6000:
            continue
        up = s.loc[: s.VO2.idxmax()]          # exclude recovery: RER and VE/VO2 are uncoupled there
        raw = g.loc[up.index]
        frac = up.VO2 / peak
        vt = raw.VE / raw.RR
        vt_s = vt.rolling(15, center=True, min_periods=8).mean()
        rr_s = raw.RR.rolling(15, center=True, min_periods=8).mean()
        rows.append(pd.DataFrame({"f": frac, "eq": 1000 * up.VE / up.VO2, "rer": up.VCO2 / up.VO2,
                                  "rr": up.RR, "ve": up.VE}))
        hard = frac > 0.6
        near = frac > 0.95
        peaks.append((g.ID.iloc[0], float(up.VCO2[near].sum() / up.VO2[near].sum())))
        scatter.append((np.nanstd((vt / vt_s)[hard]), np.nanstd((raw.RR / rr_s)[hard]), peak, s.VE.max()))
    d = pd.concat(rows)
    edges = np.array([0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95, 1.001])
    d["bin"] = pd.cut(d.f, edges, labels=False)
    q = d.groupby("bin")[["eq", "rer", "rr"]].quantile([0.1, 0.5, 0.9]).unstack()
    sc = np.array(scatter)
    pk = pd.DataFrame(peaks, columns=["ID", "rer"])
    rep = pk.groupby("ID").rer.agg(["var", "count"])
    rep = rep[rep["count"] > 1]
    within = float(np.sqrt((rep["var"] * (rep["count"] - 1)).sum() / (rep["count"] - 1).sum()))
    return {
        "n_tests": len(rows),
        "fraction_vo2peak": [round(float(x), 3) for x in (edges[:-1] + edges[1:]) / 2],
        **{f"{c}_{n}": [round(float(x), 3) for x in q[(c, p)]]
           for c in ("eq", "rer", "rr") for p, n in ((0.1, "p10"), (0.5, "p50"), (0.9, "p90"))},
        "rer_near_peak_sd_all_tests": round(float(pk.rer.std()), 3),
        "rer_near_peak_mean": round(float(pk.rer.mean()), 3),
        "rer_near_peak_sd_within_person": round(within, 3),
        "n_people_with_repeat_tests": len(rep),
        "vt_breath_cv_median": round(float(np.median(sc[:, 0])), 4),
        "rr_breath_cv_median": round(float(np.median(sc[:, 1])), 4),
        "vo2peak_l_min_median": round(float(np.median(sc[:, 2])) / 1000, 3),
        "ve_peak_l_min_p10_p50_p90": [round(float(x), 1) for x in np.percentile(sc[:, 3], [10, 50, 90])],
    }


def actes():
    """VO2-power slope on a bike. The published file has no ventilation channel."""
    df = pd.read_csv(fetch("actes.csv"))
    slopes = []
    for _, g in df.groupby("ID"):
        top = g.power.max()
        r = g[(g.power > 60) & (g.power < 0.85 * top) & (g.time < g.loc[g.power.idxmax(), "time"])]
        if len(r) > 100:
            slopes.append(np.polyfit(r.power, r.VO2 * 1000, 1)[0])
    return {"n_tests": len(slopes), "vo2_power_slope_ml_min_w_median": round(float(np.median(slopes)), 2),
            "vo2_power_slope_p10_p90": [round(float(x), 2) for x in np.percentile(slopes, [10, 90])]}


if __name__ == "__main__":
    out = {"malaga_treadmill": malaga(), "actes_cycling": actes()}
    (HERE / "data" / "reference_curves.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))

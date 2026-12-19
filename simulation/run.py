"""Run every experiment and write results/*.csv, results/summary.json and results/*.png. Takes about three minutes."""
import csv
import json
import pathlib
from dataclasses import replace

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from vo2sim import designs as D
from vo2sim import physics as ph
from vo2sim.breathing import P_AMB, from_breaths, protocol
from vo2sim.instrument import NOMINAL, Rig, draw, zanppa_stock

OUT = pathlib.Path(__file__).parent / "results"
RAW = pathlib.Path(__file__).parent / "data" / "raw" / "malaga.csv"
WIN = ["steady_40", "steady_55", "steady_70", "peak_60"]
N = 1000
MASS = 80.0     # kg, a round number for unit conversion


def save(name, rows):
    with open(OUT / f"{name}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys())
        w.writeheader()
        w.writerows([{k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()} for r in rows])
    return rows


def pct(m, br, w):
    return 100 * (m[w] / br.truth(w)[0] - 1)


def zero(design):
    return {k: 0.0 for k in NOMINAL}


def monte_carlo(design, br, n=N, seed=7, same_build=False):
    rng = np.random.default_rng(seed)
    rig = Rig(design, br)
    build = {k: 0.0 for k in NOMINAL} if same_build else None
    out = []
    for _ in range(n):
        e, _ = draw(design, rng, build)
        m = rig.measure(e, rng, WIN)
        out.append([pct(m, br, w) for w in WIN])
    return np.array(out, float)


def architectures(br):
    rows, dist = [], {}
    for d in D.ALL:
        ab, rep = monte_carlo(d, br), monte_carlo(d, br, same_build=True)
        dist[d.name] = ab[:, 3]
        for i, w in enumerate(WIN):
            t = br.truth(w)[0]
            lo, hi = np.percentile(ab[:, i], [2.5, 97.5])
            te = float(rep[:, i].std())
            rows.append({"design": d.name, "window": w, "true_l_min": float(t), "bias_pct": float(ab[:, i].mean()), "sd_pct": float(ab[:, i].std()),
                         "abs_p2.5_pct": float(lo), "abs_p97.5_pct": float(hi),
                         "rmse_pct": float(np.sqrt((ab[:, i] ** 2).mean())),
                         "rmse_l_min": float(np.sqrt((ab[:, i] ** 2).mean()) * t / 100),
                         "rmse_ml_kg_min_at_80kg": float(np.sqrt((ab[:, i] ** 2).mean()) * t * 10 / MASS),
                         "session_sd_pct": te, "instrument_mdc95_pct": 1.96 * 2 ** 0.5 * te})
    save("architectures", rows)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.boxplot(dist.values(), orientation="horizontal", whis=(2.5, 97.5), showfliers=False,
               tick_labels=list(dist), medianprops={"color": "black"})
    ax.axvline(0, color="0.6", lw=0.8)
    ax.invert_yaxis()
    ax.set_xlabel("VO2 error at peak, % (whiskers: central 95%)")
    fig.tight_layout()
    fig.savefig(OUT / "architectures.png", dpi=150)
    return rows


def tracking(arch):
    """Smallest change one person can detect once day-to-day biology is added to the instrument's session error."""
    rows = []
    for a in arch:
        if a["window"] != "peak_60":
            continue
        for bio in (1.5, 3.0, 5.0):     # % CV, see docs/review/07-validation-and-safety.md
            total = float(np.hypot(a["session_sd_pct"], bio))
            rows.append({"design": a["design"], "biology_cv_pct": bio, "instrument_session_sd_pct": a["session_sd_pct"],
                         "total_sd_pct": total, **{f"mdc95_pct_{k}_tests_each_side": 1.96 * 2 ** 0.5 * total / k ** 0.5 for k in (1, 3)}})
    return save("tracking", rows)


def sensitivity(br):
    """One error source at a time, at peak."""
    rows = []
    for d in D.ALL:
        for k, s in d.errors.items():
            only = replace(d, errors={k: s})
            one, rep = monte_carlo(only, br, 250), monte_carlo(only, br, 250, same_build=True)
            rows.append({"design": d.name, "error": k, "build_sd": float(s[0]), "session_sd": float(s[1]),
                         "vo2_sd_pct_absolute": float(one[:, 3].std()), "vo2_sd_pct_session": float(rep[:, 3].std())})
    return save("sensitivity", rows)


def stock(br):
    rows = []
    sets = {"as published": (), "fix density": ("density",), "fix syringe step": ("stpd_cal",),
            "fix water vapour": ("water",), "volume-weight breaths": ("weighting",),
            "fix all four": ("density", "stpd_cal", "water", "weighting"),
            "fix all four, instant oxygen cell": ("density", "stpd_cal", "water", "weighting")}
    for cal in (False, True):
        for name, fx in sets.items():
            for tc in (22.0, 28.0, 34.0):
                e, v = zanppa_stock(br, t_cell=tc, syringe_calibrated=cal, fixes=fx, o2_tau=0.01 if "instant" in name else 6.5)
                r = {"syringe_menu_used": cal, "variant": name, "gas_temp_at_cell_c": tc}
                for w in WIN:
                    a, b = br.windows[w]
                    r[f"{w}_err_pct"] = float(100 * (v[(e > a + 14) & (e <= b + 1)].mean() / br.truth(w)[0] - 1))
                r["displayed_vo2max_err_pct"] = float(100 * (v.max() / br.truth("peak_30")[0] - 1))
                rows.append(r)
    return save("zanppa_stock", rows)


def sweeps(br):
    rng, rows = np.random.default_rng(0), []

    def add(sweep, x, d, e=None, z=""):
        m = Rig(d, br).measure({**zero(d), **(e or {})}, rng)
        rows.append({"sweep": sweep, "x": float(x), "series": str(z), **{w: float(pct(m, br, w)) for w in WIN + ["ramp_mid", "peak_30"]}})

    a = D.A
    for v in (1, 2, 4, 6, 8, 10, 15, 25):
        for tau in (0.0, 2.0, 6.5, 13.0):
            for corr in (True, False):
                add("chamber_litres", v, replace(a, chamber_l=v, o2_tau=tau, endpoint_corrected=corr), z=f"tau={tau}s,corrected={corr}")
    for ms in (-300, -200, -100, -50, -20, 20, 50, 100, 200, 300):
        add("sync_ms", ms, D.BXB, {"sync": ms / 1000})
    for tau in (0.0, 0.1, 0.25, 0.5, 1.0, 3.0, 6.5):
        add("compact_cell_tau_s", tau, replace(D.COMPACT, o2_tau=tau), z="time average")
        add("compact_cell_tau_s", tau, replace(D.BXB, o2_tau=tau, co2_tau=tau), z="breath-by-breath")
    for db in (0.0, 0.5, 1.0, 2.0, 5.0):
        add("deadband_pa", db, replace(a, deadband=db))
    for hz in (5, 10, 20, 50, 100):     # integrate every k-th flow sample
        k = round(100 / hz)
        err = []
        for w in ("rest", "peak_60"):
            i, j = (np.searchsorted(br.t, x) for x in br.windows[w])
            s = br.n_exp[i:j]
            err += [100 * (s[o::k].mean() / s.mean() - 1) for o in range(k)]
        rows.append({"sweep": "flow_sample_hz", "x": float(hz), "series": "worst phase, volume error",
                     **{w: float(np.abs(err).max()) for w in WIN + ["ramp_mid", "peak_30"]}})
    for lk in (0.01, 0.02, 0.05, 0.10):
        add("leak_fraction", lk, a, {"leak": lk})
    for dt in (-10, -5, 5, 10):
        add("meter_temperature_error_c", dt, a, {"t_meter": dt}, "expired side")
        add("meter_temperature_error_c", dt, D.B, {"t_meter": dt}, "inspired side")
    for dr in (-0.2, -0.1, 0.1, 0.2):
        add("assumed_rer_error", dr, a, {"rer": dr})
    for held in ("end-tidal", "mean"):      # unmeasured: which gas sits in a mask tube while the rider inhales
        b2 = protocol(tube_holds=held)
        for d in (D.COMPACT, D.MASK_CELL, D.A):
            m = Rig(d, b2).measure(zero(d), rng)
            rows.append({"sweep": "gas_held_in_mask_tube", "x": 0.0, "series": f"{held}, {d.name}",
                         **{w: float(pct(m, b2, w)) for w in WIN + ["ramp_mid", "peak_30"]}})
    for r in (0.85, 1.0):
        m = {w: Rig(D.B_O2, br).measure({**zero(a), "rer": r - br.truth(w)[1] / br.truth(w)[0]}, rng, [w])[w] for w in WIN + ["ramp_mid", "peak_30"]}
        rows.append({"sweep": "one_fixed_rer", "x": r, "series": D.B_O2.name, **{w: float(pct(m, br, w)) for w in m}})
    for fall in (0.02, 0.05, 0.1, 0.2):
        add("room_o2_fall_uncorrected_volpct", fall, D.B_O2, {"fio2": fall}, "O2 only")
        add("room_o2_fall_uncorrected_volpct", fall, D.B, {"fio2": fall}, "two gases")
    vo2 = np.diff(br.vo2_cum[::100]) * 60
    for room in (15, 30, 50):
        for ach in (0, 1, 5):
            fall = ph.room_o2_fall(vo2, 1.0, room, ach)
            rows.append({"sweep": "predicted_room_o2_fall_volpct", "x": float(room), "series": f"{ach} air changes/h",
                         **{w: float(fall[int(br.windows[w][1]) - 1]) for w in WIN + ["ramp_mid", "peak_30"]}})
    for x in (-0.2, -0.1, 0.1, 0.2):
        add("o2_error_volpct", x, a, {"o2_span": x}, "O2 only")
        add("o2_error_volpct", x, D.C, {"o2_span": x}, "two gases")
        add("co2_error_volpct", 3 * x, D.C, {"co2_bias": 3 * x}, "two gases")
    save("sweeps", rows)
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.6))
    for tau in (2.0, 6.5, 13.0):
        s = [r for r in rows if r["sweep"] == "chamber_litres" and r["series"] == f"tau={tau}s,corrected=True"]
        ax[0].plot([r["x"] for r in s], [r["peak_60"] for r in s], marker="o", ms=3, label=f"cell time constant {tau:g} s")
    ax[0].set(xlabel="Mixing chamber, litres", ylabel="Peak VO2 bias, %", title="Slow cell in a chamber")
    ax[0].legend(fontsize=8)
    s = [r for r in rows if r["sweep"] == "sync_ms"]
    ax[1].plot([r["x"] for r in s], [r["peak_60"] for r in s], marker="o", ms=3, label="peak")
    ax[1].plot([r["x"] for r in s], [r["steady_40"] for r in s], marker="o", ms=3, label="40% steady")
    ax[1].set(xlabel="Gas signal late by, ms", title="Breath-by-breath timing error")
    ax[1].legend(fontsize=8)
    for x in ax:
        x.axhline(0, color="0.6", lw=0.8)
    fig.tight_layout()
    fig.savefig(OUT / "sweeps.png", dpi=150)
    return rows


def upgrades(br):
    """Change one thing on design A. Costs are the marginal figures used in docs/review/09-decision.md."""
    base = D.A
    cases = [(c, name, d) for name, c, d in D.UPGRADES(base)]
    b_abs = monte_carlo(base, br)[:, 3]
    b_rep = monte_carlo(base, br, same_build=True)[:, 3]
    rmse = lambda x: float(np.sqrt((x ** 2).mean()))
    rows = [{"change": "design A as drawn", "cost_gbp": 0.0, "peak_rmse_pct": rmse(b_abs), "peak_session_sd_pct": float(b_rep.std()),
             "rmse_points_gained_per_100gbp": ""}]
    for cost, name, d in cases:
        x, r = monte_carlo(d, br)[:, 3], monte_carlo(d, br, same_build=True)[:, 3]
        rows.append({"change": name, "cost_gbp": float(cost), "peak_rmse_pct": rmse(x), "peak_session_sd_pct": float(r.std()),
                     "rmse_points_gained_per_100gbp": (rmse(b_abs) - rmse(x)) / cost * 100 if cost > 0 else ""})
    return save("upgrades", rows)


def replay(n_tests=60):
    """Real breath series (Malaga) through error-free instruments: sampling and arithmetic bias only."""
    if not RAW.exists():
        print("replay skipped, run fit_reference_curves.py first")
        return None
    import pandas as pd
    df = pd.read_csv(RAW).dropna()
    rows = []
    for tid, g in df.groupby("ID_test"):
        g = g.sort_values("time")
        g = g[(g.RR > 8) & (g.VE > 5) & (g.VO2 > 150)]
        if len(g) < 250 or len(rows) >= n_tests:
            continue
        dur = 60 / g.RR.to_numpy()
        start = np.r_[0, np.cumsum(dur)[:-1]]
        s = g.VO2.rolling(30, center=True).mean()
        k = int(np.nanargmax(s))
        end = start[min(k + 15, len(start) - 1)]
        if not 2000 < s.max() < 6000 or end < 420:
            continue
        br = from_breaths(start, dur, (g.VE / g.RR).to_numpy(), (g.VO2 / g.RR).to_numpy() / 1000, (g.VCO2 / g.RR).to_numpy() / 1000,
                          {"mid": (end - 300, end - 180), "peak_60": (end - 60, end)})
        rng = np.random.default_rng(0)
        r = {"test": len(rows) + 1, "vo2_peak60_l_min": float(br.truth("peak_60")[0]), "rer_peak60": float(np.divide(*br.truth("peak_60")[::-1]))}
        for d in (D.COMPACT, D.A, D.C, D.BXB):
            m = Rig(d, br).measure(zero(d), rng)
            r[f"{d.name.split(',')[0]} peak_err_pct"] = float(pct(m, br, "peak_60"))
        r["equal-volume shortcut peak_err_pct"] = 100 * float((1 - ph.FIO2 * (1 - r["rer_peak60"])) - 1)
        for fx, nm in (((), "stock"), (("weighting",), "stock volume-weighted")):
            e, v = zanppa_stock(br, fixes=fx)
            a, b = br.windows["peak_60"]
            r[f"{nm} peak_err_pct"] = float(100 * (v[(e > a + 14) & (e <= b + 1)].mean() / br.truth("peak_60")[0] - 1))
        rows.append(r)
    return save("replay_real_breaths", rows)


def peak_window():
    """Real breaths (Malaga): how much does a shorter averaging window raise the reported maximum?"""
    if not RAW.exists():
        return None
    import pandas as pd
    df = pd.read_csv(RAW).dropna()
    out = []
    for _, g in df.groupby("ID_test"):
        g = g[(g.RR > 8) & (g.VO2 > 150)].sort_values("time")
        if len(g) < 250:
            continue
        dur = (60 / g.RR).to_numpy()
        t, v = np.r_[0, np.cumsum(dur)], np.r_[0, np.cumsum(g.VO2.to_numpy() * dur)]
        grid = np.arange(0, t[-1], 1.0)
        c = np.interp(grid, t, v)
        out.append([((c[w:] - c[:-w]) / w).max() for w in (10, 15, 30, 60)])
    o = np.array(out)
    rel = 100 * (o / o[:, 3:] - 1)
    return save("peak_window", [{"window_s": w, "n_tests": len(o), "median_excess_over_60s_pct": float(np.median(rel[:, i])),
                                 "p90_excess_pct": float(np.percentile(rel[:, i], 90))} for i, w in enumerate((10, 15, 30, 60))])


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    br = protocol()
    res = {"architectures": architectures(br), "stock": stock(br), "sensitivity": sensitivity(br), "sweeps": sweeps(br),
           "upgrades": upgrades(br), "replay": replay(), "peak_window": peak_window()}
    tracking(res["architectures"])
    q = br.n_exp / ph.stpd_factor(34, P_AMB) * 60
    res["protocol"] = {"peak_expired_flow_l_min": float(q.max()), **{w: [float(x) for x in br.truth(w)] for w in br.windows}}
    (OUT / "summary.json").write_text(json.dumps({k: res[k] for k in ("protocol",)}, indent=1) + "\n")
    for r in res["architectures"]:
        if r["window"] in ("steady_55", "peak_60"):
            print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})

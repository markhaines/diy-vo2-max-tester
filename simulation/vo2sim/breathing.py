"""Breath tables and 100 Hz waveforms. Synthetic unless built with from_breaths()."""
import json
import pathlib
from dataclasses import dataclass

import numpy as np

from .physics import T0, mixed_expired, p_h2o, stpd_factor

CURVES = json.loads((pathlib.Path(__file__).parents[1] / "data" / "reference_curves.json").read_text())["malaga_treadmill"]
DT = 0.01
T_MOUTH, P_AMB, T_AMB, RH_AMB = 34.0, 1005.0, 20.0, 0.50


@dataclass
class Breathing:
    t: np.ndarray
    n_exp: np.ndarray       # dry STPD L/s leaving the mouth
    n_insp: np.ndarray
    fo2: np.ndarray         # dry fraction of gas leaving the mouth; held during inspiration
    fco2: np.ndarray
    vo2_cum: np.ndarray     # cumulative true uptake, L STPD
    vco2_cum: np.ndarray
    windows: dict           # name -> (start, end) seconds

    def truth(self, w):
        a, b = (np.searchsorted(self.t, x) for x in self.windows[w])
        m = (self.t[b - 1] - self.t[a]) / 60
        return (self.vo2_cum[b - 1] - self.vo2_cum[a]) / m, (self.vco2_cum[b - 1] - self.vco2_cum[a]) / m


def protocol(vo2max=3.6, slope=10.0, rest=0.35, seed=1, **waveform):
    """Rest, three 5 min stages, a 25 W/min ramp to the limit and a cool-down. Returns breath-level arrays."""
    rng = np.random.default_rng(seed)
    unloaded = 0.50
    p_at = lambda f: max(0, (f * vo2max - unloaded) / slope * 1000)
    stages = [(120, None)] + [(300, p_at(f)) for f in (0.40, 0.55, 0.70)]
    tau, dt = 30.0, 0.5
    demand, marks, t0 = [], {}, 0
    for i, (dur, watts) in enumerate(stages):
        demand += [rest if watts is None else unloaded + slope * watts / 1000] * int(dur / dt)
        t0 += dur
        marks[["rest", "steady_40", "steady_55", "steady_70"][i]] = (t0 - (60 if i == 0 else 120), t0)
    start = p_at(0.55)
    ramp = np.arange(0, (p_at(1.0) - start) / 25 * 60 + 90, dt)
    demand += list(unloaded + slope * (start + 25 * ramp / 60) / 1000)
    t_end = t0 + ramp[-1]
    marks["ramp_mid"] = (t0 + 120, t0 + 180)
    marks["peak_60"] = (t_end - 60, t_end)
    marks["peak_30"] = (t_end - 30, t_end)
    demand += [unloaded + slope * 0.05] * int(120 / dt)
    vo2 = np.empty(len(demand))
    vo2[0] = rest
    for i in range(1, len(vo2)):
        vo2[i] = vo2[i - 1] + dt / tau * (min(demand[i], vo2max) - vo2[i - 1])
    time = np.arange(len(vo2)) * dt
    f = np.clip(vo2 / vo2max, 0.2, 0.975)
    x = CURVES["fraction_vo2peak"]
    ve = vo2 * np.interp(f, x, CURVES["eq_p50"])
    rer = np.interp(f, x, CURVES["rer_p50"])
    rr = np.interp(f, x, CURVES["rr_p50"])
    breaths, t = [], 0.0
    while t < time[-1] - 8:
        i = int(t / dt)
        bf = rr[i] * (1 + CURVES["rr_breath_cv_median"] * rng.standard_normal())
        vt = ve[i] / rr[i] * (1 + CURVES["vt_breath_cv_median"] * rng.standard_normal())
        breaths.append((t, 60 / bf, vt, vo2[i] / ve[i] * vt, vo2[i] * rer[i] / ve[i] * vt))
        t += 60 / bf
    return from_breaths(*np.array(breaths).T, windows=marks, **waveform)


def from_breaths(start, dur, vt_btps, vo2_l, vco2_l, windows, duty=0.45, vd=0.20, slope_frac=0.15, tube_holds="end-tidal"):
    """Build waveforms. vt is litres BTPS at 37 degC; vo2_l and vco2_l are litres STPD taken up or given off per breath."""
    ve = vt_btps * T0 / (T0 + 37) * (P_AMB - p_h2o(37.0)) / 1013.25
    feo2, feco2 = mixed_expired(ve, vo2_l, vco2_l)
    vi = ve + vo2_l - vco2_l
    t = np.arange(0, start[-1] + dur[-1], DT)
    b = np.clip(np.searchsorted(start, t, side="right") - 1, 0, len(start) - 1)
    ph = (t - start[b]) / dur[b]
    insp = ph < duty
    n_insp = np.where(insp, np.sin(np.pi * np.clip(ph / duty, 0, 1)), 0.0)
    xe = np.clip((ph - duty) / (1 - duty), 0, 1)
    n_exp = np.where(insp, 0.0, np.sin(np.pi * xe ** 0.8))       # early-peaking expiration
    for sig, vol in ((n_insp, vi), (n_exp, ve)):
        sig *= (vol / np.maximum(np.bincount(b, sig, len(start)) * DT, 1e-12))[b]
    cum = np.cumsum(n_exp) * DT
    first = np.searchsorted(b, np.arange(len(start)))
    v = np.clip((cum - (cum[first] - n_exp[first] * DT)[b]) / ve[b], 0, 1)
    # Dead-space gas first, then a sloping alveolar plateau, rescaled so each breath has the right flow-weighted mean.
    shape = 1 / (1 + np.exp(-(v - np.clip(vd / vt_btps, 0.02, 0.5)[b]) / 0.03)) * (1 + slope_frac * (v - 0.5))
    mean = np.bincount(b, shape * n_exp, len(start)) / np.maximum(np.bincount(b, n_exp, len(start)), 1e-12)
    shape = np.where(insp, np.nan, shape / mean[b])
    idx = np.where(np.isnan(shape), 0, np.arange(len(t)))
    np.maximum.accumulate(idx, out=idx)
    shape = np.nan_to_num(shape[idx], nan=0.0)                   # during inspiration the tube keeps the last expired gas
    if tube_holds == "mean":                                     # the other extreme: the tube mixes fully
        shape = np.where(insp, 1.0, shape)
    g = b[idx]
    from .physics import FICO2, FIO2
    fo2 = FIO2 + (feo2[g] - FIO2) * shape
    fco2 = FICO2 + (feco2[g] - FICO2) * shape
    # Whole breaths only: cutting one of 25-50 breaths in half would fake a 1-2% error.
    ends = np.append(start, start[-1] + dur[-1])
    windows = {w: tuple(float(ends[np.abs(ends - x).argmin()]) for x in ab) for w, ab in windows.items()}
    rate = lambda per: np.cumsum((per / dur)[b]) * DT
    return Breathing(t, n_exp, n_insp, fo2, fco2, rate(vo2_l), rate(vco2_l), windows)

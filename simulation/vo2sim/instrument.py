"""Analyser models. One measurement chain, configured per architecture, plus a port of the stock Zanppa arithmetic."""
from dataclasses import dataclass, field, replace

import numpy as np
from scipy.signal import lfilter

from . import physics as ph
from .breathing import DT, P_AMB, RH_AMB, T_AMB

# Zanppa geometry: sensorTask.cpp L117-L121 at fd9d4d2
A1, A2 = (np.pi * d * d / 4 for d in (0.026, 0.019))
ZANPPA_K = A1 / np.sqrt((A1 / A2) ** 2 - 1)


@dataclass(frozen=True)
class Design:
    name: str
    flow_side: str = "expired"          # or "inspired"
    venturi_k: float = ZANPPA_K         # m2; larger means less pressure drop
    dp_max: float = 500.0               # Pa
    deadband: float = 0.0               # Pa, integration threshold
    chamber_l: float = 0.0              # 0: sensor reads the breath stream directly
    o2_tau: float = 6.5                 # s, first-order
    o2_step: float = 0.0                # vol%, converter resolution
    co2: bool = False                   # measure CO2 and use the inert-gas balance
    co2_tau: float = 1.5
    fast_sync: bool = False             # breath-by-breath product of flow and gas waveforms
    t_meter: float = 34.0               # degC of gas at the flow element
    t_cell: float = 28.0                # degC of gas at the oxygen cell
    rh_cell: float = 1.0
    water_corrected: bool = True
    endpoint_corrected: bool = True     # account for gas stored in chamber and cell at window edges
    assumed_rer_error: bool = True
    errors: dict = field(default_factory=dict)   # name -> (build sd, session sd)


# Every error term. (build sd, session sd): build errors persist between tests and cancel when tracking one person.
NOMINAL = dict(
    flow_gain=(0, 0),      # fraction, after syringe calibration
    cd_re=(0, 0),          # discharge coefficient change per 1/sqrt(Re), see cd()
    dp_zero=(0, 0),        # Pa, after any auto-zero
    t_meter=(0, 0),        # degC error in assumed gas temperature at the flow element
    leak=(0, 0),           # fraction lost, half-normal
    backflow=(0, 0),       # fraction of expired gas metered twice, half-normal
    o2_span=(0, 0),        # error in vol% at 16.5% O2 after a room-air calibration
    o2_drift=(0, 0),       # vol% change at 16.5% by the end of the session
    o2_noise=(0, 0),       # vol% per 1 s sample
    t_cell=(0, 0),         # degC error in the gas temperature used for water correction
    rh_cell=(0, 0),        # RH error, fraction
    p_cell=(0, 0),         # hPa uncorrected pressure difference since calibration
    co2_bias=(0, 0),       # vol%
    rer=(0, 0),            # error in the assumed RER (oxygen-only designs)
    fio2=(0, 0),           # vol%, unmeasured fall of room O2 by the end of the session
    sync=(0, 0),           # s, residual flow-gas misalignment (breath-by-breath)
)
HALF_NORMAL = {"leak", "backflow"}


def draw(design, rng, build=None):
    """Return (errors for one session, the build part). Pass build back in to simulate the same instrument again."""
    if build is None:
        build = {k: s[0] * rng.standard_normal() for k, s in {**NOMINAL, **design.errors}.items()}
    e = {}
    for k, s in {**NOMINAL, **design.errors}.items():
        e[k] = build[k] + s[1] * rng.standard_normal()
        if k in HALF_NORMAL:
            e[k] = abs(e[k])
    e["o2_noise"] = design.errors.get("o2_noise", (0, 0))[1]
    return e, build


def mix(n_exp, x, litres_stpd):
    """Well-stirred chamber with time-varying flow."""
    a = np.exp(-n_exp * DT / litres_stpd)
    out = np.empty_like(x)
    y = x[0]
    for i, (ai, xi) in enumerate(zip(a.tolist(), x.tolist())):
        y = ai * y + (1 - ai) * xi
        out[i] = y
    return out


def lag(x, tau):
    if tau <= 0:
        return x
    a = np.exp(-DT / tau)
    return lfilter([1 - a], [1, -a], x, zi=[a * x[0]])[0]


def cd(q_m3s, k_re, rho):
    """Cd = 1 - k/sqrt(Re) relative to its value at 2 L/s, where a syringe would calibrate it."""
    re = lambda q: 4 * rho * np.maximum(q, 1e-6) / (np.pi * 0.019 * 1.85e-5)
    return np.maximum(1 - k_re / np.sqrt(re(q_m3s)), 0.5) / (1 - k_re / np.sqrt(re(2e-3)))   # floor: correlation fails near zero flow


class Rig:
    """Precomputes the deterministic gas path once so Monte Carlo draws stay cheap."""

    def __init__(self, design, br):
        self.d, self.b = design, br
        fo2, fco2 = br.fo2, br.fco2
        if design.chamber_l:
            v = design.chamber_l * ph.stpd_factor(design.t_cell, P_AMB)
            fo2, fco2 = mix(br.n_exp, fo2, v), mix(br.n_exp, fco2, v)
        self.fo2_ch, self.fco2_ch = fo2, fco2
        self.fo2, self.fco2 = lag(fo2, design.o2_tau), lag(fco2, design.co2_tau)
        self.n_true = br.n_exp if design.flow_side == "expired" else br.n_insp

    def flow(self, e):
        """Indicated dry STPD flow, L/s."""
        d = self.d
        n = self.n_true * (1 - e["leak"]) * (1 + e["backflow"])
        if d.flow_side == "expired":
            t, rh, gas = d.t_meter, 1.0, dict(fo2=0.165, fco2=0.042)
        else:
            t, rh, gas = T_AMB, RH_AMB, {}
        rho = ph.density(t, P_AMB, rh, **gas)
        q = n / ph.stpd_factor(t, P_AMB, rh) / 1000
        dp = 0.5 * rho * (q / (d.venturi_k * cd(q, 6.0 + e["cd_re"], rho))) ** 2
        dp = np.clip(dp + e["dp_zero"], 0, d.dp_max)
        dp = np.where(dp >= d.deadband, dp, 0)
        t_hat = t + e["t_meter"]
        q_hat = d.venturi_k * cd(q, 6.0, rho) * np.sqrt(2 * dp / ph.density(t_hat, P_AMB, rh, **gas))
        return 1000 * q_hat * ph.stpd_factor(t_hat, P_AMB, rh) * (1 + e["flow_gain"])

    def o2(self, e, rng):
        """Indicated dry O2 fraction. The cell senses partial pressure after a room-air gain calibration."""
        d, t = self.d, self.b.t
        w = ph.p_h2o(d.t_cell, d.rh_cell) / P_AMB
        w_cal = ph.p_h2o(T_AMB, RH_AMB) / P_AMB
        x = self.fo2 * (1 - w) / (1 - w_cal) * (1 + e["p_cell"] / P_AMB)
        if d.water_corrected:
            w_hat = ph.p_h2o(d.t_cell + e["t_cell"], np.clip(d.rh_cell + e["rh_cell"], 0, 1)) / P_AMB
            x = x * (1 - w_cal) / (1 - w_hat)
        depth = (ph.FIO2 - self.fo2) / (ph.FIO2 - 0.165)
        x = x + 0.01 * depth * (e["o2_span"] + e["o2_drift"] * t / t[-1])
        x = x - 0.01 * e["fio2"] * t / t[-1]       # expired O2 falls with the room, the sum still assumes fresh air
        if e["o2_noise"]:
            noise = rng.standard_normal(len(t) // 100 + 1) * e["o2_noise"] * 0.01
            x = x + np.repeat(noise, 100)[: len(t)]
        if d.o2_step:
            x = np.round(x / (0.01 * d.o2_step)) * 0.01 * d.o2_step
        return x

    def measure(self, e, rng, windows=None, rer=False):
        """VO2 in L/min STPD for each window. With rer=True, a two-gas design returns its measured RER instead."""
        d, b = self.d, self.b
        n, fo2 = self.flow(e), self.o2(e, rng)
        fco2 = self.fco2 + 0.01 * (e["co2_bias"] + 0.9 * e["fio2"] * b.t / b.t[-1])     # the room gains CO2 as it loses O2
        if d.fast_sync:
            s = int(round(e["sync"] / DT))
            fo2, fco2 = np.roll(fo2, s), np.roll(fco2, s)
        out = {}
        for w in windows or b.windows:
            i, j = (np.searchsorted(b.t, x) for x in b.windows[w])
            vol = max(n[i:j].sum() * DT, 1e-9)      # everything can fall below the deadband
            minutes = (j - i) * DT / 60
            if d.fast_sync:
                avg = lambda x: (x[i:j] * n[i:j]).sum() * DT / vol
            else:
                avg = lambda x: x[i:j].mean()
            fe, fc = avg(fo2), avg(fco2)
            if d.endpoint_corrected and d.chamber_l:
                store = d.chamber_l * ph.stpd_factor(d.t_cell, P_AMB) + vol / (minutes * 60) * d.o2_tau
                edge = lambda x, k: x[max(0, k - 250): k + 250].mean()
                fe += store / vol * (edge(fo2, j) - edge(fo2, i))
                store_c = store + vol / (minutes * 60) * (d.co2_tau - d.o2_tau)
                fc += store_c / vol * (edge(fco2, j) - edge(fco2, i))
            ve = vol / minutes
            if d.co2:
                f = ph.vo2_dual_expired if d.flow_side == "expired" else ph.vo2_dual_inspired
                o2, co2 = f(ve, fe, fc)
                out[w] = co2 / o2 if rer else o2
            else:
                o2t, co2t = b.truth(w)
                r = co2t / o2t + e["rer"] if d.assumed_rer_error else 1.0
                f = ph.vo2_o2only_expired if d.flow_side == "expired" else ph.vo2_o2only_inspired
                out[w] = f(ve, fe, r)
        return out


def zanppa_stock(br, t_cell=28.0, syringe_calibrated=False, cd_true=0.97, o2_tau=6.5, window_s=15.0, fixes=()):
    """Port of calculate_airdensity/read_flow/calculate_volumes at fd9d4d2 with the 35 degC compile-time default.

    Returns (block end times, VO2 L/min). fixes: any of density, stpd_cal, water, weighting.
    """
    step = int(round(0.02 / DT))
    n = br.n_exp[::step]
    t_gas = 34.0
    rho_true = ph.density(t_gas, P_AMB, fo2=0.165, fco2=0.042)
    q = n / ph.stpd_factor(t_gas, P_AMB) / 1000
    dp = np.clip(0.5 * rho_true * (q / (ZANPPA_K * cd_true)) ** 2, 0, 500)
    tk = 35 + 273.15
    pv = 56.26
    dry = P_AMB - pv if "density" in fixes else P_AMB          # L346 uses total pressure for the dry-air term
    rho_fw = (dry * 2.89652 + pv * 1.8016) / (8.31446 * tk)
    to_stpd = 273.15 / tk * (P_AMB - pv) / 1013.25
    gain = 1.0
    if syringe_calibrated:
        # Room-air strokes: menu.cpp divides nominal litres by a volume already multiplied by to_stpd.
        over = np.sqrt(ph.density(T_AMB, P_AMB, RH_AMB) / rho_fw) / cd_true
        gain = 1 / (over * (1.0 if "stpd_cal" in fixes else to_stpd))
    w, w_cal = ph.p_h2o(t_cell) / P_AMB, ph.p_h2o(T_AMB, RH_AMB) / P_AMB
    o2 = lag(br.fo2, o2_tau)[::step]
    if "water" not in fixes:
        o2 = o2 * (1 - w) / (1 - w_cal)
    root = np.sqrt(dp)
    block_n = int(round(window_s / 0.02))
    ends, vals = [], []
    on, total, breath, acc = False, 0.0, 0.0, []
    for i in range(3, len(dp)):
        last3 = dp[i - 2: i + 1]
        if on:
            total += root[i]
            breath += root[i]
            if (last3 <= 1.0).all():
                on = False
                acc.append((o2[i], breath))
        elif (last3 >= 1.0).all():
            breath = root[i - 3: i + 1].sum()
            total += breath
            on = True
        if i % block_n == 0:
            ve = gain * ZANPPA_K * np.sqrt(2 / rho_fw) * total * 20 * (60.0 / window_s) * to_stpd
            if acc:
                a = np.array(acc)
                fe = np.average(a[:, 0], weights=a[:, 1]) if "weighting" in fixes else a[:, 0].mean()
                ends.append(i * 0.02)
                vals.append(ve * (0.2093 - fe))
            total, acc = 0.0, []
    return np.array(ends), np.array(vals)


def with_errors(design, **changes):
    return replace(design, errors={**design.errors, **changes})

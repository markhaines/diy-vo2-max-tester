import numpy as np
import pytest

from vo2sim import physics as ph
from vo2sim.breathing import P_AMB, RH_AMB, T_AMB, protocol
from vo2sim.instrument import NOMINAL, Design, Rig, zanppa_stock

ZERO = {k: 0.0 for k in NOMINAL}


@pytest.fixture(scope="module")
def br():
    return protocol()


def err(design, br, w="peak_60", **e):
    m = Rig(design, br).measure({**ZERO, **e}, np.random.default_rng(0), [w])
    return 100 * (m[w] / br.truth(w)[0] - 1)


def test_textbook_constants():
    assert ph.p_h2o(37) == pytest.approx(62.8, abs=0.2)                       # 47.1 mmHg
    assert ph.stpd_factor(37, ph.P0) == pytest.approx(0.826, abs=0.001)       # BTPS to STPD
    assert ph.density(20, ph.P0, 0) == pytest.approx(1.204, abs=0.001)
    assert ph.energy_kcal_min(1, 1) == pytest.approx(5.047, abs=0.001)


@pytest.mark.parametrize("rer", [0.7, 0.85, 1.0, 1.15, 1.3])
def test_forward_and_inverse_gas_balance_agree(rer):
    ve, vo2 = 80.0, 3.0
    fo, fc = ph.mixed_expired(ve, vo2, vo2 * rer)
    assert ph.vo2_dual_expired(ve, fo, fc) == pytest.approx((vo2, vo2 * rer))
    vi = ve + vo2 * (1 - rer)
    assert ph.vo2_dual_inspired(vi, fo, fc)[0] == pytest.approx(vo2)
    assert ph.vo2_o2only_expired(ve, fo, rer) == pytest.approx(vo2)
    assert ph.vo2_o2only_inspired(vi, fo, rer) == pytest.approx(vo2)
    shortcut = ph.vo2_o2only_expired(ve, fo, 1.0)
    assert shortcut / vo2 == pytest.approx(1 - ph.FIO2 * (1 - rer))           # closed form quoted in the review


def test_nitrogen_dilution():
    air, n2 = 60.0, 8.0
    fo = air * ph.FIO2 / (air + n2)
    fc = air * ph.FICO2 / (air + n2)
    assert ph.vo2_dual_expired(air + n2, fo, fc)[0] == pytest.approx(ph.n2_dilution_vo2(n2), rel=1e-3)
    assert ph.vo2_o2only_expired(air + n2, fo, 1.0) == pytest.approx(ph.n2_dilution_vo2(n2, rer=1.0))
    assert ph.vo2_dual_inspired(air, fo, fc)[0] == pytest.approx(ph.n2_dilution_vo2(n2, air=air), rel=1e-3)


def test_waveform_conserves_gas(br):
    i, j = (np.searchsorted(br.t, x) for x in br.windows["steady_70"])
    n_o2 = (br.n_insp[i:j] * ph.FIO2 - br.n_exp[i:j] * br.fo2[i:j]).sum() * 0.01
    assert n_o2 / ((j - i) * 0.01 / 60) == pytest.approx(br.truth("steady_70")[0], rel=0.005)


def test_ideal_designs_recover_truth(br):
    for side in ("expired", "inspired"):
        for co2 in (False, True):
            # A plain time average of the chamber reads high by its breath ripple, which must vanish as the chamber grows.
            ideal = lambda litres: Design("ideal", flow_side=side, co2=co2, chamber_l=litres, o2_tau=0, co2_tau=0)
            for w in ("peak_60", "ramp_mid"):
                assert abs(err(ideal(80), br, w)) < 0.2
                assert 0.5 < err(ideal(8), br, w) < 1.0
    assert abs(err(Design("bxb", fast_sync=True, o2_tau=0, co2_tau=0, co2=True), br)) < 0.2


def test_leak_is_proportional(br):
    d = Design("x", chamber_l=8, o2_tau=0)
    assert err(d, br, leak=0.05) - err(d, br) == pytest.approx(-5, abs=0.3)


def test_o2_sensitivity_matches_hand_calculation(br):
    d = Design("x", chamber_l=8, o2_tau=0)
    w = "peak_60"
    i, j = (np.searchsorted(br.t, x) for x in br.windows[w])
    ve = br.n_exp[i:j].mean() * 60
    deficit = ve and br.truth(w)[0] * (1 - ph.FIO2 * (1 - br.truth(w)[1] / br.truth(w)[0])) / ve
    scale = deficit / (ph.FIO2 - 0.165)        # o2_span is quoted at 16.5% O2 and shrinks towards room air
    assert err(d, br, o2_span=0.1) - err(d, br) == pytest.approx(-100 * 0.001 * scale / deficit, rel=0.05)


def test_water_vapour_error_closed_form(br):
    """An uncorrected partial-pressure cell in saturated gas over-reads VO2 by FeO2*dw/(FiO2-FeO2)."""
    d = Design("x", chamber_l=8, o2_tau=0, t_cell=28)
    raw = Design("x", chamber_l=8, o2_tau=0, t_cell=28, water_corrected=False)
    w, wc = ph.p_h2o(28) / P_AMB, ph.p_h2o(T_AMB, RH_AMB) / P_AMB
    i, j = (np.searchsorted(br.t, x) for x in br.windows["peak_60"])
    fe = (br.fo2[i:j] * br.n_exp[i:j]).sum() / br.n_exp[i:j].sum()
    expect = 100 * fe * (1 - (1 - w) / (1 - wc)) / (ph.FIO2 - fe)
    assert err(raw, br) - err(d, br) == pytest.approx(expect, rel=0.05)


def test_stock_firmware_density_and_syringe_factors(br):
    """Ratios follow from sensorTask.cpp L338-L352 and menu.cpp's calibration against nominal litres."""
    last = lambda **k: zanppa_stock(br, **k)[1][-12]   # any exercising block will do
    pv, tk = 56.26, 308.15
    rho_fw = (P_AMB * 2.89652 + pv * 1.8016) / (8.31446 * tk)
    rho_ok = ((P_AMB - pv) * 2.89652 + pv * 1.8016) / (8.31446 * tk)
    assert last() / last(fixes=("density",)) == pytest.approx(np.sqrt(rho_ok / rho_fw), rel=1e-6)
    to_stpd = 273.15 / tk * (P_AMB - pv) / 1013.25
    assert last(syringe_calibrated=True) / last(syringe_calibrated=True, fixes=("stpd_cal",)) == pytest.approx(1 / to_stpd, rel=1e-6)


def test_room_oxygen_fall(br):
    """Sealed room: 2.5 L/min for 20 min is 50 L of O2. An unnoticed fall reads high by about VE * fall / VO2."""
    sealed = ph.room_o2_fall(np.full(1200, 2.5), 1.0, 30, 0)[-1]
    assert sealed == pytest.approx(100 * 50 / (30000 * ph.stpd_factor(20, 1005, 0.5)), rel=1e-6)
    assert ph.room_o2_fall(np.full(1200, 2.5), 1.0, 30, 5)[-1] < sealed
    d = Design("x", chamber_l=8, o2_tau=0)
    i, j = (np.searchsorted(br.t, x) for x in br.windows["peak_60"])
    share = br.windows["peak_60"][1] / br.t[-1]
    expect = 100 * br.n_exp[i:j].mean() * 60 * 0.001 * share / br.truth("peak_60")[0]
    assert err(d, br, fio2=0.1) - err(d, br) == pytest.approx(expect, rel=0.06)


def test_measured_rer(br):
    """A perfect two-gas box recovers RER. A CO2 offset raises VCO2 and, through the inert-gas balance, lowers VO2."""
    d = Design("x", chamber_l=80, o2_tau=0, co2_tau=0, co2=True)
    w = "steady_70"
    rer = lambda **e: Rig(d, br).measure({**ZERO, **e}, np.random.default_rng(0), [w], rer=True)[w]
    o2, co2 = br.truth(w)
    assert rer() == pytest.approx(co2 / o2, rel=0.002)
    i, j = (np.searchsorted(br.t, x) for x in br.windows[w])
    ve = br.n_exp[i:j].mean() * 60
    expect = 0.001 * ve / co2 + 0.001 * ve / o2 * ph.FIO2 / (1 - ph.FIO2 - ph.FICO2)
    assert rer(co2_bias=0.1) / rer() - 1 == pytest.approx(expect, rel=0.05)

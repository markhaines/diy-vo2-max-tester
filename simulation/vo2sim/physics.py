"""Gas-exchange equations. Pressures in hPa, temperatures in degC, fractions 0-1 and dry unless named wet."""
import numpy as np

P0, T0 = 1013.25, 273.15
R = 8.314462618
FIO2, FICO2 = 0.2093, 0.0004
M_O2, M_CO2, M_N2AR, M_H2O = 31.998, 44.010, 28.154, 18.015   # N2AR: atmospheric N2 with argon, g/mol


def p_h2o(t_c, rh=1.0):
    """Water vapour pressure, Buck (1981) equation for 0-50 degC."""
    return rh * 6.1121 * np.exp((18.678 - t_c / 234.5) * (t_c / (257.14 + t_c)))


def stpd_factor(t_c, p, rh=1.0):
    """Litres STPD of dry gas per litre of actual moist gas."""
    return T0 / (T0 + t_c) * (p - p_h2o(t_c, rh)) / P0


def density(t_c, p, rh=1.0, fo2=FIO2, fco2=FICO2):
    """Moist gas density, kg/m3."""
    m_dry = fo2 * M_O2 + fco2 * M_CO2 + (1 - fo2 - fco2) * M_N2AR
    pw = p_h2o(t_c, rh)
    return ((p - pw) * m_dry + pw * M_H2O) * 0.1 / (R * (T0 + t_c))   # hPa*g/mol -> 0.1 Pa*kg/mol


def vo2_dual_expired(ve, feo2, feco2):
    """VO2, VCO2 from expired STPD flow using the inert-gas (Haldane) balance."""
    vi = ve * (1 - feo2 - feco2) / (1 - FIO2 - FICO2)
    return vi * FIO2 - ve * feo2, ve * feco2 - vi * FICO2


def vo2_dual_inspired(vi, feo2, feco2):
    ve = vi * (1 - FIO2 - FICO2) / (1 - feo2 - feco2)
    return vi * FIO2 - ve * feo2, ve * feco2 - vi * FICO2


def vo2_o2only_expired(ve, feo2, rer):
    """O2-only with an assumed RER. rer=1 is the equal-volume shortcut used by every audited firmware default."""
    return ve * (FIO2 - feo2) / (1 - FIO2 * (1 - rer))


def vo2_o2only_inspired(vi, feo2, rer):
    return vi * (FIO2 - feo2) / (1 - feo2 * (1 - rer))


def mixed_expired(ve, vo2, vco2):
    """Dry mixed-expired fractions from STPD flows (the forward problem)."""
    vi = ve + vo2 - vco2
    return (vi * FIO2 - vo2) / ve, (vi * FICO2 + vco2) / ve


def energy_kcal_min(vo2, vco2):
    """Weir (1949) without urinary nitrogen. Litres STPD per minute in, kcal per minute out."""
    return 3.941 * vo2 + 1.106 * vco2


def room_o2_fall(vo2, dt, room_m3, air_changes_h):
    """Fall of O2 in a well-mixed room, vol%, at each step. vo2 in L STPD/min every dt seconds."""
    litres = room_m3 * 1000 * stpd_factor(20, 1005, 0.5)
    keep = np.exp(-air_changes_h * dt / 3600)
    fall, out = 0.0, []
    for v in vo2:
        fall = fall * keep + 100 * v * dt / 60 / litres
        out.append(fall)
    return np.array(out)


def n2_dilution_vo2(q_n2, air=None, rer=None):
    """Reading expected from a perfect analyser when pure N2 (STPD) is bled into room air before the chamber.

    Expired-side meter: leave air as None. Inspired-side meter: give the metered room air flow, N2 enters after the meter.
    rer is the analyser's assumed RER, or None for a two-gas analyser (N2 carries no CO2, so it behaves as RER 0).
    """
    r = 0.0 if rer is None else rer
    if air is None:
        return q_n2 * FIO2 / (1 - FIO2 * (1 - r))
    return vo2_o2only_inspired(air, air * FIO2 / (air + q_n2), r)

"""Error budgets. Each value is (build sd, session sd) with its basis: D datasheet, L literature, C calculation, J judgement.

Build errors stay with the instrument. They bias the absolute VO2 but cancel when one person is tracked on it.
Session errors are redrawn every test. See docs/review/06-simulation.md for links.
"""
import math
from dataclasses import replace

from .instrument import Design

VENTURI = dict(
    flow_gain=(0.010, 0.007),   # J from L: 3 L syringe tolerance 0.5%, stroke scatter in MDPI Sensors 24:5622
    cd_re=(2.0, 0.0),           # J: uncertainty in the laminar term of a printed Venturi's discharge coefficient
    dp_zero=(0.0, 0.03),        # J from D: 0.1 Pa SDP8xx zero, re-zeroed in every no-flow half breath
)
STATIC_ZERO = dict(dp_zero=(0.0, 0.10))                                                # D: SDP8xx p2
LEAK = dict(leak=(0.0, 0.010))                                                         # J: checked mask or mouthpiece
CLIMATE = dict(t_cell=(0.2, 0.2), rh_cell=(0.010, 0.010), p_cell=(0.0, 0.3), t_meter=(0.3, 0.3))  # J from D: SHT4x/BME280 class
RER = dict(rer=(0.083, 0.083))            # C: Malaga tests near peak; all tests SD 0.116, within-person SD 0.083
ROOM = dict(fio2=(0.0, 0.02))               # J: room air read before and after each test; uncorrected falls are in sweeps.csv
SEN0322 = dict(o2_span=(0.20, 0.10), o2_drift=(0.0, 0.10), o2_noise=(0.0, 0.05))       # J from D: Winsen ME2-O2, 2% repeatability
CELL_AIR = dict(o2_span=(0.10, 0.04), o2_drift=(0.0, 0.04), o2_noise=(0.0, 0.02))      # J from D: medical cell, room-air point only
CELL_SPAN = dict(o2_span=(0.04, 0.03), o2_drift=(0.0, 0.03), o2_noise=(0.0, 0.02))     # J: air and N2 before and after, one certified check
CELL_DRY = dict(o2_span=(0.03, 0.02), o2_drift=(0.0, 0.02), o2_noise=(0.0, 0.01))      # J from D: thermostatted, dried, bracketed by span gas
TC_CO2 = dict(co2_bias=(0.15, 0.15))      # D: STC31-C breath budget 0.42 vol% at 2 sd
NDIR_CO2 = dict(co2_bias=(0.05, 0.05))    # J from D: SprintIR-W 0.21 vol% before span calibration

K21 = (math.pi * 0.026 ** 2 / 4) / math.sqrt((0.026 / 0.021) ** 4 - 1)     # 26 to 21 mm Venturi

COMPACT = Design("Compact on the mask, corrected maths", deadband=1.0, t_cell=28, o2_tau=6.5, o2_step=0.15,
                 errors={**VENTURI, **STATIC_ZERO, **LEAK, **ROOM, **RER, **SEN0322, "t_cell": (1.0, 2.0), "rh_cell": (0.0, 0.05),
                         "t_meter": (0.5, 1.0), "p_cell": (0.0, 0.5), "backflow": (0.0, 0.01)})
MASK_CELL = replace(COMPACT, name="On the mask, with design A's cell and climate sensing", o2_tau=2.6, o2_step=0.0, deadband=0.3,
                    errors={**COMPACT.errors, **VENTURI, **CELL_AIR, "t_cell": CLIMATE["t_cell"], "rh_cell": CLIMATE["rh_cell"],
                            "p_cell": CLIMATE["p_cell"]})
A = Design("A: expired flow, chamber, O2 only", venturi_k=K21, deadband=0.3, chamber_l=6, t_cell=28, rh_cell=0.8, t_meter=27,
           o2_tau=2.6, errors={**VENTURI, **LEAK, **ROOM, **RER, **CELL_AIR, **CLIMATE, "t_meter": (0.5, 1.0)})
B_O2 = Design("B without CO2: inspired flow, spanned O2", flow_side="inspired", venturi_k=K21, deadband=0.3, chamber_l=6,
              t_cell=36, rh_cell=0.45, o2_tau=2.6, errors={**VENTURI, **LEAK, **ROOM, **RER, **CELL_SPAN, **CLIMATE})
B_TC = replace(B_O2, name="B with thermal-conductivity CO2", co2=True, errors={**B_O2.errors, **TC_CO2})
B = replace(B_O2, name="B: inspired flow, spanned O2 and NDIR CO2", co2=True, errors={**B_O2.errors, **NDIR_CO2})
C = replace(B, name="C: B plus dried sample, certified gases", rh_cell=0.15,
            errors={**B.errors, **CELL_DRY, "flow_gain": (0.005, 0.005), "cd_re": (0.5, 0.0), "co2_bias": (0.03, 0.03),
                    "leak": (0.0, 0.005)})
BXB = Design("DIY breath-by-breath, fast two-gas", fast_sync=True, venturi_k=K21, deadband=0.3, o2_tau=0.0, co2_tau=0.0, co2=True,
             rh_cell=0.15, t_cell=28, t_meter=34,
             errors={**VENTURI, **LEAK, **ROOM, **CELL_DRY, **NDIR_CO2, **CLIMATE, "t_meter": (0.5, 1.0), "sync": (0.02, 0.03)})
ALL = [COMPACT, MASK_CELL, A, B_O2, B_TC, B, C, BXB]


def UPGRADES(base):
    """Change one thing on design A. (name, marginal cost in GBP inc VAT, design)."""
    e = base.errors
    r = lambda **kw: replace(base, errors={**e, **kw})
    return [
        ("SEN0322 in place of the medical cell", -25, replace(r(**SEN0322), o2_tau=6.5, o2_step=0.15)),
        ("leak check that halves the leak", 0, r(leak=(0.0, 0.005))),
        ("flow element moved to the inspired side", 0, replace(base, flow_side="inspired", errors={**e, "t_meter": CLIMATE["t_meter"]})),
        ("nitrogen rig and one certified O2 check", 540, r(**CELL_SPAN)),
        ("own 3 L syringe used every session instead of borrowed once", 335, r(flow_gain=(0.005, 0.005), cd_re=(0.5, 0.0))),
        ("thermal-conductivity CO2", 61, replace(base, co2=True, errors={**e, **TC_CO2})),
        ("NDIR CO2, span-calibrated", 546, replace(base, co2=True, errors={**e, **NDIR_CO2})),
    ]

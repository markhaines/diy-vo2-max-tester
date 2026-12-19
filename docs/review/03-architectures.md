# 3. Architectures compared

Every option was judged against the same requirements before one was chosen.

## Requirements

| # | Requirement | Limit |
|---|---|---|
| R1 | Absolute VO₂, whole system, 1 to 4 L/min | within ±5%, reject beyond ±10% |
| R2 | Instrument's own test-to-test variation | 2% CV or better |
| R3 | Ventilation range | 10 to 180 L/min, instantaneous peaks to about 565 L/min |
| R4 | Added resistance, each direction | under 1.5 cmH₂O per L/s at the highest flow |
| R5 | Every correction can be recomputed later | raw signals always saved |
| R6 | Whole system can be proved without a person | yes |
| R7 | Loss of seal, power or a valve | rider can always breathe room air within one breath: spit-out mouthpiece, no straps, and a low-resistance relief path on the outlet side |
| R8 | Oxygen in the inlet air | measured before, during and after every test |

Portability is not a requirement. R1 follows the [5% and 10% bands used for commercial carts](https://bartbongers.com/wp-content/uploads/Van-Hooren-et-al.-2023-accuracy-15-CPET-systems.pdf). R3 assumes equal time breathing in and out, when the peak is π times the minute ventilation [calc].

## Options

| Architecture | Strength | Why it wins or loses here |
|---|---|---|
| Sensors on the mask (Zanppa, Hewitt, KTH) | Few parts, portable | **Rejected, on engineering grounds more than noise.** Peak error is 8.2% RMS with the SEN0322 and correct maths. With design A's cell it is 6.0%, of which 4.2% is bias, and it repeats about as well as A (2.6% against 2.4% SD) [sim]. That bias turns from about +4% to -3% if the tube holds mixed rather than end-of-breath gas, and nobody has measured which. Warm wet gas also condenses on the cell |
| Breath-by-breath with fast analysers | Shows kinetics | **Rejected.** A 50 ms timing error moves peak VO₂ by about 6% [sim], and 100 ms sensors are expensive |
| Remote sidestream, no chamber | Light mask | Same timing problem. Adds sample flow and delay |
| Proportional micro-sampling (K5, COBRA) | Small, portable, proven | Second choice. Needs proof that the split stays proportional at every flow. Solves a portability problem this rider does not have |
| **Passive mixing chamber** | Slow, cheap, stable sensors become acceptable | **Chosen.** Time resolution falls to about 30 s, which is enough for stages and a ramp |
| Douglas bag and gas meter | The reference method | Too laborious for routine use. Valuable as a check. Careful bag work is itself only good to [2 to 3%](https://www.sifc.it/wp-content/uploads/2020/09/LG_ATSERS_Standards_CPET_ATS_2003.pdf) |
| Oxygen only | Cheapest, fewest faults | **Chosen for the first build.** Costs 2.0 to 2.4% at peak when RER follows a typical curve to within ±0.12 [sim] |
| Oxygen and CO₂ | Gives RER and a leak alarm | Added later. See below |

### Is a larger chamber with slower sensors better than fast sensors on the mask?

**Yes, for this use.** A chamber of 4 to 10 L turns the most difficult problem, timing, into a small and predictable bias. With a 6.5 s cell the peak bias is about +4.6% for a 1 L chamber, +1.4% at 4 L, +0.9% at 6 L and +0.5% at 10 L [sim]. At six litres the flushing time is about 12 s at 30 L/min and 2.4 s at 150 L/min [calc]. Beyond 10 L there is little left to gain, and storage correction and drying get harder.

**A rigid chamber mixes the gas but does not steady the flow.** A 5 L box stores only about 0.035 mL per pascal [calc]. The flow meter still sees the full breath peaks. Only a soft bag smooths flow.

### Does CO₂ improve VO₂?

Only slightly, and only if oxygen is already accurate. At peak, design B improves from 3.0% to 2.5% RMS with a calibrated infrared sensor, and to 2.8% with an uncalibrated thermal one. Adding either to design A, without spanning the oxygen cell first, did not improve absolute accuracy. It did improve repeatability a little: 2.4% to 2.1% SD with infrared [sim]. The Haldane balance makes an oxygen error count for more: 0.1 vol% costs about 2.8% with two gases and 2.3% with oxygen alone.

CO₂ is worth adding for a different reason: RER shows whether an effort was near maximal, and low CO₂ with high O₂ reveals a leak.

### Meter on the inspired or the expired side?

The comparison favoured the **inspired** side.

| | Expired side | Inspired side |
|---|---|---|
| Gas at the meter | Warm, wet, changing density | Room air, known density |
| Condensation in the throat or taps | Likely | None |
| Matches syringe calibration gas | No, needs a density correction | Yes |
| Leak after the valve | Directly lowers VO₂ | Harmless unless air re-enters the chamber |
| Leak at the lips or mask while inhaling | Not counted | **Lowers VO₂** |
| What the rider inhales | Nothing from the meter | Air that passed through a printed part: particles, odour, resistance |
| 5 °C error in meter temperature, change in peak VO₂ | about 1.7% | about 1.2% |

Moving the meter cut peak error from 4.0% to 3.8% RMS at no cost in the simulation. Much of that comes from the assumed RER mattering less on the inlet side, so it disappears once CO₂ is measured. The stronger argument is practical: no water in the flow element. The inhaled-air objection has to be settled in the [independent safety assessment](07-validation-and-safety.md). If it is not, the same Venturi moves to the outlet of the chamber and is kept warm. The software needs only the other form of the gas balance.

## Diagrams

### Design A: lowest cost

```mermaid
flowchart LR
  R[Room air] --> V[Two one-way valves and tee] --> M((Mouthpiece, nose clip))
  M --> V --> H[35 mm hose, falling to a trap] --> C[6 L chamber, baffles and fan]
  C --> F[26/21 mm Venturi, SDP810] --> X[Room]
  C -->|pump 0.5 L/min| S[Oxygen cell, T, RH, P] -->|returned before the Venturi| C
  F -.-> P[Microcontroller]
  S -.-> P -.->|raw data| L[Laptop]
```

### Design B: best balance, recommended if building

```mermaid
flowchart LR
  R[Room air] --> F[26/21 mm Venturi, SDP810, T, RH, P] --> V[Two-way valve] --> M((Mouthpiece, nose clip))
  M --> V --> H[35 mm hose, falling to a trap] --> C[6 L chamber, baffles and fan] --> X[Room]
  C -->|pump 0.5 L/min| K{Valve} --> S[Block at 36 C: oxygen cell, T, RH, P, space for CO2] --> X
  R -->|inlet air check| K
  N[Bench only: metered nitrogen] -.->|separate fitting, never with a rider| C
  F -.-> P[Microcontroller]
  S -.-> P -.->|raw data| L[Laptop]
```

### Design C: highest realistic DIY

```mermaid
flowchart LR
  R[Room air] --> F[Venturi, 2 pressure sensors] --> V[Hans Rudolph 2700] --> M((Mouthpiece, nose clip))
  M --> V --> H[Hose and trap] --> C[6 L chamber, fan] --> X[Room]
  C --> D[Nafion dryer] --> S[Block at 36 C: fuel cell, optical O2, infrared CO2, T, RH, P] --> X
  G[Certified gas and nitrogen] -.-> S
  B[Douglas bag and gas meter] -.->|reference runs| C
  F -.-> P[Microcontroller]
  S -.-> P -.->|raw data| L[Laptop]
```

The nitrogen port sits after the inlet meter, which is why design B needs its own formula in [file 7](07-validation-and-safety.md#the-nitrogen-test). In design A the inlet-air check is done by moving the sample tube by hand. The chamber outlet is a short tube so that room air cannot drift back between breaths, and the sample is taken away from it.

Design drawings are functional, not mechanical. No airway part may be made from them.

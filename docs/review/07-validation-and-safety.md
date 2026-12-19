# 7. Calibration, validation and safety

**All testing in this plan uses non-human bench equipment. Nobody breathes through any part of it until an independent person competent in breathing circuits has assessed it. Any later maximal test takes place under appropriate professional supervision.**

## How accurate is accurate enough?

| Evidence of day-to-day variation in one person | Size |
|---|---|
| [80 maximal tests in five people](https://doi.org/10.1249/00005768-198201000-00004) | ±5.6%, over 90% of it biological |
| [Repeat maximal tests, two groups](https://www.sifc.it/wp-content/uploads/2020/09/LG_ATSERS_Standards_CPET_ATS_2003.pdf), Table 6 | 5.0% and 8.4% |
| [Repeat cycling over a year, submaximal](https://doi.org/10.4187/respcare.10022) | 6.6% |
| [Cycling efficiency, 12 cyclists](https://doi.org/10.1055/s-0034-1367013) | 3.1 to 4.0% |
| [27 people, a week apart, laboratory system](https://pmc.ncbi.nlm.nih.gov/articles/PMC7379248/) [excerpt] | 1.2% |

The studies disagree, so this rider's own variation has to be measured. Plan on 3%.

| Quantity | Target | Stop |
|---|---|---|
| Absolute error, whole system, 1 to 4 L/min | within ±5% | beyond ±10% |
| Bench repeatability | 2% CV | over 3% |
| Drift over a session | 2% of VO₂ | over 3% |
| Rider's test-to-test variation at fixed power | 3 to 4% | over 5% |

**What counts as real improvement:** 8 to 10% between two single tests, or 5 to 6% between averages of three. Smaller changes are noise. A trained cyclist's gain over one training block is often smaller than that. Power at a fixed effort will usually show improvement sooner. Gas data adds the reason: a higher ceiling, better efficiency, or more anaerobic work.

## Staged plan

Each stage must pass before money is spent on the next. Costs are in [file 8](08-designs-and-costs.md).

| Stage | Method, no person involved | Pass | Failure means |
|---|---|---|---|
| **0. Oxygen cell** | Cell in a small sealed warm block. Two hours in room air. Step the pressure from 1,000 to 800 hPa, equal to 20.9 down to about 16.7 vol%, against a barometer chip. Then room air bubbled through warm water | Drift under 0.05 vol%. Within 0.05 vol% of a straight line. Humid air returns to 20.9 ± 0.1 vol% after correction | No affordable oxygen sensor: **abandon, use lab tests** |
| **1. Flow** | Ten syringe strokes at each of slow, medium and fast, on two days | Mean within 1%, no trend with speed, spread under 1.5% | Revise the Venturi once. Then stop |
| **2. Chamber** | Step from air to nitrogen-diluted air at four flows. Sample in three places | Places agree within 0.05 vol%. Washout within 10% of calculation | Add baffles or a fan |
| **3. Whole system** | Metered nitrogen in a fan-driven air stream at 1, 2, 3 and 4 L/min, dry and humidified | **Every point within ±5%, CV 2% or less, drift 2% or less** | Find the cause, or **stop** |
| **4. Pulsing flow** | Syringe or bellows cycling air through valves, chamber and meter with nitrogen added | Within 2% of the steady-flow result | Sampling or timing fault |
| **5. Circuit on the bench** | Pressure drop both ways at 100, 300 and 500 L/min. Leak at ±20 cmH₂O. Back-leak of each valve. Valve wet, cold and inverted | Under 1.5 cmH₂O per L/s. Leak under 0.5% of flow. No valve sticks in 1,000 cycles | Change the valve, not the limit |
| **Gate** | **Independent breathing-circuit safety assessment** of drawings, materials, cleaning, failure modes and stage 5 data | Written acceptance | **No wearable use** |
| 6. Reference comparison | With a laboratory's agreement, same fixed powers on their cart and on this device | Within ±5% at each stage | Correct a proved fault only. Never fit a fudge factor |
| 7. Repeatability | Two fixed moderate powers on five days | Rider CV of 4% or less | Over 5%: use power and lab tests instead |

Stages 6 and 7 are outside the present authority to proceed and depend on the gate. Douglas bags are only good to [2 to 3%](https://www.sifc.it/wp-content/uploads/2020/09/LG_ATSERS_Standards_CPET_ATS_2003.pdf), so no single comparison can prove better than that.

## The nitrogen test

Adding nitrogen to air dilutes oxygen exactly as breathing does, so a metered flow `F` (dry, STPD) imitates a known VO₂. The principle is [published](https://doi.org/10.1152/jappl.1981.51.3.772). The expected reading depends on the design [calc, tested in code]:

| Analyser | Perfect reading |
|---|---|
| Two gases, meter after the mixing point | `0.265 F` |
| Oxygen only, RER 1 assumed, meter after the mixing point | `0.209 F` |
| Oxygen only, assumed RER `r`, **meter at the inlet** with air flow `V` | `V·(FI - FE) / [1 - FE(1 - r)]`, with `FE = V·FI/(V + F)` |

For design B at 90 L/min of air and 14.3 L/min of nitrogen, a perfect two-gas instrument reads 3.15 L/min and an oxygen-only one set to RER 0.85 reads 2.65. **Using the wrong row looks like a 20% fault.** `n2_dilution_vo2` in [physics.py](../../simulation/vo2sim/physics.py) gives the value.

The nitrogen flow meter sets the limit: it must be within 1.5%, checked by timed displacement of the syringe. A common 5% rotameter cannot prove a 5% system. The test covers flow, oxygen, mixing and arithmetic. It does **not** cover valves, mask leaks, hot wet breath or CO₂.

Alcohol combustion is accurate in laboratories but is a fire and fume hazard. It is excluded.

## Access and cost in the UK

| Item | Cost |
|---|---|
| 3 L syringe | [£273.60 to £295 ex VAT](https://www.mistrymedical.com/vitalograph-calibration-syringe-3-litre-for-spirometer-36020), about £335 inc. No UK hire price found. Ask a university lab to lend one |
| Certified gas | [£200.40 to £249.60](https://www.cranlea.co.uk/product/calibration-gas/). Require ±0.05 vol% absolute. Welding mixes at ±5% are useless |
| Nitrogen, regulator, flow meter | about £200, estimate. Cylinder [refill £42](https://www.affordablegassupplies.com/product-page/oxygen-free-nitrogen-10ltr) [excerpt] |
| Metabolic simulator | [about US$34,000](https://medicalequipment-4sale.com/products.cfm/Other-Healthcare-Products/Surgical-Instruments-Supplies/Metabolic-Simulator-with-Mass-Flow-Controller.html) [excerpt]. Not for purchase |
| Lab test as a reference | £30 to £244. No UK lab advertises side-by-side device testing, so this needs a conversation |
| Independent circuit assessment | **No price found.** Try a university exercise physiology or biomedical engineering department, or an NHS clinical engineering team |

Professional practice worth copying: syringe at three or more speeds, two gas points bracketing the working range, checks before and after every test, and a monthly check on a constant stimulus ([ATS/ACCP 2003](https://www.sifc.it/wp-content/uploads/2020/09/LG_ATSERS_Standards_CPET_ATS_2003.pdf), [ERS 2019](https://www.aarc.org/wp-content/uploads/2026/06/ers-statement-on-standardisation-of-cpet-in-chronic-lung-diseases.pdf)). None of these standards certifies a home device.

## Failure modes

S is severity, L likelihood, D difficulty of detection, 1 low to 5 high. Scores are judgement.

| Failure | Effect | S | L | D | Control |
|---|---|---|---|---|---|
| Inlet or outlet valve sticks or is fitted backwards | **Cannot breathe in or out** | 5 | 2 | 2 | Mouthpiece that can be spat out, never strapped. Keyed fittings. Direction check before each use. Independent assessment |
| Hose kinks, floods or is trodden on | Cannot breathe out | 5 | 2 | 2 | Kink-resistant short hose, trap at the low point, supported run. Spit out |
| Resistance rises as valves and meter get wet | Distress, shorter test, altered breathing | 4 | 3 | 3 | Stage 5 limits, tested wet. Live pressure alarm |
| Valve leaks backwards | Re-breathing CO₂ | 4 | 3 | 4 | Stage 5 back-leak test. Minimal shared volume |
| **Nitrogen reaches a rider** | **Unconsciousness without warning** | 5 | 1 | 5 | Incompatible fitting. Cylinder closed, disconnected and out of the room before any rider use. Ventilated room |
| Nitrogen leaks into the room | Low oxygen | 5 | 1 | 4 | Secured cylinder, open window. A full 2 m³ into 30 m³ would leave about 19.6% oxygen |
| Particles, fumes or residues from printed parts inhaled | Airway irritation | 3 | 3 | 5 | Suitable material, smooth and washed, part of the independent assessment. Otherwise put the meter on the outlet |
| Poor cleaning | Infection, mould | 3 | 3 | 4 | Single user. Wash, disinfect, dry. Replace hose. Discard on any sign of mould |
| Mains fault near sweat | Shock | 5 | 1 | 2 | Batteries or certified low-voltage supply |
| Rider distracted, collapses or cannot call out | Injury | 5 | 2 | 1 | Professional supervision for maximal effort. Agreed hand signal |

**Wrong but convincing numbers** are the more likely failure:

| Failure | Looks like | S | L | D | Control |
|---|---|---|---|---|---|
| Water vapour uncorrected | Fitter than real, rising as the cell warms | 4 | 5 | 5 | Humidity at the cell. Humid-air check each session |
| Syringe compared with a converted volume | Perfect syringe check, +19.5% VO₂ | 4 | 4 | 5 | Calibrate raw volume only. Stage 3 |
| Cell ages slowly | Gradual loss of fitness | 3 | 4 | 4 | Two-point check every time, output logged, replaced on schedule |
| Lip or mask leak | Lower fitness that day | 3 | 4 | 4 | Leak test. Compare inspired volume with expected |
| Saturated pressure sensor | Plateau, mistaken for VO₂max | 4 | 2 | 4 | 21 mm throat. Flag clipped samples |
| Failed sensor repeats its last value | Smooth, believable trace | 4 | 3 | 5 | Timestamps, fault flags, no silent substitutes |
| Correction factor fitted to one lab visit | Agrees once, wrong later | 4 | 4 | 5 | No unexplained factors. Keep raw data |
| Highest short block reported | Inflated VO₂max | 3 | 4 | 3 | Fixed 30 or 60 s window, always stated |

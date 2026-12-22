# 7. Calibration, validation and safety

**All testing in this plan uses non-human bench equipment. Nobody breathes through any part of it until an independent person competent in breathing circuits has assessed it. Any later maximal test takes place under appropriate professional supervision.**

**The [adopted £200 build](../designs/2-box.md#staged-tests-all-without-a-person) replaces the stage 0 to 4 methods with cheaper ones.** The stage 5 limits, the independent assessment and the failure modes here still apply. It uses a strapped mask, so the "spit out" control below does not work and quick release must be assessed.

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

**What counts as real improvement:** 9 to 11% between two single tests, or 5 to 6% between averages of three. Smaller changes are noise. A trained cyclist's gain over one training block is often smaller than that. Power at a fixed effort will usually show improvement sooner. Gas data adds the reason: a higher ceiling, better efficiency, or more anaerobic work.

## Staged plan

Each stage must pass before money is spent on the next. Costs are in [file 8](08-designs-and-costs.md).

| Stage | Method, no person involved | Pass | Failure means |
|---|---|---|---|
| **0. Oxygen cell** | Cell in a block held at 36 °C. Two hours in room air. Step the pressure from 1,000 to 800 hPa, equal to 20.9 down to about 16.7 vol%, against a barometer chip. Then humid room air. Full method in [file 10](10-roadmap-and-risks.md) | Drift under 0.05 vol%. Within 0.05 vol% of a straight line. Humid air returns to within 0.1 vol% of the dry reading after correction | No affordable oxygen sensor: **abandon, use lab tests** |
| **1. Flow** | Ten syringe strokes at each of slow, medium and fast, on two days | Mean within 1%, no trend with speed, spread under 1.5% | Revise the Venturi once. Then stop |
| **2. Chamber** | Step from air to nitrogen-diluted air at four flows. Sample in three places | Places agree within 0.05 vol%. Washout within 10% of calculation. | Add baffles or a fan |
| **3. Whole system** | Metered nitrogen in a fan-driven air stream at 1, 2, 3 and 4 L/min, dry and humidified | **Every point within ±5%, CV 2% or less, drift 2% or less** | Find the cause, or **stop** |
| **4. Pulsing flow** | Syringe or bellows cycling air through valves, chamber and meter with nitrogen added | Within 2% of the steady-flow result | Sampling or timing fault |
| **4b. Certified gas** | A certified mixture near 16% O₂ and 5% CO₂ through the sample line | Oxygen within 0.05 vol% of the certificate | CO₂ or span error: find it, or change the cell |
| **5. Circuit on the bench** | Blower, and a manometer reading to 2 kPa because the flow sensor stops at 500 Pa. Pressure drop both ways at 100, 300 and 600 L/min. Leak at ±20 cmH₂O. Back-leak of each valve. Valve wet, cold and inverted | Under 1.5 cmH₂O per L/s. Leak under 0.5% of flow. No valve sticks in 50,000 cycles, dry and wet, about 21 hours at 40 a minute | Change the valve, not the limit |
| **Gate** | **Independent breathing-circuit safety assessment** of drawings, materials, cleaning, failure modes and stage 5 data | Written acceptance | **No wearable use** |

### Only after the gate, and not approved here

Both stages involve a person. They need the written acceptance above, medical screening of the rider, and for hard efforts professional supervision.

| Stage | Method | Pass | Failure means |
|---|---|---|---|
| 6. Reference comparison | With a laboratory's agreement, same fixed powers on their cart and on this device. **First put their cart through the same nitrogen points** | Difference explained by the two instruments' combined uncertainty | Correct a proved fault only. Never fit a fudge factor |
| 7. Repeatability | Two fixed moderate powers on five days | Rider CV of 4% or less | Over 5%: use power and lab tests instead |

**Agreement with one cart proves little.** Research laboratory carts averaged [6.4% error](https://pmc.ncbi.nlm.nih.gov/articles/PMC13150039/), so a 5% disagreement may be theirs. Douglas bags are only good to [2 to 3%](https://www.sifc.it/wp-content/uploads/2020/09/LG_ATSERS_Standards_CPET_ATS_2003.pdf). Stage 3 is the stronger proof of absolute accuracy.

## The nitrogen test

Adding nitrogen to air dilutes oxygen exactly as breathing does, so a metered flow `F` (dry, STPD) imitates a known VO₂. The principle is [published](https://doi.org/10.1152/jappl.1981.51.3.772). The expected reading depends on the design [calc, tested in code]:

| Analyser | Perfect reading |
|---|---|
| Two gases, meter after the mixing point | `0.265 F` |
| Two gases, **meter at the inlet** with air flow `V` | `V·(FI - FE) / (1 - FE)`, with `FE = V·FI/(V + F)` |
| Oxygen only, RER 1 assumed, meter after the mixing point | `0.209 F` |
| Oxygen only, assumed RER `r`, **meter at the inlet** with air flow `V` | `V·(FI - FE) / [1 - FE(1 - r)]`, with `FE = V·FI/(V + F)` |

For design B at 90 L/min of air and 14.3 L/min of nitrogen, a perfect two-gas instrument reads 3.15 L/min and an oxygen-only one set to RER 0.85 reads 2.65. **Using the wrong row looks like a 20% fault.** `n2_dilution_vo2` in [physics.py](../simulation/vo2sim/physics.py) gives the value.

**Weigh the nitrogen cylinder.** The nitrogen flow must be known within 1.5%, and a common rotameter is good only to about 5%. Ten minutes at 14.3 L/min STPD uses 179 g, so a bench scale reading to 1 g gives better than 1% [calc]. At the 1 L/min point the flow is only about 5 L/min, so run it for 30 minutes. The rotameter only sets the rate. One pass over four points uses roughly 550 to 650 L, so a 2 m³ cylinder allows three. The test covers flow, oxygen, mixing and arithmetic. It does **not** cover valves, mask leaks, hot wet breath or CO₂.

Alcohol combustion is accurate in laboratories but is a fire and fume hazard. It is excluded.

## Access and cost in the UK

| Item | Cost |
|---|---|
| 3 L syringe | [£273.60 to £295 ex VAT](https://www.mistrymedical.com/vitalograph-calibration-syringe-3-litre-for-spirometer-36020), about £335 inc. No UK hire price found. Ask a university lab to lend one |
| Certified gas | [£200.40 to £249.60](https://www.cranlea.co.uk/product/calibration-gas/). Require ±0.05 vol% absolute. Welding mixes at ±5% are useless |
| Nitrogen | about £240, estimate: [10 L cylinder £54 plus £60 deposit](https://www.gas-uk.co.uk/nitrogen-ofn-10-litre.html) [excerpt], [inert-gas regulator with 30 L/min flowmeter £52.80](https://www.engweld.co.uk/product/a110664-single-stage-2g-inert-gas-regulatorflowmeter-se-0-30lpm-for-mig-use) [excerpt], 30 kg scale reading to 1 g. Confirm the cylinder fitting and the scale's resolution |
| Metabolic simulator | about US$34,000 from a search extract. The seller's page could not be opened. Not for purchase |
| Lab test as a reference | £30 to £244. No UK lab advertises side-by-side device testing, so this needs a conversation |
| Independent circuit assessment | **No price found.** Try a university exercise physiology or biomedical engineering department, or an NHS clinical engineering team |

Professional practice worth copying: syringe at three or more speeds, two gas points bracketing the working range, checks before and after every test, and a monthly check on a constant stimulus ([ATS/ACCP 2003](https://www.sifc.it/wp-content/uploads/2020/09/LG_ATSERS_Standards_CPET_ATS_2003.pdf), [ERS 2019](https://www.aarc.org/wp-content/uploads/2026/06/ers-statement-on-standardisation-of-cpet-in-chronic-lung-diseases.pdf)). None of these standards certifies a home device.

## Room air is part of the instrument

**The rider uses up the room's oxygen, and the calculation assumes fresh air.** In the simulated session, a sealed 30 m³ room loses about 0.19 vol% by the peak. Unnoticed, that reads about 5% high, and it grows through the test exactly as rising fitness would [calc and sim]. Breathing out into the same room causes it. No project reviewed here documents a correction for it, though not every one was searched for it.

| Room | Sealed | 1 air change an hour | 5 air changes an hour |
|---|---|---|---|
| 15 m³ | 0.38 | 0.32 | 0.19 |
| 30 m³ | 0.19 | 0.16 | 0.10 |
| 50 m³ | 0.11 | 0.10 | 0.06 |

Fall in oxygen at the peak, vol%, assuming full mixing. Each 0.1 vol% reads about 2.6% high. **Control:** open windows and a fan, with the sensor block sampling inlet air through a valve before, at each stage change and after the test. Use the measured value in the gas balance. Nitrogen stages need the same ventilation and a personal oxygen alarm.

## Failure modes

S is severity, L likelihood, D difficulty of detection, 1 low to 5 high. Scores are judgement.

| Failure | Effect | S | L | D | Control |
|---|---|---|---|---|---|
| Inlet or outlet valve sticks or is fitted backwards | **Cannot breathe in or out** | 5 | 2 | 2 | Mouthpiece that can be spat out, never strapped. Keyed fittings. Direction check before each use. Independent assessment |
| Hose kinks, floods or is trodden on | Cannot breathe out | 5 | 2 | 2 | Kink-resistant short hose, trap at the low point, supported run. Spit out |
| Resistance rises as valves and meter get wet | Distress, shorter test, altered breathing | 4 | 3 | 3 | Stage 5 limits, tested wet. Live pressure alarm |
| Valve leaks backwards | Re-breathing CO₂ | 4 | 3 | 4 | Stage 5 back-leak test. Minimal shared volume |
| **Nitrogen reaches a rider** | **Unconsciousness without warning** | 5 | 1 | 5 | Incompatible fitting. Cylinder closed, disconnected and out of the room before any rider use. Ventilated room |
| Nitrogen leaks into the room | Low oxygen | 5 | 1 | 4 | **Oxygen alarm**, secured cylinder, open window. A full 2 m³ leaves about 19.6% oxygen in 30 m³, but 18.3% in 15 m³ |
| 200 bar cylinder falls or the regulator fails | Crush or projectile injury | 5 | 1 | 2 | Chained upright, correct regulator, eye protection, valve closed when unattended |
| Chamber outlet blocked while gas flows in | Bursting box | 3 | 2 | 2 | Outlet that cannot be capped, low-pressure relief opening |
| Vacuum vessel collapses in stage 0 | Flying fragments | 4 | 1 | 2 | Vessel sold for vacuum use, guard, eye protection. Never a food jar |
| Heater runs away | Burn, fire | 4 | 2 | 3 | Independent thermal cut-out near 50 °C. Never left unattended |
| Oxygen cell leaks | Corrosive electrolyte, lead | 3 | 2 | 2 | Gloves, tray, inspect before use. Dispose as hazardous battery waste |
| Mains pump beside water in stage 0 | Shock | 5 | 1 | 2 | USB or battery pump, set above the water line |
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

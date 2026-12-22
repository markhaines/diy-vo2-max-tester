# 10. Roadmap, risks and open decisions

> **Superseded on 19 December 2026 by the [VO2MAX 3000 build plan](../designs/2-box.md)**: its staged tests replace the £180 experiment and the roadmap. The risk register still applies.

## The cheapest useful experiment

**Question: can an affordable galvanic cell hold ±0.05 vol% in warm, humid gas?** Oxygen is the largest controllable error and the least proven part. If the answer is no, no chamber, valve or software can rescue the design.

| Item | Cost |
|---|---|
| [AO2 CiTiceL](https://dfimg.dfrobot.com/nobody/wiki/c5b6e77ef61f18172ffda4a2e4ebec19.pdf) cell | £48.75 |
| NAU7802 converter | £5.60 |
| Pico 2 W | £6.70 |
| BME280 | £14.00 |
| Small vacuum-rated vessel with gauge and hand pump | £45 estimate |
| Heater, insulation and independent thermal cut-out for the cell block and gas line | £35 estimate |
| USB battery to run block and logger inside the vessel | £10 estimate |
| USB air pump, humidifier bottle, thermometer, tubing | £15 estimate |
| **Total** | **about £180** |

**Why the AO2 first:** its datasheet states a 0.5 to 2.0 bar operating range, a linear 0 to 100% response and under 0.1% oxygen-equivalent error in 16% CO₂ [maker]. The R-17 sheet gives no pressure range. If the AO2 fails on drift alone, repeat with an R-17S1 (£73.20) before giving up. Keep the SEN0322 out of the vacuum test: its cell is rated to atmosphere ±10%.

1. **Drift.** Hold the cell block at 36 °C. Log two hours in room air, with pressure and humidity. Repeat on another day.
2. **Straight line.** Put block, barometer, battery and logger together inside the vessel and read them over Wi-Fi, so no wire has to pass through the wall and front and back of the cell see the same pressure. Lower it slowly from 1,000 to 800 hPa in steps and back, waiting for temperature to settle. Oxygen stays at 20.9% but its partial pressure falls to that of 16.7%. The barometer chip gives the true value to about 0.02 vol%. No gas cylinder is needed.
3. **Water.** Bubble room air through water at 20, 28 and 33 °C, warmed by topping up from a kettle and read with the thermometer, then through a warmed line to the 36 °C block. The gas must stay warmer than the water or it condenses, which the cell does not allow. The right answer is always 20.9%. Against room air at 20 °C and 50% humidity the uncorrected reading should fall by about 0.2 to 0.8 vol%, and the correction should remove it.

Pass marks are in [file 7](07-validation-and-safety.md). All parts are reused in design B. Step 3 is the weakest: 1 °C and 3% humidity error together are worth about 0.07 vol%, close to the pass mark, so check the humidity chip against a salt reference, and replace the BME280 with an SHT4x type if it misses by more than 1%. The pressure method assumes the cell responds to partial pressure and does not flex, so a nitrogen mixture must confirm it at stage 2. Nobody breathes through, or into, any of this.

Doing the same humid-air step with a SEN0322 would also settle how large the published designs' water error really is.

## Roadmap

| Stage | Added spend | Running total | Exit if |
|---|---|---|---|
| Now: book one lab test on a bike, in parallel | £30 to £244 | separate | |
| 0. Oxygen cell | £180 | £180 | Cell cannot hold ±0.05 vol% |
| 1. Flow, syringe borrowed or bought | about £60, or £395 | £240 to £575 | Error over 1% or depends on speed |
| 2 to 4. Chamber, nitrogen, blower, humidifier, valves, pulsing flow | about £490 | £730 to £1,065 | Whole system outside ±5% |
| Certified gas check, with 5% CO₂ | £300 | £1,030 to £1,365 | Oxygen disagrees by more than 0.05 vol% |
| 5. Breathing circuit, **on the bench only** | about £185, or £625 with the 2700 valve | £1,215 to £1,990 | Resistance, leak or valve limits missed |
| **Gate: independent safety assessment** | unknown | | Not accepted |
| 6 to 7. Supervised reference and repeatability | lab fee | | Outside ±5%, or rider variation over 5% |

Stage sums are rounded up and allow some rework, so they exceed the parts table slightly.

Software order: raw logger, then offline calculation using the [tested equations](../simulation/vo2sim/physics.py), then session report with uncertainty. Zwift and Bluetooth come last. FIT import moves earlier, because the [lactate report](../docs/lactate.md) needs power and heart rate and can be built before the box.

## Risk register

| Risk | Likelihood | Impact | Response |
|---|---|---|---|
| Galvanic cell drifts or is not linear | Medium | Ends the build | Stage 0 first |
| No independent circuit assessor | **High** | No wearable use | Ask before stage 1. Bench instrument still has value |
| Valve resistance too high with cheap parts | Medium | +£441 | Stage 5 before any purchase of masks |
| Nitrogen flow not known well enough | Low | Stage 3 proves nothing | Weigh the cylinder, use ten-minute points |
| Room oxygen falls during a test | **High** without ventilation | Reads several percent high | Measure inlet air before, during and after |
| Inhaling through a printed meter refused | Medium | Redesign | Move the meter to the chamber outlet |
| Simulation budgets optimistic | Medium | Error nearer 5 to 8% | Replace each budget with bench data after its stage |
| Reused code carries GPL terms, or none | Low | Licence breach | Write fresh. Borrow ideas and cite them |
| Costs creep past a lab-test habit | High | Poor value | Stop rule at every stage |
| Anyone treats results as medical | Low | Harm | State that it is not a medical device |

## Decisions for the owner

1. **Is the build itself wanted?** If not, take the lab route and stop here.
2. **Approve stage 0, about £180?** Nothing else needs approval yet.
3. **Who could assess a breathing circuit, and might a university lab lend a syringe?** One enquiry can answer both, and the answer matters more than any part choice.

## What still needs physical proof

- Galvanic cell drift, linearity and humidity correction. **Unknown.**
- Discharge coefficient of the 26/21 mm Venturi across 10 to 800 L/min. **Unknown.**
- Mixing inside a 6 L box with real breath pulses. **Calculated only.**
- Resistance, back-leak and wet behaviour of cheap valves. **Unknown.**
- Humidity actually present at the cell in published mask designs. **Assumed saturated.**
- Whole-system accuracy. **Predicted only.**
- This rider's own day-to-day variation. **Assumed 3%.**
- UK price and availability of a circuit assessment, and 16% oxygen mixture at ±0.05 vol%. **Not confirmed.**

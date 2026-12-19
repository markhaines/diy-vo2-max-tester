# 10. Roadmap, risks and open decisions

## The cheapest useful experiment

**Question: can an affordable galvanic cell hold ±0.05 vol% in warm, humid gas?** Oxygen is the largest controllable error and the least proven part. If the answer is no, no chamber, valve or software can rescue the design.

| Item | Cost |
|---|---|
| R-17 type cell | £73.20 |
| NAU7802 converter | £5.60 |
| Pico 2 W | £6.70 |
| BME280 | £14.00 |
| Sealed jar, hand vacuum pump, aquarium bubbler, tubing | £35 estimate |
| **Total** | **about £135** |

1. **Drift.** Log two hours at constant temperature in room air, with pressure and humidity. Repeat on another day.
2. **Straight line.** Lower the sealed jar from 1,000 to 800 hPa in steps and back. Oxygen stays at 20.9% but its partial pressure falls to that of 16.7%. The barometer chip gives the true value to about 0.02 vol%. No gas cylinder is needed.
3. **Water.** Bubble room air through water at 20, 28 and 35 °C to the cell. The right answer is always 20.9%. The uncorrected reading should fall by 0.2 to 1.0 vol%, and the correction should remove it.

Pass marks are in [file 7](07-validation-and-safety.md). All parts are reused in design B. Confirm the cell's permitted pressure range with the supplier first. The pressure method assumes the cell responds to partial pressure and does not flex, so a nitrogen mixture must confirm it at stage 2. Nobody breathes through, or into, any of this.

Doing the same humid-air step with a SEN0322 would also settle how large the published designs' water error really is.

## Roadmap

| Stage | Added spend | Running total | Exit if |
|---|---|---|---|
| Now: book one lab test on a bike, in parallel | £30 to £165 | separate | |
| 0. Oxygen cell | £135 | £135 | Cell cannot hold ±0.05 vol% |
| 1. Flow, syringe borrowed or bought | about £50, or £385 | £185 to £520 | Error over 1% or depends on speed |
| 2 to 4. Chamber, nitrogen, pulsing flow | about £370 | £555 to £890 | Whole system outside ±5% |
| Certified oxygen check | £250 | £805 to £1,140 | Disagrees by more than 0.05 vol% |
| 5. Breathing circuit, **on the bench only** | about £100, or £540 with the 2700 valve | £905 to £1,680 | Resistance, leak or valve limits missed |
| **Gate: independent safety assessment** | unknown | | Not accepted |
| 6 to 7. Supervised reference and repeatability | lab fee | | Outside ±5%, or rider variation over 5% |

Stage sums are rounded up and allow some rework, so they exceed the parts table slightly.

Software order: raw logger, then offline calculation using the [tested equations](../../simulation/vo2sim/physics.py), then session report with uncertainty. Zwift, Bluetooth and FIT come last.

## Risk register

| Risk | Likelihood | Impact | Response |
|---|---|---|---|
| Galvanic cell drifts or is not linear | Medium | Ends the build | Stage 0 first |
| No independent circuit assessor | **High** | No wearable use | Ask before stage 1. Bench instrument still has value |
| Valve resistance too high with cheap parts | Medium | +£441 | Stage 5 before any purchase of masks |
| Nitrogen flow meter not accurate enough | Medium | Stage 3 proves nothing | Check it by timed displacement |
| Inhaling through a printed meter refused | Medium | Redesign | Move the meter to the chamber outlet |
| Simulation budgets optimistic | Medium | Error nearer 5 to 8% | Replace each budget with bench data after its stage |
| Reused code carries GPL terms, or none | Low | Licence breach | Write fresh. Borrow ideas and cite them |
| Costs creep past a lab-test habit | High | Poor value | Stop rule at every stage |
| Anyone treats results as medical | Low | Harm | State that it is not a medical device |

## Decisions for the owner

1. **Is the build itself wanted?** If not, take the lab route and stop here.
2. **Approve stage 0, about £135?** Nothing else needs approval yet.
3. **Who could assess a breathing circuit, and might a university lab lend a syringe?** One enquiry can answer both, and the answer matters more than any part choice.

## What still needs physical proof

- Galvanic cell drift, linearity and humidity correction. **Unknown.**
- Discharge coefficient of the 26/21 mm Venturi across 10 to 800 L/min. **Unknown.**
- Mixing inside a 6 L box with real breath pulses. **Calculated only.**
- Resistance, back-leak and wet behaviour of cheap valves. **Unknown.**
- Humidity actually present at the cell in published mask designs. **Assumed saturated.**
- Whole-system accuracy. **Predicted only.**
- This rider's own day-to-day variation. **Assumed 3%.**
- UK price and availability of a circuit assessment, nitrogen flow meter and 16% oxygen mixture at ±0.05 vol%. **Not confirmed.**

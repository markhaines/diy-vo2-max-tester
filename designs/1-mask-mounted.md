# Design 1: Sensors on the Mask

**The original idea, about £174 in parts.** The rider wears everything. Exhaled air passes through a printed tube on the mask, where an oxygen sensor and a pressure sensor read it. This is how [the video that started the project](https://www.youtube.com/watch?v=hLO0U-6P9Ow) and most other home builds work.

**Status: costed and simulated, with no drawings of our own.** Nothing built. [Compare it with the box](../docs/options.md).

## Which "Original" This Means

| Version | Can it be built today? | Verdict |
|---|---|---|
| The build the video links to, by [Rabbitcreek](https://www.instructables.com/Accurate-VO2-Max-for-Zwift-and-Strava/) | No. Its flow sensor is discontinued | Of historical interest |
| [Zanppa](https://github.com/zanppa/VO2Max), as published, £120 to £150 | Yes. Print files, circuit board and code are all public | **Do not trust its numbers.** Predicted to read 18 to 38% high at peak |
| **This design:** the same layout with the known faults fixed | Needs new code and a changed housing | The fair version to compare with the box |

## How It Works

1. Fresh air enters the mask through one valve and leaves through the other.
2. Exhaled air passes a narrowing in a printed tube. The pressure drop gives the flow.
3. An oxygen module in the same tube reads the breath as it passes.
4. A humidity and pressure sensor beside it allows the water correction that the published versions lack.
5. A Pico sends raw readings to a computer, which does the maths.

## What Has to Be Fixed

| Fault in the published design | Effect | Fix |
|---|---|---|
| Nothing corrects for water vapour | Reads 7 to 17% high | Humidity sensor beside the oxygen sensor |
| Syringe calibration absorbs a gas correction | Adds 19.5% | Calibrate raw volume, convert afterwards |
| Room-air reference can only rise | Noise pushes readings up | Read room air before and after each session |
| 19 mm throat puts hard breaths close to the flow sensor's limit | Peaks can be cut off | Open the throat to 21 mm |

[Full code audit](../research/05-maths-and-firmware-audit.md).

## Parts and Cost

Line by line in [parts.csv](../costs/parts.csv), column `mask`.

| Group | £ |
|---|---|
| Oxygen module, SEN0322 | 48.55 |
| Flow pressure sensor, SDP801 | 32.92 |
| Humidity and pressure sensor | 10.00 |
| Pico 2 W | 6.70 |
| Mask, harness, tee and two valves | 35.89 |
| Printing, fittings, wiring and bench supplies, estimated | 25.00 |
| Delivery, estimated | 15.00 |
| **Total** | **174.06** |

This assumes a computer is nearby. A battery and screen for use away from the bike would add to it.

## Predicted Performance [sim]

At 70% effort:

| Version | Reads high by | Typical error | Test-to-test spread |
|---|---|---|---|
| Fixed, as costed | 4.0% | 8.4% | 4.1% |
| No water correction, like the published ones | 16.4% | 18.0% | 4.1% |
| Fixed, with the box's better oxygen cell | 4.9% | 6.9% | 2.8% |

The uncorrected version reads about 20% high at peak. The video's home reading was about 21% high against a lab, so the two agree. That supports the water explanation without proving it.

## Good Points

- Fewest parts and lowest cost.
- No hose or box to manage. It could be used off the bike.
- Print files and code exist to borrow from.
- The video suggests it can follow a trend within one session once scaled to a lab result.

## Weaknesses

- **Warm, wet breath hits the sensors.** One German builder saw implausible CO₂ readings when humidity at the mask reached 100%.
- **The oxygen module is coarse.** One step of its reading is worth 3 to 5% of VO₂.
- **It has to match each oxygen reading to the right part of a breath,** with a sensor slower than the breath.
- Weight and wires on the face at maximal effort.
- **A poor place for CO₂.** A cheap thermal sensor needs steady temperature and no condensation. A mask offers neither.
- The same [independent safety assessment](../research/07-validation-and-safety.md) is needed before anyone wears it.

## If You Choose This One

Buy the mask set first (about £36), measure it, then design the housing around it. Use the better oxygen cell if it will fit: it cuts the predicted error from 8.4% to 6.9% for roughly £10 more in parts, plug and delivery.

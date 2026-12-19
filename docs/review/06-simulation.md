# 6. Simulation

**These are predictions from assumed error budgets, not measurements of hardware.** They are good for ranking designs and finding what matters. They are not evidence that a finished unit will reach these figures.

## Run it

```sh
cd simulation
uv run pytest                          # 13 tests, seconds
uv run python fit_reference_curves.py  # optional: downloads and fits the public data
uv run python run.py                   # about three minutes, writes results/
uv run python decision.py
```

Seeds are fixed. Code: [simulation](../../simulation). Results: [simulation/results](../../simulation/results).

## What is real, simulated and assumed

| Kind | Content |
|---|---|
| **Real** | Breath-by-breath data from [992 maximal treadmill tests](https://doi.org/10.13026/7ezk-j442) (Málaga, CC BY-NC-SA 4.0) and [18 cycling ramps](https://doi.org/10.13026/2qs3-kh43) (ACTES, ODC-By). Raw files are downloaded, never redistributed here. Only fitted curves are stored |
| **Simulated** | Breath waveforms at 100 Hz for one rider: rest, stages at 40, 55 and 70%, a 25 W/min ramp to 3.6 L/min. Gas transport, mixing, sensor response, all calculations |
| **Assumed** | Every error budget in [designs.py](../../simulation/vo2sim/designs.py), each marked datasheet, literature, calculation or judgement. **Most are judgement** |

Every architecture receives identical breaths. An error-free instrument recovers the true value within 0.2%, which is the main test that the code is right.

Errors have two parts. **Build errors** stay with the instrument, bias the absolute number and cancel when one person is followed on one device. **Session errors** are new every test and limit tracking.

## Results at peak, 3.6 L/min

1,000 runs per design. Units for an 80 kg rider, a round number chosen for conversion.

| Design | Error, RMS | L/min | ml/kg/min | Central 95% | Test-to-test SD |
|---|---|---|---|---|---|
| On the mask, SEN0322, **corrected** maths | 8.3% | 0.30 | 3.7 | -9 to +18% | 4.1% |
| DIY breath-by-breath, fast sensors | 4.8% | 0.17 | 2.2 | -10 to +8% | 4.1% |
| A: chamber, outlet meter, oxygen only | 3.8% | 0.14 | 1.7 | -7 to +8% | 2.3% |
| B without CO₂: inlet meter, spanned oxygen | 2.8% | 0.10 | 1.3 | -5 to +6% | 1.9% |
| B with thermal CO₂ | 2.7% | 0.10 | 1.2 | -5 to +6% | 1.7% |
| B with calibrated infrared CO₂ | 2.4% | 0.09 | 1.1 | -5 to +5% | 1.5% |
| C: dried sample, certified gases | 1.6% | 0.06 | 0.7 | -3 to +4% | 1.0% |

![Error distribution by architecture](../../simulation/results/architectures.png)

Read against [real commercial carts](02-commercial-systems.md), which averaged 4.4% absolute error in service, the figures for B and C look optimistic. The model has no operator mistakes, no ageing, no water droplets and no valve faults. **Treat them as the best the design can do, and expect 5% until a whole-system test says otherwise.**

## What dominates

One error at a time, design B with CO₂, SD at peak:

| Source | Absolute | Test to test |
|---|---|---|
| Oxygen calibration | 1.4% | 0.8% |
| Flow calibration | 1.3% | 0.8% |
| Flow coefficient at other speeds | 0.8% | 0 |
| Oxygen drift in the session | 0.7% | 0.8% |
| Leak | 0.6% | 0.6% |
| Humidity reading at the cell | 0.5% | 0.3% |
| CO₂ calibration | 0.4% | 0.3% |

Without CO₂, the assumed RER becomes the largest item at about 2.5%. Oxygen comes first, flow second.

![Chamber size and timing](../../simulation/results/sweeps.png)

## Accuracy bought per pound

One change to design A at a time. Sampling noise is about ±0.1 percentage points.

| Change | Cost | Peak RMS error | Points gained per £100 |
|---|---|---|---|
| Design A as drawn | | 3.8% | |
| Swap in the SEN0322 | -£25 | 6.1% | a false economy |
| Meter moved to the inlet | £0 | 3.6% | free |
| Nitrogen rig plus certified oxygen check | £450 | 3.1% | 0.15 |
| Own syringe, used every session | £335 | 3.6% | 0.05 |
| Thermal CO₂ | £61 | 4.1% | none |
| Infrared CO₂ and gas | £496 | 3.8% | none |

Two lessons. **Buying CO₂ before oxygen is accurate makes the VO₂ figure no better, and possibly worse.** And after the basic design is right, each further £100 buys very little accuracy. Calibration equipment earns its cost mainly as proof.

## Tracking fitness: biology sets the limit

The smallest change that one test before and one after can show with 95% confidence, adding normal day-to-day variation of 3%:

| Design | One test each side | Three tests each side |
|---|---|---|
| Mask-mounted | 14.2% | 8.2% |
| A | 10.5% | 6.0% |
| B without CO₂ | 9.9% | 5.7% |
| B with CO₂ | 9.3% | 5.4% |
| C | 8.8% | 5.1% |

Going from A to C roughly quadruples the cost and improves detection by under two points. Tripling the number of tests improves it by more than four. See [file 7](07-validation-and-safety.md) for the evidence on biological variation, which ranges from about 1 to 8%.

## Limits of the model

- The reference physiology near maximum is from treadmill running. Cycling data were only 18 teenage athletes.
- Regular synthetic breathing. Real breath patterns were replayed for 60 tests, error-free, as a check on sampling bias only: 0.7 to 0.8% for the chamber designs and 5.7% for the mask design.
- First-order sensor response, perfect stirring, no condensation physics.
- The stock Zanppa comparison assumes saturated gas at the cell.
- Errors are independent and normal or half-normal. Real faults, such as a stuck valve, are not.

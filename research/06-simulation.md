# 6. Simulation

**These are predictions from assumed error budgets, not measurements of hardware.** They are good for ranking designs and finding what matters. They are not evidence that a finished unit will reach these figures.

## Run it

```sh
cd simulation
uv run pytest                          # 15 tests, seconds
uv run python fit_reference_curves.py  # optional: downloads and fits the public data
uv run python run.py                   # about three minutes, writes results/
uv run python decision.py
uv run python budget.py                # designs 1 and 2
uv run python co2.py                   # design 3, the box with CO2
```

Seeds are fixed. Code: [simulation](../simulation). Results: [simulation/results](../simulation/results).

## What is real, simulated and assumed

| Kind | Content |
|---|---|
| **Real** | Breath-by-breath data from [992 maximal treadmill tests](https://doi.org/10.13026/7ezk-j442) (Málaga, CC BY-NC-SA 4.0) and [18 cycling ramps](https://doi.org/10.13026/2qs3-kh43) (ACTES, ODC-By). Raw files are downloaded, never redistributed here. Only fitted curves are stored |
| **Simulated** | Breath waveforms at 100 Hz for one rider: rest, stages at 40, 55 and 70%, a 25 W/min ramp to 3.6 L/min. Gas transport, mixing, sensor response, all calculations |
| **Assumed** | Every error budget in [designs.py](../simulation/vo2sim/designs.py), each marked datasheet, literature, calculation or judgement. **Most are judgement** |

Every architecture receives identical breaths. An ideal instrument with a very large chamber recovers the true value within 0.2%, which is the main test that the code is right. A real 6 L chamber with a lagging cell keeps a small bias of its own: design A reads -0.8 to +0.9% with every error set to zero.

Errors have two parts. **Build errors** stay with the instrument, bias the absolute number and cancel when one person is followed on one device. **Session errors** are new every test and limit tracking.

## Results at peak, 3.6 L/min

1,000 runs per design. Units for an 80 kg rider, a round number chosen for conversion.

| Design | Error, RMS | L/min | ml/kg/min | Central 95% | Test-to-test SD |
|---|---|---|---|---|---|
| On the mask, SEN0322, **corrected** maths | 8.2% | 0.30 | 3.7 | -10 to +19% | 4.5% |
| On the mask, with design A's cell and climate sensing | 6.0% | 0.22 | 2.7 | -4 to +13% | 2.6% |
| DIY breath-by-breath, fast sensors | 5.1% | 0.18 | 2.3 | -10 to +9% | 4.1% |
| A: chamber, outlet meter, oxygen only | 4.0% | 0.14 | 1.8 | -8 to +8% | 2.4% |
| B without CO₂: inlet meter, spanned oxygen | 3.0% | 0.11 | 1.3 | -6 to +6% | 2.0% |
| B with thermal CO₂ | 2.8% | 0.10 | 1.3 | -6 to +5% | 1.9% |
| B with calibrated infrared CO₂ | 2.5% | 0.09 | 1.1 | -5 to +5% | 1.7% |
| C: dried sample, certified gases | 1.7% | 0.06 | 0.8 | -3 to +4% | 1.2% |

![Error distribution by architecture](../simulation/results/architectures.png)

**The mask rows need care.** The first carries a worse sensor than A. The second is the fair comparison: same repeatability, plus 4.2% bias. That bias assumes the tube holds end-of-breath gas while the rider inhales. If it holds mixed gas the bias is about -3%.

Read against [real commercial carts](02-commercial-systems.md), which averaged 4.4% absolute error in service, the figures for B and C look optimistic. The model has no operator mistakes, no ageing, no water droplets and no valve faults. **Treat them as the best the design can do, and expect 5% until a whole-system test says otherwise.**

## What dominates

One error at a time, design B with CO₂, SD at peak:

| Source | Absolute | Test to test |
|---|---|---|
| Oxygen calibration | 1.4% | 0.8% |
| Flow calibration | 1.3% | 0.8% |
| Oxygen drift in the session | 0.8% | 0.8% |
| Flow coefficient at other speeds | 0.8% | 0 |
| Leak | 0.6% | 0.6% |
| Room oxygen, after measuring it before and after | 0.5% | 0.4% |
| Humidity reading at the cell | 0.5% | 0.3% |
| CO₂ calibration | 0.4% | 0.3% |

Without CO₂, the assumed RER becomes the largest item at about 2.0%. Then flow, then oxygen. **If room oxygen were not measured it would beat them all**, at about 5% in a sealed 30 m³ room.

![Chamber size and timing](../simulation/results/sweeps.png)

## Accuracy bought per pound

One change to design A at a time. Sampling noise is about ±0.1 percentage points.

| Change | Cost | Peak RMS error | Test-to-test SD | RMS points gained per £100 |
|---|---|---|---|---|
| Design A as drawn | | 4.0% | 2.4% | |
| Swap in the SEN0322 | -£25 | 6.4% | 3.9% | a false economy |
| Halve the leak | £0 | 4.0% | 2.4% | within noise |
| Meter moved to the inlet | £0 | 3.8% | 2.2% | free |
| Nitrogen rig plus certified oxygen check | £540 | 3.3% | 2.3% | 0.14 |
| Own syringe, used every session | £335 | 3.8% | 2.4% | 0.06 |
| Thermal CO₂ | £61 | 4.2% | 2.3% | none |
| Infrared CO₂ and gas | £546 | 4.0% | **2.1%** | none |

Two lessons. **Buying CO₂ before oxygen is accurate does not improve the absolute figure.** Infrared CO₂ is the best single purchase for repeatability, but biology hides most of that gain. And after the basic design is right, each further £100 buys very little accuracy. Calibration equipment earns its cost mainly as proof.

## Tracking fitness: biology sets the limit

The smallest change that one test before and one after can show with 95% confidence, adding normal day-to-day variation of 3%:

| Design | One test each side | Three tests each side |
|---|---|---|
| Mask-mounted, SEN0322 | 15.1% | 8.7% |
| Mask-mounted, A's sensors | 11.1% | 6.4% |
| A | 10.7% | 6.2% |
| B without CO₂ | 10.0% | 5.8% |
| B with CO₂ | 9.6% | 5.5% |
| C | 9.0% | 5.2% |

Going from A to C roughly quadruples the cost and improves detection by under two points. Tripling the number of tests improves it by more than four. See [file 7](07-validation-and-safety.md) for the evidence on biological variation, which ranges from about 1 to 8%.

## Limits of the model

- The reference physiology near maximum is from treadmill running. Cycling data were only 18 teenage athletes.
- Regular synthetic breathing. Real breath patterns were replayed for 60 tests, error-free, as a check on sampling bias only: a median of about +1% for the chamber designs and +5.5% (3.7 to 10.8%) for the mask design.
- First-order sensor response, perfect stirring, no condensation physics.
- The stock Zanppa comparison assumes saturated gas at the cell.
- The designs assume RER from the same typical curve the synthetic rider follows, with ±0.12 spread. A single fixed RER would add about 4.4% at peak.
- Most of the gap between A and B is the judged benefit of spanning the oxygen cell. The case for B rests on proof, not on this ranking.
- Room oxygen assumes full mixing. No delay is modelled in the sample line.
- Errors are independent and normal or half-normal. Real faults, such as a stuck valve, are not.

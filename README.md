# DIY VO₂ Max Tester

Can a home-built instrument track changes in oxygen uptake on an indoor bike?

**Keep [Zanppa](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/README.md) as the bench reference. Hold the parts order.** Its pressure sensor fits a documented manifold and the firmware is available. For a stationary bike, compare the compact design with a [separate analyser](docs/design-review.md#a-separate-analyser-for-indoor-cycling) that measures mixed exhaled gas. Reserve space for [CO₂ sensing](docs/design-review.md#who-has-measured-carbon-dioxide) once the sampling method works.

[Design review](docs/design-review.md) · [Mask fit and UK parts](docs/parts-and-fit.md) · [Original video and sourcing notes](https://github.com/markhaines/diy-vo2-max-tester/blob/45970792cbf3b1eac05b49e57e4160cdef1b4ce1/README.md)

## Before Buying Anything

1. Check access to calibrated flow equipment, reference gases and an independent assessment of the breathing circuit. The three sensors alone cost about £87 including UK VAT.
2. Reproduce the firmware build. Test the calculation with unequal breaths and missing samples. The [worked example](docs/design-review.md#two-calculations-need-checking-before-any-order) gives two different answers for the same four litres.
3. Check the [VacuMed KM400 exhaust and Sporting Edge kit](docs/parts-and-fit.md#which-mask-to-investigate-first) for [reuse](docs/parts-and-fit.md#what-can-be-reused) and fit before designing an adapter. The [3M HF-300 filter thread](docs/parts-and-fit.md#why-the-3m-hf-300-does-not-fit-the-plan) carries incoming air. The meter needs exhaled air.

## Project Status

Research only, reviewed 19 December 2026. No hardware has been validated here. Keep prototypes off the face. The [Matluck v0.8 mock-up](https://github.com/matluck/VO2Max_v2/blob/6cd449090b0bedcc29ae1ede677e926686eb643c/models/prototypes/v0.8/README.md) deliberately blocks the airway. Use a supervised exercise lab for a maximal test.

# DIY VO₂ Max Tester

> **The [whole-system review](docs/review/README.md) is the current advice.** For a VO₂max number and progress, use a yearly lab test and a power meter. If building, do not build Zanppa unchanged: start with one bench test of the oxygen cell. This replaces the recommendation below.

Can a home-built instrument track changes in oxygen uptake on an indoor bike?

**Keep [Zanppa](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/README.md) as the bench reference. Hold the parts order.** Its pressure sensor fits a documented manifold and the firmware is available. The open question is whether the oxygen sensor sees a representative sample of all the air leaving the mask.

[Design review](docs/design-review.md) · [Mask fit and UK parts](docs/parts-and-fit.md) · [Original video and sourcing notes](https://github.com/markhaines/diy-vo2-max-tester/blob/45970792cbf3b1eac05b49e57e4160cdef1b4ce1/README.md)

## Before Buying Anything

1. Check access to calibrated flow equipment, reference gases and an independent assessment of the breathing circuit. The three sensors alone cost about £87 including UK VAT.
2. Reproduce the firmware build. Test the calculation with unequal breaths and missing samples. The [worked example](docs/design-review.md#two-calculations-need-checking-before-any-order) gives two different answers for the same four litres.
3. Resolve the mask interface. The [3M HF-300 filter thread](docs/parts-and-fit.md#why-the-3m-hf-300-does-not-fit-the-plan) carries incoming air. The meter needs exhaled air.

## Project Status

Research only, reviewed 19 December 2026. No hardware has been validated here. Keep prototypes off the face. The [Matluck v0.8 mock-up](https://github.com/matluck/VO2Max_v2/blob/6cd449090b0bedcc29ae1ede677e926686eb643c/models/prototypes/v0.8/README.md) deliberately blocks the airway. Use a supervised exercise lab for a maximal test.

# 9. Decision

## Recommendation

**Develop our own architecture, borrowing proven pieces, and approve only its £135 first experiment now.** Do not build Zanppa unchanged. Do not order a mask, valve, syringe, gas or CO₂ sensor yet.

**If the aim is only a trustworthy VO₂max and a sense of progress, do not build.** A lab test twice a year plus the power meter is cheaper, safer and more certain. A home analyser earns its place only for frequent measurements, for finding out why performance changed, or because building it is itself wanted.

Confidence [judgement]: 90% that Zanppa should not be built unchanged. 85% that a mixing chamber suits a fixed bike better than sensors on the mask. 75% that design B beats A and C for this use. **About 50 to 60% that a careful home build of B would pass ±5% on the whole-system test.** The last figure is why the plan is staged.

## The five possible conclusions

| Conclusion | Verdict |
|---|---|
| Build an existing project largely unchanged | **No.** The most complete one reads an estimated 11 to 38% high and cannot reveal it |
| Adopt a different existing design | **No.** The right layout has no published files. COBRA is patented and unpublished as a build |
| Combine parts of several | Part of the answer: Venturi geometry, raw logging, two-gas equation, warmed chamber |
| **Develop our own** | **Yes, gated.** Inlet meter, 6 L chamber, conditioned galvanic cell, calculation on a computer |
| Abandon or reconsider | **The default if stage 0 or stage 3 fails.** Also right today if only an occasional number is wanted |

## Why B, and not A or C

- **Against A.** A costs half as much and would track almost as well: 10.5% against 9.9% detectable change. But A cannot show that its VO₂ is right. The target is actual VO₂, and 57 commercial carts show that passing separate calibrations is not proof. B adds the nitrogen rig that supplies it.
- **Against C.** C adds about £1,370 to B. It improves detectable change by about one percentage point, because biology dominates.
- **CO₂** is designed in and left out. It moves peak error from 2.8% to 2.4% for £246 plus gas, and only once oxygen is accurate. Add it later for RER.

## What I would personally build

Design B without CO₂, in this order: oxygen cell block, Venturi, chamber, nitrogen rig, and only then, after the independent assessment, the breathing circuit. I would book one lab test on a bike now, because its result is useful whatever happens to the build. **Full cost £1,172, or about £840 with a borrowed syringe.** I would stop at the first failed stage.

## Decision matrix

Scores 1 (poor) to 5 (good), all judgement. Weights in the "balanced" column add to 100.

| Criterion | Weight | Zanppa as is | Zanppa fixed | A | B | C | Breath-by-breath | Calibre | VO2 Master | Used cart | Lab, twice a year |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Absolute accuracy | 20 | 1 | 2 | 3 | 4 | 4 | 2 | 2 | 3 | 3 | 4 |
| Repeatability | 20 | 1 | 2 | 4 | 4 | 5 | 2 | 2 | 3 | 3 | 3 |
| Five-year cost | 15 | 5 | 5 | 4 | 3 | 2 | 2 | 4 | 1 | 3 | 4 |
| Can be verified | 15 | 1 | 2 | 3 | 5 | 5 | 3 | 1 | 2 | 3 | 4 |
| Safety | 10 | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 5 |
| Frequent use | 10 | 4 | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 4 | 1 |
| Low effort | 10 | 3 | 2 | 2 | 1 | 1 | 1 | 5 | 5 | 2 | 5 |

Result under different priorities, top three and then Zanppa:

| Priority | First | Second | Third | Zanppa as is |
|---|---|---|---|---|
| Balanced | Lab 3.70 | C 3.65 | B 3.60 | 2.20 |
| Cheapest | Lab 3.90 | A 3.45 | B 3.35 | 2.85 |
| Best tracking | C 4.05 | B 3.80 | A 3.55 | 2.05 |
| Best absolute value | C 4.05 | B 3.95 | Lab 3.85 | 1.55 |
| Least effort | Lab 3.95 | VO2 Master 3.60 | Calibre 3.50 | 2.40 |
| Enjoys building | C 4.05 | B 3.95 | Lab 3.55 | 2.00 |

**The matrix does not pick a clear winner, and that is an honest result.** In 20,000 trials with every score moved by up to one point and the weights varied, the lab came first in 35%, B in 23%, C in 22% and A in 10%. C edges B in the table because a five-point scale rounds a £1,370 difference down to one point. B is preferred over C on that judgement, not on the matrix. The robust conclusions are that **lab tests are a real competitor and the mask-mounted designs are not**.

## Evidence against this recommendation

- Calibre passed on a simulator and then failed on people. Design B could do the same: no bench test reproduces a sweating, moving rider.
- Fully calibrated professional carts miss 5% more than a quarter of the time. A home build should not expect to beat them.
- No one has published a linearity test of a hobby oxygen cell in this range.
- The error budgets behind B's 2.8% are mostly judgement. If each were twice as large, B would be near 6%.
- The German builder's chamber analyser, the closest relative, read about 2.90 L/min at 265 W, perhaps 12% below a normal estimate. Cause unknown.
- A safety assessor may refuse an inlet meter, or any home-made circuit. Then the project ends as a bench instrument.

## What would change my mind

| New fact | New decision |
|---|---|
| Stage 0 fails | Stop building. Lab tests and power |
| Stage 0 passes, but no assessor can be found | Do not go past stage 3 |
| A university lends a syringe and allows a side-by-side test | Build becomes much more attractive: about £840 and a real reference |
| Independent human validation of new Calibre or OpenSpiro units within ±5% | Buy, do not build |
| A working used cart with licence, proved on gas, under about £800 | Buy it, then test it with the nitrogen rig |
| Fewer than about ten measurements a year wanted | Lab tests |
| Portability becomes important | Reconsider proportional sampling, after patent advice |

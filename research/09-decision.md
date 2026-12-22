# 9. Decision

> **Superseded on 19 December 2026 by the [VO2MAX 3000 build plan](../designs/2-box.md)**: the owner wants the build itself, within £200. The matrix and the evidence against building still apply.

## Recommendation

**If the aim is a trustworthy VO₂max and a sense of progress, do not build.** One lab test a year gives the absolute number, to about 4 to 6%. The power meter shows progress. Together they are cheaper than design B, safer and more certain, and they lead the matrix below.

**If frequent measurements of real VO₂ are wanted, or the build itself is, develop our own architecture from proven pieces, and approve only its first experiment now, about £180.** Do not build Zanppa unchanged. Do not order a mask, valve, syringe, gas or CO₂ sensor yet.

Confidence [judgement]: 90% that Zanppa should not be built unchanged. 80% that a mixing chamber suits a fixed bike better than sensors on the mask. 65% that B is a better starting point than A or C. **About 50% that a careful home build of B would pass ±5% on the whole-system test.** The last figure is why the plan is staged.

## The five possible conclusions

| Conclusion | Verdict |
|---|---|
| Build an existing project largely unchanged | **No.** The most complete one reads an estimated 11 to 38% high, depending on effort and calibration, and cannot reveal it |
| Adopt a different existing design | **No.** The right layout has no published files. COBRA is patented and unpublished as a build |
| Combine parts of several | Part of the answer: Venturi geometry, raw logging, two-gas equation, warmed chamber |
| **Develop our own** | **Yes, gated.** Inlet meter, 6 L chamber, conditioned galvanic cell that also samples room air, calculation on a computer |
| Abandon or reconsider | **Right today if only an occasional number and progress are wanted.** The default if stage 0 or stage 3 fails |

## Why B, and not A or C

- **Against A.** A costs half as much and would track almost as well: 10.7% against 10.0% detectable change. But A cannot show that its VO₂ is right. The target is actual VO₂, and 57 commercial systems show that passing separate calibrations is not proof. B adds the nitrogen rig that supplies it.
- **Against C.** C adds about £1,345 to B. It improves detectable change by about one percentage point, because biology dominates.
- **CO₂** is designed in and left out. It moves peak error from 3.0% to 2.5% for £246, and only once oxygen is accurate. Add it later for RER.

## What I would personally build

If I wanted only the number, nothing: I would book the lab. If I wanted the instrument, design B without CO₂, in this order: oxygen cell block, Venturi, chamber, nitrogen rig, and only then, after the independent assessment, the breathing circuit. I would book one lab test on a bike now, because its result is useful whatever happens to the build. **Full cost £1,403, or about £1,070 with a borrowed syringe.** I would stop at the first failed stage.

## Decision matrix

Scores 1 (poor) to 5 (good), all judgement. Weights in the "balanced" column add to 100.

| Criterion | Weight | Zanppa as is | Zanppa fixed | A | B | C | Breath-by-breath | Calibre | VO2 Master | Used cart | Lab, twice a year | Lab yearly plus power |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Absolute accuracy | 20 | 1 | 2 | 2 | 3 | 4 | 2 | 2 | 3 | 3 | 3 | 3 |
| Repeatability | 20 | 1 | 2 | 4 | 4 | 5 | 2 | 2 | 3 | 3 | 3 | 4 |
| Five-year cost | 15 | 5 | 5 | 4 | 3 | 2 | 2 | 4 | 1 | 3 | 4 | 5 |
| Can be verified | 15 | 1 | 2 | 3 | 5 | 5 | 3 | 1 | 2 | 3 | 4 | 4 |
| Safety | 10 | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 5 | 5 |
| Frequent use | 10 | 4 | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 4 | 1 | 3 |
| Low effort | 10 | 3 | 2 | 2 | 1 | 1 | 1 | 5 | 5 | 2 | 5 | 5 |

The last column scores 3 for frequent use because power only estimates VO₂ between lab visits.

Result under different priorities, top three and then Zanppa:

| Priority | First | Second | Third | Zanppa as is |
|---|---|---|---|---|
| Balanced | Lab plus power 4.05 | C 3.65 | Lab twice 3.50 | 2.20 |
| Cheapest | Lab plus power 4.35 | Lab twice 3.75 | A 3.30 | 2.85 |
| Best tracking | C 4.05 | Lab plus power 4.00 | B 3.70 | 2.05 |
| Best absolute value | C 4.05 | Lab plus power 3.80 | B 3.60 | 1.55 |
| Least effort | Lab plus power 4.25 | Lab twice 3.80 | VO2 Master 3.60 | 2.40 |
| Enjoys building | C 4.05 | Lab plus power 3.95 | B 3.75 | 2.00 |

**The lab with a power meter is the strongest option.** In 20,000 trials with every score moved by up to one point and the weights varied, it came first in 52%, C in 20%, the lab alone in 11%, B in 8% and A in 3%. Home builds lead only when absolute value, tracking or the pleasure of building is weighted heavily.

**C outscores B, yet B is the one to start.** B scores 3 for accuracy because nothing has proved it, and C's lead depends on £1,345 of parts that may not be needed. C is B with a better valve, a dryer, a second oxygen sensor and a Douglas bag. Each can be added when a failed stage shows it is the weak point. That is a judgement about spending in the right order, not a result of the matrix. Proportional sampling and Douglas bags alone were ruled out in [file 3](03-architectures.md) and are not scored.

## Evidence against this recommendation

- Calibre passed on a simulator and then failed on people. Design B could do the same: no bench test reproduces a sweating, moving rider.
- Fully calibrated professional systems miss 5% more than a quarter of the time. A home build should not expect to beat them.
- Room oxygen was missing from the first draft of this review until an independent reviewer raised it. Other shared blind spots may remain.
- No one has published a linearity test of a hobby oxygen cell in this range.
- The error budgets behind B's 3.0% are mostly judgement. If each were twice as large, B would be near 6%.
- The German builder's chamber analyser, the closest relative, read about 2.90 L/min at 265 W, perhaps 12% below a normal estimate. Cause unknown.
- A safety assessor may refuse an inlet meter, or any home-made circuit. Then the project ends as a bench instrument.

## What would change my mind

| New fact | New decision |
|---|---|
| Stage 0 fails | Stop building. Lab tests and power |
| Stage 0 passes, but no assessor can be found | Do not go past stage 3 |
| A university lends a syringe and allows a side-by-side test | Build becomes much more attractive: about £1,070 and a second instrument to compare with |
| Independent human validation of new Calibre or OpenSpiro units within ±5% | Buy, do not build |
| A working used cart with licence, proved on gas, under about £800 | Buy it, then test it with the nitrogen rig |
| Fewer than about ten measurements a year wanted | Lab tests |
| Portability becomes important | Reconsider proportional sampling, after patent advice |

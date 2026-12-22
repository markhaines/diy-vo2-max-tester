# Whole-system review

> **Background, completed 19 December 2026.** The research stands. Its recommendations, design B at £1,403 and a £180 first experiment, were replaced by the cheaper [box](../designs/2-box.md) and [box with CO₂](../designs/3-box-with-co2.md). A supervised lab test is still the route to a trustworthy VO₂max.

**Names:** the review calls its designs A, B and C. The current [designs 1, 2 and 3](../designs) are different. Design 2 is a cut-down A.

**Should a home-built VO₂ analyser be made for indoor cycling, and if so which one?** Research completed 19 December 2026. Nothing was bought, built or tested on a person.

## Answer

**For a trustworthy VO₂max and a sense of progress, do not build. One lab test a year plus a power meter is cheaper than the recommended build, safer and more certain. It ranks first or second under all six sets of priorities in the decision matrix.**

**Build only if frequent measurements of real VO₂ are wanted, or the building itself is.** Then do not build Zanppa, or any published design, unchanged. Develop our own chamber-based analyser in gated stages, and approve only the first bench experiment now, about £180.

| | Lab once a year, plus power meter | **B: recommended if building** | Zanppa as published |
|---|---|---|---|
| Cost | £30 to £244 a year | **£1,403**, £409 of it the analyser. About £2,200 over five years | £120 to £150 |
| Likely absolute error at peak | 4 to 6%: [57 systems in service averaged 4.4%, research labs 6.4%](02-commercial-systems.md) | 3.0% simulated, **plan for 5% or more** | 18 to 38% high, simulated |
| Can it be proved at home? | Not needed | **On the bench, with weighed nitrogen** | No |
| What shows progress | Power | Average of several VO₂ tests | Nothing reliable |

Two lab tests a year will not show normal training gains either. That is the power meter's job.

## Seven findings behind it

1. **No DIY project has published data that supports an accuracy claim.** Three informal lab comparisons disagree, from "nearly identical" to 20% high. Most projects copy one sketch and share its errors.
2. **The published firmware has large, hidden errors.** Zanppa's syringe routine adds 19.5%. No audited design with this oxygen cell corrects for water vapour, worth 7 to 17% if the gas is saturated. Both make the rider look fitter.
3. **A mixing chamber suits a fixed bike better than sensors on the mask, but not because it is less noisy.** With the same good sensors both repeat equally well. The mask version carries a bias of about 3 to 4% whose sign depends on which gas sits in the tube, and it puts warm, wet gas on the cell.
4. **Until it is checked against nitrogen, oxygen is the largest error. After that it is the assumed RER, then flow, then oxygen.** CO₂ can wait, though it helps repeatability slightly. The DFRobot sensor is unsuitable: one step of its reading is 3 to 5% of VO₂.
5. **The rider changes the room.** In a sealed 30 m³ room, oxygen falls enough by the peak to read about 5% high. Inlet air must be measured. No project reviewed here documents a correction for it.
6. **Biology limits tracking more than the instrument does.** One test before and one after can show only a change of about 10%. Averaging three each side brings it to about 6%. Spending £2,750 in place of £690 gains under two points.
7. **Calibrating the parts does not prove the whole.** 57 calibrated systems in service still averaged 4.4% error. The worst reading, 21.8%, was a VO2 Master wearable.

## Read next

**For the current designs, start at the [options page](../docs/options.md).** The files below are the evidence behind them.

| File | Content |
|---|---|
| [1. DIY projects](01-diy-landscape.md) | Every project found, family tree, what to borrow |
| [2. Commercial systems](02-commercial-systems.md) | What money buys, independent tests, UK lab prices |
| [3. Architectures](03-architectures.md) | Requirements, options, diagrams |
| [4. Subsystems](04-subsystems.md) | Oxygen, CO₂, flow, mask, moisture, electronics |
| [5. Maths and firmware audit](05-maths-and-firmware-audit.md) | Equations, and what each mistake costs |
| [6. Simulation](06-simulation.md) | Results, assumptions and how to run it |
| [7. Validation and safety](07-validation-and-safety.md) | Staged tests, pass marks, failure modes |
| [8. Designs and costs](08-designs-and-costs.md) | Three parts lists and the alternatives |
| [9. Decision](09-decision.md) | Matrix, evidence against, what would change it |
| [10. Roadmap and risks](10-roadmap-and-risks.md) | First experiment, stages, open decisions |
| [11. Sources](11-sources.md) | Primary sources and what was not accessible |

## Earlier work

Kept for its sources. Its recommendation to build Zanppa is superseded.

| File | Content |
|---|---|
| [First sourcing notes](earlier/first-sourcing-notes.md) | What the video links to, and the first shopping list |
| [Design comparison](earlier/design-review.md) | The other DIY builds, and a separate analyser against sensors on the mask |
| [Mask fit and UK parts](earlier/parts-and-fit.md) | Masks compared, sizes, reuse and prices |

## Quality and safety

**Evidence quality:** firmware findings come from reading code. Accuracy figures for designs A, B and C are **simulated from mostly judged error budgets**, not measured. Some prices come from search extracts and are marked.

**Safety:** bench equipment only. No breathing circuit may be worn before an independent assessment, and maximal testing needs professional supervision.

This review builds on pull requests [1](https://github.com/markhaines/diy-vo2-max-tester/pull/1) and [2](https://github.com/markhaines/diy-vo2-max-tester/pull/2), and corrects some of their conclusions in files 4 and 5. Three independent critical reviews of the draft changed the room-air finding, the mask comparison, the lab figures, the stage 0 method and the costs.

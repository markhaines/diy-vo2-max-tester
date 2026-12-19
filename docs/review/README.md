# Whole-system review

**Should a home-built VO₂ analyser be made for indoor cycling, and if so which one?** Research completed 19 December 2026. Nothing was bought, built or tested on a person.

## Answer

**Do not build Zanppa, or any published design, unchanged. Develop our own chamber-based analyser in gated stages, and approve only the first £135 bench experiment now.**

**If all that is wanted is a reliable VO₂max and a sense of progress, do not build.** One or two lab tests a year (£30 to £244 each) with a power meter do that better for less.

| | Lab, twice a year | **B: recommended build** | Zanppa as published |
|---|---|---|---|
| Cost | £60 to £490 a year | **£1,172**, £388 of it the analyser | £120 to £150 |
| Likely absolute error at peak | about 4% | 2.8% simulated, **plan for 5%** | 11 to 38% high, simulated |
| Can it be proved at home? | Not needed | **Yes, with metered nitrogen** | No |
| Measurements a year | 2 | As many as wanted | As many as wanted |

## Six findings behind it

1. **No DIY project has published data that supports an accuracy claim.** Three informal lab comparisons disagree, from "nearly identical" to 20% high. Most projects copy one sketch and share its errors.
2. **The published firmware has large, hidden errors.** Zanppa's syringe routine adds 19.5%. No audited design with this oxygen cell corrects for water vapour, worth 7 to 17% if the gas is saturated. Both make the rider look fitter.
3. **A mixing chamber beats sensors on the mask for a fixed bike.** It makes slow, cheap, stable sensors usable and removes the timing problem.
4. **Oxygen accuracy matters most, then flow. CO₂ can wait.** The DFRobot sensor is unsuitable: one step of its reading is 3 to 5% of VO₂.
5. **Biology limits tracking more than the instrument does.** One test before and one after can show only a change of about 10%. Averaging three each side brings it to about 6%. Spending £2,500 in place of £600 gains under two points.
6. **Calibrating the parts does not prove the whole.** 57 calibrated professional carts still averaged 4.4% error, the worst 21.8%.

## Read next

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

**Evidence quality:** firmware findings come from reading code. Accuracy figures for designs A, B and C are **simulated from mostly judged error budgets**, not measured. Some prices come from search extracts and are marked.

**Safety:** bench equipment only. No breathing circuit may be worn before an independent assessment, and maximal testing needs professional supervision.

This review builds on pull requests [1](https://github.com/markhaines/diy-vo2-max-tester/pull/1) and [2](https://github.com/markhaines/diy-vo2-max-tester/pull/2), and corrects some of their conclusions in files 4 and 5.

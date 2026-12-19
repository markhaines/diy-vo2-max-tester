# VO2MAX 3000

**A home-built, 3D printed oxygen-uptake trend meter for an indoor bike, planned at £197.52 in parts against a hard £200 limit.**

The rider wears a valved mask. A hose carries the exhaled air to a 5 litre box beside the bike, where it is mixed and measured. A computer does the maths.

> **Status, 19 December 2026: design adopted, nothing bought, printed or tested.** Accuracy figures are predictions. No dimensioned drawings exist yet. **Nobody should breathe through it until an independent person has assessed the breathing circuit.**

**[View the VO2MAX 3000 concept sheet](docs/VO2MAX-3000.pdf)** (one-page PDF) · **[Read the build plan](docs/build-plan.md)** · [Artwork and PDF source](docs/concept-sheet/README.md)

```mermaid
flowchart LR
    M["Mask, tee and<br/>two one-way valves"] -->|32 mm hose| B["5 L box<br/>baffles, fan, drain"]
    B --> S["Warmed pocket<br/>oxygen, humidity, pressure"]
    B --> V["Printed Venturi<br/>flow and gas temperature"]
    V --> X["Back to a<br/>ventilated room"]
    S --> P["Pico 2"]
    V --> P
    P -->|USB| C["Computer<br/>logs and calculates"]
```

## Why this design

| Choice | Reason |
|---|---|
| **Box beside the bike** | Evens out single breaths, keeps weight off the face, lets wet gas cool before the sensors |
| **AO2 oxygen cell** | Predicted to repeat better than the SEN0322, and its raw voltage can be checked |
| **Humidity corrected in software** | Cuts predicted error at 70% effort from 7.2% to 4.7%. It does not fix lag, drift, flow error or leaks |
| **Printed Venturi and fittings** | The build is part of the goal. Valves and mask are bought |
| **One mask size** | Keeps the plan under £200. The rider's size and the valve bores are still unknown |

## What to expect

| It should | It will not |
|---|---|
| Show changes of about 11% between two single tests, or 6% between averages of three [predicted] | Show the small gains of one training block |
| Estimate VO₂ at steady, repeatable power. Plan for ±10% until tested | Give a trustworthy VO₂max, or measure CO₂ or RER |
| Prove the oxygen cell, flow and maths on a bench | Prove itself safe to wear |

**For a trustworthy VO₂max, book a supervised lab test.** That advice has not changed.

## Next step

Test the oxygen cell on the bench, about £113 of parts that all go into the final build. Buy nothing else until it passes. [Test and pass marks](docs/build-plan.md#1-oxygen-cell-about-113).

## Background

| Document | Status |
|---|---|
| [Build plan](docs/build-plan.md) | **Current** |
| [Whole-system review](docs/review/README.md) | Research behind the plan. Its £1,403 design B and £180 first experiment are superseded |
| [Simulation](simulation/README.md) | Code for every predicted figure |
| [Design review](docs/design-review.md), [mask fit and UK parts](docs/parts-and-fit.md) | Earlier notes. Their Zanppa recommendation is superseded |
| [Original video and sourcing notes](https://github.com/markhaines/diy-vo2-max-tester/blob/45970792cbf3b1eac05b49e57e4160cdef1b4ce1/README.md) | Starting point |

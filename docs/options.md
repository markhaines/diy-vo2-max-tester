# Options and Trade-Offs

**Chosen on 22 December 2026: [design 2](../designs/2-box.md), with a spare port for the CO₂ sensor in [design 3](../designs/3-box-with-co2.md).** This page records the comparison behind it.

| If the aim is | Choose |
|---|---|
| One trustworthy VO₂max | **Path 4.** Book a lab test |
| The simplest thing on the bike, or use away from it | Design 1, accepting a weaker number |
| The best oxygen trend for £256 to £323 | **Design 2** |
| Fuel mix and a check on maximal effort | **Design 3**, with a budget of £395 to £485 |

## Side by Side

Figures are at 70% effort, 600 simulated runs each. "Error" is the typical distance from the true value. "Visible change" is the smallest difference between two single tests that is likely to be real, allowing 3% for the rider's own daily variation.

| | 1. On the mask | 2. Box | 3. Box, thermal CO₂ | 3. Box, infrared CO₂ |
|---|---|---|---|---|
| Parts | £174.06 | £322.88 | £393.88 | £482.72 |
| Of which estimated | £40.00 | £94.00 | £94.00 | £100.00 |
| Reads high or low | +4.0% | -0.4% | about the same as 2 | about the same as 2 |
| VO₂ error | 8.4% | 4.7% | 4.6% | 4.5% |
| Visible change in VO₂ | 14% | 11% | 10% | 10% |
| RER error, on a true 0.91 | none measured | none measured | 0.06 | 0.04 |
| Parts to go wrong | Fewest | More | Most | Most |
| Weight on the face | Sensors and electronics | Mask and hose | Mask and hose | Mask and hose |

**The prices are not like for like.** Only the box has been drawn and priced in detail. Design 1 still has no proper case, and uses the [mask set now on hold](../designs/2-box.md#the-mask-and-its-valves), so expect it to rise too.

Sources: [budget_build.csv](../simulation/results/budget_build.csv), [box_co2.csv](../simulation/results/box_co2.csv), [parts.csv](../costs/parts.csv). **The error budgets are mostly judgement.** Use them to rank the designs. Plan for ±10% from any of them until the bench tests pass.

Building the mask version with no humidity correction, as the published ones are, raises its error to 18% [sim].

## What Each Path Gives Up

**1. On the mask.** The cheapest and most compact. The sensor sits in warm, wet breath and samples each breath as it passes, so it depends on timing and stays harder to check. Each step of the oxygen module's reading is worth 3 to 5% of VO₂.

**2. Box.** Cooler, steadier gas and a better oxygen cell. In return there is a hose to support, water to drain, and a cost well above the first £200 plan. It must assume the ratio of CO₂ to oxygen.

**3. Box with CO₂.** Measures that ratio, called RER. It barely improves VO₂. It costs £71 to £160 more and adds another sensor to calibrate.

**4. Park it.** A lab test costs [£30 to £244 in the UK](../research/02-commercial-systems.md) and is accurate to about 4 to 6%. With a power meter to show progress, it came first or second under [every set of priorities scored](../research/09-decision.md). There is nothing to build, which may be the drawback.

## Weaknesses All Three Builds Share

- **No proof of accuracy.** The home bench tests check the parts, and the whole chain only at low flow. They cannot reproduce a sweating rider at full effort.
- **Small gains stay hidden.** A trained rider often improves by less than the 10 to 14% these designs can show between two tests. Averaging three tests each time brings the box to about 6%.
- **Leaks look like lost fitness.** A mask that does not seal lets breath escape unmeasured.
- **The rider changes the room.** Breathing hard in a closed room lowers its oxygen, which reads as extra fitness. Open a window and measure the room air before and after.
- **The oxygen cell wears out** in about two years.
- **Safety assessment is not priced.** An independent person must assess the breathing circuit before anyone wears it. No UK provider or price has been found, and they may say no. The project would then end as a bench instrument.

## Extra Costs to Expect

None of these are in the totals.

| Item | Cost | When |
|---|---|---|
| Independent breathing-circuit assessment | Unknown | Before anyone wears any version |
| Supervised lab test for comparison | £30 to £244 | Recommended once |
| Wrong mask size | about £55 | If the first does not fit |
| Certified CO₂ gas and regulator | roughly £250 to £300 | Only if a trustworthy RER is wanted |
| Replacement oxygen cell | about £50 | Every two years or so |

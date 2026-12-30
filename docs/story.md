# The Story So Far

All of this happened on paper between 19 and 23 December 2026. No parts have been bought and nobody has been tested.

| Step | What was done | What came out |
|---|---|---|
| 1. The video | Traced [The Unlazy Way's home-built VO₂ mask](https://www.youtube.com/watch?v=hLO0U-6P9Ow) to its parts, code and ancestors | The original flow sensor is discontinued. [Zanppa](https://github.com/zanppa/VO2Max) looked like the closest version that can still be built. [First notes](../research/earlier/first-sourcing-notes.md) |
| 2. Other builds | Compared the related DIY projects, their code and their masks | Most copy one early design and share its errors. [Design comparison](../research/earlier/design-review.md), [mask fit and UK parts](../research/earlier/parts-and-fit.md) |
| 3. Whole-system review | Studied lab equipment, independent tests, sensors, maths, safety and cost, then simulated the options | A box beside the bike suits an indoor rider better than sensors on the mask. [Review](../research/README.md) |
| 4. Second opinions | Three separate critiques of the review | Corrected the room-air effect, the mask comparison, the lab figures, the first test and the costs |
| 5. The budget | Cut the recommended £1,403 design to a £200 limit | [Design 2, the box](../designs/2-box.md), at £197.52. Named VO2MAX 3000 |
| 6. Back to the video | Read the lab comparison off the video's own graphs | The home reading was about 21% high. That moved the humidity test to the front |
| 7. CO₂ | Priced and simulated a CO₂ sensor in the box | [Design 3](../designs/3-box-with-co2.md). It is practical because the box is slow and cool enough for cheaper sensors |
| 8. Lactate | Found that a lactate step test and the box need the same 5-minute stages | [One report for both](lactate.md). CO₂ probably dropped |
| 9. The hardware | Chose design 2, parked CO₂, added a screen and battery, and drew every printed part | [Model](../cad/README.md), [renders](../designs/2-box.md#detailed-views) and [parts list](../designs/2-box-parts.md). The honest price came to about £323 |
| 10. Version 1 | Took the savings: a £6 mask, a borrowed hole saw and kitchen supplies | About £260. The better mask is a later upgrade |
| **11. Now** | Hardware drawn, oxygen cell ordered | **Order the AliExpress parts, then test the cell** |

## What Changed Our Minds

- **"Build Zanppa" was the first answer, and it was wrong.** Reading its code showed that its syringe calibration adds 19.5% and that nothing corrects for water in the breath. Both make the rider look fitter. [Code audit](../research/05-maths-and-firmware-audit.md)
- **Water vapour matters more than expected.** The oxygen cell responds to pressure, and moisture takes up some of it. Left uncorrected, the reading comes out 7 to 17% high [calc].
- **The box does not win on noise.** With the same good oxygen cell, box and mask repeat equally well [sim]. The box wins on dry sensors, a steadier average, weight off the face and room to test each part.
- **The video cuts both ways.** One scale factor made its later readings match the lab within about 2%. A simple mask can therefore show a trend within one session. It was one rider on separate days with no repeat, so it does not prove accuracy.
- **£1,403 bought proof.** Most of the gap to the box is calibration equipment. The cheap version measures the same things with less certainty about the answer.
- **£198 was too low.** It counted a £6 food box, a pool hose for bench use only, and guesses for screws and filament. Drawing the parts showed the real list.
- **The first mask valves were probably too narrow.** No seller published how hard they are to breathe through. A respirator mask replaced them, because its valves have been measured.
- **CO₂ was left out for cost.** The review priced only a fast £246 sensor. Behind a mixing box a slower one is enough, and that reopened the question.

## How Sure We Are

These are judgements.

| Claim | Confidence |
|---|---|
| The published designs should not be built unchanged | 90% |
| A box suits a fixed bike better than sensors on the mask | 75%, down from 80% after the video |
| Uncorrected water vapour explains much of the video's 21% | 65% |
| The box will track changes as well as the simulation says | Unknown until the bench tests |

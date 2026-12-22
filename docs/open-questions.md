# Open Questions

## Decisions for the Rider

Answer these first. They change the design or the cost.

| # | Question | Why it matters | Current assumption |
|---|---|---|---|
| 1 | What should it tell you? A VO₂max figure, a trend, fuel mix, or the fun of building it? | Picks the path. See [options](options.md) | A trend and training thresholds, plus the fun |
| 2 | What is the most you would spend, including a £50 to £100 margin? | Design 2 is £198, design 3 is £269 to £357 | £200, which fits design 2 only just |
| 3 | Is CO₂ essential, or nice to have? | Adds £71 to £160. A trustworthy figure may also need £250 to £300 of certified gas | Probably not needed. Leave a blanked port. [Lactate](lactate.md) gives thresholds, but not fuel mix |
| 4 | **Mask or mouthpiece?** | A mouthpiece with a nose clip has no face seal to leak and can be spat out if a valve sticks. A mask is more comfortable and lets you talk | Mask |
| 5 | Which mask size? | A second one costs about £15 | One size, not chosen |
| 6 | Indoors on one bike only? | Moving about rules out the box | Yes |
| 7 | How big is the room, and can it be ventilated? | A small closed room makes readings drift high | Window open, fan on |
| 8 | Who prints, solders, writes the code and keeps it? | No dimensioned drawings or device code exist yet | Not agreed |

**Swapping the mask for a mouthpiece:** replace the £9.76 mask and £12.76 harness with a [£16.80 mouthpiece](https://www.cranlea.co.uk/product/hans-rudolph-mouthpiece/) and a nose clip from £1.80. That saves about £4 before a second supplier's delivery charge. Check that its bore fits the tee.

## Facts Still Missing

| Unknown | How to find out | Affects |
|---|---|---|
| Is the oxygen cell steady and straight down to 16%? | [Stage 1 bench test](../designs/2-box.md#1-oxygen-cell-about-113) | Everything |
| Sizes and breathing resistance of the tee and valves | Buy and measure, or ask the supplier | All designs |
| Will an independent assessor accept a home-made circuit, and at what price? | Ask a university exercise physiology department or a clinical engineering team | All designs |
| Can the CO₂ sensor be checked without certified gas? | Try the [cheap checks](../designs/3-box-with-co2.md#checking-it-cheaply) | Design 3 |
| Does the thermal CO₂ board connect directly to a Pico? | Get the cable pinout before ordering | Design 3 |
| Is the CO₂ sensor price still right? | Open the seller's page. Search results disagreed by up to 25% | Design 3 |

## The Next Step on Each Path

| Path | Next step | Spend |
|---|---|---|
| 1 | Draw the sensor housing round a real mask | about £36 for the mask set |
| 2 or 3 | Test the oxygen cell on the bench | about £113 |
| 4 | Ring a lab and book | £30 to £244 |

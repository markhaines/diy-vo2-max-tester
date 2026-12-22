# Open Questions

## Decided on 22 December 2026

| Question | Answer |
|---|---|
| Which design? | [Design 2, the box](../designs/2-box.md) |
| CO₂? | Parked. The port is there for later |
| Computer beside the bike? | No. It has a screen and a battery with USB-C charging |
| Lactate? | A separate software project. It changes no hardware |

## Decisions for the Rider

Answer these first. They change the design or the cost.

| # | Question | Why it matters | Current assumption |
|---|---|---|---|
| 1 | What should it tell you? A VO₂max figure, a trend, fuel mix, or the fun of building it? | Picks the path. See [options](options.md) | A trend and training thresholds, plus the fun |
| 2 | What is the most you would spend, including a £50 to £100 margin? | Design 2 is now about £323, or about £256 with savings | £200, which no longer covers it |
| 3 | Which mask: Sundström SR 100, or a cheaper one-valve 3M type? | £48.56 between them. [The cheaper one may be hard to breathe through](../designs/2-box.md#the-mask-and-its-valves) | SR 100 |
| 4 | **Mask or mouthpiece?** | A mouthpiece with a nose clip has no face seal to leak and can be spat out if a valve sticks. A mask is more comfortable and lets you talk | Mask |
| 5 | Does the SR 100 in M/L fit? | A second mask costs about £55 | M/L, not tried on |
| 6 | Indoors on one bike only? | Moving about rules out the box | Yes |
| 7 | How big is the room, and can it be ventilated? | A small closed room makes readings drift high | Window open, fan on |
| 8 | Who prints, solders, writes the code and keeps it? | The parts are drawn. No device code exists yet | Not agreed |

**Swapping the mask for a mouthpiece:** a [£16.80 mouthpiece](https://www.cranlea.co.uk/product/hans-rudolph-mouthpiece/) and a nose clip from £1.80 come from the same supplier as the hose. They also need a wide two-way valve. None under £120 was found with a published resistance low enough.

## Facts Still Missing

| Unknown | How to find out | Affects |
|---|---|---|
| Is the oxygen cell steady and straight down to 16%? | [Stage 1 bench test](../designs/2-box.md#1-oxygen-cell-about-92) | Everything |
| Breathing resistance of the mask, shroud, hose and box together | [Stage 4 bench test](../designs/2-box.md#4-mask-and-valves-on-the-bench) | All designs |
| Size of the hose cuff, circuit boards and brass inserts | Measure them, then print test rings | Design 2 |
| Real battery life and charge rate | Run it and time it | Design 2 |
| Will an independent assessor accept a home-made circuit, and at what price? | Ask a university exercise physiology department or a clinical engineering team | All designs |
| Can the CO₂ sensor be checked without certified gas? | Try the [cheap checks](../designs/3-box-with-co2.md#checking-it-cheaply) | Design 3 |
| Does the thermal CO₂ board connect directly to the ESP32 board? | Get the cable pinout before ordering | Design 3 |
| Is the CO₂ sensor price still right? | Open the seller's page. Search results disagreed by up to 25% | Design 3 |

## The Next Step on Each Path

| Path | Next step | Spend |
|---|---|---|
| 1 | Draw the sensor housing round a real mask | about £36 for the mask set |
| 2 or 3 | Test the oxygen cell on the bench | about £92 |
| 4 | Ring a lab and book | £30 to £244 |

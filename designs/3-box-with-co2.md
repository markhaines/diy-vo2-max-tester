# Design 3: The Box With a CO₂ Sensor

**[Design 2](2-box.md) with a carbon dioxide sensor in the box. About £394 with a thermal sensor or £483 with an infrared one.**

**Yes, a CO₂ sensor can go in the external box, and that is the right place for it.** The box mixes breaths together, so the sensor can be slow. The gas has cooled and most of the water has dropped out. On a mask, a cheap CO₂ sensor would face hot, wet, fast-changing gas.

**Status: parked on 22 December 2026, and still possible.** Priced and simulated. Nothing bought or tested. Design 2 is being built with the port ready, so this can follow with no new holes in the box.

## What CO₂ Tells You

| It adds | How useful |
|---|---|
| **RER**, the ratio of CO₂ breathed out to oxygen used | The main reason to do it |
| **Fuel mix.** RER near 0.7 means mostly fat, near 1.0 mostly carbohydrate | Only at steady, moderate effort, and only roughly |
| **Effort check.** Labs often look for an RER of about 1.10 or more in a maximal test | Helpful alongside power and heart rate |
| **A fault alarm.** Oxygen and CO₂ should move together | Useful from day one, even with a cheap sensor |
| A better VO₂ figure | Barely: 4.7% error becomes 4.5 to 4.6% [sim] |

At hard effort, extra breathing pushes CO₂ out and RER climbs above 1.0. It stops describing fuel at that point.

## Which Sensor

| | [STC31-C](https://sensirion.com/media/documents/45B45DA4/666C0401/Sensirion_Thermal_Conductivity_AN_STC31-C_Design_Guide.pdf), thermal | ExplorIR-M-20, infrared |
|---|---|---|
| How it works | Measures how well the gas carries heat | Measures infrared light absorbed by CO₂ |
| Price inc VAT | [£71.00 on a board](https://www.digikey.co.uk/en/products/detail/sensirion-ag/SEK-STC31-C/24394080) | [£153.84](https://uk.rs-online.com/web/p/environmental-sensor-ics/1809026), plus about £6 delivery |
| Price range seen | £62 to £71 | £149 to £191 |
| Error on a 4 to 5% reading [maker] | ±0.42 vol% in breath | ±0.22 vol%, from the figures for the [sister ExplorIR-W](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/1043/ExplorIR-W_Rev4.11_12-8-21.pdf) |
| Speed | Fast | 8 seconds to reach 90% [maker, ExplorIR-W] |
| Needs | Humidity and pressure readings, **steady temperature, no condensation** | Pressure correction |
| Good fit | The warmed pocket already gives it all three | Simpler and more accurate |
| Main risk | Any temperature difference reads as CO₂. The board's cable is made for the maker's own adapter | Cost |

**Rejected:** SCD30, SCD40, SCD41 and similar room-air sensors. They are not specified at the 4 to 5% found in breath. The fast [SprintIR at £245.88](https://www.digikey.co.uk/en/products/detail/gas-sensing-solutions-ltd/SPRINTIR-WF-20/9952881) works, but behind a mixing box its speed is wasted.

**Suggested: infrared if RER is the point of the project, thermal if it is a bonus.** The thermal sensor does have one encouraging result. In the maker's own rig, 100 repeat breath measurements at 5% CO₂ averaged 4.94% with 95% of them within ±0.12.

## How Good Would RER Be? [sim]

At 70% effort, where true RER is 0.91. 600 runs each, from [`co2.py`](../simulation/co2.py). [All windows](../simulation/results/box_co2.csv).

| Sensor | Typical RER error | Smallest visible RER change, two tests | Fuel mix wrong by about | RER error at peak, where true RER is 1.10 |
|---|---|---|---|---|
| Thermal, maker's accuracy | 0.06 | 0.11 | 21 points | 0.08 |
| Infrared, as delivered | 0.04 | 0.07 | 14 points | 0.06 |
| Either, checked against known mixtures | 0.04 | 0.05 | 12 points | 0.05 |

A fuel error of 14 points means a true 30% from fat could easily read as 16% or 44%. The rider's own daily variation comes on top.

**Once the CO₂ sensor is checked, the oxygen cell is the larger source of RER error.** A perfect CO₂ sensor would only improve 0.036 to 0.031. That is why the oxygen test still comes first.

## What Changes From Design 2

| Part | Change |
|---|---|
| Sensor pocket | Pull the lime plug from the third place and fit the sensor. It takes a 20 mm infrared cell directly. The thermal sensor needs a small printed adapter, not drawn yet |
| Calculation | RER is measured. Inert gas in and out is balanced to find the inhaled volume |
| Electronics | One more digital sensor on the same computer |
| Box, hose, mask, Venturi | None |

The two-gas calculation:

`VI = VE × (1 − FEO₂ − FECO₂) ÷ (1 − FIO₂ − FICO₂)`

`VO₂ = VI × FIO₂ − VE × FEO₂` and `VCO₂ = VE × FECO₂ − VI × FICO₂`

All fractions are dry. The code is in [physics.py](../simulation/vo2sim/physics.py).

**The port is in the model.** A sealed plug fills it until a sensor goes in: [see the pocket](../media/renders/sensors.jpg). To reach it, take off the clear lid, undo the four screws inside the console and lower the pocket out through the front. Check its seal again afterwards.

## Checking It Cheaply

Certified gas with a regulator costs roughly £250 to £300. These checks use what design 2 already buys. They are calculated and **have not been tried**.

| Check | Method | Shows |
|---|---|---|
| Zero | Read ventilated room air before and after each session | Drift |
| One known mixture | Add 400 mL of CO₂ by syringe to 8 L of air in the upturned tub, giving about 4.8%. Read it quickly, because CO₂ dissolves in water | Error near breath level |
| Weighed release | The bicarbonate and citric acid test in [stage 3](2-box.md#3-whole-system). Total CO₂ measured should equal the mass lost | Flow and CO₂ together. Aim for 5% |
| Oxygen against CO₂ | In the same test, each 1% of added CO₂ should lower oxygen by 0.21% | Whether the two sensors agree |

**A bonus for the whole build:** CO₂ rises from almost nothing, so it stays easy to measure at higher airflow. At 100 L/min the same release gives about 4%. Design 2 can only prove the whole chain near 50 L/min.

Welding gas mixtures are not accurate enough. The thermal sensor also needs argon in any test gas, as real air has, or it reads about 1 vol% low.

## Cost

| | Thermal | Infrared |
|---|---|---|
| Design 2 | 322.88 | 322.88 |
| CO₂ sensor and delivery | 71.00 | 159.84 |
| **Total** | **£393.88** | **£482.72** |
| With certified gas, for an RER worth trusting | roughly £645 to £695 | roughly £735 to £785 |

Both sensor prices came from search results or automated page reads. Check them before ordering.

## Order of Work

1. Build and pass the [oxygen test](2-box.md#1-oxygen-cell-about-92). Stop if it fails.
2. Buy the CO₂ sensor. Put it in the same pocket and run the zero and known-mixture checks.
3. Continue with flow, whole-system and circuit tests as in design 2.
4. The same [independent safety assessment](2-box.md#gate-before-anyone-wears-it) applies before anyone wears it.

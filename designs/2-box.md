# Design 2: VO2MAX 3000, the box

![The box on a bench: light grey case with a clear front, lime hose port on the left, screen on top, outlet tube on the right](../media/renders/hero.jpg)

**The chosen design: one box beside the bike, with its own screen and battery. About £260 of parts for version 1.** [Full parts list](2-box-parts.md). [Upgrades for later](2-box-parts.md#upgrades-for-later).

**The oxygen cell is ordered. Nothing has been printed or tested.** The model has been checked for overlaps, sealed parts and print size. No firmware has been written. Figures marked [sim] are predictions from judged error budgets, not measurements.

Decided on 22 and 23 December 2026:

- **Design 2 goes ahead.** CO₂ is parked. A blanked port in the sensor pocket keeps [design 3](3-box-with-co2.md) open.
- **It runs without a computer.** It has a 2 inch screen, a rechargeable battery and USB-C.
- **Version 1 is the cheaper build.** It starts with a £6 mask. A better one is an optional upgrade.
- **[Lactate](../docs/lactate.md) is a separate software project.** It changes nothing in the hardware.

## How it works

1. **Mask.** Fresh air enters through two valves. Exhaled air leaves through a third into the hose.
2. **Hose.** 35 mm, 1.19 m, falling all the way to the box so water runs away from the face.
3. **Box.** An [Ensto Cubo D](https://www.legrand.fi/en/catalog/products/mounting-enclosure-pc-160-x-240-x-121-mm-dpcp162412t) case with a clear, sealed lid. A baffle and small fan mix the breaths. A drain sits in the floor.
4. **Sensor pocket.** The oxygen cell and humidity sensor sit side by side, warmed about 5 °C above the box gas so nothing condenses on them.
5. **Venturi.** A printed 26 to 21 mm throat on the box outlet. Its pressure drop gives flow. A separate probe reads the gas temperature there, because the pocket is warmer.
6. **Console.** Computer, screen, battery and flow sensor sit on the roof, outside the gas. It shows live figures, stores raw readings and sends them over Wi-Fi or USB-C.

![The box cut open through both ports](../media/renders/section.jpg)

| Size and power | |
|---|---|
| Overall, without the hose | 391 × 127 × 240 mm |
| Gas space, parts fitted | 3.7 L [calc]. The first plan said 5 L. The simulation shows almost no difference |
| Battery | 3,000 mAh, about 4 hours [calc] at an estimated 2.5 W. **Not measured** |
| Charging | USB-C, with the power switch on. The charge rate has not been checked |

### Detailed views

| | |
|---|---|
| ![Every part spread out](../media/renders/exploded.jpg) Every part | ![Front](../media/renders/front.jpg) Front |
| ![Screen and start button](../media/renders/screen.jpg) Screen, with made-up figures | ![Inside the console](../media/renders/electronics.jpg) Inside the console |
| ![Hose port](../media/renders/inlet.jpg) Hose port | ![Venturi outlet](../media/renders/outlet.jpg) Venturi outlet |
| ![Sensor pocket parts](../media/renders/sensors.jpg) Sensor pocket. The lime plug is the CO₂ port | ![Back](../media/renders/rear.jpg) Back, with the power switch |

The files are in [cad/](../cad/README.md).

### The humidity correction

The cell responds to oxygen pressure, so water vapour makes exhaled air look lower in oxygen and the rider look fitter. With a room-air reading before and after each session:

`dry O₂ = 20.93% × (V ÷ V_room) × (P − P_water)_room ÷ (P − P_water)`

It works only if the humidity sensor shares the cell's gas and neither is wet. At 28 °C, 3% humidity error is worth about 0.02 vol% and 1 °C about 0.04 vol% [calc].

### The calculation

`VO₂ = VE × (FI − FE) ÷ (1 − FI × (1 − RER))`, with VE the dry flow at standard conditions and FI and FE the dry oxygen fractions breathed in and out. RER is **assumed**, so use the same value at each power and show the uncertainty.

- Read pressure at about 100 Hz and take the square root **before** averaging.
- Zero the flow sensor with no flow at the start and end.
- Use the last 2 minutes of 5-minute steady stages. Ignore ramps and 30-second peaks.
- Ventilate the room. [A rider lowers its oxygen](../research/07-validation-and-safety.md#room-air-is-part-of-the-instrument), which reads as false fitness.

## Cost

**£259.01 including VAT and delivery, of which £71.00 is estimated and £48.75 is paid.** Line by line in the [parts list](2-box-parts.md).

| Change since the £197.52 plan | £ |
|---|---|
| A proper sealed case for a £6 food box | +38.12 |
| Screws, seals and filament, now counted from the model | +29.00 |
| A hose made for breathing for a pool hose | +26.60 |
| Computer with screen, battery and charging for a bare Pico | +25.03 |
| A £6 mask for the first mask set | -34.67 |
| Oxygen cell plug and converter | +4.65 |
| Flow, humidity and temperature sensors from AliExpress | -19.12 |
| Bench supplies mostly from the kitchen | -6.87 |
| **Total change** | **+62.74** |

Assumed owned or borrowed: 44 mm hole saw, 3D printer, hand tools, soldering iron, computer, USB-C charger, kitchen scale, hairdryer with a cool setting.

## The mask and its valves

**The first mask set is on hold.** Its tee and valves are probably 22 mm wide. At a hard 565 L/min peak that suggests 20 to 30 cmH₂O of resistance [calc], against a target of about 14. The seller publishes no figures.

| Mask | Breathing out at 565 L/min [calc] | Price |
|---|---|---|
| **Version 1: 3M 7502 type**, one outlet valve | 7.5 to 19 cmH₂O, scaled from [tests of the real 3M mask at 85 L/min](https://www.cdc.gov/niosh/docs/2022-109/pdfs/2022-109.pdf) | £6.22 for a copy or import, £29.50 from a UK shop |
| **Upgrade: Sundström SR 100**, two outlet valves | 5 to 9 cmH₂O, scaled from [about 70 Pa at 160 L/min](https://toplicht.imgbolt.de/media/fe/bd/52/1731618568/2405613_EN.pdf) [maker] | £54.78 delivered |

**Start with the £6 mask.** It may pass, and it costs little to find out. What to know:

- **These are estimates for the valve alone.** The hose, shroud and box add more. A copy may be better or worse than the real 3M mask. An [older leaflet](https://afcintl.com/wp-content/uploads/docs/Sundstrom/SR100.pdf) gives worse figures for the SR 100, 9 to 23 cmH₂O when scaled.
- **Leave the filters off.** They add resistance to breathing in, and there is no dust to stop.
- **It needs a printed shroud** over the outlet valve, leading to the hose. The valves stay as bought. The shroud is not drawn yet, because it needs the real mask.
- **It stops being protective equipment** once changed. Do not use it for dust or paint afterwards.

### Why a mask and not a mouthpiece

**Version 1 uses the mask because it is far cheaper.** It covers the nose and mouth, so it needs no nose clip.

| | Mask | Mouthpiece and nose clip |
|---|---|---|
| Cost | About £6, valves included | About £19, **plus a separate two-way valve**. None under £120 was found with a published resistance low enough |
| Accuracy | Can leak around the face, which makes fitness read low | **Better.** No face seal to leak |
| Comfort | Normal breathing, and the rider can talk | Dry mouth, saliva, no talking |
| If a valve sticks | Must be pulled off, so the straps need a quick release | **Can be spat out at once** |

[The review](../research/04-subsystems.md) preferred the mouthpiece for its seal and because it can be spat out. The rider has not confirmed the choice yet.

**Facial hair breaks the seal.** A beard or stubble would make the readings low.

## Print or buy

| Print | Buy |
|---|---|
| Venturi with pressure taps. Smooth the throat and measure it | Valves, mask and harness. **Never print a breathing valve** |
| Pocket for the oxygen cell and humidity sensor | Hose |
| Box ports, baffle, drain and feet | Box with a sealing lid |
| Shroud between mask and hose, after measuring the real mask | O-rings and tube |
| Test pot of about 100 mL, electronics console | All electronics |

**Print test rings first.** The hose cuff, circuit boards and brass inserts were drawn from published sizes, so measure the real ones before printing whole parts. The pressure sensor sits above the Venturi with its tubes sloping down, so water cannot reach it.

## Known traps

- **Cell:** use its plug. [Soldering to the pins damages it, and it must not get wet](https://dfimg.dfrobot.com/nobody/wiki/c5b6e77ef61f18172ffda4a2e4ebec19.pdf). Expect about two years of life, then about another £49. Similar-looking AO-02 parts are not the same.
- **Converter:** at gain 64 or 128 the [NAU7802](https://www.chipcad.hu/letoltes/NAU7802.pdf) needs its inputs at least 1.5 V from each supply rail. Ground the cell's negative pin and bypass the amplifier. Check the noise first: 0.01 vol% is about 5 µV.
- **Flow range [calc]:** the Venturi gives about 3 Pa at 60 L/min, 78 Pa at 300 and 277 Pa at 565. The sensor stops at 500 Pa. A 19 mm throat would overrun it.
- **Battery:** plug polarity varies between sellers. Check it with a meter, or it can destroy the board.
- **Cheap sensors:** clones are common. [Check them](2-box-parts.md#sensors) with a jar of damp salt.

## Cleaning

**Wash the mask, shroud and hose. Only wipe the box.** The mask matters most: fresh air enters through its own valves, so the hose and box carry only air already breathed out. The box holds electronics, so never soak or rinse it.

This routine is for one rider. Nothing here has been tried on the real parts.

After every session:

1. **Take it apart.** Remove the mask, shroud and hose. Empty the box drain.
2. **Wash those three parts** in lukewarm water with a little plain washing-up liquid. Use a soft brush on the mask and its valves, then rinse.
3. **Disinfect them.** Soak for 15 minutes in Milton, [30 ml in 5 litres of water](https://groceries.morrisons.com/products/Milton-Sterilising-Fluid/100732022), with no air trapped in the hose. Rinse well.
4. **Air dry fully.** Hang the hose straight down, overnight if possible. Never store it damp.
5. **Open the box window and wipe inside** with a damp, soapy cloth, then a clean damp one. Keep water off the sensor pocket, fan and pressure tubes. Leave it open to dry.

| Avoid | Why |
|---|---|
| Boiling water, dishwasher, steam | May warp the hose and printed parts |
| Alcohol and solvents | May crack the clear window and upset the humidity sensor |
| Milton on metal | [It corrodes metal](https://groceries.morrisons.com/products/Milton-Sterilising-Fluid/100732022) |
| **Milton with citric acid**, used in [stage 3](#3-whole-system) | **Gives off chlorine gas** |

**Replace** any part with mould, cracks, stickiness or a valve that will not lie flat.

[3M's instructions for the real mask](https://images.carid.com/3m/items/pdf/37082-instruction-sheet.pdf) allow a dilute bleach soak, then a rinse and air drying. A copy may differ. The [hose seller](https://www.cranlea.co.uk/product/breathing-tube-eva-35mm/) gives no cleaning advice, so ask before buying. Milton and a soft brush are not in the budget.

Two changes to make, neither drawn nor written yet:

- **A shroud that comes off the mask without tools.**
- **A drying mode** that runs the mixing fan with the window open until the humidity sensor matches the room.

## Staged tests, all without a person

Stop at the first failure. Each stage reuses parts from the final build.

| Buy | When | About |
|---|---|---|
| Oxygen cell | Ordered 30 December 2026 | £48.75 paid |
| Everything from AliExpress, including the mask | Now, before stage 1 | £109 |
| Box, hose, filament, sealant and citric acid | When stage 1 passes | £110 |

All the AliExpress parts go in one order, because delivery is slow. That puts about £50 more at risk if the cell fails, but most of those parts would suit another cell.

### 1. Oxygen cell first

Uses the cell, converter, humidity sensors, computer board and a syringe. Runs from USB. Put the **whole** cell and the humidity sensor in the printed pot.

| Test | Method | Pass |
|---|---|---|
| Noise and drift | Short the converter inputs, then log two hours of room air | Drift under 0.05 vol% |
| Humidity | Damp sponge in the vented pot, warmed to 33 °C, no droplets on the cell. Raw oxygen should fall by about 0.8 vol% | Corrected reading within 0.1 vol% of dry air |
| Straight line | Pull the syringe to lower the pot from about 1,000 to 800 hPa, which imitates 16.7% oxygen. Wear eye protection | Within 0.1 vol% |

Small leaks do not matter in the last test, because pressure is measured throughout.

### 2. Flow

Push an upturned tub down into water to drive about 8 litres through the meter. Find its volume per centimetre by weighing water. Repeat slowly and quickly. **Pass: within 2%, with no trend with speed.**

### 3. Whole system

Release CO₂ from bicarbonate and citric acid, through a mist trap, into a cool hairdryer airstream feeding the box. CO₂ dilutes oxygen as breathing does. Weigh the mixture before and after: the mass lost is the CO₂ released. 84 g of bicarbonate gives at most 44 g, about 22 litres.

Hold the airflow near 50 L/min and release the gas over 4 to 5 minutes, so oxygen falls by about 2 vol% [calc]. At higher flow the fall is too small to measure well. **So this proves the whole chain at low flow only.** Higher flow rests on stage 2.

With RER set to 1, the meter should total `0.209 × CO₂ volume`. **Pass: within 8%. Aim for 5%.** Correct for the density of the added CO₂. Keep the room ventilated, never seal the reaction vessel, and keep mist off the cell.

### 4. Mask and valves, on the bench

The mask comes with the AliExpress order, so the shroud can be drawn early. With a blower, check pressure drop, back-leak, hose kinking and valve sticking, dry and wet, against the [review's limits](../research/07-validation-and-safety.md#staged-plan). Pressures over 500 Pa need a borrowed gauge, **not in this budget**.

**If breathing out takes more than about 14 cmH₂O at 565 L/min, fit the SR 100.** Only its shroud has to be printed again. The hose and box stay.

### Gate: before anyone wears it

**An independent person competent in breathing circuits must assess the finished circuit in writing.** No UK price or provider has been found, and the cost is outside this budget. Any maximal test after that needs professional supervision.

**The mask raises the stakes.** The review preferred a mouthpiece because it can be spat out if a valve sticks. A strapped mask cannot, so the assessment must cover quick release and the altered mask.

## What is still unknown

| Unknown | Why it matters |
|---|---|
| Whether the £6 mask fits and seals on the rider | A leak reads as lower fitness |
| Resistance of the whole mask, shroud, hose and box | Decides whether it can be worn at full effort. Stage 4 measures it |
| Whether all exhaled air reaches the hose | The flow reading depends on it |
| Cell drift and linearity near 16% oxygen | Stage 1 decides |
| Whether the tub and CO₂ methods reach their targets | Calculated only, never tried here |

## Predicted performance [sim]

Error against the true value at 70% effort, 600 runs each. Reproduce with [`budget.py`](../simulation/budget.py). [All windows](../simulation/results/budget_build.csv).

| Design | Bias | Total error, RMS | Test-to-test SD |
|---|---|---|---|
| **Adopted** | -0.4% | **4.7%** | **2.6%** |
| Adopted, without humidity correction | +5.7% | 7.5% | 2.7% |
| Same box with a SEN0322 | -0.6% | 6.7% | 3.7% |
| On the mask, SEN0322, corrected | +4.0% | 8.4% | 4.1% |
| On the mask, AO2, corrected | +4.9% | 6.9% | 2.8% |

Adding 3% for the rider's own daily variation gives the smallest visible change: about 11% between single tests, or 6% between averages of three. **The error budgets are mostly judgement, so plan for ±10% until stage 3 passes.** Even then, stage 3 does not test high flow, wet breath, the mask seal or the valves.

## What the original video showed

[The Unlazy Way](https://www.youtube.com/watch?v=hLO0U-6P9Ow) compared a home-built mask with a lab on separate days. These figures were read off the video's graphs, not raw data.

- The home reading was about **21% high** across stages from 100 to 280 W, and 56.8 against 44.9 ml/kg/min at peak.
- One scale factor fitted to the first three stages brought the later ones within about 2%. That suggests useful trends **within one session**.
- The peak needed a larger correction, and no repeat test was done. One factor fitted to one lab visit is not proof of accuracy.
- Uncorrected water vapour could explain much of the gap [calc]. Cell calibration, flow error, lab error and day-to-day change could too.

**Effect on this plan:** the humidity test comes first, and no scale factor is copied.

## What changed from the review

| Before | Now |
|---|---|
| Do not build unless the build is wanted | **The build is wanted.** The lab remains the route to a trustworthy VO₂max |
| Design B, £1,403 | A cut-down design A, about £260, with less certainty |
| £180 first experiment with a vacuum vessel | Under £100, with a printed pot and syringe |
| £335 syringe and £240 nitrogen kit | Upturned tub and weighed CO₂, both untested |
| Mouthpiece | Half mask, [on cost](#why-a-mask-and-not-a-mouthpiece). The rider has yet to confirm |
| **Unchanged** | Box over mask-mounted sensors, no Zanppa as published |

# Design 2: VO2MAX 3000, the box

**The leading design: one box beside the bike, one mask size, £197.52 of parts against a £200 limit.** It was chosen on 19 December 2026 as the best oxygen trend for the money. CO₂ was considered again on 22 December and is probably not needed: [design 3](3-box-with-co2.md) can still be added later. [Lactate readings](../docs/lactate.md) would join the analysis at no parts cost.

**Nothing has been bought, printed or tested.** Figures marked [sim] are predictions from judged error budgets, not measurements. "Adopted" in the tables below means this design.

## How it works

1. **Mask.** Fresh air enters through one valve. Exhaled air leaves through the other.
2. **Hose.** 32 mm, about 1 m, falling all the way to the box so water runs away from the face.
3. **Box.** 5 litres with a lid, a baffle and a small fan to mix breaths, and a drain at the lowest point.
4. **Sensor pocket.** The oxygen cell and humidity sensor sit side by side, warmed about 5 °C above the box gas so nothing condenses on them.
5. **Venturi.** A printed 26 to 21 mm throat on the box outlet. Its pressure drop gives flow. A separate probe reads the gas temperature there, because the pocket is warmer.
6. **Pico 2.** Sends raw readings over USB. The computer stores them and calculates.

There is no CO₂ sensor, display or battery. [Design 3](3-box-with-co2.md) adds the sensor. Print the pocket with a blanked third opening so it can go in later.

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

## Parts and cost

UK prices including VAT, 19 December 2026. The same lines are in [parts.csv](../costs/parts.csv). **S** seen on the seller's page. **X** search extract, as the page blocks automated reading. **E** estimate.

| Item | £ | Basis |
|---|---|---|
| [AO2 oxygen cell, Spantech](https://www.spantech.co.uk/shop/aa428-210-oxygen-sensor-type-ao2-55201) | 42.00 | S, £35.00 plus VAT |
| Spantech delivery | 8.00 | E, charge not published |
| [SDP810-500Pa flow pressure sensor, DigiKey](https://www.digikey.co.uk/en/products/detail/sensirion-ag/SDP810-500PA/6605489) | 29.32 | X, £24.43 plus VAT |
| [NAU7802 converter, DigiKey](https://www.digikey.co.uk/en/products/detail/adafruit-industries-llc/4538/16584123) | 5.34 | X, £4.45 plus VAT |
| [Pico 2, DigiKey](https://www.digikey.co.uk/en/products/detail/raspberry-pi/SC1631/24627136) | 5.48 | X, £4.57 plus VAT |
| Molex plug for the cell, resistors, headers | 3.00 | E, same DigiKey order |
| [BME280 humidity and pressure sensor, The Pi Hut](https://thepihut.com/products/bme280-environmental-sensor) | 10.00 | S |
| [DS18B20 probe for the Venturi, The Pi Hut](https://thepihut.com/products/waterproof-ds18b20-digital-temperature-sensor-extras) | 3.50 | S |
| [Pi Hut delivery](https://thepihut.com/pages/delivery) | 3.99 | S |
| Fan, warming resistor, thermal fuse | 4.00 | E |
| 5 litre clip-lid box | 6.00 | E |
| [32 mm hose, 1 m](https://www.poolpro.co.uk/pool-hose-1-25-inch-units-of-1-metre.html) | 9.00 | S £3.10, rest is estimated delivery. **Bench use only** |
| Filament, about 500 g including reprints | 8.00 | E |
| O-rings, silicone tube, sealant, wire, fixings | 8.00 | E |
| Bench supplies: two tubs, 60 mL syringe, bicarbonate, citric acid | 11.00 | E |
| **Box, sensors and bench tests** | **156.63** | |
| [Sporting Edge](https://www.trainingwithaltitude.co.uk/category/spares-and-attachments) mask, one size | 9.76 | S |
| Harness | 12.76 | S |
| Tee | 4.37 | S |
| Two one-way valves at £4.50 | 9.00 | S |
| Sporting Edge delivery | 5.00 | E, free only from £100 |
| **Mask set** | **40.89** | |
| **Total** | **197.52** | |
| **Reserve to £200** | **2.48** | |

Assumed already owned: 3D printer, hand tools, soldering iron, computer, USB supply and cable, kitchen scale, hairdryer with a cool setting.

### The reserve is too small

£58.90 of the total is estimated. **A 20% overrun on those lines alone would break the limit by about £9.** Any one of these would too:

| Surprise | Effect | Total |
|---|---|---|
| Wrong mask size, buy another with delivery | +£14.76 | £212.28 |
| DigiKey charges delivery. It is [reported](https://www.digikey.co.uk/en/help/free-shipping) as free from £33, and this order is about £36 before VAT | +£12.00 | £209.52 |
| Pool hose replaced by the [supplier's mask tube](https://www.trainingwithaltitude.co.uk/category/spares-and-attachments) before anyone wears it | +£6.60 or more | £204.12 or more |

**Make room first.** Using a box, tubs, bicarbonate and citric acid already in the house saves up to £17 and gives a working reserve of up to about £19. Fill every basket and check the true totals before placing the first order. If they pass £200, stop and decide again.

## Print or buy

| Print | Buy |
|---|---|
| Venturi with pressure taps. Smooth the throat and measure it | Valves, mask and harness. **Never print a breathing valve** |
| Pocket for the oxygen cell and humidity sensor | Hose |
| Box ports, baffle and fan mount | Box with a sealing lid |
| Adapters between mask, hose and box, after measuring the real parts | O-rings and tube |
| Test pot of about 100 mL, stand, electronics case | All electronics |

No dimensioned drawings exist. Print small fit rings before whole parts. Keep the pressure sensor above the Venturi with its tubes sloping down, so water cannot reach it.

## Known traps

- **Cell:** use its plug. [Soldering to the pins damages it, and it must not get wet](https://dfimg.dfrobot.com/nobody/wiki/c5b6e77ef61f18172ffda4a2e4ebec19.pdf). Expect about two years of life, then another £42 plus delivery. Similar-looking AO-02 parts are not the same.
- **Converter:** at gain 64 or 128 the [NAU7802](https://www.chipcad.hu/letoltes/NAU7802.pdf) needs its inputs at least 1.5 V from each supply rail. Ground the cell's negative pin and bypass the amplifier. Check the noise first: 0.01 vol% is about 5 µV.
- **Flow range [calc]:** the Venturi gives about 3 Pa at 60 L/min, 78 Pa at 300 and 277 Pa at 565. The sensor stops at 500 Pa. A 19 mm throat would overrun it.
- **Stock:** The Pi Hut had no NAU7802 on 19 December 2026.

## Staged tests, all without a person

Stop at the first failure. Each stage reuses parts from the final build.

| Stage | Adds | Running total |
|---|---|---|
| 1. Oxygen cell | about £113 | £113 |
| 2. Flow, and 3. whole system | about £44 | £157 |
| 4. Mask and valves | about £41 | £198 |

### 1. Oxygen cell, about £113

Buys the cell, all the electronics and a syringe. The pressure sensor is included to reach the DigiKey delivery threshold. Put the **whole** cell and the humidity sensor in the printed pot.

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

Measure every bore before printing adapters. Then, with a blower, check pressure drop, back-leak, hose kinking and valve sticking, dry and wet, against the [review's limits](../research/07-validation-and-safety.md#staged-plan). Pressures over 500 Pa need a borrowed gauge, **not in this budget**.

### Gate: before anyone wears it

**An independent person competent in breathing circuits must assess the finished circuit in writing.** No UK price or provider has been found, and the cost is outside the £200. Any maximal test after that needs professional supervision.

**The mask raises the stakes.** The review preferred a mouthpiece because it can be spat out if a valve sticks. A strapped mask cannot, so quick release must be part of the assessment.

## What is still unknown

| Unknown | Why it matters |
|---|---|
| Rider's mask size, and whether this mask seals | A leak reads as lower fitness. The supplier page gives no size guide |
| Bores and resistance of the tee and valves | Adapters cannot be designed, and breathing effort is unknown |
| Whether all exhaled air reaches the hose | The flow reading depends on it |
| Cell drift and linearity near 16% oxygen | Stage 1 decides |
| Whether the tub and CO₂ methods reach their targets | Calculated only, never tried here |

## Predicted performance [sim]

Error against the true value at 70% effort, 600 runs each. Reproduce with [`budget.py`](../simulation/budget.py). [All windows](../simulation/results/budget_build.csv).

| Design | Bias | Total error, RMS | Test-to-test SD |
|---|---|---|---|
| **Adopted** | -0.7% | **4.7%** | **2.6%** |
| Adopted, without humidity correction | +5.4% | 7.2% | 2.7% |
| Same box with a SEN0322 | -1.0% | 6.8% | 3.7% |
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
| Design B, £1,403 | A cut-down design A, £197.52, with less certainty |
| £180 first experiment with a vacuum vessel | About £113, with a printed pot and syringe |
| £335 syringe and £240 nitrogen kit | Upturned tub and weighed CO₂, both untested |
| Mouthpiece | One-size mask. [Still open](../docs/open-questions.md) |
| **Unchanged** | Box over mask-mounted sensors, no Zanppa as published, independent assessment before wearing |

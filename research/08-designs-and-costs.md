# 8. Three designs, costed

> **Superseded on 19 December 2026 by the [VO2MAX 3000 build plan](../designs/2-box.md)**: it cuts design A down to a £200 limit. The three designs here were not adopted.

Prices include VAT, read on 19 December 2026, delivery excluded. **S** seen on the page. **X** seen only as a search extract. **E** estimate. Nothing has been bought. The drawings are in [file 3](03-architectures.md).

| Part | A: lowest credible | B: best balance | C: highest realistic |
|---|---|---|---|
| Oxygen cell | [AO2 CiTiceL](https://dfimg.dfrobot.com/nobody/wiki/c5b6e77ef61f18172ffda4a2e4ebec19.pdf) £48.75 X | AO2 CiTiceL £48.75 X | [R-17S1](https://www.narkedat90.com/sensors/analyser-cells.html) £73.20 S |
| Second oxygen sensor | | | [LOX-02-F](https://sstsensing.com/wp-content/uploads/2025/06/DS0145rev4_LOX-02-F.pdf) £115 E |
| 24-bit converter | [NAU7802](https://thepihut.com/products/adafruit-nau7802-24-bit-adc-stemma-qt-qwiic) £5.60 S | £5.60 S | £5.60 S |
| Pressure sensor for flow | [SDP810-500Pa](https://uk.farnell.com/sensirion/sdp810-500pa/pressure-sensor-diff-500pa-digital/dp/2886666) £32.92 X | £32.92 X | two, £65.84 X |
| [BME280](https://thepihut.com/products/adafruit-bme280-i2c-or-spi-temperature-humidity-pressure-sensor), £14 each | two, £28.00 S | three, £42.00 S | three, £42.00 S |
| [Pico 2 W](https://thepihut.com/products/raspberry-pi-pico-2-w) | £6.70 S | £6.70 S | £6.70 S |
| Sample pump | £15 E | £40 E | £100 E |
| Chamber, fan, heater, trap, filament | £40 E | £60 E | £60 E |
| [Nafion tube](https://www.fluidcontrols.co.uk/products/nafion-tubing/), 1 m | | | £98.68 S |
| [Mouthpiece](https://www.cranlea.co.uk/product/hans-rudolph-mouthpiece/) | £16.80 S | £16.80 S | £16.80 S |
| Nose clip | £1.80 S | £18.00 S | £18.00 S |
| Valves | [tee and two valves](https://www.trainingwithaltitude.co.uk/category/spares-and-attachments) £13.37 S | two tees, four valves £26.74 S | [Hans Rudolph 2700](https://www.cranlea.co.uk/product/hans-rudolph-nrb-valve/) £468.00 S |
| [35 mm tube](https://www.cranlea.co.uk/product/breathing-tube-eva-35mm/) | £36.00 S | £36.00 S | £36.00 S |
| Power, case, wiring | £20 E | £30 E | £30 E |
| Adapters, sample tubing, filter, cell holder, valve support. B and C: room-air valve, thermal cut-out | £30 E | £45 E | £45 E |
| **Analyser** | **£295** | **£409** | **£1,181** |
| 3 L syringe | £334.80 X | £334.80 X | £334.80 X |
| Bench rig: blower, 2 kPa manometer, humidifier, valve cycler | £60 E | £120 E | £120 E |
| [Nitrogen, regulator, scale](07-validation-and-safety.md#access-and-cost-in-the-uk) | | £240 E | £240 E |
| [Certified gas](https://www.cranlea.co.uk/product/calibration-gas/) | | £249.60 S, regulator £50 E | £249.60 S, regulator £50 E |
| [SprintIR-W CO₂](https://www.digikey.co.uk/en/products/detail/gas-sensing-solutions-ltd/SPRINTIR-WF-20/9952881) | | optional, £245.88 S | £245.88 S |
| Douglas bag, gas meter | | | £184.80 S, £142.00 S |
| **Total** | **£690** | **£1,403, or £1,649 with CO₂** | **£2,748** |

**This is a budget, not an order list.** Lines marked E have no chosen part yet: pump, heater, fan, trap, adapters and scale. They are to be fixed after stage 0, and no dimensioned drawing exists. Cranlea's own demand regulator costs £421, so the £50 figure depends on a cylinder with a standard fitting.

If B's cheap valves fail the stage 5 test, the Hans Rudolph valve adds £441. A borrowed syringe saves £335 on any design. C has no price for an optional laboratory metabolic simulator session, which no supplier advertises.

| | A | B | C |
|---|---|---|---|
| Predicted peak error, RMS [sim] | 4.0% | 3.0%, or 2.5% with CO₂ | 1.7% |
| **Error to plan for until proved** [judgement] | 5 to 10% | 5% | 3 to 5% |
| Smallest change seen, one test each side | 10.7% | 10.0%, or 9.6% | 9.0% |
| Can prove itself without a person | Flow only | **Yes, except valves and wet breath** | Yes, two ways |
| Evidence behind it | Fitmate is oxygen-only with a galvanic cell and [matched Douglas bags](https://pubmed.ncbi.nlm.nih.gov/17365953) below maximum | Plus [COBRA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10007297/), low-cost sensors on mixed gas | Plus standard laboratory practice |
| Mechanical needs | 26/21 mm Venturi, throat smooth and measured. 6 L rigid box with inlet and outlet at opposite ends, baffle, drain. Hose falls to the trap. **Valve and hose carried on a stand or headgear, never by the teeth** | Same, plus sealed 36 °C cell block, outlet tube so room air cannot drift back, relief opening, nitrogen port with its own fitting | Same, plus dryer plumbing and gas ports |
| Electronic needs | Flow pressure at 100 Hz, 24-bit cell reading at 10 Hz, temperature, humidity and pressure at cell and meter, timestamps and fault flags, all raw data to USB | Same, plus ±0.2 °C block control with an independent cut-out, and a room-air valve | Same, two flow channels, second oxygen channel, CO₂ |
| Build and test effort [judgement] | 60 to 80 hours | 120 to 180 hours | 200 hours or more |
| Main risk | Cannot show its absolute error | Safety of inhaling through a printed meter | Cost and complexity with little gain in tracking |
| Upgrade path | Becomes B: move the meter, add nitrogen | Add CO₂, dryer, better valve | None worthwhile |

Yearly consumables: one oxygen cell every one to two years (£49 to £73), mouthpieces and tube (about £50), nitrogen (about £54 a refill), certified gas when it expires.

## Against the alternatives

| | First cost | Five years | Result |
|---|---|---|---|
| **Power meter and heart rate, already owned** | £0 | £0 | Best sign of improvement. VO₂ only estimated, to about 7 to 9% |
| **Lab test once a year, plus the power meter** | £30 to £244 a visit | **£150 to £1,220** | Independent number yearly, power for progress |
| **Lab test twice a year** | £30 to £244 a visit | **£300 to £2,440** | Independent number, good to about 4 to 6%, ten data points |
| Zanppa as proposed | £120 to £150 | about £300 | 11 to 38% high [sim]. No way to find out |
| Zanppa rebuilt with correct maths and water | about £180 | about £350 | About 8% RMS with the SEN0322. Tracks poorly, no proof |
| A | £690 | about £1,040 | Tracking, no proof of absolute value |
| **B without CO₂** | **£1,403** | **about £2,200** | Frequent tests and a bench-proved error |
| C | £2,748 | about £3,600 | Small further gain |
| Calibre | about £715 | £715 to £1,430 | Closed. Accuracy disputed |
| VO2 Master | £5,950 or more | £8,000 or more | Closed, oxygen only |

Five-year figures are estimates from the prices above. B's figure is the first cost plus four years of mouthpieces and tube (£200), three cells (£147), four nitrogen refills (£216) and one new certified cylinder (£250). Hours are not costed. At Teesside's £40, design B's first cost equals 35 combined tests.

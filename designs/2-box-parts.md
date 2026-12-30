# Design 2: Parts List

**Everything needed to build [the box](2-box.md): about £260 including VAT and delivery.** Prices are from 22 and 23 December 2026. The same lines are in [parts.csv](../costs/parts.csv), and `python3 costs/total.py` adds them up and shows what is paid, on order and still to buy.

**Buy in two rounds.** First the oxygen cell and everything from AliExpress, in one order because delivery is slow. Then the box, hose and filament, once the cell [passes its test](2-box.md#1-oxygen-cell-first).

**Match each listing against the notes below before paying.** One AliExpress listing often covers several versions, and the price shown is for the cheapest.

**S** seen on the seller's page. **X** from a search result, so check it. **E** estimate. **P** paid. AliExpress prices are listing prices that move daily, and the links open a search.

## Orders

**£48.75 paid, about £210 still to buy.**

| Part | Seller | Ordered | Paid, delivered | Due | Received |
|---|---|---|---|---|---|
| AO2 oxygen cell | [Amazon](https://www.amazon.co.uk/dp/B08CC8QFS4) | 30 December 2026 | £48.75 | 19 to 27 January 2027 | |

**When the cell arrives:** look for a date code, then measure its output with a multimeter. It should read 9 to 13 mV in normal air. Send it back if it does not.

## Where the money goes

| Group | £ | Of which estimated |
|---|---|---|
| Oxygen cell and its converter | 58.74 | 2.00 |
| Flow, humidity, pressure and temperature sensors | 23.70 | 0 |
| Computer, screen, battery, fan and wiring | 41.50 | 14.00 |
| Box and breathing hose | 79.72 | 8.00 |
| Printing, fixings, seals and bench supplies | 49.13 | 47.00 |
| Mask | 6.22 | 0 |
| **Total** | **259.01** | **71.00** |

**This is version 1, the cheaper build.** It uses a £6 mask, a borrowed 44 mm hole saw, and tubs and bicarbonate from the kitchen.

### Upgrades for later

None of these change the box.

| Upgrade | Adds | Do it when |
|---|---|---|
| [Sundström SR 100 half mask](https://www.thesafetysupplycompany.co.uk/p/8827764/sundstrom---sr100-adjustable-silicone-half-mask---mediumlarge---mask-only---sh-l10022a.html), two outlet valves | £54.78 delivered | The £6 mask is too hard to breathe out through, or does not seal. It needs its own printed shroud |
| [CO₂ sensor](3-box-with-co2.md) | £71.00 thermal, £159.84 infrared | Fuel mix is wanted. The port is ready |
| [44 mm hole saw](https://www.screwfix.com/p/338jl) | £7.19 | Nobody can lend one |

## Bought parts

### Sensors

| Part | Qty | £ | Basis | Notes |
|---|---|---|---|---|
| [AO2 oxygen cell, AA428-210](https://www.amazon.co.uk/dp/B08CC8QFS4) | 1 | 48.75 | P | Delivered. [Spantech](https://www.spantech.co.uk/shop/aa428-210-oxygen-sensor-type-ao2-55201) sells it for £42, but delivery took it to £72. M16 thread. Similar "AO-02" parts differ. Lasts about two years |
| [NAU7802 converter board](https://www.aliexpress.com/w/wholesale-nau7802.html) | 1 | 7.99 | X | £5.34 at DigiKey, but a small order there is likely to add £12 delivery |
| Molex KK plug and crimps: 22-01-2035, 08-45-0110 | 1 | 2.00 | E | Never solder to the cell |
| [SDP810-500Pa flow pressure sensor](https://www.aliexpress.com/w/wholesale-sdp810-500pa.html) | 1 | 15.89 | X | £28.88 at DigiKey. Must be the 500 Pa version with tube ports |
| [BME280 board, 3.3 V](https://www.aliexpress.com/w/wholesale-bme280.html) | 1 | 3.59 | X | Gas pressure, and a second opinion on humidity. BMP280 boards look the same but have no humidity sensor |
| [SHT45 board](https://www.aliexpress.com/w/wholesale-sht45.html) | 1 | 2.92 | X | Humidity beside the cell. [£10.50 plus delivery from Pimoroni](https://shop.pimoroni.com/products/adafruit-sensirion-sht45-precision-temperature-humidity-sensor-stemma-qt-qwiic) if the cheap one fails its check |
| [DS18B20, TO-92](https://www.aliexpress.com/w/wholesale-ds18b20-to-92.html) | 1 | 1.30 | X | Gas temperature in the Venturi |

**Check the cheap sensors before trusting them.** Seal each humidity board in a jar with damp table salt overnight. The air inside settles at about 75% humidity. Reject any that reads outside 72 to 78%. Compare the temperature sensors with each other in one closed box. Clones are common, and this finds a bad one for nothing.

### Computer and power

| Part | Qty | £ | Basis | Notes |
|---|---|---|---|---|
| [Waveshare ESP32-S3-LCD-2](https://www.aliexpress.com/w/wholesale-esp32-s3-lcd-2.html) | 1 | 15.29 | X | Computer, 2 inch screen, Wi-Fi, Bluetooth, USB-C and battery charger on one board. [Specification](https://www.waveshare.com/wiki/ESP32-S3-LCD-2) |
| [Lithium battery 103665, 3,000 mAh](https://www.aliexpress.com/w/wholesale-103665-3000mah.html) | 1 | 7.33 | X | 65 × 36 × 10 mm, built-in protection, JST 1.25 plug. **Check the plug's polarity against the board first** |
| [5 V boost board with an enable pin](https://www.aliexpress.com/w/wholesale-5v-boost-enable.html) | 1 | 1.74 | X | Feeds the fan and warmer |
| [Fan, 40 × 40 × 10 mm, 5 V, black](https://www.aliexpress.com/w/wholesale-4010-fan-5v.html) | 1 | 3.14 | X | Ball bearing. Any with 32 mm hole spacing fits |
| Rocker switch 13 × 8.7 mm, 12 mm lime push button, clear acrylic 50 × 38.5 × 2 mm | 1 each | 4.00 | E | |
| Two 47 Ω 1 W resistors, 50 °C thermal cut-out, driver board | | 3.00 | E | The cut-out must break the warmer's supply by itself |
| Wire, plugs, heat-shrink | | 3.00 | E | |
| AliExpress delivery | | 4.00 | E | Everything from there, mask and syringe included |

### Box, hose and mask

| Part | Qty | £ | Basis | Notes |
|---|---|---|---|---|
| [Ensto Cubo D DPCP162412T](https://www.ilecsys.co.uk/manufacturers/ensto/cubo-d/dpcp162412t) | 1 | 34.58 | S | 240 × 160 × 121 mm, light grey polycarbonate, clear lid with a seal. Six in stock |
| iLECSYS delivery | | 9.54 | S | Their terms allow more for bulky items |
| [Breathing hose, 35 mm, 1.19 m](https://www.cranlea.co.uk/product/breathing-tube-eva-35mm/) | 1 | 27.60 | S | Made for breathing equipment. Measure its cuff before printing the port |
| Cranlea delivery | | 8.00 | E | |
| [3M 7502 type half mask, medium](https://www.aliexpress.com/item/1005009105088850.html) | 1 | 6.22 | X | Silicone, two inlet valves, one outlet valve, straps. Leave the filters off. Over 2,000 sold, but it may be a copy. 7501 is small and 7503 large. [What to expect](2-box.md#the-mask-and-its-valves) |

### Making

| Part | £ | Basis | Notes |
|---|---|---|---|
| PETG, about 0.9 kg with reprints | 20.00 | E | Counted by weight. Three full reels would be about £60 to £70 |
| Screws, nuts and inserts | 8.00 | E | [Exact list below](#fixings-and-seals) |
| O-rings and silicone cord | 5.00 | E | |
| Silicone tube 4 × 6 mm, about 1 m, and brass tube 5 mm | 5.00 | E | |
| Rubber feet, foam pads, neutral-cure silicone sealant | 7.00 | E | Not acetic sealant, which gives off vinegar fumes |
| 44 mm hole saw | 0 | | Borrowed. One saw cuts all three large holes |
| [60 mL syringe](https://www.aliexpress.com/w/wholesale-60ml-syringe.html) | 2.13 | X | |
| Citric acid | 2.00 | E | Sold as descaler. Two tubs and bicarbonate come from the kitchen |

## Fixings and seals

Counted from the model. Black button-head screws throughout.

| Item | Qty | Where |
|---|---|---|
| M3 × 12 | 8 | Inlet port and Venturi, four each, into their inner rings |
| M3 × 10 | 12 | Console to cartridge 4, console cover 4, splash guard 4 |
| M3 × 16, with M3 nuts | 4 | Fan to baffle |
| M3 × 8 | 2 | Baffle to cartridge |
| M4 × 8 | 2 | Feet, through the box's own wall-mounting holes |
| M2 × 8 self-tapping | 4 | Screen frame to cover |
| M2 × 5 | 4 | Frame to the computer board. Check the thread in its brass pillars |
| M2 × 5 self-tapping | about 10 | Small circuit boards |
| M3 brass inserts, 5 mm deep or less | 22 | Rings 8, cartridge 8, baffle mount 2, console 4 |
| M4 brass inserts | 2 | Feet |
| O-ring 48 × 3 mm | 4 | Both sides of the wall at the inlet and outlet |
| O-ring 16 × 1.5 mm | 1 | Drain |
| O-ring 18 × 2 mm | 1 | CO₂ blanking plug |
| Silicone cord, 1.5 mm | 300 mm | Between the cartridge and the box roof |
| Brass tube, 5 mm outside, 0.45 mm wall | about 60 mm | Two pressure taps and the drain |

## Printed parts

Eighteen files, about 600 g if solid. All fit a 256 mm bed, and each STL lies print side down. PETG throughout, because PLA softens near a warm sensor pocket.

| Colour | Parts |
|---|---|
| Graphite | [Venturi](../cad/stl/venturi.stl), [sensor cartridge](../cad/stl/sensor_cartridge.stl), [splash guard](../cad/stl/splash_guard.stl), [inlet ring](../cad/stl/inlet_ring.stl), [outlet ring](../cad/stl/outlet_ring.stl), [console tray](../cad/stl/pod_tray.stl), [console cover](../cad/stl/pod_cover.stl), [screen frame](../cad/stl/screen_frame.stl), [left foot](../cad/stl/foot_left.stl), [right foot](../cad/stl/foot_right.stl), [drain](../cad/stl/drain_body.stl) |
| Lime | [Inlet port](../cad/stl/inlet_port.stl), [outlet guard](../cad/stl/outlet_trim.stl), [CO₂ blanking plug](../cad/stl/co2_blank.stl), [console trim](../cad/stl/pod_trim.stl), [lettering](../cad/stl/pod_lettering.stl), [drain nut](../cad/stl/drain_nut.stl) |
| Clear | [Baffle](../cad/stl/baffle.stl) |

- **The lettering is inlaid.** Print it with the cover in one two-colour job.
- **Print gas-tight parts slowly,** with at least four walls. Test the cartridge and ports for leaks.
- **Not drawn yet:** the shroud that joins the mask to the hose. It needs the real mask in hand to measure.

## Wiring

| From | To | Link |
|---|---|---|
| Oxygen cell | NAU7802, in the console | Its own plug and a short shielded or twisted pair |
| NAU7802, BME280, SHT45, SDP810 | Computer | One shared I²C bus. Their addresses do not clash |
| DS18B20 | Computer | One wire, with a 4.7 kΩ resistor to 3.3 V |
| Battery | Rocker switch, then the computer's battery socket | The computer charges it |
| Battery line | 5 V boost, enabled by the computer | Fan, and the warmer through the driver and cut-out |

**The power switch must be on to charge,** because it sits in the battery's own lead. The screen should say so when USB is connected.

The socket pins freed by leaving off the board's camera carry the sensors. Pin numbers will be fixed with the first firmware.

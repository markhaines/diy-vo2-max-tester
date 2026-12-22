# DIY VO₂ Max Tester

> **Superseded.** Early notes, kept for their sources. The advice to build Zanppa, and to leave CO₂ out, no longer holds. See the [current options](../../docs/options.md).

Research checked 19 December 2026. **Suggested build: use the Zanppa design as a complete set** (firmware, print files and matching sensors). This is a cycling training experiment, not a validated clinical or lab VO₂ max measurement. Nothing ordered or built.

## What the video links to

* [The Unlazy Way video](https://www.youtube.com/watch?v=hLO0U-6P9Ow) links to [Rabbitcreek’s original Instructables build: Accurate VO2 Max for Zwift and Strava](https://www.instructables.com/Accurate-VO2-Max-for-Zwift-and-Strava/). The [author’s guide as a PDF mirror](https://manuals.plus/m/4943c83ae7de0bba78853bf072ab4c2483199b3e824a885589f807dbc616a18c.pdf#page=4) covers the parts, print files and Arduino code. YouTube listed English auto-captions but didn’t return them, so changes made specifically by the video creator were not verified.
* The original uses a modified half-face respirator, printed airflow passage and housing, LilyGo/TTGO T-Display ESP32, DFRobot Gravity I²C oxygen sensor, Omron D6F-PH0025AD2 differential-pressure sensor, a small LiPo and a switch. The pressure measurement estimates exhaled flow; the oxygen sensor measures exhaled O₂ concentration. The ESP32 combines them to estimate oxygen uptake. A separate app is optional for screen-only use.
* The [Omron discontinuation notice](https://www.tti.com/content/dam/ttiinc/products/PCN/Omron/Omron-OBSL-FS_047.pdf#page=3) and [DigiKey part record](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/D6F-PH0025AD2/15197358) mark the original pressure sensor obsolete. No dependable UK stock was verified.

## Recommended build and shopping list

[Zanppa’s open-source VO2Max repository](https://github.com/zanppa/VO2Max) contains the BOM, printable models, firmware, calibration instructions and companion software. Its Sensirion sensor is **not** a drop-in replacement in the original design; use the matching manifold/body and firmware.

| Part | Source | Listed each, ex VAT |
|------|--------|--------------------:|
| DFRobot SEN0322, Gravity electrochemical oxygen sensor, 0–25% vol, I²C | [Mouser UK](https://www.mouser.co.uk/en/ProductDetail/DFRobot/SEN0322?qs=sPbYRqrBIVnCRTCgFw%2FJyQ%3D%3D) | £40.46              |
| Sensirion SDP801-500Pa, digital differential pressure, ±500 Pa, **manifold mount** | [Mouser UK](https://www.mouser.co.uk/en/ProductDetail/Sensirion/SDP801-500Pa?qs=sGAEpiMZZMtiz6SYu%2FjtS1wBVrMQuhabjOO8txpg%252BeRf0HeGidQ9yA%3D%3D) · [Sensirion specs](https://sensirion.com/products/catalog/SDP801-500Pa) | £27.43              |
| DFRobot SEN0251, BMP388 ambient pressure/temperature breakout | [Farnell UK](https://uk.farnell.com/dfrobot/sen0251/barometric-pressure-sensors-module/dp/3879705) · [Mouser UK listing](https://www.mouser.co.uk/en/c/embedded-solutions/engineering-tools/sensor-development-tools/?tool+is+for+evaluation+of=BMP388) | £5.18               |

Two main sensors: **£67.89 ex VAT / about £81.47 inc VAT**. All three: **£73.07 ex VAT / about £87.68 inc VAT** at the listed prices, before delivery. These are component prices, not a checkout quote; recheck stock, VAT and shipping before ordering. [Mouser price terms](https://www.mouser.co.uk/en/saleterms/).

Also allow for the specified **LilyGo T-Display ESP32 with 1.14-inch screen**, a compatible half-face mask body, the Zanppa print set (the X2D can print the parts), valve membrane material, a 14500 Li-ion cell and terminals for this version, I²C distribution board and wiring, O-rings, screws and soldering. See the repository for the supported display and mask references. This version does not use the same battery/form factor as the original by default.

## AliExpress comparison

* [Dedicated SEN0322 listing](https://www.aliexpress.com/item/1005012585884673.html) showed **£95.79** in UK search results, already more than the Mouser oxygen sensor alone. This was a displayed marketplace price, not a verified checkout or authenticity check.
* [Multi-part listing](https://www.aliexpress.com/item/1005012653490440.html) showed **from £7.71** and lists many part numbers. The price for the **SEN0322 option** was not verified; do not treat that headline as the oxygen sensor price.
* No cheaper exact listing was verified for either the SDP801-500Pa or the discontinued Omron. The Zanppa author sourced the main electronics from Mouser and used AliExpress for the display and mask; the repository lists the original sellers.

## Build and validation order


1. Choose one design before ordering. For the Zanppa route, keep its BOM, 3D models and firmware together. Confirm body, mount and connectors before printing.
2. Print the body and valve parts, assemble and solder the controller and sensor board, then flash the firmware. Bench-check that all three sensors report plausible stable readings.
3. Follow the repository's airflow and O₂ calibration steps. Bench-check airflow, valve operation, mask seal and repeatability before considering wearing it. Moisture, a leaking seal or an uncalibrated flow sensor can invalidate the estimate.
4. Don’t use a prototype for hard efforts if it restricts breathing or hasn’t been independently checked for airflow and valve function. Treat any value as experimental, not a medical reading or proven substitute for a supervised lab test.


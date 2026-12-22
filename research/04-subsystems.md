# 4. Subsystems

Prices include VAT unless stated, read on 19 December 2026. Delivery excluded. "Seen" means the price was on the page, "excerpt" means a search extract.

## Oxygen: the DFRobot SEN0322 is unsuitable as the measuring sensor

The module carries a [Winsen ME2-O2-Ф20 cell](https://dfimg.dfrobot.com/wiki/19328/SEN0322_oxygen-sensor_datasheet_1.0.pdf) with a response time up to 15 s, 2% repeatability and a board step of [0.15 vol%](https://wiki.dfrobot.com/sen0322/). One step is 3 to 5% of VO₂ at hard effort [calc]. It also hides the raw voltage, stores its calibration as [one byte, about 0.6% per step](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/DFRobot_OxygenSensor.cpp) and has no pressure or humidity correction. Use it for a demonstration only. In design A it raised peak error from 4.0% to 6.4% RMS, to save about £25 [sim].

| Choice | Response | Price | Verdict |
|---|---|---|---|
| R-17S1 diving cell, 24-bit converter | [under 6 s](https://www.teledyne-ai.com/en-us/Products_/Documents/Brochures/broc_r17med.pdf) for the related MED version [maker] | [£73.20](https://www.narkedat90.com/sensors/analyser-cells.html) seen | Second choice. No pressure range published |
| **AO2 CiTiceL, 24-bit converter** | [under 5 s](https://dfimg.dfrobot.com/nobody/wiki/c5b6e77ef61f18172ffda4a2e4ebec19.pdf) [maker] | £48.75 excerpt | **First to test.** Rated 0.5 to 2.0 bar and tested against 16% CO₂ [maker]. Confirm it is genuine. Full settling takes up to 40 s |
| [LOX-02-F](https://sstsensing.com/wp-content/uploads/2025/06/DS0145rev4_LOX-02-F.pdf), optical, flow-through | under 10 s [maker] | about $117 excerpt | Good independent second sensor |
| [FDO2](https://www.pyroscience.com/en/downloads/legacy?file=files%2Fwebsite_data%2FDownloads%2FManuals%2FMeters%2FDatasheet_FDO2.pdf&cid=24471) | under 2 s | $600 excerpt | ±0.5 vol% is too coarse for the price |
| [Paracube Sprint](https://cdck-file-uploads-europe1.s3.dualstack.eu-west-1.amazonaws.com/arduino/original/4X/7/6/8/7687ef48cf944fd42076ac943736cae3a95aee91.pdf), paramagnetic | 0.25 s | no price found | Breath-by-breath only |

**Why 24 bits.** An 11 mV cell gives 5.3 µV for 0.01 vol%, below the 7.8 µV step of the common ADS1115 [calc]. A [£5.60 NAU7802 board](https://thepihut.com/products/adafruit-nau7802-24-bit-adc-stemma-qt-qwiic) is enough. The [adopted build](../designs/2-box.md#known-traps) uses it with the cell grounded and the amplifier bypassed.

**What makes it accurate is conditioning.** A [laboratory analyser using a fuel cell](https://www.sablesys.com/wp-content/uploads/FC-10-vF.pdf) claims 0.1% accuracy and under 0.01% per hour drift at constant temperature with pressure compensation [maker]. Nobody appears to have published a linearity test of a hobby cell between 15 and 21%. **This is the largest open technical question, and the [first experiment](10-roadmap-and-risks.md) is designed to answer it.**

## Carbon dioxide: leave space, do not buy first

| Choice | Error near 4% | Price | Verdict |
|---|---|---|---|
| **[SprintIR-W 20%](https://www.gassensing.co.uk/wp-content/uploads/2025/09/SprintIR-W-Data-Sheet-Rev-4.14.pdf)** | ±0.21 vol% before calibration [maker] | [£245.88](https://www.digikey.co.uk/en/products/detail/gas-sensing-solutions-ltd/SPRINTIR-WF-20/9952881) seen | First choice, with certified gas |
| [STC31-C](https://www.farnell.com/datasheets/4436995.pdf) | [±0.42 vol%](https://sensirion.com/media/documents/45B45DA4/666C0401/Sensirion_Thermal_Conductivity_AN_STC31-C_Design_Guide.pdf) in breath, 2 SD [maker] | about £61 excerpt | Leak alarm, weak RER |
| SCD30, SCD4x, MH-Z types | not specified near 4% | | Reject |

A 0.42 vol% error is about 10% of RER, too much to judge a maximal effort.

## Flow

| Choice | Range | Verdict |
|---|---|---|
| **Printed Venturi, 26 to 21 mm, [SDP810-500Pa](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf)**, £32.92 excerpt | to about 810 L/min [calc] | **First choice** |
| Zanppa's 26 to 19 mm | saturates at about 590 L/min [calc] | Too close to the 565 L/min peak |
| Sensirion SFM3019, SFM3300, SFM3003 | 240 to 300 L/min | Reject: breath peaks exceed them, before or after a rigid chamber |
| [Cortex Triple-V turbine](https://www.cranlea.co.uk/product/triple-v-turbine-with-sieve/) | 1,200 L/min | Excellent, £918 to £943 without the pickup |
| [BK-G4 gas meter](https://www.bellflowsystems.co.uk/en/flow-meters-by-application/gas-flow-meters/diaphragm-gas-meter-models/elster-bk-gas-meters-mid-approved/) | 100 L/min | £142. Reference for bags and steady flow only |
| Used heated pneumotach | varies | Good if one turns up |

Rules: sample pressure at 100 Hz or faster and **take the square root before averaging**. Averaging pressure first over-reads a half-sine breath by about 11% [calc]. Auto-zero in the no-flow half of each breath. Keep the integration threshold at or below about 0.3 Pa: the 1 Pa threshold used by Zanppa loses little at peak but about 6% at 40% of maximum with the wider throat [sim].

Accuracy must come from calibration. The often cited [printed Venturi study](https://www.mdpi.com/1424-8220/24/17/5622) had an 8 mm throat and individual strokes from -2.9 to +2.8%, so it does not validate this geometry [checked].

## Mask, mouthpiece and valves

**Start with a mouthpiece and nose clip, not a mask.** It removes the face seal, the hardest leak to detect, and it can be spat out in an instant. [Mouthpiece £16.80](https://www.cranlea.co.uk/product/hans-rudolph-mouthpiece/), nose clip £1.80 to £18. Drawbacks: dry mouth, saliva, no speech, so agree a hand signal.

| Choice | Price | Verdict |
|---|---|---|
| **[Hans Rudolph 2700 valve](https://www.cranlea.co.uk/product/hans-rudolph-nrb-valve/)** | £468 | Known resistance: [about 2.5 cmH₂O at 300 L/min](http://www.aivision.co.jp/opwp/wp-content/uploads/2022/11/TWO-WAY-NON-REBREATHING-VALVES_DataSheet.pdf), read off a graph |
| [Sporting Edge tee and one-way valves](https://www.trainingwithaltitude.co.uk/category/spares-and-attachments) | £4.37 and £4.50 | Bore and resistance unpublished. Bench test first |
| Hans Rudolph 7450 mask and headgear | £162 | Best mask. Maker rates it for [25 disinfection cycles or 6 months](https://www.cranlea.co.uk/wp-content/uploads/2023/03/7450-Series-Mask.pdf) |
| VacuMed KM400 | about US$32 with strap | Described for rest or moderate exercise. See the [mask comparison in pull request 2](https://github.com/markhaines/diy-vo2-max-tester/blob/89693e4/docs/parts-and-fit.md) |
| 3M and other industrial respirators | varies | Reject: filter ports carry inhaled air and the exhaust is not collectable without modification |

An FFP2 respirator's limits are set at [95 and 160 L/min](https://www.lisungroup.com/wp-content/uploads/2020/05/BS-EN-149-2001A1-2009-Standard-Free-Download.pdf) [excerpt]. They say nothing about maximal exercise.

## Water and gas conditioning

At 100 L/min, breath saturated at 34 °C carries about 225 g of water an hour, and 129 g of it condenses on cooling to 20 °C [calc]. A 15 minute ramp drops 20 to 40 mL.

Default: hose falling to a trap, a warm block (35 to 37 °C, inside the cell's 40 °C limit), and temperature, humidity and pressure measured **beside the cell**. With those three readings the dry fraction is a calculation. Nafion (£82 to £447 a metre, [ex VAT](https://www.fluidcontrols.co.uk/products/nafion-tubing/)) is an upgrade, not a requirement.

## Electronics and software

| Job | Choice |
|---|---|
| Acquisition | [Pico 2 W, £6.70](https://thepihut.com/products/raspberry-pi-pico-2-w), or ESP32, streaming raw samples with one clock |
| Calculation | Python on a laptop, so every old session can be recomputed |
| Power, heart rate, trainer | [bleak](https://github.com/hbldh/bleak), [pycycling](https://github.com/zacharyedwardbull/pycycling), [openant](https://github.com/Tigge/openant). Read FIT with [fitdecode](https://github.com/polyvertex/fitdecode) |

A microcontroller should not calculate the result. Every firmware fault in [file 5](05-maths-and-firmware-audit.md) would have been repairable afterwards had raw data been saved. Zwift, Bluetooth, ANT+ and FIT work is secondary: record power and heart rate with timestamps and stop there until the analyser is proved.

Use a certified low-voltage supply or batteries, and no mains wiring near a sweating rider.

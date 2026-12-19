# 5. Mathematics and firmware audit

The equations were derived independently, coded in [physics.py](../../simulation/vo2sim/physics.py) and tested in [test_model.py](../../simulation/tests/test_model.py). They were then compared with the published firmware.

## The correct calculation

All volumes are litres per minute, dry, at 0 °C and 1013.25 hPa (STPD). Fractions are of dry gas. Subscripts: I inspired, E expired.

1. **Flow from a Venturi.** `q = Cd · K · √(2Δp/ρ)`, where K depends on the two bore areas and ρ is the density of the moist gas in the throat. Take the square root of every sample, then average.
2. **Moist density.** `ρ = [(P - pw)·Mdry + pw·18.015] / (R·T)`. Dry gas uses `P - pw`, not P.
3. **STPD.** `V = q · 273.15/(273.15 + t) · (P - pw)/1013.25`. BTPS (37 °C, saturated) is used only to report ventilation. From BTPS to STPD the factor is 0.826 at sea level.
4. **Dry oxygen fraction.** Electrochemical cells respond to partial pressure: `FO2 = reading · (Pcal - pw,cal) / (P - pw)`.
5. **Inert gas balance (Haldane).** Nitrogen and argon are neither used nor made, so `VI·(1 - FIO2 - FICO2) = VE·(1 - FEO2 - FECO2)`.
6. **Oxygen uptake and CO₂ output.** `VO2 = VI·FIO2 - VE·FEO2` and `VCO2 = VE·FECO2 - VI·FICO2`. `RER = VCO2/VO2`.
7. **Oxygen only.** With an assumed RER: `VO2 = VE·(FIO2 - FEO2) / [1 - FIO2·(1 - RER)]`, or from the inspired side `VI·(FIO2 - FEO2) / [1 - FEO2·(1 - RER)]`.
8. **Averaging.** Expired fractions must be weighted by volume: `FE = ΣFE,i·VE,i / ΣVE,i`. A well-mixed chamber does this physically.
9. **Gas stored in the chamber.** Over a window add `Vchamber·(FE,end - FE,start)` to the expired oxygen account.
10. **Energy.** Weir: `kcal/min = 3.941·VO2 + 1.106·VCO2`. Without CO₂, an assumed RER costs at most about ±3.5%.
11. **Which RER to assume.** Without CO₂, use a curve by effort, not one number. Typical values from 979 tests: 0.82 at 40% of peak, 0.87 at 55%, 0.91 at 70%, 1.02 at 90% and 1.10 at peak, ±0.12. A fixed 0.85 adds about 4.4% at peak [sim].
12. **Inlet air.** FIO2 is the measured room value, not 0.2093. See [file 7](07-validation-and-safety.md#room-air-is-part-of-the-instrument).
13. **VO₂peak.** The highest 30 s or 60 s mean, with the window always stated. In 979 real maximal tests a 15 s window gave a median 1.7% more than a 60 s window, and more than 3.6% in one test in ten. Call it VO₂max only with a plateau or a verification stage.

## What each mistake costs

At about 3.6 L/min unless stated.

| Mistake | Effect on VO₂ | Basis |
|---|---|---|
| Saturated gas at the oxygen cell treated as dry | +7% at 25 °C to +17% at 35 °C, for expired O₂ of 16.5% | calc |
| STPD missed altogether at 35 °C | about +19% | calc |
| Syringe litres compared with an STPD volume | +19.5% | calc, see Z1 |
| Equal inspired and expired volume assumed (RER 1) | -3.1% at RER 0.85, +2.1% at 1.10, +3.1% at 1.15 | calc |
| 0.1 vol% oxygen error | 2.3% with oxygen only, 2.8% with two gases | sim |
| 0.6 vol% CO₂ error | 3.5% | sim |
| Room oxygen 0.1 vol% lower than assumed | +2.6% at peak | sim |
| 1% loss of expired gas before the meter | -1% | sim |
| Flow and gas 50 ms out of step, breath-by-breath | about ±6% at peak | sim |
| Meter gas temperature wrong by 5 °C | 1 to 2% | sim |
| Discharge coefficient 0.95 ignored | +5% | calc |
| Breaths weighted equally, not by volume | 0.2% or less in 60 replayed real tests, partly because the slow cell blurs neighbouring breaths. Several percent for very uneven breaths | sim |

The last line corrects an emphasis in the [earlier review](https://github.com/markhaines/diy-vo2-max-tester/blob/89693e4/docs/design-review.md#two-calculations-need-checking-before-any-order). Its worked example is arithmetically right. In normal hard breathing the effect is far smaller than water vapour or calibration, which it did not cover.

## Zanppa, revision fd9d4d2

| # | Finding | Effect |
|---|---|---|
| Z1 | **The syringe menu absorbs the gas correction.** Volume is [converted to STPD](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/sensorTask.cpp#L371-L373) at an assumed 35 °C, then [nominal syringe litres are divided by it](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/menu.cpp#L482-L515). Repeating the syringe check then looks perfect | **+19.5%** |
| Z2 | **Nothing corrects the oxygen cell for water vapour or pressure**, anywhere in the code | **+7 to +17%** if the gas is saturated |
| Z3 | Dry-air density [uses total pressure](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/sensorTask.cpp#L346), not total minus vapour | -2.7%, hidden by a syringe calibration |
| Z4 | No discharge coefficient | +2 to +9% without a syringe |
| Z5 | The room-air baseline [can only rise](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/sensorTask.cpp#L311), so noise raises it | +3.4% per 0.15 vol% step |
| Z6 | [Equal volumes assumed](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/sensorTask.cpp#L421) | -3 to +4% with RER |
| Z7 | [1 Pa integration threshold](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/sensorTask.cpp#L98) | Large at rest, under 1% above about 80 L/min |
| Z8 | [Highest single block](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/sensorTask.cpp#L424), 15 s by default, is called VO₂max | Reads high, by an amount that grows with noise |
| Z9 | A failed oxygen read silently [returns the previous value](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/DFRobot_OxygenSensor.cpp) | Either direction, undetectable |
| Z10 | CO₂ reading is a [stub](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/sensorTask.cpp#L320) | No RER |

### The faults together

The arithmetic was ported and fed a synthetic ramp with saturated gas at 28 °C at the cell and a true discharge coefficient of 0.97 [sim, both values assumed].

| Version | 40% stage | 70% stage | Peak |
|---|---|---|---|
| As published, no syringe calibration | +11% | +12% | +18% |
| **As published, after using its own syringe menu** | **+29%** | **+31%** | **+38%** |
| Syringe menu used and corrected, water ignored | +7% | +8% | +14% |
| Syringe, density and water corrected, breaths volume-weighted | -1% | 0% | +3% |

**The last row is not proof that four fixes make it accurate.** It is near zero partly by cancellation: with an instant oxygen cell in place of the assumed 6.5 s lag, the same corrected code reads 13 to 14% high, because it samples oxygen at the end of each breath.

**Following the published calibration instructions makes the reading worse.** The error also grows with intensity, so it would exaggerate VO₂max and distort a threshold. Z1 and Z3 follow from the code. The size of Z2 depends on how wet the gas really is at the cell, and that has not been measured.

## Other firmware

| Project | Finding | Effect |
|---|---|---|
| Hewitt, MeteoScientific, KTH, zhaojia511, VO24U, Karlfeldt | [STPD by density ratio](https://github.com/salbito/VO2max/blob/fa20b9f177658e1ac42ffcab0de4bfe97c15e856/VO2max/VO2max.ino#L844), which counts water as gas | +3.8% |
| Hewitt and seven copies | [RER multiplied by 44/32](https://github.com/salbito/VO2max/blob/fa20b9f177658e1ac42ffcab0de4bfe97c15e856/VO2max/VO2max.ino#L798-L801), and anything over 1.5 shown as 0 | RER +37.5%: a true 0.90 shows 1.24, above 1.09 shows 0 |
| Same | [Calibration outside 0.8 to 1.2 is discarded without warning](https://github.com/salbito/VO2max/blob/fa20b9f177658e1ac42ffcab0de4bfe97c15e856/VO2max/VO2max.ino#L957-L962) | User believes it is calibrated |
| Same | Oxygen averaged over about 50 s, flow over a few breaths | About +10% at the end of a ramp, [calc with an assumed rate of change] |
| KTH 2025 | [Density fixed](https://github.com/Elin310/VO2max/blob/b017c0210054d7830389327f82a43592b55d0c9b/arduino%20v1.1/source/VO2max.ino#L849-L859) at 15 °C and sea level | -4.3%, plus weather and altitude |
| Karlfeldt | [Ventilation divides breath volume by exhalation time only](https://github.com/jesperKarlfeldt/VO2_Mask/blob/2370be2e9f788dee030d9901252387d49e862da8/tools/ble_vo2_stream/vo2_ble_plot.py#L413-L420) | About **double** |
| TEEP | [Syringe routine compares litres with litres per minute](https://github.com/nguyen-ngoc-thuan/VO2Max-TEEP/blob/da52cb639160caf11d2958ddd9482fa313d75a7b/src/menu.cpp#L76-L120) | Calibration is rejected without telling the user |
| atahmasi | [Fixed 77 kg and a missing factor of ten](https://github.com/atahmasi/VO2-Max-Respirator/blob/7705f7f4e8ee799cd932b37cc76813eb69859d8a/VO2.c#L88) | Ten times low |
| gigihAja | [`VE *= 3`](https://github.com/gigihAja/Indirect-Calorimetry/blob/d8e730467135fc19195b1de36acd2ef77acf3234/src/indirect-calorimetry/indirect_calorimetry.cpp#L124-L127) | Three times high |

None of this was compiled or run on hardware. The findings come from reading the code, and two reviewers found Z1, Z2 and Z3 separately.

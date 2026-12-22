# 1. DIY projects

27 public repositories were cloned or read, with forum builds, theses and papers in seven languages. Code was read, not compiled. Tags are explained in [file 2](02-commercial-systems.md).

## Findings

1. **No DIY project has published paired data that would support an accuracy claim.** Three informal lab comparisons exist, all from one design family, and they disagree.
2. **There are few independent designs.** Most repositories copy one 2022 sketch, including its mistakes. Two that agree are not two pieces of evidence.
3. **The layout that suits a stationary bike is the least published.** One German cyclist built an off-bike mixing chamber after a mask-mounted version failed, and released no files.
4. **Nothing found should be built as published.** Several parts are worth borrowing.

## Every lab comparison found

| Builder | Comparison | Result | Weakness |
|---|---|---|---|
| [Rabbitcreek](https://www.instructables.com/Accurate-VO2-Max-for-Zwift-and-Strava/), step 6 | Lab cart, one person, two treadmill levels | "Nearly identical" | No table. Below maximum |
| Rissel, [comments on the same page](https://www.instructables.com/Accurate-VO2-Max-for-Zwift-and-Strava/) | Trained athletes in a professional lab | Good until the end, then "about 10% too high" | Number of people not given |
| The Unlazy Way, [article](https://boxlifemagazine.com/homemade-oxygen-test-device-lab-comparison/) on the [video](https://www.youtube.com/watch?v=hLO0U-6P9Ow) | One rider, 100 W plus 30 W every 4 minutes, separate days | 5 to 10 ml/kg/min high throughout, about 20% | Correction fitted to the same data |

All [builder]. Rissel's overshoot fits the code: oxygen is smoothed over ten readings [taken every 5 s](https://github.com/salbito/VO2max/blob/fa20b9f177658e1ac42ffcab0de4bfe97c15e856/VO2max/VO2max.ino#L391-L392) while ventilation uses only a few breaths, so late in a ramp old, lower oxygen is multiplied by new, higher airflow. The 20% result is within the range expected from uncorrected water vapour. Neither explanation has been tested.

## Candidates

Costs are UK parts estimates from seen or excerpt prices. They exclude a syringe, printing and postage.

| Project | Design and parts | Cost | Files | Evidence | Build today? |
|---|---|---|---|---|---|
| [Zanppa](https://github.com/zanppa/VO2Max), 2024 to 2025 | Valved half mask, 26/19 mm Venturi, SDP8xx-500Pa, SEN0322, BMP388 | £120 to £150 | STEP, STL, PCB, firmware, GPL-3.0 | None. "Still a prototype" | **Buildable, the most complete package, but not recommended.** Do not trust the numbers |
| [Matluck v2](https://github.com/matluck/VO2Max_v2), 2026 | Zanppa with a new housing | same | same | Bench use only by its own README | Firmware identical to Zanppa |
| [TEEP](https://github.com/nguyen-ngoc-thuan/VO2Max-TEEP), 2026 | Zanppa concept, new firmware | same | GPL-3.0 | None | Flow calibration can never apply |
| [Rabbitcreek 2021](https://www.instructables.com/Real-VO2Max-Measure-Your-Athletic-Potential/) | Snorkel mouthpiece, hose, Venturi, SEN0322, SCD30 | £150 to £180 | [Code](https://github.com/rabbitcreek/O2Max) and STL | Home-made syringe, about ±8% | Partly |
| [Rabbitcreek 2022](https://www.instructables.com/Accurate-VO2-Max-for-Zwift-and-Strava/) | 3M half mask, 16 mm Venturi, Omron D6F, SEN0322 | £110 to £130 | [Code](https://github.com/rabbitcreek/wahoo), 3MF | See above | No. Pressure sensor discontinued |
| [Hewitt and Rissel](https://github.com/salbito/VO2max), 2022 to 2023 | As above with a barometer, 16 or 20 mm throat, optional SCD30 | £130 to £190 | Code, no licence | See above | Partly |
| [MeteoScientific](https://github.com/meteoscientific/VO2max), 2023 | Copy of Hewitt with a guide | same | No licence | "Nothing works well yet" | Abandoned |
| [KTH 2025](https://github.com/Elin310/VO2max) and [2026](https://github.com/shouroukjommaa94/VO2max---MASK) | MeteoScientific with a ±250 Pa sensor and CO₂ | £150 to £200 | No licence | Four adults, two stages, no external reference | No. The 2026 team could not complete a rebuild |
| [Karlfeldt](https://github.com/jesperKarlfeldt/VO2_Mask), 2026 | KTH hardware, raw 200 Hz stream to a PC | £180 to £230 | No licence | None | Partly |
| [Rennrad-news](https://www.rennrad-news.de/forum/threads/spiro-in-einer-tupperdose.198317/), 2025, German | Valved mask, 32 mm hose, plastic-box chamber, inlet Venturi, warmed O₂ and STC31 | £190 to £270 | **None** | Rides at 265 and 400 W, no reference | As a concept |
| [Sinha thesis](https://www.shashsinha.com/thesis.pdf) | Venturi, SDP810, SEN0322, SCD30 | under US$250 | Thesis | Bench only | Partly |
| [atahmasi](https://github.com/atahmasi/VO2-Max-Respirator) | Pico, analogue cell, own PCB | | Code | "How accurate is it? Who knows!" | No |
| [gigihAja](https://github.com/gigihAja/Indirect-Calorimetry), Indonesian | ESP32, SCD30, DFRobot O₂ | | Code | None | No. Multiplies ventilation by 3 |
| [Csav20](https://github.com/Csav20/vt1-vt2), Spanish | Hewitt derivative for thresholds | | Code | Photograph | No |
| [stephenverderame](https://github.com/stephenverderame/Calorimeter), 2020 | Hot-wire flow, CO₂, no O₂ sensor | | Code | None | No |
| [COBRA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10007297/), MIT | Passive 1.5% proportional sampling into a tiny chamber | sensors under US$250 | Papers and patents, no plans | **14 people, bias 0.01, limits -0.24 to +0.27 L/min** | No. [Patented](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11464426) |

The earlier [design review](https://github.com/markhaines/diy-vo2-max-tester/blob/89693e4/docs/design-review.md) covers Zanppa, KTH, Sinha and the German build in more depth and is not repeated here.

## Family tree

```mermaid
flowchart TD
  R1[Rabbitcreek 2021: real CO2, nitrogen balance] --> R2[Rabbitcreek 2022: CO2 removed]
  R2 --> RI[Rissel 2022] --> H[Hewitt 2023]
  H --> M[MeteoScientific 2023] --> K[KTH 2025] --> K2[KTH 2026]
  K --> KA[Karlfeldt 2026: new streaming code]
  M --> MX[teerytko, davidzof, mavxg]
  H --> F[zhaojia511, VO24U, Pr1st0n, IvanVassi, Csav20]
  H -. ideas only .-> Z[Zanppa 2024: complete rewrite]
  Z --> MA[Matluck 2026: same firmware]
  Z --> T[TEEP 2026]
  X[Independent: Rennrad-news, COBRA, Sinha, atahmasi, gigihAja]
```

Evidence: Hewitt, MeteoScientific and KTH share a first commit (`692c4da`). Forks share 62 to 100% of their lines with Hewitt's sketch, Zanppa 2%. A physically wrong RER line, [`(vco2Total * 44) / (vo2Total * 32)`](https://github.com/salbito/VO2max/blob/fa20b9f177658e1ac42ffcab0de4bfe97c15e856/VO2max/VO2max.ino#L798), appears in eight repositories. Zanppa's README calls itself a complete rewrite of Hewitt's project. It still uses the same concept and oxygen cell, so agreement between the two would not reveal a cell error.

A capability was lost on the way. The 2021 original [measured CO₂ and applied a nitrogen balance](https://github.com/rabbitcreek/O2Max/blob/d4ae6e9719770ca530ef83d199909a06590666c5/o2maxCo2O2WtTFTFinal.ino#L251-L256). The 2022 version feeds the same formula [an invented CO₂ value](https://github.com/rabbitcreek/wahoo/blob/0022e80e716508f95b613b36c59f9b3dfbaa2dc5/FinalZwiftConnect.ino#L211), so the correction does nothing.

## Borrow, improve, avoid

| Borrow | From | Change first |
|---|---|---|
| Valved interface, hose, meter at the inlet, chamber, warmed sensors | Rennrad-news | Add a mixing test and humidity correction |
| Venturi geometry, CAD and pressure sensor family | Zanppa | Open the throat to 21 mm. Measure the discharge coefficient |
| Raw 200 Hz pressure with a sample index | Karlfeldt | Add every other signal and fault flags |
| Two-gas (Haldane) function | [TEEP](https://github.com/nguyen-ngoc-thuan/VO2Max-TEEP/blob/da52cb639160caf11d2958ddd9482fa313d75a7b/src/vo2_calc.cpp#L112-L138) | It is correct, but nothing in TEEP calls it |
| VO₂max windows and plots | [spiro](https://github.com/ropensci/spiro), R, MIT licence | Nothing |

**Avoid:** a 16 mm throat with a 250 Pa sensor, which clips at about 88 L/min. Gas correction by density ratio. Any calibration that compares a corrected volume with syringe litres. A room-air baseline that can only rise. Reporting the highest short block as VO₂max.

Zanppa and TEEP are GPL-3.0: reusing their code brings that licence. Several others have no licence, so their code cannot be copied.

## Gaps

Searches outside English and German were shallow. The Unlazy Way transcript and later Instructables comments could not be opened, so other comparisons may exist. No open-hardware mixing-chamber calorimeter for exercise was found.

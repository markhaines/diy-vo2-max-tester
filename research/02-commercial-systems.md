# 2. Commercial systems

What the money buys, how well the products really perform, and whether one should be bought instead. Researched 19 December 2026.

Tags used in every file: **[checked]** read in the source. **[excerpt]** seen only as a search extract. **[maker]** a manufacturer's claim. **[builder]** a builder's own report. **[calc]** our arithmetic. **[sim]** our simulation. **[judgement]** engineering opinion.

## Findings

1. **Professional accuracy is worse than most people assume.** In 57 working systems, all freshly calibrated by their own staff, mean absolute VO₂ error was 4.4%. The worst reading, 21.8%, came from a VO2 Master wearable, three of which were included. **Research laboratories averaged 6.4% (14 systems, 9 of them inside 5%)**, hospitals 3.5%. 40% of systems were inside 3%, 72% inside 5% and 93% inside 10%. Age and yearly maintenance did not predict accuracy. [checked: [Van Hooren 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13150039/), Tables 2 and 3]
2. **Passing separate flow and gas calibrations proves little.** Those carts had all passed. Only a whole-system test found the errors.
3. **The sensors are often ordinary.** Many €15,000 to €30,000 carts use a galvanic oxygen cell, the type a hobbyist can buy. The advantage is sampling, drying, timing, calibration and validation. [judgement, from the sensor table in [Van Hooren 2024](https://bartbongers.com/wp-content/uploads/Van-Hooren-et-al.-2023-accuracy-15-CPET-systems.pdf)]
4. **A good bench result can fail on a person.** Calibre averaged 0.23% VO₂ error on a simulator in 2024. After firmware changes a second study reported average errors above 20% in human cycling. That study analysed four people, never put the changed firmware back on the simulator, and its authors suspected firmware, while the maker suggested vapour. [checked: [five-system study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12831196/)]

## How they work

| System | Flow | O₂ | CO₂ | Sampling |
|---|---|---|---|---|
| COSMED Quark | Turbine | Paramagnetic | Infrared | Breath-by-breath, optional chamber |
| COSMED K5 | Turbine | Galvanic | Infrared | Breath-by-breath, or [2 mL chamber with proportional micro-sampling](https://pmc.ncbi.nlm.nih.gov/articles/PMC7584194/) |
| CORTEX MetaLyzer, MetaMax 3B | Turbine | Galvanic | Infrared | Breath-by-breath, [about 1 m of Nafion](https://www.cranlea.co.uk/wp-content/uploads/2023/03/Calibration_Manual.pdf) |
| Vyntus CPX | Turbine | Galvanic | Infrared | Breath-by-breath, optional chamber |
| ParvoMedics TrueOne 2400 | Heated pneumotach | Paramagnetic | Infrared | [4 L mixing chamber](https://www.parvo.com/ParvoMedicsTrueOne2400Brochure.pdf) [maker] |
| COSMED Fitmate | Turbine | Galvanic | **None**, RQ 0.85 assumed [excerpt] | Small chamber |
| VO2 Master Pro | Differential pressure | Galvanic | **None** | On the mask |
| PNOĒ | Thermal | Galvanic | Thermal conductivity | On the mask |
| Calibre | Thermal | Electrochemical | Thermal conductivity | On the mask |
| KORR | not established | not established | Infrared [excerpt] | not established |

## What the buyer pays for, and what can be copied

| Function | Commercial practice | Copy it at home? |
|---|---|---|
| Average expired gas | Passive chamber, or proportional sampling | **Yes**, the passive chamber |
| Water vapour | Nafion line, or assume saturation at 31 to 34 °C | **Yes**: measure temperature and humidity at the cell |
| Volume calibration | 3 L syringe at several speeds | **Yes**, about £335 |
| Gas calibration | Room air plus a certified mix near 16% O₂ and 4 to 5% CO₂ | **Yes**, about £200 to £250 for the cylinder |
| Aligning flow with gas | Measured delay plus analyser response | **Avoid it** with a chamber and steady stages |
| Fast analysers | About 100 ms ([K5 brochure](https://invermedica.co/wp-content/uploads/2020/08/K5_Brochure_EN_C04325-02-93_A4_web.pdf)) [maker] | **No**, and a chamber removes the need |
| Whole-system proof | Metabolic simulator or Douglas bag | **Partly**, with metered nitrogen, see [file 7](07-validation-and-safety.md) |

## Independent performance

| Device | VO₂ against a simulator | Source |
|---|---|---|
| Quark CPET | +0.60 ± 1.18% | [Van Hooren 2024](https://bartbongers.com/wp-content/uploads/Van-Hooren-et-al.-2023-accuracy-15-CPET-systems.pdf) |
| Vyntus CPX | +1.15 ± 1.07% | same |
| MetaMax 3B, MetaLyzer 3B | +1.64 ± 1.87%, +2.85 ± 2.22% | same |
| K5 | -7.80 ± 2.93% | same |
| PNOĒ | +8.25 ± 5.72%, with ventilation +44.3% | same |
| VO2 Master Pro | -11.68% | same |
| VO2 Master, two units | mean +0.6%, range -9.3 to +4.8% | [Thiessen 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11780302/) |
| VO2 Master, KORR | 7.86 ± 4.53%, 4.66 ± 2.14% | [five-system study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12831196/) |

In people, the [ParvoMedics cart matched Douglas bags](https://doi.org/10.1007/s00421-006-0255-0) from rest to 250 W, with day-to-day variation of 4.7 to 5.7%. The [MetaMax 3B read 10 to 17% high](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371330/) in eight cycling adolescents despite a simulator error under 2%.

**The strongest evidence in favour of a low-cost chamber design** is COBRA, with sensors costing under $250. Against a ParvoMedics cart in 14 people it averaged 0.01 L/min high, with 95% limits of agreement of -0.24 to +0.27 L/min, up to 76% of peak uptake ([paper](https://doi.org/10.3390/s23052472), already cited in [pull request 2](https://github.com/markhaines/diy-vo2-max-tester/pull/2)). A research institute built it, so it shows what cheap sensors can do, not what a first home build will do.

## Should one be bought?

| Route | Price | Verdict |
|---|---|---|
| Calibre, new owner | [€649](https://calibrebio.com/products.json), about £715 landed [calc] | Not yet. Oxygen cell [not replaceable, no gas calibration](https://calibrebio.com/pages/faq), and no independent test of the new production |
| OpenSpiro | [€999 planned](https://openspiro.com/), 2027, EU only | Watch. No validation data |
| VO2 Master | [£5,950 to £6,700](https://www.stanleysports.co.uk/product-category/vo2-master/), VAT not stated | No. Oxygen only, weak agreement between units |
| PNOĒ, K5, Fitmate, KORR | Quote or subscription | Outside an affordable budget |
| Used cart | Asking prices about £400 to £1,400 [excerpt] | Only if shown calibrating on gas, with software and licence, and then tested end to end |
| Used medical gas module | $750 recertified [excerpt] | Later experiment. No completed DIY VO₂ build using one was found |
| **Lab test** | **£30 to £244** | **Best value for a trustworthy number** |

Lab prices read on provider pages: [Teesside](https://www.tees.ac.uk/schools/shls/sport-performance.cfm) £30, or £40 with lactate, open to the public and offered on a bike. [Bucks](https://www.bucks.ac.uk/life/facilities/human-performance-exercise-and-wellbeing-centre/book-session) £75. [Derby](https://www.derby.ac.uk/business-services/facilities/human-performance-unit/packages/cycling/) £120 to £180. [London South Bank](https://shortcourses.lsbu.ac.uk/ecommerce/viewitem/id,3) £140. [Coventry](https://www.coventry.ac.uk/study-at-coventry/colleges-and-schools/engineering-environment-and-science/science/sportsclinics/sport-and-exercise-science/) £150. [Salford](https://www.salford.ac.uk/our-facilities/exercise-physiology-testing) £165. [Loughborough](https://www.lboro.ac.uk/sport/support-services/physiology/triathlon/) £215 to £244. Use the same lab and the same cart each time: units of one model differ by several percent.

## Not established

Current UK prices for K5, Fitmate and KORR. KORR's sensor types. Whether any used cart can have its licence transferred. The cost of replacement oxygen cells for used carts.

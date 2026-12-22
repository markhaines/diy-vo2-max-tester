# Mask Fit and UK Parts

> **Superseded.** Early notes, kept for their sources. The advice to build Zanppa, and to leave CO₂ out, no longer holds. See the [current options](../../docs/options.md).

**Hold the mask order.** An airtight seal on the face and a way to collect expired gas are separate requirements. A correctly sized industrial respirator can still send the air past the measuring device.

## Which Mask to Investigate First

Start with the **VacuMed KM400** if the supplier can confirm the delivered cost and provide a drawing of the exhaust. It has separate flow paths and a specified outlet. The **Sporting Edge kit** is the strongest UK alternative if fit is the main concern. It includes all three sizes. Neither manufacturer supplies evidence that the complete DIY assembly is suitable for maximal cycling.

| Candidate | Price on 19 December 2026 | What matters for the meter |
|---|---:|---|
| [VacuMed KM400](https://vacumed.com/products/pulmonary-and-respiratory-consumables/face-masks/km-masks/full-face-mask-with-non-rebreathing-valves-headgear/) | US$15.81 single, **US$31.62** with the [KM421 strap](https://vacumed.com/products/pulmonary-and-respiratory-consumables/face-masks/km-mask-accessories/head-strap-silicon-heavy-duty/) | A disposable VO₂ mask with built-in valves. The exhaust is 30 mm outside diameter. The 22 mm connection and 10 mm safety port are on the inlet side. VacuMed describes [one size and rest or moderate exercise](https://vacumed.com/products/pulmonary-and-respiratory-consumables/face-masks/ewot-mask-accessories/ewot-replacement-mask-head-gear-r20149x-series/). An exercise adapter is listed separately. [UK supply](https://vacumed.com/distributors/), delivery, taxes and fit remain unconfirmed. |
| [Sporting Edge kit](https://www.trainingwithaltitude.co.uk/product-page/mask-kit-1) | **£55.87** inc VAT | Small, medium and large facepieces, harness, bag, tee and two one-way valves. The [tee](https://www.trainingwithaltitude.co.uk/product-page/tee-piece) was designed for an altitude system. Check whether the entire exhaust can be collected at one accessible outlet. Port dimensions and pressure losses are unknown. |
| [Hans Rudolph 6450 MGC](https://remservemedical.com/product/disposable-cpet-masks-mgc/) | **£69** inc VAT listed | A single-patient exercise testing mask in five sizes. Confirm headgear, pack quantity and the instrument-specific adapter with the seller. The [£540 box of 18](https://www.cranlea.co.uk/product/hans-rudolph-6450-disposable-v2-mask-x18/) works out at £30 each but requires the full box. |
| [Hans Rudolph 7450 V2](https://www.cranlea.co.uk/product/hans-rudolph-7450-mask/) | **£162** inc VAT with headgear | Reusable, with a sizing gauge. Adapter and valve costs are extra. The gauge is linked below. |
| [Intersurgical economy size 4](https://www.medisave.co.uk/products/economy-anaesthetic-face-mask-size-4-medium-adult-no-hook-ring-22f-single) | **£2.27** inc VAT listed | A 22F anaesthetic facepiece without a hook ring. Useful as a cheap bench fitting sample only. The listing does not provide a complete harness or directional valve assembly. |

For one known size, [Sporting Edge spares](https://www.trainingwithaltitude.co.uk/category/spares-and-attachments) come to **£35.89** before delivery. The harness costs £12.76 and one facepiece costs £9.76. Allow another £13.37 for the tee and two valves. Buying two sizes takes the total to £45.65. All three cost £55.41, only 46p less than the kit with the bag. Confirm prices and contents at checkout.

The cheapest UK fittings leave more engineering work. A [non-vented hospital mask](https://document.resmed.com/documents/products/mask/acucare/product-guide/1018200r3_acucare_product-guide_eur_eng.pdf#page=2) can rely on an external circuit for exhalation. Keep those masks out of this build. Never obstruct an exhaust, safety port or relief valve to collect a sample.

## What Can Be Reused?

**Sporting Edge sells the facepiece and harness separately.** The [kit photographs](https://www.trainingwithaltitude.co.uk/product-page/mask-kit-1) show interchangeable clear facepieces and a fabric holder. The [harness](https://www.trainingwithaltitude.co.uk/product-page/mask-harness) and [mask](https://www.trainingwithaltitude.co.uk/product-page/mask-medium) have separate listings. The facepieces resemble the green, orange and red [Intersurgical ClearLite range](https://www.intersurgical.co.uk/products/anaesthesia/clearlite-anaesthetic-face-masks), which Intersurgical labels single use. Appearance cannot confirm the model or establish which sizes correspond.

Budget for replacement facepieces. Check the exact manufacturer and part codes, use limits and cleaning instructions for the mask, harness, tee and valves before relying on repeat use. The £9.76 price is per spare facepiece. How often it needs replacing is unresolved.

**VacuMed describes [limited reuse by the same person](https://vacumed.com/products/pulmonary-and-respiratory-consumables/face-masks/ewot-mask-accessories/ewot-replacement-mask-head-gear-r20149x-series/)** for the KM400 even though it sells the mask as disposable. Check the instructions supplied with the actual unit. There is no verified number of sessions per mask. For either design, the [separate analyser](design-review.md#a-separate-analyser-for-indoor-cycling) still needs a hygienic way to deal with moisture and expired gas throughout the hose and chamber.

## What a Printed Adapter Would Have to Match

Keep the valve assembly intact. Evaluate a separate, removable coupling on a **non-human flow bench** downstream of a documented exhaust. Support the meter independently so the coupling does not carry its weight on the face seal. Avoid adding a second set of valves in series.

The [Zanppa v12 body](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/models/Main%20model%20v12.step) and [v2 outlet valve](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/models/Outlet%20valve%20v2%2030mm%20body.stl) at revision `fd9d4d2` give the following nominal dimensions. These are measurements of the files, before printing tolerances.

| Geometry checked | Result | Consequence |
|---|---|---|
| Outlet STL, circular vertex rings at Z = 2 mm | 30 mm outer diameter and 28 mm inner diameter on the barrel, with a larger flange | The valve label gives no guarantee of a matching socket for a 30 mm exhaust. |
| Body STEP, sections parallel to XY through the mask opening | The cylindrical surface has a 15.35 mm radius. The 30.70 mm bore has cut-outs near the entrance. | A plain 30 mm tube would leave a nominal 0.35 mm radial gap at the cylindrical surface. No seal or retention has been demonstrated. |
| Body STEP, internal passage in XZ sections at Y = 10 and 53 mm | 530.10 and 282.27 mm². Equal-area circles have diameters of 25.98 and 18.96 mm. | These agree closely with the [26 and 19 mm flow constants](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/sensorTask.cpp#L108-L124). Keep that geometry for the first comparison. |

Before drawing a connector, obtain the actual mating diameters, taper, straight engagement length, sealing surface and clearance for the moving valve. Start with a fit coupon. On a test fixture, compare the complete assembly with and without the coupling for leaks, reverse flow, pressure drop at peak flows, retained gas and changes in the flow calibration. A successful fit alone gives no clearance for human use.

## Why the 3M HF-300 Does Not Fit the Plan

The [3M HF-300 series](https://www.3m.co.uk/3M/en_GB/p/d/b5005310095/) was previously called the Scott AVIVA 40. The facepiece is available separately from the filter kits. Its 40 mm DIN connection accepts a filter on the **inhalation** path. The [Scott illustration on page 2](https://www.uksafetyproducts.com/wp-content/uploads/2020/12/AVIVA-40.pdf#page=2) shows the separate, downward-facing exhalation valve. The [3M parts diagram](https://multimedia.3m.com/mws/media/2224875O/3m-psd-care-maintenance-poster-hf-300-eu.pdf) identifies both valves.

A meter on the filter thread would miss the expired gas. Leaving the cartridge off does not change the route. [3M warns against modifying this respirator](https://multimedia.3m.com/mws/media/2153625O/3m-reusable-half-masks-hf-300-series.pdf#page=2). Keep the valves and ports intact.

| Design | Where the thread or holder comes from |
|---|---|
| Rabbitcreek | The [original build, page 17](https://manuals.plus/m/4943c83ae7de0bba78853bf072ab4c2483199b3e824a885589f807dbc616a18c.pdf#page=17) describes side inlets and a central exhaust. The author added a [threaded adapter at the exhaust, page 40](https://manuals.plus/m/4943c83ae7de0bba78853bf072ab4c2483199b3e824a885589f807dbc616a18c.pdf#page=40). |
| Zanppa | The [parts list](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/README.md#L35-L104) links a detachable half mask without a reliable model code. The [models](https://github.com/zanppa/VO2Max/tree/fd9d4d23c226db82083edc773c42148b402ae845/models) include a v10 mask holder, v12 body and cover, 26 mm inlet and 30 mm outlet valve parts. These labels refer to the printed parts. No HF-300 fit is documented. |

## Choosing a Size

The [3M ordering table on page 3](https://multimedia.3m.com/mws/media/2153625O/3m-reusable-half-masks-hf-300-series.pdf#page=3) lists **HF-301 small, HF-302 medium and HF-303 large**. The UK product page and data sheet give no face-length or face-width cut-offs. For normal respirator use, [UK Safety Products](https://www.uksafetyproducts.com/products/aviva-40/) suggests medium and large cover most people. Have a supplier offer different sizes for a [competent fit test](https://www.hse.gov.uk/respiratory-protective-equipment/fit-testing-basics.htm) on the exact model before buying. That test concerns the seal on the original respirator. It cannot establish the safety of a custom breathing circuit.

### An Exercise Mask with a Printable Gauge

The [Hans Rudolph 7450 V2](https://www.cranlea.co.uk/product/hans-rudolph-7450-mask/) has a [printable sizing gauge](https://www.cranlea.co.uk/wp-content/uploads/2023/02/HR-7450-Mask-Size-Guide.pdf). Print at actual size (100% scale). With the face relaxed and jaw closed, put the tip at the deepest point of the nose bridge and read the band where the underside of the chin meets the gauge. Use this guide only for the mask it specifies. The sizes do not transfer to 3M.

Cranlea listed the facepiece at £90 and the [matching headgear](https://www.cranlea.co.uk/product/headgear-for-hans-rudolph-7450-mask/) at £72 including VAT on 19 December 2026. That is **£162 before an adapter or valve**. The [manufacturer offers several connections](https://www.cranlea.co.uk/wp-content/uploads/2023/03/7450-Series-Mask.pdf). Treat this as a separate design option until fit, flow routing, dead space and resistance have been checked independently. There is no confirmed direct fit to the Zanppa body.

## UK Price Check

Mouser UK listed these parts individually on 19 December 2026. Prices [exclude VAT](https://www.mouser.co.uk/en/saleterms/).

| Part | Role in the Zanppa design | Each ex VAT |
|---|---|---:|
| [Sensirion SDP801-500Pa](https://www.mouser.co.uk/en/ProductDetail/Sensirion/SDP801-500Pa?qs=sGAEpiMZZMtiz6SYu%2FjtS1wBVrMQuhabjOO8txpg%252BeRf0HeGidQ9yA%3D%3D) | Differential pressure, ±500 Pa, [manifold mount](https://sensirion.com/products/catalog/SDP801-500Pa) | £27.43 |
| [DFRobot SEN0251](https://www.mouser.co.uk/en/ProductDetail/DFRobot/SEN0251?qs=sGAEpiMZZMsvmS05OVPORkos2oZHucfRYva4AowfgwtRmiD%2F%252BmISIg%3D%3D) | BMP388 ambient pressure and temperature | £5.16 |
| [DFRobot SEN0322](https://www.mouser.co.uk/en/ProductDetail/DFRobot/SEN0322?qs=sPbYRqrBIVnCRTCgFw%2FJyQ%3D%3D) | Ambient oxygen, 0–25% by volume | £40.25 |
| **Three sensors** | **£87.41 including [20% VAT](https://www.gov.uk/vat-rates)** | **£72.84** |

The first two sensors come to £39.11 including VAT. The [bench plan](design-review.md#calibration-access-decides-the-budget) holds the oxygen purchase until a representative sample and a way to check it are feasible. Delivery, electronics, printed parts, mask and calibration equipment are extra.

### What Else the Reference Design Uses

Check the [upstream parts list](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/README.md#L35-L104) and [board files](https://github.com/zanppa/VO2Max/tree/fd9d4d23c226db82083edc773c42148b402ae845/PCBA) together. The original 1.14-inch LilyGo T-Display ESP32, I²C distribution board, pull-ups, wiring, two 4.5 × 1.5 mm O-rings, valve film and fasteners all affect fit. The SDP810 tube connection differs from the SDP801 manifold. Use the matching pressure sensor and body together.

The design supports [USB power](https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/how-to-use.md#L4-L8) for bench work. It lists a 14500 cell for portable operation, but the model omits the terminals and switch. Defer portable power. The [first sourcing pass](https://github.com/markhaines/diy-vo2-max-tester/blob/45970792cbf3b1eac05b49e57e4160cdef1b4ce1/README.md) records the original video, UK suppliers and marketplace price caveats.

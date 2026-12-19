> **Superseded on 19 December 2026 by the [VO2MAX 3000 build plan](build-plan.md)**: it uses one size of the Sporting Edge mask. This page is kept as background.

# Mask Fit and UK Parts

**Hold the mask order.** An airtight seal on the face and a way to collect expired gas are separate requirements. A correctly sized industrial respirator can still send the air past the measuring device.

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

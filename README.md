# VO2MAX 3000

**A home-built, 3D printed meter that estimates how much oxygen a cyclist uses on an indoor bike.** A box beside the bike measures the breath, shows the result on its own screen and runs from a battery. This repository holds the model, print files, parts list, research and a simulation that predicts how well it would work.

![VO2MAX 3000: a light grey box with a clear front, a breathing hose on the left and a screen on top](media/renders/hero.jpg)

> **Status, 22 December 2026: [design 2](designs/2-box.md) is chosen and drawn.** CO₂ is parked, with a port left ready. [Lactate](docs/lactate.md) is a separate software project. Nothing has been bought, printed or tested. Every accuracy figure is a prediction. **Nobody should breathe through any version until an independent person has assessed the breathing circuit.**

**Want to explore it with your own AI?** Copy the prompt in [HANDOFF.md](HANDOFF.md) into ChatGPT, Claude or similar.

## The Paths

| | [1. On the mask](designs/1-mask-mounted.md) | [2. Box](designs/2-box.md) | [3. Box with CO₂](designs/3-box-with-co2.md) | 4. Park it |
|---|---|---|---|---|
| What it is | The original idea: sensors on the face, with the maths fixed | A hose carries breath to a box beside the bike | Design 2 plus a CO₂ sensor in the box | One lab test a year and a power meter |
| Parts | £174, not yet priced in detail | **£323**, or about £256 with savings | £394 thermal, £483 infrared | £30 to £244 a test |
| Likely error in VO₂ [sim] | 8.4% | **4.7%** | 4.5 to 4.6% | 4 to 6%, from published tests |
| Change it can show between two tests [sim] | 14% | **11%** | about 10 to 11% | Power shows progress |
| Shows fuel mix and effort (RER) | No | No | **Yes, roughly** | Yes, in the lab |
| Main weakness | Warm, wet breath on the sensors | Bulky, with a hose to manage | RER is only as good as the oxygen cell | No gadget |

Errors are at 70% effort. How they were worked out, and why the lab is still the best route to one trustworthy number: [options and trade-offs](docs/options.md).

**Next step:** agree the cost, then buy and test the oxygen cell alone, for about £92.

## How the Box Works

```mermaid
flowchart LR
    M["Mask<br/>one-way valves"] -->|35 mm hose| B["3.7 L box<br/>baffle, fan, drain"]
    B --> S["Warmed pocket<br/>oxygen, humidity, pressure"]
    B -.-> C2["CO₂ sensor<br/>design 3 only"]
    B --> V["Printed Venturi<br/>flow and gas temperature"]
    V --> X["Back to a<br/>ventilated room"]
    S --> P["Computer, screen and battery<br/>on the roof"]
    C2 -.-> P
    V --> P
    P -->|Wi-Fi or USB-C| C["Phone or laptop<br/>full report"]
```

[More views](designs/2-box.md#detailed-views). The [first concept sheet](media/VO2MAX-3000.pdf) shows an earlier look, before the box was drawn.

## Find Your Way Around

| Folder | What is in it |
|---|---|
| [docs/story.md](docs/story.md) | What was done, in order, and what changed our minds |
| [docs/options.md](docs/options.md) | The paths compared: cost, accuracy, weaknesses |
| [docs/open-questions.md](docs/open-questions.md) | Decisions to make and facts still missing |
| [docs/lactate.md](docs/lactate.md) | Plan for lactate, power, heart rate and VO₂ in one report |
| [designs/](designs) | One page per design, and the [parts list for the box](designs/2-box-parts.md) |
| [cad/](cad/README.md) | The model, print files and render script |
| [costs/](costs) | [parts.csv](costs/parts.csv) prices every design. `python3 costs/total.py` adds them up |
| [research/](research/README.md) | The full review: other projects, lab systems, sensors, maths, safety, sources |
| [simulation/](simulation/README.md) | Code behind every figure marked [sim] |
| [media/](media/concept-sheet/README.md) | Concept sheet, artwork and prompts |
| [AGENTS.md](AGENTS.md) | Rules for any AI working in this repository |

**Labels used throughout:** [sim] simulated from mostly judged error budgets, [calc] calculated, [maker] the manufacturer's claim. Prices are UK, including VAT.

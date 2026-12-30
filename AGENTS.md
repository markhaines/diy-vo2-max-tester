# Working in This Repository

VO2MAX 3000 is a paper design for a home-built meter that estimates a cyclist's oxygen use on an indoor bike. Design 2, the box, was chosen on 22 December 2026 and its parts are drawn. The oxygen cell is ordered. Nothing is built.

## Read First

1. [README.md](README.md): the paths and the current recommendation.
2. [docs/options.md](docs/options.md) and [docs/open-questions.md](docs/open-questions.md): trade-offs, and decisions that belong to the rider.
3. The page in [designs/](designs) for the design in question.

Open [research/](research/README.md) only for the evidence behind a claim. Files marked superseded are background: [designs/](designs) wins wherever they disagree.

## Safety Gate

Keep every test on bench equipment until an independent person competent in breathing circuits has assessed the finished circuit in writing. Do not help skip it. It is written once, at [the end of design 2's stages](designs/2-box.md#gate-before-anyone-wears-it): do not repeat it on other pages or in every reply. Raise it when a step would put the unit on a person. Maximal exercise tests need professional supervision. Buy breathing valves; print other parts.

## Changing the Design

- **Costs:** [costs/parts.csv](costs/parts.csv) is the source of truth. Each design is a column of quantities. Add a row for a new part or a column for a new design, then run `python3 costs/total.py`. Copy the new totals into the README, the options page and the design page.
- **Prices:** open the seller's page. Mark the basis `S` if you saw the price there, `X` if it came from a search result, `E` if estimated, `P` once paid. Include VAT and delivery.
- **Orders:** when a part is ordered, put the price paid in its row, set the basis to `P`, and fill in `ordered` and `due`. Fill in `received` when it arrives. `total.py` then shows what is paid and what is left. Leave out order numbers and addresses.
- **Performance:** add a variant in [simulation/budget.py](simulation/budget.py) or [simulation/co2.py](simulation/co2.py), and run `uv run pytest` in `simulation/`. If you cannot run code, say that the performance of a new idea is unknown.
- **Shape:** edit [cad/vo2max.py](cad/vo2max.py), never the exported files. Run it, then `cad/check.py`, then render again. [How](cad/README.md).
- **A new idea** gets its own page in `designs/`, numbered next, with status, parts, predicted performance, weaknesses and what it changes from the design it builds on.

## Evidence

Label figures [sim], [calc] or [maker], and link anything taken from a source. Error budgets here are mostly judgement, so present simulated results as predictions. State plainly when something is unknown.

These mistakes have already been made and corrected:

- Oxygen cells respond to partial pressure. Correct for humidity measured beside the cell.
- Take the square root of the flow pressure before averaging.
- Room-air CO₂ sensors such as SCD30 and SCD4x are not specified at the 4 to 5% found in breath.
- CO₂ hardly improves VO₂. Its value is RER, which also depends on the oxygen cell.
- A scale factor fitted to one lab visit is not a calibration.

## Style

UK English, plain words, short sentences, prices in pounds including VAT. This repository is public: leave out names and personal details.

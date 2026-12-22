# Simulation

Compares analyser designs on identical synthetic and real breathing. Method, results and limits: [research/06-simulation.md](../research/06-simulation.md).

```sh
uv run pytest
uv run python fit_reference_curves.py   # optional, downloads public data to data/raw (not redistributed)
uv run python run.py                    # about three minutes
uv run python decision.py
uv run python budget.py                 # designs 1 and 2, under a minute
uv run python co2.py                    # design 3, about 15 seconds
```

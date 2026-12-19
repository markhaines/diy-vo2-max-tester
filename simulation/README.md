# Simulation

Compares analyser designs on identical synthetic and real breathing. Method, results and limits: [docs/review/06-simulation.md](../docs/review/06-simulation.md).

```sh
uv run pytest
uv run python fit_reference_curves.py   # optional, downloads public data to data/raw (not redistributed)
uv run python run.py                    # about three minutes
uv run python decision.py
uv run python budget.py                 # the adopted build, about a minute
```

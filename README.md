# Autonomous Vehicle Simulator
An independent educational simulation of grid-based navigation using A* and a fail-safe demonstration state machine. The grid contains free cells (0) and obstacles (1); the planner returns a shortest four-neighbor route or no path. Synthetic sensor distance and age trigger NORMAL, SLOW or STOP.

## Run
Python 3.10+; no external dependencies.
```bash
python simulator.py
python -m unittest -v
```
Output is JSON containing the synthetic grid, path and states. Tests check obstacle avoidance, unreachable goals, safety boundaries and stale data.

## Scope
No hardware, perception model, physical vehicle control, radio, or team code. Distances and timeouts are illustrative and not suitable for deployment. Real systems require sensor fusion, dynamics, hardware validation and a formal safety review.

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

## Interactive browser demo

**[Open live demo](https://nasibatalipova.github.io/autonomous-vehicle-simulator/)**

Open the standalone `index.html` directly in a web browser, or run `python -m http.server 8000` in the repository and visit http://localhost:8000. No package installation is needed for this browser demo. It is separate from the Python implementation and uses fictional inputs.

Toggle obstacles on an 8 × 8 map and explore route recalculation with A*. Adjust synthetic distance and data age to see the safety state.

Run the browser-logic checks with Node.js 18+:

```bash
node standalone.test.cjs
```

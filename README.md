# f1-strategy-sim

A lightweight Python race-strategy simulator modeled after Formula 1 Mission Control tools.

## Milestone 1 Features
- 30-lap race simulation with `Soft`, `Medium`, and `Hard` tyre compounds
- Piecewise tyre degradation with compound-specific cliff ages (`7`, `10`, and `16` laps)
- Enforced F1 two-compound dry-race rule
- Virtual Safety Car (VSC) window on laps `12–14` (`1.35x` lap times and `11.0 s` pit loss vs. `21.0 s` green flag)
- Lap-by-lap cumulative gap trace comparing the optimal 1-stop and 2-stop strategies

## Verified Output
- Best 1-stop (VSC): `2604.92 s` — `Medium (12) -> Hard (18)`
- Best 2-stop (VSC): `2593.94 s` — `Medium (11) -> Soft (9) -> Medium (10)`
- Winning margin at lap 30: `-10.98 s` (2-stop ahead)

## Run
```bash
python pit_strategy.py

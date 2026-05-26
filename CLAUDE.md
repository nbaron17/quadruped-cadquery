# CLAUDE.md – project context for Claude Code

## What this project is

Parametric 3D-printable quadruped robot modelled entirely in CadQuery (Python).
Goal: generate printable STL/STEP parts and a hardware BoM from a single parametric source.

## Environment

- Conda env: `cadquery_env` (Python 3.11, CadQuery 2.7.0)
- Run scripts with: `conda run -n cadquery_env python -m robot.<module>`
- View in CQ-editor: open a `.py` file, press F5. The viewer picks up the `result` variable.

## Key files

- `robot/config.py` – single source of truth for all dimensions and hardware constants. Change dimensions here, not in individual part files.
- `robot/assembly.py` – full robot assembly; run as `__main__` to export.
- `robot/export_parts.py` – exports every part as individual STL + STEP.
- `robot/bom.py` – BoM table; run as `__main__` to print and save CSV.
- `view_assembly.py` – CQ-editor viewer entry point.

## Design conventions

- All units are **millimetres**.
- Part origins are documented in each file's module docstring.
- Servo pockets are generated via `servo_pocket_solid()` from `robot/servo.py` — do not hardcode servo dimensions directly in part files.
- M3 heat-set inserts used throughout (hole diameter `M3_INSERT = 4.5 mm`).
- Minimum wall thickness: `WALL = 3.0 mm`.
- Servo fit clearance: `FIT = 0.25 mm` per side.

## Hardware

- Servo: MG996R (12 total, 3 per leg)
- Fasteners: M2.5, M3, M4 socket cap screws (stainless)
- Print material: PLA or PETG, 220×220 mm bed
- Body split fore/aft at X=0 so each half fits the bed

## Decisions still to make

- Controller board (Raspberry Pi 4 vs ESP32)
- Battery (3S vs 4S LiPo)
- Whether feet should be reprinted in TPU

# Quadruped Robot CAD

Parametric 3D-printable quadruped robot modelled in [CadQuery](https://cadquery.readthedocs.io/). 12× MG996R servos, 3-DOF per leg, designed for a standard 220×220 mm print bed.

![Quadruped CAD preview](docs/quadruped.png)

## Project structure

```
caq_query_test/
├── robot/
│   ├── config.py          # All dimensions and hardware constants
│   ├── servo.py           # MG996R reference model (visualisation only)
│   ├── body.py            # Body chassis – front and rear halves
│   ├── shoulder.py        # HAA servo bracket (×4)
│   ├── hip_link.py        # Rotating HAA→HFE arm (×4)
│   ├── upper_leg.py       # Upper leg with KFE servo pocket (×4)
│   ├── lower_leg.py       # Lower leg with foot socket (×4)
│   ├── foot.py            # Spherical foot with press-fit stem (×4)
│   ├── assembly.py        # Full robot assembly
│   ├── export_parts.py    # Export every part as STL + STEP
│   └── bom.py             # Bill of Materials generator
├── robot_parts/           # Exported STL / STEP files (gitignore)
├── view_assembly.py       # Open this in CQ-editor to view the robot
└── cylinder.py            # Quick CadQuery sanity-check script
```

## Environment setup

```bash
conda create -n cadquery_env python=3.11 -y
conda activate cadquery_env
conda install -c conda-forge cadquery -y
pip install cq-editor
```

## Usage

### View in CQ-editor
Open `view_assembly.py` in CQ-editor and press **F5**.

### Export all parts
```bash
conda activate cadquery_env
cd ~/caq_query_test
python -m robot.export_parts
```
Outputs `robot_parts/<part>.stl` and `robot_parts/<part>.step` for every printable part plus the full assembly.

### Print Bill of Materials
```bash
python -m robot.bom
```
Prints a formatted table to stdout and saves `bom.csv`.

## Robot specifications

| Parameter | Value |
|-----------|-------|
| Body length | 350 mm |
| Body width | 140 mm |
| Body height | 60 mm |
| Degrees of freedom | 12 (3 per leg) |
| Servo | MG996R (×12) |
| Upper leg | 120 mm |
| Lower leg | 120 mm |
| Estimated BOM cost | ~$252 USD |
| Print bed required | 220×220 mm |
| Recommended material | PLA / PETG |

## Leg kinematics

Each leg has three joints:

- **HAA** (Hip Abduction/Adduction) – swings leg left/right; servo mounts in shoulder bracket on body side
- **HFE** (Hip Flexion/Extension) – swings leg forward/back; servo held in hip link
- **KFE** (Knee Flexion/Extension) – bends knee; servo at bottom of upper leg

## Printed parts list

| Part | Qty | Fits 220mm bed? |
|------|-----|-----------------|
| Body front half | 1 | Yes (175×140 mm footprint) |
| Body rear half | 1 | Yes |
| Shoulder bracket | 4 | Yes |
| Hip link | 4 | Yes |
| Upper leg | 4 | Yes |
| Lower leg | 4 | Yes |
| Foot | 4 | Yes |

## Hardware notes

- All threaded interfaces use **M3 heat-set inserts** (80 total) for strength in PLA
- Servo flanges bolt with **M3×8 SHCS**
- Servo horn attachment: **M3 centre screw** + 4× **M2.5×6** on 6.5 mm PCD
- Body halves join with **M4×20 SHCS** through 4 inserts per face
- Feet can be printed in **TPU** for grip

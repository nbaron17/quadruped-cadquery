"""Export every printable part as individual STL + the full assembly STEP/STL."""
import os, cadquery as cq
from .servo     import make_servo
from .body      import make_body_front, make_body_rear
from .shoulder  import make_shoulder
from .hip_link  import make_hip_link
from .upper_leg import make_upper_leg
from .lower_leg import make_lower_leg
from .foot      import make_foot
from .assembly  import build

OUT = os.path.join(os.path.dirname(__file__), "..", "robot_parts")
os.makedirs(OUT, exist_ok=True)

PARTS = {
    "body_front":  make_body_front,
    "body_rear":   make_body_rear,
    "shoulder":    make_shoulder,
    "hip_link":    make_hip_link,
    "upper_leg":   make_upper_leg,
    "lower_leg":   make_lower_leg,
    "foot":        make_foot,
}

if __name__ == "__main__":
    for name, fn in PARTS.items():
        print(f"  Building {name}…", end=" ", flush=True)
        part = fn()
        cq.exporters.export(part, os.path.join(OUT, f"{name}.stl"))
        cq.exporters.export(part, os.path.join(OUT, f"{name}.step"))
        print("✓")

    print("  Building full assembly…", end=" ", flush=True)
    assy = build()
    compound = assy.toCompound()
    cq.exporters.export(compound, os.path.join(OUT, "quadruped_assembly.step"))
    cq.exporters.export(compound, os.path.join(OUT, "quadruped_assembly.stl"))
    print("✓")

    print(f"\nAll files written to {os.path.abspath(OUT)}/")

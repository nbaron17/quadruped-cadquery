"""
Shoulder bracket – bolts to body side wall, holds HAA servo.

Origin: centre of servo pocket (aligns with body-side HAA insert pattern).
Print orientation: flat mounting face down.

Features
--------
• HAA servo pocket (open toward outside)
• 4× M3 clearance holes → body-side inserts
• 4× M3 heat-set inserts → servo flange screws
• Shaft clearance hole through outer face
"""
import cadquery as cq
from .config import (
    SV_L, SV_W, SV_H, SV_FLANGE_W, SV_FLANGE_T, SV_FLANGE_Z,
    SV_HOLE_X, SV_HOLE_Y_OUT, SV_SHAFT_D,
    WALL, M3_INSERT, M3_INSERT_D, M3_CLEAR, FIT,
    SHOULDER_MOUNT_DX, SHOULDER_MOUNT_DZ,
)
_MOUNT_DX = SHOULDER_MOUNT_DX
_MOUNT_DZ = SHOULDER_MOUNT_DZ
from .servo import servo_pocket_solid

# Bracket outer dimensions
_BR_L = SV_L + 2 * WALL + 8.0          # fore-aft
_BR_H = SV_H + 2 * WALL + 6.0          # height
_BR_D = SV_W + SV_FLANGE_W + WALL * 2  # depth (body-side to servo-outer face)

# Where servo sits inside bracket (centred fore-aft and height)
_POCKET_OFFSET_Y = _BR_D / 2 - (SV_W + SV_FLANGE_W + FIT)


def make_shoulder() -> cq.Workplane:
    bracket = cq.Workplane("XY").box(_BR_L, _BR_D, _BR_H)

    # Servo pocket (open on +Y face)
    pocket = servo_pocket_solid(FIT).translate((0, _POCKET_OFFSET_Y, 0))
    open_slot = (cq.Workplane("XY")
                 .box(_BR_L - 2 * WALL, _BR_D, _BR_H - 2 * WALL)
                 .translate((0, _BR_D / 2, 0)))          # clear +Y face
    bracket = bracket.cut(pocket).cut(open_slot)

    # Shaft clearance hole through outer (+Y) face
    shaft_hole = (cq.Workplane("XZ")
                  .workplane(offset=_BR_D / 2 + 1)
                  .center(0, SV_H / 2 - (SV_H - SV_SHAFT_D))   # shaft Z in pocket
                  .cylinder(_BR_D, (SV_SHAFT_D / 2 + 2.0)))
    bracket = bracket.cut(shaft_hole)

    # 4× M3 heat-set inserts for servo flange screws (on inner -Y face)
    for dx in [SV_HOLE_X, -SV_HOLE_X]:
        for dz in [SV_FLANGE_Z - SV_H / 2 + SV_FLANGE_T / 2,
                   SV_FLANGE_Z - SV_H / 2 + SV_FLANGE_T / 2]:
            # Two inserts along Z for each X side
            pass

    flange_z_ctr = -SV_H / 2 + SV_FLANGE_Z + SV_FLANGE_T / 2
    for dx in [SV_HOLE_X, -SV_HOLE_X]:
        for dz in [flange_z_ctr + SV_FLANGE_T, flange_z_ctr - SV_FLANGE_T]:
            ins = (cq.Workplane("XZ")
                   .workplane(offset=-_BR_D / 2 + M3_INSERT_D)
                   .center(dx, dz)
                   .cylinder(M3_INSERT_D, M3_INSERT / 2))
            bracket = bracket.cut(ins)

    # 4× M3 clearance holes → body-side mounting inserts
    for dx in [_MOUNT_DX, -_MOUNT_DX]:
        for dz in [_MOUNT_DZ, -_MOUNT_DZ]:
            clr = (cq.Workplane("XZ")
                   .workplane(offset=-_BR_D / 2 - 1)
                   .center(dx, dz)
                   .cylinder(_BR_D + 2, M3_CLEAR / 2))
            bracket = bracket.cut(clr)

    return bracket


# expose _BR_D for assembly positioning
SHOULDER_DEPTH = _BR_D

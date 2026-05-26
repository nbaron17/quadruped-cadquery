"""
Hip link – the part that rotates with the HAA servo shaft and carries the
HFE servo outboard of the body.

Shape: L-bracket
  • Vertical arm  – bolts to HAA servo horn (top face)
  • Horizontal arm – contains HFE servo pocket (open downward)

Origin at HAA servo shaft centre (=top of HAA servo after rotation).
Print orientation: vertical arm flat on bed.
"""
import cadquery as cq
from .config import (
    SV_L, SV_W, SV_H, SV_SHAFT_D,
    SV_FLANGE_Z, SV_FLANGE_T, SV_HOLE_X,
    WALL, FIT, M3_INSERT, M3_INSERT_D, M3_CLEAR,
    HORN_BOSS_D, HORN_BOLT_R, HORN_CTR_D, M25_CLEAR,
    HFE_Y_OUT, BODY_W,
)
from .servo import servo_pocket_solid

# Arm that reaches from HAA shaft to HFE servo position
_ARM_REACH = HFE_Y_OUT - BODY_W / 2       # lateral distance to bridge
_ARM_W     = SV_L + 2 * WALL              # fore-aft width of arm
_ARM_T     = WALL * 2 + 4.0               # arm thickness

# HFE servo pocket block size
_HFE_BLOCK_L = SV_L + 2 * WALL + 6.0
_HFE_BLOCK_H = SV_H + 2 * WALL + 6.0
_HFE_BLOCK_D = SV_W + 2 * WALL           # depth (Y direction)


def make_hip_link() -> cq.Workplane:
    # ── Lateral arm (reaches outboard) ───────────────────────────────────
    arm = (cq.Workplane("XY")
           .box(_ARM_W, _ARM_REACH, _ARM_T)
           .translate((0, _ARM_REACH / 2, SV_H / 2 + _ARM_T / 2)))

    # ── HFE servo block at end of arm ────────────────────────────────────
    hfe_block = (cq.Workplane("XY")
                 .box(_HFE_BLOCK_L, _HFE_BLOCK_D, _HFE_BLOCK_H)
                 .translate((0, _ARM_REACH + _HFE_BLOCK_D / 2, 0)))
    result = arm.union(hfe_block)

    # Pocket for HFE servo (open on bottom -Z so servo drops in)
    pocket = (servo_pocket_solid(FIT)
              .rotate((0, 0, 0), (0, 1, 0), 90)   # shaft → X direction
              .translate((0, _ARM_REACH + _HFE_BLOCK_D / 2, 0)))
    open_bottom = (cq.Workplane("XY")
                   .box(_HFE_BLOCK_L - 2 * WALL,
                        _HFE_BLOCK_D + 2,
                        _HFE_BLOCK_H)
                   .translate((0, _ARM_REACH + _HFE_BLOCK_D / 2,
                                -(_HFE_BLOCK_H / 2))))   # cut from bottom
    result = result.cut(pocket).cut(open_bottom)

    # 4× M3 inserts for HFE servo flange screws (on front/rear faces of block)
    flange_z_ctr = -SV_H / 2 + SV_FLANGE_Z + SV_FLANGE_T / 2
    for dx in [SV_HOLE_X, -SV_HOLE_X]:
        for face_y in [_ARM_REACH + M3_INSERT_D,
                       _ARM_REACH + _HFE_BLOCK_D - M3_INSERT_D]:
            ins = (cq.Workplane("XZ")
                   .workplane(offset=face_y)
                   .center(dx, flange_z_ctr)
                   .cylinder(M3_INSERT_D, M3_INSERT / 2))
            result = result.cut(ins)

    # ── HAA servo horn interface (top face of vertical section) ──────────
    # Boss with centre M3 + 4× M2.5 pattern
    boss = (cq.Workplane("XY")
            .workplane(offset=SV_H / 2 + _ARM_T)
            .cylinder(4.0, HORN_BOSS_D / 2))
    result = result.union(boss)

    centre_hole = (cq.Workplane("XY")
                   .workplane(offset=SV_H / 2 - 1)
                   .cylinder(_ARM_T + 6, HORN_CTR_D / 2))
    result = result.cut(centre_hole)

    import math
    for i in range(4):
        angle = math.radians(i * 90 + 45)
        hx = HORN_BOLT_R * math.cos(angle)
        hy = HORN_BOLT_R * math.sin(angle)
        bolt_hole = (cq.Workplane("XY")
                     .workplane(offset=SV_H / 2 - 1)
                     .center(hx, hy)
                     .cylinder(_ARM_T + 6, M25_CLEAR / 2))
        result = result.cut(bolt_hole)

    return result

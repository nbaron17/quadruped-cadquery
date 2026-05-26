"""
Upper leg – hollow square tube running from HFE servo horn (top) to KFE
servo (bottom).

Origin: HFE servo horn centre at Z=0.  Tube runs in -Z direction.

Features
--------
• Hollow square-tube body (LEG_OD, LEG_WALL_T walls)
• Top cap: HFE servo horn boss + 4× M2.5 holes + M3 centre
• Bottom: KFE servo pocket open on -Z (shaft axis = X)
• 4× M3 inserts in pocket walls for KFE flange screws
"""
import cadquery as cq
import math
from .config import (
    UL, LEG_OD, LEG_WALL_T, WALL,
    SV_L, SV_W, SV_H, SV_FLANGE_Z, SV_FLANGE_T, SV_HOLE_X,
    M3_INSERT, M3_INSERT_D, M3_CLEAR, M25_CLEAR,
    HORN_BOSS_D, HORN_BOLT_R, HORN_CTR_D, FIT,
)
from .servo import servo_pocket_solid

_KFE_BLOCK_L = SV_L + 2 * WALL + 6.0
_KFE_BLOCK_H = SV_H + 2 * WALL + 6.0
_KFE_BLOCK_D = SV_W + 2 * WALL


def make_upper_leg() -> cq.Workplane:
    # ── Tube body ─────────────────────────────────────────────────────────
    outer = (cq.Workplane("XY")
             .workplane(offset=-UL / 2)
             .box(LEG_OD, LEG_OD, UL))
    inner = (cq.Workplane("XY")
             .workplane(offset=-UL / 2)
             .box(LEG_OD - 2 * LEG_WALL_T,
                  LEG_OD - 2 * LEG_WALL_T, UL))
    tube = outer.cut(inner)

    # ── Top cap with HFE horn interface ──────────────────────────────────
    cap = (cq.Workplane("XY")
           .workplane(offset=WALL / 2)
           .box(LEG_OD, LEG_OD, WALL))
    tube = tube.union(cap)

    boss = (cq.Workplane("XY")
            .workplane(offset=WALL + 2.0)
            .cylinder(4.0, HORN_BOSS_D / 2))
    tube = tube.union(boss)

    centre = (cq.Workplane("XY")
              .workplane(offset=-2.0)
              .cylinder(WALL + 8.0, HORN_CTR_D / 2))
    tube = tube.cut(centre)

    for i in range(4):
        angle = math.radians(i * 90 + 45)
        hx = HORN_BOLT_R * math.cos(angle)
        hy = HORN_BOLT_R * math.sin(angle)
        bh = (cq.Workplane("XY")
              .workplane(offset=-2.0)
              .center(hx, hy)
              .cylinder(WALL + 8.0, M25_CLEAR / 2))
        tube = tube.cut(bh)

    # ── KFE servo block at bottom ─────────────────────────────────────────
    kfe_block = (cq.Workplane("XY")
                 .box(_KFE_BLOCK_L, _KFE_BLOCK_D, _KFE_BLOCK_H)
                 .translate((0, 0, -UL - _KFE_BLOCK_H / 2)))
    tube = tube.union(kfe_block)

    # KFE pocket (shaft along X, open on bottom)
    pocket = (servo_pocket_solid(FIT)
              .rotate((0, 0, 0), (0, 1, 0), 90)
              .translate((0, 0, -UL - _KFE_BLOCK_H / 2)))
    open_bot = (cq.Workplane("XY")
                .box(_KFE_BLOCK_L - 2 * WALL,
                     _KFE_BLOCK_D + 2,
                     _KFE_BLOCK_H)
                .translate((0, 0, -UL - _KFE_BLOCK_H)))
    tube = tube.cut(pocket).cut(open_bot)

    # 4× M3 inserts for KFE flange screws
    flange_z_ctr = -SV_H / 2 + SV_FLANGE_Z + SV_FLANGE_T / 2
    kfe_ctr_z    = -UL - _KFE_BLOCK_H / 2
    for dx in [SV_HOLE_X, -SV_HOLE_X]:
        for face_y_off in [_KFE_BLOCK_D / 2 - M3_INSERT_D,
                           -(_KFE_BLOCK_D / 2 - M3_INSERT_D)]:
            ins = (cq.Workplane("XZ")
                   .workplane(offset=face_y_off + kfe_ctr_z * 0)
                   .center(dx, kfe_ctr_z + flange_z_ctr)
                   .cylinder(M3_INSERT_D, M3_INSERT / 2))
            tube = tube.cut(ins)

    return tube

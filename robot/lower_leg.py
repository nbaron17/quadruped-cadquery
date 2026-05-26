"""
Lower leg – hollow square tube from KFE servo horn to foot socket.

Origin: KFE servo horn centre at Z=0.  Tube runs in -Z direction.

Features
--------
• Hollow square tube body
• Top cap: KFE servo horn boss + 4× M2.5 + M3 centre
• Bottom: foot stem socket (cylindrical pocket for foot press-fit)
"""
import cadquery as cq
import math
from .config import (
    LL, LEG_OD, LEG_WALL_T, WALL,
    M25_CLEAR, HORN_BOSS_D, HORN_BOLT_R, HORN_CTR_D,
    FOOT_STEM_D, FOOT_STEM_H, FIT,
)


def make_lower_leg() -> cq.Workplane:
    # ── Tube ──────────────────────────────────────────────────────────────
    outer = (cq.Workplane("XY")
             .workplane(offset=-LL / 2)
             .box(LEG_OD, LEG_OD, LL))
    inner = (cq.Workplane("XY")
             .workplane(offset=-LL / 2)
             .box(LEG_OD - 2 * LEG_WALL_T,
                  LEG_OD - 2 * LEG_WALL_T, LL))
    tube = outer.cut(inner)

    # ── Top cap with KFE horn interface ──────────────────────────────────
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

    # ── Bottom foot socket ────────────────────────────────────────────────
    socket = (cq.Workplane("XY")
              .workplane(offset=-LL + FOOT_STEM_H / 2)
              .cylinder(FOOT_STEM_H, (FOOT_STEM_D + FIT * 2) / 2))
    tube = tube.cut(socket)

    return tube

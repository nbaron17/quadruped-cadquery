"""
MG996R reference model – not printed, used only in assembly visualisation
and to auto-generate servo pockets in brackets.

Origin: centre of servo body base.  Shaft points in +Z.
"""
import cadquery as cq
from .config import (SV_L, SV_W, SV_H, SV_FLANGE_W, SV_FLANGE_T, SV_FLANGE_Z,
                     SV_HOLE_X, SV_HOLE_Y_OUT, SV_SHAFT_D, SV_SHAFT_H, M3_CLEAR)


def make_servo() -> cq.Workplane:
    body = cq.Workplane("XY").box(SV_L, SV_W, SV_H)

    flange_total_w = SV_W + 2 * SV_FLANGE_W
    flange_z_ctr   = -SV_H / 2 + SV_FLANGE_Z + SV_FLANGE_T / 2
    flange = (cq.Workplane("XY")
              .workplane(offset=flange_z_ctr)
              .box(SV_L, flange_total_w, SV_FLANGE_T))
    result = body.union(flange)

    shaft = (cq.Workplane("XY")
             .workplane(offset=SV_H / 2 + SV_SHAFT_H / 2)
             .cylinder(SV_SHAFT_H, SV_SHAFT_D / 2))
    result = result.union(shaft)

    # M3 holes through flanges (4 total)
    hole_z = flange_z_ctr
    for dx in [SV_HOLE_X, -SV_HOLE_X]:
        for dy in [SV_HOLE_Y_OUT, -SV_HOLE_Y_OUT]:
            cyl = (cq.Workplane("XY")
                   .workplane(offset=hole_z)
                   .center(dx, dy)
                   .cylinder(SV_FLANGE_T + 0.1, M3_CLEAR / 2))
            result = result.cut(cyl)

    return result


def servo_pocket_solid(clearance: float = 0.25) -> cq.Workplane:
    """
    Solid used to subtract a servo pocket from a bracket.
    Slightly oversized by `clearance` on every side.
    """
    c = clearance
    body_pocket = cq.Workplane("XY").box(SV_L + 2*c, SV_W + 2*c, SV_H + 2*c)

    flange_total_w = SV_W + 2 * SV_FLANGE_W + 2*c
    flange_z_ctr   = -SV_H / 2 + SV_FLANGE_Z + SV_FLANGE_T / 2
    flange_pocket  = (cq.Workplane("XY")
                      .workplane(offset=flange_z_ctr)
                      .box(SV_L + 2*c, flange_total_w, SV_FLANGE_T + c))
    return body_pocket.union(flange_pocket)

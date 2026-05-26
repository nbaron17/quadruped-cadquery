"""
Foot – spherical pad with a cylindrical stem that press-fits into lower leg.

Origin: centre of sphere.
Print orientation: flat side of stem down.
"""
import cadquery as cq
from .config import FOOT_R, FOOT_STEM_D, FOOT_STEM_H


def make_foot() -> cq.Workplane:
    sphere = cq.Workplane("XY").sphere(FOOT_R)
    stem   = (cq.Workplane("XY")
              .workplane(offset=FOOT_R + FOOT_STEM_H / 2)
              .cylinder(FOOT_STEM_H, FOOT_STEM_D / 2))
    return sphere.union(stem)

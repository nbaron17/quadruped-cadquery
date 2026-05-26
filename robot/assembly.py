"""
Full quadruped assembly.

Coordinate system
-----------------
  X  fore (+) / aft (-)
  Y  left (+) / right (-)
  Z  up  (+) / down (-)
  Ground plane: Z = 0
"""
import cadquery as cq
from .config import (
    BODY_L, BODY_W, BODY_H, UL, LL,
    SV_H, SV_W, FOOT_R, FOOT_STEM_H,
    LEG_X, HFE_Y_OUT, SHOULDER_W,
)
from .servo        import make_servo
from .body         import make_body_front, make_body_rear
from .shoulder     import make_shoulder, SHOULDER_DEPTH
from .hip_link     import make_hip_link, _ARM_REACH, _HFE_BLOCK_H
from .upper_leg    import make_upper_leg
from .lower_leg    import make_lower_leg
from .foot         import make_foot

# ─── Z height stack (ground = 0) ─────────────────────────────────────────────
_FOOT_Z      = FOOT_R
_ANKLE_Z     = _FOOT_Z + FOOT_R + FOOT_STEM_H      # KFE horn centre
_KFE_Z       = _ANKLE_Z                             # KFE servo shaft Z
_UL_TOP_Z    = _KFE_Z + UL                          # HFE horn centre
_HFE_Z       = _UL_TOP_Z                            # HFE servo shaft Z
_BODY_BOT_Z  = _HFE_Z + _HFE_BLOCK_H / 2 + SV_H / 2 + 5
_BODY_CTR_Z  = _BODY_BOT_Z + BODY_H / 2


def build() -> cq.Assembly:
    assy = cq.Assembly()

    # ── Body ─────────────────────────────────────────────────────────────
    assy.add(make_body_front(), name="body_front",
             loc=cq.Location(cq.Vector(BODY_L / 4, 0, _BODY_CTR_Z)))
    assy.add(make_body_rear(),  name="body_rear",
             loc=cq.Location(cq.Vector(-BODY_L / 4, 0, _BODY_CTR_Z)))

    for sx, sy, name in [(1, 1, "fl"), (1, -1, "fr"), (-1, 1, "rl"), (-1, -1, "rr")]:
        lx = sx * LEG_X
        ly = sy * HFE_Y_OUT

        # ── HAA servo (reference, visualisation only) ─────────────────
        # Servo is on its side in the shoulder bracket, shaft pointing ±Y
        haa_rot_axis  = (1, 0, 0)
        haa_rot_angle = 90 * sy          # +90 for left side, -90 for right
        haa_y = sy * (BODY_W / 2 + SHOULDER_DEPTH / 2)
        assy.add(
            make_servo().rotate((0, 0, 0), haa_rot_axis, haa_rot_angle),
            name=f"{name}_haa_servo",
            loc=cq.Location(cq.Vector(lx, haa_y, _BODY_CTR_Z)),
        )

        # ── Shoulder bracket ──────────────────────────────────────────
        shoulder_y = sy * (BODY_W / 2 + SHOULDER_DEPTH / 2)
        assy.add(
            make_shoulder(),
            name=f"{name}_shoulder",
            loc=cq.Location(cq.Vector(lx, shoulder_y, _BODY_CTR_Z)),
        )

        # ── Hip link (rotates with HAA shaft) ─────────────────────────
        # Origin at HAA shaft = body side face + shoulder depth
        hip_link_y = sy * (BODY_W / 2 + SHOULDER_DEPTH)
        assy.add(
            make_hip_link(),
            name=f"{name}_hip_link",
            loc=cq.Location(cq.Vector(lx, hip_link_y, _BODY_CTR_Z)),
        )

        # ── HFE servo (in hip link block) ─────────────────────────────
        hfe_y = sy * (BODY_W / 2 + SHOULDER_DEPTH + _ARM_REACH + SV_W / 2)
        assy.add(
            make_servo().rotate((0, 0, 0), (0, 1, 0), 90),
            name=f"{name}_hfe_servo",
            loc=cq.Location(cq.Vector(lx, hfe_y, _HFE_Z)),
        )

        # ── Upper leg ─────────────────────────────────────────────────
        assy.add(
            make_upper_leg(),
            name=f"{name}_upper_leg",
            loc=cq.Location(cq.Vector(lx, ly, _UL_TOP_Z)),
        )

        # ── KFE servo (in upper leg bottom block) ─────────────────────
        assy.add(
            make_servo().rotate((0, 0, 0), (0, 1, 0), 90),
            name=f"{name}_kfe_servo",
            loc=cq.Location(cq.Vector(lx, ly, _KFE_Z)),
        )

        # ── Lower leg ─────────────────────────────────────────────────
        assy.add(
            make_lower_leg(),
            name=f"{name}_lower_leg",
            loc=cq.Location(cq.Vector(lx, ly, _ANKLE_Z)),
        )

        # ── Foot ──────────────────────────────────────────────────────
        assy.add(
            make_foot(),
            name=f"{name}_foot",
            loc=cq.Location(cq.Vector(lx, ly, _FOOT_Z)),
        )

    return assy


if __name__ == "__main__":
    import cadquery as cq
    print("Building assembly…")
    assy = build()
    compound = assy.toCompound()
    cq.exporters.export(compound, "quadruped_v2.step")
    cq.exporters.export(compound, "quadruped_v2.stl")
    print("Exported quadruped_v2.step and quadruped_v2.stl")

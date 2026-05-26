"""
Body chassis – split at X=0 into front and rear halves so each piece
fits on a 220×220 mm print bed.

Each half is printed with the split face down.

Features:
  • 4 mm shell walls
  • 4× shoulder-bracket mounting pads per side (one per leg corner)
  • Electronics bay opening on top
  • Battery bay opening on bottom
  • 4× M4 heat-set inserts on each split face for the joining bolts
"""
import cadquery as cq
from .config import (
    BODY_L, BODY_W, BODY_H, BODY_WALL,
    LEG_X, SV_L, SV_H, SV_W, SV_FLANGE_W, SV_FLANGE_T, SV_FLANGE_Z,
    SV_HOLE_X, SV_HOLE_Y_OUT,
    WALL, M3_INSERT, M3_INSERT_D, M3_CLEAR, M4_INSERT, M4_CLEAR, FIT,
    SHOULDER_MOUNT_DX, SHOULDER_MOUNT_DZ,
)

_PAD_W   = SV_L + 12.0
_PAD_H   = SV_H + 10.0
_PAD_T   = BODY_WALL + 4.0
_MOUNT_DX = SHOULDER_MOUNT_DX
_MOUNT_DZ = SHOULDER_MOUNT_DZ

# M4 join bolt positions on split face (symmetric about Y)
_JOIN_Y   = BODY_W / 2 - 15.0
_JOIN_Z   = [BODY_H / 2 - 10.0, -BODY_H / 2 + 10.0]


def _half_body(front: bool) -> cq.Workplane:
    """Build one body half.  front=True → +X half; front=False → −X half."""
    sign  = 1 if front else -1
    hlen  = BODY_L / 2   # 175 mm

    # ── Outer shell ──────────────────────────────────────────────────────────
    half = (cq.Workplane("XY")
            .box(hlen, BODY_W, BODY_H)
            .translate((sign * hlen / 2, 0, 0)))

    # ── Hollow interior (battery/electronics bay) ─────────────────────────
    cavity = (cq.Workplane("XY")
              .box(hlen - BODY_WALL,
                   BODY_W - 2 * BODY_WALL,
                   BODY_H - 2 * BODY_WALL)
              .translate((sign * hlen / 2, 0, 0)))
    half = half.cut(cavity)

    # ── Top electronics access slot ───────────────────────────────────────
    top_slot = (cq.Workplane("XZ")
                .workplane(offset=BODY_W / 2 + 1)
                .center(sign * hlen / 2, 0)
                .box(hlen - 30, BODY_H - 20, BODY_WALL + 2))
    half = half.cut(top_slot)

    # ── Bottom battery access slot ────────────────────────────────────────
    bot_slot = (cq.Workplane("XZ")
                .workplane(offset=-(BODY_W / 2 + 1))
                .center(sign * hlen / 2, 0)
                .box(hlen - 30, BODY_H - 20, BODY_WALL + 2))
    half = half.cut(bot_slot)

    # ── Shoulder mounting pads (one on each side, per half = 2 pads) ──────
    for sy in [1, -1]:
        pad_y_face = sy * BODY_W / 2
        pad_x_ctr  = sign * LEG_X
        pad_z_ctr  = 0.0

        # Pad block (protrudes inward from side wall)
        pad = (cq.Workplane("YZ")
               .workplane(offset=sign * (LEG_X - _PAD_W / 2))
               .center(sy * (BODY_W / 2 - _PAD_T / 2), 0)
               .box(_PAD_T, _PAD_W, _PAD_H))
        half = half.union(pad)

        # 4× M3 heat-set inserts for shoulder bracket bolts (into side wall)
        for dx in [_MOUNT_DX, -_MOUNT_DX]:
            for dz in [_MOUNT_DZ, -_MOUNT_DZ]:
                insert_cyl = (cq.Workplane("XY")
                              .workplane(offset=pad_z_ctr + dz)
                              .center(pad_x_ctr + dx,
                                      sy * (BODY_W / 2 - M3_INSERT_D))
                              .cylinder(M3_INSERT_D, M3_INSERT / 2))
                half = half.cut(insert_cyl)

    # ── M4 heat-set inserts on split face ─────────────────────────────────
    split_x = 0.0
    for sy in [1, -1]:
        for z in _JOIN_Z:
            ins = (cq.Workplane("YZ")
                   .workplane(offset=split_x - sign * M3_INSERT_D)
                   .center(sy * _JOIN_Y, z)
                   .cylinder(M3_INSERT_D, M4_INSERT / 2))
            half = half.cut(ins)

    return half


def make_body_front() -> cq.Workplane:
    return _half_body(front=True)


def make_body_rear() -> cq.Workplane:
    return _half_body(front=False)

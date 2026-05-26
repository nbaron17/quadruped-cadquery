import cadquery as cq

# ─── Parameters ─────────────────────────────────────────────────────────────
BODY_L = 200    # body fore-aft length  (mm)
BODY_W = 110    # body left-right width (mm)
BODY_H = 38     # body height           (mm)

SV_L, SV_W, SV_H = 41, 20, 43   # MG996R dimensions (L x W x H)

UL  = 70    # upper leg length
LL  = 70    # lower leg length
LW  = 14    # leg bar width
LT  = 10    # leg bar thickness
FR  = 7     # foot sphere radius

LEG_X = 72                      # fore-aft offset from body centre to leg column
HIP_Y = BODY_W / 2 + SV_H + 8  # lateral: body edge + HAA servo depth + gap

# ─── Height stack (Z, measured from ground up) ──────────────────────────────
foot_z     = FR
ll_bot_z   = FR * 2              # lower leg bottom (just clears foot)
ll_ctr_z   = ll_bot_z + LL / 2
ll_top_z   = ll_bot_z + LL
kfe_ctr_z  = ll_top_z + SV_H / 2
ul_bot_z   = ll_top_z + SV_H
ul_ctr_z   = ul_bot_z + UL / 2
ul_top_z   = ul_bot_z + UL
hfe_ctr_z  = ul_top_z + SV_H / 2
body_bot_z = ul_top_z + SV_H
body_ctr_z = body_bot_z + BODY_H / 2

# ─── Part factories ──────────────────────────────────────────────────────────
def make_body():
    return (
        cq.Workplane("XY")
        .box(BODY_L, BODY_W, BODY_H)
        .edges("|Z").fillet(12)
        .edges("#Z").fillet(3)
    )

def make_servo():
    return cq.Workplane("XY").box(SV_L, SV_W, SV_H)

def make_servo_rotated(axis, angle):
    """Servo block rotated about a given axis through origin."""
    return (
        cq.Workplane("XY")
        .box(SV_L, SV_W, SV_H)
        .rotate((0, 0, 0), axis, angle)
    )

def make_leg_bar(length):
    return (
        cq.Workplane("XY")
        .box(LW, LT, length)
        .edges("|Z").fillet(3)
    )

def make_foot():
    return cq.Workplane("XY").sphere(FR)

def make_hip_bracket(sy):
    """Horizontal bar linking HAA servo (body side) to HFE servo (leg column)."""
    reach = HIP_Y - BODY_W / 2   # lateral distance to bridge
    bar = cq.Workplane("XY").box(LW, reach, 10).edges("|Z").fillet(2)
    return bar

# ─── Assembly ────────────────────────────────────────────────────────────────
assy = cq.Assembly()

# Body
assy.add(make_body(), name="body",
         loc=cq.Location(cq.Vector(0, 0, body_ctr_z)))

legs = [
    ( 1,  1, "fl"),   # front-left
    ( 1, -1, "fr"),   # front-right
    (-1,  1, "rl"),   # rear-left
    (-1, -1, "rr"),   # rear-right
]

for sx, sy, n in legs:
    lx = sx * LEG_X
    ly = sy * HIP_Y

    # ── HAA servo ────────────────────────────────────────────────────────────
    # Mounted on body side, shaft pointing outward (Y direction).
    # Achieved by rotating the servo 90° about X so its H axis aligns with Y.
    haa_y = sy * (BODY_W / 2 + SV_H / 2)
    assy.add(
        make_servo_rotated((1, 0, 0), 90),
        name=f"{n}_haa",
        loc=cq.Location(cq.Vector(lx, haa_y, body_ctr_z))
    )

    # ── Hip bracket ──────────────────────────────────────────────────────────
    bracket_y = sy * (BODY_W / 2 + (HIP_Y - BODY_W / 2) / 2)
    assy.add(
        make_hip_bracket(sy),
        name=f"{n}_bracket",
        loc=cq.Location(cq.Vector(lx, bracket_y, body_bot_z + 5))
    )

    # ── HFE servo (hip flexion) ───────────────────────────────────────────────
    # Shaft points in X direction (forward-back), so rotate 90° about Y.
    assy.add(
        make_servo_rotated((0, 1, 0), 90),
        name=f"{n}_hfe",
        loc=cq.Location(cq.Vector(lx, ly, hfe_ctr_z))
    )

    # ── Upper leg ────────────────────────────────────────────────────────────
    assy.add(make_leg_bar(UL), name=f"{n}_upper",
             loc=cq.Location(cq.Vector(lx, ly, ul_ctr_z)))

    # ── KFE servo (knee) ─────────────────────────────────────────────────────
    assy.add(
        make_servo_rotated((0, 1, 0), 90),
        name=f"{n}_kfe",
        loc=cq.Location(cq.Vector(lx, ly, kfe_ctr_z))
    )

    # ── Lower leg ────────────────────────────────────────────────────────────
    assy.add(make_leg_bar(LL), name=f"{n}_lower",
             loc=cq.Location(cq.Vector(lx, ly, ll_ctr_z)))

    # ── Foot ─────────────────────────────────────────────────────────────────
    assy.add(make_foot(), name=f"{n}_foot",
             loc=cq.Location(cq.Vector(lx, ly, foot_z)))

# ─── Export ──────────────────────────────────────────────────────────────────
result = assy.toCompound()
cq.exporters.export(result, "quadruped.step")
cq.exporters.export(result, "quadruped.stl")
print(f"Done — body centre at Z={body_ctr_z:.1f} mm, total height ≈ {body_bot_z + BODY_H:.0f} mm")

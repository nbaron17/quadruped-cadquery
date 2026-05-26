# ─── Robot overall ───────────────────────────────────────────────────────────
BODY_L    = 350.0   # body fore-aft length  (mm)
BODY_W    = 140.0   # body left-right width (mm)
BODY_H    = 60.0    # body height           (mm)
BODY_WALL = 4.0     # shell wall thickness

# Fore-aft position of each leg column from body centre
LEG_X = 130.0

# ─── MG996R servo (actual datasheet dims) ────────────────────────────────────
# Orientation convention used here: shaft pointing in +Z (upward)
SV_L = 40.7     # length (fore-aft of servo)
SV_W = 19.7     # width  (left-right of servo body, without flanges)
SV_H = 42.9     # height (shaft axis direction)

# Mounting flanges: thin horizontal shelves on each long (SV_L) side
SV_FLANGE_W   = 3.2    # how far flange extends beyond SV_W on each side
SV_FLANGE_T   = 2.5    # flange thickness (vertical)
SV_FLANGE_Z   = 14.0   # flange bottom surface measured from servo bottom

# M3 screw holes in flanges – 2 holes per flange (front & rear)
SV_HOLE_X     = 15.0   # ±offset from servo centre along SV_L axis
SV_HOLE_Y_OUT = SV_W / 2 + SV_FLANGE_W / 2  # Y offset from servo centre

# Output shaft (on top face, centred on width, 10 mm from front edge)
SV_SHAFT_D    = 5.9
SV_SHAFT_H    = 5.5    # protrusion above servo top

# ─── Servo horn attachment ────────────────────────────────────────────────────
HORN_BOSS_D  = 14.0    # outer diameter of horn interface boss
HORN_BOLT_R  = 6.5     # PCD of 4× M2.5 attachment bolts
HORN_CTR_D   = 3.2     # centre screw clearance (M3)
M25_CLEAR    = 2.8     # M2.5 clearance hole

# ─── Hardware ─────────────────────────────────────────────────────────────────
M3_CLEAR     = 3.4     # M3 clearance hole
M3_INSERT    = 4.5     # M3 heat-set insert hole (±0.1 mm for PLA)
M3_INSERT_D  = 6.0     # insert depth
M3_CAP_D     = 5.5     # M3 SHCS head diameter
M3_CAP_H     = 3.0     # M3 SHCS head height
M3_NUT_SW    = 5.5     # M3 hex nut width across flats
M3_NUT_H     = 2.4     # M3 hex nut height

M4_CLEAR     = 4.3     # M4 clearance (body join bolts)
M4_INSERT    = 5.5     # M4 heat-set insert

# ─── Print tolerances ─────────────────────────────────────────────────────────
FIT          = 0.25    # sliding fit clearance per side (servo in pocket)
WALL         = 3.0     # minimum structural wall
CHAMFER      = 0.6     # print-friendly chamfer on sharp edges

# ─── Leg geometry ─────────────────────────────────────────────────────────────
# HAA servo is in the shoulder bracket; its shaft axis = body Y direction.
# HFE servo is in the hip link;          shaft axis = body X direction.
# KFE servo is at bottom of upper leg;   shaft axis = body X direction.

UL           = 120.0   # upper leg length  (HFE shaft → KFE shaft)
LL           = 120.0   # lower leg length  (KFE shaft → ankle)
LEG_OD       = 22.0    # leg bar outer width / depth (square tube)
LEG_WALL_T   = 3.0     # leg tube wall thickness

# Lateral offset: distance from body face to HFE servo centre
# = shoulder bracket width + small gap
SHOULDER_W   = SV_H + 2 * WALL + 4.0   # bracket outer dimension in Y
HFE_Y_OUT    = BODY_W / 2 + SHOULDER_W  # HFE servo Y from body centre

# Shoulder bracket mounting hole offsets (relative to HAA servo centre)
# must be accessible by both body.py and shoulder.py
SHOULDER_MOUNT_DX = SV_HOLE_X + 4.0    # fore-aft offset
SHOULDER_MOUNT_DZ = SV_H / 2 - 8.0     # vertical offset

# ─── Foot ─────────────────────────────────────────────────────────────────────
FOOT_R       = 15.0    # radius of spherical foot
FOOT_STEM_D  = 12.0    # mounting stem diameter
FOOT_STEM_H  = 18.0    # stem height into lower leg

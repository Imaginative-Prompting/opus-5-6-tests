"""Exact Robot Mode armor mount table mapping every exterior car body panel
and wheel onto its anatomical target bone on the 5.56m giant robot.

ALL 18 exterior car body panels & 4 wheels retain exact rigid scale (1.0, 1.0, 1.0)
from Car Mode through Transformation to Robot Mode!
"""

import math
from mathutils import Euler, Matrix, Vector


def _deg(rx, ry, rz):
    return (math.radians(rx), math.radians(ry), math.radians(rz))


def _basis_euler(x_axis, y_axis):
    """Build exact right-handed Euler from desired local X and Y directions."""
    x = Vector(x_axis).normalized()
    z = x.cross(Vector(y_axis)).normalized()
    y = z.cross(x).normalized()
    m = Matrix((
        (x.x, y.x, z.x),
        (x.y, y.y, z.y),
        (x.z, y.z, z.z),
    ))
    return m.to_euler('XYZ')


def _door_wing_euler(side):
    """Exact basis for swept-up supercar scissor-door wings behind the robot's shoulders!"""
    tip_dir = Vector((side * 0.86, -0.22, 0.52)).normalized()
    y_local = -tip_dir
    paint_normal = Vector((side * 0.24, 0.94, -0.18)).normalized()
    x_local = paint_normal if side > 0 else -paint_normal
    x_local = (x_local - y_local * x_local.dot(y_local)).normalized()
    return _basis_euler(x_local, y_local)


def _wheel_back_euler(side):
    """Symmetrical upper-back shoulder wheel orientation (flat-tucked against back)."""
    outer_face = Vector((side * 0.16, -0.97, 0.16)).normalized()
    x_local = outer_face if side > 0 else -outer_face
    y_local = Vector((side * -0.96, -0.16, 0.0)).normalized()
    y_local = (y_local - x_local * y_local.dot(x_local)).normalized()
    return _basis_euler(x_local, y_local)


# bone_name, local_pos, local_euler_rad, scale
ROBOT_PANEL_MOUNTS = {
    # --- CHEST & TORSO ARMOR ---
    # Split front bumper & blazing LED headlights wrap tightly around lower/mid V-taper chest!
    "car_front_bumper_L": (
        "chest",
        Vector((-0.44, 0.42, 0.38)),
        Euler(_deg(-76.0, -8.0, 24.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    "car_front_bumper_R": (
        "chest",
        Vector((0.44, 0.42, 0.38)),
        Euler(_deg(-76.0, 8.0, -24.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    # Split crimson hood halves angle boldly across upper chest, framing the blazing cyan Power Core
    # cleanly in front of the dark chest frame with ZERO clipping!
    "car_hood_L": (
        "chest",
        Vector((-0.46, 0.54, 0.70)),
        Euler(_deg(-64.0, -14.0, 24.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    "car_hood_R": (
        "chest",
        Vector((0.46, 0.54, 0.70)),
        Euler(_deg(-64.0, 14.0, -24.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    # Wraparound windshield & roof fold neatly onto upper dorsal spine as sleek aerodynamic carapace!
    "car_roof_canopy": (
        "chest",
        Vector((0.0, -0.44, 0.70)),
        Euler(_deg(84.0, 0.0, 0.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    # Sculpted scissor doors sweep triumphantly UPWARD & OUTWARD behind shoulders as iconic Door-Wings!
    "car_door_L": (
        "chest",
        Vector((-0.62, -0.28, 0.98)),
        _door_wing_euler(-1),
        Vector((1.0, 1.0, 1.0)),
    ),
    "car_door_R": (
        "chest",
        Vector((0.62, -0.28, 0.98)),
        _door_wing_euler(1),
        Vector((1.0, 1.0, 1.0)),
    ),
    # Front wheels tuck symmetrically behind shoulder blades as twin turbine pods!
    "car_wheel_FL": (
        "chest",
        Vector((-0.66, -0.46, 0.88)),
        _wheel_back_euler(-1),
        Vector((1.0, 1.0, 1.0)),
    ),
    "car_wheel_FR": (
        "chest",
        Vector((0.66, -0.46, 0.88)),
        _wheel_back_euler(1),
        Vector((1.0, 1.0, 1.0)),
    ),
    # Active carbon rear spoiler crowns the upper dorsal pack between the crimson door-wings!
    "car_rear_wing": (
        "chest",
        Vector((0.0, -0.58, 1.08)),
        Euler(_deg(-18.0, 0.0, 0.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),

    # --- SHOULDERS & ARMS ---
    # Sculpted arched front fenders become bold curved crimson supercar shoulder pauldrons!
    "car_fender_FL": (
        "upper_arm_L",
        Vector((-0.24, 0.00, 0.14)),
        Euler(_deg(0.0, 26.0, -10.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    "car_fender_FR": (
        "upper_arm_R",
        Vector((0.24, 0.00, 0.14)),
        Euler(_deg(0.0, -26.0, 10.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    # Mid-engine carbon side air intakes become sleek outer forearm gauntlet shields!
    "car_intake_L": (
        "forearm_L",
        Vector((-0.20, 0.00, -0.46)),
        Euler(_deg(0.0, 0.0, 0.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    "car_intake_R": (
        "forearm_R",
        Vector((0.20, 0.00, -0.46)),
        Euler(_deg(0.0, 0.0, 0.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),

    # --- PELVIS & LUMBAR ---
    # V10 louvered glass engine decklid folds onto rear chest/lumbar reactor pack (rotated -86 deg so
    # rear tailbar sits high behind the upper back with ZERO red bar visible between thighs!)
    "car_rear_decklid": (
        "chest",
        Vector((0.0, -0.34, 0.28)),
        Euler(_deg(-86.0, 0.0, 0.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),

    # --- LEGS (THIGHS, SHINS, ANKLES & FEET) ---
    # Gloss carbon side skirts mount cleanly along outer thighs as sweeping hip-blade armor!
    "car_skirt_L": (
        "thigh_L",
        Vector((-0.26, -0.02, -0.48)),
        Euler(_deg(86.0, 10.0, 0.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    "car_skirt_R": (
        "thigh_R",
        Vector((0.26, -0.02, -0.48)),
        Euler(_deg(86.0, -10.0, 0.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    # Muscular rear haunches wrap tightly around the outer-front shins (-90 deg puts sleek crimson
    # haunch & glowing LED taillight up at knee/upper shin crest with ZERO ankle protrusion!)
    "car_rear_quarter_L": (
        "shin_L",
        Vector((-0.22, 0.06, -0.84)),
        Euler(_deg(-90.0, 0.0, -16.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    "car_rear_quarter_R": (
        "shin_R",
        Vector((0.22, 0.06, -0.84)),
        Euler(_deg(-90.0, 0.0, 16.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    # Wide 21" rear wheels tuck symmetrically along outer-rear ankles/calves!
    "car_wheel_RL": (
        "shin_L",
        Vector((-0.28, -0.16, -0.96)),
        Euler(_deg(0.0, 0.0, 0.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    "car_wheel_RR": (
        "shin_R",
        Vector((0.28, -0.16, -0.96)),
        Euler(_deg(0.0, 0.0, 0.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    # Rear carbon diffuser & twin heat-blued titanium exhausts become heavy calf/heel boost armor!
    "car_rear_bumper_L": (
        "shin_L",
        Vector((-0.08, -0.26, -1.24)),
        Euler(_deg(-24.0, 0.0, 16.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),
    "car_rear_bumper_R": (
        "shin_R",
        Vector((0.08, -0.26, -1.24)),
        Euler(_deg(-24.0, 0.0, -16.0), 'XYZ'),
        Vector((1.0, 1.0, 1.0)),
    ),

    # Internal dark floor/cockpit tub folds compactly inside the dark thoracic spine!
    "car_chassis_tub": (
        "chest",
        Vector((0.0, -0.14, 0.56)),
        Euler(_deg(90.0, 0.0, 0.0), 'XYZ'),
        Vector((0.66, 0.28, 0.54)),
    ),
}

"""3-angle studio beauty check of the complete 5.56m Standing Giant Robot
(endoskeleton + all 16 car panels + 4 wheels locked in Robot Armor Mode)."""

import sys, os, math
sys.path.insert(0, os.getcwd())

import bpy
from mathutils import Vector, Matrix, Euler

from src.materials import create_all_materials
from src.car_panels import build_all_car_panels
from src.car_details import build_all_wheels
from src.robot_skeleton import (
    build_all_robot_skeleton,
    FOOT_ANKLE_Z, L_SHIN, L_THIGH, HIP_HALF_X, PELVIS_Z,
    WAIST_OFFSET_Z, SHOULDER_LOCAL, L_UPPER_ARM, L_FOREARM,
    NECK_LOCAL, HEAD_OFFSET_Z,
)
from src.robot_mounts import ROBOT_PANEL_MOUNTS


def _mat_trs(loc, euler_deg, scale=(1, 1, 1)):
    m_t = Matrix.Translation(Vector(loc))
    m_r = Euler([math.radians(a) for a in euler_deg], 'XYZ').to_matrix().to_4x4()
    m_s = Matrix.Diagonal((scale[0], scale[1], scale[2], 1.0))
    return m_t @ m_r @ m_s


def build_robot_preview():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'METAL'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = (d.type == 'METAL')
    scene.cycles.device = 'GPU'
    scene.cycles.samples = 48
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.use_denoising = True
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Punchy'

    mats = create_all_materials()
    col_car = bpy.data.collections.new("Car")
    col_rob = bpy.data.collections.new("Robot")
    scene.collection.children.link(col_car)
    scene.collection.children.link(col_rob)

    panels = build_all_car_panels(mats, col_car)
    wheels = build_all_wheels(mats, col_car)
    skel = build_all_robot_skeleton(mats, col_rob)

    # Assemble heroic standing bone transforms (feet planted cleanly at Z = 0.000!)
    # Slight athletic superhero stance: legs splayed ~7 deg, knees gently flexed ~8 deg
    bones = {}
    bones["pelvis"] = _mat_trs((0.0, 0.0, PELVIS_Z - 0.04), (3.0, 0.0, -6.0))
    bones["chest"] = bones["pelvis"] @ _mat_trs((0.0, 0.0, WAIST_OFFSET_Z), (-2.0, 0.0, 8.0))

    # Left & Right Legs (heroic planted wide stance)
    for side, tag in [(-1, "L"), (1, "R")]:
        hip_w = bones["pelvis"] @ _mat_trs((side * HIP_HALF_X, 0.0, 0.0), (14.0 if side > 0 else -4.0, side * -6.0, side * -8.0))
        bones[f"thigh_{tag}"] = hip_w
        knee_w = hip_w @ _mat_trs((0.0, 0.0, -L_THIGH), (-18.0 if side > 0 else -12.0, side * 4.0, 0.0))
        bones[f"shin_{tag}"] = knee_w
        # Foot flat on ground at ankle world position!
        ankle_pos = (knee_w @ Vector((0.0, 0.0, -L_SHIN)))
        bones[f"foot_{tag}"] = _mat_trs((ankle_pos.x, ankle_pos.y, FOOT_ANKLE_Z), (0.0, 0.0, side * -12.0))

    # Fix pelvis Z analytically so lowest ankle is exactly at FOOT_ANKLE_Z!
    min_ankle_z = min((bones["shin_L"] @ Vector((0, 0, -L_SHIN))).z,
                      (bones["shin_R"] @ Vector((0, 0, -L_SHIN))).z)
    dz = FOOT_ANKLE_Z - min_ankle_z
    shift = Matrix.Translation((0.0, 0.0, dz))
    for k in list(bones.keys()):
        if not k.startswith("foot_"):
            bones[k] = shift @ bones[k]
    for tag, side in [("L", -1), ("R", 1)]:
        ap = bones[f"shin_{tag}"] @ Vector((0, 0, -L_SHIN))
        bones[f"foot_{tag}"] = _mat_trs((ap.x, ap.y, FOOT_ANKLE_Z), (0.0, 0.0, side * -12.0))

    # Heroic battle-ready arms & clenched fists
    for side, tag in [(-1, "L"), (1, "R")]:
        sx, sy, sz = SHOULDER_LOCAL
        sh_m = bones["chest"] @ _mat_trs((side * sx, sy, sz), (-14.0 if side > 0 else -8.0, side * -16.0, side * -8.0))
        bones[f"upper_arm_{tag}"] = sh_m
        el_m = sh_m @ _mat_trs((0.0, 0.0, -L_UPPER_ARM), (38.0 if side > 0 else 28.0, side * 6.0, side * 12.0))
        bones[f"forearm_{tag}"] = el_m
        wr_m = el_m @ _mat_trs((0.0, 0.0, -L_FOREARM), (6.0, 0.0, side * 8.0))
        bones[f"hand_{tag}"] = wr_m

    # Neck & Head looking confidently slightly toward camera!
    bones["neck"] = bones["chest"] @ _mat_trs(NECK_LOCAL, (0.0, 0.0, 0.0))
    bones["head"] = bones["neck"] @ _mat_trs((0.0, 0.0, HEAD_OFFSET_Z), (-6.0, 0.0, -10.0))

    # Apply transforms to skeleton meshes
    for bname in ["pelvis", "chest", "thigh_L", "thigh_R", "shin_L", "shin_R",
                  "foot_L", "foot_R", "upper_arm_L", "upper_arm_R", "forearm_L", "forearm_R"]:
        skel[bname].matrix_world = bones[bname]

    # Hands & curled fists!
    for side, tag in [(-1, "L"), (1, "R")]:
        hdict = skel[f"hand_{tag}"]
        hm = bones[f"hand_{tag}"]
        hdict["palm"].matrix_world = hm
        for prox, dist, p_off, d_off in hdict["fingers"]:
            pm = hm @ Matrix.Translation(p_off) @ Euler((0.0, side * math.radians(-78.0), 0.0), 'XYZ').to_matrix().to_4x4()
            prox.matrix_world = pm
            dm = pm @ Matrix.Translation(d_off) @ Euler((0.0, side * math.radians(-85.0), 0.0), 'XYZ').to_matrix().to_4x4()
            dist.matrix_world = dm
        t_prox, t_dist, tp_off, td_off = hdict["thumb"]
        tpm = hm @ Matrix.Translation(tp_off) @ Euler((math.radians(-42.0), side * math.radians(-22.0), side * math.radians(-30.0)), 'XYZ').to_matrix().to_4x4()
        t_prox.matrix_world = tpm
        tdm = tpm @ Matrix.Translation(td_off) @ Euler((math.radians(-45.0), 0.0, 0.0), 'XYZ').to_matrix().to_4x4()
        t_dist.matrix_world = tdm

    # Head & snapped-shut battle masks
    hp = skel["head_parts"]
    hp["neck"].matrix_world = bones["neck"]
    hp["head"].matrix_world = bones["head"]
    hp["mask_L"].matrix_world = bones["head"]
    hp["mask_R"].matrix_world = bones["head"]

    # Snap ALL car panels & wheels into their exact ROBOT_PANEL_MOUNTS!
    all_parts = dict(panels)
    for wkey, (wobj, cobj, _) in wheels.items():
        all_parts[f"car_wheel_{wkey}"] = wobj
        cobj.hide_render = True  # calipers tucked with wheel hub in preview

    for pname, (bname, lpos, leul, lscale) in ROBOT_PANEL_MOUNTS.items():
        obj = all_parts[pname]
        local_m = Matrix.Translation(lpos) @ leul.to_matrix().to_4x4() @ Matrix.Diagonal((lscale.x, lscale.y, lscale.z, 1.0))
        obj.matrix_world = bones[bname] @ local_m

    # Wet asphalt floor + subtle 1.8m human scale reference post off to the side
    bpy.ops.mesh.primitive_plane_add(size=80.0, location=(0, 0, 0))
    ground = bpy.context.active_object
    ground.data.materials.append(mats["wet_asphalt"])

    # Twilight world + strong cinematic studio lights
    world = bpy.data.worlds.new("RobotStudio")
    scene.world = world
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.025, 0.040, 0.072, 1.0)
    bg.inputs["Strength"].default_value = 0.85

    def add_area(name, loc, rot_deg, energy, sx, sy, color):
        ld = bpy.data.lights.new(name, 'AREA')
        ld.energy = energy
        ld.shape = 'RECTANGLE'
        ld.size = sx
        ld.size_y = sy
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        scene.collection.objects.link(lo)
        lo.location = loc
        lo.rotation_euler = tuple(math.radians(a) for a in rot_deg)
        return lo

    add_area("WarmHeroKey", (6.5, 7.5, 6.2), (58, 0, 140), 5500, 4.5, 4.5, (1.0, 0.86, 0.70))
    add_area("CoolRimLeft", (-6.8, -4.5, 5.5), (68, 0, -58), 4200, 4.0, 5.5, (0.35, 0.72, 1.0))
    add_area("OverheadFill", (0.0, 2.0, 9.5), (12, 0, 0), 3200, 4.0, 4.0, (0.85, 0.92, 1.0))
    add_area("FrontLowFill", (-4.5, 6.5, 1.8), (82, 0, -145), 1600, 3.0, 2.0, (0.65, 0.80, 1.0))

    cam_d = bpy.data.cameras.new("Cam")
    cam_d.lens = 38.0
    cam = bpy.data.objects.new("Cam", cam_d)
    scene.collection.objects.link(cam)
    scene.camera = cam

    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720

    def aim_and_render(loc, target, lens, out_path):
        cam_d.lens = lens
        cam.location = Vector(loc)
        cam.rotation_euler = (Vector(target) - cam.location).to_track_quat('-Z', 'Y').to_euler()
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)

    # 1. Hero full-body low-angle front-3/4 shot
    aim_and_render((4.8, 8.6, 1.9), (0.0, 0.0, 2.85), 35.0, "//previews/robot_front34.png")
    # 2. Close-up bust shot (head, chest power core, headlights, shoulder pauldrons, door wings)
    aim_and_render((2.4, 4.8, 4.2), (0.0, 0.2, 4.55), 50.0, "//previews/robot_bust.png")
    # 3. Full-body rear-3/4 shot (door wings, canopy backpack, V10 lumbar reactor, rear wheels!)
    aim_and_render((-5.2, -8.2, 2.6), (0.0, 0.0, 2.85), 35.0, "//previews/robot_rear34.png")


if __name__ == "__main__":
    build_robot_preview()

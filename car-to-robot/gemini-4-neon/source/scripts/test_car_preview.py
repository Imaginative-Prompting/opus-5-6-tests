"""Quick 3-angle beauty check of the exotic sports car."""

import sys, os, math
sys.path.insert(0, os.getcwd())

import bpy
from mathutils import Vector

from src.materials import create_all_materials
from src.car_panels import build_all_car_panels
from src.car_details import build_all_wheels


def setup_studio_test():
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
    scene.view_settings.exposure = 0.0

    mats = create_all_materials()
    col = bpy.data.collections.new("Car")
    scene.collection.children.link(col)

    build_all_car_panels(mats, col)
    build_all_wheels(mats, col)

    # Wet asphalt studio ground plane
    bpy.ops.mesh.primitive_plane_add(size=60.0, location=(0, 0, 0))
    ground = bpy.context.active_object
    ground.data.materials.append(mats["wet_asphalt"])

    # Soft dark twilight world
    world = bpy.data.worlds.new("StudioWorld")
    scene.world = world
    nt = world.node_tree
    bg = nt.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.025, 0.038, 0.065, 1.0)
    bg.inputs["Strength"].default_value = 0.85

    # Studio automotive overhead softbox strip + warm rim + cool fill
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

    add_area("OverheadStrip", (0.0, 0.2, 4.2), (0, 0, 0), 950, 1.4, 7.0, (0.95, 0.97, 1.0))
    add_area("WarmKey", (5.5, 3.8, 2.8), (62, 0, 128), 1100, 3.5, 1.6, (1.0, 0.82, 0.62))
    add_area("CoolRim", (-5.5, -3.5, 2.4), (65, 0, -55), 850, 4.0, 1.4, (0.45, 0.72, 1.0))

    cam_d = bpy.data.cameras.new("Cam")
    cam_d.lens = 42.0
    cam = bpy.data.objects.new("Cam", cam_d)
    scene.collection.objects.link(cam)
    scene.camera = cam

    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720

    def aim_and_render(loc, target, out_path):
        cam.location = Vector(loc)
        direction = Vector(target) - cam.location
        cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
        scene.render.filepath = out_path
        bpy.ops.render.render(write_still=True)

    aim_and_render((3.9, 4.3, 1.15), (0.0, 0.15, 0.52), "//previews/car_front34.png")
    aim_and_render((-5.8, 0.0, 0.92), (0.0, 0.0, 0.56), "//previews/car_side.png")
    aim_and_render((-3.8, -4.3, 1.25), (0.0, -0.15, 0.55), "//previews/car_rear34.png")


if __name__ == "__main__":
    setup_studio_test()

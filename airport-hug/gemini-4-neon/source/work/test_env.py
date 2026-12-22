import sys, os, math
sys.path.insert(0, os.path.abspath("src"))
import bpy
from mathutils import Vector
from environment import build_airport_environment
from props import build_flower_bouquet, build_rolling_suitcase
from lighting_lookdev import setup_world_and_lighting, setup_render_and_compositor
from character_mesh import build_character_meshes
from character_rig import build_armature, solve_two_bone_ik, pose_hand_world

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.frame_set(96)  # Doors open!

build_airport_environment(scene)
setup_world_and_lighting(scene)
setup_render_and_compositor(scene, samples=48, res_x=1280, res_y=720, motion_blur=False)

pcol = bpy.data.collections.new("Props")
scene.collection.children.link(pcol)
bouquet = build_flower_bouquet(pcol)
suitcase = build_rolling_suitcase(pcol)

col_a = bpy.data.collections.new("Arthur")
scene.collection.children.link(col_a)
pa = build_character_meshes("arthur", col_a)
ra = build_armature(pa, col_a)
ra.location = (-0.52, 0.55, 0.0)

col_m = bpy.data.collections.new("Maya")
scene.collection.children.link(col_m)
pm = build_character_meshes("maya", col_m)
rm = build_armature(pm, col_m)
rm.location = (0.15, 6.2, 0.0)
rm.rotation_euler = (0, 0, math.radians(180))
bpy.context.view_layer.update()

# Arthur holding bouquet in front of him!
solve_two_bone_ik(ra, "upper_arm.L", "forearm.L", (-0.64, 0.84, 1.05), (-0.82, 0.45, 1.15), Vector((-1, 0, 0)))
solve_two_bone_ik(ra, "upper_arm.R", "forearm.R", (-0.42, 0.85, 1.03), (-0.22, 0.45, 1.15), Vector((1, 0, 0)))
pose_hand_world(ra, "L", (0.7, 0.6, -0.1), (-0.6, 0.7, 0.2), curl_vals=0.72)
pose_hand_world(ra, "R", (-0.7, 0.6, -0.1), (0.6, 0.7, 0.2), curl_vals=0.72)
bouquet.location = (-0.53, 0.90, 1.04)
bouquet.rotation_euler = (math.radians(-18), math.radians(14), 0)

# Maya pulling suitcase!
solve_two_bone_ik(rm, "upper_arm.L", "forearm.L", (0.36, 6.18, 0.86), (0.45, 6.45, 1.06), Vector((1, 0, 0)))
solve_two_bone_ik(rm, "upper_arm.R", "forearm.R", (-0.16, 6.42, 0.91), (-0.18, 6.52, 1.12), Vector((-1, 0, 0)))
pose_hand_world(rm, "R", (0.0, 0.4, -0.9), (-1, 0, 0), curl_vals=0.82)
suitcase.location = (-0.18, 6.58, 0.0)
suitcase.rotation_euler = (math.radians(14), 0, math.radians(180))

cam_d = bpy.data.cameras.new("Cam")
cam_o = bpy.data.objects.new("Cam", cam_d)
scene.collection.objects.link(cam_o)
scene.camera = cam_o

def aim(loc, tgt, lens=35.0, fstop=2.8):
    cam_o.location = Vector(loc)
    d = Vector(tgt) - Vector(loc)
    cam_o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam_d.lens = lens
    cam_d.dof.use_dof = True
    cam_d.dof.focus_distance = d.length
    cam_d.dof.aperture_fstop = fstop

# View 1: Wide Establishing Arrivals Hall (Shot 1 framing!)
aim((2.5, -2.8, 1.52), (-0.25, 4.2, 1.75), lens=35.0, fstop=4.0)
scene.render.filepath = "//work/env_wide.png"
bpy.ops.render.render(write_still=True)

# View 2: Reverse looking toward Maya emerging through the glowing doors with suitcase (Shot 3 framing!)
aim((-0.55, 2.5, 1.46), (0.10, 6.2, 1.38), lens=65.0, fstop=2.2)
scene.render.filepath = "//work/env_maya_doors.png"
bpy.ops.render.render(write_still=True)

# View 3: Arthur CU holding bouquet with twilight bokeh behind him (Shot 2 framing!)
aim((0.55, 1.85, 1.62), (-0.52, 0.58, 1.54), lens=85.0, fstop=2.0)
scene.render.filepath = "//work/env_arthur_cu.png"
bpy.ops.render.render(write_still=True)
print("Env lookdev done!")

import sys, os, math
sys.path.insert(0, os.path.abspath("src"))
import bpy
from mathutils import Vector, Euler
from character_mesh import build_character_meshes
from character_rig import build_armature, solve_two_bone_ik, pose_hand_world

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type = 'METAL'
prefs.get_devices()
for d in prefs.devices:
    d.use = (d.type == 'METAL')
scene.render.engine = 'CYCLES'
scene.cycles.device = 'GPU'
scene.cycles.samples = 48
scene.cycles.use_denoising = True
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'

world = bpy.data.worlds.new("W")
scene.world = world
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.04, 0.06, 0.10, 1.0)
bg.inputs["Strength"].default_value = 0.65

def add_area(name, loc, rot_deg, energy, size, color):
    ld = bpy.data.lights.new(name, 'AREA')
    ld.energy = energy
    ld.size = size
    ld.color = color
    lo = bpy.data.objects.new(name, ld)
    scene.collection.objects.link(lo)
    lo.location = loc
    lo.rotation_euler = tuple(math.radians(a) for a in rot_deg)

add_area("Key",  (2.2, 2.8, 2.7), (52, 0, 142), 260, 1.4, (1.0, 0.87, 0.72))
add_area("Fill", (-2.6, 2.2, 1.8), (72, 0, -135), 95, 2.0, (0.72, 0.84, 1.0))
add_area("Rim",  (-1.0, -2.5, 2.4), (60, 0, -20), 220, 1.2, (0.58, 0.76, 1.0))

bpy.ops.mesh.primitive_plane_add(size=12.0, location=(0, 0, 0))
fl = bpy.context.active_object
m = bpy.data.materials.new("Fl")
m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.14, 0.15, 0.17, 1)
m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.35
fl.data.materials.append(m)

col_a = bpy.data.collections.new("Arthur")
scene.collection.children.link(col_a)
parts_a = build_character_meshes("arthur", col_a)
rig_a = build_armature(parts_a, col_a)
rig_a.location = (-0.42, 0.0, 0.0)

col_m = bpy.data.collections.new("Maya")
scene.collection.children.link(col_m)
parts_m = build_character_meshes("maya", col_m)
rig_m = build_armature(parts_m, col_m)
rig_m.location = (0.42, 0.0, 0.0)
bpy.context.view_layer.update()

# Pose both arms cleanly with 2-bone IK!
# Arthur: relaxed left arm down, right arm gently bent forward as if reaching/holding
solve_two_bone_ik(rig_a, "upper_arm.L", "forearm.L", (-0.68, 0.05, 0.90), (-0.75, -0.35, 1.15), Vector((-1, 0, 0)))
pose_hand_world(rig_a, "L", (0.05, 0.12, -0.98), (-1, 0, 0), curl_vals=0.28)

solve_two_bone_ik(rig_a, "upper_arm.R", "forearm.R", (-0.18, 0.28, 1.06), (0.05, -0.20, 1.15), Vector((0.7, 0.4, 0.5)))
pose_hand_world(rig_a, "R", (-0.25, 0.85, 0.35), (0.65, 0.25, 0.72), curl_vals=0.52, spread=0.35)

# Maya: relaxed natural arms
solve_two_bone_ik(rig_m, "upper_arm.L", "forearm.L", (0.19, 0.06, 0.86), (0.12, -0.30, 1.08), Vector((-1, 0, 0)))
pose_hand_world(rig_m, "L", (0.08, 0.15, -0.98), (-1, 0, 0), curl_vals=0.22)
solve_two_bone_ik(rig_m, "upper_arm.R", "forearm.R", (0.65, 0.06, 0.86), (0.72, -0.30, 1.08), Vector((1, 0, 0)))
pose_hand_world(rig_m, "R", (-0.08, 0.15, -0.98), (1, 0, 0), curl_vals=0.22)

# Warm gentle smiles
for parts in (parts_a, parts_m):
    parts["head"].data.shape_keys.key_blocks["smile_warm"].value = 0.65
    parts["lids"].data.shape_keys.key_blocks["squint_happy"].value = 0.22
    if parts["beard"]:
        parts["beard"].data.shape_keys.key_blocks["smile_warm"].value = 0.65

cam_d = bpy.data.cameras.new("Cam")
cam_o = bpy.data.objects.new("Cam", cam_d)
scene.collection.objects.link(cam_o)
scene.camera = cam_o

def aim_cam(loc, target, lens=65.0):
    cam_o.location = Vector(loc)
    d = Vector(target) - Vector(loc)
    cam_o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam_d.lens = lens

scene.render.resolution_x = 960
scene.render.resolution_y = 720
bpy.context.view_layer.update()

aim_cam((0.05, 3.2, 1.15), (0.0, 0.0, 0.96), lens=50)
scene.render.filepath = "//work/lookdev_full.png"
bpy.ops.render.render(write_still=True)

aim_cam((-0.14, 0.90, 1.66), (-0.42, 0.06, 1.64), lens=85)
scene.render.filepath = "//work/lookdev_arthur_face.png"
bpy.ops.render.render(write_still=True)

aim_cam((0.14, 0.85, 1.54), (0.42, 0.06, 1.52), lens=85)
scene.render.filepath = "//work/lookdev_maya_face.png"
bpy.ops.render.render(write_still=True)

# Macro shot right onto Arthur's posed right hand!
pb_h = rig_a.pose.bones["hand.R"]
h_world = rig_a.matrix_world @ pb_h.tail
aim_cam((h_world.x + 0.16, h_world.y + 0.34, h_world.z + 0.16), h_world + Vector((-0.02, 0.04, 0.0)), lens=95)
scene.render.filepath = "//work/lookdev_hand.png"
bpy.ops.render.render(write_still=True)
print("Lookdev v2 complete!")

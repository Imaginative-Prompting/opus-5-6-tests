import sys, os
sys.path.insert(0, os.path.abspath("src"))
import bpy
from build_scene import build_master_scene
from config import SHOTS, WORK_DIR
from render_shot import _setup_gpu

build_master_scene()

# Immediately render 12-panel storyboard v2 in the exact same Blender session!
scene = bpy.context.scene
_setup_gpu(scene, samples=40, rx=960, ry=540, mblur=False)
shot_map = {s[0]: s for s in SHOTS}
picks = [
    (1, 78,  "sb_01_wait"),
    (2, 148, "sb_02_arthur_spot"),
    (3, 212, "sb_03_maya_drop"),
    (4, 266, "sb_04a_bouquet_drop"),
    (4, 296, "sb_04b_impact"),
    (4, 308, "sb_04c_catch_step"),
    (5, 342, "sb_05_embrace_flush"),
    (6, 430, "sb_06a_hand_land"),
    (6, 486, "sb_06b_hand_clench"),
    (7, 568, "sb_07_face_shoulder"),
    (8, 668, "sb_08_her_hands"),
    (9, 770, "sb_09_holding_on"),
]
sb_dir = os.path.join(WORK_DIR, "storyboard_v2")
os.makedirs(sb_dir, exist_ok=True)
for sid, fr, label in picks:
    _, _, _, _, cname, _ = shot_map[sid]
    scene.camera = bpy.data.objects[cname]
    scene.frame_set(fr)
    scene.render.filepath = os.path.join(sb_dir, f"{label}.png")
    bpy.ops.render.render(write_still=True)
    print(f"Rendered {label}")

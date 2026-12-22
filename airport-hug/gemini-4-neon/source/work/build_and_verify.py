import sys, os
sys.path.insert(0, os.path.abspath("src"))
import bpy
from build_scene import build_master_scene
from config import SHOTS, WORK_DIR
from render_shot import _setup_gpu

build_master_scene()

scene = bpy.context.scene
_setup_gpu(scene, samples=44, rx=960, ry=540, mblur=False)
shot_map = {s[0]: s for s in SHOTS}
picks = [
    (4, 296, "v3_04b_impact"),
    (4, 308, "v3_04c_catch_step"),
    (5, 342, "v3_05_embrace"),
    (6, 486, "v3_06b_hand_clench"),
    (7, 568, "v3_07_face_shoulder"),
    (8, 668, "v3_08_her_hands"),
]
sb_dir = os.path.join(WORK_DIR, "storyboard_v3")
os.makedirs(sb_dir, exist_ok=True)
for sid, fr, label in picks:
    _, _, _, _, cname, _ = shot_map[sid]
    scene.camera = bpy.data.objects[cname]
    scene.frame_set(fr)
    scene.render.filepath = os.path.join(sb_dir, f"{label}.png")
    bpy.ops.render.render(write_still=True)
    print(f"Rendered {label}")

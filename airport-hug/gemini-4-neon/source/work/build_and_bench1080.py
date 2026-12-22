import sys, os, time
sys.path.insert(0, os.path.abspath("src"))
import bpy
from build_scene import build_master_scene
from config import SHOTS, WORK_DIR
from render_shot import _setup_gpu

build_master_scene()

# Verify ALL 6 Step-7 polish fixes at FULL NATIVE 1920x1080 36spp + time each frame!
scene = bpy.context.scene
_setup_gpu(scene, samples=36, rx=1920, ry=1080, mblur=False)
shot_map = {s[0]: s for s in SHOTS}
picks = [
    (2, 150, "p_02_arthur_warm"),
    (3, 216, "p_03_maya_smile"),
    (4, 252, "p_04_wide_start"),
    (5, 360, "p_05_headroom"),
    (6, 486, "p_06_clench_1080"),
    (7, 570, "p_07_face_1080"),
]
out_dir = os.path.join(WORK_DIR, "polish_1080")
os.makedirs(out_dir, exist_ok=True)
for sid, fr, label in picks:
    _, _, _, _, cname, _ = shot_map[sid]
    scene.camera = bpy.data.objects[cname]
    scene.frame_set(fr)
    scene.render.filepath = os.path.join(out_dir, f"{label}.png")
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"1080p BENCH {label}: {time.time() - t0:.2f}s")

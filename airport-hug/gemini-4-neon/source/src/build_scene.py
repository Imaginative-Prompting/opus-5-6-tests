"""Master scene builder:
Assembles Airport Arrivals Hall, Hero Props, Arthur & Maya sculpted rigs,
816-frame choreography, physical .pc2 hug contact & fabric-crease deformation baking,
cinematic lighting, and 9 animated cameras -> saves work/scene.blend!
"""
import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
from config import WORK_DIR, TOTAL_FRAMES, FPS
from environment import build_airport_environment
from props import build_flower_bouquet, build_rolling_suitcase
from character_mesh import build_character_meshes
from character_rig import build_armature
from animation import animate_all
from hug_deform import bake_hug_deformations
from lighting_lookdev import setup_world_and_lighting, setup_render_and_compositor
from cameras import build_and_animate_cameras


def build_master_scene():
    t0 = time.time()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = TOTAL_FRAMES
    scene.render.fps = FPS
    scene.frame_set(1)

    print("[1/7] Building Airport Arrivals Hall...")
    build_airport_environment(scene)

    print("[2/7] Building Hero Storytelling Props...")
    pcol = bpy.data.collections.new("Props")
    scene.collection.children.link(pcol)
    bouquet = build_flower_bouquet(pcol)
    suitcase = build_rolling_suitcase(pcol)

    print("[3/7] Building & Rigging Arthur and Maya...")
    col_a = bpy.data.collections.new("Arthur")
    scene.collection.children.link(col_a)
    parts_a = build_character_meshes("arthur", col_a)
    rig_a = build_armature(parts_a, col_a)

    col_m = bpy.data.collections.new("Maya")
    scene.collection.children.link(col_m)
    parts_m = build_character_meshes("maya", col_m)
    rig_m = build_armature(parts_m, col_m)

    print("[4/7] Choreographing 816-Frame Emotional Sequence...")
    animate_all(rig_a, parts_a, rig_m, parts_m, bouquet, suitcase)

    print("[5/7] Baking Physical Hug Contact, Cloth Creasing & Cheek-Scarf Squish (.pc2)...")
    bake_hug_deformations(scene, rig_a, parts_a, rig_m, parts_m)

    print("[6/7] Setting Up Studio Lighting, AgX & 9 Cinema Cameras...")
    setup_world_and_lighting(scene)
    setup_render_and_compositor(scene, samples=64, res_x=1920, res_y=1080, motion_blur=True)
    build_and_animate_cameras(scene, rig_a, rig_m)

    print("[7/7] Saving Master Blend File...")
    scene.frame_set(1)
    blend_path = os.path.join(WORK_DIR, "scene.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    print(f"Master scene built & saved to {blend_path} in {time.time() - t0:.1f}s!")


if __name__ == "__main__":
    build_master_scene()

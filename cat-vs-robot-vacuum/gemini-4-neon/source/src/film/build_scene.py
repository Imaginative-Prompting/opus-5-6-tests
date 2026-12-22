"""Build and save `work/master_scene.blend` + optionally render 1 hero still per shot for rapid visual inspection."""
import os
import sys
import argparse

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

import bpy
from src.common.blender_utils import WORK_DIR, LOOKDEV_DIR, configure_cycles_metal
from src.film.choreography import build_and_choreograph_film
from src.film.storyboard import SHOTS


def main():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []

    p = argparse.ArgumentParser()
    p.add_argument("--fur", type=int, default=65000)
    p.add_argument("--stills", action="store_true", help="Render 1 hero keyframe per shot into work/lookdev/shots/")
    p.add_argument("--verify-frames", type=str, default="", help="Optional comma-separated frames to spot-check in EEVEE 1080p")
    p.add_argument("--only", type=str, default="", help="Optional comma-separated shot IDs to render stills for")
    p.add_argument("--still-samples", type=int, default=20)
    args = p.parse_args(argv)

    os.makedirs(WORK_DIR, exist_ok=True)
    blend_path = os.path.join(WORK_DIR, "master_scene.blend")

    build_and_choreograph_film(fur_count=args.fur)
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    print(f"Saved master scene -> {blend_path}")

    if args.verify_frames:
        from src.film.render_shots import _patch_scene_fixes, _setup_cinema_compositor
        _patch_scene_fixes()
        scene = bpy.context.scene
        scene.render.engine = 'BLENDER_EEVEE'
        scene.eevee.taa_render_samples = 24
        if hasattr(scene.eevee, "use_raytracing"):
            scene.eevee.use_raytracing = True
        scene.render.resolution_x = 1920
        scene.render.resolution_y = 1080
        scene.render.resolution_percentage = 100
        scene.render.image_settings.file_format = 'PNG'
        scene.view_settings.view_transform = 'AgX'
        try:
            scene.view_settings.look = 'AgX - Punchy'
        except Exception:
            pass
        scene.view_settings.exposure = 0.16
        for cname in ("Milo_Cornea_L", "Milo_Cornea_R"):
            co = bpy.data.objects.get(cname)
            if co:
                co.hide_render = True
        iris_m = bpy.data.materials.get("Milo_EyeIris_Mat")
        if iris_m and iris_m.node_tree:
            bsdf = next((n for n in iris_m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
            if bsdf:
                bsdf.inputs['Roughness'].default_value = 0.03
                bsdf.inputs['Coat Weight'].default_value = 1.0
                bsdf.inputs['Coat Roughness'].default_value = 0.01
        _setup_cinema_compositor(scene)
        vdir = os.path.join(LOOKDEV_DIR, "v3_check")
        os.makedirs(vdir, exist_ok=True)
        for fs in [x.strip() for x in args.verify_frames.split(",") if x.strip()]:
            f = int(fs)
            scene.frame_set(f)
            scene.render.filepath = os.path.join(vdir, f"f_{f:04d}.png")
            bpy.ops.render.render(write_still=True)
            print(f"Verified v3 frame {f}")

    if args.stills:
        stills_dir = os.path.join(LOOKDEV_DIR, "shots")
        os.makedirs(stills_dir, exist_ok=True)
        configure_cycles_metal(width=960, height=540, samples=args.still_samples, motion_blur=False)
        only_set = set(s.strip() for s in args.only.split(",") if s.strip()) if args.only else None

        # Pick dramatic signature beat frame inside each shot!
        hero_frames = {
            "S01": 58,
            "S02": 134,
            "S03": 206,
            "S04": 266,
            "S05": 388,
            "S06": 430,
            "S07": 520,
            "S08": 635,
            "S09": 762,
            "S10": 850,
            "S11": 982,
            "S12": 1068,
            "S13": 1158,
            "S14A": 1240,
            "S14B": 1278,
            "S15": 1304,
            "S16": 1425,
            "S17": 1522,
            "S18": 1566,
        }
        for s in SHOTS:
            sid = s["id"]
            if only_set and sid not in only_set:
                continue
            f = hero_frames.get(sid, (s["f_start"] + s["f_end"]) // 2)
            bpy.context.scene.frame_set(f)
            bpy.context.view_layer.update()
            out_png = os.path.join(stills_dir, f"{sid}_f{f:04d}.png")
            bpy.context.scene.render.filepath = out_png
            bpy.ops.render.render(write_still=True)
            print(f"Shot still rendered: {sid} @ f={f}")


if __name__ == "__main__":
    main()

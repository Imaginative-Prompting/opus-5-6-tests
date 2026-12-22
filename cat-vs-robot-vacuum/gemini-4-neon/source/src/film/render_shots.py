"""Render specified shots or frame ranges from `work/master_scene.blend` on Apple Metal GPU (EEVEE or Cycles)."""
import os
import sys
import time
import argparse

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

import bpy
from src.common.blender_utils import WORK_DIR, configure_cycles_metal
from src.film.storyboard import SHOTS, get_shot_by_id


def _patch_scene_fixes():
    """Ensure Milo_Body uses Milo_Skin_Mat on slot 0 (with SkinTabby vertex colors) cleanly."""
    milo_body = bpy.data.objects.get("Milo_Body")
    skin_mat = bpy.data.materials.get("Milo_Skin_Mat")
    if milo_body and skin_mat:
        milo_body.data.materials.clear()
        milo_body.data.materials.append(skin_mat)
        if 'SkinTabby' in milo_body.data.color_attributes:
            nt = skin_mat.node_tree
            bsdf = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
            if bsdf and not bsdf.inputs['Base Color'].is_linked:
                vc = nt.nodes.new('ShaderNodeAttribute')
                vc.attribute_name = 'SkinTabby'
                nt.links.new(vc.outputs['Color'], bsdf.inputs['Base Color'])


def _setup_cinema_compositor(scene):
    """Add subtle Blender 5.2 FOG_GLOW lens halation on crimson LEDs and doorway sunbeams."""
    try:
        nt = None
        if hasattr(scene, "compositing_node_group"):
            ng = bpy.data.node_groups.get("Film_Cinema_Comp")
            if ng is None:
                ng = bpy.data.node_groups.new("Film_Cinema_Comp", 'CompositorNodeTree')
            scene.compositing_node_group = ng
            nt = ng
            if hasattr(scene.render, "use_compositing"):
                scene.render.use_compositing = True
        elif hasattr(scene, "use_nodes"):
            scene.use_nodes = True
            nt = scene.node_tree
        if nt is None:
            return
        nt.nodes.clear()
        rl = nt.nodes.new('CompositorNodeRLayers')
        gl = nt.nodes.new('CompositorNodeGlare')
        if 'Type' in gl.inputs:
            gl.inputs['Type'].default_value = 'FOG_GLOW'
        if 'Quality' in gl.inputs:
            gl.inputs['Quality'].default_value = 'HIGH'
        if 'Threshold' in gl.inputs:
            gl.inputs['Threshold'].default_value = 1.9
        if 'Strength' in gl.inputs:
            gl.inputs['Strength'].default_value = 0.25
        if 'Size' in gl.inputs:
            gl.inputs['Size'].default_value = 0.65
        out_n = None
        for otype in ('CompositorNodeComposite', 'NodeGroupOutput'):
            try:
                out_n = nt.nodes.new(otype)
                break
            except Exception:
                pass
        if out_n is None:
            return
        if out_n.type == 'GROUP_OUTPUT' and hasattr(nt, "interface"):
            if not any(s.in_out == 'OUTPUT' for s in nt.interface.items_tree):
                nt.interface.new_socket("Image", in_out='OUTPUT', socket_type='NodeSocketColor')
        nt.links.new(rl.outputs['Image'], gl.inputs['Image'])
        nt.links.new(gl.outputs['Image'], out_n.inputs[0])
    except Exception as ex:
        print(f"Note: cinema compositor skipped ({ex})")


def main():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []

    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["eevee", "eevee_final", "preview", "final"], default="final")
    p.add_argument("--shots", type=str, default="", help="Comma-separated shot IDs e.g. S01,S02")
    p.add_argument("--frames", type=str, default="", help="Optional explicit comma-separated frame numbers")
    p.add_argument("--start", type=int, default=0)
    p.add_argument("--end", type=int, default=0)
    p.add_argument("--step", type=int, default=0)
    p.add_argument("--samples", type=int, default=0)
    p.add_argument("--res", type=str, default="", help="Optional WxH override e.g. 1920x1080")
    p.add_argument("--out", type=str, default="", help="Optional output directory override")
    p.add_argument("--resume", action="store_true")
    args = p.parse_args(argv)

    _patch_scene_fixes()
    scene = bpy.context.scene

    if args.mode in ("eevee", "eevee_final"):
        is_fin = (args.mode == "eevee_final")
        width, height = (1920, 1080) if is_fin else (1280, 720)
        samples = args.samples if args.samples > 0 else (24 if is_fin else 16)
        step = args.step if args.step > 0 else (1 if is_fin else 2)
        out_dir = args.out if args.out else os.path.join(WORK_DIR, "frames_final" if is_fin else "frames_eevee")
        if args.res:
            width, height = map(int, args.res.lower().split("x"))
        scene.render.engine = 'BLENDER_EEVEE'
        scene.eevee.taa_render_samples = samples
        if hasattr(scene.eevee, "use_raytracing"):
            scene.eevee.use_raytracing = True
        if hasattr(scene.eevee, "use_shadow_jitter_viewport"):
            scene.eevee.use_shadow_jitter_viewport = True
        if hasattr(scene.eevee, "shadow_resolution_scale"):
            scene.eevee.shadow_resolution_scale = 1.0
        scene.render.resolution_x = width
        scene.render.resolution_y = height
        scene.render.resolution_percentage = 100
        scene.render.fps = 24
        scene.render.image_settings.file_format = 'PNG'
        scene.render.image_settings.compression = 15
        scene.render.use_motion_blur = False
        scene.view_settings.view_transform = 'AgX'
        try:
            scene.view_settings.look = 'AgX - Punchy'
        except Exception:
            pass
        scene.view_settings.exposure = 0.16
        # Hide refractive cornea shell in EEVEE so glossy emerald-gold irises + slits render crisply!
        for cname in ("Milo_Cornea_L", "Milo_Cornea_R"):
            co = bpy.data.objects.get(cname)
            if co:
                co.hide_render = True
        # Boost EEVEE eye iris coat & gloss so catchlights sparkle in EEVEE too!
        iris_m = bpy.data.materials.get("Milo_EyeIris_Mat")
        if iris_m and iris_m.node_tree:
            bsdf = next((n for n in iris_m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
            if bsdf:
                bsdf.inputs['Roughness'].default_value = 0.03
                bsdf.inputs['Coat Weight'].default_value = 1.0
                bsdf.inputs['Coat Roughness'].default_value = 0.01
        if is_fin:
            pass  # Verified crisp native AgX Punchy output without extra compositor blur
    elif args.mode == "preview":
        width, height = 960, 540
        samples = args.samples if args.samples > 0 else 12
        step = args.step if args.step > 0 else 2
        out_dir = args.out if args.out else os.path.join(WORK_DIR, "frames_preview")
        if args.res:
            width, height = map(int, args.res.lower().split("x"))
        configure_cycles_metal(
            width=width, height=height, samples=samples,
            adaptive_threshold=0.045, motion_blur=False, fps=24
        )
        scene.render.use_persistent_data = False
        if hasattr(scene.cycles, "use_metalrt"):
            scene.cycles.use_metalrt = True
        for cname in ("Milo_Cornea_L", "Milo_Cornea_R"):
            co = bpy.data.objects.get(cname)
            if co:
                co.hide_render = False
    else:
        width, height = 1920, 1080
        samples = args.samples if args.samples > 0 else 28
        step = args.step if args.step > 0 else 1
        out_dir = args.out if args.out else os.path.join(WORK_DIR, "frames_final")
        if args.res:
            width, height = map(int, args.res.lower().split("x"))
        configure_cycles_metal(
            width=width, height=height, samples=samples,
            adaptive_threshold=0.032, motion_blur=False, fps=24
        )
        scene.render.use_persistent_data = False
        if hasattr(scene.cycles, "use_metalrt"):
            scene.cycles.use_metalrt = True
        for cname in ("Milo_Cornea_L", "Milo_Cornea_R"):
            co = bpy.data.objects.get(cname)
            if co:
                co.hide_render = False

    os.makedirs(out_dir, exist_ok=True)

    # Collect frames to render
    frames = []
    if args.frames:
        frames = [int(x.strip()) for x in args.frames.split(",") if x.strip()]
    elif args.shots:
        for sid in [s.strip() for s in args.shots.split(",") if s.strip()]:
            sh = get_shot_by_id(sid)
            frames.extend(range(sh["f_start"], sh["f_end"] + 1, step))
    elif args.start > 0 and args.end >= args.start:
        frames.extend(range(args.start, args.end + 1, step))
    else:
        for sh in SHOTS:
            frames.extend(range(sh["f_start"], sh["f_end"] + 1, step))

    t0 = time.time()
    rendered = 0
    for idx, f in enumerate(frames):
        fpath = os.path.join(out_dir, f"f_{f:04d}.png")
        if args.resume and os.path.exists(fpath) and os.path.getsize(fpath) > 4000:
            continue
        scene.frame_set(f)
        scene.render.filepath = fpath
        bpy.ops.render.render(write_still=True)
        rendered += 1
        if rendered % 20 == 0 or idx == len(frames) - 1:
            el = time.time() - t0
            print(f"[{args.mode}] {rendered}/{len(frames)} (f={f:04d}) | {el:.1f}s ({el/max(1,rendered):.2f}s/f)", flush=True)

    print(f"Done rendering {rendered} frames to {out_dir} in {time.time()-t0:.1f}s!")


if __name__ == "__main__":
    main()

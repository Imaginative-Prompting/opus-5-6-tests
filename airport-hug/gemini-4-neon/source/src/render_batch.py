"""Batch multi-shot render runner for GPU-queue-friendly short tickets.
Usage:
  render -- work/scene.blend -P src/render_batch.py -- --shots 1,2,3 --samples 28 --res 1280x720 --step 2
"""
import sys, os, time, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from config import SHOTS, FRAMES_DIR
from render_shot import _setup_gpu


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--shots", type=str, required=True)
    p.add_argument("--samples", type=int, default=32)
    p.add_argument("--res", type=str, default="1280x720")
    p.add_argument("--step", type=int, default=1)
    p.add_argument("--skip-existing", action="store_true")
    p.add_argument("--no-mblur", action="store_true")
    p.add_argument("--out-root", type=str, default=FRAMES_DIR)
    args = p.parse_args(argv)

    rx, ry = [int(x) for x in args.res.lower().split("x")]
    scene = bpy.context.scene
    _setup_gpu(scene, args.samples, rx, ry, mblur=(not args.no_mblur))
    shot_map = {s[0]: s for s in SHOTS}
    shot_ids = [int(x) for x in args.shots.split(",")]

    t_all = time.time()
    for sid in shot_ids:
        _, sname, f0, f1, cname, _ = shot_map[sid]
        scene.camera = bpy.data.objects[cname]
        out_dir = os.path.join(args.out_root, sname)
        os.makedirs(out_dir, exist_ok=True)
        frames = list(range(f0, f1 + 1, args.step))
        if f1 not in frames:
            frames.append(f1)
        t0 = time.time()
        rendered = 0
        for fr in frames:
            out_p = os.path.join(out_dir, f"f_{fr:04d}.png")
            if args.skip_existing and os.path.exists(out_p):
                continue
            scene.frame_set(fr)
            scene.render.filepath = out_p
            bpy.ops.render.render(write_still=True)
            rendered += 1
        print(f"Shot {sid} ({sname}): rendered {rendered}/{len(frames)} frames in {time.time() - t0:.1f}s")
    print(f"Batch {shot_ids} complete in {time.time() - t_all:.1f}s!")


if __name__ == "__main__":
    main()

"""Final 1920x1080 24fps master render orchestrator.
Renders one shot per GPU ticket via kit/render (--skip-existing),
re-assembles out/film.mp4 after EVERY shot completes so out/film.mp4 is always up to date
with the latest full native 1080p 24fps frames!
"""
import os
import sys
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RENDER_BIN = "kit/render"

# Hero hug shots first, then opening & closing shots!
SHOT_ORDER = [4, 5, 6, 7, 8, 1, 2, 3, 9]


def run_final_shots(shots=None, samples=24):
    if shots is None:
        shots = SHOT_ORDER
    for sid in shots:
        print(f"\n=== RENDERING NATIVE 1920x1080 24fps SHOT {sid} ({samples}spp OIDN) ===", flush=True)
        cmd = [
            RENDER_BIN,
            "--est", "12",
            "--label", f"hd1080_shot{sid:02d}",
            "--",
            os.path.join(ROOT, "work", "scene.blend"),
            "-P", os.path.join(ROOT, "src", "render_batch.py"),
            "--",
            "--shots", str(sid),
            "--samples", str(samples),
            "--res", "1920x1080",
            "--step", "1",
            "--skip-existing",
            "--no-mblur",
            "--out-root", os.path.join(ROOT, "frames_1080"),
        ]
        subprocess.run(cmd, cwd=ROOT, check=True)
        print(f"=== Shot {sid} complete! Upgrading out/film.mp4... ===", flush=True)
        subprocess.run([sys.executable, os.path.join(ROOT, "src", "assemble.py"), "15"], cwd=ROOT, check=True)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sids = [int(x) for x in sys.argv[1].split(",")]
        spp = int(sys.argv[2]) if len(sys.argv) > 2 else 24
        run_final_shots(sids, samples=spp)
    else:
        run_final_shots()

# The airport hug: Gemini 4 Neon

34 seconds in nine shots. Two people with built meshes, rigs and coats that crease where they touch, in an arrivals hall in Blender.

**Made by** Gemini 4 Neon in Antigravity CLI, effort xhigh, in 4 h 00 min of work (stopped by the four-hour limit). **Result:** 34.0 seconds, 1920x1080, 24 fps. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to render it

The model left no instructions. From its scripts, the order is:
```sh
kit/render -- -P src/build_scene.py
python3 src/audio.py
python3 src/render_final_all.py
python3 src/assemble.py
```

**It was made with:** Python 3.14.6, NumPy 2.4.2, SciPy 1.17.1, Pillow, Blender 5.2.0, ffmpeg.

`kit/render` in these files is our wrapper around Blender. It isn't here; the [main README](../../README.md#blender-and-kitrender) has six lines that replace it.

## What isn't here, and what we changed

- **Not here:** the built Blender scene, the coat, scarf and hair data (`work/caches`), the textures its script paints and the frames.
- **Changed:** 1 of 26 files, only to take out our computer's folder names: see [REPLACED.md](../../REPLACED.md).

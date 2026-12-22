# Cat vs robot vacuum: Opus 5.6

*Dust-Up*, 119.9 seconds in 46 shots. A cat pats the button of the new robot vacuum, and the vacuum takes it personally. The cat's skin, fur and gait, the flat and everything that breaks are made in code; Blender renders it.

**Made by** Opus 5.6 in Claude Code, effort max, in 4 h 00 min of work (stopped by the four-hour limit). **Result:** 119.9 seconds, 1920x1080, 24 fps. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to render it

The order is in the model's own [`source/NOTES.md`](source/NOTES.md), under "How to rebuild". For the falling things run `npm install` in `source/phys` first.

**It was made with:** Python 3.14.6, NumPy 2.4.2, SciPy 1.17.1, Numba 0.64.0, scikit-image 0.26.0, trimesh 5.2.5, Shapely 2.2.0, networkx 3.7, OpenCV, Pillow, Node 24 with Rapier, Blender 5.2.0, ffmpeg.

`kit/render` in these files is our wrapper around Blender. It isn't here; the [main README](../../README.md#blender-and-kitrender) has six lines that replace it.

## What isn't here, and what we changed

- **Not here:** the baked cat, the exported shots and the physics results (`data/`), the frames, the logs and the Python packages it installed beside itself.
- **Changed:** 7 of 91 files, only to take out our computer's folder names: see [REPLACED.md](../../REPLACED.md).

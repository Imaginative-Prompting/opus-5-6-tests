# The car becomes a robot: Opus 5.6

21.6 seconds, one continuous shot on a cable-stayed bridge after rain. The car slides backwards while it unfolds into a robot of about seven metres. Every panel of the car has a place on the robot.

**Made by** Opus 5.6 in Claude Code, effort max, in 4 h 00 min of work (stopped by the four-hour limit). **Result:** 21.6 seconds, 1920x1080, 24 fps. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to render it

The order is in the model's own [`source/NOTES.md`](source/NOTES.md), under "Pipeline to rebuild after edits" and "FINAL DELIVERY". It expects a Python environment in `work/venv`.

**It was made with:** Python 3.14.6, NumPy 2.4.2, SciPy 1.17.1, Numba 0.64.0, Shapely 2.2.0, OpenEXR 3.5.5, scikit-image 0.26.0, OpenCV, Pillow, SoundFile, Blender 5.2.0, ffmpeg.

`kit/render` in these files is our wrapper around Blender. It isn't here; the [main README](../../README.md#blender-and-kitrender) has six lines that replace it.

The video says 3,229 lines of code: those are the non-empty lines in `source/src/`.

## What isn't here, and what we changed

- **Not here:** the geometry, sky, smoke and animation data the scripts write into `work/`, the frames, and the model's own frozen copies of its source.
- **Changed:** 5 of 70 files, only to take out our computer's folder names: see [REPLACED.md](../../REPLACED.md).

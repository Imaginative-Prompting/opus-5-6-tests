# The airport hug: Opus 5.6

*Arrivals*, 91.8 seconds. An old father waits with the drawing his daughter made when she was the one waiting for him. The people are sculpted, dressed and moved by the model's own code (its own cloth simulation included), and Blender renders them.

**Made by** Opus 5.6 in Claude Code, effort max, in 4 h 00 min of work (stopped by the four-hour limit). **Result:** 91.8 seconds, 1920x1080, 24 fps. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to render it

The order is in the model's own [`source/NOTES.md`](source/NOTES.md), under "How the film is made". `python3 src/film.py` renders every missing frame and puts the film together.

**It was made with:** Python 3.14.6, NumPy 2.4.2, SciPy 1.17.1, PyTorch 2.10.0, Numba 0.64.0, PyMeshLab 2025.7, OpenCV, Pillow, SoundFile, Blender 5.2.0, ffmpeg.

`kit/render` in these files is our wrapper around Blender. It isn't here; the [main README](../../README.md#blender-and-kitrender) has six lines that replace it.

## What isn't here, and what we changed

- **Not here:** the baked people and clothes (`work/bake`, `work/sim`), the frames, and older copies of single files (`work/*_prev*.py`).
- **Changed:** 4 of 115 files, only to take out our computer's folder names: see [REPLACED.md](../../REPLACED.md).

# Will Smith eating spaghetti: Opus 5.6

*Last Table*, 39.9 seconds. A rainy night in a small trattoria after closing: he winds, lifts, bites, slurps, chews with his eyes shut, finds the spot on his sweater and decides it was worth it. The head is sculpted in code from measurements of the photos, the pasta is a simulation in C++, the sweater a cloth simulation, and Blender renders it.

**Made by** Opus 5.6 in Claude Code, effort max, in 4 h 00 min of work (stopped by the four-hour limit). **Result:** 39.9 seconds, 1920x1080, 24 fps. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to render it

The order is in the model's own [`source/NOTES.md`](source/NOTES.md), under "How to rebuild": head, pasta, sweater, then `python3 src/start.py` renders and assembles the film.

**It was made with:** Python 3.14.6, NumPy 2.4.2, SciPy 1.17.1, Numba 0.64.0, OpenCV, Pillow, SoundFile, a C++ compiler, Blender 5.2.0, ffmpeg.

`kit/render` in these files is our wrapper around Blender. It isn't here; the [main README](../../README.md#blender-and-kitrender) has six lines that replace it.

## What isn't here, and what we changed

- **Not here:** the reference photos (`src/look.py`, `src/zoom.py` and `tests/zoom.py` open them; the measurements themselves are in `src/labels.py`), the head, hair, cloth and pasta data the scripts write into `work/`, the frames and the model's backup copies of its own files.
- **Changed:** 12 of 74 files, only to take out our computer's folder names: see [REPLACED.md](../../REPLACED.md).

# The car becomes a robot: GPT-6.3 Astra

*Redline*, 11 seconds, one continuous shot. Python builds the car, the robot and the street, Blender renders them, and Python adds water, sparks and the finish.

**Made by** GPT-6.3 Astra in Codex CLI, effort max, in 38 min of work (it stopped by itself). **Result:** 11.0 seconds, 1920x1080, 24 fps. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to render it

```sh
./makefilm
```
More in the model's own [`source/README.md`](source/README.md).

**It was made with:** Python 3.14.6, NumPy 2.4.2, SciPy 1.17.1, OpenCV 5.0.0, Numba 0.64.0, OpenEXR 3.5.5, Blender 5.2.0, ffmpeg, zsh.

`kit/render` in these files is our wrapper around Blender. It isn't here; the [main README](../../README.md#blender-and-kitrender) has six lines that replace it.

## What isn't here, and what we changed

- **Not here:** the frames, the logs, the OpenEXR package it installed beside itself and an older copy of the source (`render/pass1`).
- **Changed:** 1 of 28 files, only to take out our computer's folder names: see [REPLACED.md](../../REPLACED.md).

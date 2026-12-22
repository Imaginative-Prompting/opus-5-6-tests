# Will Smith eating spaghetti: GPT-6.3 Astra

*The Last Strand*, 13.5 seconds in four shots. No 3D program: the portrait is drawn in Python with Skia, and a small renderer of its own in C++ (`cucina.cpp`) makes the food and the fork.

**Made by** GPT-6.3 Astra in Codex CLI, effort max, in 31 min of work (it stopped by itself). **Result:** 13.5 seconds, 1920x1080, 24 fps. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to render it

```sh
sh make-film.sh
```
`build.sh` names the macOS 26 SDK; change that line for another system. More in the model's own [`source/README.md`](source/README.md).

**It was made with:** Python 3.14.6, NumPy 2.4.2, SciPy 1.17.1, skia-python 144.1, OpenCV, SoundFile, clang++, ffmpeg.

## What isn't here, and what we changed

- **Not here:** the frames, the compiled library, the Python packages it installed beside itself and two older copies of the whole source (`tests/v1`, `tests/v2`).
- **Changed:** nothing. Every file is as the model left it.

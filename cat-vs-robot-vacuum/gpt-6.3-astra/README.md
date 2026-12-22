# Cat vs robot vacuum: GPT-6.3 Astra

64.4 seconds in 35 shots, drawn as an animated film in Python with Cairo, with a small finishing filter in C++.

**Made by** GPT-6.3 Astra in Codex CLI, effort max, in 42 min of work (it stopped by itself). **Result:** 64.4 seconds, 1920x1080, 24 fps. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to render it

```sh
zsh deliver.sh
```
`deliver.sh` names the macOS 26 SDK; change that line for another system. For one still, run its `clang++` line first, then `mkdir -p test && python3 render.py single 11.16`. More in the model's own [`source/README.md`](source/README.md).

**It was made with:** Python 3.14.6, NumPy 2.4.2, SciPy 1.17.1, cairocffi 1.7.1, OpenCV, SoundFile, clang++, ffmpeg.

## What isn't here, and what we changed

- **Not here:** the frames, the sound file, the compiled library and an older copy of the source (`test/previous`).
- **Changed:** nothing. Every file is as the model left it.

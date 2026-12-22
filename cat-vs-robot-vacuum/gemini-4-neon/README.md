# Cat vs robot vacuum: Gemini 4 Neon

66 seconds. A furry cat and a robot vacuum in a flat, built and animated in Blender by script.

**Made by** Gemini 4 Neon in Antigravity CLI, effort xhigh, in 3 h 52 min of work (it stopped by itself). **Result:** 66.0 seconds, 1920x1080, 24 fps. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to render it

The model left no instructions. From its scripts, the order is:
```sh
kit/render -- -P src/film/build_scene.py
python3 src/audio/soundtrack.py
kit/render -- work/master_scene.blend -P src/film/render_shots.py -- --mode final
python3 src/assemble.py
```

**It was made with:** Python 3.14.6, NumPy 2.4.2, SciPy 1.17.1, Pillow, SoundFile, Blender 5.2.0, ffmpeg.

`kit/render` in these files is our wrapper around Blender. It isn't here; the [main README](../../README.md#blender-and-kitrender) has six lines that replace it.

## What isn't here, and what we changed

- **Not here:** the built Blender scene, the sound file and the frames.
- **Changed:** nothing. Every file is as the model left it.

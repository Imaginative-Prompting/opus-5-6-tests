# Will Smith eating spaghetti: Gemini 4 Neon

24 seconds in a candlelit trattoria, with five cameras. One script simulates the strands, another builds the whole scene in Blender.

**Made by** Gemini 4 Neon in Antigravity CLI, effort xhigh, in 4 h 00 min of work (stopped by the four-hour limit). **Result:** 24.0 seconds, 1920x1080, 24 fps. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to render it

The model left no instructions. From its scripts, the order is:
```sh
python3 src/spaghetti_physics.py
python3 src/synthesize_audio.py
kit/render -- -P src/build_film.py -- --save scene/will_spaghetti_master.blend
kit/render -- scene/will_spaghetti_master.blend -P src/render_shot.py -- --start 1 --end 576 --out frames
python3 src/assemble_film.py --frames frames
```

**It was made with:** Python 3.14.6, NumPy 2.4.2, SciPy 1.17.1, Blender 5.2.0, ffmpeg.

`kit/render` in these files is our wrapper around Blender. It isn't here; the [main README](../../README.md#blender-and-kitrender) has six lines that replace it.

## What isn't here, and what we changed

- **Not here:** the built Blender scene, the strand simulation's data and the frames.
- **Changed:** nothing. Every file is as the model left it.

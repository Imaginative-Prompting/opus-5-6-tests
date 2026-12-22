# The car becomes a robot: Gemini 4 Neon

16 seconds, one continuous shot on a wet city street at dusk. Everything is built and animated in Blender by script.

**Made by** Gemini 4 Neon in Antigravity CLI, effort xhigh, in 1 h 59 min of work (it stopped by itself). **Result:** 16.0 seconds, 1920x1080, 24 fps. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to render it

The model left no instructions. From its scripts, the order is:
```sh
kit/render -- -P src/build_scene.py -- --save scene.blend
python3 src/sound.py
kit/render -- scene.blend -P scripts/render_chunk.py -- --start 1 --end 384 --out_dir frames_hd
python3 scripts/post_grade.py frames_hd frames_graded
scripts/encode_film.sh frames_graded out/film.mp4
```

**It was made with:** Python 3.14.6, NumPy 2.4.2, SciPy 1.17.1, Pillow, Blender 5.2.0, ffmpeg.

`kit/render` in these files is our wrapper around Blender. It isn't here; the [main README](../../README.md#blender-and-kitrender) has six lines that replace it.

## What isn't here, and what we changed

- **Not here:** the built Blender scene, the sound file and the frames.
- **Changed:** nothing. Every file is as the model left it.

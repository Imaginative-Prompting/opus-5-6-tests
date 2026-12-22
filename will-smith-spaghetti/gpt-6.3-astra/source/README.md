# The Last Strand

The finished film is in `out/film.mp4`. It runs 13.5 seconds at 24 fps with stereo sound.

## Rebuild

From this folder on the production Mac, run `sh make-film.sh`. It compiles the food renderer, synthesizes the audio, renders the four shots and encodes and checks the MP4. The render uses the local Python 3 environment with NumPy, SciPy, OpenCV and SoundFile, plus skia-python 144.1 in `.packages`, clang++ with the macOS 26 SDK and FFmpeg with libx264. Set `WORKERS` to adjust the number of parallel frame renders. The default is nine.

## Picture

- `portrait.py` draws the portrait. The supplied photographs were visual references for the head proportions, expression shapes, hairline, beard and earrings. Rendering never reads the photographs.
- `acting.py` sets the timing of the gaze, brows, eyelids, shoulders, lips and jaw. It passes the moving mouth position to the cutlery and pasta renderer.
- `cucina.cpp` generates and lights the food and cutlery. It rasterizes tube meshes, sweeps and other parametric surfaces with a depth buffer. `pasta.py` places these layers and draws the plate, steam and sauce drops.
- `wardrobe.py`, `terrace.py` and `paint.py` supply the hand, clothes, set, lighting and drawing primitives.
- `film.py` composites each frame. `master.py` adds spatial and temporal samples. `export.py` handles glow, grain, vignetting and encoding. `finish.sh` writes the display metadata and checks the streams.

## Sound and review

`score.py` builds the instruments, ambience and eating sounds from oscillators, filtered noise, envelopes and synthesized room reflections. `mixcheck.py` reports spectrum and levels. `screen.py` runs two timed, full-size headless decode passes and writes diagnostic frames in `tests/frames`. For a frame strip use `python3 screen.py '129,159,5,380,1,(362,341,1374,1024)'`. The arguments give the first frame, exclusive stop, columns, thumbnail width, stride and optional crop. These checks do not play audio or open a window.

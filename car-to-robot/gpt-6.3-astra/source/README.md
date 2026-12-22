# Redline

The finished shot is in `out/film.mp4`. The film runs 264 frames at 24 fps, with a 48 kHz stereo mix. The frame range begins at zero.

## Rebuilding

From the project root on this machine, use `./makefilm`. It runs Python 3 and the supplied headless Blender wrapper, then compresses the final frames with FFmpeg. This render used Python 3.14, Blender 5.2, NumPy 2.4.2, SciPy 1.17.1, OpenCV 5.0.0, Numba 0.64.0 and OpenEXR 3.5.5. The OpenEXR Python bindings are installed locally in `render/libs`.

The render step resumes from any existing EXRs in `master`. For a clean rerender after a modeling change, move the old `master` directory aside first. Run `./assemble master release` for a fresh composite and encode using the existing 3D renders. The encode is validated before it replaces the previous movie.

## Source guide

* `src/terrain.py` and `src/weather.py` generate the asphalt maps, sky and cloud light.
* `src/studio.py` provides the mesh construction and material routines. It loads `car.py`, `titan.py`, `precision.py`, `enamel.py`, `world.py` and `backlot.py`.
* `src/choreography.py` evaluates the vehicle, panel, limb and camera motion. `src/run.py` bakes the poses into Blender animation channels and writes multilayer EXRs with camera and joint coordinates in JSON.
* `src/effects.py` and `src/splat.py` generate the airborne water, haze, sparks and pavement ripples. `src/print.py` applies the optical effects and color grade.
* `src/foley.py` synthesizes the engine, hydraulic actuation, contacts, environmental sounds, musical voices and stereo reflections. It writes a WAV file without using an audio device.
* `src/screening.py` runs silent, headless checks of the compressed shot at its native resolution. `src/review.py` makes a frame gallery and measures image motion.

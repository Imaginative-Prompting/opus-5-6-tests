# Film

The finished 64.375 second short is in `out/film.mp4`. It contains 1,545 progressive frames at 24 fps and a 48 kHz stereo soundtrack.

## Rebuilding

Run `zsh deliver.sh` from this directory on the supplied Mac. It builds the color pass, writes a new mix, renders the frames and replaces the film after the encode succeeds. The build uses the local Clang toolchain, FFmpeg, Python 3, cairocffi, NumPy, OpenCV, SciPy and SoundFile.

## Source guide

| File | Contents |
| --- | --- |
| movie.py | The 35 shots in screening order, choreography, camera, debris and effects |
| cat.py | Character drawing, pose interpolation, paws, ears, gaze, tail and gait cycles |
| machine.py | Vacuum body, rotating sensor housing, leg mechanisms and claws |
| house.py | Apartment, furniture, artwork, floor and props |
| ink.py | Paths, splines, coordinate transforms, gradients and image operations |
| finish.cpp | Bloom, color response, grain and lens effects |
| music.py | Synthesized music, Foley, vocalizations, room sound and final mix |
| render.py | Timeline, frame generation, supersampling and contact sheets |
| encode.sh | H.264 and AAC packaging |
| verify.sh, review.py, levels.py | Silent technical checks, shot sequences and audio analysis |

`python3 render.py` prints the time and frame index of every cut. `python3 render.py single 11.16` draws frame 16 of shot 11. `python3 render.py board 10 14` produces a four-shot contact sheet. Both commands write into `test`.

All shapes, motion, sounds and music originate in these sources. Rendering does not access the network or start a display or audio player.

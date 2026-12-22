# Arrivals

An animated short in eleven shots. A father is still looking for the girl in his photograph. Two gold stars help him recognize the woman coming through the doors.

## Rebuilding

From this folder on the original machine run `./build.sh`. It generates the sound and picture, then replaces `out/film.mp4` after a successful encode. The master runs 882 frames at 24 fps. The stereo mix runs 1,764,000 sample frames at 48 kHz.

The scripts use Python 3 with NumPy, SciPy, SoundFile, cairocffi and OpenCV, the system fonts Helvetica Neue, Avenir Next and Menlo, and FFmpeg with libx264 and AAC. They require no external media. `JOBS` sets the number of frame workers.

To render one still at 20.9 seconds or a short range by frame number, use

```sh
mkdir -p test
python3 film.py test 1920 20.9
python3 film.py test 1920 486:510
```

## Source guide

* `draw.py` contains the path, lighting, compositing, timing and camera helpers.
* `faces.py`, `clothes.py` and `embrace.py` draw and animate the characters. The side view uses the time of contact as its origin.
* `close.py` draws the two views across the shoulders. Grip strength controls the fingers and the folds they pull into the coat.
* `keepsake.py` draws the snapshot and the hands holding it.
* `terminal.py` draws the airport, aircraft, light and passing passengers.
* `film.py` directs the shots and handles lens effects, temporal sampling, grain and grading.
* `score.py` synthesizes the score, ambience, cloth, footsteps and breath. `rescore.sh` can replace just the soundtrack.
* `encode.sh` writes the delivery file. `review.py out/film.mp4` checks frame differences. `continuity.py` runs two silent passes at display cadence and makes contact sheets in `test`. `listen.py` reports audio band levels without playback.
* `studies/` holds development sketches and one-off edit scripts. The render uses the finished sources in the root directory.

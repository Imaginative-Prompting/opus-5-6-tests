# LAST TABLE
A film of Will Smith eating spaghetti: rainy night, a small invented trattoria after closing, one lamp, one plate. He winds, lifts, bites, slurps, chews with his eyes shut, finds the spot on his sweater, and decides it was worth it.

Everything here is made in code. The photos in `reference/` were measured and looked at; no pixel of them is in the film. Nothing was downloaded.

## How to rebuild
1. Head: `src/labels.py`, `solve3d.py`, `base_fit.py`, `sculpt.sh` (`head.py`, `sdf.py`) -> `python3 src/rigbuild.py 0.7` -> `python3 src/groom.py` -> `python3 src/wrinkles.py` -> `python3 src/smear.py`; teeth, tongue and eyes: `python3 src/mouthparts.py`, inner eye corners: `python3 src/caruncle.py`; hands: `python3 src/hand.py 0.95`, then `python3 src/handtone.py` (palm and knuckle colours); fork: `python3 src/forkmesh.py` (shape in `src/forkgeo.py`)
2. Pasta: build `src/pasta.cpp` to `work/sim/pasta2`, then `python3 src/pasta.py settle`, `resettle`, `run main`; `python3 src/post.py main` (holds creeping strands still, calms loose ends that whip too nervously, lays down the strand that still stands when the plate simulation ends, routes strands between the lips); after every change there delete `work/sauce/f*.npz` and run `src/sauce_all.sh` (sauce surfaces; single frames: `python3 src/sauce.py film 340 341`, then `python3 src/sauce_vel.py 340 341` for smooth motion-blur speeds)
3. Sweater: `python3 src/garment.py` (cloth simulation), `python3 src/garment_post.py`, `python3 src/folds.py` (drape and folds at armpits, elbows, cuffs), `python3 src/knituv.py`
4. Look at it fast: `python3 src/animatic.py 2` (clay, CPU, real shot cameras); `python3 tests/dry.py "chew:66"` runs the Blender code against stubs
5. Render: `python3 src/start.py` (runs `src/final.py` in the background, log in `work/final.log`; settings in `src/plan.json`; resumable, short tickets, coarse to fine; delete a frame in `work/frames/` and it is rendered again; frames named under `first` in the plan are done before anything else; `touch work/HOLD` pauses; `touch work/STOP` ends after the running ticket, without assembling). When no frame is missing it checks all frames (`src/verify.py`: unreadable or jumping out of line, those are done once more) and assembles the film itself. `passes` are pairs [frame step for quiet shots, frame step for the shots listed in `fast`]; `every`: N makes a progress film after every N tickets once pass `from` is reached, with the missing frames warped from their neighbours by `src/inbetween.py`
6. Sound: `python3 src/sound.py` (all synthesised) ; picture + sound: `python3 src/assemble.py` -> `out/film.mp4` (takes the denoiser's flicker out with `src/steady.py`, adds glow, vignette, fades, grain and the title)

- before the cloth simulation starts (T < -0.5) the sleeves follow the arms by simple skinning (`early` in `src/film.py`); `python3 tests/sleeve.py` measures that sleeve and cuff stay together

## Where things are
- `src/choreo.py` one story clock T (seconds) for fork, head, face, gaze, hands; `src/shots.py` the cut and the cameras
- `src/face.py` turns named controls (jaw, smile, seal, hold, blink ...) into the head mesh; `src/actor.py` skin, eyes, teeth, hair in Blender; `src/film.py` scene assembly, pasta, sauce, knit, steam, per-frame evaluation
- `src/setdress.py` room, table, lamp, lights; `src/window.py` rain on the glass; `src/insert.py` the macro of the stain
- units: millimetres, x to his left, y up, z towards the camera, origin between the eyes

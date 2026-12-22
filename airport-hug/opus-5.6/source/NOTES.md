# ARRIVALS: working notes (keep current; survives context loss)

## Story
An old father waits at airport arrivals with a child's crayon drawing: a small girl in a YELLOW coat
hugging a tall papa in a BLUE coat under an aeroplane, "WELCOME HOME PAPA". His daughter drew it decades ago,
when she was the one waiting for him. "PAPA" is now struck through in marker and he has written "NORA".
Crowd thins, hall goes cold and empty. Doors open. She is in a yellow coat, he is in a blue one.
She sees the sign, breaks, drops the case, runs. The hug. The paper falls: the drawing = the real pair behind it.

Light arc: cold pre-dawn blue + artificial light -> the sun comes up through the big window as she arrives -> gold.

## Look
Studio stylised-real CG: real proportions slightly simplified, real materials (wool, skin SSS, strand hair).
1920x1080, 24 fps, Cycles, DOF + motion blur in camera, EXR -> own grade (bloom, grain).

## Rules of the job
- Everything made in code here. No downloaded assets/AI media. References only to look at.
- out/film.mp4 must always be a complete working version. Never play sound / open windows.
- No signature, no mention of what made it.
- GPU queue is shared: short tickets (few minutes), one at a time. CPU work can go in parallel.
- Keep every command short; checks/measurements about a minute or less; background for long renders.

## Pipeline
src/ python: SDF sculpt (torch) -> mesh -> own rig/anim (numpy) -> own XPBD cloth (numba) -> PC2/npz caches -> Blender Cycles -> post (numpy/ffmpeg) + synth sound (numpy)

## How the film is made (all in src/, run from the project folder)
1. `build_heads.py WHO -b` sculpts the two heads (lib/sdf, head, facerig, groom) -> work/WHO_mesh.npz, WHO_hair.npz. garment.py / wear.py / trim.py: coats, trousers, shoes, knitwear, buttons.
2. Acting: lib/perf.py (one master take, action time in seconds), lib/face.py (expressions, gaze, blinks), lib/handplay.py + hand.py (fingers), lib/case.py, lib/paper.py (the drawing), lib/settle.py (contact of the embrace).
3. Cloth: `sim_take.py papa_a|papa_b|papa_c`, `stitch`, `nora`, `hug`, then `legs` (her jeans alone through the hug) -> work/sim. `chk_leg.py`, `patch_legs.py` check and apply the jeans.
4. `make_static.py WHO` fixed data and smoothing tables; `bake_shot.py SHOTS PROCS` all geometry per frame -> work/bake; after a new static file also `new_hair.py` (PAPA's hair) and `lib/earfix.py` (whole ears on both), then `fix_shoe.py`, `tuck.py` (trousers over shoes, jeans into boots); `bake_heads.py` redoes only heads; `preflight.py` checks everything.
5. `film.py` renders all missing frames through the shared queue (b_shot.py in Blender/Cycles), pass by pass, and rebuilds out/film.mp4 (post.py: grade, in-betweens for gaps, sound, x264) after each pass. work/STOP_RUN stops it, work/film_hold.txt holds shots back. Deleting frames in work/frames/SHOT makes it render them again.
6. `sound.py` synthesises everything heard -> work/sound.wav. lib/shots.py = cameras, light, timing; lib/edl.py = order of shots.
Looking: `look_bake.py SHOT frames` (instant software picture), `see.py OUT SHOT:frames` (graded render frames), `animatic.py`.

## Things learned
- RULE of the shared render queue (owner's note in its log): tickets of a few minutes, one at a time, other people's work goes first. b_shot.py stops after 5 min (TICKET_MIN), film.py never queues two.
- World: contact point at origin; PAPA faces +y, NORA -y. Doors at +y, window wall at -x (sun), main camera at +x. His head on the -x side, hers on +x. His RIGHT hand on her head, LEFT presses the drawing to her back.
- New Blender meshes are smooth unless told otherwise: bl.mesh always sets it. SUBSURF per frame was 50 s; precomputed tables (lib/subdiv.py) take 0.1 s.
- The GPU is shared with other jobs: frame time swings between 3 and 60 s. Motion blur costs 3x, so only fast shots have it (BLUR in b_shot.py); wide shots carry a third of the hair.
- post.py never replaces a whole film by one with empty shots.

- Hair, ears: fixed to the skull, they live in work/static_WHO.npz and are placed at render time; changing them needs no new bake.
- Camera moves with more than two keys stop at every key when smooth=True: use shots.arc() (even speed) for rails round the pair (S14, S20).
- Soft film lights must not show in the window: bl.notinglass() (light linking).

## Time limit (from the user): 4 h of work in total, waiting for a render slot not counted; then stop changing, film.py may finish what is there.

## Late additions (head, hands, plan)
- `src/lib/earfix.py`: whole ears for both heads and PAPA's missing nose side walls are separate pieces of skin kept in `work/static_*.npz` (`ear_*`, `nose_*`). `apply()` adds them to the baked face and lets them follow its movement, so nothing has to be baked again. `python3 src/lib/earfix.py PAPA|NORA` rebuilds and saves, `-n` only draws a picture.
- PAPA's hair: `src/lib/groom.py papa_hair` (layers, then locks), grown and saved by `src/new_hair.py`; strands are a mix of dark grey and white (`mixed=` in `bl.hairmat`), and `src/scalp.py` darkens the scalp between them. Order after `make_static.py`: `new_hair.py`, `earfix.py`, `mouth.py`, `eyes_soft.py`, `scalp.py`.
- `src/mouth.py`: soft corners for NORA's mouth and a shallower groove under her nose. `src/eyes_soft.py`: spreads the lids' movement round the corners of the eyes (it used to end in a hairline step), removes stray lashes. `src/scalp.py` also turns light scattering off where two skins lie on top of each other (ears, nose walls), otherwise they come out pale.
- `src/lib/sleeve.py`: the forearm inside a sleeve is drawn in behind the cuff so it never pokes through.
- `src/bake_hands.py SHOTS PROCS`: bakes only the hands again (used for the reaching hands in S14, S15).
- `shots.tweak(shot, frame, data)`: small per-shot corrections at load time (S11: the falling suitcase is moved clear of her leg).
- `src/film.py` pass 0 renders one look frame per shot, pass 1 gives the first complete film from as few frames as carry it, 2 to 8 fill in all frames. It resumes from whatever frames exist and rebuilds `out/film.mp4` by itself.

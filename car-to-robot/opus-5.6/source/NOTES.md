# FILM: sports car -> giant robot, ONE continuous shot
(working notes; re-read after any context loss)

## Hard rules
- out/film.mp4, 16:9, >=1920x1080, H.264, sound welcome. Keep a working version there always.
- Everything made in code here. Web = looking only (refs go in /tmp, never in the work). No AI tools, no sub-agents.
- Render only via kit/render (queue; chunks <= ~15 min, < 48 GB RAM). Never play sound, never open apps.
- Don't sign the work.

## Machine
- M5 Ultra, 80-core GPU, 36 cores, 256 GB. Blender 5.2.0 (py3.13, numpy, NO scipy). System python3.14 has numpy/scipy/PIL/cv2.
- Pipeline: geometry generated in system python -> .npz -> Blender builds scene -> Cycles Metal -> frames -> comp -> ffmpeg.

## Concept
- Place: cable-stayed bridge, wet after rain, golden hour, low sun down the road axis, haze, HDRI sky rendered by us.
- World: road along X. Car drives +X (toward sun), front-lit for camera looking back; overtakes camera; 180 spin;
  slides BACKWARD (+X) facing camera; rear = feet dig in, sparks/spray; body pops up into sliding 3-point crouch; rises; steps; looks at lens.
- Robot ~7 m. Faces car-forward. Chest = front fascia+headlights (stay facing forward while torso swings up behind),
  hood halves = sloped upper chest, front fenders+wheels = shoulders, scissor doors = back wings, sills = forearms,
  rear quarters+rear wheels = shins/calves, rear bumper/diffuser = feet, roof/glass fold onto back.
- Folded pose = prone, head forward, legs straight back, telescoped.
- Slow-mo time warp at the peak. 24 fps, 180 deg shutter, ~24-28 s.

## Car dims (m): X fwd, Y left, Z up
L 4.58 (nose +2.30, tail -2.28) W 1.98 H 1.14; front axle x=+1.38, rear x=-1.32; tyre dia F .68 R .73

## STATUS LOG
- [done] Car: src/carshape.py (implicit master surfaces), cut2d.py (2D outlines+sdf), mesher.py (marching cubes, clip, hem/solid, duct),
  carparts.py (panels -> work/car.npz), carfit.py (fittings -> work/fit.npz), wheels.py (-> work/wheels.npz), prim.py (mesh prims),
  mats.py (materials), blu.py (Blender helpers), carload.py (loader). Preview: tests/car_bl.py via tests/run.sh; sheets in work/clay.
  Build: `work/venv/bin/python src/carparts.py .008` (also wheels.py, carfit.py). Looks great - keep the design.
- Renders are FAST (0.2 s for 960x540x48spp).

## ROBOT PLAN (x fwd, y left, z up; rest pose, metres; ~6.9 tall)
pelvis z3.55; hip y.42 z3.45; knee y.62 z1.95; ankle y.72 z.52; spine 3.85->4.35; neck 5.75; shoulder y1.18 z5.35; elbow y1.45 z4.05; wrist y1.5 z2.85; head c 6.25
Panels -> robot: nose+lights = chest (keeps facing fwd); hood halves = upper chest slope ~48deg, split+yawed; fenders+front wheels = shoulders;
door upper+glass = back wings (paint faces forward, raised ~45deg); door lower = forearms; rearcab halves = thigh fronts; quarters = shins + rear wheels on calves;
tail halves = feet (pitch 180: ducktail lip = toe edge, taillights glow on toes); roof/screen = folded on back.
Folded pose = prone telescoped ~.6 (pelvis pitch 90 -> crouch 50 -> 0). Every painted panel gets hidden sub-cuts so armour is segmented.
Anim baked in system python -> (quat, loc, scale) per part per frame -> Blender keyframes (linear) for motion blur.
- [done] mech.py kit, robot.py (parts -> work/mech.npz + robot.json), head.py, panels.py (car piece -> robot placement, groups), tests/rb.sh (views)
- Machine is SHARED: load 90+, queue waits. Run renders in background, write code meanwhile. Cache masters (work/master_*.npz).
- [wip] sky_bl.py -> work/sky.exr (sun at +X centre of pano; film rotates it), rig.py (animation engine)
## STATE (19:12) - everything is locked, only the final render is still running. LIMIT: 4 h of work, "pencils down" ~19:20 (+ queue waits)
MEMORY RULE: all my jobs together < 48 GB, one render = ~16-19 GB -> never more than 2 scenes at once. film_bl.py has a gate (work/locks) that enforces it.
Film: 518 frames @24 (21.6 s), story tau -5.6..12.4 (src/film.py). Footfalls R 6.20, L 7.38, R 8.40, lean 9-10.5, final hit 10.62, fade in the last 17 frames (comp.py) and .85 s (sound.py).
out/film.mp4 = complete safety film (720p upscaled, tests/safety.sh) until the final delivery replaces it.
FINAL DELIVERY (resumable, relaunch if stopped; frames in work/final; work/go_final = "0-517"):
  EST=18 TICKETS=3 ORDER="264 308 352 396 220 176 0 44 132 88" tests/deliver.sh final 1920 1080 20 44 sky=work/sky.exr thr=.05 go=$PWD/work/go_final
  -> renders missing frames from the frozen copy snap/final -> tests/finish.sh final -> out/film.mp4
  tests/roll.py work/final work/finalpng 3 grades frames as they arrive (redoes a frame when its render or src/comp.py is newer); finish.sh waits for it, then tests/encode.sh (crf 13).
Decisions: one street lamp moved 4 m (envgeo.py lxs) so it clears the head reveal, its last sliver is painted out (comp.py tidy, f370-425); late tyre smoke thinned (fxsim.py, density only);
  spark contact lights hidden from the camera (they showed as glowing balls on the road, fx_bl.py); gentler whole-frame flare, sun melts into its glare, light sharpening before grain (comp.py);
  sparks are camera-relative streaks with attribute "spk" ("heat" is a reserved Cycles name -> black).
Pipeline to rebuild after edits (system py = work/venv/bin/python, run from project root):
  carparts.py .008 (panels) | carfit.py | wheels.py | robot.py -> anim.py -> PYTHONPATH=src bakecam.py -> fxsim.py particles (4 parts in parallel, 11 s) ; fxsim.py road ; tests/vols.sh (all smoke volumes, 10-40 s)
  envgeo.py -> work/env.npz. sky_bl.py -> work/sky.exr (6144 wide, DONE and beautiful). sound.py -> work/sound.wav (-13 LUFS)
Blender: src/film_bl.py f0 f1 step outdir w h spp [sky=.. fill=.. bounce=.. sun=.. spark=.. smoke=.. thr=.. skip=1 only=sparks]
Finish: src/comp.py exrdir pngdir f0 f1 [measure=N first: sun visibility -> smooth flare] [sparkdir=..]. Wait-free steps: tests/finish.sh version
Tests: tests/previz.py f0 f1 step w outdir [side=az,el,dist,z] [pick=x,y] = CPU motion preview, no queue (use this first!) ; tests/look.sh label w h spp f,f,f = composited stills ;
  tests/bird.py f.. = droplets/sparks through the camera ; tests/check_motion.py ; tests/rb.sh cols views ; tests/seesound.py
Rules learnt: Blender python has no scipy. ms.clip keeps val<=0. Background long jobs, split in parallel. New jobs wait while machine load > 96, jobs > 16 GB can be stopped (just resume).
## CHOREO (story time s, T0 = transformation start; car sliding backwards 16 m/s; C-frame = car frame, x fwd = faces camera)
0-.45 panels crack open | .25-.8 tail splits, feet dig (.60 R,.72 L) sparks | .3-1.0 doors scissor up, cabin folds | .5-1.3 pelvis lifts
.6-1.5 fenders+wheels to shoulders, arms out, right hand slams 1.25 | .8-1.8 chest forms | 1.3-2.5 crouch slide, armour locks | 1.9-2.6 head up, eyes 2.75
3-5 stands, wings deploy | 5.4-6.2 step (footfall) | 6.8-9 leans, looks into lens. Slow-mo ~.42 over .1-2.6. Sun az ~50 deg off +X.

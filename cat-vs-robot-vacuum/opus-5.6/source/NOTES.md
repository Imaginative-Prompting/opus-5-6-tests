# DUST-UP: working notes (keep current; this is the memory of the project)

## Deliverable
`out/film.mp4`: 16:9, 1920x1080, H.264, 24 fps, with sound. Always keep a complete working version there.
No downloaded assets in the work. No signature, no mention of which AI made it.
Reference photos/footage were only looked at, and live outside this folder (/tmp/catref).

## Creative idea
Title: DUST-UP (a "dust-up" is a fight).
A ginger-and-white tabby naps in the sun. The new robot vacuum leaves its dock. Cute, curious, real cat behaviour.
The cat pats the button. It stops. It turns. Red light. The smart home obeys the vacuum: blinds slam, lights die,
cinemascope bars slide in (genre change). It unfolds legs, then arms, and rears up so its UNDERSIDE faces the cat:
cliff sensors = row of red spider eyes, roller brush = mouth. Fight. Final clash in slow motion, both in mid-air...
KEY IN THE LOCK. The door opens: everything snaps back (limbs, blinds, bars, cheerful chime) and it vacuums.
The cat is alone in the wreck, looking up at the owner. The owner is seen as legs/silhouette only.

Real parts of the product become the monster. Real cat habits become the weapons (pushing things off a shelf while
holding eye contact, swats, arched back, bunny kicks, riding it, squeezing under things).

## Machine
M5 Ultra, 80 GPU cores. Cycles Metal 1080p/128spp with 250k hairs: about 5 s/frame. Blender through kit/render only
(shared queue: keep tickets to a few minutes). System python has numpy, scipy, skimage, numba, cv2, PIL. Blender's
python has numpy only. ffmpeg has no drawtext.

## Cat reference facts (measured)
- Skeleton photo with 15 cm bar: scapula 7, humerus 8.5, radius 9-10, femur 9.5, tibia 10.5-11, metatarsus 6.5,
  hip to shoulder about 28, skull 8.7, neck 6.5 cm.
- Walk: lateral sequence LH, LF, RH, RF; duty about .65; head dead level, near back height; wrist folds back hard as the
  paw lifts and opens before touchdown; hind paw lands in the front paw's print; paw touches down ahead of the nose.
- Gallop (Muybridge 720): half-bound. Extended flight -> forefoot 1 -> forefoot 2 (hind legs swing under, back
  strongly arched, head low) -> hind feet land together where the forefeet were -> forepaws tucked under the chest while
  the back unrolls and the hind legs push out fully. Tail streams, rises as the back extends. 0.3-0.45 s per stride.
- Jump down: front paws reach, land first, back folds, hind feet land close behind the front.
- Meeting a vacuum: sits and stares, stands with head low, tail puffed and hooked down, backs off, circles, crouches.

## Set plan (metres; x east, y north, z up). Room x -4.2..4.6, y -2.6..3.0, ceiling 2.65
North wall y=3: three windows x -1.6..2.2, sill .35, head 2.35, venetian blinds. Sun travels (+.25,-.85,-.43): backlight
towards a south camera. West wall x=-4.2: front door y -1.55..-.6. South wall y=-2.6: credenza x -2.0..0.6 h .72 d .42;
bookcase x .9..1.9 h 2.0 d .34; dock at x 2.3. East: kitchen counter x 4.0..4.6, wall cabinets; island x 2.6..3.3, y -1.2..0.9 h .92.
Sofa x -2..0.2, y 1.35..2.25 facing south. Coffee table (-.9,.35). Rug around (-.9,.5). Meeting spot about (1.2,-.6).

## Code map
src/catskel.py joints | catmodel.py skin SDF+weights | catparts.py ears eyes lids nose teeth claws whiskers | catfur.py groom+pattern
catrig.py controls->bones, IK, dual quaternions, delta mush | catmotion.py Take: keys, gait planner, follow-through | catbake.py -> pc2 caches
bl_util.py, bl_cat.py Blender side | lookdev_cat.py | tools/ld.sh views | src/build_cat.sh rebuilds the cat
geo.py modelling kit | vacmodel.py robot parts | vacrig.py Bot: channels, spider gait, hands -> matrices per part
raster.py + prev.py CPU previews (no queue) | tools/sheet.py contact sheets from video

raster.py/prev.py previews | film.py Act, Shot, previews, export | acts1..5.py choreography | shots1..4.py cameras | edit.py order and clock
phys.py + phys/sim.js Rapier physics (cached by content in data/sim) | fracture.py, pieces.py what breaks | owner.py the owner
bl_shot.py renders a shot to linear multilayer EXR | comp.py picture finishing (motion blur from vectors, shafts, haze, flour, bloom, curve, grain, bars)
synth.py every sound | sound.py cues from footfalls, physics and the edit, plus the score -> data/mix.wav | title.py end title

## How to rebuild
1. src/build_cat.sh ; python3 src/house.py ; python3 src/pieces.py
2. tools/exp.sh s010 ... (export shots) ; tools/pvall.sh (all preview frames)
3. python3 tools/drive.py (renders all missing frames through the queue) with python3 tools/compd.py --regrade beside it
4. python3 src/sound.py ; python3 tools/cut.py  -> out/film.mp4
tools/finish.py re-cuts the film every 25 minutes and makes the last encode when every frame is there (delete data/keepopen to allow that).
tools/exp.sh throws away frames older than the export (tools/clean.py), and bl_shot.py stops a job whose shot was exported again: old pictures never count as finished.
tools/look.py grades finished frames right away and tiles them | tools/survey.sh renders single final frames early.
tools/strip.py makes motion strips, tools/pv.sh quick shot sheets, tools/fogtest.py tries flour densities on finished frames.

## Look decisions
Day: warm, full frame. Dark: 2.39 bars, cold window light, the robot's red. Ending: bars open, neutral daylight.
Robot face light 2.3 W and ring .45 W: more burns out the coat. Ears never fully flat in the fight (reads as a seal).
Flour fog must stay thin (optical depth under 1), dark fog colour, or the climax turns grey.
comp.py `ginger` turns the coat back from mustard to orange under the cold light; `TWEAK` holds per-shot grade changes that need no new render.
A shot's `red=` scales the robot's light on the scene (s210 .42, or the cat's face goes flat).
Motion blur is done in comp from the Vector pass: Cycles motion blur is 4x slower on this machine.

## Story beats (target 100-110 s)
1 cute: wide nap / ear, eye opens / dock wakes / head tracks, tilt / red-light-green-light stalking / sniff / startle jump / paw taps the button, it stops
2 turn: rotates, red lens / pupil blows wide / blinds slam, bars close / transformation inserts / hero wide / hiss / stand-off
3 fight: claw slams, dodge, swats / scrabble / chase under coffee table (smashed) / credenza run, everything flies / up the bookcase /
  GAG: pushes a vase off, holding eye contact, then more / robot pulls the bookcase down, cat leaps onto its back / rodeo, bite, bunny kicks / slide along the island, flour fog / wiggle / slow-mo clash
4 key in lock, both caught looking at the door, its ring flips from red to innocent white / everything snaps back, plop / wreck in daylight, a last picture falls / slow blink, "mrrow?" / owner in the doorway, oranges roll, the robot passes: one red blink / the vacuum wipes the title

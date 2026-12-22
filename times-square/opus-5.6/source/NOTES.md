# Times Square

Seventh Avenue and Broadway from 41st to 50th Street, at real size, live in the browser.
The page is `index.html`, for a desktop browser with keyboard and mouse. No server and no network: everything is in `index.html`, `app.js` and `data/`.

## Controls
| Key | On foot | At the wheel |
| --- | --- | --- |
| W A S D | walk (Shift runs, Space jumps) | drive, brake and reverse, steer |
| Mouse | look around | look around |
| E | get into any car, sit down, use things | get out |
| Space, F, V | | handbrake, horn, change the view |
| Z | look closer | |
| M, or 1 to 9 | map, jump to a place | |
| T, G | time of day, weather | same |
| P | take a photo, it goes up on the TSX screen | same |
| B | New Year's Eve: the ball drops | same |
| N, H | sound on or off, hide the key list | same |

Page address extras: `?tod=13` (hour), `?w=clear|after|rain|fog|snow`, `?play=x,z,yaw,pitch` (start somewhere), `?q=1` (fixed resolution), `?cam=x,y,z,yaw,pitch,fov` (still camera).

## What is in it
- Streets, kerbs, plazas, crossings, lanes and building outlines from map data and measurements (`mapdata/`), turned to the avenue grid.
- The landmark buildings are modelled one by one from how they look today; the others use their real footprint and height with facades by type.
- Screens and signs sit in their real places at their real sizes. Every ad is drawn in code (`art/`) and animated on the graphics chip (`src/glsl/sign.js`, `src/ads.js`).
- Light: each group of screens, the sky and the street lamps were path traced once into light maps (`tools/bake`, run by `gen/main.mjs --bake`). While running they are mixed with the colour each screen is showing at that moment, so the street changes with the ads.
- Traffic has lanes, 90 second signals with a head start for walkers, turns, merging, impatience and horns. Hold the gas at a red light and it comes round quickly.
- About a thousand people walk, cross (and jaywalk), wait, sit and take pictures. There are costumed characters, food carts, a bucket drummer, pigeons and street steam.
- All sound is made while you listen (`src/audio.js`): voices, engines, horns, tyres, rain, trains below, the hum of the grate at 46th Street.
- Quality looks after itself: the picture gets a little smaller, then settings get lighter, before frames are missed. If a smaller picture turns out no quicker to draw, the wait is elsewhere and full sharpness comes back.

## Building it again
```
npm install
node art/build.mjs      # every picture and ad
node gen/people.mjs     # people, clothes, movement
node gen/main.mjs       # city, furniture, vehicles (add --bake after moving walls or signs, about 2 minutes)
node tools/build.mjs    # the page, app.js and data/ (add --dev for readable code)
```
Lettering outlines come from fonts on the machine: `gen/letters.list.json`, then `python tools/letters.py` (needs fonttools).

## Where things are
- `gen/`: city, buildings, shops, street furniture, vehicles, costumes, people, light map layout
- `art/`: posters, ads, shop windows and menus, drawn on a canvas
- `src/`: the program. `main.js` (loop), `render.js`, `light.js`, `glsl/`, `traffic.js`, `crowd.js`, `pigeons.js`, `player.js`, `extras.js` (things to find, New Year's Eve, steam), `weather.js`, `audio.js`, `ui.js`
- `tools/`: page builder, light baker, map and lettering tools
- `_scratch/`: test scripts and test pictures, not part of the page

## Working notes
Frame: metres, y up, +x crosstown east (6th Av), -z uptown. Origin = 7 Av x W 45 St. Grid turned 28.99 deg (tools/geo.py).
Street centre lines (z): 42 St 245, 43 St 160, 44 St 80, 45 St 0, 46 St -79, 47 St -158, 48 St -238. 7 Av x~0 (one way downtown). Broadway crosses 7 Av at 45 St (west of it to the north, east of it to the south).
Current state is modelled from July/May 2026 photos (looked at only, never used in the work).
BINs (last 5): 24757 Two Times Sq | 87187 1600 Bway | 76193 Morgan Stanley 1585 | 76195 Crowne Plaza | 24742 1567 Bway hotel | 83727 1551 Bway (American Eagle) | 24727 Marriott Marquis | 24714 1515 Bway | 24706 Paramount | 24686 3 TSq | 24656 5 TSq | 86069 7 TSq | 22581 One TSq | 88995 NYPD | 90889 recruiting station | 85637 TKTS | 85682 4 TSq | 22610 1500 Bway | 22624 1514-1530 Bway | 76844 1540 Bway | 22660 1552 I.Miller | 22661 1560 | 85493 TSX 1568 | 83718 20 TSq (701 7 Av, rebuilt, data is the OLD building)

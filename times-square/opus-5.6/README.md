# Times Square in a browser: Opus 5.6

Seventh Avenue and Broadway from 41st to 50th Street, with its own renderer on WebGL. Walk, drive, change the hour and the weather, let the ball drop.

**Made by** Opus 5.6 in Claude Code, effort max, in 3 h 51 min of work (it stopped by itself). **Result:** a page for a desktop browser. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to play it

One file, the city itself (20 MB), is too big for this repository. Get it from our page first:
```sh
cd source
curl --compressed -o data/world.js https://imaginativeprompting.com/tests/opus-5-6/times-square/opus/world/data/world.js
```
Then open `source/index.html` in a desktop browser. No server needed. `H` shows the keys.

To build it again, follow "Building it again" in the model's own [`source/NOTES.md`](source/NOTES.md).

**It was made with:** To play: a desktop browser with WebGL 2. To build: Node 24, the packages in `package.json`, and for some ad pictures Blender 5.2.0.

Map data: NYC Open Data and © OpenStreetMap contributors. See [THIRD-PARTY.md](../../THIRD-PARTY.md).

## What isn't here, and what we changed

- **Not here:** `data/world.js` (see above), the light and city data the build writes into `build/`, the test scripts and pictures in `_scratch/`, and `gen/data/letters.json`: outlines of fonts that belong to macOS. `python tools/letters.py` makes that file again on a Mac (needs fonttools).
- **Changed:** 2 of 127 files, only to take out our computer's folder names: see [REPLACED.md](../../REPLACED.md).

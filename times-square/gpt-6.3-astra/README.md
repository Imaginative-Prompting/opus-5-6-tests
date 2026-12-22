# Times Square in a browser: GPT-6.3 Astra

New Year's Eve after rain, from 42nd to 47th Street, built with three.js. Walk, drive, start the countdown.

**Made by** GPT-6.3 Astra in Codex CLI, effort max, in 1 h 02 min of work (it stopped by itself). **Result:** a page for a desktop browser. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to play it

Open `source/index.html` in a desktop browser. No server and no internet needed.

To build it again: `npm ci && npm run build`. More in the model's own [`source/README.md`](source/README.md).

**It was made with:** To play: a desktop browser with WebGL 2. To build: Node 24, three.js 0.180 and esbuild.

Map data: NYC Open Data. See [THIRD-PARTY.md](../../THIRD-PARTY.md).

## What isn't here, and what we changed

- **Not here:** nothing but the installed packages. The scripts in `checks/` were written for our screenshot tool, which isn't here.
- **Changed:** nothing. Every file is as the model left it.

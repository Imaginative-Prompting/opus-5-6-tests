# Times Square in a browser: Gemini 4 Neon

Times Square with day and night, weather, crowds and traffic, built with three.js on OpenStreetMap's streets.

**Made by** Gemini 4 Neon in Antigravity CLI, effort xhigh, in 39 min of work (it stopped by itself). **Result:** a page for a desktop browser. [Watch or play it](https://imaginativeprompting.com/tests/opus-5-6/)

`source/` holds the source files as the model left them.

## How to play it

Open `source/index.html` in a desktop browser. No server and no internet needed.

To build it again: `npm ci && npm run build`.

**It was made with:** To play: a desktop browser with WebGL 2. To build: Node 24, three.js 0.188 and esbuild.

Map data: © OpenStreetMap contributors, under the ODbL. See [THIRD-PARTY.md](../../THIRD-PARTY.md).

## What isn't here, and what we changed

- **Not here:** nothing but the installed packages. In `data/osm_times_square.json` we removed who edited each point (`user`, `uid`, `changeset`) and the email addresses of businesses; the page uses neither.
- **Changed:** our folder name in `package.json` and `package-lock.json`, and the editors' names and business email addresses in the map file: see [REPLACED.md](../../REPLACED.md).

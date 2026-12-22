# Other people's work in this repository

## Map data

- **OpenStreetMap:** © OpenStreetMap contributors, under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). See [openstreetmap.org/copyright](https://www.openstreetmap.org/copyright). In `times-square/gemini-4-neon/source/data/osm_times_square.json`, and what was made from it: `src/data/timesSquareMap.js` and `app.js` there, and part of `times-square/opus-5.6/source/mapdata/objects.json` and `data/`.
- **NYC Open Data:** building footprints, streets and street furniture, published by the City of New York at [data.cityofnewyork.us](https://data.cityofnewyork.us/). In `times-square/opus-5.6/source/mapdata/`, `gen/data/massing.json`, `gen/data/ground.json` and `data/`, and in `times-square/gpt-6.3-astra/source/data/` and `square.js`.

## Libraries

- **three.js** is built into `times-square/gpt-6.3-astra/source/square.js` and `times-square/gemini-4-neon/source/app.js`:

```text
The MIT License

Copyright © 2010-2026 three.js authors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.
```

All other libraries are only named in the `package.json` files and scripts, and aren't in here.

## Fonts

No font files are in here. The scripts use fonts that come with macOS.

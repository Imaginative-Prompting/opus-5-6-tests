# Times Square

Open `index.html` in a desktop browser with WebGL 2. Keep `square.js` beside it. These two files are the complete offline application. The script builds the scene and generates its textures at startup.

Start on the TKTS steps and walk toward the ball above One Times Square. For a northbound view of the signs, press **2**. Press **B** to start a ten-second countdown. Leaving the streets open during the celebration lets you keep driving.

## Controls

| Input | On foot | In a car |
| --- | --- | --- |
| Click, then move the mouse | Look around | Look around the cabin or orbit the car |
| Esc | Release the mouse | Release the mouse |
| Arrow keys | Look around | Look left or right |
| W, S | Walk forward or backward | Accelerate, brake or reverse |
| A, D | Move sideways | Steer |
| Shift | Run | |
| Space | | Handbrake |
| E | Take a nearby car | Park and get out |
| C | | Switch between chase and cockpit cameras |
| H | | Enable sound and honk |
| 1 through 5 | Jump to a viewpoint | Park and jump to a viewpoint |
| B | Start or cancel the countdown | Same |
| M | Toggle sound, initially off | Same |
| U | Toggle controls and location | Toggle controls and speed |

## Setting and scale

This is an imagined New Year's Eve going into 2025 after rain. The most detailed stretch runs from West 42nd through West 47th. The driving grid extends between Sixth and Eighth Avenues and from West 41st to West 49th. The outer buildings form the skyline beyond the playable area.

The coordinate system uses meters, with positive X toward Sixth Avenue and positive Z toward downtown. Building footprints and roof measurements come from the [NYC Open Data Building Footprints dataset](https://data.cityofnewyork.us/d/5zhs-2jue). The local extract is in `data/ny.json`. Run `python3 data/map.py` from this directory with Pillow installed to regenerate the transformed `data/b.json` and a reference plan. The bundled application already includes the transformed data.

The central towers, storefronts, signs and street fixtures are hand-built approximations. The billboard programs combine familiar signs from different years with original graphics. Street furniture, signal timing and crowd movement are simulated. More distant façades and side streets use simpler details.

## Source and checks

Run `npm ci` to install the development libraries, then `npm run build` to rebundle. No build or server is needed to play.

- `mesh.js`, `stage.js` and `art.js` build geometry, shaders, reflections, lighting and canvas artwork.
- `city.js` and `street.js` lay out the buildings, road markings, plazas and landmarks.
- `people.js`, `cars.js` and `main.js` implement the animated crowds, vehicles, interaction and simulation.
- `celebration.js` and `sound.js` generate the event effects and audio.
- `checks/traffic.mjs` runs a headless traffic simulation with Node. The other browser checks are scripts for the supplied headless shot tool. `checks/frames.mjs` captures motion and `checks/sheet.py` arranges its frames. `checks/audio.mjs` checks the audio graph using an offline buffer.

The bundle contains the Three.js library. Its license is in `THREE-LICENSE.txt`.

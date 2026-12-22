// Pictures of my own Blender models (art/products.py), placed into the ad atlas.
import fs from 'node:fs';
import { spr } from './lib.mjs';
const list = { r_coke: [480, 900], r_bottle: [480, 860], r_burger: [760, 600], r_candy: [640, 640], r_speaker: [760, 480], r_phone: [600, 760], r_lipstick: [380, 860], r_perfume: [540, 760], r_watch: [620, 760], r_watch2: [620, 760], r_donut: [640, 560] };
for (const [n, [w, h]] of Object.entries(list)) if (fs.existsSync(`build/products/${n}.png`)) spr(n, w, h, null, { img: `build/products/${n}.png` });

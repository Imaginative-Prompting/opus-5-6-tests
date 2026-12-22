// Packs everything into index.html + app.js + data/*.js. Works from a plain folder: no server, no network.   node tools/build.mjs [--dev]
import fs from 'node:fs';
import zlib from 'node:zlib';
import { build } from 'esbuild';
const dev = process.argv.includes('--dev'); fs.mkdirSync('data', { recursive: true });
const pack = (name, buf, gz = true) => { const out = `data/${name}.js`, src = `build/.${name}.stamp`, key = buf.length + ':' + zlib.crc32(buf); if (fs.existsSync(out) && fs.existsSync(src) && fs.readFileSync(src, 'utf8') === key) return; const z = gz ? zlib.gzipSync(buf, { level: 9 }) : buf; fs.writeFileSync(out, `(window.TSQ=window.TSQ||{})[${JSON.stringify(name)}]=${JSON.stringify((gz ? 'z' : 'r') + z.toString('base64'))};`); fs.writeFileSync(src, key); console.log(out, (fs.statSync(out).size / 1e6).toFixed(2) + ' MB'); };
const meta = JSON.parse(fs.readFileSync('build/world.json')); pack('world', fs.readFileSync('build/world.bin')); pack('meta', Buffer.from(JSON.stringify(meta))); pack('artmap', fs.readFileSync('build/art.json')); if (fs.existsSync('build/people.bin')) { pack('people', fs.readFileSync('build/people.bin')); pack('peoplemap', fs.readFileSync('build/people.json')); }
for (const f of fs.existsSync('build/pack') ? fs.readdirSync('build/pack') : []) if (!f.startsWith('.')) { const b = fs.readFileSync('build/pack/' + f); pack(f.replace(/\.\w+$/, ''), b, !/\.(webp|png|jpg)$/.test(f)); }
await build({ entryPoints: ['src/main.js'], bundle: true, format: 'iife', target: 'chrome110', minify: !dev, outfile: 'app.js', legalComments: 'none', sourcemap: false, loader: { '.txt': 'text' } });
const files = ['meta', 'world', 'artmap', ...(fs.existsSync('build/people.bin') ? ['people', 'peoplemap'] : []), ...(fs.existsSync('build/pack') ? fs.readdirSync('build/pack').filter((f) => !f.startsWith('.')).map((f) => f.replace(/\.\w+$/, '')) : [])];
const html = fs.readFileSync('src/index.html', 'utf8').replace('/*FILES*/', JSON.stringify(files)); fs.writeFileSync('index.html', html);
console.log('app.js', (fs.statSync('app.js').size / 1e3).toFixed(0) + ' kB;', files.length, 'data files');

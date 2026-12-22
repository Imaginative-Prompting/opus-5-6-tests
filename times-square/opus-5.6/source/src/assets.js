// Data files are plain scripts holding base64, so the piece also opens straight from a folder.
export async function bytes(name) {
  const s = window.TSQ[name]; if (!s) return null; const z = s[0] === 'z', b = atob(s.slice(1)), n = b.length, u = new Uint8Array(n); for (let i = 0; i < n; i++) u[i] = b.charCodeAt(i); delete window.TSQ[name];
  if (!z) return u; const st = new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip')); return new Uint8Array(await new Response(st).arrayBuffer());
}
export const json = async (name) => { const b = await bytes(name); return b && JSON.parse(new TextDecoder().decode(b)); };
export const has = (name) => !!window.TSQ?.[name];
export async function image(name, type = 'image/webp') { const b = await bytes(name); return b && createImageBitmap(new Blob([b], { type }), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }); }
export const loadScript = (src) => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = () => { s.remove(); ok(); }; s.onerror = () => no(new Error('missing ' + src)); document.head.appendChild(s); });

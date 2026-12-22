// The vehicles' drawings as one texture array, and their renderer.
import { gl, texture, program, fbo, fullscreen, mipmap, FSQ } from './gl.js';
import { Instances } from './instances.js';
export function makeFleet(meta, bin, images) {
  const n = images.length, t = texture({ target: gl.TEXTURE_2D_ARRAY, format: gl.RGBA8, w: 1024, h: 1024, d: n, mips: true, aniso: 8 }), tmp = texture({ format: gl.RGBA8, w: 1024, h: 2048, filter: 'nearest' }), p = program('carSheet', FSQ, 'uniform sampler2D uT;out vec4 o;void main(){ivec2 q=ivec2(gl_FragCoord.xy);o=vec4(texelFetch(uT,q,0).rgb,texelFetch(uT,q+ivec2(0,1024),0).g);}');
  gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); gl.disable(gl.BLEND); images.forEach((im, i) => { gl.bindTexture(gl.TEXTURE_2D, tmp.t); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, 1024, 2048, gl.RGBA, gl.UNSIGNED_BYTE, im); im.close?.(); const f = fbo([t], null, { layer: i }); gl.viewport(0, 0, 1024, 1024); p.use().tex('uT', tmp); fullscreen(); gl.deleteFramebuffer(f); }); gl.deleteTexture(tmp.t); mipmap(t);
  const I = new Instances(meta.cars, bin, 'car'), w = new Float32Array(64); meta.cars.wheels.forEach((q, i) => w.set([q[0], q[1], q[2], 0], i * 4)); I.far = [560, 110]; I.bind = (q) => q.tex('uCar', t).set('uWheel', w); return I;
}

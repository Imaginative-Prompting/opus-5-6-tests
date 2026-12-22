import * as THREE from 'three';
import { EffectComposer } from 'three/examples/jsm/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/examples/jsm/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/examples/jsm/postprocessing/OutputPass.js';

export function createPostProcessor(renderer, scene, camera) {
  const size = new THREE.Vector2();
  renderer.getSize(size);
  const pr = renderer.getPixelRatio();
  const rw = Math.max(1, Math.floor(size.x * pr));
  const rh = Math.max(1, Math.floor(size.y * pr));

  // WebGL2 multisampled HalfFloat target gives crisp MSAA + true HDR bloom > 1.0
  const maxSamples = renderer.capabilities.maxSamples || 0;
  const rt = new THREE.WebGLRenderTarget(rw, rh, {
    type: THREE.HalfFloatType,
    samples: Math.min(4, maxSamples),
  });

  const composer = new EffectComposer(renderer, rt);
  composer.setPixelRatio(pr);
  composer.setSize(size.x, size.y);

  const renderPass = new RenderPass(scene, camera);
  composer.addPass(renderPass);

  // Half-res bloom keeps 60+ FPS solid while giving billboards & TKTS steps cinematic glow
  const bloomPass = new UnrealBloomPass(
    new THREE.Vector2(Math.floor(size.x * 0.5), Math.floor(size.y * 0.5)),
    0.52, // strength
    0.55, // radius
    0.82  // threshold
  );
  composer.addPass(bloomPass);

  const outputPass = new OutputPass();
  composer.addPass(outputPass);

  return {
    composer,
    bloomPass,
    setBloom(strength, threshold) {
      bloomPass.strength = strength;
      bloomPass.threshold = threshold;
    },
    resize(w, h) {
      const p = renderer.getPixelRatio();
      composer.setPixelRatio(p);
      composer.setSize(w, h);
      bloomPass.resolution.set(Math.floor(w * 0.5), Math.floor(h * 0.5));
    },
    render() {
      composer.render();
    },
  };
}

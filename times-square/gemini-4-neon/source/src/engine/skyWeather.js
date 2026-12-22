import * as THREE from 'three';

export const WEATHER_MODES = [
  {
    id: 'twilight',
    label: 'Post-Rain Twilight',
    skyZenith: new THREE.Color(0x070d24),
    skyMid: new THREE.Color(0x16224a),
    skyHorizon: new THREE.Color(0x3a2a54),
    cityGlow: new THREE.Color(0xff5a8a),
    fogColor: new THREE.Color(0x12172c),
    fogDensity: 0.00145,
    ambientColor: new THREE.Color(0x5a6fa8),
    ambientIntensity: 0.85,
    hemiSky: new THREE.Color(0x4a66b8),
    hemiGround: new THREE.Color(0x3a2430),
    hemiIntensity: 1.05,
    dirColor: new THREE.Color(0x9bbcff),
    dirIntensity: 0.95,
    dirPos: new THREE.Vector3(-120, 190, -140),
    billboardBoost: 1.12,
    windowEmissive: 1.15,
    wetness: 0.78,
    bloomStrength: 0.30,
    bloomThreshold: 1.06,
    exposure: 1.06,
    stars: 0.18,
  },
  {
    id: 'night',
    label: 'Midnight Neon',
    skyZenith: new THREE.Color(0x02040d),
    skyMid: new THREE.Color(0x080d20),
    skyHorizon: new THREE.Color(0x1d1836),
    cityGlow: new THREE.Color(0xff3878),
    fogColor: new THREE.Color(0x090c1a),
    fogDensity: 0.00145,
    ambientColor: new THREE.Color(0x415080),
    ambientIntensity: 0.65,
    hemiSky: new THREE.Color(0x283664),
    hemiGround: new THREE.Color(0x3d2236),
    hemiIntensity: 0.85,
    dirColor: new THREE.Color(0x7aa2ff),
    dirIntensity: 0.55,
    dirPos: new THREE.Vector3(100, 210, -80),
    billboardBoost: 1.24,
    windowEmissive: 1.32,
    wetness: 0.85,
    bloomStrength: 0.36,
    bloomThreshold: 1.02,
    exposure: 1.10,
    stars: 0.32,
  },
  {
    id: 'sunset',
    label: 'Manhattan Golden Hour',
    skyZenith: new THREE.Color(0x172b5e),
    skyMid: new THREE.Color(0x7a4258),
    skyHorizon: new THREE.Color(0xf48b47),
    cityGlow: new THREE.Color(0xff9c55),
    fogColor: new THREE.Color(0x4c3548),
    fogDensity: 0.0011,
    ambientColor: new THREE.Color(0xd0927c),
    ambientIntensity: 0.95,
    hemiSky: new THREE.Color(0xffb580),
    hemiGround: new THREE.Color(0x473848),
    hemiIntensity: 1.15,
    dirColor: new THREE.Color(0xffa766),
    dirIntensity: 2.2,
    dirPos: new THREE.Vector3(-240, 88, 60),
    billboardBoost: 1.04,
    windowEmissive: 0.65,
    wetness: 0.42,
    bloomStrength: 0.24,
    bloomThreshold: 1.12,
    exposure: 1.02,
    stars: 0.0,
  },
  {
    id: 'day',
    label: 'Crisp Midtown Daylight',
    skyZenith: new THREE.Color(0x1e60b8),
    skyMid: new THREE.Color(0x5e9be0),
    skyHorizon: new THREE.Color(0xc4daf2),
    cityGlow: new THREE.Color(0xeef5ff),
    fogColor: new THREE.Color(0xa6c4e2),
    fogDensity: 0.00068,
    ambientColor: new THREE.Color(0xc8dcff),
    ambientIntensity: 1.1,
    hemiSky: new THREE.Color(0xa8d4ff),
    hemiGround: new THREE.Color(0x5e5c58),
    hemiIntensity: 1.25,
    dirColor: new THREE.Color(0xfff4e2),
    dirIntensity: 2.65,
    dirPos: new THREE.Vector3(160, 260, 110),
    billboardBoost: 0.92,
    windowEmissive: 0.14,
    wetness: 0.12,
    bloomStrength: 0.14,
    bloomThreshold: 1.25,
    exposure: 0.98,
    stars: 0.0,
  },
];

export class SkyWeatherSystem {
  constructor(scene, renderer) {
    this.scene = scene;
    this.renderer = renderer;
    this.modeIndex = 0; // Default: Post-Rain Twilight
    this.raining = false;
    this.rainIntensity = 0.0;
    this.wetness = WEATHER_MODES[0].wetness;

    this._createSkyDome();
    this._createLights();
    this._createEnvMap();
    this._createRain();
    this.applyMode(0);
  }

  _createSkyDome() {
    const geo = new THREE.SphereGeometry(950, 32, 20);
    this.skyUniforms = {
      uZenith: { value: new THREE.Color(0x070d24) },
      uMid: { value: new THREE.Color(0x16224a) },
      uHorizon: { value: new THREE.Color(0x3a2a54) },
      uCityGlow: { value: new THREE.Color(0xff5a8a) },
      uStars: { value: 0.45 },
      uTime: { value: 0 },
    };
    const mat = new THREE.ShaderMaterial({
      side: THREE.BackSide,
      depthWrite: false,
      fog: false,
      uniforms: this.skyUniforms,
      vertexShader: /* glsl */ `
        varying vec3 vWorldDir;
        void main() {
          vec4 wp = modelMatrix * vec4(position, 1.0);
          vWorldDir = normalize(position);
          gl_Position = projectionMatrix * viewMatrix * wp;
        }
      `,
      fragmentShader: /* glsl */ `
        uniform vec3 uZenith;
        uniform vec3 uMid;
        uniform vec3 uHorizon;
        uniform vec3 uCityGlow;
        uniform float uStars;
        uniform float uTime;
        varying vec3 vWorldDir;

        float hash21(vec2 p) {
          p = fract(p * vec2(234.34, 435.345));
          p += dot(p, p + 34.23);
          return fract(p.x * p.y);
        }

        float noise2(vec2 p) {
          vec2 i = floor(p);
          vec2 f = fract(p);
          f = f * f * (3.0 - 2.0 * f);
          float a = hash21(i);
          float b = hash21(i + vec2(1.0, 0.0));
          float c = hash21(i + vec2(0.0, 1.0));
          float d = hash21(i + vec2(1.0, 1.0));
          return mix(mix(a, b, f.x), mix(c, d, f.x), f.y);
        }

        void main() {
          vec3 d = normalize(vWorldDir);
          float h = clamp(d.y, 0.0, 1.0);
          vec3 col = mix(uHorizon, uMid, smoothstep(0.0, 0.24, h));
          col = mix(col, uZenith, smoothstep(0.20, 0.78, h));

          // Soft high-altitude Midtown clouds catching Times Square city glow from below
          if (h > 0.03) {
            vec2 cuv = d.xz / (h + 0.18) * 1.4 + vec2(uTime * 0.008, uTime * 0.004);
            float cl = noise2(cuv) * 0.6 + noise2(cuv * 2.3 + 4.1) * 0.4;
            float cloudMask = smoothstep(0.48, 0.82, cl) * smoothstep(0.03, 0.22, h) * (1.0 - smoothstep(0.6, 0.98, h));
            col += uCityGlow * cloudMask * 0.16;
          }

          // Subtle Manhattan light-pollution band right above the skyline
          float glowBand = exp(-h * 11.0);
          col += uCityGlow * glowBand * 0.14;

          // Subtle realistic pinpoint stars near zenith (circular, anti-aliased — never square blocks!)
          if (uStars > 0.01 && h > 0.28) {
            vec2 sp = d.xz / (h + 0.35) * 260.0;
            vec2 cell = floor(sp);
            vec2 f = fract(sp) - 0.5;
            float st = hash21(cell);
            if (st > 0.994) {
              float dist = length(f);
              float dotStar = 1.0 - smoothstep(0.05, 0.22, dist);
              float tw = 0.6 + 0.4 * sin(uTime * 2.2 + st * 900.0);
              col += vec3(0.85, 0.92, 1.0) * dotStar * tw * uStars * smoothstep(0.28, 0.62, h);
            }
          }

          gl_FragColor = vec4(col, 1.0);
        }
      `,
    });
    this.skyMesh = new THREE.Mesh(geo, mat);
    this.skyMesh.frustumCulled = false;
    this.scene.add(this.skyMesh);
  }

  _createLights() {
    this.ambient = new THREE.AmbientLight(0x5a6fa8, 0.85);
    this.scene.add(this.ambient);

    this.hemi = new THREE.HemisphereLight(0x4a66b8, 0x3a2430, 1.05);
    this.scene.add(this.hemi);

    this.dirLight = new THREE.DirectionalLight(0x9bbcff, 0.95);
    this.dirLight.position.set(-120, 190, -140);
    // Keep shadow map crisp over core Times Square Bowtie, lightweight 2048x2048
    this.dirLight.castShadow = true;
    this.dirLight.shadow.mapSize.set(2048, 2048);
    this.dirLight.shadow.camera.near = 20;
    this.dirLight.shadow.camera.far = 520;
    const d = 195;
    this.dirLight.shadow.camera.left = -d;
    this.dirLight.shadow.camera.right = d;
    this.dirLight.shadow.camera.top = d;
    this.dirLight.shadow.camera.bottom = -d;
    this.dirLight.shadow.bias = -0.0005;
    this.scene.add(this.dirLight);

    // Strategic non-shadow-casting neon bounce lights right in the Times Square canyon!
    // These bathe pedestrians, cabs, and building undersides in authentic multi-colored NYC glow.
    this.neonLights = [];
    const bounceDefs = [
      // TKTS Red Steps ruby glow
      { pos: [-16, 10, -168], color: 0xff1a3c, intensity: 42, dist: 62 },
      // Two Times Square crimson/white beacon
      { pos: [-20, 26, -196], color: 0xff2b45, intensity: 50, dist: 75 },
      // 20 Times Square & TSX vibrant cyan/magenta corner
      { pos: [12, 22, -182], color: 0x38b6ff, intensity: 48, dist: 72 },
      // Marriott Marquis mega-screen & 1540 Broadway heart of bowtie
      { pos: [-8, 24, -70], color: 0x5098ff, intensity: 65, dist: 85 },
      { pos: [12, 20, -68], color: 0xffb84d, intensity: 52, dist: 75 },
      // 45th & Broadway center crossroads
      { pos: [4, 18, -22], color: 0xff4da6, intensity: 52, dist: 72 },
      // 44th St / One Astor / Lion King golden glow
      { pos: [2, 18, 28], color: 0xffa822, intensity: 52, dist: 75 },
      // 43rd & Broadway / Paramount / ABC / Recruiting Station
      { pos: [14, 18, 102], color: 0x45c4ff, intensity: 52, dist: 78 },
      // Nasdaq cylindrical electric blue glow
      { pos: [44, 24, 142], color: 0x1aa8ff, intensity: 60, dist: 82 },
      // One Times Square luminous plaza glow
      { pos: [21, 24, 150], color: 0xff4477, intensity: 58, dist: 82 },
      // 42nd & 7th Crossroads / 3 Times Square
      { pos: [0, 22, 198], color: 0xffc455, intensity: 52, dist: 80 },
    ];
    for (const b of bounceDefs) {
      const pl = new THREE.PointLight(b.color, b.intensity, b.dist, 1.65);
      pl.position.set(b.pos[0], b.pos[1], b.pos[2]);
      pl.userData.baseIntensity = b.intensity;
      this.scene.add(pl);
      this.neonLights.push(pl);
    }
  }

  _createEnvMap() {
    // Procedural HDR-feel Times Square Neon Canyon equirectangular reflection texture
    // Makes glass skyscrapers, wet puddles, and yellow cab hoods reflect vivid NYC color!
    const w = 512, h = 256;
    const canvas = document.createElement('canvas');
    canvas.width = w;
    canvas.height = h;
    const ctx = canvas.getContext('2d');

    const grad = ctx.createLinearGradient(0, 0, 0, h);
    grad.addColorStop(0.0, '#070e26');
    grad.addColorStop(0.32, '#172348');
    grad.addColorStop(0.48, '#382a52');
    grad.addColorStop(0.52, '#1c1824');
    grad.addColorStop(1.0, '#0b0c12');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, w, h);

    // Paint bright Times Square billboard glow panels along the horizon band (y = 0.25..0.52)
    const colors = ['#ff2455', '#00d8ff', '#ffbb22', '#ff44cc', '#ffffff', '#22ff99', '#3377ff', '#ff5511'];
    for (let i = 0; i < 42; i++) {
      const bx = (i * 37) % w;
      const by = h * (0.24 + ((i * 19) % 24) * 0.01);
      const bw = 12 + (i * 13) % 34;
      const bh = 14 + (i * 11) % 38;
      ctx.fillStyle = colors[i % colors.length];
      ctx.globalAlpha = 0.65;
      ctx.fillRect(bx, by, bw, bh);
    }
    ctx.globalAlpha = 1.0;

    // Soft blur pass via shadow/overlay to create smooth glossy specular bands
    const tex = new THREE.CanvasTexture(canvas);
    tex.mapping = THREE.EquirectangularReflectionMapping;
    tex.colorSpace = THREE.SRGBColorSpace;

    const pmrem = new THREE.PMREMGenerator(this.renderer);
    pmrem.compileEquirectangularShader();
    this.envRT = pmrem.fromEquirectangular(tex);
    this.scene.environment = this.envRT.texture;
    tex.dispose();
    pmrem.dispose();
  }

  _createRain() {
    // Lightweight GPU-animated rain streaks (single LineSegments draw call around camera!)
    const count = 2600;
    const positions = new Float32Array(count * 2 * 3);
    const seeds = new Float32Array(count * 2);
    const spread = 85;
    const height = 58;
    for (let i = 0; i < count; i++) {
      const x = (Math.random() - 0.5) * spread;
      const y = Math.random() * height;
      const z = (Math.random() - 0.5) * spread;
      const len = 1.05 + Math.random() * 0.75;
      const i6 = i * 6;
      positions[i6] = x;
      positions[i6 + 1] = y;
      positions[i6 + 2] = z;
      positions[i6 + 3] = x + 0.08;
      positions[i6 + 4] = y - len;
      positions[i6 + 5] = z + 0.06;
      seeds[i * 2] = Math.random();
      seeds[i * 2 + 1] = seeds[i * 2];
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(positions, 3));
    geo.setAttribute('aSeed', new THREE.BufferAttribute(seeds, 1));

    this.rainUniforms = {
      uTime: { value: 0 },
      uCenter: { value: new THREE.Vector3() },
      uOpacity: { value: 0.0 },
      uSpread: { value: spread },
      uHeight: { value: height },
    };

    const mat = new THREE.ShaderMaterial({
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
      uniforms: this.rainUniforms,
      vertexShader: /* glsl */ `
        attribute float aSeed;
        uniform float uTime;
        uniform vec3 uCenter;
        uniform float uSpread;
        uniform float uHeight;
        varying float vAlpha;
        void main() {
          vec3 p = position;
          float speed = 28.0 + aSeed * 12.0;
          p.y = mod(p.y - uTime * speed, uHeight);
          // Wrap smoothly around camera XZ
          p.x = mod(p.x - uCenter.x + uSpread * 0.5, uSpread) - uSpread * 0.5 + uCenter.x;
          p.z = mod(p.z - uCenter.z + uSpread * 0.5, uSpread) - uSpread * 0.5 + uCenter.z;
          p.y += max(0.0, uCenter.y - 10.0);
          float d = length(p.xz - uCenter.xz) / (uSpread * 0.5);
          vAlpha = (1.0 - smoothstep(0.45, 1.0, d)) * smoothstep(0.0, 2.0, p.y);
          gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.0);
        }
      `,
      fragmentShader: /* glsl */ `
        uniform float uOpacity;
        varying float vAlpha;
        void main() {
          gl_FragColor = vec4(0.72, 0.82, 1.0, vAlpha * uOpacity * 0.42);
        }
      `,
    });

    this.rainMesh = new THREE.LineSegments(geo, mat);
    this.rainMesh.frustumCulled = false;
    this.rainMesh.visible = false;
    this.scene.add(this.rainMesh);
  }

  get currentMode() {
    return WEATHER_MODES[this.modeIndex];
  }

  applyMode(index) {
    this.modeIndex = ((index % WEATHER_MODES.length) + WEATHER_MODES.length) % WEATHER_MODES.length;
    const m = this.currentMode;

    this.skyUniforms.uZenith.value.copy(m.skyZenith);
    this.skyUniforms.uMid.value.copy(m.skyMid);
    this.skyUniforms.uHorizon.value.copy(m.skyHorizon);
    this.skyUniforms.uCityGlow.value.copy(m.cityGlow);
    this.skyUniforms.uStars.value = m.stars;

    if (!this.scene.fog) {
      this.scene.fog = new THREE.FogExp2(m.fogColor.getHex(), m.fogDensity);
    } else {
      this.scene.fog.color.copy(m.fogColor);
      this.scene.fog.density = m.fogDensity + (this.raining ? 0.00055 : 0);
    }
    this.scene.background = m.fogColor.clone();

    this.ambient.color.copy(m.ambientColor);
    this.ambient.intensity = m.ambientIntensity;
    this.hemi.color.copy(m.hemiSky);
    this.hemi.groundColor.copy(m.hemiGround);
    this.hemi.intensity = m.hemiIntensity;
    this.dirLight.color.copy(m.dirColor);
    this.dirLight.intensity = m.dirIntensity;
    this.dirLight.position.copy(m.dirPos);

    const neonScale = m.id === 'day' ? 0.22 : m.id === 'sunset' ? 0.65 : m.id === 'night' ? 1.25 : 1.0;
    for (const pl of this.neonLights) {
      pl.intensity = pl.userData.baseIntensity * neonScale;
    }

    this.renderer.toneMappingExposure = m.exposure;
    this.wetness = this.raining ? Math.max(m.wetness, 0.94) : m.wetness;
    return m;
  }

  cycleTimeOfDay() {
    return this.applyMode(this.modeIndex + 1);
  }

  setRainImmediate(on) {
    this.raining = !!on;
    this.rainIntensity = this.raining ? 1.0 : 0.0;
    this.rainMesh.visible = this.raining;
    this.rainUniforms.uOpacity.value = this.rainIntensity;
    this.applyMode(this.modeIndex);
  }

  toggleRain() {
    this.raining = !this.raining;
    this.applyMode(this.modeIndex);
    return this.raining;
  }

  update(t, dt, cameraPos) {
    this.skyUniforms.uTime.value = t;
    this.skyMesh.position.set(cameraPos.x, 0, cameraPos.z);

    // Subtle organic shimmer on Times Square neon canyon lights (as billboards animate!)
    const m = this.currentMode;
    const neonScale = m.id === 'day' ? 0.22 : m.id === 'sunset' ? 0.65 : m.id === 'night' ? 1.25 : 1.0;
    for (let i = 0; i < this.neonLights.length; i++) {
      const pl = this.neonLights[i];
      const pulse = 0.9 + 0.14 * Math.sin(t * (1.3 + i * 0.27) + i * 1.9);
      pl.intensity = pl.userData.baseIntensity * neonScale * pulse;
    }

    // Smooth rain fade in/out
    const targetRain = this.raining ? 1.0 : 0.0;
    this.rainIntensity += (targetRain - this.rainIntensity) * Math.min(1, dt * 2.5);
    this.rainMesh.visible = this.rainIntensity > 0.01;
    if (this.rainMesh.visible) {
      this.rainUniforms.uTime.value = t;
      this.rainUniforms.uCenter.value.copy(cameraPos);
      this.rainUniforms.uOpacity.value = this.rainIntensity;
    }
    const targetWet = this.raining ? 0.95 : m.wetness;
    this.wetness += (targetWet - this.wetness) * Math.min(1, dt * 1.8);
  }
}

import * as THREE from 'three';
import { STREETS_META } from '../data/timesSquareMap.js';

function createAsphaltTexture() {
  const S = 512;
  const c = document.createElement('canvas');
  c.width = S;
  c.height = S;
  const ctx = c.getContext('2d');

  ctx.fillStyle = '#1b1d22';
  ctx.fillRect(0, 0, S, S);

  // Subtle aggregate speckle & patched tar seams
  let seed = 4219;
  const rand = () => {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    return seed / 4294967296;
  };
  for (let i = 0; i < 16000; i++) {
    const x = rand() * S;
    const y = rand() * S;
    const v = 18 + Math.floor(rand() * 26);
    ctx.fillStyle = `rgb(${v},${v + 1},${v + 3})`;
    ctx.fillRect(x, y, 2, 2);
  }
  // Subtle tar crack lines
  ctx.strokeStyle = 'rgba(8,9,12,0.55)';
  ctx.lineWidth = 1.5;
  for (let i = 0; i < 14; i++) {
    ctx.beginPath();
    let x = rand() * S, y = rand() * S;
    ctx.moveTo(x, y);
    for (let s = 0; s < 5; s++) {
      x += (rand() - 0.5) * 60;
      y += (rand() - 0.5) * 60;
      ctx.lineTo(x, y);
    }
    ctx.stroke();
  }

  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(68, 74);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}

function createSnohettaPlazaTexture() {
  // Snøhetta's signature two-tone charcoal granite concrete with subtle metallic light-catching discs!
  const S = 512;
  const c = document.createElement('canvas');
  c.width = S;
  c.height = S;
  const ctx = c.getContext('2d');

  ctx.fillStyle = '#2d3038';
  ctx.fillRect(0, 0, S, S);

  // Granite paver grid seams
  ctx.strokeStyle = 'rgba(18, 20, 26, 0.55)';
  ctx.lineWidth = 2;
  const step = 64;
  for (let i = 0; i <= S; i += step) {
    ctx.beginPath(); ctx.moveTo(i, 0); ctx.lineTo(i, S); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, i); ctx.lineTo(S, i); ctx.stroke();
  }

  let seed = 8831;
  const rand = () => {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    return seed / 4294967296;
  };
  // Subtle two-tone paver variance
  for (let gx = 0; gx < S; gx += step) {
    for (let gy = 0; gy < S; gy += step) {
      const shade = 38 + Math.floor(rand() * 14);
      ctx.fillStyle = `rgba(${shade},${shade + 2},${shade + 6},0.45)`;
      ctx.fillRect(gx + 2, gy + 2, step - 4, step - 4);
    }
  }
  // Fine granite grain
  for (let i = 0; i < 6500; i++) {
    const v = 35 + Math.floor(rand() * 32);
    ctx.fillStyle = `rgb(${v},${v + 1},${v + 4})`;
    ctx.fillRect(rand() * S, rand() * S, 2, 2);
  }
  // Snøhetta's famous embedded nickel-steel light-catching discs!
  for (let i = 0; i < 160; i++) {
    const x = rand() * S;
    const y = rand() * S;
    ctx.fillStyle = rand() < 0.5 ? 'rgba(210,220,235,0.45)' : 'rgba(240,210,165,0.38)';
    ctx.beginPath();
    ctx.arc(x, y, 1.8 + rand() * 1.4, 0, Math.PI * 2);
    ctx.fill();
  }

  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(0.14, 0.14); // World-space scale when used on ShapeGeometry
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}

function createSidewalkTexture() {
  const S = 256;
  const c = document.createElement('canvas');
  c.width = S;
  c.height = S;
  const ctx = c.getContext('2d');
  ctx.fillStyle = '#4a4d54';
  ctx.fillRect(0, 0, S, S);

  let seed = 1337;
  const rand = () => {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    return seed / 4294967296;
  };
  for (let i = 0; i < 4500; i++) {
    const v = 58 + Math.floor(rand() * 28);
    ctx.fillStyle = `rgb(${v},${v},${v + 2})`;
    ctx.fillRect(rand() * S, rand() * S, 2, 2);
  }
  // NYC 5-foot sidewalk concrete expansion joints
  ctx.strokeStyle = 'rgba(20,22,26,0.6)';
  ctx.lineWidth = 2;
  for (let i = 0; i <= S; i += 64) {
    ctx.beginPath(); ctx.moveTo(i, 0); ctx.lineTo(i, S); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, i); ctx.lineTo(S, i); ctx.stroke();
  }

  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}

function injectWetNeonShader(material, uniforms, isPlaza = false) {
  material.onBeforeCompile = (shader) => {
    shader.uniforms.uTime = uniforms.uTime;
    shader.uniforms.uWetness = uniforms.uWetness;
    shader.uniforms.uRain = uniforms.uRain;
    shader.uniforms.uNeonScale = uniforms.uNeonScale;

    shader.vertexShader = shader.vertexShader
      .replace(
        '#include <common>',
        `#include <common>
         varying vec3 vWorldPos;`
      )
      .replace(
        '#include <worldpos_vertex>',
        `#include <worldpos_vertex>
         vWorldPos = (modelMatrix * vec4(transformed, 1.0)).xyz;`
      );

    shader.fragmentShader = shader.fragmentShader
      .replace(
        '#include <common>',
        `#include <common>
         uniform float uTime;
         uniform float uWetness;
         uniform float uRain;
         uniform float uNeonScale;
         varying vec3 vWorldPos;

         float gHash(vec2 p) {
           p = fract(p * vec2(127.1, 311.7));
           p += dot(p, p + 34.5);
           return fract(p.x * p.y);
         }
         float gNoise(vec2 p) {
           vec2 i = floor(p);
           vec2 f = fract(p);
           f = f * f * (3.0 - 2.0 * f);
           return mix(
             mix(gHash(i), gHash(i + vec2(1.0, 0.0)), f.x),
             mix(gHash(i + vec2(0.0, 1.0)), gHash(i + vec2(1.0, 1.0)), f.x),
             f.y
           );
         }

         // Sum vibrant wet-street billboard reflection pools right below real Times Square landmarks!
         vec3 timesSquareNeonReflections(vec2 p, vec3 viewDir, float puddle) {
           // Stretch slightly along view ray on wet ground for authentic anisotropic sheen!
           vec2 q = p + viewDir.xz * (2.5 + 3.5 * puddle);
           vec3 sum = vec3(0.0);

           // 1. TKTS Red Steps & Two Times Square (Duffy Square ruby-red/crimson)
           float dTkts = length((q - vec2(-17.0, -166.0)) * vec2(0.038, 0.022));
           sum += vec3(1.5, 0.09, 0.22) * exp(-dTkts * dTkts * 1.4);

           // 2. 20 Times Square & TSX Broadway (46-47th East: cyan + magenta)
           float dTsx = length((q - vec2(12.0, -168.0)) * vec2(0.032, 0.022));
           float pulse1 = 0.5 + 0.5 * sin(uTime * 0.9);
           sum += mix(vec3(0.1, 0.78, 1.4), vec3(1.2, 0.2, 0.9), pulse1) * exp(-dTsx * dTsx * 1.4);

           // 3. Marriott Marquis Mega-Screen & 1540 Broadway (45-46th Bowtie core)
           float dMar = length((q - vec2(-12.0, -70.0)) * vec2(0.026, 0.017));
           float pulse2 = 0.5 + 0.5 * sin(uTime * 0.65 + 1.2);
           sum += mix(vec3(0.15, 0.55, 1.35), vec3(1.25, 0.62, 0.18), pulse2) * exp(-dMar * dMar * 1.3);

           float d1540 = length((q - vec2(13.0, -68.0)) * vec2(0.032, 0.020));
           sum += vec3(1.3, 0.35, 0.75) * exp(-d1540 * d1540 * 1.4);

           // 4. 44th-45th One Astor / Lion King / 1530 Broadway (warm amber-gold + magenta)
           float dAstor = length((q - vec2(4.0, 14.0)) * vec2(0.028, 0.018));
           sum += vec3(1.35, 0.72, 0.12) * exp(-dAstor * dAstor * 1.35);

           // 5. 43rd-44th Paramount / ABC / Armed Forces (red-white-blue & cyan)
           float d43 = length((q - vec2(12.0, 96.0)) * vec2(0.028, 0.018));
           sum += vec3(0.32, 0.75, 1.3) * exp(-d43 * d43 * 1.4);

           // 6. Nasdaq Cylindrical Tower (4 Times Square: unmistakable electric cyan-blue!)
           float dNasdaq = length((q - vec2(42.0, 142.0)) * vec2(0.026, 0.022));
           sum += vec3(0.08, 0.72, 1.55) * exp(-dNasdaq * dNasdaq * 1.35);

           // 7. One Times Square & 3 Times Square (42nd-43rd: hot crimson/gold/cyan)
           float dOne = length((q - vec2(18.0, 152.0)) * vec2(0.028, 0.020));
           float pulse3 = 0.5 + 0.5 * sin(uTime * 1.1 + 2.4);
           sum += mix(vec3(1.4, 0.18, 0.45), vec3(1.35, 0.85, 0.18), pulse3) * exp(-dOne * dOne * 1.3);

           float dThree = length((q - vec2(-4.0, 178.0)) * vec2(0.030, 0.022));
           sum += vec3(1.15, 0.55, 0.15) * exp(-dThree * dThree * 1.45);

           // Subtle shimmer ripple along wet asphalt
           float ripple = 0.86 + 0.14 * sin(p.x * 2.1 + p.y * 1.3 + uTime * 2.2);
           return sum * ripple;
         }`
      )
      .replace(
        '#include <roughnessmap_fragment>',
        `#include <roughnessmap_fragment>
         float nPuddle = gNoise(vWorldPos.xz * 0.085) * 0.65 + gNoise(vWorldPos.xz * 0.24 + 7.3) * 0.35;
         float puddleMask = smoothstep(0.42, 0.72, nPuddle) * uWetness;
         // Raindrop ripple shimmer inside puddles
         float rainWave = 0.0;
         if (uRain > 0.02) {
           vec2 rCell = fract(vWorldPos.xz * 1.15) - 0.5;
           float rSeed = gHash(floor(vWorldPos.xz * 1.15));
           float rPhase = fract(uTime * 1.9 + rSeed);
           float ring = abs(length(rCell) - rPhase * 0.46);
           rainWave = (1.0 - smoothstep(0.0, 0.055, ring)) * (1.0 - rPhase) * uRain * puddleMask;
         }
         float baseWetRough = ${isPlaza ? 'mix(0.68, 0.22, uWetness)' : 'mix(0.82, 0.28, uWetness)'};
         roughnessFactor = mix(baseWetRough, 0.045, puddleMask) + rainWave * 0.18;
         // Darken damp asphalt/granite physically (water absorption)
         diffuseColor.rgb *= mix(1.0, 0.62, uWetness * (0.45 + 0.55 * puddleMask));`
      )
      .replace(
        '#include <emissivemap_fragment>',
        `#include <emissivemap_fragment>
         vec3 vDir = normalize(cameraPosition - vWorldPos);
         float fres = pow(1.0 - max(dot(vDir, vec3(0.0, 1.0, 0.0)), 0.0), 3.4);
         // High-contrast wet puddle sheen: dry/rough patches stay dark charcoal granite, glossy puddles catch vivid neon streaks!
         float streakNoise = 0.55 + 0.45 * gNoise(vec2(vWorldPos.x * 0.45, vWorldPos.z * 0.14));
         float reflMask = uWetness * (0.04 + 0.68 * puddleMask * streakNoise) * (0.22 + 1.15 * fres);
         vec3 neonBounce = timesSquareNeonReflections(vWorldPos.xz, vDir, puddleMask);
         totalEmissiveRadiance += neonBounce * reflMask * uNeonScale * ${isPlaza ? '0.28' : '0.46'};`
      );
  };
}

export function buildGroundAndStreets(scene) {
  const group = new THREE.Group();
  group.name = 'GroundAndStreets';

  const shaderUniforms = {
    uTime: { value: 0 },
    uWetness: { value: 0.78 },
    uRain: { value: 0.0 },
    uNeonScale: { value: 1.0 },
  };

  // 1. Main wet Manhattan asphalt plane (y = 0)
  const asphaltTex = createAsphaltTexture();
  const asphaltMat = new THREE.MeshStandardMaterial({
    map: asphaltTex,
    roughness: 0.55,
    metalness: 0.15,
    envMapIntensity: 1.4,
  });
  injectWetNeonShader(asphaltMat, shaderUniforms, false);

  const asphaltGeo = new THREE.PlaneGeometry(760, 820);
  asphaltGeo.rotateX(-Math.PI / 2);
  const asphaltMesh = new THREE.Mesh(asphaltGeo, asphaltMat);
  asphaltMesh.position.set(0, 0, -10);
  asphaltMesh.receiveShadow = true;
  group.add(asphaltMesh);

  // 2. Raised concrete sidewalks for city blocks (cut cleanly between streets so roads stay at y = 0!)
  const sidewalkTex = createSidewalkTexture();
  const sidewalkMat = new THREE.MeshStandardMaterial({
    map: sidewalkTex,
    roughness: 0.75,
    metalness: 0.05,
    envMapIntensity: 0.85,
  });
  injectWetNeonShader(sidewalkMat, shaderUniforms, true);

  const curbMat = new THREE.MeshStandardMaterial({
    color: 0x62666e,
    roughness: 0.72,
    metalness: 0.12,
  });

  // Cross street Z bounds from STREETS_META (sorted north-to-south)
  const sts = STREETS_META.crossStreets; // 48..41
  const streetBands = sts.map((s) => ({
    num: s.num,
    z0: s.z - s.width * 0.5,
    z1: s.z + s.width * 0.5,
    z: s.z,
    w: s.width,
    oneway: s.oneway,
  }));

  // Avenue X bands (8th, 7th, 6th)
  const av8 = STREETS_META.avenues['8th'];
  const av7 = STREETS_META.avenues['7th'];
  const av6 = STREETS_META.avenues['6th'];

  const xBlocks = [
    [-335, av8.x - av8.width * 0.5],
    [av8.x + av8.width * 0.5, av7.x - av7.width * 0.5],
    [av7.x + av7.width * 0.5, av6.x - av6.width * 0.5],
    [av6.x + av6.width * 0.5, 335],
  ];

  // Build raised sidewalk slabs between every consecutive pair of cross streets!
  const swHeight = 0.16;
  const swGeos = [];
  const addBlockSlab = (x0, x1, z0, z1) => {
    const w = x1 - x0;
    const d = z1 - z0;
    if (w < 2 || d < 2) return;
    const g = new THREE.BoxGeometry(w, swHeight, d);
    // Scale UVs to world meters (~4m per concrete tile repeat)
    const uv = g.attributes.uv;
    const norm = g.attributes.normal;
    for (let i = 0; i < uv.count; i++) {
      if (Math.abs(norm.getY(i)) > 0.5) {
        uv.setXY(i, uv.getX(i) * (w / 4.8), uv.getY(i) * (d / 4.8));
      }
    }
    g.translate((x0 + x1) * 0.5, swHeight * 0.5, (z0 + z1) * 0.5);
    swGeos.push(g);
  };

  // Z spans between cross streets (plus north of 48th and south of 41st)
  const zSpans = [
    [-355, streetBands[0].z0], // North of 48th
  ];
  for (let i = 0; i < streetBands.length - 1; i++) {
    zSpans.push([streetBands[i].z1, streetBands[i + 1].z0]);
  }
  zSpans.push([streetBands[streetBands.length - 1].z1, 355]); // South of 41st

  for (let zi = 0; zi < zSpans.length; zi++) {
    const [z0, z1] = zSpans[zi];
    const zMid = (z0 + z1) * 0.5;
    for (let xi = 0; xi < xBlocks.length; xi++) {
      let [x0, x1] = xBlocks[xi];
      // Note: Broadway north of 47th (z < -191) and south of 42nd (z > +213) cuts through west/east block as a motor road!
      // Carve clean road gap for Broadway motor traffic north of 47th (between 47th and 49th around X = -53..-65)
      if (xi === 1 && zMid < -191) {
        const bwCenter = -47.0 + ((zMid - (-191.1)) / (-78.5)) * (-13.0);
        addBlockSlab(x0, bwCenter - 6.2, z0, z1);
        addBlockSlab(bwCenter + 6.2, x1, z0, z1);
        continue;
      }
      // Carve road gap for Broadway south of 42nd (around X = +54..+76)
      if (xi === 2 && zMid > 213) {
        const bwCenter = 53.3 + ((zMid - 213.5) / 84.6) * 23.2;
        addBlockSlab(x0, bwCenter - 6.5, z0, z1);
        addBlockSlab(bwCenter + 6.5, x1, z0, z1);
        continue;
      }
      addBlockSlab(x0, x1, z0, z1);
    }
  }

  // Merge sidewalk boxes into a single draw call!
  const mergedSw = mergeSimpleGeos(swGeos);
  const swMesh = new THREE.Mesh(mergedSw, sidewalkMat);
  swMesh.receiveShadow = true;
  group.add(swMesh);

  // 3. Snøhetta Broadway Pedestrian Plazas (signature dark granite with embedded metallic discs, sitting cleanly at y = +0.165m!)
  const plazaTex = createSnohettaPlazaTexture();
  const plazaMat = new THREE.MeshStandardMaterial({
    map: plazaTex,
    roughness: 0.45,
    metalness: 0.25,
    envMapIntensity: 1.35,
  });
  injectWetNeonShader(plazaMat, shaderUniforms, true);

  // Exact Snøhetta Bowtie Plaza footprints (between 7th Ave curb and Broadway building fronts!)
  const plazaPolys = [
    // Duffy Square & Broadway Plaza (46th to 47th, West of 7th Ave)
    [[-44, -185.6], [-5.5, -185.6], [-5.5, -117.2], [-34, -117.2]],
    // 45th to 46th Broadway Plaza (West of 7th Ave, facing Marriott Marquis, includes Max Neuhaus Hum!)
    [[-34, -105.8], [-5.5, -105.8], [-5.5, -37.2], [-21, -37.2]],
    // 44th to 45th Broadway Plaza (East of 7th Ave, facing 1530 Broadway)
    [[11.1, -25.6], [26, -25.6], [34, 42.9], [11.1, 42.9]],
    // 43rd to 44th Broadway Plaza (East of 7th Ave, Armed Forces Recruiting Station)
    [[11.1, 53.8], [34, 53.8], [46, 122.6], [11.1, 122.6]],
    // 42nd to 43rd Broadway Plaza (East of 7th Ave, NYPD Substation & One Times Square)
    [[11.1, 133.5], [48, 133.5], [56, 204.2], [11.1, 204.2]],
  ];

  const plazaGeos = [];
  for (const poly of plazaPolys) {
    const shape = new THREE.Shape();
    shape.moveTo(poly[0][0], -poly[0][1]);
    for (let i = 1; i < poly.length; i++) {
      shape.lineTo(poly[i][0], -poly[i][1]);
    }
    shape.closePath();
    const g = new THREE.ShapeGeometry(shape);
    g.rotateX(-Math.PI / 2);
    g.translate(0, 0.168, 0);
    plazaGeos.push(g);
  }
  const plazaMesh = new THREE.Mesh(mergeSimpleGeos(plazaGeos), plazaMat);
  plazaMesh.receiveShadow = true;
  group.add(plazaMesh);

  // 4. Crisp NYC Street Markings (Zebra Crosswalks, STOP bars, Lane Dashes, 42nd St Double Yellow, Bike Lanes!)
  const whitePaintMat = new THREE.MeshStandardMaterial({
    color: 0xdcdde2,
    roughness: 0.65,
    metalness: 0.05,
    polygonOffset: true,
    polygonOffsetFactor: -2,
  });
  const yellowPaintMat = new THREE.MeshStandardMaterial({
    color: 0xe6a817,
    roughness: 0.62,
    metalness: 0.05,
    polygonOffset: true,
    polygonOffsetFactor: -2,
  });
  const greenBikeMat = new THREE.MeshStandardMaterial({
    color: 0x1d6d43,
    roughness: 0.68,
    metalness: 0.05,
    polygonOffset: true,
    polygonOffsetFactor: -1,
  });

  const whiteGeos = [];
  const yellowGeos = [];
  const greenGeos = [];

  const addStripe = (arr, cx, cz, w, d, y = 0.018) => {
    const g = new THREE.PlaneGeometry(w, d);
    g.rotateX(-Math.PI / 2);
    g.translate(cx, y, cz);
    arr.push(g);
  };

  // Avenue markings (7th Ave, 6th Ave, 8th Ave)
  const aveList = [av8, av7, av6];
  for (const av of aveList) {
    const ax = av.x;
    const hw = av.width * 0.5;
    // 3 dashed lane dividers creating 4 lanes along each avenue!
    const laneOffsets = [-hw * 0.5, 0, hw * 0.5];
    for (const sBand of zSpans) {
      const zStart = sBand[0] + 6.5;
      const zEnd = sBand[1] - 6.5;
      if (zEnd <= zStart) continue;
      for (const lo of laneOffsets) {
        for (let z = zStart; z < zEnd - 2; z += 7.2) {
          addStripe(whiteGeos, ax + lo, z + 1.5, 0.16, 3.0);
        }
      }
      // Solid curb edge lines
      addStripe(whiteGeos, ax - hw + 0.45, (sBand[0] + sBand[1]) * 0.5, 0.14, sBand[1] - sBand[0]);
      addStripe(whiteGeos, ax + hw - 0.45, (sBand[0] + sBand[1]) * 0.5, 0.14, sBand[1] - sBand[0]);

      // Green NYC bike lane on 6th & 8th Avenues
      if (av !== av7) {
        addStripe(greenGeos, ax - hw + 1.3, (sBand[0] + sBand[1]) * 0.5, 1.5, sBand[1] - sBand[0], 0.014);
      }
    }

    // Zebra Crosswalks + STOP bars at EVERY cross street intersection!
    for (const sb of streetBands) {
      // North & South avenue crosswalks (bars run along Z across X)
      for (const cz of [sb.z0 - 2.3, sb.z1 + 2.3]) {
        for (let bx = ax - hw + 1.1; bx <= ax + hw - 1.1; bx += 1.45) {
          addStripe(whiteGeos, bx, cz, 0.68, 3.4);
        }
      }
      // Stop bar upstream of crosswalk according to one-way avenue direction
      const stopZ = av.oneway > 0 ? sb.z0 - 5.2 : sb.z1 + 5.2;
      addStripe(whiteGeos, ax, stopZ, av.width - 1.4, 0.55);

      // East & West cross-street crosswalks (bars run along X across Z)
      for (const cx of [ax - hw - 2.3, ax + hw + 2.3]) {
        for (let bz = sb.z0 + 0.9; bz <= sb.z1 - 0.9; bz += 1.35) {
          addStripe(whiteGeos, cx, bz, 3.4, 0.64);
        }
      }
    }
  }

  // Cross-street lane markings (41st-48th St)
  for (const sb of streetBands) {
    for (let xi = 0; xi < xBlocks.length; xi++) {
      const [x0, x1] = xBlocks[xi];
      const len = x1 - x0;
      if (len < 12) continue;
      if (sb.num === 42) {
        // Iconic 42nd Street DOUBLE YELLOW CENTERLINE (two-way crosstown arterial!)
        const midX = (x0 + x1) * 0.5;
        addStripe(yellowGeos, midX, sb.z - 0.18, len - 9.0, 0.16);
        addStripe(yellowGeos, midX, sb.z + 0.18, len - 9.0, 0.16);
        // White dashed lane splitters on both eastbound & westbound sides
        for (let x = x0 + 6; x < x1 - 8; x += 7.2) {
          addStripe(whiteGeos, x + 1.5, sb.z - 4.4, 3.0, 0.15);
          addStripe(whiteGeos, x + 1.5, sb.z + 4.4, 3.0, 0.15);
        }
      } else {
        // Standard one-way Manhattan cross street (2 lanes separated by white dashes)
        for (let x = x0 + 6; x < x1 - 8; x += 7.2) {
          addStripe(whiteGeos, x + 1.5, sb.z, 2.8, 0.15);
        }
      }
    }
  }

  group.add(new THREE.Mesh(mergeSimpleGeos(whiteGeos), whitePaintMat));
  group.add(new THREE.Mesh(mergeSimpleGeos(yellowGeos), yellowPaintMat));
  if (greenGeos.length > 0) {
    group.add(new THREE.Mesh(mergeSimpleGeos(greenGeos), greenBikeMat));
  }

  // 5. Max Neuhaus's "Times Square" Subway Grate Sound Installation at (-6.8, -90.0)!
  // Authentic steel ventilation grate inlaid into the 45th-46th pedestrian island
  const grateMat = new THREE.MeshStandardMaterial({
    color: 0x3b4048,
    roughness: 0.42,
    metalness: 0.85,
  });
  const grateGroup = new THREE.Group();
  grateGroup.position.set(-6.8, 0.175, -90.0);
  const grateBase = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.02, 5.2), new THREE.MeshStandardMaterial({ color: 0x08090c, roughness: 0.9 }));
  grateGroup.add(grateBase);
  for (let gz = -2.4; gz <= 2.4; gz += 0.18) {
    const bar = new THREE.Mesh(new THREE.BoxGeometry(2.1, 0.03, 0.05), grateMat);
    bar.position.set(0, 0.015, gz);
    grateGroup.add(bar);
  }
  group.add(grateGroup);

  // Subtle NYC ConEd manhole covers along 7th Ave & cross streets (instanced!)
  const mhGeo = new THREE.CylinderGeometry(0.42, 0.42, 0.02, 14);
  const mhMat = new THREE.MeshStandardMaterial({ color: 0x2f3238, roughness: 0.55, metalness: 0.78 });
  const mhSpots = [
    [0.5, -145], [5.2, -92], [1.2, -55], [4.8, -8], [0.8, 35],
    [5.0, 82], [1.4, 152], [4.5, 190], [-18, 212], [28, 215],
    [-22, -111], [24, -111], [-22, -31], [26, 48], [-18, 128],
  ];
  const mhMesh = new THREE.InstancedMesh(mhGeo, mhMat, mhSpots.length);
  const dummy = new THREE.Object3D();
  mhSpots.forEach(([x, z], i) => {
    dummy.position.set(x, 0.012, z);
    dummy.updateMatrix();
    mhMesh.setMatrixAt(i, dummy.matrix);
  });
  mhMesh.instanceMatrix.needsUpdate = true;
  group.add(mhMesh);

  scene.add(group);

  return {
    group,
    curbMat,
    update(t, wetness, rainIntensity, neonScale) {
      shaderUniforms.uTime.value = t;
      shaderUniforms.uWetness.value = wetness;
      shaderUniforms.uRain.value = rainIntensity;
      shaderUniforms.uNeonScale.value = neonScale;
    },
  };
}

export function mergeSimpleGeos(geos) {
  let totalVerts = 0;
  let totalIdx = 0;
  for (const g of geos) {
    totalVerts += g.attributes.position.count;
    totalIdx += g.index ? g.index.count : g.attributes.position.count;
  }
  const positions = new Float32Array(totalVerts * 3);
  const normals = new Float32Array(totalVerts * 3);
  const uvs = new Float32Array(totalVerts * 2);
  const indices = new Uint32Array(totalIdx);

  let vOff = 0;
  let iOff = 0;
  for (const g of geos) {
    const pos = g.attributes.position;
    const norm = g.attributes.normal;
    const uv = g.attributes.uv;
    positions.set(pos.array, vOff * 3);
    if (norm) normals.set(norm.array, vOff * 3);
    if (uv) uvs.set(uv.array, vOff * 2);
    if (g.index) {
      const arr = g.index.array;
      for (let i = 0; i < arr.length; i++) {
        indices[iOff + i] = arr[i] + vOff;
      }
      iOff += arr.length;
    } else {
      for (let i = 0; i < pos.count; i++) {
        indices[iOff + i] = vOff + i;
      }
      iOff += pos.count;
    }
    vOff += pos.count;
    g.dispose();
  }

  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.BufferAttribute(positions, 3));
  out.setAttribute('normal', new THREE.BufferAttribute(normals, 3));
  out.setAttribute('uv', new THREE.BufferAttribute(uvs, 2));
  out.setIndex(new THREE.BufferAttribute(indices, 1));
  out.computeBoundingSphere();
  return out;
}

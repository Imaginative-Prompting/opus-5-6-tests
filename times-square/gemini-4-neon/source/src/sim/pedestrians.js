import * as THREE from 'three';
import { getTktsWalkHeight } from '../world/heroLandmarks.js';
import { STREETS_META } from '../data/timesSquareMap.js';

/**
 * Builds a smooth, sculpted articulated humanoid BufferGeometry with per-vertex part IDs & joint pivots
 * so 430+ realistic, diverse, walking / sitting (with bent knees!) / selfie-taking New Yorkers
 * render in ONE InstancedMesh draw call!
 *
 * Part IDs (aPart):
 *   0 = Torso / Sculpted Coat & Shoulders
 *   1 = Rounded Head & Neck (Skin)
 *   2 = Hair / Knit Beanie
 *   3 = Left Arm (pivot at shoulder)
 *   4 = Right Arm (pivot at shoulder)
 *   5 = Left Thigh (pivot at hip)
 *   6 = Right Thigh (pivot at hip)
 *   7 = Smartphone in right hand (glows when phoneHold > 0.5!)
 *   8 = Left Shin & Shoe (bends naturally at knee when sitting on TKTS steps!)
 *   9 = Right Shin & Shoe (bends naturally at knee when sitting on TKTS steps!)
 *  10 = Scarf / Collar Accent
 */
function buildArticulatedHumanGeometry() {
  const parts = [];
  const addPart = (geo, tx, ty, tz, partId, px, py, pz, sx = 1, sy = 1, sz = 1) => {
    const g = geo.index ? geo.toNonIndexed() : geo;
    if (sx !== 1 || sy !== 1 || sz !== 1) g.scale(sx, sy, sz);
    g.translate(tx, ty, tz);
    const count = g.attributes.position.count;
    const partArr = new Float32Array(count).fill(partId);
    const pivArr = new Float32Array(count * 3);
    for (let i = 0; i < count; i++) {
      pivArr[i * 3] = px;
      pivArr[i * 3 + 1] = py;
      pivArr[i * 3 + 2] = pz;
    }
    g.setAttribute('aPart', new THREE.BufferAttribute(partArr, 1));
    g.setAttribute('aPivot', new THREE.BufferAttribute(pivArr, 3));
    parts.push(g);
  };

  // Sculpted tapered NYC coat/jacket torso (chest to upper hip, y = 0.78..1.42)
  addPart(new THREE.CylinderGeometry(0.19, 0.22, 0.64, 8), 0, 1.10, 0, 0, 0, 1.10, 0, 1.05, 1.0, 0.68);
  // Rounded shoulder cap
  addPart(new THREE.SphereGeometry(0.20, 8, 5), 0, 1.38, 0, 0, 0, 1.38, 0, 1.24, 0.48, 0.68);
  // Cozy NYC winter scarf wrapped HORIZONTALLY around the neck!
  const scarfGeo = new THREE.TorusGeometry(0.102, 0.036, 5, 10);
  scarfGeo.rotateX(Math.PI * 0.5);
  addPart(scarfGeo, 0, 1.44, 0, 10, 0, 1.44, 0, 1.0, 1.0, 1.0);

  // Smooth Neck & Ellipsoid Head (skin)
  addPart(new THREE.CylinderGeometry(0.055, 0.062, 0.09, 7), 0, 1.48, 0, 1, 0, 1.48, 0);
  addPart(new THREE.SphereGeometry(0.112, 8, 6), 0, 1.61, 0.01, 1, 0, 1.61, 0, 0.92, 1.08, 0.98);
  // Sculpted Hair / Beanie cap sitting cleanly over top/back of skull
  addPart(new THREE.SphereGeometry(0.118, 8, 5, 0, Math.PI * 2, 0, Math.PI * 0.56), 0, 1.63, -0.008, 2, 0, 1.63, 0, 0.96, 1.04, 1.02);

  // Tapered Cylindrical Arms + Rounded Shoulder Joint + Hands (pivoted cleanly at shoulders y = 1.36)
  addPart(new THREE.SphereGeometry(0.062, 6, 5), -0.24, 1.36, 0, 3, -0.24, 1.36, 0);
  addPart(new THREE.CylinderGeometry(0.056, 0.044, 0.52, 6), -0.24, 1.11, 0, 3, -0.24, 1.36, 0);
  addPart(new THREE.SphereGeometry(0.046, 6, 5), -0.24, 0.85, 0, 1, -0.24, 1.36, 0); // left hand
  addPart(new THREE.SphereGeometry(0.062, 6, 5), 0.24, 1.36, 0, 4, 0.24, 1.36, 0);
  addPart(new THREE.CylinderGeometry(0.056, 0.044, 0.52, 6), 0.24, 1.11, 0, 4, 0.24, 1.36, 0);
  addPart(new THREE.SphereGeometry(0.046, 6, 5), 0.24, 0.85, 0, 4, 0.24, 1.36, 0); // right hand

  // Tiny glowing smartphone held in right hand when photographing Times Square!
  addPart(new THREE.BoxGeometry(0.072, 0.13, 0.018), 0.24, 0.82, 0.08, 7, 0.24, 1.36, 0);

  // Sculpted Two-Segment Legs (Thighs y=0.45..0.84, Shins y=0.08..0.46, Shoes y=0..0.09)
  addPart(new THREE.CylinderGeometry(0.076, 0.062, 0.40, 6), -0.105, 0.64, 0, 5, -0.105, 0.84, 0);
  addPart(new THREE.CylinderGeometry(0.060, 0.046, 0.40, 6), -0.105, 0.26, 0, 8, -0.105, 0.84, 0);
  addPart(new THREE.SphereGeometry(0.060, 6, 5), -0.105, 0.045, 0.045, 8, -0.105, 0.84, 0, 1.0, 0.72, 1.75);
  addPart(new THREE.CylinderGeometry(0.076, 0.062, 0.40, 6), 0.105, 0.64, 0, 6, 0.105, 0.84, 0);
  addPart(new THREE.CylinderGeometry(0.060, 0.046, 0.40, 6), 0.105, 0.26, 0, 9, 0.105, 0.84, 0);
  addPart(new THREE.SphereGeometry(0.060, 6, 5), 0.105, 0.045, 0.045, 9, 0.105, 0.84, 0, 1.0, 0.72, 1.75);

  // Merge non-indexed parts cleanly
  let total = 0;
  for (const g of parts) total += g.attributes.position.count;
  const pos = new Float32Array(total * 3);
  const nrm = new Float32Array(total * 3);
  const prt = new Float32Array(total);
  const piv = new Float32Array(total * 3);

  let off = 0;
  for (const g of parts) {
    const c = g.attributes.position.count;
    pos.set(g.attributes.position.array, off * 3);
    nrm.set(g.attributes.normal.array, off * 3);
    prt.set(g.attributes.aPart.array, off);
    piv.set(g.attributes.aPivot.array, off * 3);
    off += c;
    g.dispose();
  }

  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  out.setAttribute('normal', new THREE.BufferAttribute(nrm, 3));
  out.setAttribute('aPart', new THREE.BufferAttribute(prt, 1));
  out.setAttribute('aPivot', new THREE.BufferAttribute(piv, 3));
  return out;
}

const COAT_PALETTE = [
  0x1a1d24, 0x242c3c, 0x7c5a3a, 0x3b2a26, 0x8f1d2c,
  0x1d3f35, 0x454952, 0xb88438, 0x263858, 0xc8ccd4,
  0x5c2440, 0x2e4a2e, 0xd43828, 0x1e222b, 0x6b6052,
];
const PANTS_PALETTE = [0x151820, 0x1f2838, 0x2b2926, 0x3b3d44, 0x4a3f32];
const SKIN_PALETTE = [0xe8c0a0, 0xd4a17e, 0xb87e58, 0x8d5738, 0x5c3622, 0xf0cdb0];

export class PedestrianSystem {
  constructor(scene, trafficSignals) {
    this.scene = scene;
    this.signals = trafficSignals;
    this.count = 430;
    this.agents = [];

    const geo = buildArticulatedHumanGeometry();
    this.animData = new Float32Array(this.count * 4); // (phase, walkAmp, sitAmt, phoneHold)
    const coatColors = new Float32Array(this.count * 3);
    const pantsColors = new Float32Array(this.count * 3);
    const skinColors = new Float32Array(this.count * 3);

    const tmpCol = new THREE.Color();
    for (let i = 0; i < this.count; i++) {
      tmpCol.setHex(COAT_PALETTE[i % COAT_PALETTE.length]);
      coatColors.set([tmpCol.r, tmpCol.g, tmpCol.b], i * 3);
      tmpCol.setHex(PANTS_PALETTE[(i * 7) % PANTS_PALETTE.length]);
      pantsColors.set([tmpCol.r, tmpCol.g, tmpCol.b], i * 3);
      tmpCol.setHex(SKIN_PALETTE[(i * 11) % SKIN_PALETTE.length]);
      skinColors.set([tmpCol.r, tmpCol.g, tmpCol.b], i * 3);
    }

    this.animAttr = new THREE.InstancedBufferAttribute(this.animData, 4);
    this.animAttr.setUsage(THREE.DynamicDrawUsage);
    geo.setAttribute('aAnim', this.animAttr);
    geo.setAttribute('aCoat', new THREE.InstancedBufferAttribute(coatColors, 3));
    geo.setAttribute('aPants', new THREE.InstancedBufferAttribute(pantsColors, 3));
    geo.setAttribute('aSkin', new THREE.InstancedBufferAttribute(skinColors, 3));

    const mat = new THREE.MeshStandardMaterial({
      color: 0xffffff,
      roughness: 0.78,
      metalness: 0.05,
    });

    mat.onBeforeCompile = (shader) => {
      shader.vertexShader = shader.vertexShader
        .replace(
          '#include <common>',
          `#include <common>
           attribute float aPart;
           attribute vec3 aPivot;
           attribute vec4 aAnim;
           attribute vec3 aCoat;
           attribute vec3 aPants;
           attribute vec3 aSkin;
           varying vec3 vPartColor;
           varying float vPhoneGlow;

           vec3 rotXAround(vec3 p, vec3 piv, float a) {
             vec3 d = p - piv;
             float c = cos(a), s = sin(a);
             return piv + vec3(d.x, d.y * c - d.z * s, d.y * s + d.z * c);
           }`
        )
        .replace(
          '#include <begin_vertex>',
          `#include <begin_vertex>
           float phase = aAnim.x;
           float amp = aAnim.y;
           float sit = aAnim.z;
           float phone = aAnim.w;

           float legSwing = sin(phase) * 0.56 * amp;
           float armSwing = sin(phase) * 0.44 * amp;
           float bob = abs(sin(phase)) * 0.042 * amp;

           vPhoneGlow = 0.0;

           if (aPart > 4.5 && aPart < 6.5) {
             // Left (5) / Right (6) Thigh
             float dir = aPart < 5.5 ? 1.0 : -1.0;
             float angle = mix(legSwing * dir, -1.48, sit);
             transformed = rotXAround(transformed, aPivot, angle);
             vPartColor = aPants;
           } else if (aPart > 7.5 && aPart < 9.5) {
             // Left (8) / Right (9) Shin + Shoe: swings with leg when walking, bends 90 deg DOWN at knee when sitting!
             float dir = aPart < 8.5 ? 1.0 : -1.0;
             if (sit > 0.5) {
               // First follow thigh to knee, then drop shin straight down onto lower TKTS step!
               vec3 kneePivot = vec3(aPivot.x, 0.46, 0.0);
               transformed = rotXAround(transformed, kneePivot, 1.48); // pre-bend knee so after hip rot it hangs down
               transformed = rotXAround(transformed, aPivot, -1.48);
             } else {
               transformed = rotXAround(transformed, aPivot, legSwing * dir);
             }
             vPartColor = aPants * 0.92;
           } else if (aPart > 2.5 && aPart < 4.5) {
             // Left (3) / Right (4) Arm
             float dir = aPart < 3.5 ? -1.0 : 1.0;
             float angle = armSwing * dir;
             if (aPart > 3.5 && phone > 0.5) {
               angle = -1.28;
             } else if (sit > 0.5) {
               angle = -0.45;
             }
             transformed = rotXAround(transformed, aPivot, angle);
             vPartColor = aCoat;
           } else if (aPart > 6.5 && aPart < 7.5) {
             // Smartphone mesh
             if (phone > 0.5) {
               transformed = rotXAround(transformed, aPivot, -1.28);
               vPartColor = vec3(0.75, 0.92, 1.0);
               vPhoneGlow = 2.0;
             } else {
               transformed = vec3(0.0);
               vPartColor = vec3(0.0);
             }
           } else if (aPart > 9.5) {
             // Scarf / collar accent
             vPartColor = mix(aCoat, vec3(0.82, 0.24, 0.28), 0.45);
           } else if (aPart > 0.5 && aPart < 1.5) {
             vPartColor = aSkin;
           } else if (aPart > 1.5 && aPart < 2.5) {
             vPartColor = aPants * 0.55; // hair / knit beanie
           } else {
             vPartColor = aCoat;
           }

           // Subtle walk bob or seated pelvic drop onto TKTS step!
           transformed.y += bob - sit * 0.44;`
        );

      shader.fragmentShader = shader.fragmentShader
        .replace(
          '#include <common>',
          `#include <common>
           varying vec3 vPartColor;
           varying float vPhoneGlow;`
        )
        .replace(
          '#include <color_fragment>',
          `#include <color_fragment>
           diffuseColor.rgb *= vPartColor;`
        )
        .replace(
          '#include <emissivemap_fragment>',
          `#include <emissivemap_fragment>
           if (vPhoneGlow > 0.1) {
             totalEmissiveRadiance += vec3(0.55, 0.85, 1.2) * vPhoneGlow;
           }`
        );
    };

    this.mesh = new THREE.InstancedMesh(geo, mat, this.count);
    this.mesh.castShadow = false; // Saves an entire 240k-triangle shadow pass every frame!
    this.mesh.receiveShadow = true;
    this.mesh.frustumCulled = false;
    scene.add(this.mesh);

    this.dummy = new THREE.Object3D();
    this._spawnCrowds();
  }

  _spawnCrowds() {
    let idx = 0;

    // 1. 68 Tourists SITTING & admiring Times Square from the 27 glowing ruby-red TKTS Steps!
    for (let i = 0; i < 68 && idx < this.count; i++, idx++) {
      const stepT = 0.08 + Math.random() * 0.78;
      const z = -162.15 - stepT * 15.2;
      const xMin = -20.69 + stepT * (-25.22 - (-20.69)) + 0.7;
      const xMax = -10.25 + stepT * (-10.46 - (-10.25)) - 0.7;
      const x = xMin + Math.random() * (xMax - xMin);
      const y = getTktsWalkHeight(x, z) ?? 0.5;
      this.agents.push({
        mode: 'sit_tkts',
        x, y, z,
        yaw: (Math.random() - 0.5) * 0.55, // Facing South (+Z) down the Bowtie!
        scale: 0.92 + Math.random() * 0.14,
        phase: Math.random() * 6.28,
        speed: 0,
        phone: Math.random() < 0.35 ? 1 : 0,
      });
    }

    // 2. 210 Bustling Broadway Pedestrian Plaza Strollers & Photo-Takers (all 5 Snøhetta plazas!)
    const plazas = [
      { x0: -32, x1: -8.0, z0: -156, z1: -120, weight: 58 }, // Duffy Square (in front of TKTS!)
      { x0: -20, x1: -7.5, z0: -102, z1: -41, weight: 52 },  // 45-46 Marriott Plaza
      { x0: 13.0, x1: 24.0, z0: -22, z1: 39, weight: 32 },   // 44-45 Plaza
      { x0: 13.5, x1: 30.0, z0: 56, z1: 96, weight: 32 },    // 43-44 Plaza (North of Recruiting Station)
      { x0: 25.0, x1: 46.0, z0: 136, z1: 198, weight: 36 },  // 42-43 Plaza (Beside One TS & Nasdaq!)
    ];
    for (const pl of plazas) {
      for (let i = 0; i < pl.weight && idx < this.count; i++, idx++) {
        const x = pl.x0 + Math.random() * (pl.x1 - pl.x0);
        const z = pl.z0 + Math.random() * (pl.z1 - pl.z0);
        const tx = pl.x0 + Math.random() * (pl.x1 - pl.x0);
        const tz = pl.z0 + Math.random() * (pl.z1 - pl.z0);
        this.agents.push({
          mode: 'plaza',
          bounds: pl,
          x, y: 0.17, z,
          tx, tz,
          yaw: Math.atan2(tx - x, tz - z),
          scale: 0.90 + Math.random() * 0.17,
          phase: Math.random() * 6.28,
          baseSpeed: 1.15 + Math.random() * 0.85,
          speed: 1.3,
          pauseTimer: Math.random() < 0.25 ? 2 + Math.random() * 6 : 0,
          phone: Math.random() < 0.30 ? 1 : 0,
        });
      }
    }

    // 3. Remaining ~152 Sidewalk & Crosswalk NYC Commuters (along 7th Ave East & West sidewalks + crossing 7th Ave at crosswalks!)
    const crossZ = [213.5, 128.1, 48.4, -31.4, -111.5, -191.1];
    while (idx < this.count) {
      const isCrosswalker = idx % 3 === 0;
      if (isCrosswalker) {
        // Crosses 7th Avenue at one of the real Times Square zebra crosswalks (obeys WALK / DON'T WALK!)
        const sz = crossZ[idx % crossZ.length];
        const zSide = (idx % 2 === 0 ? -1 : 1) * (sz === 213.5 ? 11.2 : 7.5);
        const z = sz + zSide + (Math.random() - 0.5) * 1.4;
        const dir = Math.random() < 0.5 ? 1 : -1;
        const x = dir > 0 ? -12 - Math.random() * 14 : 18 + Math.random() * 14;
        this.agents.push({
          mode: 'crosswalk_ew',
          streetZ: sz,
          x, y: 0.16, z,
          dir,
          yaw: dir > 0 ? Math.PI * 0.5 : -Math.PI * 0.5,
          scale: 0.91 + Math.random() * 0.16,
          phase: Math.random() * 6.28,
          baseSpeed: 1.45 + Math.random() * 0.65,
          speed: 1.5,
          phone: 0,
        });
      } else {
        // Brisk Manhattan commuter walking N/S along 7th Ave sidewalks (East X=+14.5 or West X=-9.5)
        const sideX = (idx % 2 === 0 ? 13.8 : -9.0) + (Math.random() - 0.5) * 2.2;
        const z = -195 + Math.random() * 410;
        const dir = Math.random() < 0.5 ? 1 : -1;
        this.agents.push({
          mode: 'sidewalk_ns',
          laneX: sideX,
          x: sideX, y: 0.16, z,
          dir,
          yaw: dir > 0 ? 0 : Math.PI,
          scale: 0.91 + Math.random() * 0.17,
          phase: Math.random() * 6.28,
          baseSpeed: 1.45 + Math.random() * 0.75,
          speed: 1.6,
          phone: Math.random() < 0.12 ? 1 : 0,
        });
      }
      idx++;
    }
  }

  update(t, dt, playerPos, playerCarPos, isDriving) {
    const av7 = STREETS_META.avenues['7th'];
    const roadX0 = av7.x - av7.width * 0.5;
    const roadX1 = av7.x + av7.width * 0.5;

    for (let i = 0; i < this.agents.length; i++) {
      const a = this.agents[i];
      let walkAmp = 0;
      let sitAmt = 0;
      let phoneHold = 0;

      if (a.mode === 'sit_tkts') {
        sitAmt = 1.0;
        phoneHold = a.phone && Math.sin(t * 0.35 + a.phase) > 0.2 ? 1.0 : 0.0;
      } else if (a.mode === 'plaza') {
        if (a.pauseTimer > 0) {
          a.pauseTimer -= dt;
          a.speed = 0;
          phoneHold = a.phone;
          // Look up toward the bright Times Square center while taking a photo
          a.yaw += Math.sin(t * 0.6 + i) * 0.12 * dt;
        } else {
          const dx = a.tx - a.x;
          const dz = a.tz - a.z;
          const dist = Math.hypot(dx, dz);
          if (dist < 1.2) {
            a.tx = a.bounds.x0 + Math.random() * (a.bounds.x1 - a.bounds.x0);
            a.tz = a.bounds.z0 + Math.random() * (a.bounds.z1 - a.bounds.z0);
            if (Math.random() < 0.38) a.pauseTimer = 2.0 + Math.random() * 5.0;
          } else {
            const targetYaw = Math.atan2(dx, dz);
            a.yaw = lerpAngle(a.yaw, targetYaw, Math.min(1, dt * 5));
            a.speed = a.baseSpeed;
            a.x += (dx / dist) * a.speed * dt;
            a.z += (dz / dist) * a.speed * dt;
            walkAmp = 0.85;
            a.phase += a.speed * dt * 4.4;
          }
        }
        // Keep clear of Recruiting Station / Duffy Monument
        if (a.x > 11.8 && a.x < 18.0 && a.z > 98 && a.z < 112.5) a.x = 18.5;
        if (Math.hypot(a.x + 15.5, a.z + 158.8) < 2.4) a.z += 1.5 * dt;
      } else if (a.mode === 'crosswalk_ew') {
        // Real NYC Crosswalk signal obedience!
        const ph = this.signals.getPhase(a.streetZ);
        const canCross = ph.pedCrossAve === 'walk' || ph.pedCrossAve === 'flash';
        const atWestCurb = a.dir > 0 && a.x > roadX0 - 2.0 && a.x < roadX0 - 0.1;
        const atEastCurb = a.dir < 0 && a.x < roadX1 + 2.0 && a.x > roadX1 + 0.1;
        const inRoad = a.x >= roadX0 - 0.1 && a.x <= roadX1 + 0.1;

        if (!canCross && (atWestCurb || atEastCurb)) {
          // Wait impatiently on curb edge for WALK sign!
          a.speed = 0;
        } else {
          // Hurry slightly when already mid-crosswalk!
          a.speed = inRoad && !canCross ? a.baseSpeed * 1.45 : a.baseSpeed;
          a.x += a.dir * a.speed * dt;
          walkAmp = 1.0;
          a.phase += a.speed * dt * 4.6;
        }
        a.y = inRoad ? 0.02 : 0.16;
        if (a.x > 28) { a.dir = -1; a.yaw = -Math.PI * 0.5; }
        if (a.x < -24) { a.dir = 1; a.yaw = Math.PI * 0.5; }
      } else if (a.mode === 'sidewalk_ns') {
        // Check cross-street WALK signal before stepping off curb!
        let waitLight = false;
        let inCrossStreet = false;
        for (const st of STREETS_META.crossStreets) {
          const hw = st.width * 0.5;
          const dz = a.z - st.z;
          if (Math.abs(dz) < hw) {
            inCrossStreet = true;
          } else if (a.dir > 0 && dz > -hw - 1.8 && dz <= -hw) {
            const ph = this.signals.getPhase(st.z);
            if (ph.pedCrossStreet === 'dont') waitLight = true;
          } else if (a.dir < 0 && dz < hw + 1.8 && dz >= hw) {
            const ph = this.signals.getPhase(st.z);
            if (ph.pedCrossStreet === 'dont') waitLight = true;
          }
        }
        if (waitLight) {
          a.speed = 0;
        } else {
          a.speed = a.baseSpeed;
          a.z += a.dir * a.speed * dt;
          walkAmp = 1.0;
          a.phase += a.speed * dt * 4.6;
        }
        a.y = inCrossStreet ? 0.02 : 0.16;
        if (a.z > 218) { a.dir = -1; a.yaw = Math.PI; }
        if (a.z < -200) { a.dir = 1; a.yaw = 0; }
      }

      // Smoothly dodge the player (or player's Yellow Cab!) so pedestrians never walk through you!
      if (a.mode !== 'sit_tkts') {
        const threat = isDriving && playerCarPos ? playerCarPos : playerPos;
        if (threat) {
          const dx = a.x - threat.x;
          const dz = a.z - threat.z;
          const dist = Math.hypot(dx, dz);
          const dodgeR = isDriving ? 4.4 : 1.5;
          if (dist < dodgeR && dist > 0.01) {
            const push = ((dodgeR - dist) / dodgeR) * (isDriving ? 5.5 : 2.2) * dt;
            a.x += (dx / dist) * push;
            a.z += (dz / dist) * push;
            walkAmp = 1.0;
          }
        }
      }

      this.dummy.position.set(a.x, a.y, a.z);
      this.dummy.rotation.set(0, a.yaw, 0);
      this.dummy.scale.setScalar(a.scale);
      this.dummy.updateMatrix();
      this.mesh.setMatrixAt(i, this.dummy.matrix);

      const i4 = i * 4;
      this.animData[i4] = a.phase;
      this.animData[i4 + 1] = walkAmp;
      this.animData[i4 + 2] = sitAmt;
      this.animData[i4 + 3] = phoneHold;
    }

    this.mesh.instanceMatrix.needsUpdate = true;
    this.animAttr.needsUpdate = true;
  }
}

function lerpAngle(a, b, t) {
  let diff = ((b - a + Math.PI) % (Math.PI * 2)) - Math.PI;
  if (diff < -Math.PI) diff += Math.PI * 2;
  return a + diff * t;
}

import * as THREE from 'three';
import { STREETS_META } from '../data/timesSquareMap.js';

function makeTex(w, h, fn) {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  fn(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

const boxCache = new Map();
function sharedBox(w, h, d) {
  const key = `${w.toFixed(2)}_${h.toFixed(2)}_${d.toFixed(2)}`;
  let g = boxCache.get(key);
  if (!g) {
    g = new THREE.BoxGeometry(w, h, d);
    boxCache.set(key, g);
  }
  return g;
}

function mergeNonIndexedGeos(geos) {
  let total = 0;
  for (const g of geos) total += g.attributes.position.count;
  const pos = new Float32Array(total * 3);
  const nrm = new Float32Array(total * 3);
  const uv = new Float32Array(total * 2);
  let off = 0;
  for (const g of geos) {
    const c = g.attributes.position.count;
    pos.set(g.attributes.position.array, off * 3);
    if (g.attributes.normal) nrm.set(g.attributes.normal.array, off * 3);
    if (g.attributes.uv) uv.set(g.attributes.uv.array, off * 2);
    off += c;
    g.dispose();
  }
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  out.setAttribute('normal', new THREE.BufferAttribute(nrm, 3));
  out.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  out.computeBoundingSphere();
  return out;
}

function makeTransformedBox(w, h, d, x, y, z, rx = 0) {
  const g = new THREE.BoxGeometry(w, h, d).toNonIndexed();
  if (rx) g.rotateX(rx);
  g.translate(x, y, z);
  return g;
}

let sharedAssets = null;
function getSharedVehicleAssets() {
  if (sharedAssets) return sharedAssets;

  const wheelGeo = new THREE.CylinderGeometry(0.34, 0.34, 0.24, 12);
  wheelGeo.rotateZ(Math.PI * 0.5);
  const rimGeo = new THREE.CylinderGeometry(0.20, 0.20, 0.255, 8);
  rimGeo.rotateZ(Math.PI * 0.5);

  const tireMat = new THREE.MeshStandardMaterial({ color: 0x141518, roughness: 0.85, metalness: 0.1 });
  const rimMat = new THREE.MeshStandardMaterial({ color: 0xbac2cc, roughness: 0.26, metalness: 0.9 });
  const glassMat = new THREE.MeshStandardMaterial({ color: 0x0b121e, roughness: 0.08, metalness: 0.85, envMapIntensity: 1.8 });
  const clearGlassMat = new THREE.MeshPhysicalMaterial({
    color: 0xaad4ff,
    transparent: true,
    opacity: 0.16,
    roughness: 0.05,
    metalness: 0.1,
    depthWrite: false,
  });
  const darkTrimMat = new THREE.MeshStandardMaterial({ color: 0x16181e, roughness: 0.55, metalness: 0.4 });
  const chromeMat = new THREE.MeshStandardMaterial({ color: 0xdce2ea, roughness: 0.16, metalness: 0.96 });
  const headlightMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(3.0, 2.75, 2.1) });
  const tailDimMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(1.4, 0.08, 0.06) });
  const tailBrakeMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(3.8, 0.14, 0.09) });
  const amberMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 1.35, 0.08) });

  // Taxi side door decal (NYC Taxi T-emblem + black/white checker strip!)
  const taxiSideTex = makeTex(256, 64, (ctx, w, h) => {
    ctx.fillStyle = '#f5b800';
    ctx.fillRect(0, 0, w, h);
    for (let x = 0; x < w; x += 16) {
      ctx.fillStyle = (x / 16) % 2 === 0 ? '#111111' : '#ffffff';
      ctx.fillRect(x, h - 16, 16, 8);
      ctx.fillStyle = (x / 16) % 2 === 1 ? '#111111' : '#ffffff';
      ctx.fillRect(x, h - 8, 16, 8);
    }
    ctx.fillStyle = '#111111';
    ctx.beginPath(); ctx.arc(w * 0.42, 24, 15, 0, Math.PI * 2); ctx.fill();
    ctx.font = '900 20px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#f5b800';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('T', w * 0.42, 25);
    ctx.fillStyle = '#111111';
    ctx.font = '900 17px "Helvetica Neue", Arial, sans-serif';
    ctx.fillText('NYC TAXI', w * 0.67, 25);
  });

  // Authentic NYC TLC License Plate ("T742819C")
  const plateTex = makeTex(128, 64, (ctx, w, h) => {
    ctx.fillStyle = '#f2b814';
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = '#0e2c6b';
    ctx.fillRect(0, 0, w, 14);
    ctx.font = '900 10px Arial, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'center';
    ctx.fillText('NEW YORK', w * 0.5, 11);
    ctx.font = '900 22px Menlo, monospace';
    ctx.fillStyle = '#0e2c6b';
    ctx.fillText('T742819C', w * 0.5, 44);
  });
  const plateMat = new THREE.MeshBasicMaterial({ map: plateTex });

  const taxiMat = new THREE.MeshStandardMaterial({
    color: 0xf7b900,
    roughness: 0.22,
    metalness: 0.35,
    envMapIntensity: 1.55,
  });
  const taxiDoorMat = new THREE.MeshStandardMaterial({
    map: taxiSideTex,
    roughness: 0.26,
    metalness: 0.28,
    envMapIntensity: 1.4,
  });

  // Illuminated NYC Taxi Roof Medallion ("4Y82")
  const medallionTex = makeTex(128, 64, (ctx, w, h) => {
    ctx.fillStyle = '#ffe566';
    ctx.fillRect(0, 0, w, h);
    ctx.strokeStyle = '#1a1a1a';
    ctx.lineWidth = 4;
    ctx.strokeRect(3, 3, w - 6, h - 6);
    ctx.font = '900 34px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#111111';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('4Y82', w * 0.5, h * 0.52);
  });
  const medallionMat = new THREE.MeshBasicMaterial({ map: medallionTex });

  // Wet-asphalt headlight & taillight glow pools!
  const beamTex = makeTex(128, 128, (ctx, w, h) => {
    const g = ctx.createRadialGradient(w * 0.5, h * 0.85, 4, w * 0.5, h * 0.55, w * 0.52);
    g.addColorStop(0.0, 'rgba(255, 245, 210, 0.45)');
    g.addColorStop(0.45, 'rgba(255, 235, 185, 0.14)');
    g.addColorStop(1.0, 'rgba(255, 220, 160, 0.0)');
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
  });
  const headBeamMat = new THREE.MeshBasicMaterial({
    map: beamTex,
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    polygonOffset: true,
    polygonOffsetFactor: -3,
  });
  const tailGlowTex = makeTex(128, 128, (ctx, w, h) => {
    const g = ctx.createRadialGradient(w * 0.5, h * 0.2, 4, w * 0.5, h * 0.45, w * 0.48);
    g.addColorStop(0.0, 'rgba(255, 28, 20, 0.42)');
    g.addColorStop(0.5, 'rgba(255, 16, 12, 0.12)');
    g.addColorStop(1.0, 'rgba(255, 0, 0, 0.0)');
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);
  });
  const tailBeamMat = new THREE.MeshBasicMaterial({
    map: tailGlowTex,
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    polygonOffset: true,
    polygonOffsetFactor: -3,
  });

  // Authentic MTA Bus Textures
  const mtaSideTex = makeTex(512, 128, (ctx, w, h) => {
    ctx.fillStyle = '#e4e9f0';
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = '#004ca8';
    ctx.fillRect(0, h * 0.66, w, h * 0.22);
    ctx.fillStyle = '#20242c';
    ctx.fillRect(0, h * 0.88, w, h * 0.12);
    for (let i = 0; i < 8; i++) {
      const wx = 18 + i * 60;
      const g = ctx.createLinearGradient(0, 18, 0, 74);
      g.addColorStop(0, '#ffe8b8');
      g.addColorStop(0.65, '#8a7a5c');
      g.addColorStop(1, '#1d222c');
      ctx.fillStyle = g;
      ctx.fillRect(wx, 18, 50, 56);
      ctx.strokeStyle = '#11141a';
      ctx.lineWidth = 4;
      ctx.strokeRect(wx, 18, 50, 56);
    }
    ctx.font = '900 18px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText('MTA  New York City Bus', 28, h * 0.80);
  });
  const mtaRearTex = makeTex(256, 256, (ctx, w, h) => {
    ctx.fillStyle = '#e4e9f0';
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = '#004ca8';
    ctx.fillRect(0, h * 0.66, w, h * 0.20);
    ctx.fillStyle = '#0c0d10';
    ctx.fillRect(w * 0.26, 22, w * 0.48, 38);
    ctx.font = '900 28px Menlo, monospace';
    ctx.fillStyle = '#ffaa11';
    ctx.textAlign = 'center';
    ctx.fillText('M7  NYC', w * 0.5, 50);
    ctx.fillStyle = '#1c2028';
    ctx.fillRect(28, 128, w - 56, 36);
    ctx.fillStyle = '#363c48';
    for (let y = 134; y < 160; y += 6) ctx.fillRect(34, y, w - 68, 2);
    ctx.fillStyle = '#1a3668';
    ctx.fillRect(28, 72, w - 56, 48);
    ctx.font = '800 15px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText('NEW YORK CITY TRANSIT', w * 0.5, 102);
    ctx.fillStyle = '#1c2028';
    ctx.fillRect(0, h * 0.88, w, h * 0.12);
  });

  const mtaSideMat = new THREE.MeshStandardMaterial({ map: mtaSideTex, emissive: 0xffe4aa, emissiveMap: mtaSideTex, emissiveIntensity: 0.28, roughness: 0.34, metalness: 0.2 });
  const mtaRearMat = new THREE.MeshStandardMaterial({ map: mtaRearTex, emissive: 0xffffff, emissiveMap: mtaRearTex, emissiveIntensity: 0.25, roughness: 0.36, metalness: 0.2 });
  const mtaBodyMat = new THREE.MeshStandardMaterial({ color: 0xe6eaf0, roughness: 0.32, metalness: 0.22 });
  const mtaDestTex = makeTex(256, 64, (ctx, w, h) => {
    ctx.fillStyle = '#09090b';
    ctx.fillRect(0, 0, w, h);
    ctx.font = '900 32px Menlo, monospace';
    ctx.fillStyle = '#ffaa11';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('M7  MIDTOWN', w * 0.5, h * 0.52);
  });
  const mtaDestMat = new THREE.MeshBasicMaterial({ map: mtaDestTex });

  const nypdSideTex = makeTex(256, 64, (ctx, w, h) => {
    ctx.fillStyle = '#eef2f8';
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = '#0a44a8';
    ctx.fillRect(0, 20, w, 20);
    ctx.font = '900 18px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'center';
    ctx.fillText('N Y P D   POLICE', w * 0.5, 36);
  });
  const nypdDoorMat = new THREE.MeshStandardMaterial({ map: nypdSideTex, roughness: 0.28, metalness: 0.25 });
  const nypdRedMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(3.4, 0.16, 0.16) });
  const nypdBlueLightMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(0.18, 0.65, 3.8) });

  const blackCarMat = new THREE.MeshStandardMaterial({ color: 0x13161e, roughness: 0.16, metalness: 0.72, envMapIntensity: 1.8 });
  const whiteMat = new THREE.MeshStandardMaterial({ color: 0xeaeef5, roughness: 0.34, metalness: 0.2 });
  const silverCarMat = new THREE.MeshStandardMaterial({ color: 0x8a929e, roughness: 0.22, metalness: 0.65, envMapIntensity: 1.5 });

  const headBeamGeo = new THREE.PlaneGeometry(3.4, 6.2);
  headBeamGeo.rotateX(-Math.PI * 0.5);
  const tailBeamGeo = new THREE.PlaneGeometry(2.6, 3.0);
  tailBeamGeo.rotateX(-Math.PI * 0.5);

  sharedAssets = {
    wheelGeo, rimGeo, headBeamGeo, tailBeamGeo,
    tireMat, rimMat, glassMat, clearGlassMat, darkTrimMat, chromeMat,
    headlightMat, tailDimMat, tailBrakeMat, amberMat,
    taxiMat, taxiDoorMat, medallionMat, plateMat,
    headBeamMat, tailBeamMat,
    mtaSideMat, mtaRearMat, mtaBodyMat, mtaDestMat,
    nypdDoorMat, nypdRedMat, nypdBlueLightMat,
    blackCarMat, silverCarMat, whiteMat,
  };
  return sharedAssets;
}

/**
 * Hero player drivable NYC Yellow Medallion Taxi Cab (with crystal-clear cockpit interior, seats,
 * steering wheel, illuminated dashboard, ticking fare meter, spinning wheels, & dynamic brake lights!).
 */
export function buildYellowCabMesh(includeInterior = false) {
  const A = getSharedVehicleAssets();
  const root = new THREE.Group();
  const bodyGroup = new THREE.Group();
  root.add(bodyGroup);

  // Lower chassis, hood, trunk, mirrors
  bodyGroup.add(mBox(1.88, 0.50, 4.66, A.taxiMat, 0, 0.54, 0));
  const hood = mBox(1.80, 0.20, 1.52, A.taxiMat, 0, 0.84, 1.46);
  hood.rotation.x = 0.055;
  bodyGroup.add(hood);
  bodyGroup.add(mBox(1.80, 0.24, 1.08, A.taxiMat, 0, 0.87, -1.72));

  // Side NYC Taxi checker door panels ONLY on +X / -X faces (never visible upside-down inside rear window!)
  const doorMats = [A.taxiDoorMat, A.taxiDoorMat, A.darkTrimMat, A.darkTrimMat, A.taxiMat, A.taxiMat];
  const doorMesh = new THREE.Mesh(sharedBox(1.90, 0.36, 2.28), doorMats);
  doorMesh.position.set(0, 0.62, -0.05);
  bodyGroup.add(doorMesh);

  // Cabin Roof + Pillars + Glass
  bodyGroup.add(mBox(1.56, 0.09, 1.92, A.taxiMat, 0, 1.49, -0.22));
  if (includeInterior) {
    // Sleek dark interior seats & headrests so rear chase view looks like a real car interior!
    bodyGroup.add(mBox(0.56, 0.52, 0.16, A.darkTrimMat, 0.36, 0.94, -0.25));
    bodyGroup.add(mBox(0.56, 0.52, 0.16, A.darkTrimMat, -0.36, 0.94, -0.25));
    bodyGroup.add(mBox(0.24, 0.18, 0.12, A.darkTrimMat, 0.36, 1.24, -0.26));
    bodyGroup.add(mBox(0.24, 0.18, 0.12, A.darkTrimMat, -0.36, 1.24, -0.26));
    bodyGroup.add(mBox(1.46, 0.44, 0.22, A.darkTrimMat, 0, 0.92, -0.96)); // rear passenger bench

    for (const sx of [-0.76, 0.76]) {
      const aPil = mBox(0.07, 0.62, 0.08, A.taxiMat, sx, 1.20, 0.86);
      aPil.rotation.x = -0.44;
      bodyGroup.add(aPil);
      bodyGroup.add(mBox(0.07, 0.58, 0.09, A.darkTrimMat, sx, 1.20, -0.18));
      const cPil = mBox(0.09, 0.62, 0.14, A.taxiMat, sx, 1.20, -1.24);
      cPil.rotation.x = 0.44;
      bodyGroup.add(cPil);
    }
    const wf = mBox(1.50, 0.58, 0.03, A.clearGlassMat, 0, 1.20, 0.88);
    wf.rotation.x = -0.44;
    bodyGroup.add(wf);
    const wr = mBox(1.50, 0.54, 0.03, A.clearGlassMat, 0, 1.20, -1.25);
    wr.rotation.x = 0.44;
    bodyGroup.add(wr);
  } else {
    bodyGroup.add(mBox(1.62, 0.56, 2.04, A.glassMat, 0, 1.18, -0.20));
    const wf = mBox(1.58, 0.56, 0.08, A.glassMat, 0, 1.18, 0.90);
    wf.rotation.x = -0.45;
    bodyGroup.add(wf);
    const wr = mBox(1.56, 0.54, 0.08, A.glassMat, 0, 1.18, -1.26);
    wr.rotation.x = 0.45;
    bodyGroup.add(wr);
  }

  // Illuminated NYC Taxi Roof Medallion ("4Y82")
  bodyGroup.add(mBox(0.76, 0.24, 0.30, A.medallionMat, 0, 1.66, 0.02));
  bodyGroup.add(mBox(0.80, 0.05, 0.34, A.darkTrimMat, 0, 1.55, 0.02));

  // Bumpers, chrome grille, NYC TLC license plate, mirrors
  bodyGroup.add(mBox(1.92, 0.24, 0.22, A.darkTrimMat, 0, 0.34, 2.30));
  bodyGroup.add(mBox(1.92, 0.26, 0.22, A.darkTrimMat, 0, 0.35, -2.30));
  bodyGroup.add(mBox(0.96, 0.24, 0.08, A.chromeMat, 0, 0.62, 2.34));
  bodyGroup.add(mBox(0.92, 0.06, 0.06, A.chromeMat, 0, 0.86, -2.29));
  bodyGroup.add(mBox(0.38, 0.19, 0.04, A.plateMat, 0, 0.62, -2.33));
  bodyGroup.add(mBox(0.18, 0.11, 0.13, A.taxiMat, -1.00, 1.00, 0.62));
  bodyGroup.add(mBox(0.18, 0.11, 0.13, A.taxiMat, 1.00, 1.00, 0.62));

  // Headlights, amber markers, dynamic brake/taillights
  bodyGroup.add(mBox(0.38, 0.15, 0.08, A.headlightMat, -0.66, 0.66, 2.33));
  bodyGroup.add(mBox(0.38, 0.15, 0.08, A.headlightMat, 0.66, 0.66, 2.33));
  bodyGroup.add(mBox(0.12, 0.12, 0.08, A.amberMat, -0.88, 0.65, 2.28));
  bodyGroup.add(mBox(0.12, 0.12, 0.08, A.amberMat, 0.88, 0.65, 2.28));

  const tailL = mBox(0.42, 0.16, 0.08, A.tailDimMat, -0.66, 0.74, -2.32);
  const tailR = mBox(0.42, 0.16, 0.08, A.tailDimMat, 0.66, 0.74, -2.32);
  const tailCenter = mBox(0.46, 0.055, 0.06, A.tailDimMat, 0, 1.40, -1.24);
  bodyGroup.add(tailL, tailR, tailCenter);

  const hBeam = new THREE.Mesh(A.headBeamGeo, A.headBeamMat);
  hBeam.position.set(0, 0.035, 5.2);
  root.add(hBeam);
  const tBeam = new THREE.Mesh(A.tailBeamGeo, A.tailBeamMat);
  tBeam.position.set(0, 0.035, -3.5);
  root.add(tBeam);

  // 4 Spinning Wheels
  const wheels = [];
  const frontPivots = [];
  for (const [wx, wy, wz, isFront] of [[-0.90, 0.34, 1.42, true], [0.90, 0.34, 1.42, true], [-0.90, 0.34, -1.42, false], [0.90, 0.34, -1.42, false]]) {
    const piv = new THREE.Group();
    piv.position.set(wx, wy, wz);
    const wMesh = new THREE.Group();
    wMesh.add(new THREE.Mesh(A.wheelGeo, A.tireMat));
    wMesh.add(new THREE.Mesh(A.rimGeo, A.rimMat));
    piv.add(wMesh);
    root.add(piv);
    wheels.push(wMesh);
    if (isFront) frontPivots.push(piv);
  }

  let steeringWheel = null;
  if (includeInterior) {
    bodyGroup.add(mBox(1.50, 0.24, 0.42, A.darkTrimMat, 0, 0.90, 0.72));
    const dashTex = makeTex(256, 64, (ctx, w, h) => {
      ctx.fillStyle = '#070a10';
      ctx.fillRect(0, 0, w, h);
      ctx.strokeStyle = '#00d8ff';
      ctx.lineWidth = 4;
      ctx.beginPath(); ctx.arc(72, 34, 22, 0.7, Math.PI * 1.9); ctx.stroke();
      ctx.strokeStyle = '#ffbb22';
      ctx.beginPath(); ctx.arc(178, 34, 22, 0.7, Math.PI * 1.9); ctx.stroke();
      ctx.font = '800 13px Menlo, monospace';
      ctx.fillStyle = '#66ffcc';
      ctx.fillText('MPH', 58, 42);
      ctx.fillText('RPM', 164, 42);
    });
    bodyGroup.add(mBox(0.46, 0.14, 0.04, new THREE.MeshBasicMaterial({ map: dashTex }), 0.36, 1.00, 0.64));

    const swGroup = new THREE.Group();
    swGroup.position.set(0.36, 1.02, 0.48);
    swGroup.rotation.x = -0.35;
    swGroup.add(new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.02, 8, 18), A.darkTrimMat));
    swGroup.add(mBox(0.28, 0.03, 0.025, A.chromeMat, 0, 0, 0));
    bodyGroup.add(swGroup);
    steeringWheel = swGroup;

    // NYC Fare Meter: display ONLY on the driver-facing -Z face (matte black casing on top & sides!)
    const meterTex = makeTex(128, 64, (ctx, w, h) => {
      ctx.fillStyle = '#070a0d';
      ctx.fillRect(0, 0, w, h);
      ctx.font = '800 15px Menlo, monospace';
      ctx.fillStyle = '#00ff88';
      ctx.fillText('NYC RATE 1', 10, 22);
      ctx.font = '900 22px Menlo, monospace';
      ctx.fillStyle = '#ff4433';
      ctx.fillText('HIRED', 20, 48);
    });
    const meterFaceMat = new THREE.MeshBasicMaterial({ map: meterTex });
    const meterMesh = new THREE.Mesh(sharedBox(0.24, 0.11, 0.06), [
      A.darkTrimMat, A.darkTrimMat, A.darkTrimMat, A.darkTrimMat, A.darkTrimMat, meterFaceMat,
    ]);
    meterMesh.position.set(-0.04, 1.01, 0.64);
    bodyGroup.add(meterMesh);
  }

  return {
    root,
    bodyGroup,
    wheels,
    frontPivots,
    steeringWheel,
    setBraking(isBraking) {
      const mat = isBraking ? A.tailBrakeMat : A.tailDimMat;
      tailL.material = mat;
      tailR.material = mat;
      tailCenter.material = mat;
    },
  };
}

function mBox(w, h, d, mat, x, y, z) {
  const m = new THREE.Mesh(sharedBox(w, h, d), mat);
  m.position.set(x, y, z);
  return m;
}

/**
 * Builds instanced multi-material vehicle archetypes so ALL 65 NYC traffic vehicles + 260 spinning wheels
 * + 130 dynamic brake lights + 65 headlight beams render in ONLY ~24 DRAW CALLS TOTAL!
 */
function createInstancedArchetype(sceneGroup, A, type, count) {
  const meshes = [];
  const addLayer = (geos, mat) => {
    if (geos.length === 0) return;
    const im = new THREE.InstancedMesh(mergeNonIndexedGeos(geos), mat, count);
    im.frustumCulled = false;
    sceneGroup.add(im);
    meshes.push(im);
  };

  if (type === 'taxi') {
    addLayer([
      makeTransformedBox(1.88, 0.50, 4.66, 0, 0.54, 0),
      makeTransformedBox(1.80, 0.20, 1.52, 0, 0.84, 1.46, 0.055),
      makeTransformedBox(1.80, 0.24, 1.08, 0, 0.87, -1.72),
      makeTransformedBox(1.56, 0.09, 1.92, 0, 1.49, -0.22),
      makeTransformedBox(0.18, 0.11, 0.13, -1.00, 1.00, 0.62),
      makeTransformedBox(0.18, 0.11, 0.13, 1.00, 1.00, 0.62),
    ], A.taxiMat);
    addLayer([
      makeTransformedBox(1.62, 0.56, 2.04, 0, 1.18, -0.20),
      makeTransformedBox(1.58, 0.56, 0.08, 0, 1.18, 0.90, -0.45),
      makeTransformedBox(1.56, 0.54, 0.08, 0, 1.18, -1.26, 0.45),
      makeTransformedBox(1.92, 0.24, 0.22, 0, 0.34, 2.30),
      makeTransformedBox(1.92, 0.26, 0.22, 0, 0.35, -2.30),
    ], A.glassMat);
    addLayer([makeTransformedBox(1.90, 0.36, 2.28, 0, 0.62, -0.05)], A.taxiDoorMat);
    addLayer([makeTransformedBox(0.76, 0.24, 0.30, 0, 1.66, 0.02)], A.medallionMat);
    addLayer([
      makeTransformedBox(0.38, 0.15, 0.08, -0.66, 0.66, 2.33),
      makeTransformedBox(0.38, 0.15, 0.08, 0.66, 0.66, 2.33),
    ], A.headlightMat);
    addLayer([makeTransformedBox(0.38, 0.19, 0.04, 0, 0.62, -2.33)], A.plateMat);
  } else if (type === 'bus') {
    const busMats = [A.mtaSideMat, A.mtaSideMat, A.mtaBodyMat, A.darkTrimMat, A.mtaBodyMat, A.mtaRearMat];
    const shiftedBox = new THREE.BoxGeometry(2.48, 2.55, 11.4);
    shiftedBox.translate(0, 1.72, 0);
    const busInst = new THREE.InstancedMesh(shiftedBox, busMats, count);
    busInst.frustumCulled = false;
    sceneGroup.add(busInst);
    meshes.push(busInst);
    addLayer([
      makeTransformedBox(2.24, 1.15, 0.10, 0, 1.95, 5.71),
      makeTransformedBox(1.85, 0.28, 5.5, 0, 3.12, -0.6),
    ], A.glassMat);
    addLayer([makeTransformedBox(1.65, 0.34, 0.12, 0, 2.75, 5.72)], A.mtaDestMat);
    addLayer([
      makeTransformedBox(0.38, 0.22, 0.08, -0.88, 0.85, 5.72),
      makeTransformedBox(0.38, 0.22, 0.08, 0.88, 0.85, 5.72),
    ], A.headlightMat);
  } else if (type === 'suv') {
    addLayer([
      makeTransformedBox(1.98, 0.62, 5.05, 0, 0.62, 0),
      makeTransformedBox(1.70, 0.10, 2.75, 0, 1.56, -0.22),
    ], A.blackCarMat);
    addLayer([
      makeTransformedBox(1.76, 0.60, 2.95, 0, 1.22, -0.22),
      makeTransformedBox(1.98, 0.22, 0.18, 0, 0.36, -2.54),
    ], A.glassMat);
    addLayer([
      makeTransformedBox(0.38, 0.16, 0.08, -0.70, 0.74, 2.54),
      makeTransformedBox(0.38, 0.16, 0.08, 0.70, 0.74, 2.54),
    ], A.headlightMat);
  } else if (type === 'nypd') {
    addLayer([
      makeTransformedBox(1.98, 0.62, 4.75, 0, 0.62, 0),
      makeTransformedBox(1.70, 0.10, 1.98, 0, 1.56, -0.22),
    ], A.whiteMat);
    addLayer([makeTransformedBox(2.00, 0.36, 2.40, 0, 0.65, -0.05)], A.nypdDoorMat);
    addLayer([makeTransformedBox(1.76, 0.60, 2.15, 0, 1.22, -0.22)], A.glassMat);
    addLayer([makeTransformedBox(0.50, 0.14, 0.22, -0.28, 1.68, -0.1)], A.nypdRedMat);
    addLayer([makeTransformedBox(0.50, 0.14, 0.22, 0.28, 1.68, -0.1)], A.nypdBlueLightMat);
    addLayer([
      makeTransformedBox(0.38, 0.16, 0.08, -0.70, 0.74, 2.39),
      makeTransformedBox(0.38, 0.16, 0.08, 0.70, 0.74, 2.39),
    ], A.headlightMat);
  } else {
    // Box Delivery Truck
    addLayer([makeTransformedBox(2.25, 2.25, 4.40, 0, 1.85, -0.95)], A.whiteMat);
    addLayer([makeTransformedBox(2.05, 1.35, 1.95, 0, 1.22, 2.22)], A.silverCarMat);
    addLayer([makeTransformedBox(1.85, 0.65, 0.08, 0, 1.58, 3.21)], A.glassMat);
    addLayer([
      makeTransformedBox(0.34, 0.18, 0.08, -0.75, 0.78, 3.21),
      makeTransformedBox(0.34, 0.18, 0.08, 0.75, 0.78, 3.21),
    ], A.headlightMat);
  }
  return meshes;
}

export class TrafficSystem {
  constructor(scene, trafficSignals) {
    this.scene = scene;
    this.signals = trafficSignals;
    this.group = new THREE.Group();
    this.group.name = 'NYCTraffic';
    this.vehicles = [];
    this.parkedCabs = [];
    this.honkCooldown = 0;
    this.onHonk = null;
    this.dummy = new THREE.Object3D();
    this.wDummy = new THREE.Object3D();

    this._initTraffic();
    this._spawnIconicStationaryUnits();
    scene.add(this.group);
  }

  _pickType(allowBus = true) {
    const r = Math.random();
    if (r < 0.54) return 'taxi';
    if (r < 0.78) return 'suv';
    if (allowBus && r < 0.88) return 'bus';
    if (r < 0.94) return 'nypd';
    return 'truck';
  }

  _initTraffic() {
    const A = getSharedVehicleAssets();
    const av7 = STREETS_META.avenues['7th'];
    const crossZList = STREETS_META.crossStreets.map((s) => s.z);

    // 1. Spawn logical traffic vehicles on 7th Ave & cross streets
    const lane7X = [av7.x - 5.6, av7.x - 1.9, av7.x + 1.9, av7.x + 5.6];
    for (let li = 0; li < lane7X.length; li++) {
      const lx = lane7X[li];
      const carsInLane = 8;
      for (let k = 0; k < carsInLane; k++) {
        const type = this._pickType(li === 0 || li === 3);
        const startZ = -280 + k * (560 / carsInLane) + (Math.random() - 0.5) * 18;
        this.vehicles.push({
          type,
          length: type === 'bus' ? 11.8 : type === 'truck' ? 6.8 : type === 'suv' ? 5.2 : 4.8,
          axis: 'z',
          dir: 1,
          yaw: 0,
          laneKey: `7th_${li}`,
          laneCoord: lx,
          pos: startZ,
          minBound: -310,
          maxBound: 315,
          speed: 7.5 + Math.random() * 4.0,
          maxSpeed: type === 'bus' ? 9.2 : 11.5 + Math.random() * 3.5,
          stopPoints: crossZList.map((z) => z - 9.2),
          braking: false,
          wheelRot: Math.random() * 6,
          hidden: false,
        });
      }
    }

    const crossDefs = [
      { z: 213.5 - 4.4, dir: -1, num: 42, count: 6, allowBus: true },
      { z: 213.5 + 4.4, dir: 1, num: 42, count: 6, allowBus: true },
      { z: 128.1, dir: -1, num: 43, count: 4, allowBus: false },
      { z: 48.4, dir: 1, num: 44, count: 4, allowBus: false },
      { z: -31.4, dir: -1, num: 45, count: 4, allowBus: false },
      { z: -111.5, dir: 1, num: 46, count: 4, allowBus: false },
      { z: -191.1, dir: -1, num: 47, count: 4, allowBus: false },
      { z: -269.6, dir: 1, num: 48, count: 3, allowBus: false },
    ];
    const aveStopX = (dir) =>
      dir > 0
        ? [STREETS_META.avenues['8th'].x - 11.5, av7.x - 11.5, STREETS_META.avenues['6th'].x - 11.5]
        : [STREETS_META.avenues['8th'].x + 11.5, av7.x + 11.5, STREETS_META.avenues['6th'].x + 11.5];

    for (const cd of crossDefs) {
      for (let k = 0; k < cd.count; k++) {
        const type = this._pickType(cd.allowBus);
        const startX = -260 + k * (520 / cd.count) + (Math.random() - 0.5) * 24;
        this.vehicles.push({
          type,
          length: type === 'bus' ? 11.8 : type === 'truck' ? 6.8 : type === 'suv' ? 5.2 : 4.8,
          axis: 'x',
          dir: cd.dir,
          yaw: cd.dir > 0 ? Math.PI * 0.5 : -Math.PI * 0.5,
          laneKey: `st_${cd.num}_${cd.dir}`,
          laneCoord: cd.z,
          pos: startX,
          minBound: -285,
          maxBound: 285,
          speed: 7.0 + Math.random() * 3.5,
          maxSpeed: type === 'bus' ? 8.8 : 10.5 + Math.random() * 3.0,
          stopPoints: aveStopX(cd.dir),
          streetZ: cd.z,
          braking: false,
          wheelRot: Math.random() * 6,
          hidden: false,
        });
      }
    }

    // 2. Partition vehicles by archetype & build ultra-fast InstancedMeshes (~24 draw calls TOTAL!)
    this.archetypes = {};
    for (const t of ['taxi', 'bus', 'suv', 'nypd', 'truck']) {
      const list = this.vehicles.filter((v) => v.type === t);
      list.forEach((v, i) => { v.archIdx = i; });
      if (list.length > 0) {
        this.archetypes[t] = {
          list,
          meshes: createInstancedArchetype(this.group, A, t, list.length),
        };
      }
    }

    // 3. Global InstancedMesh for ALL ~268 traffic tires + ALL dynamic brake lights + ALL headlight ground pools!
    const totalV = this.vehicles.length;
    this.tireInst = new THREE.InstancedMesh(A.wheelGeo, A.tireMat, totalV * 4);
    this.tireInst.frustumCulled = false;
    this.group.add(this.tireInst);

    const brakeGeo = new THREE.BoxGeometry(0.42, 0.18, 0.08);
    const brakeMat = new THREE.MeshBasicMaterial({ color: 0xffffff });
    this.brakeInst = new THREE.InstancedMesh(brakeGeo, brakeMat, totalV * 2);
    this.brakeInst.frustumCulled = false;
    this.group.add(this.brakeInst);

    this.beamInst = new THREE.InstancedMesh(A.headBeamGeo, A.headBeamMat, totalV);
    this.beamInst.frustumCulled = false;
    this.group.add(this.beamInst);

    this.colBrakeOn = new THREE.Color(3.8, 0.14, 0.09);
    this.colBrakeDim = new THREE.Color(1.3, 0.08, 0.06);
  }

  _spawnIconicStationaryUnits() {
    // Curbside Waiting NYC Yellow Cabs ready for player to hop in with [E]!
    const cabSpots = [
      { x: 9.2, z: -134.0, ry: 0.0, label: '46th & 7th Ave (Duffy Square)' },
      { x: 9.2, z: -58.0, ry: 0.0, label: '45th & 7th Ave (Marriott / 1540 Bway)' },
      { x: 9.2, z: 86.0, ry: 0.0, label: '43rd & 7th Ave (Paramount / One TS)' },
    ];
    for (const cs of cabSpots) {
      const cab = buildYellowCabMesh(false);
      cab.root.position.set(cs.x, 0, cs.z);
      cab.root.rotation.y = cs.ry;
      this.group.add(cab.root);
      this.parkedCabs.push({
        mesh: cab,
        x: cs.x,
        z: cs.z,
        ry: cs.ry,
        label: cs.label,
        taken: false,
      });
    }
  }

  findNearestEnterableCab(px, pz, maxDist = 7.0) {
    let best = null;
    let bestD = maxDist;
    for (const pc of this.parkedCabs) {
      if (pc.taken) continue;
      const d = Math.hypot(pc.x - px, pc.z - pz);
      if (d < bestD) {
        bestD = d;
        best = { source: 'parked', obj: pc, x: pc.x, z: pc.z, ry: pc.ry, dist: d };
      }
    }
    for (const v of this.vehicles) {
      if (v.type !== 'taxi' || v.hidden) continue;
      const vx = v.axis === 'z' ? v.laneCoord : v.pos;
      const vz = v.axis === 'z' ? v.pos : v.laneCoord;
      const d = Math.hypot(vx - px, vz - pz);
      if (d < bestD && v.speed < 8.5) {
        bestD = d;
        best = { source: 'traffic', obj: v, x: vx, z: vz, ry: v.yaw, dist: d };
      }
    }
    return best;
  }

  update(dt, playerPos, playerCarPos, isDriving) {
    if (this.honkCooldown > 0) this.honkCooldown -= dt;

    const byLane = {};
    for (const v of this.vehicles) {
      if (v.hidden) continue;
      (byLane[v.laneKey] ||= []).push(v);
    }

    const d = this.dummy;
    const wd = this.wDummy;

    for (let vi = 0; vi < this.vehicles.length; vi++) {
      const v = this.vehicles[vi];
      if (v.hidden) {
        d.position.set(0, -50, 0);
        d.scale.setScalar(0.001);
        d.updateMatrix();
        const arch = this.archetypes[v.type];
        if (arch) for (const im of arch.meshes) im.setMatrixAt(v.archIdx, d.matrix);
        this.beamInst.setMatrixAt(vi, d.matrix);
        for (let k = 0; k < 4; k++) this.tireInst.setMatrixAt(vi * 4 + k, d.matrix);
        for (let k = 0; k < 2; k++) this.brakeInst.setMatrixAt(vi * 2 + k, d.matrix);
        continue;
      }

      let targetSpeed = v.maxSpeed;
      let blockedByPlayer = false;

      // 1. Traffic signal stop lines
      for (const sp of v.stopPoints) {
        const distToStop = (sp - v.pos) * v.dir;
        if (distToStop > 0.5 && distToStop < 24.0) {
          const checkZ = v.axis === 'z' ? sp + 9.2 * v.dir : v.streetZ;
          const ph = this.signals.getPhase(checkZ);
          const light = v.axis === 'z' ? ph.ave : ph.cross;
          if (light === 'red' || (light === 'yellow' && distToStop > 6.5)) {
            if (distToStop < v.length * 0.5 + 1.8) targetSpeed = 0;
            else targetSpeed = Math.min(targetSpeed, (distToStop - v.length * 0.5) * 0.72);
          }
          break;
        }
      }

      // 2. Car-following headway
      const peers = byLane[v.laneKey];
      for (const other of peers) {
        if (other === v) continue;
        const gap = (other.pos - v.pos) * v.dir - (v.length * 0.5 + other.length * 0.5);
        if (gap > -1.0 && gap < 18.0) {
          if (gap < 2.4) targetSpeed = 0;
          else targetSpeed = Math.min(targetSpeed, Math.max(0, (gap - 2.0) * 0.75));
        }
      }

      // 3. Yield to player & honk!
      const vx = v.axis === 'z' ? v.laneCoord : v.pos;
      const vz = v.axis === 'z' ? v.pos : v.laneCoord;
      const obstacles = [playerPos];
      if (isDriving && playerCarPos) obstacles.push(playerCarPos);

      for (const ob of obstacles) {
        if (!ob) continue;
        const dx = ob.x - vx;
        const dz = ob.z - vz;
        const ahead = v.axis === 'z' ? dz * v.dir : dx * v.dir;
        const lateral = Math.abs(v.axis === 'z' ? dx : dz);
        const safeLat = isDriving ? 2.6 : 1.7;
        const safeAhead = v.length * 0.5 + (isDriving ? 5.2 : 3.2);
        if (lateral < safeLat && ahead > 0.5 && ahead < safeAhead + 9.0) {
          if (ahead < safeAhead) {
            targetSpeed = 0;
            blockedByPlayer = true;
          } else {
            targetSpeed = Math.min(targetSpeed, (ahead - safeAhead) * 0.9);
          }
        }
      }

      if (blockedByPlayer && this.honkCooldown <= 0 && Math.hypot(vx - playerPos.x, vz - playerPos.z) < 22) {
        this.honkCooldown = 2.8 + Math.random() * 2.5;
        if (this.onHonk) this.onHonk(vx, vz);
      }

      const prevSpeed = v.speed;
      const accel = targetSpeed < v.speed ? 14.0 : 5.2;
      v.speed += Math.sign(targetSpeed - v.speed) * Math.min(Math.abs(targetSpeed - v.speed), accel * dt);
      v.braking = v.speed < prevSpeed - 0.05 || (v.speed < 0.4 && targetSpeed < 0.2);

      v.pos += v.speed * v.dir * dt;
      if (v.dir > 0 && v.pos > v.maxBound) v.pos = v.minBound;
      if (v.dir < 0 && v.pos < v.minBound) v.pos = v.maxBound;

      const cx = v.axis === 'z' ? v.laneCoord : v.pos;
      const cz = v.axis === 'z' ? v.pos : v.laneCoord;
      v.wheelRot += (v.speed * dt) / (v.type === 'bus' ? 0.48 : 0.34);

      // Update instanced body matrices
      d.position.set(cx, 0, cz);
      d.rotation.set(0, v.yaw, 0);
      d.scale.set(1, 1, 1);
      d.updateMatrix();
      const arch = this.archetypes[v.type];
      if (arch) for (const im of arch.meshes) im.setMatrixAt(v.archIdx, d.matrix);

      // Update headlight ground glow pool
      const fx = Math.sin(v.yaw), fz = Math.cos(v.yaw);
      const rx = Math.cos(v.yaw), rz = -Math.sin(v.yaw);
      const beamDist = v.length * 0.5 + 2.8;
      wd.position.set(cx + fx * beamDist, 0.035, cz + fz * beamDist);
      wd.rotation.set(0, v.yaw, 0);
      wd.scale.set(v.type === 'bus' ? 1.25 : 1.0, 1, 1);
      wd.updateMatrix();
      this.beamInst.setMatrixAt(vi, wd.matrix);

      // Update 4 instanced tires
      const isBus = v.type === 'bus';
      const wOffX = isBus ? 1.18 : 0.92;
      const wOffF = isBus ? 3.6 : (v.type === 'truck' ? 2.0 : 1.44);
      const wOffR = isBus ? -3.4 : (v.type === 'truck' ? -1.8 : -1.44);
      const wY = isBus ? 0.48 : 0.34;
      const wS = isBus ? 1.38 : 1.0;
      const wCoords = [
        [-wOffX, wOffF], [wOffX, wOffF],
        [-wOffX, wOffR], [wOffX, wOffR],
      ];
      for (let k = 0; k < 4; k++) {
        const [lx, lz] = wCoords[k];
        wd.position.set(cx + rx * lx + fx * lz, wY, cz + rz * lx + fz * lz);
        wd.rotation.order = 'YXZ';
        wd.rotation.set(v.wheelRot, v.yaw, 0);
        wd.scale.setScalar(wS);
        wd.updateMatrix();
        this.tireInst.setMatrixAt(vi * 4 + k, wd.matrix);
      }

      // Update 2 instanced dynamic taillights / brake lights!
      const rearDist = -v.length * 0.5 + 0.04;
      const tOffX = isBus ? 1.0 : 0.68;
      const tY = isBus ? 1.05 : 0.76;
      const bCol = v.braking ? this.colBrakeOn : this.colBrakeDim;
      for (let k = 0; k < 2; k++) {
        const sx = k === 0 ? -tOffX : tOffX;
        wd.position.set(cx + rx * sx + fx * rearDist, tY, cz + rz * sx + fz * rearDist);
        wd.rotation.set(0, v.yaw, 0);
        wd.scale.set(1, isBus ? 2.1 : 1.0, 1);
        wd.updateMatrix();
        this.brakeInst.setMatrixAt(vi * 2 + k, wd.matrix);
        this.brakeInst.setColorAt(vi * 2 + k, bCol);
      }
    }

    for (const k in this.archetypes) {
      for (const im of this.archetypes[k].meshes) im.instanceMatrix.needsUpdate = true;
    }
    this.tireInst.instanceMatrix.needsUpdate = true;
    this.brakeInst.instanceMatrix.needsUpdate = true;
    if (this.brakeInst.instanceColor) this.brakeInst.instanceColor.needsUpdate = true;
    this.beamInst.instanceMatrix.needsUpdate = true;
  }
}

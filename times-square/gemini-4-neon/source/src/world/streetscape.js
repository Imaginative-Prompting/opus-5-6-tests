import * as THREE from 'three';
import { STREETS_META } from '../data/timesSquareMap.js';

function makeSignTexture(text, bg = '#0b6633', fg = '#ffffff', w = 256, h = 64) {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  const ctx = c.getContext('2d');
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, w, h);
  ctx.strokeStyle = fg;
  ctx.lineWidth = 4;
  ctx.strokeRect(4, 4, w - 8, h - 8);
  ctx.font = `900 ${Math.round(h * 0.56)}px "Helvetica Neue", Arial, sans-serif`;
  ctx.fillStyle = fg;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(text, w * 0.5, h * 0.53);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

function createSteamPuffTexture() {
  const S = 128;
  const c = document.createElement('canvas');
  c.width = S;
  c.height = S;
  const ctx = c.getContext('2d');
  const g = ctx.createRadialGradient(S * 0.5, S * 0.5, 4, S * 0.5, S * 0.5, S * 0.5);
  g.addColorStop(0.0, 'rgba(235, 240, 255, 0.52)');
  g.addColorStop(0.45, 'rgba(210, 222, 245, 0.24)');
  g.addColorStop(1.0, 'rgba(200, 215, 240, 0.0)');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, S, S);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

export function buildStreetscape(scene, trafficSignals) {
  const group = new THREE.Group();
  group.name = 'TimesSquareStreetscape';

  const darkPoleMat = new THREE.MeshStandardMaterial({ color: 0x22262e, roughness: 0.42, metalness: 0.82 });
  const trafficYellowMat = new THREE.MeshStandardMaterial({ color: 0xe8a812, roughness: 0.38, metalness: 0.35 });
  const steelMat = new THREE.MeshStandardMaterial({ color: 0xadb4bf, roughness: 0.28, metalness: 0.9 });
  const warmLampMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.6, 2.25, 1.65) });

  const dummy = new THREE.Object3D();

  // =========================================================================
  // 1. NYC COBRA-HEAD STREET LAMPS ALONG 7TH AVE, PLAZAS & CROSS STREETS (Instanced!)
  // =========================================================================
  const lampPositions = [];
  const av7 = STREETS_META.avenues['7th'];
  // Along both curbs of 7th Ave from 41st to 49th St
  for (let z = -260; z <= 250; z += 26) {
    // Skip direct cross-street roadways
    if (STREETS_META.crossStreets.some((s) => Math.abs(z - s.z) < s.width * 0.5 + 3.5)) continue;
    lampPositions.push([av7.x - av7.width * 0.5 - 0.65, z, Math.PI * 0.5]); // West curb arm pointing East (+X)
    lampPositions.push([av7.x + av7.width * 0.5 + 0.65, z, -Math.PI * 0.5]); // East curb arm pointing West (-X)
  }
  // Along 42nd St & 45th/46th/47th side streets
  for (const x of [-90, -55, -28, 42, 78, 118]) {
    lampPositions.push([x, 213.5 - 10.2, 0]);
    lampPositions.push([x, 213.5 + 10.2, Math.PI]);
  }
  // Broadway plaza pedestrian light poles
  for (const [px, pz, ry] of [
    [-28, -148, 0.2], [-22, -130, 0.2], [-15, -75, 0.1], [-12, -52, 0.1],
    [20, -4, -0.15], [24, 24, -0.15], [24, 78, -0.15], [32, 110, -0.15],
  ]) {
    lampPositions.push([px, pz, ry]);
  }

  const poleInst = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.09, 0.14, 8.6, 8), darkPoleMat, lampPositions.length);
  const armInst = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.055, 0.07, 2.3, 6), darkPoleMat, lampPositions.length);
  const headInst = new THREE.InstancedMesh(new THREE.BoxGeometry(0.38, 0.16, 0.72), warmLampMat, lampPositions.length);

  lampPositions.forEach(([x, z, ry], i) => {
    dummy.position.set(x, 4.46, z);
    dummy.rotation.set(0, ry, 0);
    dummy.updateMatrix();
    poleInst.setMatrixAt(i, dummy.matrix);

    const dx = Math.sin(ry), dz = Math.cos(ry);
    dummy.position.set(x + dx * 1.05, 8.55, z + dz * 1.05);
    dummy.rotation.set(Math.PI * 0.44, ry, 0);
    dummy.updateMatrix();
    armInst.setMatrixAt(i, dummy.matrix);

    dummy.position.set(x + dx * 2.05, 8.70, z + dz * 2.05);
    dummy.rotation.set(0, ry, 0);
    dummy.updateMatrix();
    headInst.setMatrixAt(i, dummy.matrix);
  });
  poleInst.instanceMatrix.needsUpdate = true;
  armInst.instanceMatrix.needsUpdate = true;
  headInst.instanceMatrix.needsUpdate = true;
  group.add(poleInst, armInst, headInst);

  // =========================================================================
  // 2. SYNCHRONIZED NYC TRAFFIC LIGHTS + PEDESTRIAN WALK SIGNALS + STREET NAME BLADES!
  // =========================================================================
  // Dynamic signal lens materials updated per intersection!
  const signalGroups = [];
  const lensGeo = new THREE.SphereGeometry(0.14, 8, 6);
  const housingGeo = new THREE.BoxGeometry(0.38, 1.05, 0.34);
  const mastPoleGeo = new THREE.CylinderGeometry(0.12, 0.16, 6.8, 8);
  const mastArmGeo = new THREE.CylinderGeometry(0.075, 0.10, 5.4, 8);

  const ave7SignTex = makeSignTexture('7 AV', '#0b6633', '#ffffff', 256, 64);
  const bwaySignTex = makeSignTexture('BROADWAY', '#0b6633', '#ffffff', 256, 64);
  const oneWayTex = makeSignTexture('ONE WAY →', '#111318', '#ffffff', 256, 72);

  // Build full NYC traffic light poles at EVERY 7th Ave intersection (42nd..48th St!)
  for (const st of STREETS_META.crossStreets) {
    if (st.num < 42 || st.num > 48) continue;
    const sz = st.z;
    const sw = st.width * 0.5;
    const aw = av7.width * 0.5;
    const stSignTex = makeSignTexture(st.name, '#0b6633', '#ffffff', 256, 64);

    // Place signal mast arms on NW & SE corners facing oncoming 7th Ave southbound traffic and cross traffic!
    const corners = [
      { x: av7.x - aw - 0.85, z: sz + sw + 0.85, armDirX: 1, armDirZ: 0, faceAve: true }, // SW corner (faces North -Z toward oncoming 7th Ave!)
      { x: av7.x + aw + 0.85, z: sz - sw - 0.85, armDirX: -1, armDirZ: 0, faceAve: false }, // NE corner (faces cross street!)
    ];

    // Per-intersection live emissive materials for ave & cross signals
    const aveRed = new THREE.MeshBasicMaterial({ color: 0x220404 });
    const aveYel = new THREE.MeshBasicMaterial({ color: 0x221a04 });
    const aveGrn = new THREE.MeshBasicMaterial({ color: 0x04220e });
    const crsRed = new THREE.MeshBasicMaterial({ color: 0x220404 });
    const crsYel = new THREE.MeshBasicMaterial({ color: 0x221a04 });
    const crsGrn = new THREE.MeshBasicMaterial({ color: 0x04220e });
    const pedAveMat = new THREE.MeshBasicMaterial({ color: 0xff5511 });

    signalGroups.push({ z: sz, aveRed, aveYel, aveGrn, crsRed, crsYel, crsGrn, pedAveMat });

    for (const c of corners) {
      const pole = new THREE.Mesh(mastPoleGeo, darkPoleMat);
      pole.position.set(c.x, 3.55, c.z);
      group.add(pole);

      const arm = new THREE.Mesh(mastArmGeo, darkPoleMat);
      arm.rotation.z = Math.PI * 0.5;
      arm.position.set(c.x + c.armDirX * 2.6, 6.35, c.z);
      group.add(arm);

      // NYC Yellow Traffic Signal Head hanging over the avenue!
      const headX = c.x + c.armDirX * 4.5;
      const head = new THREE.Mesh(housingGeo, trafficYellowMat);
      head.position.set(headX, 5.78, c.z);
      group.add(head);

      // Lenses facing North (-Z, oncoming 7th Ave southbound drivers!)
      const rLens = new THREE.Mesh(lensGeo, aveRed); rLens.position.set(headX, 6.08, c.z - 0.16);
      const yLens = new THREE.Mesh(lensGeo, aveYel); yLens.position.set(headX, 5.78, c.z - 0.16);
      const gLens = new THREE.Mesh(lensGeo, aveGrn); gLens.position.set(headX, 5.48, c.z - 0.16);
      group.add(rLens, yLens, gLens);

      // Secondary cross-street signal head on the pole itself (facing east/west!)
      const cHead = new THREE.Mesh(housingGeo, trafficYellowMat);
      cHead.position.set(c.x, 4.15, c.z);
      group.add(cHead);
      const dirX = c.armDirX > 0 ? 0.17 : -0.17;
      const cr = new THREE.Mesh(lensGeo, crsRed); cr.position.set(c.x + dirX, 4.45, c.z);
      const cy = new THREE.Mesh(lensGeo, crsYel); cy.position.set(c.x + dirX, 4.15, c.z);
      const cg = new THREE.Mesh(lensGeo, crsGrn); cg.position.set(c.x + dirX, 3.85, c.z);
      group.add(cr, cy, cg);

      // Pedestrian WALK / DON'T WALK glowing box at eye-plus height (y = 2.8m)
      const pedBox = new THREE.Mesh(new THREE.BoxGeometry(0.32, 0.36, 0.28), darkPoleMat);
      pedBox.position.set(c.x + c.armDirX * 0.24, 2.85, c.z);
      const pedLens = new THREE.Mesh(new THREE.PlaneGeometry(0.24, 0.26), pedAveMat);
      pedLens.position.set(c.x + c.armDirX * 0.41, 2.85, c.z);
      pedLens.rotation.y = c.armDirX > 0 ? Math.PI * 0.5 : -Math.PI * 0.5;
      group.add(pedBox, pedLens);

      // Authentic Manhattan Green Street Name Blades on every 7th Ave corner!
      const blade1 = new THREE.Mesh(new THREE.BoxGeometry(1.45, 0.34, 0.04), new THREE.MeshBasicMaterial({ map: stSignTex }));
      blade1.position.set(c.x, 4.95, c.z);
      const blade2 = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.34, 1.25), new THREE.MeshBasicMaterial({ map: c.faceAve ? ave7SignTex : bwaySignTex }));
      blade2.position.set(c.x, 5.32, c.z);
      group.add(blade1, blade2);

      // Black-and-white NYC ONE WAY sign below street blade
      if (st.num !== 42) {
        const ow = new THREE.Mesh(new THREE.BoxGeometry(0.95, 0.30, 0.03), new THREE.MeshBasicMaterial({ map: oneWayTex }));
        ow.position.set(c.x, 3.42, c.z);
        if (st.oneway < 0) ow.rotation.y = Math.PI;
        group.add(ow);
      }
    }
  }

  // =========================================================================
  // 3. STAINLESS STEEL ANTI-RAM SECURITY BOLLARDS LINING BROADWAY PLAZAS!
  // =========================================================================
  const bollardSpots = [];
  // Along the 7th Ave edge of every Snøhetta pedestrian plaza (classic post-2017 Times Square!)
  const plazaEdges = [
    // Duffy Square & 45-46 West plaza edge along X = -6.0
    { x: -6.1, z0: -184, z1: -118, step: 2.3 },
    { x: -6.1, z0: -104, z1: -38, step: 2.3 },
    // 44-45, 43-44, 42-43 East plaza edge along X = +11.6
    { x: 11.6, z0: -24, z1: 42, step: 2.3 },
    { x: 11.6, z0: 55, z1: 121, step: 2.3 },
    { x: 11.6, z0: 135, z1: 202, step: 2.3 },
  ];
  for (const e of plazaEdges) {
    for (let z = e.z0; z <= e.z1; z += e.step) {
      bollardSpots.push([e.x, z]);
    }
  }
  // Cross-street protection bollards at the north & south mouths of the plazas
  for (const [z, x0, x1] of [
    [-118.2, -32, -8], [-104.5, -31, -8], [-38.0, -20, -8],
    [-24.8, 13.5, 22], [42.0, 13.5, 28], [54.6, 13.5, 30], [121.8, 13.5, 40], [134.5, 13.5, 44],
  ]) {
    for (let x = x0; x <= x1; x += 2.2) {
      bollardSpots.push([x, z]);
    }
  }
  const bollardMesh = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.11, 0.12, 0.96, 8), steelMat, bollardSpots.length);
  bollardSpots.forEach(([x, z], i) => {
    dummy.position.set(x, 0.64, z);
    dummy.rotation.set(0, 0, 0);
    dummy.updateMatrix();
    bollardMesh.setMatrixAt(i, dummy.matrix);
  });
  bollardMesh.instanceMatrix.needsUpdate = true;
  group.add(bollardMesh);

  // =========================================================================
  // 4. TIMES SQUARE ALLIANCE RED BISTRO TABLES, CHAIRS & SNØHETTA GRANITE BENCHES!
  // =========================================================================
  const tableSpots = [
    // Duffy Square plaza seating
    [-19, -148], [-13, -144], [-22, -138], [-15, -135], [-25, -128], [-18, -126],
    // 45th-46th Broadway plaza (facing Marriott Marquis!)
    [-16, -94], [-11, -82], [-18, -76], [-13, -64], [-17, -54], [-12, -46],
    // 44th-45th Broadway plaza
    [16, -12], [20, -2], [17, 10], [21, 20], [18, 30],
    // 43rd-44th Broadway plaza (north of Armed Forces Recruiting Station)
    [18, 66], [23, 74], [19, 82], [25, 88], [24, 114],
    // 42nd-43rd plaza beside Nasdaq & One Times Square
    [32, 146], [36, 158], [38, 172], [42, 186],
  ];
  const redBistroMat = new THREE.MeshStandardMaterial({ color: 0xc91828, roughness: 0.42, metalness: 0.25 });
  const tableTopInst = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.46, 0.46, 0.05, 12), redBistroMat, tableSpots.length);
  const tableLegInst = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.04, 0.06, 0.74, 6), darkPoleMat, tableSpots.length);
  const chairSeatInst = new THREE.InstancedMesh(new THREE.BoxGeometry(0.42, 0.05, 0.42), redBistroMat, tableSpots.length * 2);
  const chairBackInst = new THREE.InstancedMesh(new THREE.BoxGeometry(0.42, 0.45, 0.05), redBistroMat, tableSpots.length * 2);

  tableSpots.forEach(([x, z], i) => {
    dummy.position.set(x, 0.92, z);
    dummy.rotation.set(0, 0, 0);
    dummy.updateMatrix();
    tableTopInst.setMatrixAt(i, dummy.matrix);

    dummy.position.set(x, 0.54, z);
    dummy.updateMatrix();
    tableLegInst.setMatrixAt(i, dummy.matrix);

    // Pair of red chairs flanking each bistro table
    for (let c = 0; c < 2; c++) {
      const ang = i * 0.7 + c * Math.PI;
      const cx = x + Math.cos(ang) * 0.76;
      const cz = z + Math.sin(ang) * 0.76;
      dummy.position.set(cx, 0.62, cz);
      dummy.rotation.set(0, -ang + Math.PI * 0.5, 0);
      dummy.updateMatrix();
      chairSeatInst.setMatrixAt(i * 2 + c, dummy.matrix);

      dummy.position.set(cx + Math.cos(ang) * 0.19, 0.86, cz + Math.sin(ang) * 0.19);
      dummy.updateMatrix();
      chairBackInst.setMatrixAt(i * 2 + c, dummy.matrix);
    }
  });
  tableTopInst.instanceMatrix.needsUpdate = true;
  tableLegInst.instanceMatrix.needsUpdate = true;
  chairSeatInst.instanceMatrix.needsUpdate = true;
  chairBackInst.instanceMatrix.needsUpdate = true;
  group.add(tableTopInst, tableLegInst, chairSeatInst, chairBackInst);

  // Snøhetta sculptural long dark granite plaza benches!
  const benchMat = new THREE.MeshStandardMaterial({ color: 0x373c46, roughness: 0.48, metalness: 0.18 });
  const benchSpots = [
    [-9.2, -152, 0.05], [-9.2, -138, 0.05],
    [-9.0, -72, 0.08], [-9.0, -56, 0.08],
    [14.2, 4, -0.14], [14.6, 22, -0.14],
    [14.8, 72, -0.14], [27.0, 152, -0.22],
  ];
  const benchInst = new THREE.InstancedMesh(new THREE.BoxGeometry(0.85, 0.52, 5.2), benchMat, benchSpots.length);
  benchSpots.forEach(([x, z, ry], i) => {
    dummy.position.set(x, 0.43, z);
    dummy.rotation.set(0, ry, 0);
    dummy.updateMatrix();
    benchInst.setMatrixAt(i, dummy.matrix);
  });
  benchInst.instanceMatrix.needsUpdate = true;
  group.add(benchInst);

  // =========================================================================
  // 5. ICONIC NYC CON-ED ORANGE & WHITE STEAM STACKS + BILLOWING RISING STEAM PLUMES!
  // =========================================================================
  const steamStackTex = (() => {
    const c = document.createElement('canvas');
    c.width = 128; c.height = 256;
    const ctx = c.getContext('2d');
    for (let y = 0; y < 256; y += 32) {
      ctx.fillStyle = (y / 32) % 2 === 0 ? '#ff5514' : '#f2f2f4';
      ctx.fillRect(0, y, 128, 32);
    }
    const t = new THREE.CanvasTexture(c);
    t.colorSpace = THREE.SRGBColorSpace;
    return t;
  })();
  const stackMat = new THREE.MeshStandardMaterial({ map: steamStackTex, roughness: 0.55 });
  const steamSpots = [
    { x: -1.8, z: -86, hasStack: true },    // Iconic ConEd chimney on 7th Ave near 45th-46th!
    { x: 6.4, z: 22, hasStack: true },      // Steaming stack near 44th & 7th!
    { x: -2.2, z: 162, hasStack: true },    // Near 42nd-43rd One Times Square!
    { x: 34.0, z: 207, hasStack: false },   // Street grate steam on 42nd St!
    { x: -26.0, z: -113, hasStack: false }, // Side street grate steam on 46th St!
  ];
  for (const s of steamSpots) {
    if (s.hasStack) {
      const coneBase = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.58, 0.4, 12), stackMat);
      coneBase.position.set(s.x, 0.2, s.z);
      const pipe = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.30, 3.1, 12), stackMat);
      pipe.position.set(s.x, 1.75, s.z);
      group.add(coneBase, pipe);
    }
  }

  // Animated rising soft volumetric steam puffs (single Points draw call!)
  const puffsPerVent = 22;
  const totalPuffs = steamSpots.length * puffsPerVent;
  const puffPos = new Float32Array(totalPuffs * 3);
  const puffPhase = new Float32Array(totalPuffs);
  const puffOrigins = [];
  for (let vi = 0; vi < steamSpots.length; vi++) {
    const s = steamSpots[vi];
    for (let k = 0; k < puffsPerVent; k++) {
      const idx = vi * puffsPerVent + k;
      puffOrigins.push([s.x, s.hasStack ? 3.25 : 0.25, s.z, (Math.random() - 0.5) * 0.5]);
      puffPhase[idx] = k / puffsPerVent;
      puffPos[idx * 3] = s.x;
      puffPos[idx * 3 + 1] = 3.25;
      puffPos[idx * 3 + 2] = s.z;
    }
  }
  const steamGeo = new THREE.BufferGeometry();
  steamGeo.setAttribute('position', new THREE.BufferAttribute(puffPos, 3));
  const steamMat = new THREE.PointsMaterial({
    map: createSteamPuffTexture(),
    size: 5.4,
    transparent: true,
    opacity: 0.42,
    depthWrite: false,
    blending: THREE.NormalBlending,
    color: 0xdce6ff,
  });
  const steamPoints = new THREE.Points(steamGeo, steamMat);
  group.add(steamPoints);

  // =========================================================================
  // 6. CLASSIC NYC HOT DOG / HALAL FOOD CARTS (Unmistakable Manhattan street life!)
  // =========================================================================
  const cartSpots = [
    { x: 14.5, z: -116.5, ry: 0, label: 'HALAL • GYRO' },
    { x: -11.0, z: 53.2, ry: Math.PI, label: 'NYC HOT DOGS' },
    { x: 15.2, z: 42.5, ry: Math.PI * 0.5, label: 'PRETZELS • NUTS' },
    { x: -10.8, z: 133.5, ry: 0, label: 'HALAL • COFFEE' },
  ];
  const cartMetalMat = new THREE.MeshStandardMaterial({ color: 0xc8cfd8, roughness: 0.22, metalness: 0.92 });
  const umbRedMat = new THREE.MeshStandardMaterial({ color: 0xe62429, roughness: 0.6 });
  const umbYelMat = new THREE.MeshStandardMaterial({ color: 0xffc814, roughness: 0.6 });

  for (let i = 0; i < cartSpots.length; i++) {
    const cs = cartSpots[i];
    const cart = new THREE.Group();
    cart.position.set(cs.x, 0.17, cs.z);
    cart.rotation.y = cs.ry;
    // Stainless steel cart body
    cart.add(meshBox(2.2, 1.35, 1.15, cartMetalMat, 0, 0.92, 0));
    // Glowing illuminated food menu board
    const signTex = makeSignTexture(cs.label, i % 2 === 0 ? '#d92218' : '#0b4499', '#ffeb66', 256, 64);
    const signBoard = new THREE.Mesh(new THREE.BoxGeometry(2.05, 0.46, 0.06), new THREE.MeshBasicMaterial({ map: signTex }));
    signBoard.position.set(0, 1.32, 0.6);
    cart.add(signBoard);
    // Warm food lamp glow inside serving glass
    cart.add(meshBox(1.85, 0.42, 0.95, new THREE.MeshBasicMaterial({ color: new THREE.Color(1.9, 1.45, 0.8) }), 0, 1.82, 0));
    // Classic striped NYC street-cart umbrella overhead!
    cart.add(meshCyl(0.04, 0.04, 2.7, darkPoleMat, 0, 1.5, 0));
    const umb = new THREE.Mesh(new THREE.ConeGeometry(1.65, 0.55, 8), i % 2 === 0 ? umbRedMat : umbYelMat);
    umb.position.set(0, 2.85, 0);
    cart.add(umb);
    // Wheels
    cart.add(meshCyl(0.32, 0.32, 0.1, darkPoleMat, -0.75, 0.32, 0.62, Math.PI * 0.5));
    cart.add(meshCyl(0.32, 0.32, 0.1, darkPoleMat, 0.75, 0.32, 0.62, Math.PI * 0.5));
    group.add(cart);
  }

  // =========================================================================
  // 7. NYC FIRE HYDRANTS & GREEN WIRE TRASH CANS (Instanced!)
  // =========================================================================
  const hydrantSpots = [
    [-6.6, -155], [12.1, -136], [-6.6, -65], [12.1, -60], [-6.6, 12],
    [12.1, 22], [-6.6, 86], [12.1, 88], [-6.6, 165], [12.1, 168],
  ];
  const hydMat = new THREE.MeshStandardMaterial({ color: 0xb8bcc4, roughness: 0.45, metalness: 0.75 });
  const hydInst = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.16, 0.19, 0.85, 8), hydMat, hydrantSpots.length);
  hydrantSpots.forEach(([x, z], i) => {
    dummy.position.set(x, 0.58, z);
    dummy.rotation.set(0, 0, 0);
    dummy.updateMatrix();
    hydInst.setMatrixAt(i, dummy.matrix);
  });
  hydInst.instanceMatrix.needsUpdate = true;
  group.add(hydInst);

  const trashSpots = [
    [-7.2, -182], [-7.2, -120], [12.8, -118], [-7.2, -102], [12.8, -40],
    [-7.2, -38], [12.8, -24], [12.8, 42], [-7.2, 54], [12.8, 120], [12.8, 136], [-7.2, 202],
  ];
  const trashMat = new THREE.MeshStandardMaterial({ color: 0x1e4c2e, roughness: 0.65, metalness: 0.45 });
  const trashInst = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.28, 0.24, 0.88, 10), trashMat, trashSpots.length);
  trashSpots.forEach(([x, z], i) => {
    dummy.position.set(x, 0.60, z);
    dummy.rotation.set(0, 0, 0);
    dummy.updateMatrix();
    trashInst.setMatrixAt(i, dummy.matrix);
  });
  trashInst.instanceMatrix.needsUpdate = true;
  group.add(trashInst);

  scene.add(group);

  // Signal lens bright HDR colors
  const ON_RED = new THREE.Color(3.6, 0.14, 0.10);
  const ON_YEL = new THREE.Color(3.4, 2.25, 0.12);
  const ON_GRN = new THREE.Color(0.12, 3.3, 0.68);
  const OFF_DIM = new THREE.Color(0.08, 0.08, 0.08);
  const PED_WALK = new THREE.Color(2.4, 2.5, 2.6);
  const PED_DONT = new THREE.Color(2.8, 0.55, 0.08);

  return {
    group,
    update(t, dt) {
      // 1. Sync every traffic signal lens with real NYC signal controller!
      for (const sg of signalGroups) {
        const ph = trafficSignals.getPhase(sg.z);
        sg.aveRed.color.copy(ph.ave === 'red' ? ON_RED : OFF_DIM);
        sg.aveYel.color.copy(ph.ave === 'yellow' ? ON_YEL : OFF_DIM);
        sg.aveGrn.color.copy(ph.ave === 'green' ? ON_GRN : OFF_DIM);

        sg.crsRed.color.copy(ph.cross === 'red' ? ON_RED : OFF_DIM);
        sg.crsYel.color.copy(ph.cross === 'yellow' ? ON_YEL : OFF_DIM);
        sg.crsGrn.color.copy(ph.cross === 'green' ? ON_GRN : OFF_DIM);

        sg.pedAveMat.color.copy(ph.pedCrossAve === 'walk' ? PED_WALK : ph.pedCrossAve === 'off' ? OFF_DIM : PED_DONT);
      }

      // 2. Billow NYC steam plumes lazily skyward into the glowing Midtown night!
      const posAttr = steamGeo.attributes.position;
      for (let i = 0; i < totalPuffs; i++) {
        puffPhase[i] = (puffPhase[i] + dt * 0.24) % 1.0;
        const p = puffPhase[i];
        const [ox, oy, oz, drift] = puffOrigins[i];
        const rise = p * 11.5;
        const swayX = Math.sin(t * 0.9 + i * 0.6) * (0.4 + p * 1.9) + p * 1.4;
        const swayZ = Math.cos(t * 0.7 + i * 0.4) * (0.3 + p * 1.5) + drift * p * 2.0;
        posAttr.setXYZ(i, ox + swayX, oy + rise, oz + swayZ);
      }
      posAttr.needsUpdate = true;
    },
  };
}

function meshBox(w, h, d, mat, x, y, z) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
  m.position.set(x, y, z);
  return m;
}

function meshCyl(rt, rb, h, mat, x, y, z, rx = 0) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, 10), mat);
  m.position.set(x, y, z);
  if (rx) m.rotation.x = rx;
  return m;
}

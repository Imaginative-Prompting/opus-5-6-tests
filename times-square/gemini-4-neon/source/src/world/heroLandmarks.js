import * as THREE from 'three';
import { STREETS_META } from '../data/timesSquareMap.js';

function makeCanvasTex(w, h, drawFn) {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  const ctx = c.getContext('2d');
  drawFn(ctx, w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  return t;
}

/**
 * Computes exact walkable surface elevation Y on the 27 TKTS Red Steps (or null if outside).
 * Exact OSM footprint:
 *   Front base (south): z = -162.15, x in [-20.69, -10.25], y = 0.17
 *   Top landing (north): z = -180.00, x in [-25.22, -10.46], y = 4.90
 */
export function getTktsWalkHeight(x, z) {
  const zFront = -162.15;
  const zBack = -180.0;
  if (z > zFront + 0.25 || z < zBack - 0.1) return null;
  const t = Math.max(0, Math.min(1, (zFront - z) / (zFront - zBack)));
  const xMin = -20.69 + t * (-25.22 - (-20.69));
  const xMax = -10.25 + t * (-10.46 - (-10.25));
  if (x < xMin - 0.15 || x > xMax + 0.15) return null;
  // Last 2.4m at top is flat viewing deck
  const rampT = Math.min(1, t / 0.86);
  const stepIdx = Math.min(27, Math.floor(rampT * 27));
  return 0.17 + (stepIdx / 27) * (4.90 - 0.17);
}

export function buildHeroLandmarks(scene) {
  const group = new THREE.Group();
  group.name = 'HeroLandmarks';

  // =========================================================================
  // 1. TKTS BOOTH & 27 GLOWING RUBY-RED GLASS STEPS (Father Duffy Square!)
  // =========================================================================
  const tktsGroup = new THREE.Group();
  const zFront = -162.15, zBack = -180.0;
  const baseH = 0.17, topH = 4.90;
  const numSteps = 27;
  const deckLen = 2.5;
  const stairsSpan = (zFront - zBack) - deckLen;

  const redGlassStepMat = new THREE.MeshStandardMaterial({
    color: new THREE.Color(0xc80922),
    emissive: new THREE.Color(0xff1433),
    emissiveIntensity: 1.45,
    roughness: 0.18,
    metalness: 0.1,
    envMapIntensity: 1.4,
  });
  const redRiserMat = new THREE.MeshStandardMaterial({
    color: new THREE.Color(0x9e0518),
    emissive: new THREE.Color(0xff0b28),
    emissiveIntensity: 1.9,
    roughness: 0.22,
    metalness: 0.15,
  });
  const darkSteelMat = new THREE.MeshStandardMaterial({
    color: 0x1a1d24,
    roughness: 0.42,
    metalness: 0.82,
  });
  const glassRailMat = new THREE.MeshPhysicalMaterial({
    color: 0xffd0d6,
    transparent: true,
    opacity: 0.34,
    roughness: 0.08,
    metalness: 0.1,
  });

  // Build 27 individual tapered ruby-red glass steps merged into just 2 draw calls (treads + risers)!
  const treadGeos = [];
  const riserGeos = [];
  for (let i = 0; i < numSteps; i++) {
    const f0 = i / numSteps;
    const f1 = (i + 1) / numSteps;
    const zs = zFront - f0 * stairsSpan;
    const zn = zFront - f1 * stairsSpan;
    const zm = (zs + zn) * 0.5;
    const depth = zs - zn;

    const tf = (zFront - zm) / (zFront - zBack);
    const xL = -20.69 + tf * (-25.22 - (-20.69));
    const xR = -10.25 + tf * (-10.46 - (-10.25));
    const w = xR - xL;
    const xm = (xL + xR) * 0.5;
    const yTop = baseH + f1 * (topH - baseH);
    const stepH = (topH - baseH) / numSteps;

    const tg = new THREE.BoxGeometry(w, 0.06, depth + 0.02).toNonIndexed();
    tg.translate(xm, yTop - 0.03, zm);
    treadGeos.push(tg);

    const rg = new THREE.BoxGeometry(w, stepH, 0.05).toNonIndexed();
    rg.translate(xm, yTop - stepH * 0.5, zs - 0.025);
    riserGeos.push(rg);
  }
  const deckW = (-10.46) - (-25.22);
  const deckX = (-10.46 + -25.22) * 0.5;
  const deckG = new THREE.BoxGeometry(deckW, 0.14, deckLen + 0.1).toNonIndexed();
  deckG.translate(deckX, topH - 0.07, zBack + deckLen * 0.5);
  treadGeos.push(deckG);

  const treadMesh = new THREE.Mesh(mergeFlat(treadGeos), redGlassStepMat);
  treadMesh.receiveShadow = true;
  tktsGroup.add(treadMesh);
  tktsGroup.add(new THREE.Mesh(mergeFlat(riserGeos), redRiserMat));

  // Solid architectural ruby-glass side walls built directly from exact 3D staircase vertices (zero stray fins!)
  const sideRedGlassMat = new THREE.MeshStandardMaterial({
    color: 0x6b0614,
    emissive: 0xcc0a22,
    emissiveIntensity: 0.65,
    roughness: 0.22,
    metalness: 0.2,
    side: THREE.DoubleSide,
  });
  const makeQuadWall = (p0, p1, p2, p3) => {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute([
      ...p0, ...p1, ...p2,
      ...p0, ...p2, ...p3,
    ], 3));
    g.computeVertexNormals();
    return new THREE.Mesh(g, sideRedGlassMat);
  };
  const zDeckFront = zBack + deckLen;
  const deckT = (zFront - zDeckFront) / (zFront - zBack);
  const xWestDeck = -20.69 + deckT * (-25.22 - (-20.69));
  const xEastDeck = -10.25 + deckT * (-10.46 - (-10.25));
  // East flush ruby-glass side enclosure directly underneath the 27 steps
  tktsGroup.add(makeQuadWall(
    [-10.25, baseH, zFront],
    [-10.46, baseH, zBack],
    [-10.46, topH, zBack],
    [xEastDeck, topH, zDeckFront]
  ));
  // West flush ruby-glass side enclosure directly underneath the 27 steps
  tktsGroup.add(makeQuadWall(
    [-20.69, baseH, zFront],
    [-25.22, baseH, zBack],
    [-25.22, topH, zBack],
    [xWestDeck, topH, zDeckFront]
  ));
  // Sloped glass safety handrails hugging BOTH stair edges!
  const addSlopeRail = (x0, z0, x1, z1) => {
    const dx = x1 - x0, dz = z1 - z0, dy = topH - baseH;
    const len = Math.hypot(dx, dz, dy);
    const bar = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.95, len), glassRailMat);
    bar.position.set((x0 + x1) * 0.5, (baseH + topH) * 0.5 + 0.52, (z0 + z1) * 0.5);
    bar.rotation.y = Math.atan2(dx, dz);
    bar.rotation.x = Math.atan2(dy, Math.hypot(dx, dz));
    tktsGroup.add(bar);
  };
  addSlopeRail(-10.28, zFront, xEastDeck, zDeckFront);
  addSlopeRail(-20.66, zFront, xWestDeck, zDeckFront);

  // Rear North TKTS Discount Ticket Booth Facade (at Z = -180.0 facing 47th St & Two Times Square!)
  const tktsBoothTex = makeCanvasTex(1024, 384, (ctx, w, h) => {
    ctx.fillStyle = '#f5f6fa';
    ctx.fillRect(0, 0, w, h);
    // Iconic vibrant red TKTS header banner
    ctx.fillStyle = '#d90922';
    ctx.fillRect(0, 0, w, h * 0.36);
    ctx.font = '900 105px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText('tkts', 42, h * 0.18);
    ctx.font = '700 32px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#ffdce0';
    ctx.fillText('DISCOUNT BROADWAY TICKETS • UP TO 50% OFF TODAY', 265, h * 0.19);
    // Glowing live Broadway availability windows
    const shows = ['THE LION KING', 'WICKED', 'CHICAGO', 'ALADDIN', 'MOULIN ROUGE!', 'HADESTOWN', 'GREAT GATSBY'];
    ctx.fillStyle = '#141720';
    ctx.fillRect(28, h * 0.42, w - 56, h * 0.50);
    shows.forEach((s, i) => {
      const col = i < 4 ? 0 : 1;
      const row = i % 4;
      ctx.font = '800 24px Menlo, monospace';
      ctx.fillStyle = '#ffdd55';
      ctx.fillText(`★ ${s}`, 52 + col * 470, h * 0.50 + row * 42);
      ctx.fillStyle = '#55ff99';
      ctx.fillText('40–50% OFF', 325 + col * 470, h * 0.50 + row * 42);
    });
  });
  const tktsBoothMat = new THREE.MeshStandardMaterial({
    map: tktsBoothTex,
    emissive: new THREE.Color(0xffffff),
    emissiveMap: tktsBoothTex,
    emissiveIntensity: 1.05,
    roughness: 0.2,
  });
  const northBooth = new THREE.Mesh(new THREE.BoxGeometry(deckW, topH - baseH, 0.5), tktsBoothMat);
  northBooth.position.set(deckX, (topH + baseH) * 0.5, zBack + 0.25);
  tktsGroup.add(northBooth);

  // Glass safety balustrades along top deck & stair flanks
  const northRail = new THREE.Mesh(new THREE.BoxGeometry(deckW, 1.15, 0.08), glassRailMat);
  northRail.position.set(deckX, topH + 0.58, zBack + 0.08);
  tktsGroup.add(northRail);
  const railCapMat = new THREE.MeshStandardMaterial({ color: 0xd8dce4, roughness: 0.25, metalness: 0.9 });
  const northCap = new THREE.Mesh(new THREE.BoxGeometry(deckW + 0.1, 0.07, 0.12), railCapMat);
  northCap.position.set(deckX, topH + 1.16, zBack + 0.08);
  tktsGroup.add(northCap);

  // Iconic floating luminous "tkts" sign fin on the side of the glass booth
  const tktsLogoTex = makeCanvasTex(256, 128, (ctx, w, h) => {
    ctx.fillStyle = '#d90922';
    ctx.fillRect(0, 0, w, h);
    ctx.font = '900 88px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('tkts', w * 0.5, h * 0.52);
  });
  const tktsFin = new THREE.Mesh(
    new THREE.BoxGeometry(0.18, 1.4, 2.8),
    new THREE.MeshBasicMaterial({ map: tktsLogoTex })
  );
  tktsFin.position.set(-10.15, 3.6, -177.5);
  tktsGroup.add(tktsFin);

  group.add(tktsGroup);

  // =========================================================================
  // 2. FATHER FRANCIS P. DUFFY MONUMENT (-15.5, -158.8) & GEORGE M. COHAN (-11.0, -124.7)
  // =========================================================================
  const graniteMat = new THREE.MeshStandardMaterial({ color: 0x3b4740, roughness: 0.72, metalness: 0.1 });
  const bronzeMat = new THREE.MeshStandardMaterial({ color: 0x3d4f44, roughness: 0.38, metalness: 0.78 });

  // Father Duffy Memorial (pedestal + 11ft granite Celtic cross + 8ft bronze figure!)
  const duffy = new THREE.Group();
  duffy.position.set(-15.5, 0.17, -158.8);
  duffy.add(meshAt(new THREE.BoxGeometry(2.6, 0.35, 2.6), graniteMat, 0, 0.175, 0));
  duffy.add(meshAt(new THREE.BoxGeometry(1.75, 1.35, 1.65), graniteMat, 0, 1.02, 0));
  // 11-foot Celtic Cross standing behind Father Duffy
  duffy.add(meshAt(new THREE.BoxGeometry(0.55, 3.6, 0.38), graniteMat, 0, 3.45, -0.35));
  duffy.add(meshAt(new THREE.BoxGeometry(1.85, 0.45, 0.36), graniteMat, 0, 4.35, -0.35));
  const halo = new THREE.Mesh(new THREE.TorusGeometry(0.62, 0.11, 8, 20), graniteMat);
  halo.position.set(0, 4.35, -0.35);
  duffy.add(halo);
  // Sculpted bronze Father Duffy figure in WWI trench coat facing south (+Z)
  duffy.add(meshAt(new THREE.CylinderGeometry(0.28, 0.38, 1.45, 10), bronzeMat, 0, 2.42, 0.25)); // trench coat body
  duffy.add(meshAt(new THREE.CylinderGeometry(0.24, 0.27, 0.55, 10), bronzeMat, 0, 3.25, 0.25)); // chest/shoulders
  duffy.add(meshAt(new THREE.SphereGeometry(0.18, 10, 10), bronzeMat, 0, 3.70, 0.26)); // head
  duffy.add(meshAt(new THREE.BoxGeometry(0.18, 0.24, 0.08), bronzeMat, 0.18, 3.10, 0.45)); // Bible held in hands
  group.add(duffy);

  // George M. Cohan Statue at 46th St apex of Duffy Square (-11.0, -124.7)
  const cohan = new THREE.Group();
  cohan.position.set(-11.0, 0.17, -124.7);
  cohan.add(meshAt(new THREE.BoxGeometry(2.1, 0.32, 2.1), graniteMat, 0, 0.16, 0));
  cohan.add(meshAt(new THREE.BoxGeometry(1.25, 1.65, 1.25), graniteMat, 0, 1.14, 0));
  // Strutting bronze showman figure with top hat & cane
  cohan.add(meshAt(new THREE.CylinderGeometry(0.20, 0.28, 1.15, 9), bronzeMat, 0, 2.55, 0));
  cohan.add(meshAt(new THREE.CylinderGeometry(0.23, 0.21, 0.65, 9), bronzeMat, 0, 3.35, 0));
  cohan.add(meshAt(new THREE.SphereGeometry(0.16, 10, 8), bronzeMat, 0, 3.82, 0));
  cohan.add(meshAt(new THREE.CylinderGeometry(0.15, 0.15, 0.22, 10), bronzeMat, 0, 4.02, 0)); // top hat
  cohan.add(meshAt(new THREE.CylinderGeometry(0.26, 0.26, 0.04, 12), bronzeMat, 0, 3.92, 0)); // hat brim
  const cane = meshAt(new THREE.CylinderGeometry(0.025, 0.025, 1.1, 6), bronzeMat, 0.32, 2.52, 0.18);
  cane.rotation.z = -0.18;
  cohan.add(cane);
  group.add(cohan);

  // =========================================================================
  // 3. ONE TIMES SQUARE: WATERFORD CRYSTAL NEW YEAR'S EVE BALL, SPIRE & NUMERALS!
  // =========================================================================
  const ballGroup = new THREE.Group();
  // Exact roof of One Times Square: center X=21.65, Z=162.5, roof Y=110.6m
  const ballX = 21.65, ballZ = 162.5, roofY = 110.6;
  const poleH = 24.5;

  // Steel lattice roof tower framing
  const trussMat = new THREE.MeshStandardMaterial({ color: 0x262b35, roughness: 0.48, metalness: 0.85 });
  ballGroup.add(meshAt(new THREE.BoxGeometry(11.5, 4.2, 8.5), trussMat, ballX, roofY + 2.1, ballZ));
  // Flagpole mast (glowing LED spine!)
  const poleMat = new THREE.MeshStandardMaterial({
    color: 0xd0d8e8,
    emissive: 0x6699ff,
    emissiveIntensity: 0.65,
    roughness: 0.3,
    metalness: 0.85,
  });
  ballGroup.add(meshAt(new THREE.CylinderGeometry(0.28, 0.42, poleH, 12), poleMat, ballX, roofY + 4.0 + poleH * 0.5, ballZ));

  // Glowing Illuminated Year Numerals ("2026" -> switches to "2027" after Ball Drop!)
  const makeYearTex = (yearStr, active) => makeCanvasTex(512, 192, (ctx, w, h) => {
    ctx.fillStyle = '#070910';
    ctx.fillRect(0, 0, w, h);
    ctx.font = '900 148px "Helvetica Neue", Arial, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.strokeStyle = active ? '#ffaa00' : '#4466aa';
    ctx.lineWidth = 10;
    ctx.strokeText(yearStr, w * 0.5, h * 0.54);
    ctx.fillStyle = active ? '#fff8cc' : '#dceeff';
    ctx.fillText(yearStr, w * 0.5, h * 0.54);
  });
  const yearTex2026 = makeYearTex('2026', true);
  const yearTex2027 = makeYearTex('2027', true);
  const yearSignMat = new THREE.MeshBasicMaterial({ map: yearTex2026, side: THREE.DoubleSide });
  const yearSign = new THREE.Mesh(new THREE.PlaneGeometry(11.2, 4.0), yearSignMat);
  yearSign.position.set(ballX, roofY + 6.4, ballZ - 4.4);
  yearSign.rotation.y = Math.PI;
  ballGroup.add(yearSign);

  // The Iconic 12-Foot (3.65m diameter) Waterford Crystal Times Square Ball!
  const ballUniforms = { uTime: { value: 0 }, uCelebrate: { value: 0 } };
  const crystalBallMat = new THREE.ShaderMaterial({
    uniforms: ballUniforms,
    vertexShader: /* glsl */ `
      varying vec3 vNormal;
      varying vec3 vPos;
      void main() {
        vNormal = normalize(normal);
        vPos = position;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: /* glsl */ `
      uniform float uTime;
      uniform float uCelebrate;
      varying vec3 vNormal;
      varying vec3 vPos;
      void main() {
        vec3 n = normalize(vPos);
        // Faceted crystalline triangle pattern sparkling across the geodesic sphere!
        float pat1 = sin(n.x * 16.0 + uTime * 3.0) * sin(n.y * 16.0 - uTime * 2.4) * sin(n.z * 16.0 + uTime * 1.9);
        float pat2 = sin((n.x + n.y) * 22.0 + uTime * 4.5);
        float hue = fract(atan(n.z, n.x) / 6.28318 + n.y * 0.5 + uTime * (0.28 + uCelebrate * 0.55));
        vec3 rainbow = 0.55 + 0.45 * cos(6.28318 * (hue + vec3(0.0, 0.33, 0.67)));
        float sparkle = pow(max(0.0, pat1 * 0.5 + 0.5), 3.0) + 0.35 * pow(max(0.0, pat2), 4.0);
        vec3 col = mix(rainbow * 1.4, vec3(2.8, 2.7, 2.5), sparkle * 0.72);
        gl_FragColor = vec4(col * (1.25 + uCelebrate * 0.7), 1.0);
      }
    `,
  });
  const nyeBall = new THREE.Mesh(new THREE.IcosahedronGeometry(2.15, 2), crystalBallMat);
  const ballTopY = roofY + 4.0 + poleH - 1.4;
  const ballBotY = roofY + 9.2;
  nyeBall.position.set(ballX, ballTopY, ballZ);
  ballGroup.add(nyeBall);

  // Subtle glowing crystal aura halo around the Ball so it reads unmistakably from 47th St!
  const ballLight = new THREE.PointLight(0xfff0cc, 35, 55, 1.5);
  ballLight.position.copy(nyeBall.position);
  ballGroup.add(ballLight);
  group.add(ballGroup);

  // =========================================================================
  // 4. U.S. ARMED FORCES RECRUITING STATION (43rd-44th Plaza, Neon American Flag!)
  // =========================================================================
  // Exact OSM footprint: X = +12.3..+17.2, Z = +99.2..+111.3, angled ~6.3 deg, H = 5.5m
  const recruitGroup = new THREE.Group();
  recruitGroup.position.set(14.72, 0.17, 105.22);
  recruitGroup.rotation.y = -0.11; // exact OSM angle following Broadway/7th median!

  const flagTex = makeCanvasTex(1024, 448, (ctx, w, h) => {
    // Glowing Neon American Flag wrapped cleanly across the Recruiting Station facade!
    ctx.fillStyle = '#090b12';
    ctx.fillRect(0, 0, w, h);
    const stripes = 13;
    const sh = (h * 0.76) / stripes;
    for (let i = 0; i < stripes; i++) {
      ctx.fillStyle = i % 2 === 0 ? '#ff1838' : '#f2f7ff';
      ctx.fillRect(0, i * sh, w, sh * 0.74);
    }
    // Electric cobalt neon blue star canton
    const cw = w * 0.40, ch = sh * 7;
    ctx.fillStyle = '#0a2ad8';
    ctx.fillRect(0, 0, cw, ch);
    ctx.fillStyle = '#ffffff';
    for (let r = 0; r < 5; r++) {
      for (let c = 0; c < 6; c++) {
        ctx.beginPath();
        ctx.arc(cw * (0.09 + c * 0.162), ch * (0.12 + r * 0.19), 7.5, 0, Math.PI * 2);
        ctx.fill();
      }
    }
    // Bottom brushed steel & glowing fascia bar
    ctx.fillStyle = '#141926';
    ctx.fillRect(0, h * 0.76, w, h * 0.24);
    ctx.font = '900 44px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('U.S. ARMED FORCES RECRUITING STATION', w * 0.5, h * 0.88);
  });
  const neonFlagMat = new THREE.MeshStandardMaterial({
    map: flagTex,
    emissive: new THREE.Color(0xffffff),
    emissiveMap: flagTex,
    emissiveIntensity: 1.45,
    roughness: 0.22,
    metalness: 0.3,
  });
  const steelTrimMat = new THREE.MeshStandardMaterial({ color: 0x3b4250, roughness: 0.32, metalness: 0.88 });
  // Core structure (3.6m wide x 5.4m high x 11.8m long)
  recruitGroup.add(meshAt(new THREE.BoxGeometry(3.5, 5.4, 11.6), steelTrimMat, 0, 2.7, 0));
  // West & East glowing Neon American Flag facades!
  const flagWest = new THREE.Mesh(new THREE.PlaneGeometry(11.4, 5.1), neonFlagMat);
  flagWest.position.set(-1.79, 2.75, 0);
  flagWest.rotation.y = -Math.PI / 2;
  recruitGroup.add(flagWest);
  const flagEast = new THREE.Mesh(new THREE.PlaneGeometry(11.4, 5.1), neonFlagMat);
  flagEast.position.set(1.79, 2.75, 0);
  flagEast.rotation.y = Math.PI / 2;
  recruitGroup.add(flagEast);
  // North & South illuminated vestibule end-walls (so Recruiting Station looks authentic from 44th & 43rd!)
  const recruitEndTex = makeCanvasTex(384, 512, (ctx, w, h) => {
    ctx.fillStyle = '#0e1424';
    ctx.fillRect(0, 0, w, h);
    // Top red/white/blue neon header strip
    ctx.fillStyle = '#0a2ad8';
    ctx.fillRect(16, 18, w - 32, 92);
    ctx.fillStyle = '#ff1838';
    ctx.fillRect(16, 114, w - 32, 14);
    ctx.fillStyle = '#ffffff';
    ctx.fillRect(16, 132, w - 32, 10);
    ctx.font = '900 32px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'center';
    ctx.fillText('U.S. ARMED', w * 0.5, 58);
    ctx.fillText('FORCES', w * 0.5, 96);
    // Warm illuminated glass entrance vestibule doors
    const g = ctx.createLinearGradient(0, 165, 0, h - 22);
    g.addColorStop(0, '#c8e4ff');
    g.addColorStop(0.55, '#3b5c8a');
    g.addColorStop(1, '#121a2a');
    ctx.fillStyle = g;
    ctx.fillRect(36, 172, w - 72, h - 196);
    ctx.strokeStyle = '#5c667a';
    ctx.lineWidth = 8;
    ctx.strokeRect(36, 172, w - 72, h - 196);
    ctx.beginPath(); ctx.moveTo(w * 0.5, 172); ctx.lineTo(w * 0.5, h - 24); ctx.stroke();
    // Glowing stars crest
    ctx.font = '900 40px Georgia, serif';
    ctx.fillStyle = '#ffdf66';
    ctx.fillText('★ ★ ★', w * 0.5, 232);
  });
  const recruitEndMat = new THREE.MeshStandardMaterial({
    map: recruitEndTex,
    emissive: new THREE.Color(0xffffff),
    emissiveMap: recruitEndTex,
    emissiveIntensity: 1.05,
    roughness: 0.25,
    metalness: 0.4,
  });
  const recruitNorth = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 5.2), recruitEndMat);
  recruitNorth.position.set(0, 2.7, -5.84);
  recruitNorth.rotation.y = Math.PI;
  const recruitSouth = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 5.2), recruitEndMat);
  recruitSouth.position.set(0, 2.7, 5.84);
  recruitGroup.add(recruitNorth, recruitSouth);
  // Roof stainless cap
  recruitGroup.add(meshAt(new THREE.BoxGeometry(3.8, 0.25, 12.0), steelTrimMat, 0, 5.5, 0));
  group.add(recruitGroup);

  // =========================================================================
  // 5. NYPD TIMES SQUARE SUBSTATION (1479 Broadway, just North of One Times Square!)
  // =========================================================================
  // Exact OSM footprint: X = +14.44..+23.45, Z = +136.57..+151.49, H = 4.2m
  const nypdGroup = new THREE.Group();
  nypdGroup.position.set(18.95, 0.17, 144.03);
  const nypdDarkMat = new THREE.MeshStandardMaterial({ color: 0x1a202c, roughness: 0.45, metalness: 0.6 });
  nypdGroup.add(meshAt(new THREE.BoxGeometry(8.8, 4.1, 14.6), nypdDarkMat, 0, 2.05, 0));

  const nypdBandTex = makeCanvasTex(1024, 192, (ctx, w, h) => {
    ctx.fillStyle = '#06266e';
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = '#0088ff';
    ctx.fillRect(0, 0, w, 18);
    ctx.fillRect(0, h - 18, w, 18);
    ctx.font = '900 72px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText('NYPD  •  TIMES SQUARE', w * 0.5, h * 0.52);
  });
  const nypdBandMat = new THREE.MeshStandardMaterial({
    map: nypdBandTex,
    emissive: new THREE.Color(0xffffff),
    emissiveMap: nypdBandTex,
    emissiveIntensity: 1.5,
    roughness: 0.2,
  });
  // Wrap glowing NYPD header band around all 4 upper sides!
  nypdGroup.add(meshAt(new THREE.PlaneGeometry(8.9, 1.35), nypdBandMat, 0, 3.35, -7.36, 0, Math.PI));
  nypdGroup.add(meshAt(new THREE.PlaneGeometry(14.7, 1.35), nypdBandMat, -4.46, 3.35, 0, 0, -Math.PI / 2));
  nypdGroup.add(meshAt(new THREE.PlaneGeometry(14.7, 1.35), nypdBandMat, 4.46, 3.35, 0, 0, Math.PI / 2));
  // Glowing police substation glass storefront windows & double entrance doors on NORTH + side faces!
  const nypdFrontTex = makeCanvasTex(512, 256, (ctx, w, h) => {
    ctx.fillStyle = '#121824';
    ctx.fillRect(0, 0, w, h);
    // Warm/cool illuminated police desk interior glass bays
    const g = ctx.createLinearGradient(0, 20, 0, h - 16);
    g.addColorStop(0, '#a8d4ff');
    g.addColorStop(0.55, '#2b5899');
    g.addColorStop(1, '#0d1a30');
    for (const bx of [24, 152, 280, 396]) {
      ctx.fillStyle = g;
      ctx.fillRect(bx, 22, 100, h - 42);
      ctx.strokeStyle = '#3d4c66';
      ctx.lineWidth = 6;
      ctx.strokeRect(bx, 22, 100, h - 42);
    }
    // Crisp NYPD gold shield emblem & 1479 BROADWAY lettering on glass
    ctx.fillStyle = '#ffd040';
    ctx.beginPath(); ctx.arc(w * 0.5, 92, 28, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#082a78';
    ctx.beginPath(); ctx.arc(w * 0.5, 92, 21, 0, Math.PI * 2); ctx.fill();
    ctx.font = '900 18px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'center';
    ctx.fillText('POLICE', w * 0.5, 98);
    ctx.font = '800 22px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#dceeff';
    ctx.fillText('1479 BROADWAY • PRECINCT SUBSTATION', w * 0.5, 238);
  });
  const nypdGlassMat = new THREE.MeshStandardMaterial({
    map: nypdFrontTex,
    emissive: new THREE.Color(0xffffff),
    emissiveMap: nypdFrontTex,
    emissiveIntensity: 0.72,
    roughness: 0.16,
    metalness: 0.45,
  });
  // Flush glass storefront panels on North, West, and East faces (no Z-fighting!)
  nypdGroup.add(meshAt(new THREE.PlaneGeometry(8.6, 2.45), nypdGlassMat, 0, 1.38, -7.35, 0, Math.PI));
  nypdGroup.add(meshAt(new THREE.PlaneGeometry(14.2, 2.45), nypdGlassMat, -4.45, 1.38, 0, 0, -Math.PI / 2));
  nypdGroup.add(meshAt(new THREE.PlaneGeometry(14.2, 2.45), nypdGlassMat, 4.45, 1.38, 0, 0, Math.PI / 2));
  // Classic blue/red NYPD perimeter beacon lamps on north corners
  nypdGroup.add(meshAt(new THREE.SphereGeometry(0.18, 8, 6), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.2, 0.9, 3.6) }), -4.2, 4.25, -7.1));
  nypdGroup.add(meshAt(new THREE.SphereGeometry(0.18, 8, 6), new THREE.MeshBasicMaterial({ color: new THREE.Color(3.4, 0.2, 0.2) }), 4.2, 4.25, -7.1));
  group.add(nypdGroup);

  // =========================================================================
  // 6. PARAMOUNT BUILDING ART DECO CLOCK TOWER & GLOWING GLASS GLOBE (1501 Broadway!)
  // =========================================================================
  // Sits cleanly atop 1501 Broadway's 119m stepped Art Deco peak at (-32, 119, 88)
  const paraGroup = new THREE.Group();
  paraGroup.position.set(-32.0, 119.0, 88.0);
  const paraStoneMat = new THREE.MeshStandardMaterial({ color: 0x9b8d79, roughness: 0.72, metalness: 0.12 });
  // Clock tower drum (13m x 13m x 13m)
  paraGroup.add(meshAt(new THREE.BoxGeometry(12.8, 13.0, 12.8), paraStoneMat, 0, 6.5, 0));
  // Tapered Art Deco copper/limestone lantern pedestal
  paraGroup.add(meshAt(new THREE.CylinderGeometry(3.2, 5.4, 5.2, 8), paraStoneMat, 0, 15.6, 0));
  // Iconic Glowing Ribbed Glass Globe Finial!
  const globeMat = new THREE.MeshStandardMaterial({
    color: 0xfff0c8,
    emissive: 0xffcc66,
    emissiveIntensity: 2.1,
    roughness: 0.15,
    metalness: 0.1,
  });
  paraGroup.add(meshAt(new THREE.SphereGeometry(2.65, 18, 14), globeMat, 0, 20.5, 0));
  // Dark bronze latitude/longitude ribs wrapping the globe
  const ribMat = new THREE.MeshStandardMaterial({ color: 0x2a241e, roughness: 0.4, metalness: 0.8 });
  for (let a = 0; a < 4; a++) {
    const ring = new THREE.Mesh(new THREE.TorusGeometry(2.68, 0.08, 6, 24), ribMat);
    ring.position.set(0, 20.5, 0);
    ring.rotation.y = (a * Math.PI) / 4;
    paraGroup.add(ring);
  }
  // 4-sided Illuminated Paramount Star Clock Face (updates to real local time!)
  const clockCanvas = document.createElement('canvas');
  clockCanvas.width = 256;
  clockCanvas.height = 256;
  const clkCtx = clockCanvas.getContext('2d');
  const clockTex = new THREE.CanvasTexture(clockCanvas);
  clockTex.colorSpace = THREE.SRGBColorSpace;
  const clockMat = new THREE.MeshBasicMaterial({ map: clockTex });
  const clockGeo = new THREE.CircleGeometry(4.4, 28);
  const clockDirs = [
    [6.5, 6.8, 0, Math.PI / 2],
    [-6.5, 6.8, 0, -Math.PI / 2],
    [0, 6.8, -6.5, Math.PI],
    [0, 6.8, 6.5, 0],
  ];
  for (const [cx, cy, cz, ry] of clockDirs) {
    const cm = new THREE.Mesh(clockGeo, clockMat);
    cm.position.set(cx, cy, cz);
    cm.rotation.y = ry;
    paraGroup.add(cm);
  }
  group.add(paraGroup);

  // Hard Rock Cafe Giant Iconic Electric Guitar Marquee on 1501 Broadway corner (43rd & 7th Ave!)
  const guitarGroup = new THREE.Group();
  guitarGroup.position.set(-11.2, 10.5, 108.0);
  guitarGroup.rotation.y = Math.PI * 0.28;
  guitarGroup.rotation.z = -0.18;
  const guitarBodyMat = new THREE.MeshStandardMaterial({ color: 0xd91818, emissive: 0xff2211, emissiveIntensity: 1.35, roughness: 0.2, metalness: 0.5 });
  const guitarNeckMat = new THREE.MeshStandardMaterial({ color: 0xffd24d, emissive: 0xffaa22, emissiveIntensity: 1.1, roughness: 0.3, metalness: 0.6 });
  guitarGroup.add(meshAt(new THREE.CylinderGeometry(1.4, 1.6, 0.35, 16), guitarBodyMat, 0, -1.8, 0, Math.PI / 2, 0));
  guitarGroup.add(meshAt(new THREE.CylinderGeometry(1.05, 1.15, 0.35, 16), guitarBodyMat, 0, -0.2, 0, Math.PI / 2, 0));
  guitarGroup.add(meshAt(new THREE.BoxGeometry(0.45, 5.2, 0.25), guitarNeckMat, 0, 2.8, 0));
  guitarGroup.add(meshAt(new THREE.BoxGeometry(0.95, 1.3, 0.28), guitarBodyMat, 0, 5.7, 0));
  group.add(guitarGroup);

  // =========================================================================
  // 7. 4 TIMES SQUARE (CONDÉ NAST) 90m SPIRE & 1515 BROADWAY ICONIC CROWN FINS!
  // =========================================================================
  const spire4TS = new THREE.Group();
  spire4TS.position.set(82.0, 245.0, 166.0);
  spire4TS.add(meshAt(new THREE.CylinderGeometry(0.35, 1.45, 96.0, 12), trussMat, 0, 48.0, 0));
  // Glowing structural spire illumination bands (signature Midtown skyline feature!)
  const spireGlowMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(1.4, 2.2, 3.2) });
  for (let sy = 14; sy <= 82; sy += 16) {
    const r = 1.4 - (sy / 96) * 0.9;
    spire4TS.add(meshAt(new THREE.TorusGeometry(r + 0.3, 0.14, 6, 16), spireGlowMat, 0, sy, 0, Math.PI / 2, 0));
  }
  group.add(spire4TS);

  // 1515 Broadway (One Astor Plaza) iconic angled twin crown mechanical fins (Y = 216..234m)
  const astorFinMat = new THREE.MeshStandardMaterial({ color: 0x1b202b, emissive: 0x1c3a6b, emissiveIntensity: 0.45, roughness: 0.35, metalness: 0.78 });
  const fin1 = meshAt(new THREE.BoxGeometry(36, 14, 4.5), astorFinMat, -54, 223, -4);
  fin1.rotation.z = 0.16;
  const fin2 = meshAt(new THREE.BoxGeometry(36, 14, 4.5), astorFinMat, -54, 223, 22);
  fin2.rotation.z = -0.16;
  group.add(fin1, fin2);

  // TSX Broadway Elevated Outdoor Performance Stage Spotlight Bar overlooking Duffy Square!
  const tsxStage = new THREE.Group();
  tsxStage.position.set(16.2, 11.2, -165.5);
  tsxStage.add(meshAt(new THREE.BoxGeometry(2.6, 0.45, 14.0), darkSteelMat, 0, 0, 0));
  const stageGlowMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 1.4, 2.8) });
  tsxStage.add(meshAt(new THREE.BoxGeometry(0.18, 0.25, 13.8), stageGlowMat, -1.25, 0.1, 0));
  group.add(tsxStage);

  // =========================================================================
  // 8. 10 REAL NYC SUBWAY ENTRANCES (Exact OSM positions + Hunter Green Iron + Glowing Globes!)
  // =========================================================================
  const subGreenMat = new THREE.MeshStandardMaterial({ color: 0x14452b, roughness: 0.45, metalness: 0.75 });
  const subGlobeGreenMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(0.35, 2.2, 0.75) });
  const subGlobeWhiteMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 2.35, 2.1) });

  const subSignTex = makeCanvasTex(512, 128, (ctx, w, h) => {
    ctx.fillStyle = '#0c0d10';
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = '#ffffff';
    ctx.fillRect(0, 6, w, 4);
    ctx.font = '800 32px "Helvetica Neue", Arial, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText('TIMES SQ – 42 ST', 18, 42);
    // Authentic MTA Subway Route Bullets!
    const bullets = [
      ['1', '#ee352e', '#fff'], ['2', '#ee352e', '#fff'], ['3', '#ee352e', '#fff'],
      ['7', '#b933ad', '#fff'],
      ['N', '#fccc0a', '#000'], ['Q', '#fccc0a', '#000'], ['R', '#fccc0a', '#000'], ['W', '#fccc0a', '#000'],
      ['S', '#808183', '#fff'],
    ];
    bullets.forEach(([txt, bg, fg], i) => {
      const bx = 34 + i * 52;
      ctx.fillStyle = bg;
      ctx.beginPath(); ctx.arc(bx, 90, 20, 0, Math.PI * 2); ctx.fill();
      ctx.font = '900 24px "Helvetica Neue", Arial, sans-serif';
      ctx.fillStyle = fg;
      ctx.textAlign = 'center';
      ctx.fillText(txt, bx, 92);
    });
  });
  const subSignMat = new THREE.MeshStandardMaterial({
    map: subSignTex,
    emissive: new THREE.Color(0xffffff),
    emissiveMap: subSignTex,
    emissiveIntensity: 0.75,
    roughness: 0.35,
  });

  // Merge all 10 NYC subway entrances cleanly into 5 draw calls (railings, pits, signs, green globes, white globes!)
  const subGreenGeos = [], subPitGeos = [], subSignGeos = [], subGGGeos = [], subWGGeos = [];
  const pushSub = (arr, geo, lx, ly, lz, sx, sz, flip) => {
    const g = geo.toNonIndexed();
    if (flip) g.rotateY(Math.PI);
    g.translate(sx + (flip ? -lx : lx), 0.17 + ly, sz + (flip ? -lz : lz));
    arr.push(g);
  };
  for (let i = 0; i < STREETS_META.subways.length; i++) {
    const [sx, sz] = STREETS_META.subways[i];
    const flip = sx < 0;
    pushSub(subPitGeos, new THREE.BoxGeometry(2.1, 0.08, 4.4), 0, 0.04, 0, sx, sz, flip);
    pushSub(subGreenGeos, new THREE.BoxGeometry(0.08, 1.05, 4.4), -1.05, 0.52, 0, sx, sz, flip);
    pushSub(subGreenGeos, new THREE.BoxGeometry(0.08, 1.05, 4.4), 1.05, 0.52, 0, sx, sz, flip);
    pushSub(subGreenGeos, new THREE.BoxGeometry(2.18, 1.05, 0.08), 0, 0.52, -2.2, sx, sz, flip);
    pushSub(subGreenGeos, new THREE.CylinderGeometry(0.06, 0.07, 3.0, 8), -1.05, 1.5, 2.15, sx, sz, flip);
    pushSub(subGreenGeos, new THREE.CylinderGeometry(0.06, 0.07, 3.0, 8), 1.05, 1.5, 2.15, sx, sz, flip);
    pushSub(subSignGeos, new THREE.BoxGeometry(2.35, 0.58, 0.14), 0, 2.65, 2.15, sx, sz, flip);
    pushSub(subGGGeos, new THREE.SphereGeometry(0.18, 8, 6), -1.05, 3.16, 2.15, sx, sz, flip);
    pushSub(subWGGeos, new THREE.SphereGeometry(0.18, 8, 6), 1.05, 3.16, 2.15, sx, sz, flip);
  }
  if (subGreenGeos.length > 0) {
    group.add(new THREE.Mesh(mergeFlat(subPitGeos), new THREE.MeshStandardMaterial({ color: 0x050608, roughness: 0.9 })));
    group.add(new THREE.Mesh(mergeFlat(subGreenGeos), subGreenMat));
    group.add(new THREE.Mesh(mergeFlat(subSignGeos), subSignMat));
    group.add(new THREE.Mesh(mergeFlat(subGGGeos), subGlobeGreenMat));
    group.add(new THREE.Mesh(mergeFlat(subWGGeos), subGlobeWhiteMat));
  }

  scene.add(group);

  // =========================================================================
  // NEW YEAR'S EVE BALL DROP STATE + LIVE PARAMOUNT CLOCK UPDATER!
  // =========================================================================
  let lastClockSec = -1;
  function updateParamountClock() {
    const now = new Date();
    const sec = now.getSeconds();
    if (sec === lastClockSec) return;
    lastClockSec = sec;

    const w = 256, h = 256, cx = 128, cy = 128;
    clkCtx.fillStyle = '#fff3cf';
    clkCtx.fillRect(0, 0, w, h);
    // Warm gilded rim
    clkCtx.strokeStyle = '#33291e';
    clkCtx.lineWidth = 14;
    clkCtx.beginPath(); clkCtx.arc(cx, cy, 118, 0, Math.PI * 2); clkCtx.stroke();
    // Authentic Paramount 5-pointed stars instead of numerals!
    clkCtx.fillStyle = '#241c14';
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2 - Math.PI / 2;
      const rx = cx + Math.cos(a) * 92;
      const ry = cy + Math.sin(a) * 92;
      clkCtx.beginPath();
      clkCtx.arc(rx, ry, i % 3 === 0 ? 9 : 6, 0, Math.PI * 2);
      clkCtx.fill();
    }
    const hr = (now.getHours() % 12) + now.getMinutes() / 60;
    const mn = now.getMinutes() + sec / 60;
    const drawHand = (angle, len, width) => {
      clkCtx.strokeStyle = '#14100c';
      clkCtx.lineWidth = width;
      clkCtx.lineCap = 'round';
      clkCtx.beginPath();
      clkCtx.moveTo(cx, cy);
      clkCtx.lineTo(cx + Math.cos(angle) * len, cy + Math.sin(angle) * len);
      clkCtx.stroke();
    };
    drawHand((hr / 12) * Math.PI * 2 - Math.PI / 2, 58, 10);
    drawHand((mn / 60) * Math.PI * 2 - Math.PI / 2, 86, 6);
    clkCtx.fillStyle = '#14100c';
    clkCtx.beginPath(); clkCtx.arc(cx, cy, 8, 0, Math.PI * 2); clkCtx.fill();
    clockTex.needsUpdate = true;
  }
  updateParamountClock();

  // Confetti burst for NYE Ball Drop celebration (`N` key!)
  const confettiCount = 900;
  const confGeo = new THREE.PlaneGeometry(0.28, 0.16);
  const confMat = new THREE.MeshBasicMaterial({ color: 0xffffff, side: THREE.DoubleSide });
  const confettiMesh = new THREE.InstancedMesh(confGeo, confMat, confettiCount);
  confettiMesh.visible = false;
  const confData = [];
  const confColors = [0xff2266, 0xffd700, 0x00e5ff, 0x44ff88, 0xffffff, 0xff7722, 0xcc44ff];
  const tmpColor = new THREE.Color();
  for (let i = 0; i < confettiCount; i++) {
    confData.push({
      x: 0, y: 0, z: 0,
      vx: 0, vy: 0, vz: 0,
      rx: Math.random() * 6, ry: Math.random() * 6, rz: Math.random() * 6,
      spin: 2 + Math.random() * 5,
    });
    tmpColor.setHex(confColors[i % confColors.length]);
    confettiMesh.setColorAt(i, tmpColor);
  }
  confettiMesh.instanceColor.needsUpdate = true;
  scene.add(confettiMesh);

  let dropActive = false;
  let dropCountdown = -1;
  let celebrateTimer = 0;
  const dummy = new THREE.Object3D();

  function triggerBallDrop(playerPos) {
    dropActive = true;
    dropCountdown = 10.0;
    celebrateTimer = 0;
    yearSignMat.map = yearTex2026;
    yearSignMat.needsUpdate = true;
    // Pre-position confetti cloud high over player & Times Square canyon!
    const px = playerPos ? playerPos.x : 0;
    const pz = playerPos ? playerPos.z : -40;
    for (let i = 0; i < confettiCount; i++) {
      const c = confData[i];
      c.x = px + (Math.random() - 0.5) * 90;
      c.y = 28 + Math.random() * 55;
      c.z = pz + (Math.random() - 0.5) * 140;
      c.vx = (Math.random() - 0.5) * 2.4;
      c.vy = -(2.2 + Math.random() * 3.0);
      c.vz = (Math.random() - 0.5) * 2.4;
    }
  }

  return {
    group,
    triggerBallDrop,
    getBallDropState() {
      return { countdown: dropCountdown, celebrate: celebrateTimer };
    },
    update(t, dt, billboards) {
      updateParamountClock();
      ballUniforms.uTime.value = t;
      nyeBall.rotation.y = t * 0.45;

      if (dropActive) {
        dropCountdown -= dt;
        const progress = Math.max(0, Math.min(1, 1.0 - dropCountdown / 10.0));
        nyeBall.position.y = ballTopY + (ballBotY - ballTopY) * progress;
        ballLight.position.copy(nyeBall.position);
        if (dropCountdown <= 0) {
          dropActive = false;
          dropCountdown = -1;
          celebrateTimer = 14.0;
          yearSignMat.map = yearTex2027;
          yearSignMat.needsUpdate = true;
          confettiMesh.visible = true;
        }
      } else if (celebrateTimer > 0) {
        celebrateTimer -= dt;
        ballUniforms.uCelebrate.value = Math.min(1, celebrateTimer / 3.0);
        // Flutter shimmering NYE confetti down through Times Square!
        for (let i = 0; i < confettiCount; i++) {
          const c = confData[i];
          c.x += (c.vx + Math.sin(t * 2.2 + i) * 1.4) * dt;
          c.y += c.vy * dt;
          c.z += (c.vz + Math.cos(t * 1.8 + i * 0.7) * 1.4) * dt;
          if (c.y < 0.3) c.y = 45 + Math.random() * 25;
          c.rx += c.spin * dt;
          c.ry += c.spin * 0.7 * dt;
          dummy.position.set(c.x, c.y, c.z);
          dummy.rotation.set(c.rx, c.ry, c.rz);
          dummy.updateMatrix();
          confettiMesh.setMatrixAt(i, dummy.matrix);
        }
        confettiMesh.instanceMatrix.needsUpdate = true;
        if (celebrateTimer <= 0) {
          confettiMesh.visible = false;
          ballUniforms.uCelebrate.value = 0;
          nyeBall.position.y = ballTopY;
          ballLight.position.copy(nyeBall.position);
        }
      }

      if (billboards) {
        billboards.setBallDropState(dropCountdown, celebrateTimer);
      }
    },
  };
}

function meshAt(geo, mat, x, y, z, rx = 0, ry = 0, rz = 0) {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(x, y, z);
  if (rx || ry || rz) m.rotation.set(rx, ry, rz);
  return m;
}

function mergeFlat(geos) {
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

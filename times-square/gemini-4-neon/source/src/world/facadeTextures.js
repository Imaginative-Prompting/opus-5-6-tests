import * as THREE from 'three';

function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function makeCanvas(w, h) {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  return c;
}

function buildFacadeTextureSet(cfg) {
  const W = 512, H = 512;
  const colC = makeCanvas(W, H);
  const emC = makeCanvas(W, H);
  const rghC = makeCanvas(W, H);
  const bmpC = makeCanvas(W, H);

  const col = colC.getContext('2d');
  const em = emC.getContext('2d');
  const rgh = rghC.getContext('2d');
  const bmp = bmpC.getContext('2d');

  const rand = mulberry32(cfg.seed);

  // Base masonry / metal / spandrel fill
  col.fillStyle = cfg.wallColor;
  col.fillRect(0, 0, W, H);
  em.fillStyle = '#000000';
  em.fillRect(0, 0, W, H);
  rgh.fillStyle = cfg.wallRoughHex;
  rgh.fillRect(0, 0, W, H);
  bmp.fillStyle = '#909090';
  bmp.fillRect(0, 0, W, H);

  // Subtle surface grain / brick / concrete ribs
  if (cfg.ribs) {
    col.fillStyle = cfg.ribColor;
    bmp.fillStyle = '#c8c8c8';
    for (let x = 0; x < W; x += cfg.ribStep) {
      col.fillRect(x, 0, cfg.ribWidth, H);
      bmp.fillRect(x, 0, cfg.ribWidth, H);
    }
  }
  if (cfg.brick) {
    for (let y = 0; y < H; y += 8) {
      const off = (y / 8) % 2 === 0 ? 0 : 12;
      for (let x = -12; x < W; x += 24) {
        const v = (rand() - 0.5) * 18;
        col.fillStyle = `rgb(${Math.round(cfg.brickBase[0] + v)},${Math.round(cfg.brickBase[1] + v * 0.7)},${Math.round(cfg.brickBase[2] + v * 0.5)})`;
        col.fillRect(x + off + 1, y + 1, 22, 6);
      }
    }
  }

  const rows = cfg.rows;
  const cols = cfg.cols;
  const cellW = W / cols;
  const cellH = H / rows;

  // Floor-wide lighting coherence (whole office floors often lit together!)
  const floorLitBias = [];
  for (let r = 0; r < rows; r++) {
    floorLitBias.push(rand() < cfg.floorOnChance ? 0.85 : 0.15);
  }

  for (let r = 0; r < rows; r++) {
    const y0 = r * cellH;
    // Spandrel / floor slab band
    col.fillStyle = cfg.spandrelColor;
    col.fillRect(0, y0, W, cellH * cfg.spandrelRatio);
    bmp.fillStyle = '#bcbcbc';
    bmp.fillRect(0, y0, W, cellH * cfg.spandrelRatio);

    // Optional stone cornice / sill line
    if (cfg.sillColor) {
      col.fillStyle = cfg.sillColor;
      col.fillRect(0, y0 + cellH - 4, W, 3);
      bmp.fillStyle = '#e0e0e0';
      bmp.fillRect(0, y0 + cellH - 4, W, 3);
    }

    for (let c = 0; c < cols; c++) {
      const x0 = c * cellW;
      const padX = cellW * cfg.padX;
      const padTop = cellH * cfg.spandrelRatio;
      const padBot = cellH * cfg.padBot;
      const wx = x0 + padX;
      const wy = y0 + padTop;
      const ww = cellW - padX * 2;
      const wh = cellH - padTop - padBot;

      // Dark reflective glass pane
      col.fillStyle = cfg.glassColor;
      col.fillRect(wx, wy, ww, wh);
      rgh.fillStyle = cfg.glassRoughHex;
      rgh.fillRect(wx, wy, ww, wh);
      bmp.fillStyle = '#383838'; // recessed glass
      bmp.fillRect(wx, wy, ww, wh);

      // Decide if interior room is illuminated
      const litChance = floorLitBias[r] * cfg.litProb;
      const isLit = rand() < litChance;
      if (isLit) {
        const temp = rand();
        let cTop, cBot;
        if (temp < 0.42) {
          // Warm hotel / tungsten interior
          cTop = '#ffe5b0';
          cBot = '#9e6232';
        } else if (temp < 0.78) {
          // Crisp Manhattan office fluorescent
          cTop = '#e8f2ff';
          cBot = '#6d8299';
        } else if (temp < 0.92) {
          // Amber golden lounge
          cTop = '#ffc86e';
          cBot = '#804520';
        } else {
          // Subtle cool cyan/TV monitor room accent
          cTop = '#a8e4ff';
          cBot = '#355e7d';
        }
        const g = em.createLinearGradient(0, wy, 0, wy + wh);
        g.addColorStop(0.0, cTop);
        g.addColorStop(0.45, cTop);
        g.addColorStop(1.0, cBot);

        const dim = 0.45 + rand() * 0.55;
        em.save();
        em.globalAlpha = dim;
        em.fillStyle = g;
        em.fillRect(wx + 1, wy + 1, ww - 2, wh - 2);

        // Occasional lowered blinds on top half
        if (rand() < 0.32) {
          em.fillStyle = '#000000';
          em.globalAlpha = 0.6;
          em.fillRect(wx + 1, wy + 1, ww - 2, wh * (0.28 + rand() * 0.25));
        }
        // Subtle interior mullion / pillar silhouette
        if (ww > 18 && rand() < 0.45) {
          em.fillStyle = '#09090d';
          em.globalAlpha = 0.45;
          em.fillRect(wx + ww * 0.48, wy, 2, wh);
        }
        em.restore();

        // Also tint albedo slightly warm so daytime still reads well
        col.save();
        col.globalAlpha = 0.25;
        col.fillStyle = cTop;
        col.fillRect(wx + 1, wy + 1, ww - 2, wh - 2);
        col.restore();
      } else {
        // Subtle sky/neon reflection tint on dark glass
        const rg = col.createLinearGradient(0, wy, 0, wy + wh);
        rg.addColorStop(0, cfg.glassReflectTop);
        rg.addColorStop(1, cfg.glassColor);
        col.fillStyle = rg;
        col.fillRect(wx + 1, wy + 1, ww - 2, wh - 2);
      }

      // Crisp mullion vertical divider inside wide modern windows
      if (cfg.innerMullion && ww > 14) {
        col.fillStyle = cfg.mullionColor;
        col.fillRect(wx + ww * 0.5 - 1, wy, 2, wh);
        em.fillStyle = '#000000';
        em.fillRect(wx + ww * 0.5 - 1, wy, 2, wh);
      }
    }
  }

  // Subtle grime & weathering noise across facade
  col.fillStyle = 'rgba(0,0,0,0.06)';
  for (let i = 0; i < 600; i++) {
    col.fillRect(rand() * W, rand() * H, 2 + rand() * 8, 2 + rand() * 6);
  }

  const wrap = (canvas, isSRGB) => {
    const t = new THREE.CanvasTexture(canvas);
    t.wrapS = THREE.RepeatWrapping;
    t.wrapT = THREE.RepeatWrapping;
    t.anisotropy = 8;
    if (isSRGB) t.colorSpace = THREE.SRGBColorSpace;
    return t;
  };

  return new THREE.MeshStandardMaterial({
    map: wrap(colC, true),
    emissive: new THREE.Color(0xffffff),
    emissiveMap: wrap(emC, true),
    emissiveIntensity: cfg.emissiveScale,
    roughnessMap: wrap(rghC, false),
    roughness: 1.0,
    metalness: cfg.metalness,
    bumpMap: wrap(bmpC, false),
    bumpScale: cfg.bumpScale,
    envMapIntensity: cfg.envIntensity,
  });
}

export function createManhattanMaterials() {
  const styles = [
    // 0: Modern Glass Curtain Wall (4 TS, 3 TS, 7 TS, 1500 Bway, Morgan Stanley)
    buildFacadeTextureSet({
      seed: 101,
      rows: 8, cols: 10,
      wallColor: '#1d2738',
      spandrelColor: '#151f2e',
      glassColor: '#0e1928',
      glassReflectTop: '#243c5c',
      mullionColor: '#3a4960',
      wallRoughHex: '#555555',
      glassRoughHex: '#181818',
      padX: 0.08, spandrelRatio: 0.28, padBot: 0.06,
      litProb: 0.56, floorOnChance: 0.55,
      innerMullion: true,
      metalness: 0.65, bumpScale: 0.08, envIntensity: 1.45,
      emissiveScale: 1.15,
    }),
    // 1: Dark Anodized Steel & Tall Glass (1515 One Astor Plaza, 1540 Bertelsmann)
    buildFacadeTextureSet({
      seed: 202,
      rows: 8, cols: 12,
      wallColor: '#14171f',
      spandrelColor: '#101319',
      glassColor: '#0c121c',
      glassReflectTop: '#1f2d42',
      mullionColor: '#2a303d',
      wallRoughHex: '#4a4a4a',
      glassRoughHex: '#151515',
      padX: 0.14, spandrelRatio: 0.24, padBot: 0.05,
      litProb: 0.54, floorOnChance: 0.52,
      ribs: true, ribStep: 42.6, ribWidth: 5, ribColor: '#232834',
      innerMullion: false,
      metalness: 0.72, bumpScale: 0.12, envIntensity: 1.35,
      emissiveScale: 1.15,
    }),
    // 2: Art Deco Limestone & Terracotta (1501 Paramount Building, historic Midtown towers)
    buildFacadeTextureSet({
      seed: 303,
      rows: 8, cols: 8,
      wallColor: '#8d7f6e',
      spandrelColor: '#766959',
      sillColor: '#a69886',
      glassColor: '#161b24',
      glassReflectTop: '#2b3446',
      mullionColor: '#5c5246',
      wallRoughHex: '#c8c8c8',
      glassRoughHex: '#242424',
      padX: 0.22, spandrelRatio: 0.26, padBot: 0.12,
      litProb: 0.48, floorOnChance: 0.45,
      ribs: true, ribStep: 64, ribWidth: 10, ribColor: '#9c8f7d',
      innerMullion: true,
      metalness: 0.12, bumpScale: 0.18, envIntensity: 0.65,
      emissiveScale: 1.05,
    }),
    // 3: Brutalist Precast Concrete & Hotel Windows (New York Marriott Marquis)
    buildFacadeTextureSet({
      seed: 404,
      rows: 10, cols: 10,
      wallColor: '#6f6b67',
      spandrelColor: '#5a5652',
      sillColor: '#86817c',
      glassColor: '#151a22',
      glassReflectTop: '#2c3544',
      mullionColor: '#484542',
      wallRoughHex: '#d4d4d4',
      glassRoughHex: '#222222',
      padX: 0.16, spandrelRatio: 0.34, padBot: 0.10,
      litProb: 0.46, floorOnChance: 0.58,
      ribs: true, ribStep: 51.2, ribWidth: 7, ribColor: '#7d7873',
      innerMullion: false,
      metalness: 0.14, bumpScale: 0.2, envIntensity: 0.72,
      emissiveScale: 1.08,
    }),
    // 4: Historic Broadway Brick & Stone (Theater district & side streets)
    buildFacadeTextureSet({
      seed: 505,
      rows: 7, cols: 8,
      wallColor: '#5e382e',
      spandrelColor: '#4a2c24',
      sillColor: '#8d8072',
      glassColor: '#13161e',
      glassReflectTop: '#262d3c',
      mullionColor: '#3a2b26',
      wallRoughHex: '#dcdcdc',
      glassRoughHex: '#252525',
      padX: 0.24, spandrelRatio: 0.26, padBot: 0.14,
      litProb: 0.44, floorOnChance: 0.48,
      brick: true, brickBase: [96, 56, 46],
      innerMullion: true,
      metalness: 0.08, bumpScale: 0.22, envIntensity: 0.55,
      emissiveScale: 1.0,
    }),
    // 5: Dark Structural Billboard Core (One TS, Two TS, TSX, 20 TS)
    buildFacadeTextureSet({
      seed: 606,
      rows: 10, cols: 12,
      wallColor: '#12141a',
      spandrelColor: '#0c0e13',
      glassColor: '#0b0e14',
      glassReflectTop: '#1a2232',
      mullionColor: '#222630',
      wallRoughHex: '#707070',
      glassRoughHex: '#222222',
      padX: 0.12, spandrelRatio: 0.38, padBot: 0.08,
      litProb: 0.16, floorOnChance: 0.28,
      ribs: true, ribStep: 42.6, ribWidth: 4, ribColor: '#1c202a',
      innerMullion: false,
      metalness: 0.58, bumpScale: 0.14, envIntensity: 1.0,
      emissiveScale: 0.65,
    }),
  ];

  // Ground-floor illuminated Manhattan retail, coffee bar, & theater lobby storefronts!
  const storeC = makeCanvas(1024, 256);
  const storeEmC = makeCanvas(1024, 256);
  const sc = storeC.getContext('2d');
  const se = storeEmC.getContext('2d');
  const rand = mulberry32(909);

  // Dark granite & bronze structural storefront base
  sc.fillStyle = '#181b22';
  sc.fillRect(0, 0, 1024, 256);
  se.fillStyle = '#000000';
  se.fillRect(0, 0, 1024, 256);

  // Granite kickplate plinth along bottom & dark architectural cornice along top
  sc.fillStyle = '#252932';
  sc.fillRect(0, 0, 1024, 24);
  sc.fillRect(0, 234, 1024, 22);

  const bayCount = 8;
  const bw = 1024 / bayCount;
  const shopStyles = [
    { top: '#ffe4b5', mid: '#8e5a2b', fascia: '#1e2840', sign: 'BROADWAY CAFE', signCol: '#ffe299' },
    { top: '#e8f1ff', mid: '#3a5472', fascia: '#141924', sign: 'FLAGSHIP', signCol: '#dceeff' },
    { top: '#ffdfb0', mid: '#7d4422', fascia: '#3d1018', sign: 'BOX OFFICE', signCol: '#ffd866' },
    { top: '#f5ead6', mid: '#635140', fascia: '#182420', sign: 'NYC BOOKS', signCol: '#b8ffd8' },
    { top: '#ffe8c2', mid: '#8a5228', fascia: '#261b12', sign: 'ESPRESSO', signCol: '#ffcf70' },
    { top: '#dfeeff', mid: '#324864', fascia: '#161c2c', sign: 'MIDTOWN', signCol: '#88d8ff' },
    { top: '#ffe2ad', mid: '#7a4a24', fascia: '#2c1420', sign: 'THEATRE', signCol: '#ff9ec4' },
    { top: '#f0f5ff', mid: '#445266', fascia: '#1b1d24', sign: 'DELI • NYC', signCol: '#ffe066' },
  ];

  for (let i = 0; i < bayCount; i++) {
    const x = i * bw;
    const st = shopStyles[i % shopStyles.length];
    // Architectural granite pier between bays
    sc.fillStyle = '#2a2e38';
    sc.fillRect(x, 0, 12, 256);
    sc.fillStyle = '#383d4a';
    sc.fillRect(x + 2, 0, 2, 256);

    // Subtle illuminated storefront fascia sign band
    sc.fillStyle = st.fascia;
    sc.fillRect(x + 12, 24, bw - 12, 36);
    se.fillStyle = st.fascia;
    se.fillRect(x + 12, 24, bw - 12, 36);
    // Crisp signage text on fascia
    se.font = '800 15px "Helvetica Neue", Arial, sans-serif';
    se.fillStyle = st.signCol;
    se.textAlign = 'center';
    se.textBaseline = 'middle';
    se.fillText(st.sign, x + 12 + (bw - 12) * 0.5, 42);
    sc.font = '800 15px "Helvetica Neue", Arial, sans-serif';
    sc.fillStyle = st.signCol;
    sc.textAlign = 'center';
    sc.textBaseline = 'middle';
    sc.fillText(st.sign, x + 12 + (bw - 12) * 0.5, 42);

    // Dark fabric awning shadow below fascia
    sc.fillStyle = '#11141c';
    sc.fillRect(x + 12, 60, bw - 12, 16);

    // Warm architectural glass display window interior
    const g = se.createLinearGradient(0, 76, 0, 234);
    g.addColorStop(0.0, st.top);
    g.addColorStop(0.35, st.mid);
    g.addColorStop(1.0, '#141214');
    se.save();
    se.globalAlpha = 0.68 + rand() * 0.22;
    se.fillStyle = g;
    se.fillRect(x + 16, 76, bw - 20, 158);
    se.restore();

    sc.fillStyle = g;
    sc.fillRect(x + 16, 76, bw - 20, 158);

    // Interior ceiling downlight pools
    se.fillStyle = 'rgba(255,248,225,0.65)';
    se.fillRect(x + 24, 78, 22, 6);
    se.fillRect(x + bw - 42, 78, 22, 6);

    // Interior display shelves / silhouette depth + dark bronze window mullions
    sc.fillStyle = 'rgba(10,12,18,0.52)';
    se.fillStyle = 'rgba(0,0,0,0.58)';
    sc.fillRect(x + 22, 168, bw - 34, 66);
    se.fillRect(x + 22, 168, bw - 34, 66);

    // Crisp vertical door & window mullions
    sc.fillStyle = '#14171e';
    se.fillStyle = '#000000';
    const doorX = x + bw * 0.56;
    sc.fillRect(doorX, 76, 4, 158);
    se.fillRect(doorX, 76, 4, 158);
    sc.fillRect(x + 16, 118, bw - 20, 3);
    se.fillRect(x + 16, 118, bw - 20, 3);
  }

  const sMap = new THREE.CanvasTexture(storeC);
  sMap.wrapS = THREE.RepeatWrapping;
  sMap.wrapT = THREE.ClampToEdgeWrapping;
  sMap.colorSpace = THREE.SRGBColorSpace;
  sMap.anisotropy = 8;

  const sEm = new THREE.CanvasTexture(storeEmC);
  sEm.wrapS = THREE.RepeatWrapping;
  sEm.wrapT = THREE.ClampToEdgeWrapping;
  sEm.colorSpace = THREE.SRGBColorSpace;
  sEm.anisotropy = 8;

  const storefrontMat = new THREE.MeshStandardMaterial({
    map: sMap,
    emissive: new THREE.Color(0xffffff),
    emissiveMap: sEm,
    emissiveIntensity: 0.78,
    roughness: 0.22,
    metalness: 0.35,
    envMapIntensity: 1.35,
  });

  // Manhattan roof tar & gravel material
  const roofC = makeCanvas(256, 256);
  const rc = roofC.getContext('2d');
  rc.fillStyle = '#2a2c32';
  rc.fillRect(0, 0, 256, 256);
  const rRand = mulberry32(777);
  for (let i = 0; i < 1800; i++) {
    const v = 34 + Math.floor(rRand() * 24);
    rc.fillStyle = `rgb(${v},${v},${v + 3})`;
    rc.fillRect(rRand() * 256, rRand() * 256, 3, 3);
  }
  const roofTex = new THREE.CanvasTexture(roofC);
  roofTex.wrapS = THREE.RepeatWrapping;
  roofTex.wrapT = THREE.RepeatWrapping;
  roofTex.colorSpace = THREE.SRGBColorSpace;

  const roofMat = new THREE.MeshStandardMaterial({
    map: roofTex,
    roughness: 0.88,
    metalness: 0.1,
  });

  return {
    styles,
    storefrontMat,
    roofMat,
    setWindowEmissive(scale) {
      const baseScales = [1.15, 1.15, 1.05, 1.08, 1.0, 0.65];
      for (let i = 0; i < styles.length; i++) {
        styles[i].emissiveIntensity = baseScales[i] * scale;
      }
      storefrontMat.emissiveIntensity = Math.max(0.22, 0.78 * scale);
    },
  };
}

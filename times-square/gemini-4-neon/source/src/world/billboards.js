import * as THREE from 'three';

/**
 * Procedural Times Square Iconic Billboards & Animated LED Spectaculars.
 * Every single sign is drawn 100% procedurally via Canvas2D + custom GPU GLSL LED-pitch/motion shaders.
 * Placed along exact real-world OSM facade coordinates and outward normals.
 */

function createCanvas(w, h) {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  return c;
}

// Helper: draw rich vector artwork into a cell (ox, oy, cw, ch) on an atlas canvas
function drawAdArt(ctx, ox, oy, cw, ch, id) {
  ctx.save();
  ctx.beginPath();
  ctx.rect(ox, oy, cw, ch);
  ctx.clip();
  ctx.translate(ox, oy);

  const grad = (x0, y0, x1, y1, stops) => {
    const g = ctx.createLinearGradient(x0, y0, x1, y1);
    for (const [p, c] of stops) g.addColorStop(p, c);
    return g;
  };

  const centerText = (txt, x, y, font, fill, stroke = null, lw = 4) => {
    ctx.font = font;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    if (stroke) {
      ctx.strokeStyle = stroke;
      ctx.lineWidth = lw;
      ctx.strokeText(txt, x, y);
    }
    ctx.fillStyle = fill;
    ctx.fillText(txt, x, y);
  };

  switch (id) {
    case 'COCA_COLA_3D': {
      // Iconic Two Times Square Crimson Red & Dynamic Ribbon Wave
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#c80014'], [0.45, '#f20c1f'], [1, '#8c000c']]);
      ctx.fillRect(0, 0, cw, ch);
      // Subtle 3D robotic cube grid lines
      ctx.strokeStyle = 'rgba(255,255,255,0.12)';
      ctx.lineWidth = 2;
      for (let x = 0; x < cw; x += 28) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, ch); ctx.stroke(); }
      for (let y = 0; y < ch; y += 28) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(cw, y); ctx.stroke(); }
      // Iconic flowing white dynamic ribbon wave
      ctx.fillStyle = 'rgba(255,255,255,0.92)';
      ctx.beginPath();
      ctx.moveTo(0, ch * 0.72);
      ctx.bezierCurveTo(cw * 0.28, ch * 0.52, cw * 0.65, ch * 0.92, cw, ch * 0.62);
      ctx.lineTo(cw, ch * 0.72);
      ctx.bezierCurveTo(cw * 0.65, ch * 1.0, cw * 0.28, ch * 0.62, 0, ch * 0.80);
      ctx.closePath();
      ctx.fill();
      // Sparkling fizz bubbles
      ctx.fillStyle = 'rgba(255,235,235,0.45)';
      for (let i = 0; i < 36; i++) {
        const bx = ((i * 73) % 100) * 0.01 * cw;
        const by = ((i * 41) % 100) * 0.01 * ch;
        ctx.beginPath(); ctx.arc(bx, by, 3 + (i % 5) * 2.2, 0, Math.PI * 2); ctx.fill();
      }
      centerText('Coca-Cola', cw * 0.5, ch * 0.36, `italic 900 ${Math.round(ch * 0.36)}px Georgia, "Times New Roman", serif`, '#ffffff', 'rgba(80,0,0,0.4)', 8);
      centerText('REAL MAGIC • NEW YORK', cw * 0.5, ch * 0.88, `700 ${Math.round(ch * 0.095)}px "Helvetica Neue", Arial, sans-serif`, '#ffe8ea');
      break;
    }

    case 'MARRIOTT_MEGA': {
      // Colossal 330-foot Marriott Marquis Panoramic Digital Spectacular (wide vibrant Manhattan art!)
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#071438'], [0.35, '#190b4a'], [0.7, '#062c5c'], [1, '#120829']]);
      ctx.fillRect(0, 0, cw, ch);
      // Radiant geometric neon horizon waves
      for (let i = 0; i < 6; i++) {
        ctx.strokeStyle = ['#00e5ff', '#ff2d95', '#ffbb00', '#66ffaa', '#3388ff', '#ff4466'][i];
        ctx.lineWidth = 6;
        ctx.globalAlpha = 0.75;
        ctx.beginPath();
        for (let x = 0; x <= cw; x += 16) {
          const y = ch * (0.3 + i * 0.09) + Math.sin(x * 0.012 + i * 1.1) * ch * 0.14;
          if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.stroke();
      }
      ctx.globalAlpha = 1;
      // Stylized glowing Manhattan skyline silhouette across right half
      ctx.fillStyle = 'rgba(0, 225, 255, 0.22)';
      const bars = [0.42, 0.65, 0.52, 0.84, 0.58, 0.75, 0.45, 0.68, 0.9, 0.55, 0.62, 0.48];
      bars.forEach((bh, i) => {
        const bx = cw * 0.06 + i * (cw * 0.075);
        ctx.fillRect(bx, ch * (1 - bh * 0.52), cw * 0.048, ch * bh * 0.52);
      });
      centerText('BROADWAY  •  THE HEART OF NEW YORK', cw * 0.5, ch * 0.34, `900 ${Math.round(ch * 0.24)}px "Helvetica Neue", Arial, sans-serif`, '#ffffff', '#00d4ff', 6);
      centerText('MARRIOTT MARQUIS  •  TIMES SQUARE  •  45TH – 46TH ST', cw * 0.5, ch * 0.68, `700 ${Math.round(ch * 0.12)}px "Helvetica Neue", Arial, sans-serif`, '#ffd84d');
      break;
    }

    case 'LION_KING': {
      // Iconic Minskoff Theatre (1515 Broadway) THE LION KING blazing African sunset gold!
      ctx.fillStyle = grad(0, 0, 0, ch, [[0, '#ff8800'], [0.45, '#ffbe00'], [0.8, '#e84800'], [1, '#260800']]);
      ctx.fillRect(0, 0, cw, ch);
      // Giant radiant sun disc behind lion
      ctx.fillStyle = '#fff066';
      ctx.beginPath(); ctx.arc(cw * 0.5, ch * 0.44, ch * 0.34, 0, Math.PI * 2); ctx.fill();
      // Stylized geometric lion mask emblem (100% procedural vector art!)
      ctx.strokeStyle = '#1b0700';
      ctx.fillStyle = '#1b0700';
      ctx.lineWidth = Math.max(4, ch * 0.025);
      // Mane rays
      for (let a = 0; a < 14; a++) {
        const ang = (a / 14) * Math.PI * 2;
        ctx.beginPath();
        ctx.moveTo(cw * 0.5 + Math.cos(ang) * ch * 0.16, ch * 0.44 + Math.sin(ang) * ch * 0.16);
        ctx.lineTo(cw * 0.5 + Math.cos(ang) * ch * 0.29, ch * 0.44 + Math.sin(ang) * ch * 0.29);
        ctx.stroke();
      }
      ctx.beginPath(); ctx.arc(cw * 0.5, ch * 0.44, ch * 0.15, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#ffbe00';
      ctx.beginPath(); ctx.arc(cw * 0.46, ch * 0.41, ch * 0.025, 0, Math.PI * 2); ctx.arc(cw * 0.54, ch * 0.41, ch * 0.025, 0, Math.PI * 2); ctx.fill();
      centerText("DISNEY'S", cw * 0.5, ch * 0.14, `700 ${Math.round(ch * 0.09)}px Georgia, serif`, '#260800');
      centerText('THE LION KING', cw * 0.5, ch * 0.74, `900 ${Math.round(ch * 0.19)}px Georgia, serif`, '#fff6c4', '#260800', 10);
      centerText('MINSKOFF THEATRE • BROADWAY', cw * 0.5, ch * 0.90, `800 ${Math.round(ch * 0.08)}px "Helvetica Neue", Arial, sans-serif`, '#ffd84d');
      break;
    }

    case 'WICKED': {
      // Emerald green Broadway Wicked spectacular
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#011c0c'], [0.45, '#076b2c'], [0.85, '#19c24b'], [1, '#022610']]);
      ctx.fillRect(0, 0, cw, ch);
      // Glowing emerald aura
      const rg = ctx.createRadialGradient(cw * 0.5, ch * 0.46, 10, cw * 0.5, ch * 0.46, cw * 0.45);
      rg.addColorStop(0, 'rgba(130,255,150,0.65)');
      rg.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.fillStyle = rg;
      ctx.fillRect(0, 0, cw, ch);
      // Stylized pointed witch hat silhouette
      ctx.fillStyle = '#070a09';
      ctx.beginPath();
      ctx.moveTo(cw * 0.5, ch * 0.10);
      ctx.lineTo(cw * 0.36, ch * 0.42);
      ctx.lineTo(cw * 0.64, ch * 0.42);
      ctx.closePath();
      ctx.fill();
      ctx.beginPath(); ctx.ellipse(cw * 0.5, ch * 0.42, cw * 0.26, ch * 0.05, 0, 0, Math.PI * 2); ctx.fill();
      centerText('WICKED', cw * 0.5, ch * 0.64, `900 ${Math.round(ch * 0.26)}px Georgia, serif`, '#d8ffe0', '#02240d', 8);
      centerText('BROADWAY’S BIGGEST BLOCKBUSTER', cw * 0.5, ch * 0.87, `700 ${Math.round(ch * 0.08)}px "Helvetica Neue", Arial, sans-serif`, '#9affb2');
      break;
    }

    case 'HAMILTON': {
      // Iconic black-and-gold Hamilton star silhouette
      ctx.fillStyle = grad(0, 0, 0, ch, [[0, '#f2b824'], [0.65, '#c88810'], [1, '#291a04']]);
      ctx.fillRect(0, 0, cw, ch);
      // 5-pointed star in center
      ctx.fillStyle = '#0c0b09';
      ctx.beginPath();
      for (let i = 0; i < 10; i++) {
        const r = i % 2 === 0 ? ch * 0.26 : ch * 0.11;
        const a = -Math.PI / 2 + (i * Math.PI) / 5;
        const px = cw * 0.5 + Math.cos(a) * r;
        const py = ch * 0.42 + Math.sin(a) * r;
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.closePath(); ctx.fill();
      centerText('HAMILTON', cw * 0.5, ch * 0.78, `900 ${Math.round(ch * 0.19)}px Georgia, serif`, '#0c0b09', '#ffe280', 4);
      centerText('AN AMERICAN MUSICAL • RICHARD RODGERS', cw * 0.5, ch * 0.92, `700 ${Math.round(ch * 0.068)}px "Helvetica Neue", Arial, sans-serif`, '#fff0b3');
      break;
    }

    case 'MOULIN_ROUGE': {
      // Crimson velvet & sparkling ruby diamond Moulin Rouge!
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#3a0010'], [0.5, '#b8002b'], [1, '#2b000a']]);
      ctx.fillRect(0, 0, cw, ch);
      // Art-nouveau golden starburst rays
      ctx.strokeStyle = 'rgba(255, 200, 90, 0.32)';
      ctx.lineWidth = 4;
      for (let i = 0; i < 20; i++) {
        const a = (i / 20) * Math.PI * 2;
        ctx.beginPath();
        ctx.moveTo(cw * 0.5, ch * 0.45);
        ctx.lineTo(cw * 0.5 + Math.cos(a) * cw * 0.65, ch * 0.45 + Math.sin(a) * cw * 0.65);
        ctx.stroke();
      }
      // Windmill silhouette
      ctx.strokeStyle = '#ff4466';
      ctx.lineWidth = 10;
      ctx.beginPath();
      ctx.moveTo(cw * 0.35, ch * 0.18); ctx.lineTo(cw * 0.65, ch * 0.52);
      ctx.moveTo(cw * 0.65, ch * 0.18); ctx.lineTo(cw * 0.35, ch * 0.52);
      ctx.stroke();
      centerText('MOULIN ROUGE!', cw * 0.5, ch * 0.56, `italic 900 ${Math.round(ch * 0.18)}px Georgia, serif`, '#fff0f5', '#6e0019', 10);
      centerText('THE MUSICAL • AL HIRSCHFELD THEATRE', cw * 0.5, ch * 0.82, `800 ${Math.round(ch * 0.075)}px "Helvetica Neue", Arial, sans-serif`, '#ffd666');
      break;
    }

    case 'ALADDIN': {
      // Royal midnight indigo & golden magic lamp (New Amsterdam Theatre 42nd St!)
      ctx.fillStyle = grad(0, 0, 0, ch, [[0, '#0a0f42'], [0.55, '#2b1b78'], [1, '#120836']]);
      ctx.fillRect(0, 0, cw, ch);
      // Golden magic swirl
      ctx.strokeStyle = '#ffd040';
      ctx.lineWidth = 8;
      ctx.beginPath();
      ctx.arc(cw * 0.5, ch * 0.42, ch * 0.28, 0.2, Math.PI * 1.85);
      ctx.stroke();
      centerText("DISNEY'S", cw * 0.5, ch * 0.17, `700 ${Math.round(ch * 0.09)}px Georgia, serif`, '#7ae2ff');
      centerText('ALADDIN', cw * 0.5, ch * 0.48, `900 ${Math.round(ch * 0.24)}px Georgia, serif`, '#ffd84d', '#4a1b8c', 8);
      centerText('NEW AMSTERDAM THEATRE • 42ND ST', cw * 0.5, ch * 0.82, `700 ${Math.round(ch * 0.075)}px "Helvetica Neue", Arial, sans-serif`, '#a8e8ff');
      break;
    }

    case 'CHICAGO': {
      // Classic noir black-and-red Broadway CHICAGO
      ctx.fillStyle = '#09090d';
      ctx.fillRect(0, 0, cw, ch);
      ctx.fillStyle = '#d40022';
      ctx.fillRect(0, ch * 0.22, cw, ch * 0.46);
      centerText('CHICAGO', cw * 0.5, ch * 0.46, `900 ${Math.round(ch * 0.28)}px Impact, "Arial Black", sans-serif`, '#ffffff', '#09090d', 10);
      centerText('THE MUSICAL • AMBASSADOR THEATRE', cw * 0.5, ch * 0.83, `800 ${Math.round(ch * 0.08)}px "Helvetica Neue", Arial, sans-serif`, '#ff4055');
      break;
    }

    case 'NASDAQ': {
      // Iconic 4 Times Square electric cyan-blue Nasdaq MarketSite cylindrical display!
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#002255'], [0.4, '#0072c6'], [0.75, '#00b4e6'], [1, '#001e4a']]);
      ctx.fillRect(0, 0, cw, ch);
      // Glowing financial data grid & rising stock curve
      ctx.strokeStyle = 'rgba(130, 235, 255, 0.24)';
      ctx.lineWidth = 2;
      for (let x = 0; x < cw; x += 48) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, ch); ctx.stroke(); }
      for (let y = 0; y < ch; y += 36) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(cw, y); ctx.stroke(); }
      ctx.strokeStyle = '#66ffcc';
      ctx.lineWidth = 7;
      ctx.beginPath();
      const pts = [0.78, 0.72, 0.74, 0.62, 0.65, 0.52, 0.56, 0.40, 0.44, 0.32, 0.24];
      pts.forEach((p, i) => {
        const px = (i / (pts.length - 1)) * cw;
        const py = p * ch;
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      });
      ctx.stroke();
      // Iconic Nasdaq ribbon logo + typography
      centerText('Nasdaq', cw * 0.5, ch * 0.34, `900 ${Math.round(ch * 0.25)}px "Helvetica Neue", Arial, sans-serif`, '#ffffff', '#003875', 6);
      centerText('MARKETSITE • TIMES SQUARE', cw * 0.5, ch * 0.58, `800 ${Math.round(ch * 0.09)}px "Helvetica Neue", Arial, sans-serif`, '#99eeff');
      // Bottom live-style ticker strip
      ctx.fillStyle = 'rgba(0, 12, 34, 0.85)';
      ctx.fillRect(0, ch * 0.74, cw, ch * 0.22);
      centerText('NDX 21,842 ▲1.4%   AAPL ▲2.1%   NVDA ▲3.8%   MSFT ▲1.2%', cw * 0.5, ch * 0.85, `700 ${Math.round(ch * 0.075)}px Menlo, monospace`, '#55ffaa');
      break;
    }

    case 'REUTERS': {
      // Iconic 3 Times Square Thomson Reuters orange/black financial tower!
      ctx.fillStyle = grad(0, 0, 0, ch, [[0, '#12141a'], [0.55, '#1d222e'], [1, '#0c0d12']]);
      ctx.fillRect(0, 0, cw, ch);
      // Thomson Reuters dotted radial orange emblem
      const rx = cw * 0.5, ry = ch * 0.28, rr = Math.min(cw, ch) * 0.16;
      for (let ring = 0; ring < 3; ring++) {
        const count = 10 + ring * 4;
        for (let k = 0; k < count; k++) {
          const a = (k / count) * Math.PI * 2 + ring * 0.2;
          const r = rr * (0.45 + ring * 0.28);
          ctx.fillStyle = ring === 2 ? '#ff8000' : '#ffaa33';
          ctx.beginPath(); ctx.arc(rx + Math.cos(a) * r, ry + Math.sin(a) * r, 4 + ring * 1.5, 0, Math.PI * 2); ctx.fill();
        }
      }
      centerText('THOMSON', cw * 0.5, ch * 0.56, `700 ${Math.round(ch * 0.11)}px "Helvetica Neue", Arial, sans-serif`, '#ffffff');
      centerText('REUTERS', cw * 0.5, ch * 0.70, `900 ${Math.round(ch * 0.14)}px "Helvetica Neue", Arial, sans-serif`, '#ff8811');
      ctx.fillStyle = '#ff8000';
      ctx.fillRect(cw * 0.08, ch * 0.82, cw * 0.84, ch * 0.09);
      centerText('LIVE GLOBAL MARKETS • 3 TIMES SQUARE', cw * 0.5, ch * 0.865, `800 ${Math.round(ch * 0.055)}px "Helvetica Neue", Arial, sans-serif`, '#0a0b0e');
      break;
    }

    case 'ONE_TS_TOP': {
      // One Times Square Upper Crown Screen (NYE / Times Square Ball Iconic Gold & Midnight)
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#070a24'], [0.5, '#1e104d'], [1, '#09071a']]);
      ctx.fillRect(0, 0, cw, ch);
      // Radiant golden confetti bursts
      const rg = ctx.createRadialGradient(cw * 0.5, ch * 0.42, 8, cw * 0.5, ch * 0.42, cw * 0.5);
      rg.addColorStop(0, 'rgba(255,220,100,0.75)');
      rg.addColorStop(0.5, 'rgba(255,60,140,0.35)');
      rg.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.fillStyle = rg;
      ctx.fillRect(0, 0, cw, ch);
      centerText('ONE TIMES', cw * 0.5, ch * 0.34, `900 ${Math.round(ch * 0.18)}px "Helvetica Neue", Arial, sans-serif`, '#ffffff', '#ff2266', 6);
      centerText('SQUARE', cw * 0.5, ch * 0.56, `900 ${Math.round(ch * 0.21)}px "Helvetica Neue", Arial, sans-serif`, '#ffd952', '#4a0830', 6);
      centerText('CROSSROADS OF THE WORLD', cw * 0.5, ch * 0.82, `800 ${Math.round(ch * 0.08)}px "Helvetica Neue", Arial, sans-serif`, '#88f0ff');
      break;
    }

    case 'ONE_TS_RED': {
      // Vibrant Crimson-Magenta Fashion / Tech Spectacular on One Times Square
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#ff004c'], [0.55, '#b80066'], [1, '#3d0044']]);
      ctx.fillRect(0, 0, cw, ch);
      ctx.strokeStyle = 'rgba(255,255,255,0.28)';
      ctx.lineWidth = 8;
      ctx.strokeRect(20, 20, cw - 40, ch - 40);
      centerText('NYC', cw * 0.5, ch * 0.38, `900 ${Math.round(ch * 0.34)}px "Helvetica Neue", Arial, sans-serif`, '#ffffff');
      centerText('NEW YORK CITY • LIVE', cw * 0.5, ch * 0.76, `800 ${Math.round(ch * 0.10)}px "Helvetica Neue", Arial, sans-serif`, '#ffe066');
      break;
    }

    case 'ONE_TS_TECH': {
      // Sleek Electric Blue / White Tech Spectacular on One Times Square
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#001638'], [0.5, '#0062e6'], [1, '#00c6ff']]);
      ctx.fillRect(0, 0, cw, ch);
      // Glowing orbital rings
      ctx.strokeStyle = 'rgba(255,255,255,0.45)';
      ctx.lineWidth = 5;
      ctx.beginPath(); ctx.ellipse(cw * 0.5, ch * 0.5, cw * 0.4, ch * 0.28, -0.25, 0, Math.PI * 2); ctx.stroke();
      ctx.beginPath(); ctx.ellipse(cw * 0.5, ch * 0.5, cw * 0.36, ch * 0.24, 0.35, 0, Math.PI * 2); ctx.stroke();
      centerText('SAMSUNG', cw * 0.5, ch * 0.44, `900 ${Math.round(ch * 0.20)}px "Helvetica Neue", Arial, sans-serif`, '#ffffff');
      centerText('GALAXY • TIMES SQUARE', cw * 0.5, ch * 0.72, `700 ${Math.round(ch * 0.095)}px "Helvetica Neue", Arial, sans-serif`, '#ccf2ff');
      break;
    }

    case 'I_LOVE_NY': {
      // Classic bold crisp I ♥ NY graphic (balanced luminance so it never washes out under HDR bloom!)
      ctx.fillStyle = '#d4dae4';
      ctx.fillRect(0, 0, cw, ch);
      ctx.strokeStyle = '#0e1016';
      ctx.lineWidth = 18;
      ctx.strokeRect(14, 14, cw - 28, ch - 28);
      // Draw crisp red heart vector
      ctx.fillStyle = '#e00024';
      const hx = cw * 0.64, hy = ch * 0.34, hs = ch * 0.13;
      ctx.beginPath();
      ctx.moveTo(hx, hy + hs * 0.95);
      ctx.bezierCurveTo(hx - hs * 1.35, hy + hs * 0.1, hx - hs * 1.1, hy - hs * 1.05, hx, hy - hs * 0.25);
      ctx.bezierCurveTo(hx + hs * 1.1, hy - hs * 1.05, hx + hs * 1.35, hy + hs * 0.1, hx, hy + hs * 0.95);
      ctx.fill();
      centerText('I', cw * 0.33, ch * 0.36, `900 ${Math.round(ch * 0.36)}px Georgia, serif`, '#0e1016');
      centerText('NY', cw * 0.5, ch * 0.74, `900 ${Math.round(ch * 0.38)}px Georgia, serif`, '#0e1016');
      break;
    }

    case 'DISNEY_STORE': {
      // 1540 Broadway Flagship Disney Store midnight-blue castle & stars
      ctx.fillStyle = grad(0, 0, 0, ch, [[0, '#04124a'], [0.6, '#1438a8'], [1, '#2666e0']]);
      ctx.fillRect(0, 0, cw, ch);
      // Starburst arc
      ctx.strokeStyle = '#ffeb80';
      ctx.lineWidth = 5;
      ctx.beginPath(); ctx.arc(cw * 0.5, ch * 0.56, ch * 0.38, Math.PI * 1.1, Math.PI * 1.9); ctx.stroke();
      // Castle spires silhouette
      ctx.fillStyle = '#8ec8ff';
      const sx = cw * 0.5;
      ctx.fillRect(sx - 45, ch * 0.45, 90, ch * 0.42);
      ctx.beginPath(); ctx.moveTo(sx, ch * 0.12); ctx.lineTo(sx - 24, ch * 0.45); ctx.lineTo(sx + 24, ch * 0.45); ctx.closePath(); ctx.fill();
      centerText('Disney', cw * 0.5, ch * 0.54, `italic 900 ${Math.round(ch * 0.28)}px Georgia, serif`, '#ffffff', '#051654', 8);
      centerText('TIMES SQUARE • 1540 BROADWAY', cw * 0.5, ch * 0.86, `800 ${Math.round(ch * 0.08)}px "Helvetica Neue", Arial, sans-serif`, '#ffe57f');
      break;
    }

    case 'GREAT_WALL_1540': {
      // 1540 Broadway "The Great Wall / Monsta" vivid anamorphic 3D neon portal!
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#140529'], [0.4, '#400b6e'], [0.75, '#c41268'], [1, '#ff6a00']]);
      ctx.fillRect(0, 0, cw, ch);
      // Anamorphic 3D perspective tunnel lines
      ctx.strokeStyle = 'rgba(0, 245, 255, 0.72)';
      ctx.lineWidth = 4;
      for (let i = 1; i <= 5; i++) {
        const s = i * 0.16;
        ctx.strokeRect(cw * (0.5 - s * 0.5), ch * (0.5 - s * 0.5), cw * s, ch * s);
      }
      centerText('1540 BROADWAY', cw * 0.5, ch * 0.36, `900 ${Math.round(ch * 0.19)}px "Helvetica Neue", Arial, sans-serif`, '#ffffff', '#ff0077', 6);
      centerText('NEW YORK • FASHION • CULTURE', cw * 0.5, ch * 0.68, `800 ${Math.round(ch * 0.10)}px "Helvetica Neue", Arial, sans-serif`, '#00f0ff');
      break;
    }

    case 'TSX_STAGE': {
      // TSX Broadway 1568 Broadway colossal curved stage & entertainment screen!
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#0c0524'], [0.35, '#2b066b'], [0.7, '#d90479'], [1, '#00c8ff']]);
      ctx.fillRect(0, 0, cw, ch);
      // Vibrant audio equalizer bars
      for (let i = 0; i < 24; i++) {
        const h = (0.18 + Math.abs(Math.sin(i * 0.65)) * 0.55) * ch;
        ctx.fillStyle = i % 2 === 0 ? 'rgba(0,235,255,0.42)' : 'rgba(255,50,165,0.45)';
        ctx.fillRect((i / 24) * cw + 4, ch - h, cw / 24 - 8, h);
      }
      centerText('TSX BROADWAY', cw * 0.5, ch * 0.36, `900 ${Math.round(ch * 0.22)}px "Helvetica Neue", Arial, sans-serif`, '#ffffff', '#ff0088', 7);
      centerText('LIVE STAGE • PALACE THEATRE • 47TH ST', cw * 0.5, ch * 0.68, `800 ${Math.round(ch * 0.095)}px "Helvetica Neue", Arial, sans-serif`, '#88f8ff');
      break;
    }

    case 'HERSHEYS_20TS': {
      // 20 Times Square (701 7th Ave) Hershey's Chocolate World & Edition wraparound!
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#2a0e05'], [0.5, '#59200b'], [1, '#361206']]);
      ctx.fillRect(0, 0, cw, ch);
      // Iconic silver metallic wrapper band
      ctx.fillStyle = grad(0, ch * 0.14, 0, ch * 0.22, [[0, '#c0c8d4'], [0.5, '#ffffff'], [1, '#8c94a0']]);
      ctx.fillRect(0, ch * 0.14, cw, ch * 0.07);
      ctx.fillRect(0, ch * 0.79, cw, ch * 0.07);
      centerText("HERSHEY'S", cw * 0.5, ch * 0.44, `900 ${Math.round(ch * 0.24)}px "Helvetica Neue", Arial, sans-serif`, '#ffffff', '#1a0802', 8);
      centerText('CHOCOLATE WORLD • 7TH AVE & 47TH', cw * 0.5, ch * 0.67, `800 ${Math.round(ch * 0.088)}px "Helvetica Neue", Arial, sans-serif`, '#ffcb66');
      break;
    }

    case 'MMS_WORLD': {
      // 1600 Broadway M&M's World blazing yellow with colorful candy discs!
      ctx.fillStyle = '#ffcf00';
      ctx.fillRect(0, 0, cw, ch);
      const candyCols = ['#e6001c', '#0072e5', '#00a846', '#ff6d00', '#6d2e1b'];
      candyCols.forEach((cc, i) => {
        ctx.fillStyle = cc;
        ctx.beginPath();
        ctx.arc(cw * (0.14 + i * 0.18), ch * 0.78, ch * 0.13, 0, Math.PI * 2);
        ctx.fill();
        centerText('m', cw * (0.14 + i * 0.18), ch * 0.78, `900 ${Math.round(ch * 0.12)}px Georgia, serif`, '#ffffff');
      });
      centerText("M&M'S", cw * 0.5, ch * 0.34, `900 ${Math.round(ch * 0.32)}px "Arial Black", sans-serif`, '#4a1d08', '#ffffff', 10);
      centerText('NEW YORK • 1600 BROADWAY', cw * 0.5, ch * 0.58, `900 ${Math.round(ch * 0.09)}px "Helvetica Neue", Arial, sans-serif`, '#4a1d08');
      break;
    }

    case 'ABC_STUDIOS': {
      // 1500 Broadway Times Square Studios / Good Morning America ribbon!
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#071430'], [0.45, '#0b3578'], [0.8, '#0077dd'], [1, '#071430']]);
      ctx.fillRect(0, 0, cw, ch);
      ctx.fillStyle = '#ffbb00';
      ctx.fillRect(0, 0, cw, ch * 0.12);
      ctx.fillRect(0, ch * 0.88, cw, ch * 0.12);
      centerText('●  LIVE FROM TIMES SQUARE STUDIOS  •  GOOD MORNING AMERICA  •  ABC NEWS  •  1500 BROADWAY  ●', cw * 0.5, ch * 0.50, `900 ${Math.round(ch * 0.30)}px "Helvetica Neue", Arial, sans-serif`, '#ffffff');
      break;
    }

    case 'HARD_ROCK': {
      // 1501 Broadway Paramount Hard Rock Cafe warm amber/crimson emblem
      ctx.fillStyle = grad(0, 0, 0, ch, [[0, '#2a0505'], [0.5, '#8a1210'], [1, '#1a0404']]);
      ctx.fillRect(0, 0, cw, ch);
      ctx.fillStyle = '#f7be20';
      ctx.beginPath(); ctx.arc(cw * 0.5, ch * 0.48, ch * 0.36, 0, Math.PI * 2); ctx.fill();
      ctx.strokeStyle = '#8a1210';
      ctx.lineWidth = 10;
      ctx.stroke();
      centerText('Hard Rock', cw * 0.5, ch * 0.42, `900 ${Math.round(ch * 0.21)}px Georgia, serif`, '#8a1210', '#fff4cc', 4);
      centerText('CAFE • NEW YORK', cw * 0.5, ch * 0.66, `900 ${Math.round(ch * 0.11)}px "Helvetica Neue", Arial, sans-serif`, '#1a0404');
      break;
    }

    case 'PRUDENTIAL': {
      // Two Times Square classic deep royal blue Prudential financial sign
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#00306b'], [0.5, '#0062b8'], [1, '#002857']]);
      ctx.fillRect(0, 0, cw, ch);
      ctx.fillStyle = 'rgba(255,255,255,0.16)';
      ctx.beginPath(); ctx.arc(cw * 0.5, ch * 0.42, ch * 0.32, 0, Math.PI * 2); ctx.fill();
      centerText('Prudential', cw * 0.5, ch * 0.48, `800 ${Math.round(ch * 0.26)}px Georgia, serif`, '#ffffff');
      centerText('TWO TIMES SQUARE • NYC', cw * 0.5, ch * 0.80, `700 ${Math.round(ch * 0.09)}px "Helvetica Neue", Arial, sans-serif`, '#99ddff');
      break;
    }

    case 'MCDONALDS': {
      // 1528/1530 Broadway Flagship golden arches neon red/gold!
      ctx.fillStyle = '#c80815';
      ctx.fillRect(0, 0, cw, ch);
      ctx.strokeStyle = '#ffcb05';
      ctx.lineWidth = Math.max(12, ch * 0.085);
      ctx.beginPath();
      ctx.moveTo(cw * 0.28, ch * 0.72);
      ctx.quadraticCurveTo(cw * 0.38, ch * 0.08, cw * 0.50, ch * 0.55);
      ctx.quadraticCurveTo(cw * 0.62, ch * 0.08, cw * 0.72, ch * 0.72);
      ctx.stroke();
      centerText('TIMES SQUARE FLAGSHIP', cw * 0.5, ch * 0.88, `800 ${Math.round(ch * 0.09)}px "Helvetica Neue", Arial, sans-serif`, '#ffeb75');
      break;
    }

    case 'SONY_MUSIC': {
      // High-energy cyan/violet audio/entertainment spectacular
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#07041a'], [0.5, '#2b095e'], [1, '#004b82']]);
      ctx.fillRect(0, 0, cw, ch);
      ctx.strokeStyle = '#00f2ff';
      ctx.lineWidth = 6;
      for (let i = 0; i < 4; i++) {
        ctx.beginPath(); ctx.arc(cw * 0.5, ch * 0.5, (0.14 + i * 0.11) * ch, 0, Math.PI * 2); ctx.stroke();
      }
      centerText('SONY', cw * 0.5, ch * 0.42, `900 ${Math.round(ch * 0.28)}px Georgia, serif`, '#ffffff', '#00d4ff', 5);
      centerText('MUSIC • CINEMA • NEW YORK', cw * 0.5, ch * 0.76, `700 ${Math.round(ch * 0.095)}px "Helvetica Neue", Arial, sans-serif`, '#99f6ff');
      break;
    }

    case 'HADESTOWN': {
      // Moody amber/red floral Broadway Hadestown
      ctx.fillStyle = grad(0, 0, 0, ch, [[0, '#120806'], [0.55, '#40140a'], [1, '#0b0605']]);
      ctx.fillRect(0, 0, cw, ch);
      ctx.fillStyle = '#e6192e';
      ctx.beginPath(); ctx.arc(cw * 0.5, ch * 0.34, ch * 0.18, 0, Math.PI * 2); ctx.fill();
      centerText('HADESTOWN', cw * 0.5, ch * 0.66, `900 ${Math.round(ch * 0.18)}px Georgia, serif`, '#ffcf66');
      centerText('WALTER KERR THEATRE • 48TH ST', cw * 0.5, ch * 0.86, `700 ${Math.round(ch * 0.075)}px "Helvetica Neue", Arial, sans-serif`, '#ff7766');
      break;
    }

    case 'BOOK_OF_MORMON': {
      // Classic bright gold-and-black Book of Mormon poster
      ctx.fillStyle = '#f5f2e8';
      ctx.fillRect(0, 0, cw, ch);
      ctx.fillStyle = '#111111';
      ctx.fillRect(cw * 0.06, ch * 0.08, cw * 0.88, ch * 0.84);
      ctx.strokeStyle = '#ffd23f';
      ctx.lineWidth = 8;
      ctx.strokeRect(cw * 0.09, ch * 0.12, cw * 0.82, ch * 0.76);
      centerText('THE BOOK OF', cw * 0.5, ch * 0.34, `800 ${Math.round(ch * 0.13)}px Georgia, serif`, '#ffd23f');
      centerText('MORMON', cw * 0.5, ch * 0.56, `900 ${Math.round(ch * 0.22)}px Georgia, serif`, '#ffffff');
      centerText('EUGENE O’NEILL THEATRE • 49TH ST', cw * 0.5, ch * 0.79, `700 ${Math.round(ch * 0.07)}px "Helvetica Neue", Arial, sans-serif`, '#ffd23f');
      break;
    }

    case 'GATSBY': {
      // Art Deco gold-and-emerald The Great Gatsby Broadway
      ctx.fillStyle = '#071210';
      ctx.fillRect(0, 0, cw, ch);
      ctx.strokeStyle = '#f0c44d';
      ctx.lineWidth = 6;
      for (let i = 0; i < 6; i++) {
        ctx.beginPath();
        ctx.moveTo(cw * 0.5, ch * 0.95);
        ctx.lineTo(cw * (0.05 + i * 0.18), ch * 0.05);
        ctx.stroke();
      }
      ctx.fillStyle = 'rgba(7,18,16,0.75)';
      ctx.fillRect(cw * 0.08, ch * 0.26, cw * 0.84, ch * 0.48);
      ctx.strokeRect(cw * 0.08, ch * 0.26, cw * 0.84, ch * 0.48);
      centerText('THE GREAT', cw * 0.5, ch * 0.40, `700 ${Math.round(ch * 0.13)}px Georgia, serif`, '#f5d472');
      centerText('GATSBY', cw * 0.5, ch * 0.60, `900 ${Math.round(ch * 0.22)}px Georgia, serif`, '#ffffff');
      centerText('BROADWAY THEATRE', cw * 0.5, ch * 0.86, `700 ${Math.round(ch * 0.075)}px "Helvetica Neue", Arial, sans-serif`, '#52ffb8');
      break;
    }

    case 'ZIPPER_NEWS': {
      // Classic One Times Square News Zipper ticker
      ctx.fillStyle = '#0a0406';
      ctx.fillRect(0, 0, cw, ch);
      ctx.fillStyle = '#ff2222';
      ctx.fillRect(0, 0, cw, ch * 0.14);
      ctx.fillRect(0, ch * 0.86, cw, ch * 0.14);
      centerText('★ BREAKING: TIMES SQUARE LIVE • MIDTOWN MANHATTAN • BROADWAY SHOWS TONIGHT • NEW YORK CITY ★', cw * 0.5, ch * 0.50, `900 ${Math.round(ch * 0.42)}px Menlo, "Courier New", monospace`, '#ffcf33');
      break;
    }

    case 'LUXURY_WATCH': {
      // Deep emerald & gold luxury timepiece billboard (very Midtown/Times Square!)
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#021a12'], [0.5, '#07452e'], [1, '#02120c']]);
      ctx.fillRect(0, 0, cw, ch);
      ctx.strokeStyle = '#ffd566';
      ctx.lineWidth = 8;
      ctx.beginPath(); ctx.arc(cw * 0.5, ch * 0.42, ch * 0.25, 0, Math.PI * 2); ctx.stroke();
      // Watch hands
      ctx.beginPath();
      ctx.moveTo(cw * 0.5, ch * 0.42); ctx.lineTo(cw * 0.5, ch * 0.24);
      ctx.moveTo(cw * 0.5, ch * 0.42); ctx.lineTo(cw * 0.61, ch * 0.48);
      ctx.stroke();
      centerText('GENÈVE • NEW YORK', cw * 0.5, ch * 0.78, `800 ${Math.round(ch * 0.11)}px Georgia, serif`, '#ffe082');
      break;
    }

    case 'MORGAN_STANLEY': {
      // 1585 Broadway Morgan Stanley clean blue digital ticker facade
      ctx.fillStyle = '#061a38';
      ctx.fillRect(0, 0, cw, ch);
      ctx.fillStyle = '#00a8e8';
      ctx.fillRect(0, ch * 0.72, cw, ch * 0.10);
      centerText('Morgan Stanley', cw * 0.5, ch * 0.40, `800 ${Math.round(ch * 0.24)}px Georgia, serif`, '#ffffff');
      centerText('1585 BROADWAY • NEW YORK  •  S&P 500 ▲0.9%  •  DOW ▲0.7%', cw * 0.5, ch * 0.88, `700 ${Math.round(ch * 0.095)}px Menlo, monospace`, '#7ee8ff');
      break;
    }

    case 'BUBBA_GUMP': {
      // 1508 Broadway Bubba Gump iconic red-and-blue boardwalk sign
      ctx.fillStyle = '#113a7a';
      ctx.fillRect(0, 0, cw, ch);
      ctx.fillStyle = '#d91e2a';
      ctx.fillRect(cw * 0.06, ch * 0.14, cw * 0.88, ch * 0.56);
      centerText('BUBBA GUMP', cw * 0.5, ch * 0.42, `900 ${Math.round(ch * 0.22)}px Impact, sans-serif`, '#ffffff', '#0b224a', 6);
      centerText('SHRIMP CO. • 44TH & BROADWAY', cw * 0.5, ch * 0.84, `800 ${Math.round(ch * 0.095)}px "Helvetica Neue", Arial, sans-serif`, '#ffdd55');
      break;
    }

    case 'SPORTS_LIVE': {
      // Bold orange/blue New York sports & MSG live screen
      ctx.fillStyle = grad(0, 0, cw, ch, [[0, '#002a80'], [0.55, '#0052cc'], [1, '#ff5900']]);
      ctx.fillRect(0, 0, cw, ch);
      centerText('NEW YORK LIVE', cw * 0.5, ch * 0.36, `900 ${Math.round(ch * 0.22)}px Impact, sans-serif`, '#ffffff', '#001540', 6);
      centerText('GARDEN • BROADWAY • TONIGHT 8PM', cw * 0.5, ch * 0.72, `800 ${Math.round(ch * 0.11)}px "Helvetica Neue", Arial, sans-serif`, '#ffbb33');
      break;
    }

    case 'MARQUIS_THEATRE': {
      // Classic glowing theatre marquee for Marquis Theatre (46th St / Marriott)
      ctx.fillStyle = '#190814';
      ctx.fillRect(0, 0, cw, ch);
      ctx.strokeStyle = '#ffcf40';
      ctx.lineWidth = 10;
      ctx.strokeRect(10, 10, cw - 20, ch - 20);
      centerText('MARQUIS THEATRE', cw * 0.5, ch * 0.38, `900 ${Math.round(ch * 0.25)}px Georgia, serif`, '#ffe899');
      centerText('BROADWAY’S GRAND STAGE • 1535 BROADWAY', cw * 0.5, ch * 0.74, `700 ${Math.round(ch * 0.11)}px "Helvetica Neue", Arial, sans-serif`, '#ff66aa');
      break;
    }

    case 'PALACE_THEATRE': {
      // Classic gold-and-ivory Palace Theatre marquee (TSX Broadway 47th St!)
      ctx.fillStyle = '#24050c';
      ctx.fillRect(0, 0, cw, ch);
      ctx.strokeStyle = '#ffd566';
      ctx.lineWidth = 10;
      ctx.strokeRect(12, 12, cw - 24, ch - 24);
      centerText('THE PALACE', cw * 0.5, ch * 0.40, `900 ${Math.round(ch * 0.28)}px Georgia, serif`, '#fff2bd');
      centerText('HISTORIC BROADWAY THEATRE • EST. 1913', cw * 0.5, ch * 0.76, `700 ${Math.round(ch * 0.10)}px "Helvetica Neue", Arial, sans-serif`, '#ff88a8');
      break;
    }

    case 'VIACOM_PARAMOUNT': {
      // 1515 Broadway Paramount Global deep azure mountain star sign
      ctx.fillStyle = grad(0, 0, 0, ch, [[0, '#002266'], [0.55, '#0055cc'], [1, '#0099ff']]);
      ctx.fillRect(0, 0, cw, ch);
      // Mountain peak silhouette
      ctx.fillStyle = '#d8eeff';
      ctx.beginPath();
      ctx.moveTo(cw * 0.25, ch * 0.82);
      ctx.lineTo(cw * 0.5, ch * 0.22);
      ctx.lineTo(cw * 0.75, ch * 0.82);
      ctx.closePath();
      ctx.fill();
      centerText('Paramount', cw * 0.5, ch * 0.58, `italic 900 ${Math.round(ch * 0.24)}px Georgia, serif`, '#ffffff', '#002266', 8);
      centerText('1515 BROADWAY • ONE ASTOR PLAZA', cw * 0.5, ch * 0.86, `700 ${Math.round(ch * 0.08)}px "Helvetica Neue", Arial, sans-serif`, '#b8e8ff');
      break;
    }

    default: {
      ctx.fillStyle = '#111828';
      ctx.fillRect(0, 0, cw, ch);
      centerText('TIMES SQUARE NYC', cw * 0.5, ch * 0.5, `900 ${Math.round(ch * 0.2)}px Arial, sans-serif`, '#ffffff');
    }
  }

  ctx.restore();
}

export function buildTimesSquareBillboards(scene) {
  const group = new THREE.Group();
  group.name = 'TimesSquareBillboards';

  // Pack 24 distinct high-res procedural billboard artworks into a crisp 2048x2048 atlas (4 cols x 6 rows = 512x341 each!)
  const ATLAS_W = 2048, ATLAS_H = 2048;
  const COLS = 4, ROWS = 6;
  const cellW = ATLAS_W / COLS;
  const cellH = ATLAS_H / ROWS;

  const adIds = [
    'COCA_COLA_3D', 'MARRIOTT_MEGA', 'LION_KING', 'WICKED',
    'HAMILTON', 'MOULIN_ROUGE', 'ALADDIN', 'CHICAGO',
    'NASDAQ', 'REUTERS', 'ONE_TS_TOP', 'ONE_TS_RED',
    'ONE_TS_TECH', 'I_LOVE_NY', 'DISNEY_STORE', 'GREAT_WALL_1540',
    'TSX_STAGE', 'HERSHEYS_20TS', 'MMS_WORLD', 'ABC_STUDIOS',
    'HARD_ROCK', 'PRUDENTIAL', 'MCDONALDS', 'SONY_MUSIC',
  ];
  const adIndex = {};
  adIds.forEach((k, i) => { adIndex[k] = i; });

  const atlasCanvas = createCanvas(ATLAS_W, ATLAS_H);
  const actx = atlasCanvas.getContext('2d');
  actx.fillStyle = '#05060a';
  actx.fillRect(0, 0, ATLAS_W, ATLAS_H);

  adIds.forEach((id, i) => {
    const col = i % COLS;
    const row = Math.floor(i / COLS);
    drawAdArt(actx, col * cellW, row * cellH, cellW, cellH, id);
  });

  const atlasTex = new THREE.CanvasTexture(atlasCanvas);
  atlasTex.colorSpace = THREE.SRGBColorSpace;
  atlasTex.anisotropy = 8;
  atlasTex.minFilter = THREE.LinearMipmapLinearFilter;
  atlasTex.magFilter = THREE.LinearFilter;

  // Second compact atlas (1024x1024, 2x4) for extra Broadway shows, tickers, and landmark signs
  const adIds2 = [
    'HADESTOWN', 'BOOK_OF_MORMON', 'GATSBY', 'ZIPPER_NEWS',
    'LUXURY_WATCH', 'MORGAN_STANLEY', 'BUBBA_GUMP', 'SPORTS_LIVE',
  ];
  const adIndex2 = {};
  adIds2.forEach((k, i) => { adIndex2[k] = i; });

  const atlasCanvas2 = createCanvas(1024, 1024);
  const actx2 = atlasCanvas2.getContext('2d');
  adIds2.forEach((id, i) => {
    const col = i % 2;
    const row = Math.floor(i / 2);
    drawAdArt(actx2, col * 512, row * 256, 512, 256, id);
  });
  const atlasTex2 = new THREE.CanvasTexture(atlasCanvas2);
  atlasTex2.colorSpace = THREE.SRGBColorSpace;
  atlasTex2.anisotropy = 8;

  // Third mini atlas for theater marquees & Viacom
  const adIds3 = ['MARQUIS_THEATRE', 'PALACE_THEATRE', 'VIACOM_PARAMOUNT', 'ABC_STUDIOS'];
  const adIndex3 = {};
  adIds3.forEach((k, i) => { adIndex3[k] = i; });
  const atlasCanvas3 = createCanvas(1024, 512);
  const actx3 = atlasCanvas3.getContext('2d');
  adIds3.forEach((id, i) => {
    drawAdArt(actx3, (i % 2) * 512, Math.floor(i / 2) * 256, 512, 256, id);
  });
  const atlasTex3 = new THREE.CanvasTexture(atlasCanvas3);
  atlasTex3.colorSpace = THREE.SRGBColorSpace;
  atlasTex3.anisotropy = 8;

  // Shared GPU Shader Uniforms for all static-atlas LED signs (60 FPS zero-CPU animations!)
  const sharedUniforms = {
    uTime: { value: 0 },
    uBoost: { value: 1.12 },
  };

  function makeBatchedLEDMaterial(tex) {
    return new THREE.ShaderMaterial({
      uniforms: {
        uMap: { value: tex },
        uTime: sharedUniforms.uTime,
        uBoost: sharedUniforms.uBoost,
      },
      vertexShader: /* glsl */ `
        attribute vec4 aBounds;
        attribute vec3 aParams; // (animMode, phase, localBoost)
        varying vec2 vUv;
        varying vec3 vWorldPos;
        varying vec4 vBounds;
        varying vec3 vParams;
        void main() {
          vUv = uv;
          vBounds = aBounds;
          vParams = aParams;
          vec4 wp = modelMatrix * vec4(position, 1.0);
          vWorldPos = wp.xyz;
          gl_Position = projectionMatrix * viewMatrix * wp;
        }
      `,
      fragmentShader: /* glsl */ `
        uniform sampler2D uMap;
        uniform float uTime;
        uniform float uBoost;
        varying vec2 vUv;
        varying vec3 vWorldPos;
        varying vec4 vBounds;
        varying vec3 vParams;

        void main() {
          float animMode = vParams.x;
          float phase = vParams.y;
          float localBoost = vParams.z;
          vec2 localUv = vUv;
          float extraGlow = 1.0;

          if (animMode > 0.5 && animMode < 1.5) {
            localUv.x = fract(localUv.x + uTime * 0.12 + phase);
          } else if (animMode > 1.5 && animMode < 2.5) {
            float wave = sin(localUv.x * 18.0 - uTime * 2.6 + localUv.y * 5.0 + phase);
            localUv.y = clamp(localUv.y + wave * 0.012, 0.01, 0.99);
            extraGlow = 0.92 + 0.24 * (0.5 + 0.5 * wave);
          } else {
            float sweep = sin((localUv.x * 2.2 - localUv.y * 0.9) * 3.14 - uTime * 1.15 + phase);
            extraGlow = 0.94 + 0.14 * pow(max(0.0, sweep), 4.0);
          }

          vec2 atlasUv = vBounds.xy + localUv * vBounds.zw;
          vec3 col = texture2D(uMap, atlasUv).rgb;

          if (animMode > 2.5) {
            float borderX = min(vUv.x, 1.0 - vUv.x);
            float borderY = min(vUv.y, 1.0 - vUv.y);
            float inBorder = step(min(borderX, borderY), 0.055);
            if (inBorder > 0.5) {
              float perim = (vUv.x * 28.0 + vUv.y * 12.0);
              float bulb = pow(0.5 + 0.5 * sin(perim * 6.283 - uTime * 9.0 + phase), 4.0);
              col = mix(col, vec3(1.5, 1.15, 0.45) * (0.45 + 1.1 * bulb), 0.85);
            }
          }

          float camDist = length(cameraPosition - vWorldPos);
          float closeFade = 1.0 - smoothstep(10.0, 42.0, camDist);
          if (closeFade > 0.01) {
            vec2 px = fract(vUv * vec2(140.0, 90.0));
            float dotMask = smoothstep(0.08, 0.26, px.x) * smoothstep(0.08, 0.26, px.y)
                          * smoothstep(0.08, 0.26, 1.0 - px.x) * smoothstep(0.08, 0.26, 1.0 - px.y);
            col *= mix(1.0, 0.72 + 0.34 * dotMask, closeFade);
          }

          float edge = smoothstep(0.0, 0.014, vUv.x) * smoothstep(0.0, 0.014, 1.0 - vUv.x)
                     * smoothstep(0.0, 0.018, vUv.y) * smoothstep(0.0, 0.018, 1.0 - vUv.y);
          col *= mix(0.15, 1.0, edge);

          vec3 finalCol = col * uBoost * localBoost * extraGlow;
          gl_FragColor = vec4(finalCol, 1.0);
        }
      `,
    });
  }

  // Batched geometry buckets: 1 merged backing cabinet mesh + 3 batched LED screen meshes = ONLY 4 DRAW CALLS TOTAL!
  const frameMat = new THREE.MeshStandardMaterial({ color: 0x111318, roughness: 0.65, metalness: 0.75 });
  const cabinetGeos = [];
  const ledBuckets = { 1: [], 2: [], 3: [] };
  const tmpMat4 = new THREE.Matrix4();
  const tmpQuat = new THREE.Quaternion();
  const tmpPos = new THREE.Vector3();
  const tmpScale = new THREE.Vector3(1, 1, 1);
  const yAxis = new THREE.Vector3(0, 1, 0);

  function pushLedGeo(geo, atlas, cols, rows, idx, anim, phase, boost) {
    const g = geo.index ? geo.toNonIndexed() : geo;
    const count = g.attributes.position.count;
    const col = idx % cols;
    const row = Math.floor(idx / cols);
    const u0 = col / cols + 0.002;
    const u1 = (col + 1) / cols - 0.002;
    const v1 = 1.0 - row / rows - 0.002;
    const v0 = 1.0 - (row + 1) / rows + 0.002;
    const bounds = new Float32Array(count * 4);
    const params = new Float32Array(count * 3);
    for (let i = 0; i < count; i++) {
      bounds[i * 4] = u0;
      bounds[i * 4 + 1] = v0;
      bounds[i * 4 + 2] = u1 - u0;
      bounds[i * 4 + 3] = v1 - v0;
      params[i * 3] = anim;
      params[i * 3 + 1] = phase;
      params[i * 3 + 2] = boost;
    }
    g.setAttribute('aBounds', new THREE.BufferAttribute(bounds, 4));
    g.setAttribute('aParams', new THREE.BufferAttribute(params, 3));
    ledBuckets[atlas].push(g);
  }

  function addWallBillboard(opts) {
    const {
      x0, z0, x1, z1, nx, nz,
      y0, y1,
      ad, atlas = 1,
      anim = 0, phase = 0,
      offset = 0.55,
      depth = 0.45,
      boost = 1.0,
    } = opts;

    const dx = x1 - x0;
    const dz = z1 - z0;
    const width = Math.hypot(dx, dz);
    const height = y1 - y0;
    if (width < 0.5 || height < 0.5) return;

    const mx = (x0 + x1) * 0.5 + nx * offset;
    const mz = (z0 + z1) * 0.5 + nz * offset;
    const my = (y0 + y1) * 0.5;
    const yaw = Math.atan2(nx, nz);

    let cols, rows, idx;
    if (atlas === 1) { cols = 4; rows = 6; idx = adIndex[ad] ?? 0; }
    else if (atlas === 2) { cols = 2; rows = 4; idx = adIndex2[ad] ?? 0; }
    else { cols = 2; rows = 2; idx = adIndex3[ad] ?? 0; }

    tmpQuat.setFromAxisAngle(yAxis, yaw);

    // Structural cabinet backing -> queued into merged single draw call
    const cabGeo = new THREE.BoxGeometry(width + 0.35, height + 0.35, depth).toNonIndexed();
    tmpPos.set(mx - nx * (depth * 0.52), my, mz - nz * (depth * 0.52));
    tmpMat4.compose(tmpPos, tmpQuat, tmpScale);
    cabGeo.applyMatrix4(tmpMat4);
    cabinetGeos.push(cabGeo);

    // Luminous LED face -> queued into batched atlas mesh
    const planeGeo = new THREE.PlaneGeometry(width, height).toNonIndexed();
    tmpPos.set(mx, my, mz);
    tmpMat4.compose(tmpPos, tmpQuat, tmpScale);
    planeGeo.applyMatrix4(tmpMat4);
    pushLedGeo(planeGeo, atlas, cols, rows, idx, anim, phase, boost);
  }

  function addCurvedBillboard(opts) {
    const {
      cx, cz, radius, y0, y1,
      thetaStart, thetaLength,
      ad, atlas = 1, anim = 0, phase = 0, boost = 1.0, segs = 24,
    } = opts;
    const height = y1 - y0;
    let cols, rows, idx;
    if (atlas === 1) { cols = 4; rows = 6; idx = adIndex[ad] ?? 0; }
    else if (atlas === 2) { cols = 2; rows = 4; idx = adIndex2[ad] ?? 0; }
    else { cols = 2; rows = 2; idx = adIndex3[ad] ?? 0; }

    const geo = new THREE.CylinderGeometry(radius, radius, height, segs, 1, true, thetaStart, thetaLength).toNonIndexed();
    geo.translate(cx, (y0 + y1) * 0.5, cz);
    pushLedGeo(geo, atlas, cols, rows, idx, anim, phase, boost);

    const backGeo = new THREE.CylinderGeometry(radius - 0.35, radius - 0.35, height + 0.4, segs, 1, false, thetaStart, thetaLength).toNonIndexed();
    backGeo.translate(cx, (y0 + y1) * 0.5, cz);
    cabinetGeos.push(backGeo);
  }

  // =========================================================================
  // LIVE DYNAMIC CANVAS SCREEN FOR ONE TIMES SQUARE (NYE Countdown & Live NYC Clock!)
  // =========================================================================
  const dynCanvas = createCanvas(512, 512);
  const dctx = dynCanvas.getContext('2d');
  const dynTex = new THREE.CanvasTexture(dynCanvas);
  dynTex.colorSpace = THREE.SRGBColorSpace;
  const dynMat = new THREE.MeshBasicMaterial({ map: dynTex });
  // One Times Square main central hero north screen (faces directly north down the entire Bowtie!)
  // Exact OSM north edge of One Times Square: (+18.31,+156.38) -> (+24.98,+156.44), widened slightly on its real steel armature!
  const oneTSHeroW = 13.8, oneTSHeroH = 19.0;
  const oneTSHeroMesh = new THREE.Mesh(new THREE.PlaneGeometry(oneTSHeroW, oneTSHeroH), dynMat);
  oneTSHeroMesh.position.set(21.65, 55.5, 155.45);
  oneTSHeroMesh.rotation.y = Math.PI; // Faces -Z (North, straight up Times Square!)
  group.add(oneTSHeroMesh);
  const oneTSHeroCab = new THREE.Mesh(new THREE.BoxGeometry(oneTSHeroW + 0.5, oneTSHeroH + 0.5, 0.8), frameMat);
  oneTSHeroCab.position.set(21.65, 55.5, 155.92);
  group.add(oneTSHeroCab);

  // =========================================================================
  // 1. ONE TIMES SQUARE (42nd–43rd St Island, facing North straight up the Bowtie!)
  // =========================================================================
  // North face stacked iconic screens (from top to street level, famous NYE Ball Drop tower!)
  addWallBillboard({ x0: 27.6, z0: 155.8, x1: 15.7, z1: 155.8, nx: 0, nz: -1, y0: 84, y1: 108, ad: 'ONE_TS_TOP', anim: 0, phase: 0.2, offset: 0.4, boost: 1.05 });
  addWallBillboard({ x0: 28.4, z0: 155.8, x1: 14.9, z1: 155.8, nx: 0, nz: -1, y0: 66.5, y1: 82.5, ad: 'ONE_TS_TECH', anim: 2, phase: 1.1, offset: 0.4, boost: 1.02 });
  // (y = 46..65 is our Live Dynamic Clock / NYE Countdown screen above!)
  addWallBillboard({ x0: 28.4, z0: 155.8, x1: 14.9, z1: 155.8, nx: 0, nz: -1, y0: 28, y1: 44.5, ad: 'ONE_TS_RED', anim: 0, phase: 2.3, offset: 0.4, boost: 1.02 });
  addWallBillboard({ x0: 28.0, z0: 155.8, x1: 15.3, z1: 155.8, nx: 0, nz: -1, y0: 13.5, y1: 26.8, ad: 'I_LOVE_NY', anim: 0, phase: 0.7, offset: 0.4, boost: 0.74 });
  // Famous One Times Square News Zipper ribbon wrapping north, west, and east base!
  addWallBillboard({ x0: 26.8, z0: 155.9, x1: 16.5, z1: 155.9, nx: 0, nz: -1, y0: 8.6, y1: 12.2, ad: 'ZIPPER_NEWS', atlas: 2, anim: 1, phase: 0.0, offset: 0.45, boost: 1.08 });
  addWallBillboard({ x0: 17.5, z0: 196.0, x1: 18.2, z1: 156.5, nx: -1, nz: 0, y0: 8.6, y1: 12.2, ad: 'ZIPPER_NEWS', atlas: 2, anim: 1, phase: 0.3, offset: 0.65, boost: 1.05 });
  // One Times Square West side (facing 7th Ave) & East side (facing Broadway) giant vertical screens
  addWallBillboard({ x0: 17.5, z0: 193.0, x1: 18.2, z1: 159.0, nx: -1, nz: 0, y0: 18, y1: 52, ad: 'SONY_MUSIC', anim: 0, phase: 1.7, offset: 0.65, boost: 1.0 });
  addWallBillboard({ x0: 17.5, z0: 190.0, x1: 18.2, z1: 161.0, nx: -1, nz: 0, y0: 55, y1: 86, ad: 'SPORTS_LIVE', atlas: 2, anim: 0, phase: 2.9, offset: 0.65, boost: 0.98 });
  addWallBillboard({ x0: 25.3, z0: 158.0, x1: 35.4, z1: 195.0, nx: 0.97, nz: -0.25, y0: 18, y1: 54, ad: 'MOULIN_ROUGE', anim: 0, phase: 0.5, offset: 0.65, boost: 1.02 });
  addWallBillboard({ x0: 26.0, z0: 161.0, x1: 34.8, z1: 192.0, nx: 0.97, nz: -0.25, y0: 57, y1: 88, ad: 'LUXURY_WATCH', atlas: 2, anim: 0, phase: 1.4, offset: 0.65, boost: 0.98 });

  // =========================================================================
  // 2. TWO TIMES SQUARE (47th–48th St North Apex behind TKTS — facing South down Duffy Square!)
  // =========================================================================
  // Exact OSM south prow: (-14.55,-199.20) -> (-26.11,-199.24), out = (0, +1)
  // Iconic 3D Kinetic Coca-Cola Robotic Wave Billboard crowning the south wall!
  addWallBillboard({ x0: -28.0, z0: -198.7, x1: -12.6, z1: -198.7, nx: 0, nz: 1, y0: 28.0, y1: 45.5, ad: 'COCA_COLA_3D', anim: 2, phase: 0.0, offset: 0.6, boost: 0.96 });
  // Stacked classic Two Times Square spectaculars above & below Coca-Cola
  addWallBillboard({ x0: -26.5, z0: -206.0, x1: -13.5, z1: -206.0, nx: 0, nz: 1, y0: 50.0, y1: 72.0, ad: 'PRUDENTIAL', anim: 0, phase: 1.2, offset: 0.6, boost: 1.0 });
  addWallBillboard({ x0: -27.2, z0: -198.8, x1: -13.4, z1: -198.8, nx: 0, nz: 1, y0: 16.5, y1: 27.0, ad: 'ONE_TS_TECH', anim: 0, phase: 2.1, offset: 0.55, boost: 0.98 });
  addWallBillboard({ x0: -26.5, z0: -198.8, x1: -14.2, z1: -198.8, nx: 0, nz: 1, y0: 6.2, y1: 15.5, ad: 'I_LOVE_NY', anim: 0, phase: 0.4, offset: 0.55, boost: 0.72 });
  // East flank of Two Times Square facing 7th Ave
  addWallBillboard({ x0: -11.0, z0: -214.0, x1: -13.5, z1: -200.0, nx: 1, nz: 0, y0: 14, y1: 42, ad: 'WICKED', anim: 0, phase: 1.9, offset: 0.6, boost: 1.0 });

  // =========================================================================
  // 3. NEW YORK MARRIOTT MARQUIS (1535 Broadway, 45th–46th West Side)
  // =========================================================================
  // Exact OSM Broadway facade cleared 1.2m past the curved atrium podium (maxX=-22.82 at z=-70) — ZERO clipping!
  addWallBillboard({ x0: -18.5, z0: -42.5, x1: -27.5, z1: -99.5, nx: 0.987, nz: -0.156, y0: 9.5, y1: 34.5, ad: 'MARRIOTT_MEGA', anim: 2, phase: 0.5, offset: 0.85, boost: 1.02 });
  // Upper podium theatre signage & Marquis Theatre Broadway marquee!
  addWallBillboard({ x0: -19.5, z0: -48.0, x1: -26.5, z1: -94.0, nx: 0.987, nz: -0.156, y0: 36.0, y1: 46.0, ad: 'MARQUIS_THEATRE', atlas: 3, anim: 3, phase: 0.8, offset: 0.85, boost: 0.95 });
  // South 45th St corner wrap
  addWallBillboard({ x0: -48.0, z0: -40.2, x1: -22.0, z1: -41.5, nx: 0, nz: 1, y0: 10.0, y1: 28.0, ad: 'HAMILTON', anim: 0, phase: 2.2, offset: 1.1, boost: 0.96 });

  // =========================================================================
  // 4. 1540 BROADWAY (Bertelsmann Building, 45th–46th East Side — "The Great Wall" & Disney Store!)
  // =========================================================================
  // Exact OSM West facade: (+17.28,-94.23) -> (+18.05,-39.63), length 54.6m, out=(-1.0, +0.01)
  addWallBillboard({ x0: 17.3, z0: -93.5, x1: 18.0, z1: -40.5, nx: -1.0, nz: 0.01, y0: 14.5, y1: 38.0, ad: 'GREAT_WALL_1540', anim: 2, phase: 1.3, offset: 0.95, boost: 1.02 });
  // Iconic Disney Store flagship sign on ground/2nd floor facing the Broadway plaza!
  addWallBillboard({ x0: 17.4, z0: -91.0, x1: 17.9, z1: -64.0, nx: -1.0, nz: 0.01, y0: 5.8, y1: 13.6, ad: 'DISNEY_STORE', anim: 0, phase: 0.1, offset: 0.85, boost: 1.0 });
  addWallBillboard({ x0: 17.6, z0: -62.5, x1: 18.0, z1: -41.5, nx: -1.0, nz: 0.01, y0: 5.8, y1: 13.6, ad: 'GATSBY', atlas: 2, anim: 3, phase: 1.5, offset: 0.85, boost: 0.96 });
  // Tall vertical glowing tower blade higher up on 1540 Broadway
  addWallBillboard({ x0: 17.5, z0: -84.0, x1: 17.8, z1: -50.0, nx: -1.0, nz: 0.01, y0: 40.0, y1: 62.0, ad: 'SPORTS_LIVE', atlas: 2, anim: 0, phase: 2.7, offset: 0.9, boost: 0.98 });

  // =========================================================================
  // 5. 4 TIMES SQUARE — ICONIC 7-STORY CYLINDRICAL NASDAQ MARKETSITE TOWER!
  // =========================================================================
  // Exact OSM NW curved corner at 43rd & Broadway: center (+54.8, +143.2), radius 8.2m, facing NW straight up Times Square!
  addCurvedBillboard({
    cx: 55.2, cz: 143.6, radius: 8.2,
    y0: 7.5, y1: 42.5,
    thetaStart: Math.PI * 0.92, thetaLength: Math.PI * 0.68,
    ad: 'NASDAQ', anim: 0, phase: 0.0, boost: 1.08, segs: 28,
  });
  // Live scrolling Nasdaq stock ribbon right below the main cylinder
  addCurvedBillboard({
    cx: 55.2, cz: 143.6, radius: 8.35,
    y0: 4.8, y1: 7.4,
    thetaStart: Math.PI * 0.92, thetaLength: Math.PI * 0.68,
    ad: 'ABC_STUDIOS', anim: 1, phase: 0.4, boost: 1.04, segs: 28,
  });
  // Adjacent west Broadway wall of 4 Times Square
  addWallBillboard({ x0: 49.0, z0: 149.0, x1: 59.0, z1: 186.0, nx: -0.96, nz: 0.26, y0: 10.0, y1: 36.0, ad: 'LUXURY_WATCH', atlas: 2, anim: 0, phase: 1.1, offset: 0.85, boost: 0.98 });

  // =========================================================================
  // 6. 3 TIMES SQUARE — THOMSON REUTERS TOWER (42nd–43rd West Side of 7th Ave!)
  // =========================================================================
  // Exact OSM East facade facing 7th Ave: (-12.4, +140.7) -> (-13.6, +174.7), out=(+1, 0)
  addWallBillboard({ x0: -12.4, z0: 140.7, x1: -13.6, z1: 175.0, nx: 1, nz: 0.02, y0: 12.0, y1: 58.0, ad: 'REUTERS', anim: 0, phase: 0.6, offset: 0.9, boost: 1.08 });
  addWallBillboard({ x0: -12.4, z0: 141.0, x1: -13.4, z1: 173.0, nx: 1, nz: 0.02, y0: 60.0, y1: 82.0, ad: 'ONE_TS_TECH', anim: 0, phase: 1.8, offset: 0.9, boost: 0.98 });
  // North face looking up 7th Ave from 43rd St corner
  addWallBillboard({ x0: -15.5, z0: 137.6, x1: -44.0, z1: 137.8, nx: 0, nz: -1, y0: 12.0, y1: 42.0, ad: 'ALADDIN', anim: 3, phase: 0.9, offset: 0.9, boost: 1.0 });

  // =========================================================================
  // 7. 1515 BROADWAY (ONE ASTOR PLAZA / MINSKOFF THEATRE — THE LION KING! 44th–45th West)
  // =========================================================================
  // Exact OSM East facade: (-13.22,-12.23) -> (-12.89,+35.28), length 47.5m, out=(+1, -0.01)
  addWallBillboard({ x0: -13.2, z0: -11.5, x1: -12.9, z1: 34.5, nx: 1.0, nz: -0.01, y0: 11.5, y1: 31.0, ad: 'LION_KING', anim: 3, phase: 0.3, offset: 1.15, boost: 1.04 });
  addWallBillboard({ x0: -13.2, z0: -10.0, x1: -12.9, z1: 32.0, nx: 1.0, nz: -0.01, y0: 32.5, y1: 48.0, ad: 'VIACOM_PARAMOUNT', atlas: 3, anim: 0, phase: 1.4, offset: 1.1, boost: 1.0 });
  // 45th St North corner face (cleared cleanly past One Astor corner piers!)
  addWallBillboard({ x0: -23.5, z0: -22.2, x1: -52.5, z1: -22.2, nx: 0, nz: -1, y0: 11.0, y1: 27.0, ad: 'WICKED', anim: 0, phase: 2.0, offset: 1.85, boost: 0.98 });

  // =========================================================================
  // 8. 1501 BROADWAY (THE PARAMOUNT BUILDING — HARD ROCK CAFE! 43rd–44th West)
  // =========================================================================
  // Exact OSM East facade: (-12.69,+57.66) -> (-12.51,+118.84), length 61.2m, out=(+1, 0)
  addWallBillboard({ x0: -12.7, z0: 59.0, x1: -12.6, z1: 86.0, nx: 1, nz: 0, y0: 11.0, y1: 28.0, ad: 'MOULIN_ROUGE', anim: 3, phase: 0.4, offset: 0.95, boost: 1.0 });
  addWallBillboard({ x0: -12.6, z0: 88.0, x1: -12.5, z1: 117.0, nx: 1, nz: 0, y0: 11.0, y1: 27.0, ad: 'HARD_ROCK', anim: 0, phase: 1.7, offset: 0.95, boost: 1.02 });
  addWallBillboard({ x0: -12.6, z0: 62.0, x1: -12.5, z1: 114.0, nx: 1, nz: 0, y0: 29.5, y1: 41.0, ad: 'CHICAGO', anim: 0, phase: 2.5, offset: 0.9, boost: 0.95 });

  // =========================================================================
  // 9. 1500 BROADWAY (TIMES SQUARE STUDIOS / ABC GOOD MORNING AMERICA! 43rd–44th East)
  // =========================================================================
  // Exact OSM West diagonal Broadway facade: (+31.23,+59.31) -> (+44.67,+119.40), out=(-0.98,+0.22)
  addWallBillboard({ x0: 31.3, z0: 59.5, x1: 44.5, z1: 118.8, nx: -0.976, nz: 0.218, y0: 9.2, y1: 14.5, ad: 'ABC_STUDIOS', anim: 1, phase: 0.0, offset: 0.95, boost: 1.05 });
  addWallBillboard({ x0: 31.5, z0: 60.5, x1: 38.0, z1: 90.0, nx: -0.976, nz: 0.218, y0: 16.0, y1: 38.0, ad: 'BUBBA_GUMP', atlas: 2, anim: 0, phase: 1.1, offset: 0.95, boost: 0.98 });
  addWallBillboard({ x0: 38.4, z0: 91.5, x1: 44.2, z1: 117.5, nx: -0.976, nz: 0.218, y0: 16.0, y1: 39.0, ad: 'BOOK_OF_MORMON', atlas: 2, anim: 3, phase: 2.2, offset: 0.95, boost: 0.92 });
  addWallBillboard({ x0: 32.5, z0: 65.0, x1: 43.2, z1: 112.0, nx: -0.976, nz: 0.218, y0: 41.0, y1: 60.0, ad: 'SONY_MUSIC', anim: 0, phase: 0.6, offset: 0.95, boost: 0.98 });

  // =========================================================================
  // 10. 1530 BROADWAY (BOW TIE BUILDING / MCDONALD'S FLAGSHIP! 44th–45th East)
  // =========================================================================
  addWallBillboard({ x0: 21.0, z0: -21.5, x1: 25.0, z1: 2.0, nx: -0.985, nz: 0.17, y0: 9.5, y1: 26.5, ad: 'MCDONALDS', anim: 0, phase: 0.9, offset: 0.95, boost: 1.02 });
  addWallBillboard({ x0: 25.3, z0: 3.5, x1: 29.2, z1: 26.0, nx: -0.985, nz: 0.17, y0: 9.5, y1: 26.5, ad: 'HAMILTON', anim: 3, phase: 1.6, offset: 0.95, boost: 0.98 });
  addWallBillboard({ x0: 21.5, z0: -19.0, x1: 28.8, z1: 23.0, nx: -0.985, nz: 0.17, y0: 27.5, y1: 36.0, ad: 'ZIPPER_NEWS', atlas: 2, anim: 1, phase: 0.5, offset: 0.95, boost: 1.02 });

  // =========================================================================
  // 11. TSX BROADWAY (1568 Broadway, 46th–47th East — Curved Stage & Palace Theatre!)
  // =========================================================================
  addWallBillboard({ x0: 16.4, z0: -180.0, x1: 17.6, z1: -151.0, nx: -0.995, nz: 0.05, y0: 12.0, y1: 42.0, ad: 'TSX_STAGE', anim: 2, phase: 0.2, offset: 1.0, boost: 1.02 });
  addWallBillboard({ x0: 17.0, z0: -178.0, x1: 17.6, z1: -153.0, nx: -0.995, nz: 0.05, y0: 5.6, y1: 11.2, ad: 'PALACE_THEATRE', atlas: 3, anim: 3, phase: 0.7, offset: 1.05, boost: 0.92 });
  // 1560 Broadway (just south of TSX, 46th–47th)
  addWallBillboard({ x0: 17.1, z0: -150.0, x1: 17.3, z1: -120.5, nx: -1.0, nz: 0.01, y0: 9.0, y1: 32.0, ad: 'WICKED', anim: 0, phase: 1.8, offset: 0.95, boost: 1.02 });
  addWallBillboard({ x0: 17.1, z0: -148.0, x1: 17.3, z1: -122.0, nx: -1.0, nz: 0.01, y0: 33.5, y1: 52.0, ad: 'HADESTOWN', atlas: 2, anim: 0, phase: 2.4, offset: 0.95, boost: 0.98 });

  // =========================================================================
  // 12. 20 TIMES SQUARE (701 7th Ave, NE corner of 47th & 7th — Hershey's & EDITION Wrap!)
  // =========================================================================
  addWallBillboard({ x0: 17.9, z0: -229.0, x1: 18.0, z1: -199.8, nx: -1, nz: 0, y0: 9.0, y1: 35.0, ad: 'HERSHEYS_20TS', anim: 0, phase: 0.3, offset: 1.0, boost: 0.96 });
  addWallBillboard({ x0: 18.2, z0: -199.3, x1: 56.0, z1: -199.3, nx: 0, nz: 1, y0: 9.0, y1: 35.0, ad: 'HERSHEYS_20TS', anim: 2, phase: 0.3, offset: 1.0, boost: 0.98 });
  addWallBillboard({ x0: 18.5, z0: -199.3, x1: 52.0, z1: -199.3, nx: 0, nz: 1, y0: 36.5, y1: 54.0, ad: 'ONE_TS_RED', anim: 0, phase: 1.5, offset: 0.95, boost: 0.98 });

  // =========================================================================
  // 13. WEST SIDE OF DUFFY SQUARE (W Times Square 1567 Bway, 1555–1565 Bway, Morgan Stanley, M&M's World!)
  // =========================================================================
  // 1555–1565 Broadway diagonal retail/billboard row facing Duffy Square & TKTS (cleared cleanly past X=-37.27 turret!)
  addWallBillboard({ x0: -35.2, z0: -120.0, x1: -44.6, z1: -162.5, nx: 0.976, nz: -0.216, y0: 7.5, y1: 21.0, ad: 'CHICAGO', anim: 3, phase: 1.2, offset: 0.85, boost: 0.94 });
  addWallBillboard({ x0: -49.2, z0: -166.5, x1: -52.8, z1: -180.0, nx: 0.97, nz: -0.24, y0: 12.0, y1: 42.0, ad: 'SONY_MUSIC', anim: 0, phase: 0.5, offset: 1.8, boost: 1.0 });
  // 1585 Broadway (Morgan Stanley) facing South & East into 47th & Broadway
  addWallBillboard({ x0: -60.0, z0: -206.0, x1: -68.5, z1: -251.0, nx: 0.98, nz: -0.22, y0: 12.0, y1: 25.0, ad: 'MORGAN_STANLEY', atlas: 2, anim: 1, phase: 0.2, offset: 1.0, boost: 1.0 });
  // 1600 Broadway (M&M's World at 48th St — clearly visible looking north past Two Times Square!)
  addWallBillboard({ x0: -44.5, z0: -280.2, x1: -13.5, z1: -280.2, nx: 0, nz: 1, y0: 8.0, y1: 26.0, ad: 'MMS_WORLD', anim: 0, phase: 0.0, offset: 1.0, boost: 0.96 });

  // =========================================================================
  // 14. SOUTH OF 42ND STREET (7 Times Square & 5 Times Square framing the southern horizon!)
  // =========================================================================
  addWallBillboard({ x0: 44.5, z0: 230.8, x1: 19.2, z1: 230.9, nx: 0, nz: -1, y0: 14.0, y1: 44.0, ad: 'SPORTS_LIVE', atlas: 2, anim: 0, phase: 1.1, offset: 0.95, boost: 1.0 });
  addWallBillboard({ x0: -14.2, z0: 229.1, x1: -48.0, z1: 229.4, nx: 0, nz: -1, y0: 14.0, y1: 42.0, ad: 'ALADDIN', anim: 0, phase: 2.3, offset: 0.95, boost: 0.98 });
  // New Amsterdam Theatre (214 W 42nd St) classic ALADDIN marquee!
  addWallBillboard({ x0: -52.0, z0: 227.5, x1: -84.0, z1: 227.5, nx: 0, nz: -1, y0: 6.5, y1: 15.5, ad: 'ALADDIN', anim: 3, phase: 0.4, offset: 0.95, boost: 1.02 });

  // Flush all queued static billboard cabinets & LED faces into just 4 batched draw calls!
  function mergeNonIndexed(list, withLedAttrs = false) {
    let total = 0;
    for (const g of list) total += g.attributes.position.count;
    const pos = new Float32Array(total * 3);
    const nrm = new Float32Array(total * 3);
    const uv = new Float32Array(total * 2);
    const bounds = withLedAttrs ? new Float32Array(total * 4) : null;
    const params = withLedAttrs ? new Float32Array(total * 3) : null;
    let off = 0;
    for (const g of list) {
      const c = g.attributes.position.count;
      pos.set(g.attributes.position.array, off * 3);
      if (g.attributes.normal) nrm.set(g.attributes.normal.array, off * 3);
      if (g.attributes.uv) uv.set(g.attributes.uv.array, off * 2);
      if (withLedAttrs) {
        bounds.set(g.attributes.aBounds.array, off * 4);
        params.set(g.attributes.aParams.array, off * 3);
      }
      off += c;
      g.dispose();
    }
    const out = new THREE.BufferGeometry();
    out.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    out.setAttribute('normal', new THREE.BufferAttribute(nrm, 3));
    out.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    if (withLedAttrs) {
      out.setAttribute('aBounds', new THREE.BufferAttribute(bounds, 4));
      out.setAttribute('aParams', new THREE.BufferAttribute(params, 3));
    }
    out.computeBoundingSphere();
    return out;
  }

  if (cabinetGeos.length > 0) {
    group.add(new THREE.Mesh(mergeNonIndexed(cabinetGeos, false), frameMat));
  }
  const atlasList = [
    [1, atlasTex],
    [2, atlasTex2],
    [3, atlasTex3],
  ];
  for (const [aid, tex] of atlasList) {
    if (ledBuckets[aid].length > 0) {
      group.add(new THREE.Mesh(mergeNonIndexed(ledBuckets[aid], true), makeBatchedLEDMaterial(tex)));
    }
  }

  scene.add(group);

  // Dynamic One Times Square main hero screen updater (throttled ~10 Hz so zero perf hit!)
  let lastDynUpdate = -1;
  let ballDropCountdown = -1; // -1 = normal live NYC mode; 0..10 = countdown; -2 = HAPPY NEW YEAR celebration!
  let celebrateTimer = 0;

  function redrawOneTSHero(t) {
    const w = 512, h = 512;
    const g = dctx.createLinearGradient(0, 0, w, h);
    if (ballDropCountdown >= 0) {
      g.addColorStop(0, '#1a002b');
      g.addColorStop(0.5, '#660048');
      g.addColorStop(1, '#120024');
    } else if (celebrateTimer > 0) {
      g.addColorStop(0, '#ffd000');
      g.addColorStop(0.5, '#ff1860');
      g.addColorStop(1, '#0099ff');
    } else {
      g.addColorStop(0, '#071232');
      g.addColorStop(0.5, '#1c0c48');
      g.addColorStop(1, '#3d0838');
    }
    dctx.fillStyle = g;
    dctx.fillRect(0, 0, w, h);

    // Animated starlight / radiant rays
    dctx.save();
    dctx.translate(w * 0.5, h * 0.48);
    dctx.rotate(t * 0.35);
    dctx.strokeStyle = 'rgba(255, 225, 110, 0.25)';
    dctx.lineWidth = 6;
    for (let i = 0; i < 16; i++) {
      const a = (i / 16) * Math.PI * 2;
      dctx.beginPath();
      dctx.moveTo(0, 0);
      dctx.lineTo(Math.cos(a) * 340, Math.sin(a) * 340);
      dctx.stroke();
    }
    dctx.restore();

    dctx.textAlign = 'center';
    dctx.textBaseline = 'middle';

    if (ballDropCountdown >= 0) {
      const sec = Math.ceil(ballDropCountdown);
      dctx.font = '900 42px "Helvetica Neue", Arial, sans-serif';
      dctx.fillStyle = '#88f0ff';
      dctx.fillText('TIMES SQUARE BALL DROP', w * 0.5, 92);

      dctx.font = '900 220px "Helvetica Neue", Arial, sans-serif';
      dctx.fillStyle = '#ffe552';
      dctx.strokeStyle = '#ff0066';
      dctx.lineWidth = 10;
      dctx.strokeText(String(sec), w * 0.5, 280);
      dctx.fillText(String(sec), w * 0.5, 280);

      dctx.font = '800 32px "Helvetica Neue", Arial, sans-serif';
      dctx.fillStyle = '#ffffff';
      dctx.fillText('NEW YORK CITY', w * 0.5, 435);
    } else if (celebrateTimer > 0) {
      dctx.font = '900 66px "Helvetica Neue", Arial, sans-serif';
      dctx.fillStyle = '#ffffff';
      dctx.fillText('HAPPY', w * 0.5, 130);
      dctx.fillText('NEW YEAR!', w * 0.5, 220);
      dctx.font = '900 135px "Helvetica Neue", Arial, sans-serif';
      dctx.fillStyle = '#fff066';
      dctx.fillText('2027', w * 0.5, 365);
    } else {
      // Live NYC Real-Time Clock & Times Square Welcome!
      const now = new Date();
      const hh = String(now.getHours()).padStart(2, '0');
      const mm = String(now.getMinutes()).padStart(2, '0');
      const ss = String(now.getSeconds()).padStart(2, '0');

      dctx.font = '800 34px "Helvetica Neue", Arial, sans-serif';
      dctx.fillStyle = '#ff55aa';
      dctx.fillText('WELCOME TO', w * 0.5, 86);

      dctx.font = '900 64px "Helvetica Neue", Arial, sans-serif';
      dctx.fillStyle = '#ffffff';
      dctx.fillText('TIMES SQUARE', w * 0.5, 165);

      dctx.font = '900 92px Menlo, "Courier New", monospace';
      dctx.fillStyle = '#ffd84d';
      dctx.fillText(`${hh}:${mm}:${ss}`, w * 0.5, 290);

      dctx.fillStyle = '#00d8ff';
      dctx.fillRect(46, 368, w - 92, 6);

      dctx.font = '800 30px "Helvetica Neue", Arial, sans-serif';
      dctx.fillStyle = '#99f2ff';
      dctx.fillText('MANHATTAN • NEW YORK', w * 0.5, 424);
    }

    dynTex.needsUpdate = true;
  }

  redrawOneTSHero(0);

  return {
    group,
    setBoost(v) {
      sharedUniforms.uBoost.value = v;
    },
    setBallDropState(countdownSec, celebrateSec) {
      ballDropCountdown = countdownSec;
      celebrateTimer = celebrateSec;
    },
    update(t) {
      sharedUniforms.uTime.value = t;
      if (t - lastDynUpdate > 0.12) {
        lastDynUpdate = t;
        redrawOneTSHero(t);
      }
    },
  };
}

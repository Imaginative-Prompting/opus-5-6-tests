import { LANDMARK_PRESETS } from '../player/controller.js';

export function createHUD(callbacks) {
  const root = document.createElement('div');
  root.id = 'ts-hud';
  root.innerHTML = `
    <div class="hud-top-left">
      <div class="nyc-street-sign" id="hud-corner">7 AV &amp; W 46 ST • DUFFY SQUARE</div>
      <div class="hud-subrow">
        <span class="hud-pill" id="hud-weather">Post-Rain Twilight</span>
        <span class="hud-pill" id="hud-mode">ON FOOT</span>
      </div>
    </div>

    <div class="hud-top-right">
      <div class="hud-bar" id="hud-presets"></div>
      <div class="hud-bar hud-actions">
        <button class="hud-btn" data-act="time" title="Cycle Time of Day (T)">[T] Time</button>
        <button class="hud-btn" data-act="rain" title="Toggle Rain (R)">[R] Rain</button>
        <button class="hud-btn hud-btn-gold" data-act="ball" title="Trigger NYE Ball Drop (N)">[N] Ball Drop</button>
        <button class="hud-btn" data-act="cab" title="Hop into NYC Yellow Cab (G)">[G] Drive Cab</button>
        <button class="hud-btn" data-act="mute" id="btn-mute" title="Toggle NYC Sound (M)">[M] Sound</button>
        <button class="hud-btn" data-act="help" title="Show/Hide Full Controls (?)">[?] Controls</button>
      </div>
    </div>

    <div class="hud-prompt hidden" id="hud-prompt"></div>

    <div class="hud-taxi-bar hidden" id="hud-taxi">
      <div class="taxi-badge">NYC TAXI • 4Y82</div>
      <div class="taxi-stat"><span class="taxi-val" id="taxi-mph">0</span><span class="taxi-unit">MPH</span></div>
      <div class="taxi-divider"></div>
      <div class="taxi-stat"><span class="taxi-unit">FARE</span><span class="taxi-fare" id="taxi-fare">$3.00</span></div>
      <div class="taxi-divider"></div>
      <div class="taxi-hints">[C] View • [H] Horn • [Space] Brake • [E] Exit Cab</div>
    </div>

    <div class="hud-controls-strip" id="hud-strip">
      <span><b>WASD</b> Move / Drive</span>
      <span><b>Mouse Drag / Dbl-Click</b> Look</span>
      <span><b>Shift</b> Sprint</span>
      <span><b>Space</b> Jump / Brake</span>
      <span><b>E</b> Enter/Exit Cab</span>
      <span><b>1–6</b> Corners</span>
      <span><b>T</b> Time</span>
      <span><b>R</b> Rain</span>
      <span><b>N</b> Ball Drop</span>
    </div>

    <div class="hud-help-modal hidden" id="hud-help">
      <div class="help-card">
        <div class="help-title">TIMES SQUARE, NEW YORK — CONTROLS</div>
        <div class="help-grid">
          <div><b>W A S D / Arrows</b></div><div>Walk around Times Square, climb the 27 TKTS Red Steps, or drive your NYC Yellow Cab</div>
          <div><b>Mouse Drag / Double-Click</b></div><div>Look around smoothly (Double-click canvas for pointer-lock free-look; Esc to release)</div>
          <div><b>Shift / Space</b></div><div>Sprint / Jump on foot — Handbrake while driving</div>
          <div><b>E or F</b></div><div>Enter any nearby Yellow Cab (or exit back onto the street)</div>
          <div><b>G</b></div><div>Instantly hail &amp; jump behind the wheel of a Yellow Cab on 7th Ave</div>
          <div><b>C / H (in Cab)</b></div><div>Toggle Chase / Taxi Driver Cockpit view • Honk NYC dual-tone horn</div>
          <div><b>1 – 6</b></div><div>Jump straight to iconic corners (Duffy Sq, 45th &amp; Bway, One TS &amp; Nasdaq, Top of TKTS, 42nd St, Cab)</div>
          <div><b>T / R / N / M</b></div><div>Cycle Time of Day • Toggle Rain • Trigger NYE Ball Drop • Mute/Unmute Sound</div>
        </div>
        <div class="help-tip">Tip: Stand on the subway grate on the pedestrian island between 45th &amp; 46th St to hear Max Neuhaus’s hidden "Times Square" sound installation.</div>
        <button class="hud-btn hud-btn-gold help-close" id="btn-help-close">Resume Exploring</button>
      </div>
    </div>
  `;
  document.body.appendChild(root);

  const presetsEl = root.querySelector('#hud-presets');
  for (const p of LANDMARK_PRESETS) {
    const b = document.createElement('button');
    b.className = 'hud-btn';
    b.textContent = `[${p.id}] ${p.name}`;
    b.addEventListener('click', (e) => {
      e.stopPropagation();
      callbacks.onPreset(p.id);
    });
    presetsEl.appendChild(b);
  }

  const cornerEl = root.querySelector('#hud-corner');
  const weatherEl = root.querySelector('#hud-weather');
  const modeEl = root.querySelector('#hud-mode');
  const promptEl = root.querySelector('#hud-prompt');
  const taxiBar = root.querySelector('#hud-taxi');
  const taxiMph = root.querySelector('#taxi-mph');
  const taxiFare = root.querySelector('#taxi-fare');
  const helpModal = root.querySelector('#hud-help');
  const muteBtn = root.querySelector('#btn-mute');

  root.querySelectorAll('[data-act]').forEach((btn) => {
    btn.addEventListener('click', (e) => {
      e.stopPropagation();
      const act = btn.dataset.act;
      if (act === 'time') callbacks.onCycleTime();
      else if (act === 'rain') callbacks.onToggleRain();
      else if (act === 'ball') callbacks.onBallDrop();
      else if (act === 'cab') callbacks.onSummonCab();
      else if (act === 'mute') callbacks.onToggleMute();
      else if (act === 'help') helpModal.classList.toggle('hidden');
    });
  });

  root.querySelector('#btn-help-close').addEventListener('click', (e) => {
    e.stopPropagation();
    helpModal.classList.add('hidden');
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === '?' || e.code === 'Slash' || e.code === 'F1') {
      helpModal.classList.toggle('hidden');
    } else if (e.code === 'Escape' && !helpModal.classList.contains('hidden')) {
      helpModal.classList.add('hidden');
    }
  });

  return {
    update({ corner, weatherLabel, raining, isDriving, speedMph, fare, nearCabPrompt, muted, ballCountdown }) {
      cornerEl.textContent = corner;
      weatherEl.textContent = raining ? `${weatherLabel} • Rain` : weatherLabel;
      modeEl.textContent = isDriving ? 'NYC YELLOW CAB' : 'ON FOOT';
      modeEl.classList.toggle('pill-taxi', isDriving);
      muteBtn.textContent = muted ? '[M] Muted' : '[M] Sound';

      if (ballCountdown >= 0) {
        promptEl.textContent = `NEW YEAR'S EVE BALL DROP — ${Math.ceil(ballCountdown)}...`;
        promptEl.classList.remove('hidden');
      } else if (nearCabPrompt) {
        promptEl.textContent = nearCabPrompt;
        promptEl.classList.remove('hidden');
      } else {
        promptEl.classList.add('hidden');
      }

      if (isDriving) {
        taxiBar.classList.remove('hidden');
        taxiMph.textContent = String(speedMph);
        taxiFare.textContent = `$${fare}`;
      } else {
        taxiBar.classList.add('hidden');
      }
    },
    setVisible(v) {
      root.style.display = v ? '' : 'none';
    },
  };
}

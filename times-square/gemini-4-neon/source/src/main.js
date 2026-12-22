import * as THREE from 'three';
import { SkyWeatherSystem, WEATHER_MODES } from './engine/skyWeather.js';
import { createPostProcessor } from './engine/postProcess.js';
import { createManhattanMaterials } from './world/facadeTextures.js';
import { buildManhattanCity } from './world/cityBuilder.js';
import { buildGroundAndStreets } from './world/groundBuilder.js';
import { buildTimesSquareBillboards } from './world/billboards.js';
import { buildHeroLandmarks } from './world/heroLandmarks.js';
import { TrafficSignalSystem } from './sim/trafficSignals.js';
import { buildStreetscape } from './world/streetscape.js';
import { TrafficSystem } from './sim/vehicles.js';
import { PedestrianSystem } from './sim/pedestrians.js';
import { PlayerController } from './player/controller.js';
import { NYCAudioSystem } from './player/audio.js';
import { createHUD } from './ui/hud.js';

function init() {
  const container = document.getElementById('app');

  const renderer = new THREE.WebGLRenderer({
    antialias: false, // MSAA handled cleanly inside WebGL2 HalfFloat EffectComposer!
    powerPreference: 'high-performance',
    stencil: false,
  });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
  renderer.setSize(window.innerWidth, window.innerHeight);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.12;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(62, window.innerWidth / window.innerHeight, 0.25, 1150);

  // Core systems
  const skyWeather = new SkyWeatherSystem(scene, renderer);
  const post = createPostProcessor(renderer, scene, camera);

  // World geometry (all 1-to-1 OSM footprints, setbacks, plazas, landmarks & 45+ animated LED screens)
  const manhattanMats = createManhattanMaterials();
  const city = buildManhattanCity(scene, manhattanMats);
  const ground = buildGroundAndStreets(scene);
  const billboards = buildTimesSquareBillboards(scene);
  const heroes = buildHeroLandmarks(scene);

  // Living NYC simulations
  const trafficSignals = new TrafficSignalSystem();
  const streetscape = buildStreetscape(scene, trafficSignals);
  const traffic = new TrafficSystem(scene, trafficSignals);
  const pedestrians = new PedestrianSystem(scene, trafficSignals);

  // Player walk + climb TKTS + Yellow Cab driving + Procedural NYC Audio
  const audio = new NYCAudioSystem();
  traffic.onHonk = (vx, vz) => {
    const d = Math.hypot(vx - player.pos.x, vz - player.pos.z);
    audio.playHorn(false, d);
  };
  const player = new PlayerController(scene, camera, renderer.domElement, traffic, audio);

  function syncWeatherVisuals() {
    const m = skyWeather.currentMode;
    manhattanMats.setWindowEmissive(m.windowEmissive);
    billboards.setBoost(m.billboardBoost);
    post.setBloom(m.bloomStrength, m.bloomThreshold);
  }
  syncWeatherVisuals();

  const hud = createHUD({
    onPreset: (id) => {
      audio.unlock();
      player.jumpToPreset(id);
    },
    onCycleTime: () => {
      audio.unlock();
      skyWeather.cycleTimeOfDay();
      syncWeatherVisuals();
    },
    onToggleRain: () => {
      audio.unlock();
      skyWeather.toggleRain();
      syncWeatherVisuals();
    },
    onBallDrop: () => {
      audio.unlock();
      heroes.triggerBallDrop(player.pos);
    },
    onSummonCab: () => {
      audio.unlock();
      if (!player.isDriving) player.summonAndEnterCab();
    },
    onToggleMute: () => {
      audio.unlock();
      audio.toggleMute();
    },
  });

  // Global hotkeys (1-6 corners, T time, R rain, N NYE Ball Drop, M mute)
  window.addEventListener('keydown', (e) => {
    if (e.repeat) return;
    audio.unlock();
    if (e.code >= 'Digit1' && e.code <= 'Digit6') {
      player.jumpToPreset(parseInt(e.code.slice(5), 10));
    } else if (e.code === 'KeyT') {
      skyWeather.cycleTimeOfDay();
      syncWeatherVisuals();
    } else if (e.code === 'KeyR') {
      skyWeather.toggleRain();
      syncWeatherVisuals();
    } else if (e.code === 'KeyN') {
      heroes.triggerBallDrop(player.pos);
    } else if (e.code === 'KeyM') {
      audio.toggleMute();
    }
  });

  window.addEventListener('resize', () => {
    const w = window.innerWidth;
    const h = window.innerHeight;
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    renderer.setSize(w, h);
    post.resize(w, h);
  });

  // Optional query params for camera presets / weather testing
  const params = new URLSearchParams(window.location.search);
  if (params.has('preset')) {
    player.jumpToPreset(parseInt(params.get('preset'), 10));
  }
  if (params.has('time')) {
    const idx = WEATHER_MODES.findIndex((m) => m.id === params.get('time'));
    if (idx >= 0) {
      skyWeather.applyMode(idx);
      syncWeatherVisuals();
    }
  }
  if (params.get('rain') === '1') {
    skyWeather.toggleRain();
    syncWeatherVisuals();
  }
  if (params.get('ball') === '1') {
    heroes.triggerBallDrop(player.pos);
  }
  if (params.get('hud') === '0') {
    hud.setVisible(false);
  }

  // Capture real 3D scene draw calls & triangles right after RenderPass (before bloom/output quads reset info!)
  let sceneCalls = 0;
  let sceneTriangles = 0;
  const origRender = post.render.bind(post);
  renderer.info.autoReset = false;

  // Expose lightweight runtime inspection & camera API for testing & optimization telemetry
  window.__ts = {
    stats: () => ({
      calls: sceneCalls,
      triangles: sceneTriangles,
      geometries: renderer.info.memory.geometries,
      textures: renderer.info.memory.textures,
      mode: skyWeather.currentMode.id,
      raining: skyWeather.raining,
      isDriving: player.isDriving,
      cabCam: player.cabCameraMode,
      corner: player.getStreetLocationLabel(),
      pos: [Number(player.pos.x.toFixed(2)), Number(player.pos.y.toFixed(2)), Number(player.pos.z.toFixed(2))],
    }),
    jump: (id) => player.jumpToPreset(id),
    setCam: (x, y, z, yaw, pitch) => {
      if (player.isDriving) player.exitCab(false);
      player.pos.set(x, y, z);
      player.yaw = yaw;
      player.pitch = pitch;
      player._applyCamera(1.0);
    },
    setTime: (modeId) => {
      const idx = WEATHER_MODES.findIndex((m) => m.id === modeId);
      if (idx >= 0) { skyWeather.applyMode(idx); syncWeatherVisuals(); }
    },
    setRain: (on) => {
      skyWeather.setRainImmediate(on);
      syncWeatherVisuals();
    },
    setCabCam: (m) => { player.cabCameraMode = m; },
    ballDrop: () => heroes.triggerBallDrop(player.pos),
  };

  let lastTime = performance.now();
  let elapsed = 0;
  let hudAccum = 0;

  function animate(now) {
    requestAnimationFrame(animate);
    const dt = Math.min(0.05, Math.max(0.001, (now - lastTime) * 0.001));
    lastTime = now;
    elapsed += dt;

    trafficSignals.update(dt);
    player.update(dt);

    const activePos = player.isDriving ? player.cabPos : player.pos;
    skyWeather.update(elapsed, dt, camera.position);
    const neonScale = skyWeather.currentMode.id === 'day' ? 0.16 : skyWeather.currentMode.id === 'sunset' ? 0.55 : 1.05;
    ground.update(elapsed, skyWeather.wetness, skyWeather.rainIntensity, neonScale);
    city.update(elapsed);
    billboards.update(elapsed);
    heroes.update(elapsed, dt, billboards);
    streetscape.update(elapsed, dt);
    traffic.update(dt, player.pos, player.cabPos, player.isDriving);
    pedestrians.update(elapsed, dt, player.pos, player.cabPos, player.isDriving);
    audio.update(dt, activePos, player.isDriving, player.cabSpeed, skyWeather.rainIntensity);

    renderer.info.reset();
    origRender();
    sceneCalls = renderer.info.render.calls;
    sceneTriangles = renderer.info.render.triangles;

    // Update DOM HUD cleanly at ~10 Hz (zero layout thrash!)
    hudAccum += dt;
    if (hudAccum >= 0.1) {
      hudAccum = 0;
      const bd = heroes.getBallDropState();
      hud.update({
        corner: player.getStreetLocationLabel(),
        weatherLabel: skyWeather.currentMode.label,
        raining: skyWeather.raining,
        isDriving: player.isDriving,
        speedMph: player.lastSpeedMph,
        fare: player.getFareDollars(),
        nearCabPrompt: player.nearCabPrompt,
        muted: audio.muted,
        ballCountdown: bd.countdown,
      });
    }
  }

  requestAnimationFrame(animate);
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', init);
} else {
  init();
}

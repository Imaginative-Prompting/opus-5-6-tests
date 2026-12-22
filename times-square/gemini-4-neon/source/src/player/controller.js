import * as THREE from 'three';
import { BUILDING_COLLIDERS, STREETS_META } from '../data/timesSquareMap.js';
import { getTktsWalkHeight } from '../world/heroLandmarks.js';
import { buildYellowCabMesh } from '../sim/vehicles.js';

// Extra bespoke landmark obstacles (Recruiting Station, NYPD Substation, Duffy Monument, Cohan Statue)
const EXTRA_BOX_COLLIDERS = [
  [12.1, 17.3, 99.0, 111.5],   // U.S. Armed Forces Recruiting Station
  [14.3, 23.6, 136.4, 151.6],  // NYPD Times Square Substation
  [-17.1, -13.9, -160.3, -157.3], // Father Duffy Monument
  [-12.2, -9.8, -126.0, -123.4],  // George M. Cohan Statue
];

function pointInFlatPoly(x, z, flat) {
  let inside = false;
  const n = flat.length / 2;
  for (let i = 0, j = n - 1; i < n; j = i++) {
    const xi = flat[i * 2], zi = flat[i * 2 + 1];
    const xj = flat[j * 2], zj = flat[j * 2 + 1];
    if (((zi > z) !== (zj > z)) && (x < ((xj - xi) * (z - zi)) / (zj - zi + 1e-9) + xi)) {
      inside = !inside;
    }
  }
  return inside;
}

function closestPointOnSegment(px, pz, ax, az, bx, bz) {
  const dx = bx - ax, dz = bz - az;
  const l2 = dx * dx + dz * dz;
  if (l2 < 1e-6) return [ax, az];
  const t = Math.max(0, Math.min(1, ((px - ax) * dx + (pz - az) * dz) / l2));
  return [ax + t * dx, az + t * dz];
}

function resolveBuildingCollisions(pos, radius) {
  // Clamp to drivable Midtown loop bounds (8th Ave to 6th Ave, 48th St to 41st St)
  pos.x = Math.max(-282, Math.min(286, pos.x));
  pos.z = Math.max(-280, Math.min(306, pos.z));

  let hit = false;
  // 1. OSM building footprint polygon collision with smooth wall sliding!
  for (let i = 0; i < BUILDING_COLLIDERS.length; i++) {
    const c = BUILDING_COLLIDERS[i];
    if (pos.x < c[0] - radius || pos.x > c[1] + radius || pos.z < c[2] - radius || pos.z > c[3] + radius) {
      continue;
    }
    const flat = c[4];
    const n = flat.length / 2;
    const inside = pointInFlatPoly(pos.x, pos.z, flat);

    // Find closest boundary edge point
    let bestD2 = 1e12;
    let bestCx = pos.x, bestCz = pos.z;
    for (let k = 0; k < n; k++) {
      const k2 = (k + 1) % n;
      const [cx, cz] = closestPointOnSegment(pos.x, pos.z, flat[k * 2], flat[k * 2 + 1], flat[k2 * 2], flat[k2 * 2 + 1]);
      const d2 = (pos.x - cx) ** 2 + (pos.z - cz) ** 2;
      if (d2 < bestD2) {
        bestD2 = d2;
        bestCx = cx;
        bestCz = cz;
      }
    }

    if (inside || bestD2 < radius * radius) {
      const d = Math.sqrt(bestD2);
      let nx, nz;
      if (d > 1e-4) {
        nx = (pos.x - bestCx) / d;
        nz = (pos.z - bestCz) / d;
        if (inside) { nx = -nx; nz = -nz; }
      } else {
        nx = 0; nz = 1;
      }
      pos.x = bestCx + nx * (radius + 0.04);
      pos.z = bestCz + nz * (radius + 0.04);
      hit = true;
    }
  }

  // 2. Bespoke plaza structure AABB colliders
  for (const [x0, x1, z0, z1] of EXTRA_BOX_COLLIDERS) {
    const cx = Math.max(x0, Math.min(x1, pos.x));
    const cz = Math.max(z0, Math.min(z1, pos.z));
    const dx = pos.x - cx;
    const dz = pos.z - cz;
    const d2 = dx * dx + dz * dz;
    if (d2 < radius * radius) {
      if (d2 < 1e-6) {
        // Inside box: push to nearest face
        const dl = Math.abs(pos.x - x0), dr = Math.abs(x1 - pos.x);
        const dt = Math.abs(pos.z - z0), db = Math.abs(z1 - pos.z);
        const m = Math.min(dl, dr, dt, db);
        if (m === dl) pos.x = x0 - radius;
        else if (m === dr) pos.x = x1 + radius;
        else if (m === dt) pos.z = z0 - radius;
        else pos.z = z1 + radius;
      } else {
        const d = Math.sqrt(d2);
        pos.x = cx + (dx / d) * radius;
        pos.z = cz + (dz / d) * radius;
      }
      hit = true;
    }
  }
  return hit;
}

export const LANDMARK_PRESETS = [
  {
    id: 1,
    name: 'Duffy Square & TKTS',
    pos: [-13.5, 0.17, -142.0],
    yaw: Math.PI * 0.94, // Looking South-Southeast straight down the entire Bowtie toward One Times Square!
    pitch: 0.09,
    drive: false,
  },
  {
    id: 2,
    name: '45th & Broadway',
    pos: [-10.5, 0.17, -64.0],
    yaw: Math.PI * 0.92, // Framing Marriott Marquis mega-screen, 1540 Broadway & One TS ahead!
    pitch: 0.11,
    drive: false,
  },
  {
    id: 3,
    name: 'One TS & Nasdaq',
    pos: [18.5, 0.17, 94.0],
    yaw: Math.PI * 0.90, // Frames Armed Forces Neon Flag, NYPD Substation, One TS + Ball & Nasdaq Cylinder!
    pitch: 0.18,
    drive: false,
  },
  {
    id: 4,
    name: 'Top of TKTS Steps',
    pos: [-17.5, 4.90, -178.5],
    yaw: Math.PI * 0.95, // Iconic 16-foot elevated tourist overlook across ALL of Times Square!
    pitch: 0.04,
    drive: false,
  },
  {
    id: 5,
    name: '42nd & 7th Crossroads',
    pos: [-3.5, 0.17, 206.0],
    yaw: -0.22, // Looking North up 7th Ave & Broadway from 42nd St past One TS & Two TS!
    pitch: 0.14,
    drive: false,
  },
  {
    id: 6,
    name: 'Drive Yellow Cab (7th Ave)',
    pos: [4.6, 0.0, -176.0],
    yaw: 0.0, // Southbound (+Z) down 7th Avenue straight through Times Square!
    pitch: 0.04,
    drive: true,
  },
];

export class PlayerController {
  constructor(scene, camera, domElement, trafficSystem, audioSystem) {
    this.scene = scene;
    this.camera = camera;
    this.dom = domElement;
    this.traffic = trafficSystem;
    this.audio = audioSystem;

    // On-foot state (spawn at iconic Duffy Square plaza looking straight down Times Square Bowtie!)
    this.pos = new THREE.Vector3(-13.5, 0.17, -142.0);
    this.velY = 0;
    this.onGround = true;
    this.eyeHeight = 1.68;
    // Note: in Three.js camera looks down -Z when yaw=0; yaw=PI looks toward +Z (South down Times Square!)
    this.yaw = Math.PI * 0.94;
    this.pitch = 0.09;
    this.bobPhase = 0;
    this.stepAccum = 0;

    // Driving state (player's personal drivable NYC Yellow Medallion Cab!)
    this.isDriving = false;
    this.cabCameraMode = 'chase'; // 'chase' | 'cockpit'
    this.cab = buildYellowCabMesh(true);
    this.cab.root.visible = false;
    this.scene.add(this.cab.root);
    this.cabPos = new THREE.Vector3(4.6, 0, -176.0);
    this.cabYaw = 0.0; // +Z = Southbound down 7th Ave!
    this.cabSpeed = 0.0;
    this.cabSteer = 0.0;
    this.cabPitch = 0.0;
    this.cabRoll = 0.0;
    this.fareMeters = 0.0;
    this.activeSourceCab = null;
    this.chaseCamPos = new THREE.Vector3();
    this.chaseCamLook = new THREE.Vector3();

    this.keys = {};
    this.dragging = false;
    this.lastMouse = { x: 0, y: 0 };
    this.pointerLocked = false;
    this.nearCabPrompt = null;
    this.lastSpeedMph = 0;

    this._bindInputs();
    this._applyCamera(0.016);
  }

  _bindInputs() {
    window.addEventListener('keydown', (e) => {
      if (e.repeat && ['KeyE', 'KeyF', 'KeyC', 'KeyG', 'KeyH'].includes(e.code)) return;
      this.keys[e.code] = true;

      if (e.code === 'KeyE' || e.code === 'KeyF') {
        this.toggleEnterExitCab();
      } else if (e.code === 'KeyG') {
        // Instant summon / jump into Yellow Cab on 7th Ave if on foot!
        if (!this.isDriving) this.summonAndEnterCab();
      } else if (e.code === 'KeyC' && this.isDriving) {
        this.cabCameraMode = this.cabCameraMode === 'chase' ? 'cockpit' : 'chase';
      } else if (e.code === 'KeyH' && this.isDriving) {
        if (this.audio) this.audio.playHorn(true);
      }
    });

    window.addEventListener('keyup', (e) => {
      this.keys[e.code] = false;
    });

    this.dom.addEventListener('mousedown', (e) => {
      if (e.button !== 0) return;
      if (this.audio) this.audio.unlock();
      this.dragging = true;
      this.lastMouse.x = e.clientX;
      this.lastMouse.y = e.clientY;
    });

    this.dom.addEventListener('dblclick', () => {
      if (document.pointerLockElement !== this.dom && this.dom.requestPointerLock) {
        this.dom.requestPointerLock();
      }
    });

    window.addEventListener('mouseup', () => {
      this.dragging = false;
    });

    document.addEventListener('pointerlockchange', () => {
      this.pointerLocked = document.pointerLockElement === this.dom;
    });

    window.addEventListener('mousemove', (e) => {
      const sens = 0.0024;
      if (this.pointerLocked) {
        this.yaw -= e.movementX * sens;
        this.pitch = Math.max(-1.25, Math.min(1.25, this.pitch - e.movementY * sens));
      } else if (this.dragging) {
        const dx = e.clientX - this.lastMouse.x;
        const dy = e.clientY - this.lastMouse.y;
        this.lastMouse.x = e.clientX;
        this.lastMouse.y = e.clientY;
        this.yaw -= dx * sens * 1.15;
        this.pitch = Math.max(-1.25, Math.min(1.25, this.pitch - dy * sens * 1.15));
      }
    });
  }

  jumpToPreset(id) {
    const p = LANDMARK_PRESETS.find((x) => x.id === id);
    if (!p) return;
    if (p.drive) {
      this._releaseSourceCab();
      this.isDriving = true;
      this.cab.root.visible = true;
      this.cabPos.set(p.pos[0], 0, p.pos[2]);
      this.cabYaw = p.yaw;
      this.cabSpeed = 8.5; // Start cruising smoothly southbound down 7th Ave!
      this.cabSteer = 0;
      this.fareMeters = 0;
      this.chaseCamPos.set(p.pos[0], 3.5, p.pos[2] - 8.5);
      this.chaseCamLook.set(p.pos[0], 1.6, p.pos[2] + 10);
      this.pos.copy(this.cabPos);
    } else {
      if (this.isDriving) this.exitCab(false);
      this.pos.set(p.pos[0], p.pos[1], p.pos[2]);
      this.yaw = p.yaw;
      this.pitch = p.pitch;
      this.velY = 0;
      this.onGround = true;
    }
    this._applyCamera(1.0);
  }

  _releaseSourceCab() {
    if (this.activeSourceCab) {
      if (this.activeSourceCab.source === 'parked') {
        this.activeSourceCab.obj.taken = false;
        this.activeSourceCab.obj.mesh.root.visible = true;
      } else if (this.activeSourceCab.source === 'traffic') {
        this.activeSourceCab.obj.hidden = false;
      }
      this.activeSourceCab = null;
    }
  }

  enterCabFrom(target) {
    this._releaseSourceCab();
    this.activeSourceCab = target;
    if (target.source === 'parked') {
      target.obj.taken = true;
      target.obj.mesh.root.visible = false;
    } else if (target.source === 'traffic') {
      target.obj.hidden = true;
    }
    this.isDriving = true;
    this.cab.root.visible = true;
    this.cabPos.set(target.x, 0, target.z);
    this.cabYaw = target.ry;
    this.cabSpeed = 0;
    this.cabSteer = 0;
    const fx = Math.sin(this.cabYaw), fz = Math.cos(this.cabYaw);
    this.chaseCamPos.set(this.cabPos.x - fx * 7.8, 3.2, this.cabPos.z - fz * 7.8);
    this.chaseCamLook.set(this.cabPos.x + fx * 10, 1.8, this.cabPos.z + fz * 10);
    if (this.audio) this.audio.playHorn(false);
  }

  summonAndEnterCab() {
    // Drop player straight into a fresh Yellow Cab on 7th Ave nearest their current Z!
    this._releaseSourceCab();
    this.isDriving = true;
    this.cab.root.visible = true;
    const clampedZ = Math.max(-230, Math.min(240, this.pos.z));
    this.cabPos.set(4.6, 0, clampedZ);
    this.cabYaw = 0; // Southbound 7th Ave
    this.cabSpeed = 0;
    this.cabSteer = 0;
    this.chaseCamPos.set(4.6, 3.2, clampedZ - 8.0);
    this.chaseCamLook.set(4.6, 1.8, clampedZ + 12);
    if (this.audio) this.audio.playHorn(false);
  }

  exitCab(leaveParkedHere = true) {
    if (!this.isDriving) return;
    this.isDriving = false;
    this.cabSpeed = 0;
    this.cab.setBraking(false);
    // Keep yellow cab visibly parked right where you left it so you can walk away and re-enter anytime!
    this.cab.root.visible = leaveParkedHere;
    const rightX = Math.cos(this.cabYaw);
    const rightZ = -Math.sin(this.cabYaw);
    this.pos.set(this.cabPos.x + rightX * 2.2, 0.17, this.cabPos.z + rightZ * 2.2);
    resolveBuildingCollisions(this.pos, 0.5);
    // Face the same direction the cab was pointing
    this.yaw = this.cabYaw + Math.PI;
    this.pitch = 0.04;
    this.velY = 0;
  }

  toggleEnterExitCab() {
    if (this.isDriving) {
      this.exitCab(true);
      return;
    }
    // Check if near player's own parked cab first!
    if (this.cab.root.visible && Math.hypot(this.cabPos.x - this.pos.x, this.cabPos.z - this.pos.z) < 6.5) {
      this.isDriving = true;
      const fx = Math.sin(this.cabYaw), fz = Math.cos(this.cabYaw);
      this.chaseCamPos.set(this.cabPos.x - fx * 7.8, 3.2, this.cabPos.z - fz * 7.8);
      return;
    }
    const near = this.traffic.findNearestEnterableCab(this.pos.x, this.pos.z, 7.5);
    if (near) {
      this.enterCabFrom(near);
    }
  }

  getStreetLocationLabel() {
    const p = this.isDriving ? this.cabPos : this.pos;
    // Find nearest cross street
    let nearSt = STREETS_META.crossStreets[0];
    let bestD = 1e9;
    for (const s of STREETS_META.crossStreets) {
      const d = Math.abs(p.z - s.z);
      if (d < bestD) { bestD = d; nearSt = s; }
    }
    // Avenue / Landmark context
    let ave = 'BROADWAY';
    if (p.x < -190) ave = '8 AV';
    else if (p.x > 190) ave = '6 AV';
    else if (Math.abs(p.x - 2.8) < 11.5) ave = '7 AV';

    let zone = 'TIMES SQUARE';
    if (getTktsWalkHeight(p.x, p.z) !== null) zone = 'TKTS RED STEPS • DUFFY SQ';
    else if (p.z < -118 && p.z > -195 && p.x < 10 && p.x > -48) zone = 'FATHER DUFFY SQUARE';
    else if (p.z < -195 && p.z > -265 && p.x < 10 && p.x > -48) zone = 'TWO TIMES SQUARE';
    else if (p.z < -35 && p.z > -110 && p.x < 22 && p.x > -36) zone = 'MARRIOTT MARQUIS / 1540 BWAY';
    else if (p.z > 130 && p.z < 205 && p.x > 8 && p.x < 65) zone = 'ONE TIMES SQUARE / NASDAQ';
    else if (Math.abs(p.z - 213.5) < 22) zone = '42ND ST CROSSROADS';
    else if (Math.hypot(p.x + 6.8, p.z + 90.0) < 6.0) zone = 'TIMES SQUARE HUM (NEUHAUS)';

    return `${ave} & ${nearSt.name}  •  ${zone}`;
  }

  getGroundElevation(x, z) {
    // 1. Walkable TKTS 27 Ruby-Red Glass Steps!
    const tktsY = getTktsWalkHeight(x, z);
    if (tktsY !== null) return tktsY;

    // 2. Roadways at y = 0.0, Sidewalks & Snøhetta Plazas at y = 0.165
    const av7 = STREETS_META.avenues['7th'];
    const av6 = STREETS_META.avenues['6th'];
    const av8 = STREETS_META.avenues['8th'];
    const onAve =
      Math.abs(x - av7.x) < av7.width * 0.5 ||
      Math.abs(x - av6.x) < av6.width * 0.5 ||
      Math.abs(x - av8.x) < av8.width * 0.5;
    if (onAve) return 0.0;
    for (const s of STREETS_META.crossStreets) {
      if (Math.abs(z - s.z) < s.width * 0.5) return 0.0;
    }
    return 0.165;
  }

  update(dt) {
    if (this.isDriving) {
      this._updateDriving(dt);
    } else {
      this._updateWalking(dt);
    }
    this._applyCamera(dt);

    // Check nearby enterable cab prompt when on foot
    if (!this.isDriving) {
      const ownNear = this.cab.root.visible && Math.hypot(this.cabPos.x - this.pos.x, this.cabPos.z - this.pos.z) < 6.5;
      if (ownNear) {
        this.nearCabPrompt = 'Press [E] to re-enter your NYC Yellow Cab';
      } else {
        const near = this.traffic.findNearestEnterableCab(this.pos.x, this.pos.z, 7.5);
        this.nearCabPrompt = near ? 'Press [E] to drive NYC Yellow Cab' : null;
      }
    } else {
      this.nearCabPrompt = null;
    }
  }

  _updateWalking(dt) {
    // Optional keyboard look (Q/E? E is enter cab, so keep mouse drag / pointer lock + J/L optional)
    const forward = (this.keys['KeyW'] || this.keys['ArrowUp'] ? 1 : 0) - (this.keys['KeyS'] || this.keys['ArrowDown'] ? 1 : 0);
    const strafe = (this.keys['KeyD'] || this.keys['ArrowRight'] ? 1 : 0) - (this.keys['KeyA'] || this.keys['ArrowLeft'] ? 1 : 0);
    const sprint = this.keys['ShiftLeft'] || this.keys['ShiftRight'];

    const speed = sprint ? 8.2 : 4.2;
    // Camera forward vector in XZ for Three.js YXZ yaw: (-sin(yaw), -cos(yaw))
    const fx = -Math.sin(this.yaw);
    const fz = -Math.cos(this.yaw);
    const rx = Math.cos(this.yaw);
    const rz = -Math.sin(this.yaw);

    let mx = fx * forward + rx * strafe;
    let mz = fz * forward + rz * strafe;
    const len = Math.hypot(mx, mz);
    if (len > 0.001) {
      mx = (mx / len) * speed;
      mz = (mz / len) * speed;
      this.bobPhase += dt * (sprint ? 12.5 : 8.5);
      this.stepAccum += dt * (sprint ? 2.8 : 1.9);
      if (this.stepAccum >= 1.0 && this.onGround) {
        this.stepAccum = 0;
        if (this.audio) this.audio.playFootstep();
      }
    } else {
      this.bobPhase *= Math.max(0, 1 - dt * 8);
    }

    this.pos.x += mx * dt;
    this.pos.z += mz * dt;
    resolveBuildingCollisions(this.pos, 0.45);

    // Prevent walking off the sheer 4.9m rear/side edges of the TKTS platform without jumping
    const groundY = this.getGroundElevation(this.pos.x, this.pos.z);

    if (this.keys['Space'] && this.onGround) {
      this.velY = 5.4;
      this.onGround = false;
    }

    this.velY -= 16.5 * dt;
    this.pos.y += this.velY * dt;

    // Smooth stair stepping up TKTS steps & curbs
    if (this.pos.y <= groundY + 0.02 && this.velY <= 0) {
      this.pos.y = this.pos.y + (groundY - this.pos.y) * Math.min(1, dt * 18);
      if (Math.abs(this.pos.y - groundY) < 0.08) this.pos.y = groundY;
      this.velY = 0;
      this.onGround = true;
    } else if (groundY > this.pos.y && groundY - this.pos.y <= 0.45) {
      // Smoothly climb step up!
      this.pos.y = groundY;
      this.velY = 0;
      this.onGround = true;
    }

    this.lastSpeedMph = 0;
  }

  _updateDriving(dt) {
    const throttle = this.keys['KeyW'] || this.keys['ArrowUp'] ? 1 : 0;
    const brakeRev = this.keys['KeyS'] || this.keys['ArrowDown'] ? 1 : 0;
    const steerIn = (this.keys['KeyA'] || this.keys['ArrowLeft'] ? 1 : 0) - (this.keys['KeyD'] || this.keys['ArrowRight'] ? 1 : 0);
    const handbrake = this.keys['Space'] ? 1 : 0;

    // Arcade-realistic NYC Yellow Cab physics (punchy acceleration, smooth 40 MPH Midtown top speed!)
    const maxFwd = 19.5; // ~43 MPH
    const maxRev = -7.0;
    let isBraking = false;

    if (throttle) {
      this.cabSpeed += 12.8 * dt;
    } else if (brakeRev) {
      if (this.cabSpeed > 0.5) {
        this.cabSpeed -= 22.0 * dt;
        isBraking = true;
      } else {
        this.cabSpeed -= 7.5 * dt;
      }
    } else {
      // Natural rolling resistance
      const drag = 4.2 * dt;
      if (Math.abs(this.cabSpeed) <= drag) this.cabSpeed = 0;
      else this.cabSpeed -= Math.sign(this.cabSpeed) * drag;
    }

    if (handbrake) {
      isBraking = true;
      const hb = 26.0 * dt;
      if (Math.abs(this.cabSpeed) <= hb) this.cabSpeed = 0;
      else this.cabSpeed -= Math.sign(this.cabSpeed) * hb;
    }

    this.cabSpeed = Math.max(maxRev, Math.min(maxFwd, this.cabSpeed));
    this.cab.setBraking(isBraking || brakeRev > 0);

    // Smooth progressive steering
    const targetSteer = steerIn * 0.58;
    this.cabSteer += (targetSteer - this.cabSteer) * Math.min(1, dt * 10);

    // Turn rate scales cleanly with speed (tight Manhattan 90-degree cornering!)
    const speedFactor = Math.min(1, Math.abs(this.cabSpeed) / 4.0) * (1.0 - Math.min(0.45, Math.abs(this.cabSpeed) / 36.0));
    const revSign = this.cabSpeed >= 0 ? 1 : -1;
    this.cabYaw += this.cabSteer * 2.55 * speedFactor * revSign * dt;

    const fx = Math.sin(this.cabYaw);
    const fz = Math.cos(this.cabYaw);
    const step = this.cabSpeed * dt;
    this.cabPos.x += fx * step;
    this.cabPos.z += fz * step;
    this.fareMeters += Math.abs(step);

    // Solid building collision with bouncy scrub so you can't clip through skyscrapers
    const hitWall = resolveBuildingCollisions(this.cabPos, 1.55);
    if (hitWall) {
      this.cabSpeed *= -0.25;
    }

    // Solid car-to-car collision against all active NYC traffic vehicles & parked cabs (zero ghost clipping!)
    const cabHalfW = 1.05, cabHalfL = 2.35;
    for (let i = 0; i < this.traffic.vehicles.length; i++) {
      const v = this.traffic.vehicles[i];
      if (v.hidden) continue;
      const vx = v.axis === 'z' ? v.laneCoord : v.pos;
      const vz = v.axis === 'z' ? v.pos : v.laneCoord;
      const vHalfX = v.axis === 'z' ? (v.type === 'bus' ? 1.3 : 1.05) : v.length * 0.5;
      const vHalfZ = v.axis === 'z' ? v.length * 0.5 : (v.type === 'bus' ? 1.3 : 1.05);
      const padX = vHalfX + cabHalfW;
      const padZ = vHalfZ + (Math.abs(fz) * cabHalfL + Math.abs(fx) * cabHalfW);
      const dx = this.cabPos.x - vx;
      const dz = this.cabPos.z - vz;
      if (Math.abs(dx) < padX && Math.abs(dz) < padZ) {
        const penX = padX - Math.abs(dx);
        const penZ = padZ - Math.abs(dz);
        if (penX < penZ) {
          this.cabPos.x += (dx >= 0 ? 1 : -1) * (penX + 0.04);
          this.cabSpeed *= 0.65;
        } else {
          this.cabPos.z += (dz >= 0 ? 1 : -1) * (penZ + 0.04);
          this.cabSpeed *= -0.2;
        }
        v.speed = Math.min(v.speed, 1.0);
        if (this.audio && this.traffic.honkCooldown <= 0) {
          this.traffic.honkCooldown = 1.6;
          this.audio.playHorn(false, 4);
        }
      }
    }

    // Keep cab out of TKTS Red Steps wedge!
    if (getTktsWalkHeight(this.cabPos.x, this.cabPos.z) !== null) {
      this.cabPos.x -= fx * step * 1.4;
      this.cabPos.z -= fz * step * 1.4;
      this.cabSpeed *= -0.2;
    }

    // Smooth suspension body pitch & roll!
    const targetPitch = (throttle ? -0.025 : 0) + (isBraking && this.cabSpeed > 1 ? 0.04 : 0);
    const targetRoll = -this.cabSteer * Math.min(1, Math.abs(this.cabSpeed) / 14) * 0.055;
    this.cabPitch += (targetPitch - this.cabPitch) * Math.min(1, dt * 8);
    this.cabRoll += (targetRoll - this.cabRoll) * Math.min(1, dt * 8);

    // Update cab 3D mesh, front wheel angle, spinning tires, and cockpit steering wheel!
    this.cab.root.position.set(this.cabPos.x, 0, this.cabPos.z);
    this.cab.root.rotation.y = this.cabYaw;
    this.cab.bodyGroup.rotation.x = this.cabPitch;
    this.cab.bodyGroup.rotation.z = this.cabRoll;

    const wheelSpin = step / 0.34;
    for (const w of this.cab.wheels) w.rotation.x += wheelSpin;
    for (const p of this.cab.frontPivots) p.rotation.y = this.cabSteer * 0.72;
    if (this.cab.steeringWheel) {
      this.cab.steeringWheel.rotation.z = -this.cabSteer * 2.4;
    }

    this.pos.copy(this.cabPos);
    this.lastSpeedMph = Math.round(Math.abs(this.cabSpeed) * 2.237);
  }

  _applyCamera(dt) {
    if (!this.isDriving) {
      const bob = Math.sin(this.bobPhase) * 0.045 * (this.onGround ? 1 : 0);
      this.camera.position.set(this.pos.x, this.pos.y + this.eyeHeight + bob, this.pos.z);
      this.camera.rotation.order = 'YXZ';
      this.camera.rotation.y = this.yaw;
      this.camera.rotation.x = this.pitch;
      this.camera.rotation.z = 0;
    } else if (this.cabCameraMode === 'cockpit') {
      // Driver seat inside the NYC Yellow Cab looking cleanly out the clear windshield over steering wheel, meter & yellow hood!
      const fx = Math.sin(this.cabYaw), fz = Math.cos(this.cabYaw);
      const rx = Math.cos(this.cabYaw), rz = -Math.sin(this.cabYaw);
      this.camera.position.set(
        this.cabPos.x + rx * 0.34 + fx * 0.08,
        1.27 + this.cabPitch * 0.3,
        this.cabPos.z + rz * 0.34 + fz * 0.08
      );
      this.camera.lookAt(
        this.cabPos.x + fx * 30.0 + rx * 0.34,
        2.35,
        this.cabPos.z + fz * 30.0 + rz * 0.34
      );
    } else {
      // Cinematic Third-Person Chase Camera showing the Yellow Cab & soaring Times Square canyon!
      const fx = Math.sin(this.cabYaw), fz = Math.cos(this.cabYaw);
      const desiredPos = new THREE.Vector3(
        this.cabPos.x - fx * 7.6,
        3.15,
        this.cabPos.z - fz * 7.6
      );
      const desiredLook = new THREE.Vector3(
        this.cabPos.x + fx * 14.0,
        2.6,
        this.cabPos.z + fz * 14.0
      );
      const k = Math.min(1, dt * 6.5);
      this.chaseCamPos.lerp(desiredPos, k);
      this.chaseCamLook.lerp(desiredLook, k);
      this.camera.position.copy(this.chaseCamPos);
      this.camera.lookAt(this.chaseCamLook);
    }
  }

  getFareDollars() {
    return (3.0 + (this.fareMeters / 100.0) * 0.70).toFixed(2);
  }
}

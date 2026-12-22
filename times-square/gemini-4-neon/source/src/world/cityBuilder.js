import * as THREE from 'three';
import { BUILDINGS } from '../data/timesSquareMap.js';

class GeometryBucket {
  constructor() {
    this.positions = [];
    this.normals = [];
    this.uvs = [];
    this.indices = [];
  }

  addQuad(x0, y0, z0, x1, y1, z1, nx, ny, nz, u0, v0, u1, v1) {
    const base = this.positions.length / 3;
    // CCW outward winding verified for positive-area (x,z) polygons:
    // p0_bot, p0_top, p1_top, p1_bot
    this.positions.push(
      x0, y0, z0,
      x0, y1, z0,
      x1, y1, z1,
      x1, y0, z1
    );
    this.normals.push(
      nx, ny, nz,
      nx, ny, nz,
      nx, ny, nz,
      nx, ny, nz
    );
    this.uvs.push(
      u0, v0,
      u0, v1,
      u1, v1,
      u1, v0
    );
    this.indices.push(base, base + 1, base + 2, base, base + 2, base + 3);
  }

  addRoofPoly(pts2D, y) {
    if (pts2D.length < 3) return;
    const shapePts = pts2D.map((p) => new THREE.Vector2(p[0], p[1]));
    const tris = THREE.ShapeUtils.triangulateShape(shapePts, []);
    const base = this.positions.length / 3;
    for (const p of pts2D) {
      this.positions.push(p[0], y, p[1]);
      this.normals.push(0, 1, 0);
      this.uvs.push(p[0] * 0.08, p[1] * 0.08);
    }
    for (const [a, b, c] of tris) {
      // Flip winding for (x, y, z) so roof normal points +Y
      this.indices.push(base + a, base + c, base + b);
    }
  }

  addBox(cx, y0, cz, wx, hy, wz, uvScale = 0.04) {
    const hx = wx * 0.5;
    const hz = wz * 0.5;
    const y1 = y0 + hy;
    const x0 = cx - hx, x1 = cx + hx;
    const z0 = cz - hz, z1 = cz + hz;
    // 4 walls (positive-area CW/CCW order: (x0,z0)->(x1,z0)->(x1,z1)->(x0,z1))
    this.addQuad(x0, y0, z0, x1, y1, z0, 0, 0, -1, 0, 0, wx * uvScale, hy * uvScale);
    this.addQuad(x1, y0, z0, x1, y1, z1, 1, 0, 0, 0, 0, wz * uvScale, hy * uvScale);
    this.addQuad(x1, y0, z1, x0, y1, z1, 0, 0, 1, 0, 0, wx * uvScale, hy * uvScale);
    this.addQuad(x0, y0, z1, x0, y1, z0, -1, 0, 0, 0, 0, wz * uvScale, hy * uvScale);
    // Top cap
    const base = this.positions.length / 3;
    this.positions.push(x0, y1, z0, x1, y1, z0, x1, y1, z1, x0, y1, z1);
    this.normals.push(0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0);
    this.uvs.push(0, 0, 1, 0, 1, 1, 0, 1);
    this.indices.push(base, base + 2, base + 1, base, base + 3, base + 2);
  }

  toBufferGeometry() {
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(this.positions, 3));
    geo.setAttribute('normal', new THREE.Float32BufferAttribute(this.normals, 3));
    geo.setAttribute('uv', new THREE.Float32BufferAttribute(this.uvs, 2));
    geo.setIndex(this.indices);
    geo.computeBoundingSphere();
    return geo;
  }
}

export function buildManhattanCity(scene, materials) {
  const group = new THREE.Group();
  group.name = 'ManhattanCity';

  const wallBuckets = materials.styles.map(() => new GeometryBucket());
  const storefrontBucket = new GeometryBucket();
  const roofBucket = new GeometryBucket();

  // Tile physical sizes (meters per texture repeat) for each style
  const tileW = [28.0, 30.0, 26.0, 28.0, 22.0, 30.0];
  const tileH = [28.8, 28.8, 28.0, 32.0, 24.5, 32.0];

  const waterTowerPositions = [];
  const beaconPositions = [];

  for (let bi = 0; bi < BUILDINGS.length; bi++) {
    const [osmId, y0, y1, styleId, flatPts] = BUILDINGS[bi];
    const n = flatPts.length / 2;
    if (n < 3) continue;

    const pts = [];
    let minX = 1e9, maxX = -1e9, minZ = 1e9, maxZ = -1e9;
    let cx = 0, cz = 0;
    for (let i = 0; i < n; i++) {
      const x = flatPts[i * 2];
      const z = flatPts[i * 2 + 1];
      pts.push([x, z]);
      if (x < minX) minX = x;
      if (x > maxX) maxX = x;
      if (z < minZ) minZ = z;
      if (z > maxZ) maxZ = z;
      cx += x;
      cz += z;
    }
    cx /= n;
    cz /= n;

    const st = Math.min(styleId, wallBuckets.length - 1);
    const bucket = wallBuckets[st];
    const tw = tileW[st];
    const th = tileH[st];

    // Give ground-level buildings inside core Midtown an illuminated 5.2m storefront skirt
    const hasStorefront = y0 < 0.8 && (y1 - y0) > 8.0 && Math.abs(cx) < 220 && cz > -290 && cz < 290;
    const upperY0 = hasStorefront ? 5.2 : y0;

    let uCursor = (osmId % 17) * 0.13;
    for (let i = 0; i < n; i++) {
      const [x0, z0] = pts[i];
      const [x1, z1] = pts[(i + 1) % n];
      const dx = x1 - x0;
      const dz = z1 - z0;
      const len = Math.hypot(dx, dz);
      if (len < 0.05) continue;

      const nx = dz / len;
      const nz = -dx / len;

      // Ground-floor storefront band (y = 0..5.2m) — flip u1->u0 so text reads left-to-right from outside!
      if (hasStorefront) {
        const su0 = uCursor;
        const su1 = uCursor + len / 22.0;
        storefrontBucket.addQuad(x0, 0, z0, x1, 5.2, z1, nx, 0, nz, su1, 0, su0, 1);
      }

      // Upper architectural facade (upperY0 .. y1)
      if (y1 > upperY0 + 0.1) {
        const u0 = uCursor;
        const u1 = uCursor + len / tw;
        const v0 = upperY0 / th;
        const v1 = y1 / th;
        bucket.addQuad(x0, upperY0, z0, x1, y1, z1, nx, 0, nz, u0, v0, u1, v1);
      }
      uCursor += len / tw;
    }

    // Triangulated roof cap
    roofBucket.addRoofPoly(pts, y1);

    // Rooftop architectural mechanical penthouse & details on substantial flat roofs
    const bw = maxX - minX;
    const bd = maxZ - minZ;
    if (bw > 14 && bd > 14 && y1 > 18 && y1 < 235) {
      const pw = Math.min(bw * 0.42, 16);
      const pd = Math.min(bd * 0.42, 16);
      const ph = y1 > 90 ? 5.5 : 3.2;
      roofBucket.addBox(cx, y1, cz, pw, ph, pd);
    }

    // Authentic NYC wooden rooftop water towers on classic lower/mid-rise buildings!
    if (y1 >= 15 && y1 <= 58 && bw > 11 && bd > 11 && (osmId % 5 === 0) && Math.abs(cx) > 35) {
      waterTowerPositions.push([cx + bw * 0.15, y1, cz - bd * 0.12]);
    }

    // Blinking red FAA aviation beacons on tallest skyscrapers
    if (y1 >= 145) {
      beaconPositions.push([cx, y1 + 6.5, cz]);
    }
  }

  // Build merged meshes (only 8 draw calls for all 472 Manhattan building volumes!)
  for (let i = 0; i < wallBuckets.length; i++) {
    if (wallBuckets[i].positions.length === 0) continue;
    const mesh = new THREE.Mesh(wallBuckets[i].toBufferGeometry(), materials.styles[i]);
    mesh.castShadow = true;
    mesh.receiveShadow = true;
    group.add(mesh);
  }

  if (storefrontBucket.positions.length > 0) {
    const sfMesh = new THREE.Mesh(storefrontBucket.toBufferGeometry(), materials.storefrontMat);
    sfMesh.receiveShadow = true;
    group.add(sfMesh);
  }

  if (roofBucket.positions.length > 0) {
    const roofMesh = new THREE.Mesh(roofBucket.toBufferGeometry(), materials.roofMat);
    roofMesh.castShadow = true;
    roofMesh.receiveShadow = true;
    group.add(roofMesh);
  }

  // Instanced iconic NYC cedar rooftop water towers
  if (waterTowerPositions.length > 0) {
    const wtMat = new THREE.MeshStandardMaterial({ color: 0x5c4330, roughness: 0.9, metalness: 0.08 });
    const tankGeo = new THREE.CylinderGeometry(1.75, 1.75, 3.6, 10);
    const roofCone = new THREE.ConeGeometry(1.9, 1.4, 10);
    const legGeo = new THREE.CylinderGeometry(0.18, 0.22, 2.5, 5);

    const tanks = new THREE.InstancedMesh(tankGeo, wtMat, waterTowerPositions.length);
    const cones = new THREE.InstancedMesh(roofCone, wtMat, waterTowerPositions.length);
    const legs = new THREE.InstancedMesh(legGeo, new THREE.MeshStandardMaterial({ color: 0x26282e, roughness: 0.7, metalness: 0.6 }), waterTowerPositions.length);
    const dummy = new THREE.Object3D();

    waterTowerPositions.forEach(([x, y, z], idx) => {
      dummy.position.set(x, y + 4.0, z);
      dummy.updateMatrix();
      tanks.setMatrixAt(idx, dummy.matrix);

      dummy.position.set(x, y + 6.5, z);
      dummy.updateMatrix();
      cones.setMatrixAt(idx, dummy.matrix);

      dummy.position.set(x, y + 1.25, z);
      dummy.updateMatrix();
      legs.setMatrixAt(idx, dummy.matrix);
    });
    tanks.instanceMatrix.needsUpdate = true;
    cones.instanceMatrix.needsUpdate = true;
    legs.instanceMatrix.needsUpdate = true;
    group.add(tanks, cones, legs);
  }

  // Blinking red FAA aviation obstruction beacons on skyscraper roofs
  const beaconMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(4.0, 0.12, 0.12) });
  const beaconMeshes = [];
  if (beaconPositions.length > 0) {
    const bGeo = new THREE.SphereGeometry(0.65, 8, 6);
    for (const [x, y, z] of beaconPositions) {
      const m = new THREE.Mesh(bGeo, beaconMat);
      m.position.set(x, y, z);
      group.add(m);
      beaconMeshes.push(m);
    }
  }

  scene.add(group);

  return {
    group,
    update(t) {
      // Slow synchronized aviation pulse
      const pulse = 0.25 + 0.75 * Math.pow(0.5 + 0.5 * Math.sin(t * 2.2), 3.0);
      beaconMat.color.setRGB(4.5 * pulse, 0.1 * pulse, 0.1 * pulse);
    },
  };
}

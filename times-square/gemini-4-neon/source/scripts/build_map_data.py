#!/usr/bin/env python3
"""
Preprocesses OpenStreetMap data for Times Square (41st-49th St, 8th-6th Ave)
into a compact, self-contained JS module in src/data/timesSquareMap.js.

Coordinate System (Manhattan Grid, meters):
  +X = Manhattan East (toward 6th Ave)
  -X = Manhattan West (toward 8th Ave)
  +Y = Up
  -Z = Manhattan North (Uptown, toward 47th/48th/49th St)
  +Z = Manhattan South (Downtown, toward 43rd/42nd/41st St)
  Origin (0, 0) ~ near 45th St & 7th Ave (center of Times Square Bowtie)
"""

import json
import math
import os
import re

OSM_PATH = "data/osm_times_square.json"
OUT_PATH = "src/data/timesSquareMap.js"

# Origin and Manhattan grid alignment (measured from 7th Ave in OSM)
LAT0, LON0 = 40.75773, -73.98575
M_PER_LAT = 111132.92
M_PER_LON = 111412.84 * math.cos(math.radians(LAT0))
GRID_ROT_DEG = 29.054
RAD = math.radians(GRID_ROT_DEG)
COS_A, SIN_A = math.cos(RAD), math.sin(RAD)

# Keep buildings within our full drivable Manhattan loop + skyline backdrop
X_MIN, X_MAX = -315.0, 315.0
Z_MIN, Z_MAX = -375.0, 345.0

# Hero buildings excluded from generic extrusion (built as bespoke 3D models in heroLandmarks.js)
BESPOKE_EXCLUDE_IDS = {
    258619240,  # TKTS Red Steps & Booth
    258646144,  # U.S. Armed Forces Recruiting Station
    258646143,  # NYPD Times Square Substation
    266774911,  # One Times Square Ball Spire (we build exact geodesic crystal ball + truss)
    1117680745, # One Times Square minor sub-part
}

# Known real-world heights (meters) when OSM omits height or stores levels/podium only
HEIGHT_OVERRIDES = {
    42496284: 209.0,    # 1585 Broadway (Morgan Stanley) - 42 floors, 209m
    163629929: 119.0,   # 1500 Broadway (Times Square Plaza / ABC) - 33 floors, 119m
    266143361: 175.0,   # 5 Times Square (EY) - 38 floors, 175m
    266170754: 175.0,   # 745 7th Ave (Barclays) - 38 floors
    266170839: 28.0,    # 1530 Broadway (Bow Tie Building retail podium)
    266170615: 143.0,   # 1568 Broadway (TSX Broadway)
    266151929: 148.0,   # 1605 Broadway (Hyatt Regency / Crowne Plaza)
    266151930: 85.0,    # 1600 Broadway on the Square (M&M's World base + residential tower)
    266170756: 185.0,   # Millennium Hotel Broadway (145 W 44th)
}

# Explicit architectural style tags for landmark buildings
# Styles:
#   0 = glass_modern (dark blue/teal curtain wall)
#   1 = dark_steel (black/charcoal anodized tower like One Astor, 1540)
#   2 = art_deco (warm limestone/terracotta setback tower like Paramount)
#   3 = brutalist_concrete (ribbed precast concrete + glass like Marriott Marquis)
#   4 = historic_brick (Midtown theater district brick/stone)
#   5 = billboard_core (dark structural core for One TS, Two TS, TSX, 20 TS)
STYLE_OVERRIDES = {
    266170825: 5, 109285744: 5, 109285746: 5, # One Times Square
    266149351: 5, 258619245: 5, 258619249: 0, 258619251: 5, 703891665: 5, # Two Times Square
    163474780: 3, # Marriott Marquis
    137716320: 1, # 1540 Broadway (Bertelsmann)
    157835453: 1, # 1515 Broadway (One Astor Plaza)
    266149373: 2, # 1501 Broadway (Paramount)
    163629929: 0, # 1500 Broadway
    86121620: 0,  # 4 Times Square (Condé Nast / Nasdaq)
    266034080: 0, # 3 Times Square (Thomson Reuters)
    266170795: 5, # 20 Times Square
    266170615: 5, # TSX Broadway
    109285745: 0, # 7 Times Square (Times Square Tower)
    266143361: 0, # 5 Times Square
    42496284: 0,  # 1585 Broadway (Morgan Stanley)
    266149370: 0, # W Times Square
}


def to_grid(lat, lon):
    e = (lon - LON0) * M_PER_LON
    n = (lat - LAT0) * M_PER_LAT
    gx = e * COS_A - n * SIN_A
    gz = -(e * SIN_A + n * COS_A)
    return (round(gx, 2), round(gz, 2))


def parse_height(val):
    if not val:
        return None
    s = str(val).strip().lower()
    # Handle feet/inches like 120' or 120 ft
    m_ft = re.match(r"^([\d.]+)\s*(ft|feet|')$", s)
    if m_ft:
        return float(m_ft.group(1)) * 0.3048
    m_num = re.match(r"^([\d.]+)", s)
    if m_num:
        return float(m_num.group(1))
    return None


def poly_area(pts):
    a = 0.0
    n = len(pts)
    for i in range(n):
        x1, z1 = pts[i]
        x2, z2 = pts[(i + 1) % n]
        a += x1 * z2 - x2 * z1
    return 0.5 * a


def point_in_poly(x, z, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, zi = poly[i]
        xj, zj = poly[j]
        if ((zi > z) != (zj > z)) and (x < (xj - xi) * (z - zi) / (zj - zi + 1e-12) + xi):
            inside = not inside
        j = i
    return inside


def simplify_poly(pts, min_edge=0.35):
    if len(pts) < 3:
        return []
    # Remove closing duplicate
    if pts[0] == pts[-1]:
        pts = pts[:-1]
    out = []
    for p in pts:
        if not out or math.hypot(p[0] - out[-1][0], p[1] - out[-1][1]) >= min_edge:
            out.append(p)
    if len(out) > 2 and math.hypot(out[0][0] - out[-1][0], out[0][1] - out[-1][1]) < min_edge:
        out.pop()
    # Remove near-collinear vertices
    cleaned = []
    n = len(out)
    for i in range(n):
        p0 = out[(i - 1) % n]
        p1 = out[i]
        p2 = out[(i + 1) % n]
        v1 = (p1[0] - p0[0], p1[1] - p0[1])
        v2 = (p2[0] - p1[0], p2[1] - p1[1])
        l1 = math.hypot(*v1)
        l2 = math.hypot(*v2)
        if l1 < 1e-4 or l2 < 1e-4:
            continue
        cross = abs(v1[0] * v2[1] - v1[1] * v2[0]) / (l1 * l2)
        dot = (v1[0] * v2[0] + v1[1] * v2[1]) / (l1 * l2)
        if cross < 0.012 and dot > 0.9:
            continue
        cleaned.append(p1)
    if len(cleaned) < 3:
        return out if len(out) >= 3 else []
    # Ensure consistent winding: positive signed area in (x, z)
    if poly_area(cleaned) < 0:
        cleaned.reverse()
    return cleaned


def poly_bbox(pts):
    xs = [p[0] for p in pts]
    zs = [p[1] for p in pts]
    return (min(xs), max(xs), min(zs), max(zs))


def poly_centroid(pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def classify_style(wid, tags, height, area, parent_style=None):
    if wid in STYLE_OVERRIDES:
        return STYLE_OVERRIDES[wid]
    if parent_style is not None:
        return parent_style
    mat = (tags.get("building:material") or "").lower()
    col = (tags.get("building:colour") or "").lower()
    btype = (tags.get("building") or "").lower()
    if "glass" in mat or "mirror" in mat:
        return 0
    if "brick" in mat:
        return 4
    if "stone" in mat or "limestone" in mat or "sandstone" in mat:
        return 2
    if "concrete" in mat:
        return 3
    if "metal" in mat or "steel" in mat or "black" in col:
        return 1
    if height >= 110:
        return 0 if (wid % 3 != 0) else 1
    if height >= 55:
        return 2 if (wid % 2 == 0) else 0
    if btype in ("theatre", "theater") or height < 32:
        return 4
    return 2


def main():
    with open(OSM_PATH, "r", encoding="utf-8") as f:
        osm = json.load(f)

    nodes = {}
    ways = {}
    relations = []
    for el in osm["elements"]:
        t = el["type"]
        if t == "node":
            nodes[el["id"]] = (el["lat"], el["lon"], el.get("tags", {}))
        elif t == "way":
            ways[el["id"]] = el
        elif t == "relation":
            relations.append(el)

    # Map building relations: outline way id -> list of part way ids
    rel_outlines = set()
    part_to_outline = {}
    for rel in relations:
        rt = rel.get("tags", {})
        if rt.get("type") == "building":
            outline_ids = [m["ref"] for m in rel.get("members", []) if m.get("type") == "way" and m.get("role") == "outline"]
            part_ids = [m["ref"] for m in rel.get("members", []) if m.get("type") == "way" and m.get("role") == "part"]
            if outline_ids and part_ids:
                for oid in outline_ids:
                    rel_outlines.add(oid)
                for pid in part_ids:
                    part_to_outline[pid] = outline_ids[0]

    # Collect raw building and building:part polygons inside bounds
    raw_buildings = {}
    raw_parts = {}

    for wid, w in ways.items():
        if wid in BESPOKE_EXCLUDE_IDS:
            continue
        tags = w.get("tags", {})
        is_bld = "building" in tags and tags["building"] != "no"
        is_part = "building:part" in tags and tags["building:part"] != "no"
        if not (is_bld or is_part):
            continue
        # Skip underground tunnels/easements
        if tags.get("location") == "underground" or str(tags.get("layer", "")).startswith("-"):
            continue
        pts = [to_grid(nodes[nid][0], nodes[nid][1]) for nid in w.get("nodes", []) if nid in nodes]
        pts = simplify_poly(pts, min_edge=0.35)
        if len(pts) < 3:
            continue
        area = abs(poly_area(pts))
        if area < 6.0:
            continue
        cx, cz = poly_centroid(pts)
        if not (X_MIN <= cx <= X_MAX and Z_MIN <= cz <= Z_MAX):
            continue
        bbox = poly_bbox(pts)
        entry = {
            "id": wid,
            "pts": pts,
            "area": area,
            "cx": cx,
            "cz": cz,
            "bbox": bbox,
            "tags": tags,
        }
        if is_part and not is_bld:
            raw_parts[wid] = entry
        elif is_bld and is_part:
            # Ways tagged as both building and building:part (like 1600 Broadway base)
            raw_parts[wid] = entry
        else:
            raw_buildings[wid] = entry

    # Detect geometric parent buildings for parts (so we don't duplicate outer shells + parts!)
    outlines_with_parts = set(rel_outlines)
    parent_by_part = {}

    for pid, p in raw_parts.items():
        if pid in part_to_outline and part_to_outline[pid] in raw_buildings:
            oid = part_to_outline[pid]
            outlines_with_parts.add(oid)
            parent_by_part[pid] = oid
            continue
        # Geometric containment check against building outlines
        px, pz = p["cx"], p["cz"]
        best_oid = None
        best_area = 1e12
        for oid, b in raw_buildings.items():
            bx0, bx1, bz0, bz1 = b["bbox"]
            if bx0 - 1 <= px <= bx1 + 1 and bz0 - 1 <= pz <= bz1 + 1:
                if b["area"] >= p["area"] * 0.85 and point_in_poly(px, pz, b["pts"]):
                    if b["area"] < best_area:
                        best_area = b["area"]
                        best_oid = oid
        if best_oid is not None:
            outlines_with_parts.add(best_oid)
            parent_by_part[pid] = best_oid

    # Check if any suppressed outline has parts that ALL start above ground (min_height > 2m);
    # if so, keep a podium base from the outline up to the lowest part min_height!
    parts_per_outline = {}
    for pid, oid in parent_by_part.items():
        parts_per_outline.setdefault(oid, []).append(raw_parts[pid])

    final_blocks = []

    def resolve_height(wid, tags, area, default_h=24.0):
        if wid in HEIGHT_OVERRIDES:
            return HEIGHT_OVERRIDES[wid]
        h = parse_height(tags.get("height"))
        if h is not None and h > 1.5:
            # Guard against OSM levels accidentally put in height for known tall skyscrapers
            return h
        lv = parse_height(tags.get("building:levels"))
        if lv is not None and lv >= 1:
            return max(4.5, lv * 3.85)
        # Sensible Manhattan fallback by footprint size
        if area > 1600:
            return 85.0
        elif area > 700:
            return 48.0
        elif area > 250:
            return 28.0
        return default_h

    # 1. Emit standalone buildings (not superseded by parts)
    for wid, b in raw_buildings.items():
        if wid in outlines_with_parts:
            # Check if ground floor is covered by parts
            child_parts = parts_per_outline.get(wid, [])
            if child_parts:
                min_mh = min((parse_height(cp["tags"].get("min_height")) or 0.0) for cp in child_parts)
                total_part_area = sum(cp["area"] for cp in child_parts if (parse_height(cp["tags"].get("min_height")) or 0.0) < 2.0)
                if min_mh > 2.5:
                    # Keep ground podium up to min_mh
                    st = classify_style(wid, b["tags"], min_mh, b["area"])
                    final_blocks.append({
                        "id": wid,
                        "pts": b["pts"],
                        "y0": 0.0,
                        "y1": round(min_mh, 1),
                        "st": st,
                        "name": b["tags"].get("name", ""),
                    })
                elif total_part_area < b["area"] * 0.55:
                    # Parts only cover part of the footprint (e.g., upper tower on a podium): add a low podium
                    podium_h = 18.0 if wid not in (157835453,) else 24.0
                    st = classify_style(wid, b["tags"], podium_h, b["area"])
                    final_blocks.append({
                        "id": wid,
                        "pts": b["pts"],
                        "y0": 0.0,
                        "y1": podium_h,
                        "st": st,
                        "name": b["tags"].get("name", ""),
                    })
            continue
        h = resolve_height(wid, b["tags"], b["area"])
        mh = parse_height(b["tags"].get("min_height")) or 0.0
        if h <= mh + 0.8:
            h = mh + 8.0
        st = classify_style(wid, b["tags"], h, b["area"])
        final_blocks.append({
            "id": wid,
            "pts": b["pts"],
            "y0": round(mh, 1),
            "y1": round(h, 1),
            "st": st,
            "name": b["tags"].get("name", ""),
        })

    # 2. Emit all building:parts
    for pid, p in raw_parts.items():
        oid = parent_by_part.get(pid)
        parent_b = raw_buildings.get(oid) if oid else None
        parent_style = STYLE_OVERRIDES.get(oid) if oid else None
        h = resolve_height(pid, p["tags"], p["area"], default_h=30.0)
        mh = parse_height(p["tags"].get("min_height")) or 0.0
        if h <= mh + 0.8:
            continue
        # Clamp extreme spire boxes (like 4 TS antenna block) cleanly; we add custom needle spires in heroLandmarks
        if h > 250.0 and p["area"] < 120.0:
            continue
        st = classify_style(pid, p["tags"], h, p["area"], parent_style=parent_style)
        pname = p["tags"].get("name") or (parent_b["tags"].get("name", "") if parent_b else "")
        final_blocks.append({
            "id": pid,
            "pts": p["pts"],
            "y0": round(mh, 1),
            "y1": round(h, 1),
            "st": st,
            "name": pname,
        })

    # Ensure Marriott Marquis (163474780) & 1500 Broadway & Two Times Square & One Times Square are rich and solid
    # Inspect coverage of core hero buildings
    hero_check = [
        ("One Times Square", 15, 38, 154, 202),
        ("Two Times Square", -44, -9, -262, -196),
        ("Marriott Marquis", -152, -19, -102, -38),
        ("1540 Broadway", 16, 87, -103, -38),
        ("1515 Broadway", -112, -11, -23, 43),
        ("1501 Broadway", -77, -11, 56, 120),
        ("1500 Broadway", 30, 84, 56, 121),
        ("4 Times Square", 46, 130, 134, 203),
        ("3 Times Square", -64, -7, 136, 202),
        ("TSX Broadway", 15, 82, -184, -148),
        ("20 Times Square", 16, 68, -232, -197),
        ("7 Times Square", 17, 63, 229, 291),
        ("5 Times Square", -59, -11, 226, 291),
    ]
    print(f"Total extruded building volumes: {len(final_blocks)}")
    for label, x0, x1, z0, z1 in hero_check:
        hits = [b for b in final_blocks if x0 <= poly_centroid(b["pts"])[0] <= x1 and z0 <= poly_centroid(b["pts"])[1] <= z1]
        max_h = max((b["y1"] for b in hits), default=0)
        min_y0 = min((b["y0"] for b in hits), default=-1)
        print(f"  {label:18s}: {len(hits):2d} vols, y0_min={min_y0:4.1f}m, max_h={max_h:5.1f}m")

    # Extract subway entrances inside core area
    subways = []
    for nid, (lat, lon, tags) in nodes.items():
        if tags.get("railway") == "subway_entrance":
            gx, gz = to_grid(lat, lon)
            if -140 <= gx <= 140 and -280 <= gz <= 260:
                subways.append([gx, gz])

    # Extract Duffy Square & Times Square exact OSM polygons for reference
    plaza_polys = {}
    for wid, w in ways.items():
        if wid in (702540312, 702540318):
            pts = [to_grid(nodes[nid][0], nodes[nid][1]) for nid in w.get("nodes", []) if nid in nodes]
            pts = simplify_poly(pts, min_edge=0.5)
            plaza_polys[w["tags"].get("name", str(wid))] = pts

    # Build compact collision boxes / polygons for ground-level buildings (y0 < 4.0) inside drivable zone
    colliders = []
    for b in final_blocks:
        if b["y0"] < 4.5:
            bx0, bx1, bz0, bz1 = poly_bbox(b["pts"])
            if bx1 > -295 and bx0 < 295 and bz1 > -305 and bz0 < 315:
                # Store simplified polygon for accurate diagonal Broadway collision!
                colliders.append({
                    "b": [round(bx0, 1), round(bx1, 1), round(bz0, 1), round(bz1, 1)],
                    "p": b["pts"],
                })

    # Compact representation for JS bundle (flat coordinate arrays save tons of bytes!)
    compact_buildings = []
    for b in final_blocks:
        flat_pts = []
        for x, z in b["pts"]:
            flat_pts.append(round(x, 2))
            flat_pts.append(round(z, 2))
        compact_buildings.append([
            b["id"],
            b["y0"],
            b["y1"],
            b["st"],
            flat_pts,
        ])

    compact_colliders = []
    for c in colliders:
        flat_pts = []
        for x, z in c["p"]:
            flat_pts.append(round(x, 1))
            flat_pts.append(round(z, 1))
        compact_colliders.append([c["b"][0], c["b"][1], c["b"][2], c["b"][3], flat_pts])

    # Exact street network constants extracted from OSM
    streets_meta = {
        "avenues": {
            "8th": {"x": -271.7, "width": 16.5, "oneway": -1}, # Northbound (-Z)
            "7th": {"x": 2.8, "width": 16.5, "oneway": 1},     # Southbound (+Z)
            "6th": {"x": 276.0, "width": 16.5, "oneway": -1},  # Northbound (-Z)
        },
        "crossStreets": [
            {"name": "W 48 ST", "num": 48, "z": -269.6, "width": 10.5, "oneway": 1},
            {"name": "W 47 ST", "num": 47, "z": -191.1, "width": 10.5, "oneway": -1},
            {"name": "W 46 ST", "num": 46, "z": -111.5, "width": 11.0, "oneway": 1},
            {"name": "W 45 ST", "num": 45, "z": -31.4,  "width": 11.0, "oneway": -1},
            {"name": "W 44 ST", "num": 44, "z": 48.4,   "width": 10.5, "oneway": 1},
            {"name": "W 43 ST", "num": 43, "z": 128.1,  "width": 10.5, "oneway": -1},
            {"name": "W 42 ST", "num": 42, "z": 213.5,  "width": 18.0, "oneway": 0}, # Two-way wide arterial!
            {"name": "W 41 ST", "num": 41, "z": 298.1,  "width": 10.5, "oneway": -1},
        ],
        "landmarks": {
            "tkts": {"x": -17.7, "z": -171.0, "zFront": -162.15, "zBack": -180.0, "xWestBack": -25.22, "xEastBack": -10.46, "xWestFront": -20.69, "xEastFront": -10.25, "height": 4.9},
            "fatherDuffy": {"x": -15.5, "z": -158.8},
            "georgeMCohan": {"x": -11.0, "z": -124.7},
            "neuhausHum": {"x": -6.8, "z": -90.0},
            "recruitingStation": {"x": 14.7, "z": 105.2},
            "nypdSubstation": {"x": 18.9, "z": 144.0},
            "oneTimesSquare": {"x": 24.5, "z": 178.0},
            "twoTimesSquare": {"x": -21.0, "z": -225.0},
            "nasdaqCorner": {"x": 52.8, "z": 141.0},
        },
        "subways": subways,
    }

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write("// Auto-generated from OpenStreetMap Times Square map data by scripts/build_map_data.py\n")
        f.write("// Building format: [osmId, y0, y1, styleId, [x0, z0, x1, z1, ...]]\n")
        f.write("export const STREETS_META = " + json.dumps(streets_meta, separators=(",", ":")) + ";\n")
        f.write("export const BUILDINGS = " + json.dumps(compact_buildings, separators=(",", ":")) + ";\n")
        f.write("export const BUILDING_COLLIDERS = " + json.dumps(compact_colliders, separators=(",", ":")) + ";\n")

    size_kb = os.path.getsize(OUT_PATH) / 1024.0
    print(f"Wrote {OUT_PATH} ({size_kb:.1f} KB, {len(compact_buildings)} building volumes, {len(compact_colliders)} ground colliders, {len(subways)} subway entrances)")


if __name__ == "__main__":
    main()

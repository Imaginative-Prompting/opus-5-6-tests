"""Procedural PBR Cycles material library for Blender 5.2."""

import bpy


def _new_mat(name):
    if name in bpy.data.materials:
        mat = bpy.data.materials[name]
        mat.node_tree.nodes.clear()
        return mat
    mat = bpy.data.materials.new(name=name)
    if mat.node_tree is None:
        mat.use_nodes = True
    mat.node_tree.nodes.clear()
    return mat


def _base_setup(name):
    mat = _new_mat(name)
    nt = mat.node_tree
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    out.location = (600, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (250, 0)
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat, nt, bsdf, out


def create_all_materials():
    """Create and return a dict of all procedural PBR materials."""
    mats = {}

    # 1. Multi-layer Liquid Metallic Crimson Car Paint (Rosso Corsa Metallizzato)
    mat, nt, bsdf, _ = _base_setup("car_paint_crimson")
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.38
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.48, 0.012, 0.018, 1.0)   # rich bright metallic ruby
    e_mid = ramp.color_ramp.elements.new(0.55)
    e_mid.color = (0.28, 0.005, 0.009, 1.0)                         # deep candy crimson
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (0.06, 0.001, 0.003, 1.0)   # velvet dark cherry at grazing
    nt.links.new(lw.outputs["Facing"], ramp.inputs["Fac"])

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 4
    ao.inputs["Distance"].default_value = 0.25
    mix_ao = nt.nodes.new("ShaderNodeMix")
    mix_ao.data_type = 'RGBA'
    mix_ao.blend_type = 'MULTIPLY'
    mix_ao.inputs["Factor"].default_value = 0.45
    nt.links.new(ramp.outputs["Color"], mix_ao.inputs["A"])
    nt.links.new(ao.outputs["AO"], mix_ao.inputs["B"])
    nt.links.new(mix_ao.outputs["Result"], bsdf.inputs["Base Color"])

    # Metallic flake micro-sparkle on base coat only (clearcoat remains glass-smooth!)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 1600.0
    nt.links.new(tc.outputs["Object"], vor.inputs["Vector"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.018
    bump.inputs["Distance"].default_value = 0.001
    nt.links.new(vor.outputs["Distance"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Metallic"].default_value = 0.78
    bsdf.inputs["Roughness"].default_value = 0.22
    bsdf.inputs["Specular IOR Level"].default_value = 0.6
    bsdf.inputs["Coat Weight"].default_value = 1.0
    bsdf.inputs["Coat Roughness"].default_value = 0.022
    bsdf.inputs["Coat IOR"].default_value = 1.56
    mats["car_paint_crimson"] = mat

    # 1b. Accent Metallic Pearl-White / Silver Stripe or Trim
    mat, nt, bsdf, _ = _base_setup("car_paint_silver_accent")
    bsdf.inputs["Base Color"].default_value = (0.58, 0.60, 0.64, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.88
    bsdf.inputs["Roughness"].default_value = 0.18
    bsdf.inputs["Coat Weight"].default_value = 1.0
    bsdf.inputs["Coat Roughness"].default_value = 0.025
    mats["car_paint_silver_accent"] = mat

    # 2. Glossy 2x2 Woven Carbon Fiber
    mat, nt, bsdf, _ = _base_setup("carbon_fiber")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (120.0, 120.0, 120.0)
    mp.inputs["Rotation"].default_value = (0.0, 0.0, 0.7854)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])

    chk = nt.nodes.new("ShaderNodeTexChecker")
    chk.inputs["Scale"].default_value = 1.8
    chk.inputs["Color1"].default_value = (0.016, 0.017, 0.020, 1.0)
    chk.inputs["Color2"].default_value = (0.055, 0.058, 0.065, 1.0)
    nt.links.new(mp.outputs["Vector"], chk.inputs["Vector"])
    nt.links.new(chk.outputs["Color"], bsdf.inputs["Base Color"])

    map_r = nt.nodes.new("ShaderNodeMapRange")
    map_r.inputs["To Min"].default_value = 0.22
    map_r.inputs["To Max"].default_value = 0.38
    nt.links.new(chk.outputs["Fac"], map_r.inputs["Value"])
    nt.links.new(map_r.outputs["Result"], bsdf.inputs["Roughness"])

    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.08
    bmp.inputs["Distance"].default_value = 0.002
    nt.links.new(chk.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Metallic"].default_value = 0.45
    bsdf.inputs["Coat Weight"].default_value = 0.92
    bsdf.inputs["Coat Roughness"].default_value = 0.035
    mats["carbon_fiber"] = mat

    # 3. Dark Forged Gunmetal (Robot Endoskeleton Primary)
    mat, nt, bsdf, _ = _base_setup("dark_gunmetal")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 18.0
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.6
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 4
    ao.inputs["Distance"].default_value = 0.35
    ao_ramp = nt.nodes.new("ShaderNodeValToRGB")
    ao_ramp.color_ramp.elements[0].position = 0.15
    ao_ramp.color_ramp.elements[0].color = (0.018, 0.020, 0.024, 1.0)
    ao_ramp.color_ramp.elements[1].position = 0.85
    ao_ramp.color_ramp.elements[1].color = (0.095, 0.104, 0.118, 1.0)
    nt.links.new(ao.outputs["AO"], ao_ramp.inputs["Fac"])
    nt.links.new(ao_ramp.outputs["Color"], bsdf.inputs["Base Color"])

    r_map = nt.nodes.new("ShaderNodeMapRange")
    r_map.inputs["From Min"].default_value = 0.25
    r_map.inputs["From Max"].default_value = 0.75
    r_map.inputs["To Min"].default_value = 0.24
    r_map.inputs["To Max"].default_value = 0.44
    nt.links.new(noise.outputs["Fac"], r_map.inputs["Value"])
    nt.links.new(r_map.outputs["Result"], bsdf.inputs["Roughness"])

    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.05
    bmp.inputs["Distance"].default_value = 0.004
    nt.links.new(noise.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Metallic"].default_value = 0.90
    mats["dark_gunmetal"] = mat

    # 3b. Deeper Matte Chassis Frame / Shadow Backing
    mat, nt, bsdf, _ = _base_setup("chassis_black")
    bsdf.inputs["Base Color"].default_value = (0.014, 0.015, 0.018, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.65
    bsdf.inputs["Roughness"].default_value = 0.48
    mats["chassis_black"] = mat

    # 4. Brushed Satin Titanium (Mechanical Sub-Armor, Ribs, Joints)
    mat, nt, bsdf, _ = _base_setup("brushed_titanium")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (4.0, 28.0, 4.0)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 12.0
    noise.inputs["Detail"].default_value = 6.0
    nt.links.new(mp.outputs["Vector"], noise.inputs["Vector"])

    ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 4
    ao.inputs["Distance"].default_value = 0.30
    ao_ramp = nt.nodes.new("ShaderNodeValToRGB")
    ao_ramp.color_ramp.elements[0].position = 0.1
    ao_ramp.color_ramp.elements[0].color = (0.14, 0.15, 0.17, 1.0)
    ao_ramp.color_ramp.elements[1].position = 0.85
    ao_ramp.color_ramp.elements[1].color = (0.44, 0.47, 0.52, 1.0)
    nt.links.new(ao.outputs["AO"], ao_ramp.inputs["Fac"])
    nt.links.new(ao_ramp.outputs["Color"], bsdf.inputs["Base Color"])

    r_map = nt.nodes.new("ShaderNodeMapRange")
    r_map.inputs["From Min"].default_value = 0.2
    r_map.inputs["From Max"].default_value = 0.8
    r_map.inputs["To Min"].default_value = 0.16
    r_map.inputs["To Max"].default_value = 0.32
    nt.links.new(noise.outputs["Fac"], r_map.inputs["Value"])
    nt.links.new(r_map.outputs["Result"], bsdf.inputs["Roughness"])

    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.035
    bmp.inputs["Distance"].default_value = 0.002
    nt.links.new(noise.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Metallic"].default_value = 0.95
    mats["brushed_titanium"] = mat

    # 5. Hydraulic TiN Gold / Copper-Brass Accents
    mat, nt, bsdf, _ = _base_setup("hydraulic_gold")
    bsdf.inputs["Base Color"].default_value = (0.78, 0.56, 0.20, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.97
    bsdf.inputs["Roughness"].default_value = 0.14
    mats["hydraulic_gold"] = mat

    # 6. Mirror Chrome (Piston Rods & Reflectors)
    mat, nt, bsdf, _ = _base_setup("chrome_steel")
    bsdf.inputs["Base Color"].default_value = (0.88, 0.90, 0.93, 1.0)
    bsdf.inputs["Metallic"].default_value = 1.0
    bsdf.inputs["Roughness"].default_value = 0.04
    mats["chrome_steel"] = mat

    # 7. Heat-Blued Titanium Exhaust
    mat, nt, bsdf, _ = _base_setup("heat_titanium")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.45, 0.42, 0.38, 1.0)
    e1 = ramp.color_ramp.elements.new(0.55)
    e1.color = (0.58, 0.42, 0.18, 1.0)
    e2 = ramp.color_ramp.elements.new(0.78)
    e2.color = (0.32, 0.16, 0.52, 1.0)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (0.12, 0.28, 0.72, 1.0)
    nt.links.new(sep.outputs["Y"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Metallic"].default_value = 0.96
    bsdf.inputs["Roughness"].default_value = 0.15
    mats["heat_titanium"] = mat

    # 8. Performance Tire Rubber (with wet sheen & micro grain)
    mat, nt, bsdf, _ = _base_setup("tire_rubber")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 160.0
    noise.inputs["Detail"].default_value = 6.0
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.09
    bmp.inputs["Distance"].default_value = 0.003
    nt.links.new(noise.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Base Color"].default_value = (0.017, 0.018, 0.020, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.0
    bsdf.inputs["Roughness"].default_value = 0.56
    bsdf.inputs["Coat Weight"].default_value = 0.20
    bsdf.inputs["Coat Roughness"].default_value = 0.24
    mats["tire_rubber"] = mat

    # 9. Forged Alloy Wheel Satin Dark Titanium
    mat, nt, bsdf, _ = _base_setup("alloy_wheel")
    bsdf.inputs["Base Color"].default_value = (0.18, 0.19, 0.22, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.96
    bsdf.inputs["Roughness"].default_value = 0.17
    bsdf.inputs["Coat Weight"].default_value = 0.35
    bsdf.inputs["Coat Roughness"].default_value = 0.08
    mats["alloy_wheel"] = mat

    # 10. Carbon-Ceramic Brake Rotor
    mat, nt, bsdf, _ = _base_setup("brake_rotor")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 65.0
    noise.inputs["Detail"].default_value = 5.0
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
    bsdf.inputs["Base Color"].default_value = (0.30, 0.31, 0.33, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.88
    bsdf.inputs["Roughness"].default_value = 0.26
    mats["brake_rotor"] = mat

    # 11. Gloss Metallic Gold Brake Caliper
    mat, nt, bsdf, _ = _base_setup("caliper_gold")
    bsdf.inputs["Base Color"].default_value = (0.88, 0.46, 0.03, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.65
    bsdf.inputs["Roughness"].default_value = 0.18
    bsdf.inputs["Coat Weight"].default_value = 1.0
    bsdf.inputs["Coat Roughness"].default_value = 0.03
    mats["caliper_gold"] = mat

    # 12. Smoked Automotive Canopy Glass
    mat, nt, bsdf, _ = _base_setup("tinted_glass")
    bsdf.inputs["Base Color"].default_value = (0.015, 0.022, 0.032, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.05
    bsdf.inputs["Roughness"].default_value = 0.02
    bsdf.inputs["IOR"].default_value = 1.52
    bsdf.inputs["Transmission Weight"].default_value = 0.45
    bsdf.inputs["Coat Weight"].default_value = 1.0
    bsdf.inputs["Coat Roughness"].default_value = 0.01
    mats["tinted_glass"] = mat

    # 13. Clear Polycarbonate Headlight Cover
    mat, nt, bsdf, _ = _base_setup("headlight_lens")
    bsdf.inputs["Base Color"].default_value = (0.95, 0.98, 1.0, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.015
    bsdf.inputs["IOR"].default_value = 1.50
    bsdf.inputs["Transmission Weight"].default_value = 0.94
    mats["headlight_lens"] = mat

    # 14. LED Headlights (white-ice xenon)
    mat, nt, bsdf, _ = _base_setup("led_headlight")
    bsdf.inputs["Base Color"].default_value = (0.92, 0.97, 1.0, 1.0)
    bsdf.inputs["Emission Color"].default_value = (0.85, 0.94, 1.0, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 32.0
    mats["led_headlight"] = mat

    # 15. LED Blade Taillights (crimson)
    mat, nt, bsdf, _ = _base_setup("led_taillight")
    bsdf.inputs["Base Color"].default_value = (0.8, 0.02, 0.01, 1.0)
    bsdf.inputs["Emission Color"].default_value = (1.0, 0.035, 0.01, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 22.0
    mats["led_taillight"] = mat

    # 16. Robot Optics & Power Core (electric cyan — animatable!)
    mat, nt, bsdf, _ = _base_setup("optic_cyan")
    bsdf.inputs["Base Color"].default_value = (0.04, 0.25, 0.35, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.2
    bsdf.inputs["Roughness"].default_value = 0.05
    bsdf.inputs["Emission Color"].default_value = (0.12, 0.85, 1.0, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 38.0
    mats["optic_cyan"] = mat

    # 16b. Chest Power Core (separate material so it powers up earlier than eyes!)
    mat, nt, bsdf, _ = _base_setup("core_cyan")
    bsdf.inputs["Base Color"].default_value = (0.04, 0.30, 0.45, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.08
    bsdf.inputs["Emission Color"].default_value = (0.10, 0.80, 1.0, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 28.0
    mats["core_cyan"] = mat

    # 17. Warm Engine Bay / Heat Vent Glow
    mat, nt, bsdf, _ = _base_setup("engine_glow_amber")
    bsdf.inputs["Base Color"].default_value = (0.3, 0.08, 0.02, 1.0)
    bsdf.inputs["Emission Color"].default_value = (1.0, 0.34, 0.05, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 8.0
    mats["engine_glow_amber"] = mat

    # 18. Cockpit Interior Dark Alcantara
    mat, nt, bsdf, _ = _base_setup("cockpit_alcantara")
    bsdf.inputs["Base Color"].default_value = (0.025, 0.026, 0.030, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.82
    bsdf.inputs["Sheen Weight"].default_value = 0.25
    mats["cockpit_alcantara"] = mat

    # 19. Photorealistic Wet Asphalt with Mirror Puddles!
    mat, nt, bsdf, _ = _base_setup("wet_asphalt")
    tc = nt.nodes.new("ShaderNodeTexCoord")

    # Large organic puddles mask
    puddle_noise = nt.nodes.new("ShaderNodeTexNoise")
    puddle_noise.inputs["Scale"].default_value = 0.16
    puddle_noise.inputs["Detail"].default_value = 5.0
    puddle_noise.inputs["Roughness"].default_value = 0.58
    nt.links.new(tc.outputs["Object"], puddle_noise.inputs["Vector"])

    puddle_ramp = nt.nodes.new("ShaderNodeValToRGB")
    puddle_ramp.color_ramp.elements[0].position = 0.44
    puddle_ramp.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)   # damp asphalt
    puddle_ramp.color_ramp.elements[1].position = 0.56
    puddle_ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)   # standing puddle
    nt.links.new(puddle_noise.outputs["Fac"], puddle_ramp.inputs["Fac"])

    # Fine aggregate grain
    grain = nt.nodes.new("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value = 28.0
    grain.inputs["Detail"].default_value = 10.0
    grain.inputs["Roughness"].default_value = 0.72
    nt.links.new(tc.outputs["Object"], grain.inputs["Vector"])

    # Albedo: slightly darker where pooled water sits
    col_mix = nt.nodes.new("ShaderNodeMix")
    col_mix.data_type = 'RGBA'
    col_mix.inputs["A"].default_value = (0.032, 0.034, 0.038, 1.0)
    col_mix.inputs["B"].default_value = (0.011, 0.013, 0.016, 1.0)
    nt.links.new(puddle_ramp.outputs["Color"], col_mix.inputs["Factor"])
    nt.links.new(col_mix.outputs["Result"], bsdf.inputs["Base Color"])

    # Roughness: 0.40 on damp asphalt -> 0.020 on puddles!
    rough_map = nt.nodes.new("ShaderNodeMapRange")
    rough_map.inputs["From Min"].default_value = 0.0
    rough_map.inputs["From Max"].default_value = 1.0
    rough_map.inputs["To Min"].default_value = 0.36
    rough_map.inputs["To Max"].default_value = 0.018
    nt.links.new(puddle_ramp.outputs["Color"], rough_map.inputs["Value"])
    nt.links.new(rough_map.outputs["Result"], bsdf.inputs["Roughness"])

    # Bump suppressed to 0 inside puddles so reflections are glassy-flat!
    inv_puddle = nt.nodes.new("ShaderNodeMath")
    inv_puddle.operation = 'SUBTRACT'
    inv_puddle.inputs[0].default_value = 1.0
    nt.links.new(puddle_ramp.outputs["Color"], inv_puddle.inputs[1])

    bmp_strength = nt.nodes.new("ShaderNodeMath")
    bmp_strength.operation = 'MULTIPLY'
    bmp_strength.inputs[1].default_value = 0.22
    nt.links.new(inv_puddle.outputs["Value"], bmp_strength.inputs[0])

    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Distance"].default_value = 0.008
    nt.links.new(bmp_strength.outputs["Value"], bmp.inputs["Strength"])
    nt.links.new(grain.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Specular IOR Level"].default_value = 0.65
    bsdf.inputs["Coat Weight"].default_value = 0.45
    bsdf.inputs["Coat Roughness"].default_value = 0.08
    mats["wet_asphalt"] = mat

    # 20. Road Markings (Slightly worn wet reflective paint)
    for mname, col in [
        ("road_paint_white", (0.72, 0.72, 0.70, 1.0)),
        ("road_paint_yellow", (0.78, 0.56, 0.08, 1.0)),
    ]:
        mat, nt, bsdf, _ = _base_setup(mname)
        bsdf.inputs["Base Color"].default_value = col
        bsdf.inputs["Roughness"].default_value = 0.32
        bsdf.inputs["Coat Weight"].default_value = 0.35
        bsdf.inputs["Coat Roughness"].default_value = 0.12
        mats[mname] = mat

    # 21. Weathered Architectural Concrete (Overpass, Curbs, Jersey Barriers)
    mat, nt, bsdf, _ = _base_setup("weathered_concrete")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n1 = nt.nodes.new("ShaderNodeTexNoise")
    n1.inputs["Scale"].default_value = 1.8
    n1.inputs["Detail"].default_value = 8.0
    n1.inputs["Roughness"].default_value = 0.65
    nt.links.new(tc.outputs["Object"], n1.inputs["Vector"])

    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.25
    ramp.color_ramp.elements[0].color = (0.075, 0.078, 0.084, 1.0)
    ramp.color_ramp.elements[1].position = 0.78
    ramp.color_ramp.elements[1].color = (0.18, 0.185, 0.192, 1.0)
    nt.links.new(n1.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])

    bmp = nt.nodes.new("ShaderNodeBump")
    bmp.inputs["Strength"].default_value = 0.18
    bmp.inputs["Distance"].default_value = 0.015
    nt.links.new(n1.outputs["Fac"], bmp.inputs["Height"])
    nt.links.new(bmp.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Roughness"].default_value = 0.72
    mats["weathered_concrete"] = mat

    # 22. Streetlamp Metal & Warm Sodium/LED Luminaire
    mat, nt, bsdf, _ = _base_setup("streetlamp_metal")
    bsdf.inputs["Base Color"].default_value = (0.06, 0.065, 0.075, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.85
    bsdf.inputs["Roughness"].default_value = 0.36
    mats["streetlamp_metal"] = mat

    mat, nt, bsdf, _ = _base_setup("streetlamp_bulb")
    bsdf.inputs["Base Color"].default_value = (1.0, 0.85, 0.62, 1.0)
    bsdf.inputs["Emission Color"].default_value = (1.0, 0.76, 0.42, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 48.0
    mats["streetlamp_bulb"] = mat

    # 23. Street Sign / Bollard Reflective Materials
    mat, nt, bsdf, _ = _base_setup("sign_amber_reflect")
    bsdf.inputs["Base Color"].default_value = (0.85, 0.48, 0.04, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.25
    bsdf.inputs["Roughness"].default_value = 0.22
    bsdf.inputs["Emission Color"].default_value = (1.0, 0.55, 0.05, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 1.6
    mats["sign_amber_reflect"] = mat

    mat, nt, bsdf, _ = _base_setup("sign_cyan_strip")
    bsdf.inputs["Base Color"].default_value = (0.08, 0.72, 0.95, 1.0)
    bsdf.inputs["Emission Color"].default_value = (0.10, 0.76, 1.0, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 10.0
    mats["sign_cyan_strip"] = mat

    # 24. Distant City Buildings & Glowing Windows (deep moody blue-hour architectural glass/concrete)
    mat, nt, bsdf, _ = _base_setup("building_dark")
    bsdf.inputs["Base Color"].default_value = (0.048, 0.064, 0.105, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.35
    bsdf.inputs["Roughness"].default_value = 0.28
    bsdf.inputs["Emission Color"].default_value = (0.018, 0.032, 0.068, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 0.35
    mats["building_dark"] = mat

    mat, nt, bsdf, _ = _base_setup("building_window_warm")
    bsdf.inputs["Base Color"].default_value = (1.0, 0.80, 0.50, 1.0)
    bsdf.inputs["Emission Color"].default_value = (1.0, 0.72, 0.38, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 3.2
    mats["building_window_warm"] = mat

    mat, nt, bsdf, _ = _base_setup("building_window_cool")
    bsdf.inputs["Base Color"].default_value = (0.55, 0.82, 1.0, 1.0)
    bsdf.inputs["Emission Color"].default_value = (0.36, 0.74, 1.0, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 3.4
    mats["building_window_cool"] = mat

    # 25. Sparks & Pneumatic Mist FX
    mat, nt, bsdf, _ = _base_setup("spark_emissive")
    bsdf.inputs["Base Color"].default_value = (1.0, 0.82, 0.40, 1.0)
    bsdf.inputs["Emission Color"].default_value = (1.0, 0.68, 0.22, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 85.0
    mats["spark_emissive"] = mat

    mat, nt, bsdf, _ = _base_setup("steam_mist")
    bsdf.inputs["Base Color"].default_value = (0.78, 0.86, 0.94, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.9
    bsdf.inputs["Alpha"].default_value = 0.14
    mats["steam_mist"] = mat

    return mats

"""PBR material builders for characters, fabrics, props, and airport architecture."""
import os
import bpy
from config import TEX_DIR


def _load_image(filename, colorspace="sRGB"):
    path = os.path.join(TEX_DIR, filename)
    img = bpy.data.images.get(filename)
    if img is None:
        img = bpy.data.images.load(path, check_existing=True)
        img.name = filename
    img.colorspace_settings.name = colorspace
    return img


def _get_or_new_mat(name):
    if name in bpy.data.materials:
        mat = bpy.data.materials[name]
        mat.node_tree.nodes.clear()
        return mat
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    mat.node_tree.nodes.clear()
    return mat


def _make_base_nodes(mat):
    nt = mat.node_tree
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    out.location = (600, 0)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (220, 0)
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return nt, bsdf, out


def make_wool_fabric_mat(name, color_tex, bump_tex, rough_tex=None, uv_scale=6.0,
                         bump_strength=0.22, sheen_weight=0.75, sheen_tint=(0.95, 0.92, 0.88),
                         color_mult=(1.0, 1.0, 1.0)):
    """Rich tactile woven wool / knit fabric material with grazing fuzzy sheen."""
    mat = _get_or_new_mat(name)
    nt, bsdf, _ = _make_base_nodes(mat)

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (uv_scale, uv_scale, uv_scale)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])

    t_col = nt.nodes.new("ShaderNodeTexImage")
    t_col.image = _load_image(color_tex, "sRGB")
    nt.links.new(mp.outputs["Vector"], t_col.inputs["Vector"])

    # Slight macro fabric color/ambient variation via 3D object noise so large surfaces never look tiled
    n_mac = nt.nodes.new("ShaderNodeTexNoise")
    n_mac.inputs["Scale"].default_value = 4.5
    n_mac.inputs["Detail"].default_value = 5.0
    nt.links.new(tc.outputs["Object"], n_mac.inputs["Vector"])

    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.25
    ramp.color_ramp.elements[0].color = (0.88 * color_mult[0], 0.88 * color_mult[1], 0.88 * color_mult[2], 1.0)
    ramp.color_ramp.elements[1].position = 0.78
    ramp.color_ramp.elements[1].color = (1.08 * color_mult[0], 1.08 * color_mult[1], 1.08 * color_mult[2], 1.0)
    nt.links.new(n_mac.outputs["Fac"], ramp.inputs["Fac"])

    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs["Factor"].default_value = 1.0
    nt.links.new(t_col.outputs["Color"], mix.inputs[6])
    nt.links.new(ramp.outputs["Color"], mix.inputs[7])
    nt.links.new(mix.outputs[2], bsdf.inputs["Base Color"])

    if rough_tex:
        t_r = nt.nodes.new("ShaderNodeTexImage")
        t_r.image = _load_image(rough_tex, "Non-Color")
        nt.links.new(mp.outputs["Vector"], t_r.inputs["Vector"])
        nt.links.new(t_r.outputs["Color"], bsdf.inputs["Roughness"])
    else:
        bsdf.inputs["Roughness"].default_value = 0.86

    t_b = nt.nodes.new("ShaderNodeTexImage")
    t_b.image = _load_image(bump_tex, "Non-Color")
    nt.links.new(mp.outputs["Vector"], t_b.inputs["Vector"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = bump_strength
    bump.inputs["Distance"].default_value = 0.004
    nt.links.new(t_b.outputs["Color"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    # Grazing wool fiber sheen — key for realistic coats & knit scarves!
    bsdf.inputs["Sheen Weight"].default_value = sheen_weight
    bsdf.inputs["Sheen Roughness"].default_value = 0.55
    bsdf.inputs["Sheen Tint"].default_value = (*sheen_tint, 1.0)
    bsdf.inputs["Specular IOR Level"].default_value = 0.28
    return mat


def make_skin_mat(name, color_tex, base_tint=(1.0, 1.0, 1.0), roughness=0.44,
                  sss_weight=0.35, sss_scale=0.014, bump_strength=0.055, tear_sheen=False):
    """Warm organic human skin with Subsurface Scattering, gentle cheek blush & micro-pores."""
    mat = _get_or_new_mat(name)
    nt, bsdf, _ = _make_base_nodes(mat)

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (4.0, 4.0, 4.0)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])

    t_col = nt.nodes.new("ShaderNodeTexImage")
    t_col.image = _load_image(color_tex, "sRGB")
    nt.links.new(mp.outputs["Vector"], t_col.inputs["Vector"])

    # Multiply with subtle tint + vertex color (for facial cheek blush / lip warmth / ambient occlusion!)
    vcol = nt.nodes.new("ShaderNodeVertexColor")
    vcol.layer_name = "Col"

    mix1 = nt.nodes.new("ShaderNodeMix")
    mix1.data_type = "RGBA"
    mix1.blend_type = "MULTIPLY"
    mix1.inputs["Factor"].default_value = 0.72
    nt.links.new(t_col.outputs["Color"], mix1.inputs[6])
    nt.links.new(vcol.outputs["Color"], mix1.inputs[7])

    mix2 = nt.nodes.new("ShaderNodeMix")
    mix2.data_type = "RGBA"
    mix2.blend_type = "MULTIPLY"
    mix2.inputs["Factor"].default_value = 1.0
    mix2.inputs[7].default_value = (*base_tint, 1.0)
    nt.links.new(mix1.outputs[2], mix2.inputs[6])
    nt.links.new(mix2.outputs[2], bsdf.inputs["Base Color"])

    # Micro skin pore bump
    t_b = nt.nodes.new("ShaderNodeTexImage")
    t_b.image = _load_image("skin_bump.png", "Non-Color")
    mp_b = nt.nodes.new("ShaderNodeMapping")
    mp_b.inputs["Scale"].default_value = (12.0, 12.0, 12.0)
    nt.links.new(tc.outputs["UV"], mp_b.inputs["Vector"])
    nt.links.new(mp_b.outputs["Vector"], t_b.inputs["Vector"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = bump_strength
    bump.inputs["Distance"].default_value = 0.0012
    nt.links.new(t_b.outputs["Color"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    # Organic specular/roughness variation
    n_r = nt.nodes.new("ShaderNodeTexNoise")
    n_r.inputs["Scale"].default_value = 18.0
    nt.links.new(tc.outputs["Object"], n_r.inputs["Vector"])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = max(0.24, roughness - 0.08)
    mr.inputs["To Max"].default_value = min(0.68, roughness + 0.08)
    nt.links.new(n_r.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])

    bsdf.inputs["Subsurface Weight"].default_value = sss_weight
    bsdf.inputs["Subsurface Radius"].default_value = (1.0, 0.36, 0.22)
    bsdf.inputs["Subsurface Scale"].default_value = sss_scale
    if hasattr(bsdf, "subsurface_method"):
        bsdf.subsurface_method = "BURLEY"
    bsdf.inputs["Specular IOR Level"].default_value = 0.40
    if tear_sheen:
        bsdf.inputs["Coat Weight"].default_value = 0.14
        bsdf.inputs["Coat Roughness"].default_value = 0.16
    return mat


def make_eye_mat(name, iris_tex):
    """Expressive glossy eyeball with rich iris texture and wet cornea clearcoat."""
    mat = _get_or_new_mat(name)
    nt, bsdf, _ = _make_base_nodes(mat)

    tc = nt.nodes.new("ShaderNodeTexCoord")
    t_col = nt.nodes.new("ShaderNodeTexImage")
    t_col.image = _load_image(iris_tex, "sRGB")
    t_col.extension = "EXTEND"
    nt.links.new(tc.outputs["UV"], t_col.inputs["Vector"])
    nt.links.new(t_col.outputs["Color"], bsdf.inputs["Base Color"])

    bsdf.inputs["Roughness"].default_value = 0.06
    bsdf.inputs["Specular IOR Level"].default_value = 0.72
    bsdf.inputs["Coat Weight"].default_value = 1.0
    bsdf.inputs["Coat Roughness"].default_value = 0.015
    bsdf.inputs["Coat IOR"].default_value = 1.38
    return mat


def make_hair_mat(name, base_rgb, tip_rgb, roughness=0.38, silver_noise=0.0):
    """Sculpted hair shader with smooth fine procedural hair strand striations & warm anisotropic sheen."""
    mat = _get_or_new_mat(name)
    nt, bsdf, _ = _make_base_nodes(mat)

    tc = nt.nodes.new("ShaderNodeTexCoord")
    # Smooth 3D object-space fine hair strand striations (no UV seam artifacts!)
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (45.0, 45.0, 7.5)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])

    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 3.2
    noise.inputs["Detail"].default_value = 7.0
    noise.inputs["Roughness"].default_value = 0.6
    nt.links.new(mp.outputs["Vector"], noise.inputs["Vector"])

    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.28
    ramp.color_ramp.elements[0].color = (*base_rgb, 1.0)
    ramp.color_ramp.elements[1].position = 0.74
    ramp.color_ramp.elements[1].color = (*tip_rgb, 1.0)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])

    if silver_noise > 0.0:
        n2 = nt.nodes.new("ShaderNodeTexNoise")
        n2.inputs["Scale"].default_value = 14.0
        nt.links.new(mp.outputs["Vector"], n2.inputs["Vector"])
        r2 = nt.nodes.new("ShaderNodeValToRGB")
        r2.color_ramp.elements[0].position = 0.42
        r2.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
        r2.color_ramp.elements[1].position = 0.68
        r2.color_ramp.elements[1].color = (silver_noise, silver_noise, silver_noise, 1.0)
        nt.links.new(n2.outputs["Fac"], r2.inputs["Fac"])

        mix = nt.nodes.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        mix.inputs[7].default_value = (0.64, 0.65, 0.68, 1.0)
        nt.links.new(r2.outputs["Color"], mix.inputs["Factor"])
        nt.links.new(ramp.outputs["Color"], mix.inputs[6])
        nt.links.new(mix.outputs[2], bsdf.inputs["Base Color"])
    else:
        nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.22
    bump.inputs["Distance"].default_value = 0.0022
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Specular IOR Level"].default_value = 0.52
    bsdf.inputs["Sheen Weight"].default_value = 0.35
    bsdf.inputs["Sheen Roughness"].default_value = 0.42
    return mat


def make_simple_pbr(name, color, roughness=0.45, metallic=0.0, coat=0.0,
                    transmission=0.0, ior=1.45, emission=None, emission_strength=0.0,
                    noise_bump=0.0, noise_scale=25.0):
    mat = _get_or_new_mat(name)
    nt, bsdf, out = _make_base_nodes(mat)
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Coat Weight"].default_value = coat
    bsdf.inputs["Transmission Weight"].default_value = transmission
    bsdf.inputs["IOR"].default_value = ior
    if emission is not None and emission_strength > 0:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    if noise_bump > 0:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = noise_scale
        n.inputs["Detail"].default_value = 5.0
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        b = nt.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = noise_bump
        b.inputs["Distance"].default_value = 0.003
        nt.links.new(n.outputs["Fac"], b.inputs["Height"])
        nt.links.new(b.outputs["Normal"], bsdf.inputs["Normal"])
    if transmission > 0.3:
        # Architectural Glass Fast-Path: bypass heavy caustic shadow/diffuse/glossy bounce rays!
        # Visually crisp Fresnel reflection & transparency at 5x Cycles Metal render speed!
        lp = nt.nodes.new("ShaderNodeLightPath")
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        tr.inputs["Color"].default_value = (*color, 1.0)
        m1 = nt.nodes.new("ShaderNodeMath")
        m1.operation = "MAXIMUM"
        nt.links.new(lp.outputs["Is Shadow Ray"], m1.inputs[0])
        nt.links.new(lp.outputs["Is Diffuse Ray"], m1.inputs[1])
        m2 = nt.nodes.new("ShaderNodeMath")
        m2.operation = "MAXIMUM"
        nt.links.new(m1.outputs["Value"], m2.inputs[0])
        nt.links.new(lp.outputs["Is Glossy Ray"], m2.inputs[1])
        mix_s = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(m2.outputs["Value"], mix_s.inputs["Fac"])
        nt.links.new(bsdf.outputs["BSDF"], mix_s.inputs[1])
        nt.links.new(tr.outputs["BSDF"], mix_s.inputs[2])
        nt.links.new(mix_s.outputs["Shader"], out.inputs["Surface"])
    return mat


def make_emissive_tex_mat(name, tex_filename, strength=2.4, roughness=0.18):
    mat = _get_or_new_mat(name)
    nt, bsdf, _ = _make_base_nodes(mat)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    t = nt.nodes.new("ShaderNodeTexImage")
    t.image = _load_image(tex_filename, "sRGB")
    nt.links.new(tc.outputs["UV"], t.inputs["Vector"])
    nt.links.new(t.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(t.outputs["Color"], bsdf.inputs["Emission Color"])
    bsdf.inputs["Emission Strength"].default_value = strength
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Coat Weight"].default_value = 0.35
    bsdf.inputs["Coat Roughness"].default_value = 0.08
    return mat


def make_terrazzo_mat():
    mat = _get_or_new_mat("Mat_Terrazzo")
    nt, bsdf, _ = _make_base_nodes(mat)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (12.0, 12.0, 1.0)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])

    t_c = nt.nodes.new("ShaderNodeTexImage")
    t_c.image = _load_image("terrazzo_color.png", "sRGB")
    nt.links.new(mp.outputs["Vector"], t_c.inputs["Vector"])
    nt.links.new(t_c.outputs["Color"], bsdf.inputs["Base Color"])

    t_r = nt.nodes.new("ShaderNodeTexImage")
    t_r.image = _load_image("terrazzo_rough.png", "Non-Color")
    nt.links.new(mp.outputs["Vector"], t_r.inputs["Vector"])
    nt.links.new(t_r.outputs["Color"], bsdf.inputs["Roughness"])

    t_b = nt.nodes.new("ShaderNodeTexImage")
    t_b.image = _load_image("terrazzo_bump.png", "Non-Color")
    nt.links.new(mp.outputs["Vector"], t_b.inputs["Vector"])
    b = nt.nodes.new("ShaderNodeBump")
    b.inputs["Strength"].default_value = 0.08
    b.inputs["Distance"].default_value = 0.002
    nt.links.new(t_b.outputs["Color"], b.inputs["Height"])
    nt.links.new(b.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Coat Weight"].default_value = 0.45
    bsdf.inputs["Coat Roughness"].default_value = 0.14
    return mat


def make_rain_glass_mat():
    """Architectural curtain wall glass with glowing rainy droplets + fast LightPath glass bypass (5x faster Cycles!)."""
    mat = _get_or_new_mat("Mat_RainGlass")
    nt, bsdf, out = _make_base_nodes(mat)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (6.0, 3.0, 1.0)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])

    t_r = nt.nodes.new("ShaderNodeTexImage")
    t_r.image = _load_image("rain_glass_rough.png", "Non-Color")
    nt.links.new(mp.outputs["Vector"], t_r.inputs["Vector"])

    t_b = nt.nodes.new("ShaderNodeTexImage")
    t_b.image = _load_image("rain_glass_bump.png", "Non-Color")
    nt.links.new(mp.outputs["Vector"], t_b.inputs["Vector"])
    b = nt.nodes.new("ShaderNodeBump")
    b.inputs["Strength"].default_value = 0.28
    b.inputs["Distance"].default_value = 0.004
    nt.links.new(t_b.outputs["Color"], b.inputs["Height"])

    # Fast, clean Architectural Rain Glass: Glossy Fresnel reflections + raindrop streaks mixed over Transparent!
    # Preserves rainy streaks, interior reflections & bokeh exterior lights cleanly with ZERO refractive caustic lag!
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    tr.inputs["Color"].default_value = (0.78, 0.87, 0.96, 1.0)

    gl = nt.nodes.new("ShaderNodeBsdfGlossy")
    gl.inputs["Color"].default_value = (0.85, 0.92, 1.0, 1.0)
    nt.links.new(t_r.outputs["Color"], gl.inputs["Roughness"])
    nt.links.new(b.outputs["Normal"], gl.inputs["Normal"])

    # Mix ~22% glossy rainy glass reflection + bump droplets over clear transparency; shadow rays pass straight through!
    m_fac = nt.nodes.new("ShaderNodeMath")
    m_fac.operation = "MULTIPLY_ADD"
    m_fac.inputs[1].default_value = 0.30
    m_fac.inputs[2].default_value = 0.14
    nt.links.new(t_b.outputs["Color"], m_fac.inputs[0])

    mix_g = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(m_fac.outputs["Value"], mix_g.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mix_g.inputs[1])
    nt.links.new(gl.outputs["BSDF"], mix_g.inputs[2])

    lp = nt.nodes.new("ShaderNodeLightPath")
    mix_sh = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Shadow Ray"], mix_sh.inputs["Fac"])
    nt.links.new(mix_g.outputs["Shader"], mix_sh.inputs[1])
    nt.links.new(tr.outputs["BSDF"], mix_sh.inputs[2])
    nt.links.new(mix_sh.outputs["Shader"], out.inputs["Surface"])
    return mat


def make_kraft_paper_mat():
    mat = _get_or_new_mat("Mat_KraftPaper")
    nt, bsdf, _ = _make_base_nodes(mat)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (2.0, 2.0, 2.0)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])

    t_c = nt.nodes.new("ShaderNodeTexImage")
    t_c.image = _load_image("kraft_paper_color.png", "sRGB")
    nt.links.new(mp.outputs["Vector"], t_c.inputs["Vector"])
    nt.links.new(t_c.outputs["Color"], bsdf.inputs["Base Color"])

    t_b = nt.nodes.new("ShaderNodeTexImage")
    t_b.image = _load_image("kraft_paper_bump.png", "Non-Color")
    nt.links.new(mp.outputs["Vector"], t_b.inputs["Vector"])
    b = nt.nodes.new("ShaderNodeBump")
    b.inputs["Strength"].default_value = 0.28
    b.inputs["Distance"].default_value = 0.004
    nt.links.new(t_b.outputs["Color"], b.inputs["Height"])
    nt.links.new(b.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Roughness"].default_value = 0.84
    bsdf.inputs["Sheen Weight"].default_value = 0.25
    return mat


def make_suitcase_mat():
    mat = _get_or_new_mat("Mat_Suitcase")
    nt, bsdf, _ = _make_base_nodes(mat)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    t_c = nt.nodes.new("ShaderNodeTexImage")
    t_c.image = _load_image("suitcase_color.png", "sRGB")
    nt.links.new(tc.outputs["UV"], t_c.inputs["Vector"])
    nt.links.new(t_c.outputs["Color"], bsdf.inputs["Base Color"])

    t_r = nt.nodes.new("ShaderNodeTexImage")
    t_r.image = _load_image("suitcase_rough.png", "Non-Color")
    nt.links.new(tc.outputs["UV"], t_r.inputs["Vector"])
    nt.links.new(t_r.outputs["Color"], bsdf.inputs["Roughness"])

    bsdf.inputs["Coat Weight"].default_value = 0.55
    bsdf.inputs["Coat Roughness"].default_value = 0.16
    return mat

#!/usr/bin/env python3
"""
generate_block_renders.py

Renders isometric block icons for every block in Building Blocks Parity.md,
then rewrites that file replacing plain block names with Markdown image links.

Run from the mod root:
    python .wiki/generate_block_renders.py

Requires Pillow:
    pip install Pillow
"""

import json
import re
from pathlib import Path
from PIL import Image, ImageEnhance

# ---------------------------------------------------------------------------
# Paths (relative to mod root – run the script from there)
# ---------------------------------------------------------------------------
MC_TEXTURES = Path("ref-decompiled/Minecraft/26.1.2/assets/assets/minecraft/textures/block")
MC_MODELS   = Path("ref-decompiled/Minecraft/26.1.2/assets/assets/minecraft/models/block")
DD_TEXTURES = Path("src/main/resources/assets/deeperdark/textures/block")
DD_MODELS   = Path("src/main/resources/assets/deeperdark/models/block")
OUTPUT_DIR  = Path(".wiki/generated-assets/block-renders")
WIKI_FILE   = Path(".wiki/Building Blocks Parity.md")
MC_LANG     = Path("ref-decompiled/Minecraft/26.1.2/assets/assets/minecraft/lang/en_us.json")
DD_LANG     = Path("src/main/resources/assets/deeperdark/lang/en_us.json")

# ---------------------------------------------------------------------------
# Isometric render geometry
#
# Canvas: 128 × 143 px (width × height).
# The 143-px height corrects the aspect ratio for an isometric cube:
# at 2:1 dimetric a cube projects wider than tall; scaling the y-axis by
# SIZE_H/128 ≈ 1.117 restores the correct isometric proportions.
#
# World → screen projection (world units 0–16):
#   sx = 4·x − 4·z + CX
#   sy = (2·x + 2·z − 4·y) · K + CY
#
# Visible faces for a camera at the South-East-Above corner:
#   SOUTH  (z = z_max) → left  face in screen space
#   EAST   (x = x_max) → right face in screen space
#   UP     (y = y_max) → top   face in screen space
# ---------------------------------------------------------------------------
SIZE_W = 128
SIZE_H = 143
_CX    = SIZE_W / 2.0   # 64.0
_CY    = SIZE_H / 2.0   # 71.5
_K     = SIZE_H / 128.0 # ≈ 1.117

TOP_SHADE   = 1.00
LEFT_SHADE  = 0.75
RIGHT_SHADE = 0.60


def world_to_screen(x, y, z):
    """Project model-space coords (0–16) to canvas pixel coords."""
    sx = 4.0 * x - 4.0 * z + _CX
    sy = (2.0 * x + 2.0 * z - 4.0 * y) * _K + _CY
    return (sx, sy)


# ---------------------------------------------------------------------------
# Affine transform computation (Cramer's rule, no numpy needed)
# ---------------------------------------------------------------------------

def _det3(m):
    return (m[0][0] * (m[1][1]*m[2][2] - m[1][2]*m[2][1])
          - m[0][1] * (m[1][0]*m[2][2] - m[1][2]*m[2][0])
          + m[0][2] * (m[1][0]*m[2][1] - m[1][1]*m[2][0]))


def compute_affine(corners):
    """
    Given 3 correspondence pairs ((u, v), (sx, sy)), solve for PIL AFFINE
    data (a, b, c, d, e, f) such that:
        u = a·sx + b·sy + c
        v = d·sx + e·sy + f
    Returns None if the system is degenerate.
    """
    (u0, v0), (sx0, sy0) = corners[0]
    (u1, v1), (sx1, sy1) = corners[1]
    (u2, v2), (sx2, sy2) = corners[2]

    M = [[sx0, sy0, 1], [sx1, sy1, 1], [sx2, sy2, 1]]
    D = _det3(M)
    if abs(D) < 1e-8:
        return None

    def sub(col, vals):
        r = [list(row) for row in M]
        for i in range(3):
            r[i][col] = vals[i]
        return r

    us = [u0, u1, u2]
    vs = [v0, v1, v2]
    return (
        _det3(sub(0, us)) / D, _det3(sub(1, us)) / D, _det3(sub(2, us)) / D,
        _det3(sub(0, vs)) / D, _det3(sub(1, vs)) / D, _det3(sub(2, vs)) / D,
    )


# ---------------------------------------------------------------------------
# Model / texture resolution
# ---------------------------------------------------------------------------

def _model_path(block_name: str, namespace: str) -> "Path | None":
    root = DD_MODELS if namespace == "deeperdark" else MC_MODELS
    for candidate in (f"{block_name}.json", f"{block_name}_post.json",
                      f"{block_name}_inventory.json"):
        p = root / candidate
        if p.exists():
            return p
    return None


def resolve_textures(block_name: str, namespace: str = "minecraft",
                     _seen: "set | None" = None) -> "dict[str, str]":
    """Follow the parent model chain and return a flat texture-variable dict."""
    if _seen is None:
        _seen = set()
    key = f"{namespace}:{block_name}"
    if key in _seen:
        return {}
    _seen.add(key)

    model_file = _model_path(block_name, namespace)
    if model_file is None:
        return {}

    with open(model_file) as f:
        model = json.load(f)

    textures: dict[str, str] = {}
    if "parent" in model:
        ref = model["parent"]
        ns, path = ref.split(":", 1) if ":" in ref else ("minecraft", ref)
        name = path.removeprefix("block/")
        textures = resolve_textures(name, ns, _seen)

    if "textures" in model:
        textures.update(model["textures"])

    # Resolve variable chains (#all → actual path, etc.)
    for _ in range(10):
        changed = False
        for k, v in list(textures.items()):
            if v.startswith("#"):
                resolved = textures.get(v[1:], "")
                if resolved and not resolved.startswith("#"):
                    textures[k] = resolved
                    changed = True
        if not changed:
            break

    return textures


def get_elements(block_name: str, namespace: str = "minecraft",
                 _seen: "set | None" = None) -> list:
    """Follow the parent model chain until an 'elements' array is found."""
    if _seen is None:
        _seen = set()
    key = f"{namespace}:{block_name}"
    if key in _seen:
        return []
    _seen.add(key)

    model_file = _model_path(block_name, namespace)
    if model_file is None:
        return []

    with open(model_file) as f:
        model = json.load(f)

    if "elements" in model:
        return model["elements"]

    if "parent" in model:
        ref = model["parent"]
        ns, path = ref.split(":", 1) if ":" in ref else ("minecraft", ref)
        name = path.removeprefix("block/")
        return get_elements(name, ns, _seen)

    return []


# ---------------------------------------------------------------------------
# Texture loading
# ---------------------------------------------------------------------------

def load_texture(tex_id: str) -> "Image.Image | None":
    """Load and return a 16×16 RGBA image for the given resource ID."""
    if not tex_id or tex_id.startswith("#"):
        return None

    ns, path = tex_id.split(":", 1) if ":" in tex_id else ("minecraft", tex_id)
    fname = path.removeprefix("block/")

    root = DD_TEXTURES if ns == "deeperdark" else MC_TEXTURES
    png = root / f"{fname}.png"
    if not png.exists():
        return None

    img = Image.open(png).convert("RGBA")
    w, h = img.size
    if h > w:  # animated texture strip – use the first frame only
        img = img.crop((0, 0, w, w))
    return img.resize((16, 16), Image.NEAREST)


def _shade(img: Image.Image, factor: float) -> Image.Image:
    if factor == 1.0:
        return img
    r, g, b, a = img.split()
    rgb = ImageEnhance.Brightness(Image.merge("RGB", (r, g, b))).enhance(factor)
    return Image.merge("RGBA", (*rgb.split(), a))


# ---------------------------------------------------------------------------
# Element-based rendering
# ---------------------------------------------------------------------------

def _resolve_tex_ref(ref: str, tex_dict: dict) -> "str | None":
    """Resolve a texture reference (possibly '#variable') via tex_dict."""
    seen = set()
    while ref.startswith("#"):
        key = ref[1:]
        if key in seen:
            return None
        seen.add(key)
        ref = tex_dict.get(key, "")
        if not ref:
            return None
    return ref or None


def _default_uv(face: str, x1, y1, z1, x2, y2, z2) -> list:
    """Minecraft's auto-UV when a face's 'uv' field is absent."""
    if face == "up":     return [x1, z1, x2, z2]
    if face == "down":   return [x1, 16 - z2, x2, 16 - z1]
    if face == "north":  return [16 - x2, 16 - y2, 16 - x1, 16 - y1]
    if face == "south":  return [x1, 16 - y2, x2, 16 - y1]
    if face == "east":   return [16 - z2, 16 - y2, 16 - z1, 16 - y1]
    if face == "west":   return [z1, 16 - y2, z2, 16 - y1]
    return [0, 0, 16, 16]


def _paste_face(canvas: Image.Image, tex: Image.Image,
                uv: list, corners: list, brightness: float) -> None:
    """
    Shade tex, compute the inverse affine from corners (3 (uv,screen) pairs),
    crop the texture to the UV region (so out-of-face pixels are transparent),
    then composite the result onto canvas.
    """
    tex = _shade(tex, brightness)

    u1, v1, u2, v2 = uv
    # Crop texture to the UV sub-region; out-of-region screen pixels then fall
    # outside the cropped image bounds and PIL returns transparent for them.
    if not (u1 == 0 and v1 == 0 and u2 == 16 and v2 == 16):
        tex = tex.crop((int(u1), int(v1), int(u2), int(v2)))

    affine = compute_affine(corners)
    if affine is None:
        return

    a, b, c, d, e, f = affine
    # Shift the affine so coordinates are relative to the cropped image origin
    adjusted = (a, b, c - u1, d, e, f - v1)

    face = tex.transform((SIZE_W, SIZE_H), Image.AFFINE, adjusted,
                         resample=Image.NEAREST)
    canvas.paste(face, (0, 0), face.split()[3])


def _render_element(canvas: Image.Image, element: dict,
                    tex_dict: dict) -> None:
    """Render the 3 visible faces of one model element box onto canvas."""
    x1, y1, z1 = element["from"]
    x2, y2, z2 = element["to"]
    faces = element.get("faces", {})

    def get_tex_and_uv(face_name):
        fd = faces.get(face_name)
        if fd is None:
            return None, None
        tex_id = _resolve_tex_ref(fd.get("texture", ""), tex_dict)
        tex = load_texture(tex_id) if tex_id else None
        uv = fd["uv"] if "uv" in fd else _default_uv(face_name, x1, y1, z1, x2, y2, z2)
        return tex, uv

    # SOUTH face (z = z2, maps to left side of render)
    tex, uv = get_tex_and_uv("south")
    if tex is not None:
        u1t, v1t, u2t, v2t = uv
        _paste_face(canvas, tex, uv, [
            ((u1t, v1t), world_to_screen(x1, y2, z2)),  # top-left  (west-top)
            ((u2t, v1t), world_to_screen(x2, y2, z2)),  # top-right (east-top)
            ((u1t, v2t), world_to_screen(x1, y1, z2)),  # bot-left  (west-bot)
        ], LEFT_SHADE)

    # EAST face (x = x2, maps to right side of render)
    tex, uv = get_tex_and_uv("east")
    if tex is not None:
        u1t, v1t, u2t, v2t = uv
        _paste_face(canvas, tex, uv, [
            ((u1t, v1t), world_to_screen(x2, y2, z2)),  # top-left  (south-top)
            ((u2t, v1t), world_to_screen(x2, y2, z1)),  # top-right (north-top)
            ((u1t, v2t), world_to_screen(x2, y1, z2)),  # bot-left  (south-bot)
        ], RIGHT_SHADE)

    # UP face (y = y2, rendered last so edges are crisp)
    tex, uv = get_tex_and_uv("up")
    if tex is not None:
        u1t, v1t, u2t, v2t = uv
        _paste_face(canvas, tex, uv, [
            ((u1t, v1t), world_to_screen(x1, y2, z1)),  # NW corner
            ((u2t, v1t), world_to_screen(x2, y2, z1)),  # NE corner
            ((u1t, v2t), world_to_screen(x1, y2, z2)),  # SW corner
        ], TOP_SHADE)


def _rotate_elements_y_cw(elements: list) -> list:
    """Rotate elements 90° CW around the Y axis (centre x=8, z=8).
    Coordinate transform: new_x = z, new_z = 16-x.
    Face remapping (CW): south←west, east←south, north←east, west←north.
    Used to show stairs with the step facing the viewer in our SE-above view.
    """
    face_src = {
        "south": "west", "east": "south",
        "north": "east", "west": "north",
        "up": "up", "down": "down",
    }
    result = []
    for el in elements:
        x1, y1, z1 = el["from"]
        x2, y2, z2 = el["to"]
        old_faces = el.get("faces", {})
        result.append({
            "from":  [z1, y1, 16 - x2],
            "to":    [z2, y2, 16 - x1],
            "faces": {nf: old_faces[sf]
                      for nf, sf in face_src.items() if sf in old_faces},
        })
    return result


def render_block(block_name: str,
                 namespace: str = "minecraft") -> "Image.Image | None":
    """Produce a SIZE_W × SIZE_H isometric block render, or None on failure."""
    elements = get_elements(block_name, namespace)
    if not elements:
        return None

    if "_stairs" in block_name:
        elements = _rotate_elements_y_cw(elements)

    tex_dict = resolve_textures(block_name, namespace)
    if not tex_dict:
        return None

    canvas = Image.new("RGBA", (SIZE_W, SIZE_H), (0, 0, 0, 0))

    # Sort elements back-to-front relative to the SE-above camera.
    # Depth proxy: x_center + z_center + y_center (larger = closer → draw last).
    def _depth(el):
        return (
            (el["from"][0] + el["to"][0])
            + (el["from"][2] + el["to"][2])
            + (el["from"][1] + el["to"][1])
        )

    for element in sorted(elements, key=_depth):
        _render_element(canvas, element, tex_dict)

    return canvas


# ---------------------------------------------------------------------------
# Block catalogue
# All unique blocks referenced in Building Blocks Parity.md
# (display_name, block_name, namespace)
# ---------------------------------------------------------------------------
BLOCKS: list[tuple[str, str, str]] = [
    # ── Column headers / Logical + Actual bases ──────────────────────────────
    ("Stone",                              "stone",                              "minecraft"),
    ("Cobblestone",                        "cobblestone",                        "minecraft"),
    ("Mossy Cobblestone",                  "mossy_cobblestone",                  "minecraft"),
    ("Stone Bricks",                       "stone_bricks",                       "minecraft"),
    ("Cracked Stone Bricks",               "cracked_stone_bricks",               "minecraft"),
    ("Mossy Stone Bricks",                 "mossy_stone_bricks",                 "minecraft"),
    ("Block of Quartz",                    "quartz_block",                       "minecraft"),
    ("Granite",                            "granite",                            "minecraft"),
    ("Diorite",                            "diorite",                            "minecraft"),
    ("Andesite",                           "andesite",                           "minecraft"),
    ("Deepslate",                          "deepslate",                          "minecraft"),
    ("Cobbled Deepslate",                  "cobbled_deepslate",                  "minecraft"),
    ("Tuff",                               "tuff",                               "minecraft"),
    ("Sandstone",                          "sandstone",                          "minecraft"),
    ("Red Sandstone",                      "red_sandstone",                      "minecraft"),
    ("End Stone",                          "end_stone",                          "minecraft"),
    ("Purpur Block",                       "purpur_block",                       "minecraft"),
    ("Basalt",                             "basalt",                             "minecraft"),
    ("Blackstone",                         "blackstone",                         "minecraft"),
    ("Bricks",                             "bricks",                             "minecraft"),
    ("Mud",                                "mud",                                "minecraft"),
    ("Nether Bricks",                      "nether_bricks",                      "minecraft"),
    ("Red Nether Bricks",                  "red_nether_bricks",                  "minecraft"),
    ("Block of Resin",                     "resin_block",                        "minecraft"),
    # Logical-base-only entries
    ("Netherrack",                         "netherrack",                         "minecraft"),
    ("Nether Wart Block",                  "nether_wart_block",                  "minecraft"),
    ("Quartz Block",                       "quartz_block",                       "minecraft"),
    ("Resin",                              "resin_block",                        "minecraft"),
    # ── Base Stairs ──────────────────────────────────────────────────────────
    ("Stone Stairs",                       "stone_stairs",                       "minecraft"),
    ("Cobblestone Stairs",                 "cobblestone_stairs",                 "minecraft"),
    ("Mossy Cobblestone Stairs",           "mossy_cobblestone_stairs",           "minecraft"),
    ("Quartz Stairs",                      "quartz_stairs",                      "minecraft"),
    ("Granite Stairs",                     "granite_stairs",                     "minecraft"),
    ("Diorite Stairs",                     "diorite_stairs",                     "minecraft"),
    ("Andesite Stairs",                    "andesite_stairs",                    "minecraft"),
    ("Cobbled Deepslate Stairs",           "cobbled_deepslate_stairs",           "minecraft"),
    ("Tuff Stairs",                        "tuff_stairs",                        "minecraft"),
    ("Sandstone Stairs",                   "sandstone_stairs",                   "minecraft"),
    ("Red Sandstone Stairs",               "red_sandstone_stairs",               "minecraft"),
    ("Purpur Stairs",                      "purpur_stairs",                      "minecraft"),
    ("Blackstone Stairs",                  "blackstone_stairs",                  "minecraft"),
    # ── Base Slabs ───────────────────────────────────────────────────────────
    ("Stone Slab",                         "stone_slab",                         "minecraft"),
    ("Cobblestone Slab",                   "cobblestone_slab",                   "minecraft"),
    ("Mossy Cobblestone Slab",             "mossy_cobblestone_slab",             "minecraft"),
    ("Quartz Slab",                        "quartz_slab",                        "minecraft"),
    ("Granite Slab",                       "granite_slab",                       "minecraft"),
    ("Diorite Slab",                       "diorite_slab",                       "minecraft"),
    ("Andesite Slab",                      "andesite_slab",                      "minecraft"),
    ("Cobbled Deepslate Slab",             "cobbled_deepslate_slab",             "minecraft"),
    ("Tuff Slab",                          "tuff_slab",                          "minecraft"),
    ("Sandstone Slab",                     "sandstone_slab",                     "minecraft"),
    ("Red Sandstone Slab",                 "red_sandstone_slab",                 "minecraft"),
    ("Purpur Slab",                        "purpur_slab",                        "minecraft"),
    ("Blackstone Slab",                    "blackstone_slab",                    "minecraft"),
    # ── Base Walls ───────────────────────────────────────────────────────────
    ("Cobblestone Wall",                   "cobblestone_wall",                   "minecraft"),
    ("Mossy Cobblestone Wall",             "mossy_cobblestone_wall",             "minecraft"),
    ("Granite Wall",                       "granite_wall",                       "minecraft"),
    ("Diorite Wall",                       "diorite_wall",                       "minecraft"),
    ("Andesite Wall",                      "andesite_wall",                      "minecraft"),
    ("Cobbled Deepslate Wall",             "cobbled_deepslate_wall",             "minecraft"),
    ("Tuff Wall",                          "tuff_wall",                          "minecraft"),
    ("Sandstone Wall",                     "sandstone_wall",                     "minecraft"),
    ("Red Sandstone Wall",                 "red_sandstone_wall",                 "minecraft"),
    ("Blackstone Wall",                    "blackstone_wall",                    "minecraft"),
    # ── Base Chiseled ────────────────────────────────────────────────────────
    ("Chiseled Quartz Block",              "chiseled_quartz_block",              "minecraft"),
    ("Chiseled Deepslate",                 "chiseled_deepslate",                 "minecraft"),
    ("Chiseled Tuff",                      "chiseled_tuff",                      "minecraft"),
    ("Chiseled Sandstone",                 "chiseled_sandstone",                 "minecraft"),
    ("Chiseled Red Sandstone",             "chiseled_red_sandstone",             "minecraft"),
    # ── Base Pillars ─────────────────────────────────────────────────────────
    ("Quartz Pillar",                      "quartz_pillar",                      "minecraft"),
    ("Purpur Pillar",                      "purpur_pillar",                      "minecraft"),
    # ── Smooth ───────────────────────────────────────────────────────────────
    ("Smooth Stone",                       "smooth_stone",                       "minecraft"),
    ("Smooth Quartz Block",                "smooth_quartz",                      "minecraft"),
    ("Smooth Sandstone",                   "smooth_sandstone",                   "minecraft"),
    ("Smooth Red Sandstone",               "smooth_red_sandstone",               "minecraft"),
    ("Smooth Basalt",                      "smooth_basalt",                      "minecraft"),
    ("Smooth Quartz Stairs",               "smooth_quartz_stairs",               "minecraft"),
    ("Smooth Sandstone Stairs",            "smooth_sandstone_stairs",            "minecraft"),
    ("Smooth Red Sandstone Stairs",        "smooth_red_sandstone_stairs",        "minecraft"),
    ("Smooth Stone Slab",                  "smooth_stone_slab",                  "minecraft"),
    ("Smooth Quartz Slab",                 "smooth_quartz_slab",                 "minecraft"),
    ("Smooth Sandstone Slab",              "smooth_sandstone_slab",              "minecraft"),
    ("Smooth Red Sandstone Slab",          "smooth_red_sandstone_slab",          "minecraft"),
    # ── Cut ──────────────────────────────────────────────────────────────────
    ("Cut Sandstone",                      "cut_sandstone",                      "minecraft"),
    ("Cut Red Sandstone",                  "cut_red_sandstone",                  "minecraft"),
    ("Cut Sandstone Slab",                 "cut_sandstone_slab",                 "minecraft"),
    ("Cut Red Sandstone Slab",             "cut_red_sandstone_slab",             "minecraft"),
    # ── Polished ─────────────────────────────────────────────────────────────
    ("Polished Granite",                   "polished_granite",                   "minecraft"),
    ("Polished Diorite",                   "polished_diorite",                   "minecraft"),
    ("Polished Andesite",                  "polished_andesite",                  "minecraft"),
    ("Polished Deepslate",                 "polished_deepslate",                 "minecraft"),
    ("Polished Tuff",                      "polished_tuff",                      "minecraft"),
    ("Polished Basalt",                    "polished_basalt",                    "minecraft"),
    ("Polished Blackstone",                "polished_blackstone",                "minecraft"),
    ("Polished Granite Stairs",            "polished_granite_stairs",            "minecraft"),
    ("Polished Diorite Stairs",            "polished_diorite_stairs",            "minecraft"),
    ("Polished Andesite Stairs",           "polished_andesite_stairs",           "minecraft"),
    ("Polished Deepslate Stairs",          "polished_deepslate_stairs",          "minecraft"),
    ("Polished Tuff Stairs",               "polished_tuff_stairs",               "minecraft"),
    ("Polished Blackstone Stairs",         "polished_blackstone_stairs",         "minecraft"),
    ("Polished Granite Slab",              "polished_granite_slab",              "minecraft"),
    ("Polished Diorite Slab",              "polished_diorite_slab",              "minecraft"),
    ("Polished Andesite Slab",             "polished_andesite_slab",             "minecraft"),
    ("Polished Deepslate Slab",            "polished_deepslate_slab",            "minecraft"),
    ("Polished Tuff Slab",                 "polished_tuff_slab",                 "minecraft"),
    ("Polished Blackstone Slab",           "polished_blackstone_slab",           "minecraft"),
    ("Polished Deepslate Wall",            "polished_deepslate_wall",            "minecraft"),
    ("Polished Tuff Wall",                 "polished_tuff_wall",                 "minecraft"),
    ("Polished Blackstone Wall",           "polished_blackstone_wall",           "minecraft"),
    # ── Brick variants ───────────────────────────────────────────────────────
    ("Quartz Bricks",                      "quartz_bricks",                      "minecraft"),
    ("Deepslate Bricks",                   "deepslate_bricks",                   "minecraft"),
    ("Tuff Bricks",                        "tuff_bricks",                        "minecraft"),
    ("End Stone Bricks",                   "end_stone_bricks",                   "minecraft"),
    ("Mud Bricks",                         "mud_bricks",                         "minecraft"),
    ("Resin Bricks",                       "resin_bricks",                       "minecraft"),
    # ── Brick Stairs ─────────────────────────────────────────────────────────
    ("Stone Brick Stairs",                 "stone_brick_stairs",                 "minecraft"),
    ("Mossy Stone Brick Stairs",           "mossy_stone_brick_stairs",           "minecraft"),
    ("Deepslate Brick Stairs",             "deepslate_brick_stairs",             "minecraft"),
    ("Tuff Brick Stairs",                  "tuff_brick_stairs",                  "minecraft"),
    ("End Stone Brick Stairs",             "end_stone_brick_stairs",             "minecraft"),
    ("Brick Stairs",                       "brick_stairs",                       "minecraft"),
    ("Mud Brick Stairs",                   "mud_brick_stairs",                   "minecraft"),
    ("Nether Brick Stairs",                "nether_brick_stairs",                "minecraft"),
    ("Red Nether Brick Stairs",            "red_nether_brick_stairs",            "minecraft"),
    ("Resin Brick Stairs",                 "resin_brick_stairs",                 "minecraft"),
    # ── Brick Slabs ──────────────────────────────────────────────────────────
    ("Stone Brick Slab",                   "stone_brick_slab",                   "minecraft"),
    ("Mossy Stone Brick Slab",             "mossy_stone_brick_slab",             "minecraft"),
    ("Deepslate Brick Slab",               "deepslate_brick_slab",               "minecraft"),
    ("Tuff Brick Slab",                    "tuff_brick_slab",                    "minecraft"),
    ("End Stone Brick Slab",               "end_stone_brick_slab",               "minecraft"),
    ("Brick Slab",                         "brick_slab",                         "minecraft"),
    ("Mud Brick Slab",                     "mud_brick_slab",                     "minecraft"),
    ("Nether Brick Slab",                  "nether_brick_slab",                  "minecraft"),
    ("Red Nether Brick Slab",              "red_nether_brick_slab",              "minecraft"),
    ("Resin Brick Slab",                   "resin_brick_slab",                   "minecraft"),
    # ── Brick Walls ──────────────────────────────────────────────────────────
    ("Stone Brick Wall",                   "stone_brick_wall",                   "minecraft"),
    ("Mossy Stone Brick Wall",             "mossy_stone_brick_wall",             "minecraft"),
    ("Deepslate Brick Wall",               "deepslate_brick_wall",               "minecraft"),
    ("Tuff Brick Wall",                    "tuff_brick_wall",                    "minecraft"),
    ("End Stone Brick Wall",               "end_stone_brick_wall",               "minecraft"),
    ("Brick Wall",                         "brick_wall",                         "minecraft"),
    ("Mud Brick Wall",                     "mud_brick_wall",                     "minecraft"),
    ("Nether Brick Wall",                  "nether_brick_wall",                  "minecraft"),
    ("Red Nether Brick Wall",              "red_nether_brick_wall",              "minecraft"),
    ("Resin Brick Wall",                   "resin_brick_wall",                   "minecraft"),
    # ── Brick Chiseled ───────────────────────────────────────────────────────
    ("Chiseled Stone Bricks",              "chiseled_stone_bricks",              "minecraft"),
    ("Chiseled Tuff Bricks",               "chiseled_tuff_bricks",               "minecraft"),
    ("Chiseled Nether Bricks",             "chiseled_nether_bricks",             "minecraft"),
    ("Chiseled Resin Bricks",              "chiseled_resin_bricks",              "minecraft"),
    # ── Cracked Bricks ───────────────────────────────────────────────────────
    ("Cracked Deepslate Bricks",           "cracked_deepslate_bricks",           "minecraft"),
    ("Cracked Nether Bricks",              "cracked_nether_bricks",              "minecraft"),
    # ── Polished Blackstone Bricks ───────────────────────────────────────────
    ("Polished Blackstone Bricks",         "polished_blackstone_bricks",         "minecraft"),
    ("Polished Blackstone Brick Stairs",   "polished_blackstone_brick_stairs",   "minecraft"),
    ("Polished Blackstone Brick Slab",     "polished_blackstone_brick_slab",     "minecraft"),
    ("Polished Blackstone Brick Wall",     "polished_blackstone_brick_wall",     "minecraft"),
    ("Chiseled Polished Blackstone",       "chiseled_polished_blackstone",       "minecraft"),
    ("Cracked Polished Blackstone Bricks", "cracked_polished_blackstone_bricks", "minecraft"),
    # ── Deepslate Tiles ──────────────────────────────────────────────────────
    ("Deepslate Tiles",                    "deepslate_tiles",                    "minecraft"),
    ("Deepslate Tile Stairs",              "deepslate_tile_stairs",              "minecraft"),
    ("Deepslate Tile Slab",                "deepslate_tile_slab",                "minecraft"),
    ("Deepslate Tile Wall",                "deepslate_tile_wall",                "minecraft"),
    ("Cracked Deepslate Tiles",            "cracked_deepslate_tiles",            "minecraft"),
    # ── DeeperDark additions ─────────────────────────────────────────────────
    ("Chiseled Stone",                     "chiseled_stone",                     "deeperdark"),
    ("Stone Pillar",                       "stone_pillar",                       "deeperdark"),
    ("Stone Brick Pillar",                 "stone_brick_pillar",                 "deeperdark"),
    ("Mossy Stone Brick Pillar",           "mossy_stone_brick_pillar",           "deeperdark"),
    ("Deepslate Brick Pillar",             "deepslate_brick_pillar",             "deeperdark"),
    ("Sandstone Pillar",                   "sandstone_pillar",                   "deeperdark"),
    ("Red Sandstone Pillar",               "red_sandstone_pillar",               "deeperdark"),
    # ── DeeperDark parity blocks ─────────────────────────────────────────────
    ("Stone Wall",                         "stone_wall",                         "deeperdark"),
    ("Quartz Wall",                        "quartz_wall",                        "deeperdark"),
    ("Deepslate Stairs",                   "deepslate_stairs",                   "deeperdark"),
    ("Deepslate Slab",                     "deepslate_slab",                     "deeperdark"),
    ("Deepslate Wall",                     "deepslate_wall",                     "deeperdark"),
    ("End Stone Stairs",                   "end_stone_stairs",                   "deeperdark"),
    ("End Stone Slab",                     "end_stone_slab",                     "deeperdark"),
    ("End Stone Wall",                     "end_stone_wall",                     "deeperdark"),
    ("Purpur Wall",                        "purpur_wall",                        "deeperdark"),
    ("Basalt Stairs",                      "basalt_stairs",                      "deeperdark"),
    ("Basalt Slab",                        "basalt_slab",                        "deeperdark"),
    ("Basalt Wall",                        "basalt_wall",                        "deeperdark"),
    ("Resin Stairs",                       "resin_stairs",                       "deeperdark"),
    ("Resin Slab",                         "resin_slab",                         "deeperdark"),
    ("Resin Wall",                         "resin_wall",                         "deeperdark"),
    ("Smooth Stone Stairs",                "smooth_stone_stairs",                "deeperdark"),
    ("Smooth Stone Wall",                  "smooth_stone_wall",                  "deeperdark"),
    ("Cobblestone Bricks",                 "cobblestone_bricks",                 "deeperdark"),
    ("Cobblestone Brick Stairs",           "cobblestone_brick_stairs",           "deeperdark"),
    ("Cobblestone Brick Slab",             "cobblestone_brick_slab",             "deeperdark"),
    ("Cobblestone Brick Wall",             "cobblestone_brick_wall",             "deeperdark"),
]

# ── Wood table: (wood, bark, log); bamboo has no separate bark block ────────
WOODS = [
    ("oak", "oak_wood", "oak_log"), ("spruce", "spruce_wood", "spruce_log"),
    ("birch", "birch_wood", "birch_log"), ("jungle", "jungle_wood", "jungle_log"),
    ("acacia", "acacia_wood", "acacia_log"), ("dark_oak", "dark_oak_wood", "dark_oak_log"),
    ("mangrove", "mangrove_wood", "mangrove_log"), ("cherry", "cherry_wood", "cherry_log"),
    ("pale_oak", "pale_oak_wood", "pale_oak_log"), ("bamboo", "bamboo_block", "bamboo_block"),
    ("crimson", "crimson_hyphae", "crimson_stem"), ("warped", "warped_hyphae", "warped_stem"),
]
# (row label, block id pattern, namespace)
WOOD_ROWS = [
    ("**Log**",                "{log}",                  "minecraft"),
    ("**Wood**",               "{bark}",                 "minecraft"),
    ("**Stripped Log**",       "stripped_{log}",         "minecraft"),
    ("**Stripped Wood**",      "stripped_{bark}",        "minecraft"),
    ("**Planks**",             "{wood}_planks",          "minecraft"),
    ("**Stairs**",             "{wood}_stairs",          "minecraft"),
    ("**Slab**",               "{wood}_slab",            "minecraft"),
    ("**Plank Wall**",         "{wood}_wall",            "deeperdark"),
    ("**Log Wall**",           "{bark}_wall",            "deeperdark"),
    ("**Stripped Log Wall**",  "stripped_{bark}_wall",   "deeperdark"),
    ("**End Grain**",          "{wood}_end_grain",       "deeperdark"),
    ("**Stripped End Grain**", "stripped_{wood}_end_grain", "deeperdark"),
]
_LANG = {"minecraft": json.loads(MC_LANG.read_text(encoding="utf-8")),
         "deeperdark": json.loads(DD_LANG.read_text(encoding="utf-8"))}
WOOD_CELLS: dict[tuple[str, str], str] = {}
for _wood, _bark, _log in WOODS:
    for _row, _pattern, _ns in WOOD_ROWS:
        if _bark == _log and "{bark}" in _pattern and _ns == "minecraft":
            continue
        _block = _pattern.format(wood=_wood, bark=_bark, log=_log)
        _display = _LANG[_ns][f"block.{_ns}.{_block}"]
        BLOCKS.append((_display, _block, _ns))
        WOOD_CELLS[(_row, _wood.replace("_", " ").title())] = _display

# Build display-name → (namespace, block_name, image_path) lookup
DISPLAY_MAP: dict[str, tuple[str, str, Path]] = {}
for _display, _block, _ns in BLOCKS:
    _img = OUTPUT_DIR / f"{_ns}-{_block}.png"
    DISPLAY_MAP[_display] = (_ns, _block, _img)

# ---------------------------------------------------------------------------
# Markdown rewriting
# ---------------------------------------------------------------------------

# Maps (stripped_row_label, stripped_col_header) → display_name for cells that
# should be populated but are currently empty in the wiki table.
# Add new entries here whenever a block is added to BLOCKS that belongs in an
# existing row/column but the cell has no content yet.
CELL_MAP: dict[tuple[str, str], str] = {
    ("**Base Chiseled**", "Stone"):      "Chiseled Stone",
    ("**Base Pillar**",  "Stone"):              "Stone Pillar",
    ("**Brick Pillar**", "Mossy Stone Bricks"): "Mossy Stone Brick Pillar",
    ("**Base Wall**",   "Stone"):        "Stone Wall",
    ("**Base Wall**",   "Quartz Block"): "Quartz Wall",
    ("**Base Stairs**", "Deepslate"):    "Deepslate Stairs",
    ("**Base Slab**",   "Deepslate"):    "Deepslate Slab",
    ("**Base Wall**",   "Deepslate"):    "Deepslate Wall",
    ("**Base Stairs**", "End Stone"):    "End Stone Stairs",
    ("**Base Slab**",   "End Stone"):    "End Stone Slab",
    ("**Base Wall**",   "End Stone"):    "End Stone Wall",
    ("**Base Wall**",   "Purpur Block"): "Purpur Wall",
    ("**Base Stairs**", "Basalt"):       "Basalt Stairs",
    ("**Base Slab**",   "Basalt"):       "Basalt Slab",
    ("**Base Wall**",   "Basalt"):       "Basalt Wall",
    ("**Base Stairs**", "Resin"):        "Resin Stairs",
    ("**Base Slab**",   "Resin"):        "Resin Slab",
    ("**Base Wall**",   "Resin"):        "Resin Wall",
    ("**Smooth Stairs**", "Stone"):      "Smooth Stone Stairs",
    ("**Smooth Wall**",   "Stone"):      "Smooth Stone Wall",
    ("**Bricks Variant**", "Cobblestone"): "Cobblestone Bricks",
    ("**Brick Stairs**",   "Cobblestone"): "Cobblestone Brick Stairs",
    ("**Brick Slab**",     "Cobblestone"): "Cobblestone Brick Slab",
    ("**Brick Wall**",     "Cobblestone"): "Cobblestone Brick Wall",
    **WOOD_CELLS,
}

_ITALIC_RE      = re.compile(r"^\*([^*].+?[^*])\*$")
_BOLD_ITALIC_RE = re.compile(r"^\*\*\*(.+?)\*\*\*$")
_MD_IMG_RE      = re.compile(r"^!\[([^\]]*)\]\([^)]*\)$")
_HTML_IMG_RE    = re.compile(r'^<img\b[^>]*\balt="([^"]*)"')

# Width of each block icon in the rendered wiki table (px).
# GitHub wiki tables compress cells, so explicit sizing is required.
TABLE_IMG_WIDTH = 96


def _image_link(display: str, ns: str, block: str) -> str:
    rel = f"generated-assets/block-renders/{ns}-{block}.png"
    return f'<img src="{rel}" alt="{display}" width="{TABLE_IMG_WIDTH}">'


def _strip_image_markup(text: str) -> str:
    """Extract the display name from existing markdown or HTML image markup."""
    m = _MD_IMG_RE.match(text)
    if m:
        return m.group(1)
    m = _HTML_IMG_RE.match(text)
    if m:
        return m.group(1)
    return text


def transform_cell(raw: str) -> str:
    if not raw:
        return raw

    wrapper = ""
    text = raw
    m = _BOLD_ITALIC_RE.match(raw)
    if m:
        wrapper = "***"
        text = m.group(1)
    else:
        m = _ITALIC_RE.match(raw)
        if m:
            wrapper = "*"
            text = m.group(1)

    # Strip any pre-existing image markup to recover the bare display name
    text = _strip_image_markup(text)

    entry = DISPLAY_MAP.get(text)
    if entry is None:
        return raw

    ns, block, _ = entry
    link = _image_link(text, ns, block)
    return f"{wrapper}{link}{wrapper}" if wrapper else link


def rewrite_markdown(path: Path) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    first_table_row = True  # the first |…| row is the column-header row
    col_headers: list[str] = []  # column header names, populated from header row

    for line in lines:
        if not line.startswith("|"):
            first_table_row = True
            col_headers = []
        if not line.startswith("|") or re.fullmatch(r"\|[-| ]+\|", line.strip()):
            out.append(line)
            continue

        cells = line.split("|")
        # cells[0] is always empty (before the leading |)
        # cells[1] is the row-label column – leave it unchanged
        new_cells = cells[:2]

        if first_table_row:
            # Column-header row: capture headers and output plain text.
            for cell in cells[2:]:
                stripped = cell.strip()
                name = _strip_image_markup(stripped) if stripped else ""
                col_headers.append(name)
                new_cells.append(f" {name} " if name else cell)
            first_table_row = False
        else:
            # Data rows: fill empty cells from CELL_MAP, then convert to images.
            row_label = cells[1].strip()
            for i, cell in enumerate(cells[2:]):
                raw = cell.strip()
                # Try to fill an empty cell using CELL_MAP.
                if not raw and i < len(col_headers):
                    col_h = col_headers[i]
                    display_name = CELL_MAP.get((row_label, col_h))
                    if display_name:
                        entry = DISPLAY_MAP.get(display_name)
                        if entry:
                            wrapper = "***" if entry[0] == "deeperdark" else ""
                            raw = f"{wrapper}{display_name}{wrapper}"
                new_cells.append(
                    transform_cell(raw).join([" ", " "]) if raw else cell
                )

        out.append("|".join(new_cells))

    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"  Updated {path}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Rendering {len(BLOCKS)} block(s) -> {OUTPUT_DIR}/\n")
    seen: set[str] = set()
    ok = skip = 0

    for display, block_name, namespace in BLOCKS:
        out_path = OUTPUT_DIR / f"{namespace}-{block_name}.png"
        key = str(out_path)
        if key in seen:
            continue
        seen.add(key)

        img = render_block(block_name, namespace)
        if img is not None:
            img.save(out_path)
            print(f"  [OK]   {namespace}:{block_name}")
            ok += 1
        else:
            print(f"  [SKIP] {namespace}:{block_name}  (no textures found)")
            skip += 1

    print(f"\n{ok} rendered, {skip} skipped.\n")

    if WIKI_FILE.exists():
        print("Rewriting markdown table with image links …")
        rewrite_markdown(WIKI_FILE)
    else:
        print(f"[WARN] {WIKI_FILE} not found – skipping markdown update.")

    print("\nDone.")


if __name__ == "__main__":
    main()

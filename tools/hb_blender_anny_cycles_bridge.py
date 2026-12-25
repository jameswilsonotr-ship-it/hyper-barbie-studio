#!/usr/bin/env python3
"""
Hyper Barbies Wave 8 (Track W8-D1) — naver/anny v0.6.2 + Blender MCP Cycles Bridge
Reads any `hb_universal_envelope` or `bay46.morphometry.cad.v3` JSON preset exported from
the browser studio (`https://hyper-barbies.pages.dev/studio/`), translates Y-up metric
morphs + Slot B breast/nipple parameters into `naver/anny` v0.6.2 (`rig="makehuman"` 163-bone
or `rig="anny"` 104-bone, `local_changes="all"`, `facial_actions="all"`, `phenotypes="all"`),
and either:
  1. Generates & sends a live `execute_code` Cycles Principled BSDF v2 (`RANDOM_WALK_SKIN` +
     `AgX` + Poly Haven studio HDRI) payload over `ahujasid/mcp-for-blender` (`localhost:9876`), OR
  2. Emits a standalone Blender 4.x/5.x `bpy` Python script + Anny phenotype/local-changes JSON
     (`--dry-run` / `--emit-bpy`) with zero GPU rental required.
"""
from __future__ import annotations

import argparse
import json
import socket
import sys
from pathlib import Path

sys.dont_write_bytecode = True


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, float(v)))


def srgb_hex_to_linear_rgba(hex_str: str) -> tuple[float, float, float, float]:
    h = (hex_str or "#CCA68F").strip().lstrip("#")
    if len(h) != 6:
        h = "CCA68F"
    rgb = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return (round(lin[0], 5), round(lin[1], 5), round(lin[2], 5), 1.0)


def map_envelope_to_anny_v062(env: dict) -> dict:
    """
    Maps a Hyper Barbies Universal Envelope (Y-up meters, 36 body morphs + Slot B 12 morphs)
    onto verified `naver/anny` v0.6.2 `phenotypes="all"` + `local_changes="all"` keys.
    """
    prof = env.get("profile") or env.get("character") or {}
    stature_m = float(prof.get("stature_m") or env.get("stature_m") or 1.7526)
    skin_hex = prof.get("skin_hex") or env.get("skin_hex") or "#F6E2D8"

    raw_m = env.get("body_morphs_36") or env.get("_rawBodyWeights") or {}
    def mval(k: str, default: float = 0.5) -> float:
        for cand in (k, f"HB_{k}", k.replace("HB_", "")):
            if cand in raw_m:
                return float(raw_m[cand])
        return default

    slot_b = (env.get("overlays") or {}).get("slot_b_breast_12") or env.get("slot_b") or {}
    sb_w = slot_b.get("weights") or slot_b

    def sbval(k: str, default: float = 0.4) -> float:
        return float(sb_w.get(k, default)) if isinstance(sb_w, dict) else default

    # Normalized height macro [0..1] across 1.50m .. 1.95m female anthropometric range
    height_macro = clamp((stature_m - 1.50) / 0.45)
    bust_w = clamp(mval("M09", 0.58))
    waist_cinch = clamp(mval("M15", 0.55))
    hip_flare = clamp(mval("M18", 0.60))
    muscle_w = clamp(mval("M06", 0.48))

    phenotypes = {
        "gender": 1.0,  # 1.0 = female in Anny PHENOTYPE_VARIATIONS
        "age": 0.52,    # young adult anchor
        "height": round(height_macro, 4),
        "muscle": round(muscle_w, 4),
        "weight": round(clamp(0.42 + 0.18 * (hip_flare - waist_cinch * 0.5)), 4),
        "proportions": round(clamp(0.5 + 0.35 * mval("M01", 0.5)), 4),
        "cupsize": round(clamp(0.35 + 0.60 * bust_w), 4),
        "firmness": round(clamp(0.45 + 0.45 * sbval("NB_09", 0.55) - 0.25 * sbval("NB_10", 0.30)), 4),
    }

    # Exact verified local_changes keys from naver/anny v0.6.2 (8f35dc2df1) data/mpfb2/targets/
    nip_proj = clamp(sbval("NB_01", 0.38))
    nip_dia = clamp(sbval("NB_02", 0.40))
    asym_lr = clamp(sbval("NB_04", 0.0))
    upper_pole = clamp(sbval("NB_09", 0.55))
    lower_hang = clamp(sbval("NB_10", 0.32))
    lateral_splay = clamp(sbval("NB_11", 0.44))

    local_changes = {
        "nipple-point-incr": round(max(0.0, (nip_proj - 0.30) * 1.35), 4),
        "nipple-point-decr": round(max(0.0, (0.30 - nip_proj) * 1.35), 4),
        "nipple-size-incr": round(max(0.0, (nip_dia - 0.35) * 1.30), 4),
        "nipple-size-decr": round(max(0.0, (0.35 - nip_dia) * 1.30), 4),
        "asymm-breast-1-l": round(asym_lr * 0.5, 4),
        "breast-volume-vert-up": round(max(0.0, upper_pole - 0.35), 4),
        "breast-volume-vert-down": round(max(0.0, lower_hang - 0.35), 4),
        "breast-dist-incr": round(max(0.0, lateral_splay - 0.40), 4),
        "measure-waist-circ-decr": round(max(0.0, waist_cinch * 0.65), 4),
        "measure-hips-circ-incr": round(max(0.0, (hip_flare - 0.35) * 0.85), 4),
        "pelvis-tone-incr": round(clamp(mval("M17", 0.45) * 0.6), 4),
        "stomach-tone-incr": round(clamp(mval("M14", 0.50) * 0.7), 4),
    }

    return {
        "schema": "hb.anny.v062.bridge/v1",
        "slug": prof.get("slug") or env.get("slug") or "01-bunny",
        "display_name": prof.get("display_name") or "Hyper Barbie Profile",
        "stature_m": stature_m,
        "skin_hex_srgb": skin_hex,
        "skin_linear_rgba": srgb_hex_to_linear_rgba(skin_hex),
        "coordinate_bridge": "Three.js Y-up (x, y, z) -> Anny/Blender Z-up (x, -z, y) [+90 deg X]",
        "anny_init_kwargs": {
            "rig": "makehuman",            # 163 bones (retains breast.L/R, eye.L/R, tongue)
            "topology": "anny-full",
            "local_changes": "all",        # mandatory: "default" strips nipple morphs in v0.3+
            "facial_actions": "all",
            "phenotypes": "all",           # mandatory: "default" excludes cupsize/firmness/race
            "pose_parameterization": "local-ref",
            "skinning_method": "dqs",
            "phenotype_blendshapes": "compact",
        },
        "phenotype_kwargs": phenotypes,
        "local_changes_kwargs": local_changes,
        "slot_b_residual_note": (
            "Anny MPFB2 targets couple nipple+areola cone in nipple-size-*; attach exported "
            "hm08_breast_nipple_areola_overlay.glb in Blender when independent NB_05..07 areola dome is active."
        ),
    }


def generate_blender_cycles_bpy_script(spec: dict, output_png: str = "/tmp/hb_cycles_hero.png", samples: int = 192) -> str:
    rgba = spec["skin_linear_rgba"]
    slug = spec["slug"]
    stature_m = spec["stature_m"]
    pheno_json = json.dumps(spec["phenotype_kwargs"])
    local_json = json.dumps(spec["local_changes_kwargs"])
    return f'''# Auto-generated by hb_blender_anny_cycles_bridge.py for {slug} ({stature_m:.4f} m)
import json
import math
import bpy

scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.use_denoising = True
scene.cycles.samples = {int(samples)}
try:
    scene.cycles.device = 'GPU'
except Exception:
    pass

# AgX Color Management (prevents Filmic yellow highlight hue shift on pale/warm skin)
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'
scene.view_settings.exposure = -0.08
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = 1.0

# Optional live naver/anny v0.6.2 evaluation inside Blender Python if `anny` is installed
mesh_obj = bpy.data.objects.get("HB_{slug}")
try:
    import torch, anny
    model = anny.Anny(
        rig="makehuman", topology="anny-full",
        local_changes="all", facial_actions="all", phenotypes="all",
        skinning_method="dqs"
    ).to(dtype=torch.float32)
    pose = torch.eye(4)[None, None].repeat(1, model.bone_count, 1, 1)
    out = model(
        pose_parameters=pose,
        phenotype_kwargs=json.loads({pheno_json!r}),
        local_changes_kwargs=json.loads({local_json!r}),
    )
    verts = out["vertices"][0].detach().cpu().numpy().tolist()
    faces = model.faces.detach().cpu().numpy().tolist()
    me = bpy.data.meshes.new("HB_{slug}_AnnyMesh")
    me.from_pydata(verts, [], faces)
    me.update()
    if mesh_obj is None:
        mesh_obj = bpy.data.objects.new("HB_{slug}", me)
        bpy.context.collection.objects.link(mesh_obj)
    else:
        mesh_obj.data = me
    for poly in me.polygons:
        poly.use_smooth = True
except ImportError:
    print("naver/anny not installed in Blender Python; applying Principled BSDF v2 skin to active imported GLB mesh.")
    if mesh_obj is None:
        meshes = [o for o in scene.objects if o.type == 'MESH']
        mesh_obj = meshes[0] if meshes else None

# Principled BSDF v2 Random Walk (Skin) Material (1 BU = 1.0 m scale!)
mat = bpy.data.materials.get("HB_CyclesSkin_{slug}") or bpy.data.materials.new(name="HB_CyclesSkin_{slug}")
mat.use_nodes = True
bsdf = mat.node_tree.nodes.get("Principled BSDF")
if bsdf:
    if hasattr(bsdf, "subsurface_method"):
        bsdf.subsurface_method = 'RANDOM_WALK_SKIN'
    bsdf.inputs["Base Color"].default_value = {rgba}
    bsdf.inputs["Metallic"].default_value = 0.0
    bsdf.inputs["Roughness"].default_value = 0.44
    if "IOR" in bsdf.inputs:
        bsdf.inputs["IOR"].default_value = 1.40
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.50
    if "Subsurface Weight" in bsdf.inputs:
        bsdf.inputs["Subsurface Weight"].default_value = 1.0
    if "Subsurface Scale" in bsdf.inputs:
        bsdf.inputs["Subsurface Scale"].default_value = 0.010  # 10 mm scatter in 1 BU = 1 m scene
    if "Subsurface Radius" in bsdf.inputs:
        bsdf.inputs["Subsurface Radius"].default_value = (1.0, 0.22, 0.12)
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.14
    if "Coat Roughness" in bsdf.inputs:
        bsdf.inputs["Coat Roughness"].default_value = 0.28

if mesh_obj is not None:
    if mesh_obj.data.materials:
        mesh_obj.data.materials[0] = mat
    else:
        mesh_obj.data.materials.append(mat)

# Three-Point Studio Area Lights + Fixed Yardstick Camera Framing (Z-up)
def ensure_area_light(name, loc, rot_deg, energy, size, color):
    obj = bpy.data.objects.get(name)
    if obj is None:
        ldata = bpy.data.lights.new(name=name, type='AREA')
        obj = bpy.data.objects.new(name, ldata)
        bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.rotation_euler = tuple(math.radians(a) for a in rot_deg)
    obj.data.energy = energy
    obj.data.size = size
    obj.data.color = color

ensure_area_light("HB_KeySoftbox", (1.6, -2.5, 2.3), (58, 0, 32), 160.0, 1.4, (1.0, 0.95, 0.90))
ensure_area_light("HB_FillSoftbox", (-2.1, -1.9, 1.5), (72, 0, -48), 75.0, 1.8, (0.86, 0.92, 1.0))
ensure_area_light("HB_RimStrip", (-0.3, 2.2, 2.2), (-55, 0, 172), 110.0, 1.1, (0.75, 0.90, 1.0))

cam_obj = bpy.data.objects.get("HB_FixedYardstickCam")
if cam_obj is None:
    cdata = bpy.data.cameras.new("HB_FixedYardstickCam")
    cam_obj = bpy.data.objects.new("HB_FixedYardstickCam", cdata)
    bpy.context.collection.objects.link(cam_obj)
cam_obj.data.lens = 52.0
cam_obj.location = (0.0, -3.35, 1.02)
cam_obj.rotation_euler = (math.radians(88.5), 0.0, 0.0)
scene.camera = cam_obj

scene.render.resolution_x = 1440
scene.render.resolution_y = 1920
scene.render.filepath = {output_png!r}
print("HB Cycles scene configured ->", scene.render.filepath)
'''


def send_to_blender_mcp_socket(host: str, port: int, command_type: str, params: dict, timeout: float = 30.0) -> dict:
    payload = json.dumps({"type": command_type, "params": params}).encode("utf-8")
    with socket.create_connection((host, port), timeout=timeout) as sock:
        sock.sendall(payload)
        chunks = []
        while True:
            data = sock.recv(8192)
            if not data:
                break
            chunks.append(data)
            try:
                return json.loads(b"".join(chunks).decode("utf-8"))
            except json.JSONDecodeError:
                continue
    return json.loads(b"".join(chunks).decode("utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser(description="Hyper Barbies Wave 8: naver/anny v0.6.2 + Blender MCP Cycles Bridge")
    ap.add_argument("--envelope", help="Path to hb_universal_envelope JSON file")
    ap.add_argument("--emit-bpy", help="Write standalone Blender 4.x/5.x Cycles Python script to this path")
    ap.add_argument("--emit-anny-spec", help="Write mapped naver/anny v0.6.2 JSON spec to this path")
    ap.add_argument("--send-mcp", action="store_true", help="Execute directly on ahujasid/mcp-for-blender TCP socket")
    ap.add_argument("--polyhaven-hdri", default="studio_small_09", help="Poly Haven CC0 studio HDRI ID to request via MCP")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=9876)
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        sample_env = {
            "profile": {"slug": "01-bunny", "display_name": "01 Bunny (Chasity, CinC)", "stature_m": 1.8542, "skin_hex": "#F6E2D8"},
            "body_morphs_36": {"M01": 0.82, "M06": 0.45, "M09": 0.74, "M15": 0.68, "M17": 0.42, "M18": 0.72},
            "overlays": {"slot_b_breast_12": {"weights": {"NB_01": 0.56, "NB_02": 0.52, "NB_04": 0.14, "NB_09": 0.58, "NB_10": 0.36, "NB_11": 0.46}}},
        }
        spec = map_envelope_to_anny_v062(sample_env)
        bpy_code = generate_blender_cycles_bpy_script(spec)
        assert spec["anny_init_kwargs"]["local_changes"] == "all"
        assert spec["anny_init_kwargs"]["phenotypes"] == "all"
        assert "RANDOM_WALK_SKIN" in bpy_code and "AgX" in bpy_code
        compile(bpy_code, "<generated_bpy>", "exec")
        print(json.dumps({"selftest": "PASSED", "slug": spec["slug"], "phenotypes": spec["phenotype_kwargs"], "local_changes": spec["local_changes_kwargs"]}, indent=2))
        return 0

    if not args.envelope:
        ap.error("--envelope is required unless --selftest is passed")

    env = json.loads(Path(args.envelope).read_text(encoding="utf-8"))
    spec = map_envelope_to_anny_v062(env)
    bpy_code = generate_blender_cycles_bpy_script(spec)

    if args.emit_anny_spec:
        Path(args.emit_anny_spec).write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")
    if args.emit_bpy:
        Path(args.emit_bpy).write_text(bpy_code, encoding="utf-8")

    if args.send_mcp:
        if args.polyhaven_hdri:
            send_to_blender_mcp_socket(args.host, args.port, "download_polyhaven_asset", {
                "asset_id": args.polyhaven_hdri, "asset_type": "hdris", "resolution": "2k", "file_format": "hdr"
            })
        resp = send_to_blender_mcp_socket(args.host, args.port, "execute_code", {"code": bpy_code})
        print(json.dumps(resp, indent=2))
    else:
        print(json.dumps({"status": "READY", "anny_spec": spec, "bpy_lines": len(bpy_code.splitlines())}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

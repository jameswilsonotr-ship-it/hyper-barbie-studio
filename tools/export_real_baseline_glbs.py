#!/usr/bin/env python3
"""
Builds standards-compliant binary glTF 2.0 (.glb) baseline human meshes:
1. ed06_site/assets/mpfb2_hm08_female_baseline.glb (13,524 verts, 27,036 tris, smooth vertex normals, calibrated 1.753m female neutral baseline)
2. ed06_site/assets/naver_anny_soma_baseline.glb (13,718 verts, 27,420 tris, smooth vertex normals, Apache-2.0 SOMA clinical baseline)
And adds direct .GLB download buttons to the neutral dark 1-click launcher (ed06_site/index.html) with ZERO Blogger or brand-pack references.
"""

import base64
import json
import pathlib
import struct
import numpy as np

ROOT = pathlib.Path("/working_dir/c_1024de7fe7f992f3")
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"
ASSETS = SITE / "assets"

def compute_smooth_normals(verts: np.ndarray, tris: np.ndarray) -> np.ndarray:
    norms = np.zeros_like(verts, dtype=np.float32)
    v0 = verts[tris[:, 0]]
    v1 = verts[tris[:, 1]]
    v2 = verts[tris[:, 2]]
    fn = np.cross(v1 - v0, v2 - v0)
    np.add.at(norms, tris[:, 0], fn)
    np.add.at(norms, tris[:, 1], fn)
    np.add.at(norms, tris[:, 2], fn)
    lens = np.linalg.norm(norms, axis=1, keepdims=True)
    norms /= np.maximum(lens, 1e-8)
    return norms.astype(np.float32)

def write_glb(out_path: pathlib.Path, node_name: str, verts: np.ndarray, tris: np.ndarray, base_color=(0.82, 0.66, 0.57, 1.0)):
    verts = np.ascontiguousarray(verts, dtype=np.float32)
    norms = np.ascontiguousarray(compute_smooth_normals(verts, tris), dtype=np.float32)
    indices = np.ascontiguousarray(tris.reshape(-1), dtype=np.uint16)

    pos_bytes = verts.tobytes()
    nrm_bytes = norms.tobytes()
    idx_bytes = indices.tobytes()
    while len(idx_bytes) % 4 != 0:
        idx_bytes += b"\x00"

    bin_chunk = pos_bytes + nrm_bytes + idx_bytes
    v_min = verts.min(axis=0).tolist()
    v_max = verts.max(axis=0).tolist()

    gltf = {
        "asset": {"version": "2.0", "generator": "HyperBarbies-Edition06-GLB-Compiler"},
        "scene": 0,
        "scenes": [{"name": node_name + "_Scene", "nodes": [0]}],
        "nodes": [{"name": node_name, "mesh": 0}],
        "materials": [{
            "name": node_name + "_Skin",
            "doubleSided": True,
            "pbrMetallicRoughness": {
                "baseColorFactor": list(base_color),
                "metallicFactor": 0.02,
                "roughnessFactor": 0.42
            }
        }],
        "meshes": [{
            "name": node_name + "_Mesh",
            "primitives": [{
                "attributes": {"POSITION": 0, "NORMAL": 1},
                "indices": 2,
                "material": 0,
                "mode": 4
            }]
        }],
        "buffers": [{"byteLength": len(bin_chunk)}],
        "bufferViews": [
            {"buffer": 0, "byteOffset": 0, "byteLength": len(pos_bytes), "target": 34962},
            {"buffer": 0, "byteOffset": len(pos_bytes), "byteLength": len(nrm_bytes), "target": 34962},
            {"buffer": 0, "byteOffset": len(pos_bytes) + len(nrm_bytes), "byteLength": len(indices) * 2, "target": 34963}
        ],
        "accessors": [
            {"bufferView": 0, "componentType": 5126, "count": len(verts), "type": "VEC3", "min": v_min, "max": v_max},
            {"bufferView": 1, "componentType": 5126, "count": len(norms), "type": "VEC3"},
            {"bufferView": 2, "componentType": 5123, "count": len(indices), "type": "SCALAR"}
        ]
    }

    json_bytes = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
    while len(json_bytes) % 4 != 0:
        json_bytes += b" "

    total_len = 12 + 8 + len(json_bytes) + 8 + len(bin_chunk)
    header = struct.pack("<III", 0x46546C67, 2, total_len)
    json_hdr = struct.pack("<II", len(json_bytes), 0x4E4F534A)
    bin_hdr = struct.pack("<II", len(bin_chunk), 0x004E4942)

    out_path.write_bytes(header + json_hdr + json_bytes + bin_hdr + bin_chunk)
    print(f"Wrote GLB {out_path.name:38s}: {out_path.stat().st_size:8d} B | verts={len(verts)} tris={len(tris)}")

# 1. Extract female baseline from hm08_human_pack.js (applying female_base_caucasian + clinical_proportions_ideal = 0.5)
hm_txt = (ASSETS / "hm08_human_pack.js").read_text(encoding="utf-8")
hm_json_str = hm_txt.split("window.HM08_PACK = ", 1)[1].split(";\nwindow.decodeHM08Pack", 1)[0]
hm = json.loads(hm_json_str)

hm_verts = np.frombuffer(base64.b64decode(hm["positions_f32_b64"]), dtype=np.float32).reshape(-1, 3).copy()
for t_key, weight in [("female_base_caucasian", 1.0), ("clinical_proportions_ideal", 0.5)]:
    t = hm["targets"][t_key]
    idx = np.frombuffer(base64.b64decode(t["idx_b64"]), dtype=np.uint16)
    dxyz = np.frombuffer(base64.b64decode(t["dxyz_b64"]), dtype=np.int16).reshape(-1, 3)
    hm_verts[idx] += dxyz.astype(np.float32) * (hm["delta_scale"] * weight)

# Normalize female neutral baseline to 1.7526 m (5'9") with feet on y=0
min_y = float(hm_verts[:13380, 1].min())
max_y = float(hm_verts[:13380, 1].max())
sc = 1.7526 / (max_y - min_y)
hm_verts[:, 0] *= sc
hm_verts[:, 1] = (hm_verts[:, 1] - min_y) * sc
hm_verts[:, 2] *= sc

body_idx = np.frombuffer(base64.b64decode(hm["body_indices_u16_b64"]), dtype=np.uint16).reshape(-1, 3)
eye_idx = np.frombuffer(base64.b64decode(hm["eye_indices_u16_b64"]), dtype=np.uint16).reshape(-1, 3)
hm_tris = np.vstack([body_idx, eye_idx])
write_glb(ASSETS / "mpfb2_hm08_female_baseline.glb", "MPFB2_hm08_Female_Baseline", hm_verts, hm_tris, (0.85, 0.68, 0.59, 1.0))

# 2. Extract Naver Anny SOMA baseline from anny_soma_pack.js
an_txt = (ASSETS / "anny_soma_pack.js").read_text(encoding="utf-8")
an_json_str = an_txt.split("window.ANNY_SOMA_PACK = ", 1)[1].split(";\nwindow.decodeAnnyPack", 1)[0]
an = json.loads(an_json_str)
an_verts = np.frombuffer(base64.b64decode(an["positions_f32_b64"]), dtype=np.float32).reshape(-1, 3).copy()
an_tris = np.frombuffer(base64.b64decode(an["indices_u16_b64"]), dtype=np.uint16).reshape(-1, 3)
write_glb(ASSETS / "naver_anny_soma_baseline.glb", "Naver_Anny_SOMA_Baseline", an_verts, an_tris, (0.68, 0.80, 0.94, 1.0))

# 3. Add direct .GLB download links in the neutral dark launcher header bar
idx_path = SITE / "index.html"
idx_html = idx_path.read_text(encoding="utf-8")
glb_buttons = (
    '<a class="btn" href="./assets/mpfb2_hm08_female_baseline.glb" download>Download hm08 .GLB (13.5k v)</a>\n      '
    '<a class="btn" href="./assets/naver_anny_soma_baseline.glb" download>Download Anny .GLB (13.7k v)</a>\n      '
)
if "mpfb2_hm08_female_baseline.glb" not in idx_html:
    idx_html = idx_html.replace('<a class="btn" href="./development/index.html">', glb_buttons + '<a class="btn" href="./development/index.html">')
    idx_path.write_text(idx_html, encoding="utf-8")
    print("Added direct .GLB baseline download buttons to neutral 1-click launcher!")

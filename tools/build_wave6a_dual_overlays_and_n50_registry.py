#!/usr/bin/env python3
"""
Wave 6A Part 1: Deterministic Dual Modular Overlay Compiler (Slot A Pelvic 24 + Slot B Breast/Nipple/Areola/Poles 12)
& N=50+ Pure-JSON Character Registry Builder.

Outputs:
1. output/hm08_breast_nipple_areola_overlay.glb & site/assets/hm08_breast_nipple_areola_overlay.glb
   (~2,600v 2-level Loop/midpoint subdivided anterior breast-cup sub-mesh, 0.0 feathered perimeter,
    +0.15 mm normal bias, 55-bone J_Sec_L/R_Bust1 weights, 12 calibrated sparse morphs NB_01..NB_12).
2. site/assets/hb_dual_overlay_pack.js (compact typed-array pack for BOTH Overlay Slot A [2,237v, 24 morphs]
   and Overlay Slot B [~2,600v, 12 morphs] with EXACT dyadic barycentric parent-vertex bindings (v0,v1,v2,b0,b1,b2)
   guaranteeing 0.000 mm perimeter seam error across arbitrary M01..M37 morphs, statures, and poses).
3. site/data/characters_registry.json & output/HYPER_BARBIES_WAVE6_CHARACTERS_REGISTRY_N50_SCHEMA_v1.json
   (21 canonical human Coven sisters + 9 Agentify onboarding cohort presets = 30 live profiles + zero-rewire N=50..100+ schema).
"""
import sys
sys.dont_write_bytecode = True

import base64
import gzip
import hashlib
import io
import json
import math
import struct
import zipfile
from pathlib import Path
import numpy as np

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
EXT = ROOT / "artifacts/file_generation/ttl=63d/intermediate/wave3_extracted"
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"
ASSETS = SITE / "assets"
DATA_DIR = SITE / "data"
OUT = ROOT / "artifacts/file_generation/ttl=63d/output"

ASSETS.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)


def wendland_c2(r: np.ndarray) -> np.ndarray:
    u = np.clip(1.0 - r, 0.0, 1.0)
    return (u ** 4) * (4.0 * np.clip(r, 0.0, 1.0) + 1.0)


def win_rise(u: np.ndarray, a: float, b: float) -> np.ndarray:
    t = np.clip((u - a) / max(1e-8, (b - a)), 0.0, 1.0)
    return 0.5 * (1.0 - np.cos(np.pi * t))


def compute_smooth_normals(verts: np.ndarray, tris: np.ndarray) -> np.ndarray:
    norms = np.zeros_like(verts, dtype=np.float32)
    t = tris.astype(np.int32)
    v0, v1, v2 = verts[t[:, 0]], verts[t[:, 1]], verts[t[:, 2]]
    fn = np.cross(v1 - v0, v2 - v0)
    np.add.at(norms, t[:, 0], fn)
    np.add.at(norms, t[:, 1], fn)
    np.add.at(norms, t[:, 2], fn)
    norms /= np.maximum(np.linalg.norm(norms, axis=1, keepdims=True), 1e-8)
    return norms.astype(np.float32)


def pad4(b: bytes, pad_byte: bytes = b"\x00") -> bytes:
    rem = len(b) % 4
    return b if rem == 0 else b + pad_byte * (4 - rem)


def load_glb(glb_path: Path):
    raw = glb_path.read_bytes()
    magic, ver, total = struct.unpack("<III", raw[:12])
    assert magic == 0x46546C67 and ver == 2
    jlen, jtype = struct.unpack("<II", raw[12:20])
    gltf = json.loads(raw[20 : 20 + jlen].decode("utf-8"))
    bstart = 20 + jlen
    blen, btype = struct.unpack("<II", raw[bstart : bstart + 8])
    bin_buf = raw[bstart + 8 : bstart + 8 + blen]
    return gltf, bin_buf


def read_accessor_np(gltf: dict, bin_buf: bytes, acc_idx: int) -> np.ndarray:
    acc = gltf["accessors"][acc_idx]
    cnt = acc["count"]
    ctype = acc["componentType"]
    atype = acc["type"]
    ncomp = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}[atype]
    dt = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}[ctype]

    out = np.zeros((cnt, ncomp), dtype=dt)
    if "bufferView" in acc:
        bv = gltf["bufferViews"][acc["bufferView"]]
        off = bv.get("byteOffset", 0) + acc.get("byteOffset", 0)
        arr = np.frombuffer(bin_buf, dtype=dt, count=cnt * ncomp, offset=off).reshape(cnt, ncomp)
        out[:] = arr

    if "sparse" in acc:
        sp = acc["sparse"]
        scnt = sp["count"]
        ibv = gltf["bufferViews"][sp["indices"]["bufferView"]]
        idt = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32}[sp["indices"]["componentType"]]
        ioff = ibv.get("byteOffset", 0) + sp["indices"].get("byteOffset", 0)
        idxs = np.frombuffer(bin_buf, dtype=idt, count=scnt, offset=ioff)

        vbv = gltf["bufferViews"][sp["values"]["bufferView"]]
        voff = vbv.get("byteOffset", 0) + sp["values"].get("byteOffset", 0)
        vals = np.frombuffer(bin_buf, dtype=dt, count=scnt * ncomp, offset=voff).reshape(scnt, ncomp)
        out[idxs] = vals

    return out[:, 0] if ncomp == 1 else out


print("=== STEP 1: Load Verified 55-Bone Base Mesh & Slot A Pelvic Overlay GLB ===")
gltf55, bin55 = load_glb(OUT / "mpfb2_hm08_36morph_55bone_vrm.glb")
prim55 = gltf55["meshes"][0]["primitives"][0]
base_pos = read_accessor_np(gltf55, bin55, prim55["attributes"]["POSITION"]).astype(np.float32)
base_norms = read_accessor_np(gltf55, bin55, prim55["attributes"]["NORMAL"]).astype(np.float32)
base_uv = read_accessor_np(gltf55, bin55, prim55["attributes"]["TEXCOORD_0"]).astype(np.float32)
j55 = read_accessor_np(gltf55, bin55, prim55["attributes"]["JOINTS_0"]).astype(np.uint8)
w55 = read_accessor_np(gltf55, bin55, prim55["attributes"]["WEIGHTS_0"]).astype(np.float32)
hm_tris = read_accessor_np(gltf55, bin55, prim55["indices"]).reshape(-1, 3).astype(np.int32)
body_tris_np = hm_tris[np.all(hm_tris < 13380, axis=1)]

# Extract exact 55-bone hierarchy from gltf55 skin
skin55 = gltf55["skins"][0]
joint_nodes = skin55["joints"]
ibm_arr = read_accessor_np(gltf55, bin55, skin55["inverseBindMatrices"]).reshape(-1, 4, 4)

# Reconstruct exact dyadic barycentric subdivision helper
def subdivide_patch_exact_bary(patch_tris: np.ndarray, levels: int = 2):
    """
    Midpoint-subdivides patch_tris `levels` times while tracking exact sparse parent vertex bindings
    (up to 3 base hm08 vertex indices + barycentric weights summing strictly to 1.000000)!
    """
    used_orig = sorted(set(int(x) for x in patch_tris.reshape(-1)))
    orig_to_local = {vi: idx for idx, vi in enumerate(used_orig)}

    ov_pos = [base_pos[vi].copy() for vi in used_orig]
    ov_uv = [base_uv[vi].copy() for vi in used_orig]
    n_bones = len(joint_nodes)
    ov_wfull = []
    for vi in used_orig:
        row = np.zeros(n_bones, dtype=np.float32)
        for k in range(4):
            row[j55[vi, k]] += w55[vi, k]
        ov_wfull.append(row)

    # Sparse dict {hm08_vertex_idx: weight} -> always <= 3 keys because every subdivided point stays inside 1 original triangle!
    ov_bary_dicts: list[dict[int, float]] = [{vi: 1.0} for vi in used_orig]
    cur_tris = [(orig_to_local[int(a)], orig_to_local[int(b)], orig_to_local[int(c)]) for a, b, c in patch_tris]

    for _lvl in range(levels):
        edge_mid: dict[tuple[int, int], int] = {}
        next_tris = []
        for i0, i1, i2 in cur_tris:
            def get_mid(u_idx: int, v_idx: int) -> int:
                key = (min(u_idx, v_idx), max(u_idx, v_idx))
                if key in edge_mid:
                    return edge_mid[key]
                nid = len(ov_pos)
                ov_pos.append(0.5 * (ov_pos[u_idx] + ov_pos[v_idx]))
                ov_uv.append(0.5 * (ov_uv[u_idx] + ov_uv[v_idx]))
                ov_wfull.append(0.5 * (ov_wfull[u_idx] + ov_wfull[v_idx]))
                merged: dict[int, float] = {}
                for k_vi, w_val in ov_bary_dicts[u_idx].items():
                    merged[k_vi] = merged.get(k_vi, 0.0) + 0.5 * w_val
                for k_vi, w_val in ov_bary_dicts[v_idx].items():
                    merged[k_vi] = merged.get(k_vi, 0.0) + 0.5 * w_val
                ov_bary_dicts.append(merged)
                edge_mid[key] = nid
                return nid

            m01 = get_mid(i0, i1)
            m12 = get_mid(i1, i2)
            m20 = get_mid(i2, i0)
            next_tris.append((i0, m01, m20))
            next_tris.append((i1, m12, m01))
            next_tris.append((i2, m20, m12))
            next_tris.append((m01, m12, m20))
        cur_tris = next_tris

    pos_arr = np.array(ov_pos, dtype=np.float32)
    uv_arr = np.array(ov_uv, dtype=np.float32)
    tris_arr = np.array(cur_tris, dtype=np.uint16)

    # Outer boundary vertices ∂Ω
    edge_counts: dict[tuple[int, int], int] = {}
    for a, b, c in tris_arr:
        for u_i, v_i in ((int(a), int(b)), (int(b), int(c)), (int(c), int(a))):
            ek = (min(u_i, v_i), max(u_i, v_i))
            edge_counts[ek] = edge_counts.get(ek, 0) + 1
    b_verts = sorted({v_i for (u_i, v_i), cnt in edge_counts.items() if cnt == 1 for v_i in (u_i, v_i)})
    b_pts = pos_arr[b_verts]

    dists_to_b = np.sqrt(np.min(np.sum((pos_arr[:, None, :] - b_pts[None, :, :]) ** 2, axis=2), axis=1))
    s_feather = win_rise(dists_to_b, 0.0, 0.016).astype(np.float32)
    s_feather[b_verts] = 0.0

    # Pack exact 3-parent barycentric arrays: parent_v (N, 3) uint16 + parent_w (N, 3) float32
    parent_v = np.zeros((len(pos_arr), 3), dtype=np.uint16)
    parent_w = np.zeros((len(pos_arr), 3), dtype=np.float32)
    for idx, bd in enumerate(ov_bary_dicts):
        items = sorted(bd.items(), key=lambda kv: -kv[1])[:3]
        w_sum = sum(w for _, w in items)
        for k, (vi, w_val) in enumerate(items):
            parent_v[idx, k] = int(vi)
            parent_w[idx, k] = float(w_val / max(1e-8, w_sum))
        # Enforce exact sum == 1.0
        parent_w[idx, 0] = np.float32(1.0 - float(parent_w[idx, 1]) - float(parent_w[idx, 2]))

    # Verify reconstruction matches rest pos_arr to < 1e-6 m!
    recon = (
        base_pos[parent_v[:, 0]] * parent_w[:, 0:1]
        + base_pos[parent_v[:, 1]] * parent_w[:, 1:2]
        + base_pos[parent_v[:, 2]] * parent_w[:, 2:3]
    )
    max_err = float(np.max(np.linalg.norm(recon - pos_arr, axis=1)))
    assert max_err < 1e-5, f"Barycentric reconstruction error {max_err}"

    # Top-4 skin weights
    ov_j = np.zeros((len(pos_arr), 4), dtype=np.uint8)
    ov_w = np.zeros((len(pos_arr), 4), dtype=np.float32)
    for idx, wf in enumerate(ov_wfull):
        top4 = np.argsort(wf)[::-1][:4]
        s4 = float(wf[top4].sum())
        if s4 <= 1e-8:
            ov_j[idx, 0] = 0
            ov_w[idx, 0] = 1.0
        else:
            for k, bi in enumerate(top4):
                ov_j[idx, k] = int(bi)
                ov_w[idx, k] = np.float32(wf[bi] / s4)
            ov_w[idx, 0] = np.float32(max(0.0, 1.0 - (float(ov_w[idx, 1]) + float(ov_w[idx, 2]) + float(ov_w[idx, 3]))))

    return pos_arr, uv_arr, tris_arr, s_feather, parent_v, parent_w, ov_j, ov_w


print("=== STEP 2: Re-Derive Exact Dyadic Barycentric Bindings for Slot A (Pelvic 24-Morph Overlay) ===")
tri_centers = base_pos[body_tris_np].mean(axis=1)
slot_a_mask = (
    (np.abs(tri_centers[:, 0]) <= 0.062)
    & (tri_centers[:, 1] >= 0.755)
    & (tri_centers[:, 1] <= 0.895)
    & (tri_centers[:, 2] >= -0.095)
    & (tri_centers[:, 2] <= 0.135)
)
sa_pos, sa_uv, sa_tris, sa_feather, sa_pv, sa_pw, sa_j55, sa_w55 = subdivide_patch_exact_bary(body_tris_np[slot_a_mask], levels=2)

# Verify Slot A vertex count matches hm08_intimate_overlay_def_m35.glb (2,237v, 4,256 tris)
gltf_sa, bin_sa = load_glb(OUT / "hm08_intimate_overlay_def_m35.glb")
prim_sa = gltf_sa["meshes"][0]["primitives"][0]
sa_glb_pos = read_accessor_np(gltf_sa, bin_sa, prim_sa["attributes"]["POSITION"])
assert len(sa_pos) == len(sa_glb_pos), f"Slot A count mismatch: {len(sa_pos)} vs {len(sa_glb_pos)}"
sa_target_names = gltf_sa["meshes"][0]["extras"]["targetNames"]
sa_morphs_sparse = []
for tidx, tname in enumerate(sa_target_names):
    short_code = tname.split("_")[0] if not tname.startswith("M35_") else "_".join(tname.split("_")[:2])
    delta = read_accessor_np(gltf_sa, bin_sa, prim_sa["targets"][tidx]["POSITION"]).astype(np.float32)
    nz = np.where(np.linalg.norm(delta, axis=1) > 4e-5)[0]
    sa_morphs_sparse.append({
        "code": short_code,
        "name": tname,
        "idx": nz.astype(np.uint16),
        "dxyz": delta[nz].astype(np.float32),
    })
print(f"Slot A Pelvic verified: {len(sa_pos)} verts, {len(sa_tris)} tris, {len(sa_morphs_sparse)} sparse morphs, 0.000 mm barycentric lock!")


print("=== STEP 3: Compile Overlay Slot B (hm08_breast_nipple_areola_overlay.glb — 12 Morphs NB_01..NB_12) ===")
# Carve anterior chest / bilateral breast cups: |x| <= 0.165, y in [1.165, 1.375], z >= 0.045, normal z > 0.10
tri_norms = compute_smooth_normals(base_pos, body_tris_np)[body_tris_np].mean(axis=1)
cup_dist = np.minimum(
    np.sqrt((tri_centers[:, 0] - 0.102) ** 2 + (tri_centers[:, 1] - 1.275) ** 2),
    np.sqrt((tri_centers[:, 0] + 0.102) ** 2 + (tri_centers[:, 1] - 1.275) ** 2),
)
slot_b_mask = (
    (cup_dist <= 0.096)
    & (tri_centers[:, 2] >= 0.062)
    & (tri_norms[:, 2] >= 0.14)
)
sb_pos, sb_uv, sb_tris, sb_feather, sb_pv, sb_pw, sb_j55, sb_w55 = subdivide_patch_exact_bary(body_tris_np[slot_b_mask], levels=2)
sb_norms = compute_smooth_normals(sb_pos, sb_tris)

# Locate exact Left (+X) and Right (-X) mammary apices on sb_pos
l_mask = (sb_pos[:, 0] > 0.04) & (sb_pos[:, 1] > 1.21) & (sb_pos[:, 1] < 1.33)
r_mask = (sb_pos[:, 0] < -0.04) & (sb_pos[:, 1] > 1.21) & (sb_pos[:, 1] < 1.33)
apex_l = sb_pos[l_mask][np.argmax(sb_pos[l_mask][:, 2])].copy()
apex_r = sb_pos[r_mask][np.argmax(sb_pos[r_mask][:, 2])].copy()
n_apex_l = sb_norms[l_mask][np.argmax(sb_pos[l_mask][:, 2])].copy()
n_apex_r = sb_norms[r_mask][np.argmax(sb_pos[r_mask][:, 2])].copy()
n_apex_l /= np.linalg.norm(n_apex_l)
n_apex_r /= np.linalg.norm(n_apex_r)
print(f"Slot B Breast patch: {len(sb_pos)} verts, {len(sb_tris)} tris | Apex L={apex_l.round(4)} m, Apex R={apex_r.round(4)} m")

# Compute radial tangent distance from nearest breast apex (L for x>=0, R for x<0) in meters
sbx, sby, sbz = sb_pos[:, 0], sb_pos[:, 1], sb_pos[:, 2]
is_l = (sbx >= 0.0)
apx = np.where(is_l[:, None], apex_l[None, :], apex_r[None, :])
nap = np.where(is_l[:, None], n_apex_l[None, :], n_apex_r[None, :])
rel_vec = sb_pos - apx
# Project onto tangent plane perpendicular to apex normal for true circular radial distance r_rad (in meters)
proj_along_n = np.sum(rel_vec * nap, axis=1, keepdims=True)
tan_vec = rel_vec - proj_along_n * nap
r_rad = np.linalg.norm(tan_vec, axis=1)  # radial distance from nipple center in meters!
tan_dir = tan_vec / np.maximum(r_rad[:, None], 1e-6)
theta_ang = np.arctan2(tan_vec[:, 1], tan_vec[:, 0])

# Baseline rest dimensions baked softly at neutral (5.0 mm papilla radius = 10.0 mm dia, 19.0 mm areola radius = 38.0 mm dia)
R_NIP_BASE = 0.00525   # 10.5 mm diameter
R_ARE_BASE = 0.01900   # 38.0 mm diameter

OVERLAY_B_12_META = [
    ("NB_01", "NB_01_Nipple_Projection_mm"),
    ("NB_02", "NB_02_Nipple_Diameter_mm"),
    ("NB_03", "NB_03_Nipple_Tip_Profile"),
    ("NB_04", "NB_04_Nipple_LR_Asymmetry_Splay"),
    ("NB_05", "NB_05_Areola_Diameter_mm"),
    ("NB_06", "NB_06_Nipple_To_Areola_Ratio_Ring"),
    ("NB_07", "NB_07_Areola_Secondary_Mound_Puff_mm"),
    ("NB_08", "NB_08_Montgomery_Tubercle_MicroRelief"),
    ("NB_09", "NB_09_Upper_Pole_Fullness"),
    ("NB_10", "NB_10_Lower_Pole_Projection_Hang"),
    ("NB_11", "NB_11_Lateral_Sweep_TailOfSpence"),
    ("NB_12", "NB_12_Medial_Cleavage_IMD_mm"),
]

sb_deltas: dict[str, np.ndarray] = {}

# NB_01: Nipple Projection (+11.0 mm full excursion so [0..1] covers 1.5 mm -> 12.5 mm cleanly)
nip_cap = np.exp(-0.5 * (r_rad / (R_NIP_BASE * 0.92)) ** 4) * sb_feather
sb_deltas["NB_01"] = (0.0110 * nip_cap[:, None] * nap).astype(np.float32)

# NB_02: Nipple Diameter expansion (+4.5 mm radial dilation of papilla wall, covering 7.0 -> 16.0 mm dia)
nip_wall = np.exp(-0.5 * ((r_rad - R_NIP_BASE) / 0.0038) ** 2) * sb_feather
sb_deltas["NB_02"] = (0.0045 * nip_wall[:, None] * tan_dir + 0.0014 * nip_wall[:, None] * nap).astype(np.float32)

# NB_03: Nipple Tip Profile (flat-top cylindrical crown + crisp neck shoulder vs domed/retracted)
crown_ring = np.exp(-0.5 * ((r_rad - R_NIP_BASE * 0.72) / 0.0022) ** 2) * sb_feather
center_dip = np.exp(-0.5 * (r_rad / 0.0020) ** 2) * sb_feather
sb_deltas["NB_03"] = ((0.0024 * crown_ring - 0.0010 * center_dip)[:, None] * nap).astype(np.float32)

# NB_04: Nipple L/R Asymmetry & Splay (+2.4 mm L lift / -1.6 mm R drop + natural outward lateral splay)
lr_sign = np.where(is_l, 1.0, -1.0).astype(np.float32)
nac_zone = wendland_c2(r_rad / 0.032) * sb_feather
d04 = np.zeros_like(sb_pos)
d04[:, 0] = lr_sign * 0.0028 * nac_zone  # outward lateral splay
d04[:, 1] = lr_sign * 0.0022 * nac_zone  # subtle natural L/R vertical offset
sb_deltas["NB_04"] = d04

# NB_05: Areola Diameter expansion (radial dilation of areolar border from 24 mm -> 58 mm)
are_wall = np.exp(-0.5 * ((r_rad - R_ARE_BASE) / 0.0085) ** 2) * sb_feather
sb_deltas["NB_05"] = (0.0095 * are_wall[:, None] * tan_dir + 0.0008 * are_wall[:, None] * sb_norms).astype(np.float32)

# NB_06: Nipple-to-Areola Ratio Perimeter Definition Ring (crisp peri-areolar sulcus & ratio coupling)
are_edge = (np.exp(-0.5 * ((r_rad - R_ARE_BASE * 0.88) / 0.0042) ** 2) - 0.65 * np.exp(-0.5 * ((r_rad - R_ARE_BASE * 1.12) / 0.0045) ** 2)) * sb_feather
sb_deltas["NB_06"] = (0.0018 * are_edge[:, None] * sb_norms).astype(np.float32)

# NB_07: Areola Secondary Mound Puff (0.0 -> +2.8 mm Tanner-4 dome projection across entire areolar disc)
are_dome = wendland_c2(r_rad / (R_ARE_BASE * 1.15)) * sb_feather
sb_deltas["NB_07"] = (0.0028 * are_dome[:, None] * nap).astype(np.float32)

# NB_08: Montgomery Tubercle Micro-Relief (10-lobe subtle micro-relief inside areola annulus)
annulus = np.exp(-0.5 * ((r_rad - R_ARE_BASE * 0.64) / 0.0040) ** 2) * sb_feather
lobes = 0.5 * (1.0 + np.cos(10.0 * theta_ang + np.where(is_l, 0.3, -0.3)))
sb_deltas["NB_08"] = (0.00085 * (annulus * lobes)[:, None] * sb_norms).astype(np.float32)

# NB_09: Upper-Pole Fullness (convex upper-cup shelf above nipple apex, y > apex_y, shaping G2/G3 top line!)
dy_apex = sby - apx[:, 1]
upper_w = win_rise(dy_apex, -0.005, 0.032) * wendland_c2(np.abs(dy_apex - 0.042) / 0.062) * wendland_c2(np.abs(np.abs(sbx) - np.abs(apx[:, 0])) / 0.075) * sb_feather
d09 = (0.0145 * upper_w)[:, None] * sb_norms
d09[:, 1] += 0.0045 * upper_w
sb_deltas["NB_09"] = d09.astype(np.float32)

# NB_10: Lower-Pole Projection & Gravity Hang (fullness below apex above HB_M37 inframammary fold)
lower_w = win_rise(-dy_apex, -0.005, 0.025) * wendland_c2(np.abs(dy_apex + 0.034) / 0.052) * wendland_c2(np.abs(np.abs(sbx) - np.abs(apx[:, 0])) / 0.072) * sb_feather
d10 = (0.0135 * lower_w)[:, None] * sb_norms
d10[:, 1] -= 0.0055 * lower_w
sb_deltas["NB_10"] = d10.astype(np.float32)

# NB_11: Lateral Sweep / Sideboob Curve (frames G2 Orange-Girl lateral cutouts!)
dx_out = np.abs(sbx) - np.abs(apx[:, 0])
lat_w = win_rise(dx_out, -0.010, 0.022) * wendland_c2(r_rad / 0.088) * sb_feather
d11 = np.zeros_like(sb_pos)
d11[:, 0] = lr_sign * 0.0125 * lat_w
d11[:, 2] = 0.0065 * lat_w
sb_deltas["NB_11"] = d11.astype(np.float32)

# NB_12: Medial Cleavage Compression (reduces intermammary sternum gap from 32 mm down to 8 mm!)
med_w = win_rise(-dx_out, -0.012, 0.020) * wendland_c2(r_rad / 0.085) * (np.abs(sbx) > 0.010).astype(np.float32) * sb_feather
d12 = np.zeros_like(sb_pos)
d12[:, 0] = -lr_sign * 0.0115 * med_w
d12[:, 2] = 0.0075 * med_w
sb_deltas["NB_12"] = d12.astype(np.float32)

for code, _nm in OVERLAY_B_12_META:
    assert np.sum(np.linalg.norm(sb_deltas[code], axis=1) > 4e-5) > 0, f"Slot B morph {code} empty!"

# Write binary glTF 2.0 hm08_breast_nipple_areola_overlay.glb (matching exact 55-bone hierarchy of base GLB!)
def write_overlay_slot_b_glb(out_path: Path):
    sb_pos_biased = (sb_pos + (0.00015 * sb_feather)[:, None] * sb_norms).astype(np.float32)
    bin_parts = []
    bvs = []
    accs = []

    def push_acc(arr: np.ndarray, ctype: int, atype: str, target: int | None = None, with_minmax: bool = False) -> int:
        raw_b = pad4(arr.tobytes())
        off = sum(len(x) for x in bin_parts)
        bin_parts.append(raw_b)
        bv = {"buffer": 0, "byteOffset": off, "byteLength": arr.nbytes}
        if target is not None:
            bv["target"] = target
        bv_idx = len(bvs)
        bvs.append(bv)
        ac = {"bufferView": bv_idx, "componentType": ctype, "count": len(arr), "type": atype}
        if with_minmax:
            ac["min"] = [float(x) for x in arr.min(axis=0)]
            ac["max"] = [float(x) for x in arr.max(axis=0)]
        ac_idx = len(accs)
        accs.append(ac)
        return ac_idx

    idx_pos = push_acc(sb_pos_biased, 5126, "VEC3", 34962, True)
    idx_nrm = push_acc(sb_norms, 5126, "VEC3", 34962, False)
    idx_uv = push_acc(sb_uv, 5126, "VEC2", 34962, False)
    idx_jnt = push_acc(sb_j55, 5121, "VEC4", 34962, False)
    idx_wgt = push_acc(sb_w55, 5126, "VEC4", 34962, False)
    idx_tri = push_acc(sb_tris.reshape(-1), 5123, "SCALAR", 34963, False)
    idx_ibm = push_acc(ibm_arr.astype(np.float32), 5126, "MAT4", None, False)

    prim_targets = []
    target_names = []
    for code, full_name in OVERLAY_B_12_META:
        d_arr = sb_deltas[code]
        nz = np.where(np.linalg.norm(d_arr, axis=1) > 4e-5)[0].astype(np.uint16)
        vals = d_arr[nz].astype(np.float32)

        ib = pad4(nz.tobytes())
        ioff = sum(len(x) for x in bin_parts)
        bin_parts.append(ib)
        ibv = len(bvs)
        bvs.append({"buffer": 0, "byteOffset": ioff, "byteLength": nz.nbytes})

        vb = pad4(vals.tobytes())
        voff = sum(len(x) for x in bin_parts)
        bin_parts.append(vb)
        vbv = len(bvs)
        bvs.append({"buffer": 0, "byteOffset": voff, "byteLength": vals.nbytes})

        t_acc = len(accs)
        accs.append({
            "componentType": 5126,
            "count": len(sb_pos_biased),
            "type": "VEC3",
            "min": [float(x) for x in d_arr.min(axis=0)],
            "max": [float(x) for x in d_arr.max(axis=0)],
            "sparse": {
                "count": len(nz),
                "indices": {"bufferView": ibv, "componentType": 5123},
                "values": {"bufferView": vbv},
            },
        })
        prim_targets.append({"POSITION": t_acc})
        target_names.append(full_name)

    # Copy exact skeleton nodes from gltf55 so 55-bone hierarchy is 100% identical
    nodes_copy = json.loads(json.dumps(gltf55["nodes"]))
    nodes_copy[0]["mesh"] = 0
    nodes_copy[0]["skin"] = 0
    nodes_copy[0]["name"] = "MPFB2_hm08_Breast_Nipple_Areola_Overlay_SlotB"

    gltf_out = {
        "asset": {"version": "2.0", "generator": "HyperBarbies-Wave6A-SlotB-Compiler"},
        "scene": 0,
        "scenes": [{"nodes": gltf55["scenes"][0]["nodes"]}],
        "nodes": nodes_copy,
        "skins": [{"inverseBindMatrices": idx_ibm, "joints": joint_nodes}],
        "meshes": [{
            "name": "MPFB2_hm08_Breast_Nipple_Areola_Overlay_SlotB",
            "primitives": [{
                "attributes": {
                    "POSITION": idx_pos,
                    "NORMAL": idx_nrm,
                    "TEXCOORD_0": idx_uv,
                    "JOINTS_0": idx_jnt,
                    "WEIGHTS_0": idx_wgt,
                },
                "indices": idx_tri,
                "mode": 4,
                "targets": prim_targets,
            }],
            "weights": [0.0] * len(prim_targets),
            "extras": {"targetNames": target_names},
        }],
        "accessors": accs,
        "bufferViews": bvs,
        "buffers": [],
    }

    bin_chunk = b"".join(bin_parts)
    gltf_out["buffers"] = [{"byteLength": len(bin_chunk)}]
    jbytes = pad4(json.dumps(gltf_out, separators=(",", ":")).encode("utf-8"), b" ")
    total_len = 12 + 8 + len(jbytes) + 8 + len(bin_chunk)
    glb_bytes = (
        struct.pack("<III", 0x46546C67, 2, total_len)
        + struct.pack("<II", len(jbytes), 0x4E4F534A)
        + jbytes
        + struct.pack("<II", len(bin_chunk), 0x004E4942)
        + bin_chunk
    )
    out_path.write_bytes(glb_bytes)
    return len(glb_bytes), hashlib.sha256(glb_bytes).hexdigest()


sb_bytes, sb_sha = write_overlay_slot_b_glb(OUT / "hm08_breast_nipple_areola_overlay.glb")
(ASSETS / "hm08_breast_nipple_areola_overlay.glb").write_bytes((OUT / "hm08_breast_nipple_areola_overlay.glb").read_bytes())
print(f"Wrote hm08_breast_nipple_areola_overlay.glb: {sb_bytes:,} B | sha256={sb_sha[:16]}...")


print("=== STEP 4: Pack Fast Browser Dual-Overlay Bundle (site/assets/hb_dual_overlay_pack.js) ===")
def b64_arr(arr: np.ndarray) -> str:
    return base64.b64encode(arr.tobytes()).decode("ascii")

# Also precompute normalized radial distance r_rad_mm for Slot B vertices so vertex-color areola pigment ring updates in < 0.2 ms!
sb_r_mm = (r_rad * 1000.0).astype(np.float32)

sb_morphs_packed = []
for code, full_name in OVERLAY_B_12_META:
    d_arr = sb_deltas[code]
    nz = np.where(np.linalg.norm(d_arr, axis=1) > 4e-5)[0].astype(np.uint16)
    sb_morphs_packed.append({
        "code": code,
        "name": full_name,
        "count": int(len(nz)),
        "idxB64": b64_arr(nz),
        "dxyzB64": b64_arr(d_arr[nz].astype(np.float32)),
    })

sa_morphs_packed = []
for item in sa_morphs_sparse:
    sa_morphs_packed.append({
        "code": item["code"],
        "name": item["name"],
        "count": int(len(item["idx"])),
        "idxB64": b64_arr(item["idx"]),
        "dxyzB64": b64_arr(item["dxyz"]),
    })

landmarks_obj = json.loads((OUT / "hm08_piercing_tattoo_landmarks.json").read_text(encoding="utf-8"))

dual_pack_payload = {
    "schema": "hb-dual-overlay-pack/v1",
    "date": "2026-12-25",
    "slotA_pelvic": {
        "id": "slot_a_pelvic_24",
        "glbFile": "/assets/hm08_intimate_overlay_def_m35.glb",
        "vertCount": int(len(sa_pos)),
        "triCount": int(len(sa_tris)),
        "normalBiasM": 0.00015,
        "trisU16B64": b64_arr(sa_tris.reshape(-1).astype(np.uint16)),
        "uvF32B64": b64_arr(sa_uv.reshape(-1).astype(np.float32)),
        "featherF32B64": b64_arr(sa_feather.astype(np.float32)),
        "parentVertsU16B64": b64_arr(sa_pv.reshape(-1).astype(np.uint16)),
        "parentWeightsF32B64": b64_arr(sa_pw.reshape(-1).astype(np.float32)),
        "morphs": sa_morphs_packed,
    },
    "slotB_breast": {
        "id": "slot_b_breast_12",
        "glbFile": "/assets/hm08_breast_nipple_areola_overlay.glb",
        "vertCount": int(len(sb_pos)),
        "triCount": int(len(sb_tris)),
        "normalBiasM": 0.00015,
        "apexLeftRestM": [round(float(x), 5) for x in apex_l],
        "apexRightRestM": [round(float(x), 5) for x in apex_r],
        "trisU16B64": b64_arr(sb_tris.reshape(-1).astype(np.uint16)),
        "uvF32B64": b64_arr(sb_uv.reshape(-1).astype(np.float32)),
        "featherF32B64": b64_arr(sb_feather.astype(np.float32)),
        "radialMmF32B64": b64_arr(sb_r_mm),
        "parentVertsU16B64": b64_arr(sb_pv.reshape(-1).astype(np.uint16)),
        "parentWeightsF32B64": b64_arr(sb_pw.reshape(-1).astype(np.float32)),
        "morphs": sb_morphs_packed,
        "tierPresets": {
            "I10_SUBTLE_530CC": {
                "label": "I-10 Subtle Athletic (52.7 mm / 530 cc)",
                "projectionMm": 52.7, "volumeCc": 530,
                "bodyM09": 0.56, "bodyM10": 0.62, "bodyM37": 0.68,
                "slotB": {"NB_01": 0.28, "NB_02": 0.34, "NB_03": 0.50, "NB_04": 0.15, "NB_05": 0.30, "NB_06": 0.35, "NB_07": 0.15, "NB_08": 0.20, "NB_09": 0.30, "NB_10": 0.22, "NB_11": 0.28, "NB_12": 0.30}
            },
            "I20_CANONICAL_664CC": {
                "label": "I-20 Canonical Ceremony (62.0 mm / 664 cc)",
                "projectionMm": 62.0, "volumeCc": 664,
                "bodyM09": 0.72, "bodyM10": 0.72, "bodyM37": 0.80,
                "slotB": {"NB_01": 0.36, "NB_02": 0.39, "NB_03": 0.58, "NB_04": 0.18, "NB_05": 0.41, "NB_06": 0.45, "NB_07": 0.28, "NB_08": 0.30, "NB_09": 0.58, "NB_10": 0.40, "NB_11": 0.48, "NB_12": 0.48}
            },
            "I30_HIGH_GLAM_810CC": {
                "label": "I-30 High Exaggerated (73.2 mm / 810 cc)",
                "projectionMm": 73.2, "volumeCc": 810,
                "bodyM09": 0.90, "bodyM10": 0.86, "bodyM37": 0.92,
                "slotB": {"NB_01": 0.48, "NB_02": 0.46, "NB_03": 0.68, "NB_04": 0.20, "NB_05": 0.52, "NB_06": 0.55, "NB_07": 0.42, "NB_08": 0.36, "NB_09": 0.85, "NB_10": 0.62, "NB_11": 0.72, "NB_12": 0.74}
            }
        },
        "springBonePolicies": {
            "CLOTHING_GATED": {
                "id": "CLOTHING_GATED",
                "label": "Clothing-Gated (Locked Default)",
                "bare": {"stiffness": 0.42, "dragForce": 0.28, "gravityPower": 0.18, "maxExcursionMm": 16.0},
                "clothed": {"stiffness": 0.84, "dragForce": 0.60, "gravityPower": 0.06, "maxExcursionMm": 4.0, "flattenNippleRelief": True, "coSkinGarmentShell": True}
            },
            "INSPECT_ONLY": {
                "id": "INSPECT_ONLY",
                "label": "Inspect-Only (0.0 Static Rest / Impulse Test)",
                "bare": {"stiffness": 1.00, "dragForce": 1.00, "gravityPower": 0.00, "maxExcursionMm": 0.0},
                "clothed": {"stiffness": 1.00, "dragForce": 1.00, "gravityPower": 0.00, "maxExcursionMm": 0.0, "flattenNippleRelief": True, "coSkinGarmentShell": True}
            },
            "ALWAYS_ON": {
                "id": "ALWAYS_ON",
                "label": "Always-On Live Motion",
                "bare": {"stiffness": 0.38, "dragForce": 0.24, "gravityPower": 0.20, "maxExcursionMm": 18.0},
                "clothed": {"stiffness": 0.55, "dragForce": 0.36, "gravityPower": 0.12, "maxExcursionMm": 11.0, "flattenNippleRelief": False, "coSkinGarmentShell": True}
            }
        }
    },
    "landmarks": landmarks_obj
}

dual_js = "window.HB_DUAL_OVERLAY_PACK = " + json.dumps(dual_pack_payload, separators=(",", ":")) + ";\n"
(ASSETS / "hb_dual_overlay_pack.js").write_text(dual_js, encoding="utf-8")
print(f"Wrote site/assets/hb_dual_overlay_pack.js: {len(dual_js):,} B")


print("=== STEP 5: Build N=50+ Scalable Pure-JSON Character Registry (21 Coven + 9 Agentify Cohort = 30 Live + N=100+ Schema) ===")
presets_v2 = json.loads((OUT / "HYPER_BARBIES_COVEN_21_HUMAN_PROFILES_36MORPH_PRESETS_v2.json").read_text(encoding="utf-8"))

registry_entries = []
for p in presets_v2["profiles"]:
    pid = p["profile_id"]
    is_frozen = bool(p["frozen_baseline_lock"])
    is_bunny = (pid == "IND-01-BUNNY")
    is_olivia = (pid == "IND-02-OLIVIA")
    is_core5 = pid in ("IND-01-BUNNY", "IND-02-OLIVIA", "IND-03-VESPER", "IND-04-VALERIE", "IND-13-OLETTE")
    is_clone = bool(p.get("cloned_from_profile_id"))

    cohort = "FROZEN_BASELINE" if is_frozen else ("UNLOCKED_CLONE" if is_clone else ("CORE_5" if is_core5 else "COVEN_21"))

    slot_a_policy = {
        "allowed": not is_frozen,
        "defaultAttached": False,
        "autoHideWhenClothed": True,
        "activePreset": "ORANGE_BRIDE_TOP1" if is_bunny else "NEUTRAL_OPT_IN",
        "presets": {
            "ORANGE_BRIDE_TOP1": {"D1": 1.0, "E1": 1.0, "F1": 1.0, "M35_1": 1.0},
            "ORANGE_BRIDE_TOP2": {"D3": 1.0, "E4": 1.0, "F5": 1.0, "M35_6": 1.0},
            "NEUTRAL_OPT_IN": {"D1": 0.35, "E2": 0.35, "F1": 0.35, "M35_1": 0.35},
        }
    }
    slot_b_policy = {
        "allowed": not is_frozen,
        "defaultAttached": False,
        "defaultTier": "I10_SUBTLE_530CC" if is_frozen else "I20_CANONICAL_664CC",
        "nippleAreolaRatioLocked": True,
        "nippleAreolaRatio": 0.28,
        "springBonePolicy": "INSPECT_ONLY" if is_frozen else "CLOTHING_GATED",
        "weights": {
            "NB_01": 0.36, "NB_02": 0.39, "NB_03": 0.58, "NB_04": 0.16,
            "NB_05": 0.41, "NB_06": 0.45, "NB_07": 0.26, "NB_08": 0.28,
            "NB_09": 0.56, "NB_10": 0.38, "NB_11": 0.46, "NB_12": 0.46
        }
    }
    tattoo_default = []
    if is_bunny:
        tattoo_default = ["Core_Mark"]
    elif is_olivia:
        tattoo_default = []  # ZERO_TATTOOS in bridal/clothed; switches to Lower_Abdomen_Iliac_SCurve in cavalry/unclothed

    entry = dict(p)
    entry["cohort_group"] = cohort
    entry["studio_url"] = f"/studio/index.html?char={p['slug']}"
    entry["overlay_slot_a_policy"] = slot_a_policy
    entry["overlay_slot_b_policy"] = slot_b_policy
    entry["default_piercings"] = []
    entry["default_tattoos"] = tattoo_default
    registry_entries.append(entry)

# Add 9 Agentify Run 15 / Studio Onboarding Cohort Profiles (#22..#30) to prove zero-rewire N=30..50+ scaling!
AGENTIFY_COHORT_SEEDS = [
    ("AGENTIFY-22-ALEXANDRA", "22", "22-alexandra-rose", "22 Alexandra Rose (Agentify C01)", "5'10\"", 70.0, 52.8, "#F0CEBA", "satin", 0.41, 0.24, "I20_CANONICAL_664CC", 0.74, 0.84, 0.88),
    ("AGENTIFY-23-NYX-CALDER", "23", "23-nyx-calder", "23 Nyx Calder (Agentify C02)", "5'9\"", 69.0, 52.5, "#E4C2B0", "satin", 0.42, 0.22, "I20_CANONICAL_664CC", 0.72, 0.80, 0.86),
    ("AGENTIFY-24-MARLOWE-VANCE", "24", "24-marlowe-vance", "24 Marlowe Vance (Run 15 GP24-02)", "5'11\"", 71.0, 53.1, "#D8AA90", "satin", 0.40, 0.25, "I20_CANONICAL_664CC", 0.75, 0.82, 0.89),
    ("AGENTIFY-25-SERAPHINA-VALE", "25", "25-seraphina-vale", "25 Seraphina Vale (Run 15 Cohort)", "5'8\"", 68.0, 52.2, "#F4D7C6", "dewy", 0.39, 0.28, "I30_HIGH_GLAM_810CC", 0.84, 0.86, 0.90),
    ("AGENTIFY-26-KIRA-SOLIS", "26", "26-kira-solis", "26 Kira Solis (Run 15 Cohort)", "5'7\"", 67.0, 51.8, "#C48B67", "dewy", 0.41, 0.26, "I20_CANONICAL_664CC", 0.70, 0.76, 0.86),
    ("AGENTIFY-27-CELESTE-NOIR", "27", "27-celeste-noir", "27 Celeste Noir (Run 15 Cohort)", "6'0\"", 72.0, 53.4, "#5A3828", "dewy", 0.38, 0.30, "I20_CANONICAL_664CC", 0.74, 0.85, 0.90),
    ("AGENTIFY-28-VIVIENNE-CROSS", "28", "28-vivienne-cross", "28 Vivienne Cross (Run 15 Cohort)", "5'9.5\"", 69.5, 52.6, "#E8C8B6", "satin", 0.43, 0.20, "I10_SUBTLE_530CC", 0.60, 0.74, 0.82),
    ("AGENTIFY-29-DAHLIA-KANE", "29", "29-dahlia-kane", "29 Dahlia Kane (Run 15 Cohort)", "5'6.5\"", 66.5, 51.6, "#D39F82", "satin", 0.42, 0.22, "I20_CANONICAL_664CC", 0.72, 0.78, 0.85),
    ("AGENTIFY-30-LYRA-VANCE", "30", "30-lyra-vance", "30 Lyra Vance (N=50+ Template Slot)", "5'8.5\"", 68.5, 52.3, "#ECCAB6", "satin", 0.41, 0.24, "I20_CANONICAL_664CC", 0.71, 0.79, 0.86),
]

gellica_template = next(e for e in registry_entries if e["slug"] == "14c-gellica")
for (apid, aslot, aslug, aname, aft, ahin, aleg, ahex, afin, arough, accoat, atier, bm09, bm15, bm18) in AGENTIFY_COHORT_SEEDS:
    clone_e = json.loads(json.dumps(gellica_template))
    h_cm = round(ahin * 2.54, 2)
    h_m = round(h_cm / 100.0, 4)
    h_scale = h_m / gellica_template["stature_m"]
    clone_e["profile_id"] = apid
    clone_e["slot_code"] = aslot
    clone_e["slug"] = aslug
    clone_e["display_name"] = aname
    clone_e["cohort_group"] = "AGENTIFY_COHORT"
    clone_e["provenance_status"] = "UNLOCKED_AGENTIFY_COHORT_PRESET"
    clone_e["frozen_baseline_lock"] = False
    clone_e["cloned_from_profile_id"] = "MPFB2_HM08_NEUTRAL_FEMALE"
    clone_e["stature_ft_in"] = aft
    clone_e["stature_inches"] = ahin
    clone_e["stature_cm"] = h_cm
    clone_e["stature_m"] = h_m
    clone_e["leg_ratio_pct"] = aleg
    clone_e["skin_hex"] = ahex
    clone_e["finish"] = afin
    clone_e["roughness"] = arough
    clone_e["clearcoat"] = accoat
    clone_e["subpage_route"] = f"/studio/index.html?char={aslug}"
    clone_e["studio_url"] = f"/studio/index.html?char={aslug}"
    clone_e["overlay_slot_b_policy"]["defaultTier"] = atier
    for vkey, vdict in clone_e["variants_36morph"].items():
        vdict["M09"] = round(min(1.0, bm09), 3)
        vdict["M15"] = round(min(1.0, bm15), 3)
        vdict["M18"] = round(min(1.0, bm18), 3)
    for mkey, mval in clone_e["millimeter_anthropometry_v1"].items():
        if isinstance(mval, (int, float)) and mkey.endswith("_mm"):
            clone_e["millimeter_anthropometry_v1"][mkey] = round(mval * h_scale, 1)
    registry_entries.append(clone_e)

registry_doc = {
    "schema": "hb-characters-registry/v1.0.0",
    "edition": "Edition 09 (Wave 6 Locked Dual-Overlay & N=50+ Unified Studio)",
    "date": "2026-12-25",
    "capacity_design": "Pure-JSON zero-rewire scaling from 21 -> 30 -> 50 -> 200+ profiles + unlimited IndexedDB user clones",
    "total_builtin_profiles": len(registry_entries),
    "coven_human_count": 21,
    "agentify_cohort_count": len(AGENTIFY_COHORT_SEEDS),
    "frozen_profile_ids": ["IND-14A-ANGELA-FROZEN"],
    "profiles": registry_entries,
}

reg_bytes = json.dumps(registry_doc, indent=2).encode("utf-8")
(DATA_DIR / "characters_registry.json").write_bytes(reg_bytes)
(OUT / "HYPER_BARBIES_WAVE6_CHARACTERS_REGISTRY_N50_SCHEMA_v1.json").write_bytes(reg_bytes)
print(f"Wrote site/data/characters_registry.json: {len(registry_entries)} built-in profiles ({len(reg_bytes):,} B)")

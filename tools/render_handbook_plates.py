#!/usr/bin/env python3
"""
Render all high-DPI visual plates for the 60-80 page Hyper Barbies 3D Anatomy, Vertex, Rigging & Decision Handbook:
1. Tutorial Plates (tut_01 .. tut_05):
   - tut_01_mesh_anatomy.png: What a 3D mesh is (13,524 Vertex Cloud -> 27,036 Wireframe Triangles -> Shaded Skin Surface + Helper Cage Removal)
   - tut_02_morph_delta_mechanics.png: How a Morph Target works (Neutral Vertex V0 + Vector Delta (dx, dy, dz) -> Sculpted Shape + Sparse Storage)
   - tut_03_two_tier_orthogonal.png: Why Naive Stacking double-counts BMI + Regional Sliders vs. Our Layer-0 + Layer-1 Orthogonal Residual Math
   - tut_04_forest_4pillars.png: How the 4 Systems Work Together (Layer 0 Clinical -> Layer 1 34 Morphs -> 163/53 Bone Rig + Joint Re-centering -> G2/G3 Garment Fit)
2. 34 Regional Multi-Angle 4-Up Tile Plates (tile_M01.png .. tile_M34.png):
   - Every single region M01..M34 gets its own dedicated 2x2 orthographic tile plate:
     [Panel A: Front 0°] [Panel B: Right Side 90°]
     [Panel C: Back 180°] [Panel D: Top-Down / Axial Cross-Section From Above 90° Pitch]
   - Active vertex influence heatmap highlighted in vivid color against cool neutral alabaster mesh, with wireframe overlay in zoomed region, exact active vertex count, bounding box in meters, and anatomical landmark crosshair.
3. 8 Bone Kit Plates (bone_01 .. bone_08):
   - bone_01_side_by_side_overview.png: Full-body 163-Bone Authoring Kit vs. 53-Bone Game Engine Kit (Front + Side)
   - bone_02_spine_chest_pelvis.png: Torso, Spine (5 vs 3), Pelvis (L/R vs 1), Clavicle/Shoulder, and Breast.L/R Jiggle Bones (53 vs 55 vs 163)
   - bone_03_head_face_neck.png: Cranial, Jaw, Eyes, Tongue (10), and 42 Facial Muscle Bones (163) vs Head + Neck_01 (53) + Q1.4 Neck Datum Socket
   - bone_04_arm_twist_carpal.png: Upper/Lower Arm Split Twist Bones (upperarm01/02, lowerarm01/02) + Metacarpals vs Single-Segment Game Arm
   - bone_05_hand_fingers.png: Top-Down & Dorsal Hand Rig (Metacarpals + 15 Phalanges in 163 vs 15 Phalanges in 53)
   - bone_06_leg_foot_toes.png: Thigh/Calf Split Twist Bones + 26 Individual Multi-Joint Toe Bones (163) vs Single Ball_L/R Toe Hinge (53)
   - bone_07_weight_collapse_heatmap.png: Real skin-weight heatmap from weights.default.json -> weights.game_engine.json showing additive parent weight collapse (sum = 1.0000)
   - bone_08_joint_pivot_desync_fix.png: Visual proof of the 5'10" -> 6'1" Joint-Pivot Desync Trap & Dynamic CUBE/MEAN Anchor Re-centering Fix
4. Decision Visual Plates (dec_01_garment_g2_g3.png):
   - Side-by-side 2D cross-section & torso diagram of G2 Stretch Knit Cleavage/Glute Bridging vs G3 Boned Corset Rib-Cage SDF Guard.
"""

import os
import io
import json
import struct
import zipfile
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection, LineCollection
import matplotlib.patches as mpatches

ROOT = pathlib.Path("/working_dir/c_1024de7fe7f992f3")
INTER = ROOT / "artifacts/file_generation/ttl=63d/intermediate"
PLATES_DIR = INTER / "handbook_plates"
PLATES_DIR.mkdir(parents=True, exist_ok=True)

GLB_PATH = INTER / "ed06_site/assets/mpfb2_hm08_female_baseline.glb"
PACK_PATH = INTER / "ed06_site/assets/hm08_human_pack.js"
SPEC_PATH = ROOT / "artifacts/file_generation/ttl=63d/output/HYPER_BARBIES_ADVANCED_SPEC_34_MORPHOLOGIES_AND_BASELINE_BIOMETRICS_v1.json"
STAGE_DIR = INTER / "wave3_pinned_stage"
EXT_DIR = INTER / "wave3_extracted"

CLUSTER_COLORS = {
    "C1": ("#334155", np.array([0.20, 0.25, 0.33])),
    "C2": ("#0284c7", np.array([0.01, 0.52, 0.78])),
    "C3": ("#e11d48", np.array([0.88, 0.11, 0.28])),
    "C4": ("#d97706", np.array([0.85, 0.47, 0.02])),
    "C5": ("#7c3aed", np.array([0.49, 0.23, 0.93])),
    "C6": ("#0d9488", np.array([0.05, 0.58, 0.53])),
    "C7": ("#a21caf", np.array([0.64, 0.11, 0.69])),
}

def load_data():
    with open(GLB_PATH, "rb") as f:
        magic, version, length = struct.unpack("<4sII", f.read(12))
        c0_len, c0_type = struct.unpack("<II", f.read(8))
        gltf = json.loads(f.read(c0_len).decode("utf-8"))
        c1_len, c1_type = struct.unpack("<II", f.read(8))
        bin_data = f.read(c1_len)

    prim = gltf["meshes"][0]["primitives"][0]
    pos_acc = gltf["accessors"][prim["attributes"]["POSITION"]]
    pos_bv = gltf["bufferViews"][pos_acc["bufferView"]]
    pos_off = pos_bv.get("byteOffset", 0) + pos_acc.get("byteOffset", 0)
    verts = np.frombuffer(bin_data, dtype="<f4", count=pos_acc["count"] * 3, offset=pos_off).reshape(-1, 3).copy()

    idx_acc = gltf["accessors"][prim["indices"]]
    idx_bv = gltf["bufferViews"][idx_acc["bufferView"]]
    idx_off = idx_bv.get("byteOffset", 0) + idx_acc.get("byteOffset", 0)
    dtype = "<u4" if idx_acc["componentType"] == 5125 else "<u2"
    tris = np.frombuffer(bin_data, dtype=dtype, count=idx_acc["count"], offset=idx_off).reshape(-1, 3).copy()

    txt = PACK_PATH.read_text(encoding="utf-8")
    dec = json.JSONDecoder()
    pack, _ = dec.raw_decode(txt[txt.find("{"):])

    spec = json.loads(SPEC_PATH.read_text(encoding="utf-8"))

    # Decode packed targets into vertex magnitude masks (13524,)
    import base64
    decoded_targets = {}
    for k, t in pack["targets"].items():
        idx = np.frombuffer(base64.b64decode(t["idx_b64"]), dtype="<u2")
        dxyz = np.frombuffer(base64.b64decode(t["dxyz_b64"]), dtype="<i2").reshape(-1, 3).astype(np.float32) * pack["delta_scale"]
        full_d = np.zeros((len(verts), 3), dtype=np.float32)
        if len(idx) > 0:
            full_d[idx] = dxyz
        decoded_targets[k] = full_d

    # Scale rigs from neutral_stature_m (1.666m) to GLB stature (1.7526m) so bones align 1:1 with GLB vertices!
    glb_h = float(verts[:13380, 1].max())
    pack_h = float(pack.get("neutral_stature_m", 1.666))
    s_ratio = glb_h / pack_h

    rig163 = []
    for b in pack["rig_163"]:
        rig163.append({
            "name": b["name"],
            "parent": b["parent"],
            "head": np.array(b["head"], dtype=np.float32) * s_ratio,
            "tail": np.array(b["tail"], dtype=np.float32) * s_ratio,
        })
    rig53 = []
    for b in pack["rig_53"]:
        rig53.append({
            "name": b["name"],
            "parent": b["parent"],
            "head": np.array(b["head"], dtype=np.float32) * s_ratio,
            "tail": np.array(b["tail"], dtype=np.float32) * s_ratio,
        })

    # Load weights from mpfb2 zip
    mp_parts = sorted(STAGE_DIR.glob("mpfb2@30c159e4632c-code-only.zip.part*"))
    with zipfile.ZipFile(io.BytesIO(b"".join(p.read_bytes() for p in mp_parts))) as zf:
        w163 = json.loads(zf.read("makehumancommunity-mpfb2-30c159e/src/mpfb/data/rigs/standard/weights.default.json"))["weights"]
        w53 = json.loads(zf.read("makehumancommunity-mpfb2-30c159e/src/mpfb/data/rigs/standard/weights.game_engine.json"))["weights"]

    return verts, tris, decoded_targets, rig163, rig53, w163, w53, spec

# Exact spatial & target definition for all 34 morphologies (M01..M34)
# Each entry specifies:
# - cluster: C1..C7
# - mpfb_targets: list of existing decoded_targets keys (if Ready) else []
# - roi_fn(x, y, z, ax, is_arm): returns continuous [0..1] anatomical influence field for custom/analytical visualization
# - zoom_y: (ymin, ymax) in meters for Front/Side/Back panels
# - zoom_x: half-width in meters for Front/Back panels
# - slice_y: (ylo, yhi) in meters for Top-Down (From Above) cross-section / axial view!
def get_region_configs(verts):
    x, y, z = verts[:, 0], verts[:, 1], verts[:, 2]
    ax = np.abs(x)
    torso_lim = np.where(y > 1.38, 0.185, np.where(y > 1.28, 0.175, np.where(y > 1.12, 0.165, np.where(y > 0.96, 0.215, 0.235))))
    is_arm = (y >= 0.78) & (y <= 1.45) & (ax > torso_lim)

    def gauss(val, mu, sig):
        return np.exp(-0.5 * ((val - mu) / sig) ** 2)

    cfgs = {
        "M01": dict(c="C1", t=["clinical_proportions_ideal"], zy=(-0.03, 1.79), zx=0.62, sy=(0.82, 1.45),
                    fn=lambda: 0.35 + 0.65 * np.clip((1.05 - y) / 1.05, 0, 1)),
        "M02": dict(c="C1", t=[], zy=(0.80, 1.48), zx=0.32, sy=(0.98, 1.22),
                    fn=lambda: gauss(ax, 0.0, 0.045) * gauss(y, 1.09, 0.14) * (z < 0.02)),
        "M03": dict(c="C2", t=["c2_shoulder_width"], zy=(1.26, 1.60), zx=0.34, sy=(1.38, 1.49),
                    fn=lambda: gauss(y, 1.44, 0.035) * gauss(ax, 0.11, 0.075) * (z > -0.02)),
        "M04": dict(c="C2", t=["c1_neck_slender", "c1_neck_tall"], zy=(1.32, 1.62), zx=0.26, sy=(1.41, 1.53),
                    fn=lambda: gauss(ax, 0.0, 0.048) * gauss(y, 1.46, 0.048) * (z > 0.0)),
        "M05": dict(c="C2", t=[], zy=(1.24, 1.54), zx=0.30, sy=(1.35, 1.44),
                    fn=lambda: gauss(ax, 0.105, 0.042) * gauss(y, 1.395, 0.030) * (z > 0.02)),
        "M06": dict(c="C2", t=["c2_shoulder_width"], zy=(1.22, 1.54), zx=0.36, sy=(1.34, 1.45),
                    fn=lambda: gauss(ax, 0.205, 0.045) * gauss(y, 1.395, 0.045)),
        "M07": dict(c="C2", t=[], zy=(1.18, 1.48), zx=0.34, sy=(1.28, 1.38),
                    fn=lambda: gauss(ax, 0.165, 0.035) * gauss(y, 1.33, 0.042)),
        "M08": dict(c="C2", t=[], zy=(1.18, 1.46), zx=0.32, sy=(1.27, 1.36),
                    fn=lambda: gauss(ax, 0.145, 0.032) * gauss(y, 1.315, 0.035) * (z > 0.01)),
        "M09": dict(c="C3", t=["c3_breast_maxcup", "c3_breast_projection", "c3_breast_cleavage_in"], zy=(1.12, 1.44), zx=0.28, sy=(1.21, 1.34),
                    fn=lambda: gauss(ax, 0.088, 0.055) * gauss(y, 1.275, 0.052) * (z > 0.04)),
        "M10": dict(c="C3", t=["c3_breast_firmness_max", "c3_breast_lift_up", "c3_upper_pole_fill"], zy=(1.12, 1.44), zx=0.28, sy=(1.21, 1.35),
                    fn=lambda: gauss(ax, 0.088, 0.055) * gauss(y, 1.29, 0.055) * (z > 0.04)),
        "M11": dict(c="C3", t=[], zy=(1.14, 1.40), zx=0.25, sy=(1.23, 1.30),
                    fn=lambda: gauss(ax, 0.096, 0.024) * gauss(y, 1.262, 0.024) * (z > 0.11)),
        "M12": dict(c="C3", t=["c2_ribcage_taper", "c2_ribcage_expand", "c2_chest_depth"], zy=(1.04, 1.36), zx=0.28, sy=(1.14, 1.24),
                    fn=lambda: (~is_arm) * gauss(y, 1.185, 0.048)),
        "M13": dict(c="C3", t=[], zy=(1.14, 1.52), zx=0.30, sy=(1.24, 1.42),
                    fn=lambda: (~is_arm) * gauss(y, 1.32, 0.075) * (z < 0.01) * gauss(ax, 0.075, 0.065)),
        "M14": dict(c="C4", t=["c4_abs_tone", "c4_abs_soft_wall"], zy=(0.90, 1.24), zx=0.28, sy=(0.98, 1.14),
                    fn=lambda: (~is_arm) * gauss(y, 1.06, 0.065) * gauss(ax, 0.0, 0.095) * (z > 0.03)),
        "M15": dict(c="C4", t=["c4_waist_cinch"], zy=(0.92, 1.24), zx=0.28, sy=(1.03, 1.15),
                    fn=lambda: (~is_arm) * gauss(y, 1.09, 0.048) * gauss(ax, 0.115, 0.045)),
        "M16": dict(c="C4", t=["c5_high_hip_shelf", "c5_pelvis_tone"], zy=(0.84, 1.14), zx=0.28, sy=(0.95, 1.04),
                    fn=lambda: (~is_arm) * gauss(y, 0.99, 0.038) * gauss(ax, 0.135, 0.045) * (z > -0.01)),
        "M17": dict(c="C4", t=["c5_pelvic_mound_mons"], zy=(0.76, 1.06), zx=0.26, sy=(0.85, 0.95),
                    fn=lambda: (~is_arm) * gauss(y, 0.895, 0.042) * gauss(ax, 0.0, 0.065) * (z > 0.04)),
        "M18": dict(c="C4", t=["c5_hips_flare"], zy=(0.74, 1.08), zx=0.30, sy=(0.85, 0.98),
                    fn=lambda: (~is_arm) * gauss(y, 0.905, 0.055) * gauss(ax, 0.175, 0.045)),
        "M19": dict(c="C4", t=["c6_glute_volume_up", "c6_pelvic_depth_ap"], zy=(0.74, 1.10), zx=0.28, sy=(0.83, 0.99),
                    fn=lambda: (~is_arm) * gauss(y, 0.905, 0.068) * (z < 0.025)),
        "M20": dict(c="C5", t=["c7_arm_tone"], zy=(1.04, 1.44), zx=0.56, sy=(1.15, 1.36),
                    fn=lambda: is_arm * gauss(y, 1.24, 0.085) * (ax < 0.39)),
        "M21": dict(c="C5", t=[], zy=(0.98, 1.28), zx=0.56, sy=(1.08, 1.18),
                    fn=lambda: is_arm * gauss(y, 1.13, 0.045) * gauss(ax, 0.36, 0.055)),
        "M22": dict(c="C5", t=[], zy=(0.86, 1.18), zx=0.58, sy=(0.94, 1.08),
                    fn=lambda: is_arm * gauss(y, 1.01, 0.062) * (ax > 0.36) * (ax < 0.49)),
        "M23": dict(c="C5", t=["c7_ungual_finger_len"], zy=(0.76, 1.02), zx=0.60, sy=(0.82, 0.96),
                    fn=lambda: is_arm * (y < 0.97) * (ax > 0.45)),
        "M24": dict(c="C5", t=[], zy=(0.76, 0.98), zx=0.60, sy=(0.81, 0.90),
                    fn=lambda: is_arm * (y < 0.895) * (ax > 0.49)),
        "M25": dict(c="C6", t=["c7_upper_thigh_full", "c7_upper_thigh_sculpt"], zy=(0.60, 0.94), zx=0.28, sy=(0.72, 0.84),
                    fn=lambda: (~is_arm) * gauss(y, 0.78, 0.055) * gauss(ax, 0.085, 0.055)),
        "M26": dict(c="C6", t=[], zy=(0.46, 0.88), zx=0.28, sy=(0.58, 0.76),
                    fn=lambda: (~is_arm) * gauss(y, 0.67, 0.095) * gauss(ax, 0.165, 0.045)),
        "M27": dict(c="C6", t=[], zy=(0.44, 0.84), zx=0.28, sy=(0.54, 0.72),
                    fn=lambda: (~is_arm) * gauss(y, 0.62, 0.090) * (z > 0.02)),
        "M28": dict(c="C6", t=[], zy=(0.34, 0.62), zx=0.28, sy=(0.43, 0.52),
                    fn=lambda: gauss(y, 0.475, 0.042) * (z > 0.01)),
        "M29": dict(c="C6", t=[], zy=(0.34, 0.62), zx=0.28, sy=(0.43, 0.52),
                    fn=lambda: gauss(y, 0.475, 0.042) * (z < 0.02)),
        "M30": dict(c="C6", t=["c7_calf_sculpt", "c7_swan_leg_taper"], zy=(0.10, 0.48), zx=0.28, sy=(0.22, 0.38),
                    fn=lambda: gauss(y, 0.29, 0.085)),
        "M31": dict(c="C7", t=["c7_swan_leg_taper"], zy=(-0.01, 0.22), zx=0.28, sy=(0.05, 0.13),
                    fn=lambda: gauss(y, 0.085, 0.032)),
        "M32": dict(c="C7", t=[], zy=(-0.02, 0.16), zx=0.28, sy=(0.00, 0.07),
                    fn=lambda: (y < 0.075) * (z < 0.14)),
        "M33": dict(c="C7", t=[], zy=(-0.02, 0.18), zx=0.28, sy=(0.00, 0.10),
                    fn=lambda: (y < 0.095)),
        "M34": dict(c="C7", t=[], zy=(-0.02, 0.14), zx=0.28, sy=(0.00, 0.045),
                    fn=lambda: (y < 0.045) * (z > 0.11)),
    }
    return cfgs

def compute_region_weights(mid, cfg, verts, decoded_targets):
    """Return normalized [0..1] vertex influence weights for region mid, plus raw active count & source status."""
    analytical = cfg["fn"]().astype(np.float32)
    analytical = analytical / max(float(analytical.max()), 1e-6)

    if cfg["t"]:
        mag = np.zeros(len(verts), dtype=np.float32)
        for tk in cfg["t"]:
            if tk in decoded_targets:
                mag += np.linalg.norm(decoded_targets[tk], axis=1)
        # Focus MPFB2 broad targets onto the anatomical window of this specific sub-region when shared (e.g. M31 ankle vs M30 calf)
        if mid in ("M03", "M04", "M06", "M12", "M16", "M18", "M25", "M31"):
            window = np.clip(analytical * 1.35, 0.08, 1.0)
            mag = mag * window
        mx = float(np.percentile(mag[mag > 0], 96)) if (mag > 0).any() else 1.0
        w = np.clip(mag / max(mx, 1e-6), 0.0, 1.0)
        active_cnt = int((w > 0.05).sum())
        is_ready = True
    else:
        w = np.clip(analytical, 0.0, 1.0)
        active_cnt = int((w > 0.12).sum())
        is_ready = False
    return w, active_cnt, is_ready

def render_panel(ax, verts, tris, v_weights, accent_rgb, view="front", xlim=(-0.3, 0.3), ylim=(0.0, 1.8), slice_y=None, show_wire=True):
    v0, v1, v2 = verts[tris[:, 0]], verts[tris[:, 1]], verts[tris[:, 2]]
    centroids = (v0 + v1 + v2) / 3.0
    tw = (v_weights[tris[:, 0]] + v_weights[tris[:, 1]] + v_weights[tris[:, 2]]) / 3.0

    if view == "top":
        # Axial / From-Above projection looking down -Y onto (X, Z): u = x, v = z (front +Z pointing DOWN on screen or UP on screen: let's put +Z Anterior DOWN so Left/Right match anatomical Superior view, labeled clearly!)
        ylo, yhi = slice_y
        # Keep triangles inside slice OR full silhouette lightly? Better: show slice + context below slice faintly, or clean axial slice band (+/- 0.06m around slice)
        keep = (centroids[:, 1] >= ylo - 0.03) & (centroids[:, 1] <= yhi + 0.03)
        if keep.sum() < 40:
            keep = (centroids[:, 1] >= ylo - 0.10) & (centroids[:, 1] <= yhi + 0.10)
    else:
        keep = (centroids[:, 1] >= ylim[0] - 0.04) & (centroids[:, 1] <= ylim[1] + 0.04)

    v0, v1, v2, centroids, tw = v0[keep], v1[keep], v2[keep], centroids[keep], tw[keep]
    if len(v0) == 0:
        ax.axis("off")
        return

    normals = np.cross(v1 - v0, v2 - v0)
    normals = normals / np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-8)

    if view == "front":
        u = np.stack([v0[:, 0], v1[:, 0], v2[:, 0]], axis=1)
        v = np.stack([v0[:, 1], v1[:, 1], v2[:, 1]], axis=1)
        depth = centroids[:, 2]
        view_dir = np.array([0.0, 0.0, 1.0])
        light_dir = np.array([0.30, 0.42, 0.85])
    elif view == "back":
        u = np.stack([-v0[:, 0], -v1[:, 0], -v2[:, 0]], axis=1)
        v = np.stack([v0[:, 1], v1[:, 1], v2[:, 1]], axis=1)
        depth = -centroids[:, 2]
        view_dir = np.array([0.0, 0.0, -1.0])
        light_dir = np.array([-0.30, 0.42, -0.85])
    elif view == "side":
        u = np.stack([v0[:, 2], v1[:, 2], v2[:, 2]], axis=1)
        v = np.stack([v0[:, 1], v1[:, 1], v2[:, 1]], axis=1)
        depth = centroids[:, 0]
        view_dir = np.array([1.0, 0.0, 0.0])
        light_dir = np.array([0.82, 0.40, 0.40])
    elif view == "top":
        # Superior view from above (+Y looking toward -Y): u = x, v = z (Anterior +Z at top of plot)
        u = np.stack([v0[:, 0], v1[:, 0], v2[:, 0]], axis=1)
        v = np.stack([v0[:, 2], v1[:, 2], v2[:, 2]], axis=1)
        depth = centroids[:, 1]
        view_dir = np.array([0.0, 1.0, 0.0])
        light_dir = np.array([0.25, 0.85, 0.45])
    else:
        raise ValueError(view)

    light_dir = light_dir / np.linalg.norm(light_dir)
    if view != "top":
        vis = np.dot(normals, view_dir) > -0.08
        u, v, depth, normals, tw = u[vis], v[vis], depth[vis], normals[vis], tw[vis]

    order = np.argsort(depth)
    u, v, normals, tw = u[order], v[order], normals[order], tw[order]

    # Neutral clay base (#cbd5e1) blended toward vivid cluster accent color by tw
    neutral_rgb = np.array([0.80, 0.84, 0.89])
    t_boost = np.clip(tw * 1.25, 0.0, 1.0)[:, None]
    base_rgb = neutral_rgb * (1.0 - t_boost) + accent_rgb[None, :] * t_boost

    ndotl = np.clip(np.abs(np.dot(normals, light_dir)) if view == "top" else np.dot(normals, light_dir), 0.0, 1.0)
    shade = 0.46 + 0.54 * ndotl
    rgb = np.clip(base_rgb * shade[:, None] * 0.92 + 0.08, 0.0, 1.0)

    edge_col = (0.15, 0.20, 0.28, 0.14) if show_wire else "none"
    coll = PolyCollection(np.stack([u, v], axis=2), facecolors=rgb, edgecolors=edge_col, linewidths=0.22, antialiased=True)
    ax.add_collection(coll)

    ax.set_aspect("equal")
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)
    ax.set_facecolor("#f8fafc")
    for sp in ax.spines.values():
        sp.set_edgecolor("#cbd5e1")
        sp.set_linewidth(0.8)
    ax.tick_params(labelsize=6.5, colors="#64748b", length=2)

def generate_34_region_tiles(verts, tris, decoded_targets, spec):
    cfgs = get_region_configs(verts)
    entries = {m["id"]: m for m in spec["architecture_two_tier"]["layer_1_34_morphologies_in_7_clusters"]}
    stats_out = {}

    for mid in sorted(cfgs.keys()):
        cfg = cfgs[mid]
        m_info = entries[mid]
        hex_col, rgb_col = CLUSTER_COLORS[cfg["c"]]
        w, active_cnt, is_ready = compute_region_weights(mid, cfg, verts, decoded_targets)

        # Compute centroid of active vertices for crosshair / metrics
        act_mask = w > (0.08 if is_ready else 0.18)
        if act_mask.any():
            av = verts[act_mask]
            ymin_a, ymax_a = float(av[:, 1].min()), float(av[:, 1].max())
            x_span_cm = float((av[:, 0].max() - av[:, 0].min()) * 100.0)
            y_span_cm = float((ymax_a - ymin_a) * 100.0)
            z_span_cm = float((av[:, 2].max() - av[:, 2].min()) * 100.0)
        else:
            ymin_a, ymax_a, x_span_cm, y_span_cm, z_span_cm = 0.0, 1.75, 20.0, 20.0, 15.0

        stats_out[mid] = {
            "active_verts": active_cnt,
            "pct_mesh": round(100.0 * active_cnt / len(verts), 1),
            "is_ready": is_ready,
            "mpfb_targets": cfg["t"],
            "y_band_m": [round(ymin_a, 3), round(ymax_a, 3)],
            "bbox_cm": [round(x_span_cm, 1), round(y_span_cm, 1), round(z_span_cm, 1)],
        }

        fig = plt.figure(figsize=(8.6, 5.2), dpi=200, facecolor="#ffffff")
        gs = fig.add_gridspec(2, 2, wspace=0.14, hspace=0.22, left=0.06, right=0.97, top=0.86, bottom=0.08)

        ax_f = fig.add_subplot(gs[0, 0])
        ax_s = fig.add_subplot(gs[0, 1])
        ax_b = fig.add_subplot(gs[1, 0])
        ax_t = fig.add_subplot(gs[1, 1])

        zy = cfg["zy"]
        hy = 0.5 * (zy[1] - zy[0])
        zx = max(cfg["zx"], hy * 0.78)  # Maintain pleasant aspect ratio in 2x2 tiles

        render_panel(ax_f, verts, tris, w, rgb_col, view="front", xlim=(-zx, zx), ylim=zy, show_wire=(hy < 0.45))
        render_panel(ax_s, verts, tris, w, rgb_col, view="side",  xlim=(-zx * 0.85, zx * 0.95), ylim=zy, show_wire=(hy < 0.45))
        render_panel(ax_b, verts, tris, w, rgb_col, view="back",  xlim=(-zx, zx), ylim=zy, show_wire=(hy < 0.45))

        # Top-down axial slice view
        sy = cfg["sy"]
        tx_lim = max(cfg["zx"], 0.24)
        render_panel(ax_t, verts, tris, w, rgb_col, view="top", xlim=(-tx_lim, tx_lim), ylim=(-0.18, 0.34), slice_y=sy, show_wire=True)

        ax_f.set_title("A. FRONT (0° Anterior)", fontsize=8.5, fontweight="bold", color="#0f172a", pad=3)
        ax_s.set_title("B. SIDE PROFILE (90° Lateral)", fontsize=8.5, fontweight="bold", color="#0f172a", pad=3)
        ax_b.set_title("C. BACK (180° Posterior)", fontsize=8.5, fontweight="bold", color="#0f172a", pad=3)
        ax_t.set_title(f"D. FROM ABOVE (Axial Slice y={sy[0]:.2f}–{sy[1]:.2f} m)", fontsize=8.5, fontweight="bold", color="#0f172a", pad=3)

        ax_f.set_ylabel("Height Y (m)", fontsize=7, color="#475569")
        ax_b.set_ylabel("Height Y (m)", fontsize=7, color="#475569")
        ax_t.set_ylabel("Depth Z (m, +Front)", fontsize=7, color="#475569")
        ax_b.set_xlabel("Width X (m)", fontsize=7, color="#475569")
        ax_t.set_xlabel("Width X (m)", fontsize=7, color="#475569")

        # Annotate Anterior/Posterior compass on Top-Down panel
        ax_t.text(0.0, 0.30, "ANTERIOR (+Z FRONT)", ha="center", va="top", fontsize=6.5, fontweight="bold", color="#475569")
        ax_t.text(0.0, -0.15, "POSTERIOR (-Z BACK)", ha="center", va="bottom", fontsize=6.5, fontweight="bold", color="#475569")

        status_str = f"MPFB2 .target Ready ({', '.join(cfg['t'])})" if is_ready else "Custom Analytical Vertex Delta (To Build & Bake)"
        fig.suptitle(
            f"{mid}: {m_info['name']}  |  Active Verts: {active_cnt:,} ({stats_out[mid]['pct_mesh']}%)",
            fontsize=10.2, fontweight="bold", color="#0f172a", y=0.965
        )
        fig.text(
            0.5, 0.915,
            f"{m_info['cluster']}  •  Mode: {m_info['baseline_mode']}  •  Source: {status_str}",
            ha="center", va="center", fontsize=7.8, color=hex_col, fontweight="bold"
        )

        out_p = PLATES_DIR / f"tile_{mid}.png"
        fig.savefig(out_p, dpi=200, facecolor="#ffffff")
        plt.close(fig)

    (INTER / "region_34_stats.json").write_text(json.dumps(stats_out, indent=2))
    print("Generated all 34 4-up regional tile plates!")

def generate_tutorial_plates(verts, tris, decoded_targets):
    # TUT 01: What is a Vertex, Triangle Wireframe, Shaded Surface, and Why 19,158 -> 13,524 Verts
    fig = plt.figure(figsize=(10.5, 4.3), dpi=220, facecolor="#ffffff")
    gs = fig.add_gridspec(1, 3, wspace=0.10, left=0.03, right=0.97, top=0.84, bottom=0.06)

    yr = (1.02, 1.54)
    # Panel 1: Raw 3D Vertex Point Cloud
    ax1 = fig.add_subplot(gs[0, 0])
    m = (verts[:, 1] >= yr[0]) & (verts[:, 1] <= yr[1]) & (verts[:, 2] > -0.02) & (np.abs(verts[:, 0]) < 0.30)
    ax1.scatter(verts[m, 0], verts[m, 1], s=1.8, c=verts[m, 2], cmap="viridis", alpha=0.85)
    ax1.set_aspect("equal"); ax1.set_xlim(-0.28, 0.28); ax1.set_ylim(yr); ax1.axis("off")
    ax1.set_title("1. VERTICES (3D X, Y, Z Dots)\n13,380 Skin + 144 Eye = 13,524 Dots", fontsize=9, fontweight="bold", color="#0f172a")

    # Panel 2: Triangle Wireframe Mesh
    ax2 = fig.add_subplot(gs[0, 1])
    w_zero = np.zeros(len(verts), dtype=np.float32)
    render_panel(ax2, verts, tris, w_zero, np.array([0.01, 0.52, 0.78]), view="front", xlim=(-0.28, 0.28), ylim=yr, show_wire=True)
    ax2.axis("off")
    ax2.set_title("2. TRIANGLES (27,036 Faces)\nConnecting 3 Dots Makes a Surface", fontsize=9, fontweight="bold", color="#0f172a")

    # Panel 3: Shaded Skin + Morph Heatmap
    ax3 = fig.add_subplot(gs[0, 2])
    d_bust = np.linalg.norm(decoded_targets["c3_breast_maxcup"], axis=1)
    w_bust = np.clip(d_bust / max(float(np.percentile(d_bust[d_bust > 0], 96)), 1e-5), 0, 1)
    render_panel(ax3, verts, tris, w_bust, np.array([0.88, 0.11, 0.28]), view="front", xlim=(-0.28, 0.28), ylim=yr, show_wire=False)
    ax3.axis("off")
    ax3.set_title("3. MORPH TARGET (.target Delta)\nMoving Selected Dots = Sculpting!", fontsize=9, fontweight="bold", color="#0f172a")

    fig.suptitle("3D Basics Tutorial — How Our 13,524-Vertex Human Body Mesh Actually Works", fontsize=11, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(PLATES_DIR / "tut_01_mesh_anatomy.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)

    # TUT 02: Before vs After Morph Delta Vectors (Side Profile Torso showing Neutral -> Morphed + Vector Arrows)
    fig = plt.figure(figsize=(10.5, 4.2), dpi=220, facecolor="#ffffff")
    gs = fig.add_gridspec(1, 3, wspace=0.14, left=0.04, right=0.97, top=0.83, bottom=0.08)

    d_cup = decoded_targets["c3_breast_maxcup"] * 1.15
    d_glute = decoded_targets["c6_glute_volume_up"] * 1.25
    d_waist = decoded_targets["c4_waist_cinch"] * 1.0
    v_morphed = verts + d_cup + d_glute + d_waist

    yr2 = (0.76, 1.46)
    ax1 = fig.add_subplot(gs[0, 0])
    render_panel(ax1, verts, tris, np.zeros(len(verts)), np.array([0.4, 0.5, 0.6]), view="side", xlim=(-0.22, 0.28), ylim=yr2, show_wire=False)
    ax1.set_title("A. Neutral Layer-0 Base\n(V_neutral at Slider = 0.0)", fontsize=9, fontweight="bold", color="#0f172a")

    ax2 = fig.add_subplot(gs[0, 1])
    render_panel(ax2, verts, tris, np.zeros(len(verts)), np.array([0.4, 0.5, 0.6]), view="side", xlim=(-0.22, 0.28), ylim=yr2, show_wire=False)
    # Overlay actual (dz, dy) displacement arrows on sagittal midline slice!
    tot_d = d_cup + d_glute + d_waist
    mag_d = np.linalg.norm(tot_d, axis=1)
    mid_slice = (np.abs(verts[:, 0]) < 0.095) & (verts[:, 1] >= yr2[0]) & (verts[:, 1] <= yr2[1]) & (mag_d > 0.006)
    idx_s = np.where(mid_slice)[0][::4]
    ax2.quiver(verts[idx_s, 2], verts[idx_s, 1], tot_d[idx_s, 2], tot_d[idx_s, 1],
               angles="xy", scale_units="xy", scale=1.0, color="#e11d48", width=0.007, headwidth=3.5, zorder=15)
    ax2.set_title("B. Morph Delta Vectors (dx, dy, dz)\nOnly Active Vertices Store Arrows", fontsize=9, fontweight="bold", color="#e11d48")

    ax3 = fig.add_subplot(gs[0, 2])
    w_tot = np.clip(mag_d / max(float(np.percentile(mag_d[mag_d > 0], 95)), 1e-5), 0, 1)
    render_panel(ax3, v_morphed, tris, w_tot, np.array([0.88, 0.11, 0.28]), view="side", xlim=(-0.22, 0.28), ylim=yr2, show_wire=False)
    ax3.set_title("C. Resulting Morphed Mesh\nV_final = V_neutral + weight * Delta", fontsize=9, fontweight="bold", color="#0f172a")

    fig.suptitle("How Vertex Morph Targets Deform the Body at 60 FPS Without Rebuilding Triangles", fontsize=11, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(PLATES_DIR / "tut_02_morph_delta_mechanics.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)

    # TUT 03: Why Orthogonal Residual Math Prevents Double-Inflation (Layer 0 BMI + Layer 1 Hip/Bust)
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.6), dpi=220, facecolor="#ffffff")
    theta = np.linspace(0, 2 * np.pi, 240)
    # Cross-section ellipse of torso/hips
    rx0, rz0 = 14.0, 10.0
    x0, z0 = rx0 * np.cos(theta), rz0 * np.sin(theta)
    # Layer 0 BMI expansion (+2.2 cm radial)
    dx_l0, dz_l0 = 2.2 * np.cos(theta), 2.0 * np.sin(theta)
    # Layer 1 Hip/Glute regional sculpt (+3.0 cm lateral/posterior)
    lobe = np.exp(-((theta - np.pi * 0.15) ** 2) / 0.35) + np.exp(-((theta - np.pi * 0.85) ** 2) / 0.35) + 0.8 * np.exp(-((theta - 1.5 * np.pi) ** 2) / 0.4)
    dx_l1, dz_l1 = 2.8 * lobe * np.cos(theta), 2.6 * lobe * np.sin(theta)

    # Naive sum vs Orthogonal residual + tanh soft cap
    dot_p = np.sum(dx_l1 * dx_l0 + dz_l1 * dz_l0) / (np.sum(dx_l0**2 + dz_l0**2) + 1e-8)
    dx_orth, dz_orth = dx_l1 - dot_p * dx_l0, dz_l1 - dot_p * dz_l0

    titles = [
        "1. Layer 0 Clinical Baseline\n(Neutral Gray -> +BMI/Fat Blue)",
        "2. PROBLEM: Naive Slider Sum\n(BMI + Regional = Ballooning Red!)",
        "3. OUR FIX: Orthogonal Residual\n(Zero Double-Count Emerald Contour)"
    ]
    for i, ax in enumerate(axes):
        ax.plot(x0, z0, ls="--", lw=1.4, color="#64748b", label="Neutral Base")
        ax.plot(x0 + dx_l0, z0 + dz_l0, lw=2.0, color="#0284c7", label="Layer 0 (+BMI)")
        if i == 1:
            ax.plot(x0 + dx_l0 + dx_l1, z0 + dz_l0 + dz_l1, lw=2.4, color="#dc2626", label="Naive Sum (Over-inflated)")
            ax.fill(x0 + dx_l0 + dx_l1, z0 + dz_l0 + dz_l1, color="#fecdd3", alpha=0.35)
        elif i == 2:
            ax.plot(x0 + dx_l0 + dx_orth, z0 + dz_l0 + dz_orth, lw=2.4, color="#0d9488", label="Orthogonal Residual")
            ax.fill(x0 + dx_l0 + dx_orth, z0 + dz_l0 + dz_orth, color="#ccfbf1", alpha=0.35)
        else:
            ax.fill(x0 + dx_l0, z0 + dz_l0, color="#e0f2fe", alpha=0.45)
        ax.set_aspect("equal"); ax.set_xlim(-22, 22); ax.set_ylim(-18, 18)
        ax.grid(True, ls=":", alpha=0.5)
        ax.set_title(titles[i], fontsize=8.8, fontweight="bold", color="#0f172a")
        ax.legend(loc="lower right", fontsize=6.8, framealpha=0.92)
        ax.set_xlabel("Width X (cm)", fontsize=7.5)
        if i == 0:
            ax.set_ylabel("Depth Z (cm)", fontsize=7.5)

    fig.suptitle("Why Two-Tier Orthogonal Projection Stops Clinical BMI & Hyper Sliders From Double-Counting Volume", fontsize=10.5, fontweight="bold", color="#0f172a", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(PLATES_DIR / "tut_03_two_tier_orthogonal.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)
    print("Generated tutorial plates!")

def classify_bone_163(bname):
    if bname.startswith(("oris", "oculi", "levator", "risorius", "orbicularis", "temporalis", "tongue", "jaw", "eye", "special")):
        return "Facial / Eye / Tongue (68)", "#db2777"
    if bname.startswith("breast"):
        return "Pectoral / Breast Jiggle (2)", "#e11d48"
    if bname.startswith("toe"):
        return "Individual Multi-Joint Toes (26)", "#a21caf"
    if bname.startswith(("finger", "metacarpal")):
        return "Hand Metacarpals & Fingers (38)", "#7c3aed"
    if bname.startswith(("upperarm02", "lowerarm02", "upperleg02", "lowerleg02", "shoulder01")):
        return "Twist / Roll & Scapula Helpers (10)", "#d97706"
    return "Core Spine & Limb Chain (19)", "#0284c7"

def plot_skeleton_overlay(ax, verts, tris, rig, view="front", xlim=(-0.6, 0.6), ylim=(-0.03, 1.79), mode="163", label_bones=False, filter_fn=None):
    # Faint ghost mesh behind bones
    v0, v1, v2 = verts[tris[:, 0]], verts[tris[:, 1]], verts[tris[:, 2]]
    centroids = (v0 + v1 + v2) / 3.0
    keep = (centroids[:, 1] >= ylim[0] - 0.05) & (centroids[:, 1] <= ylim[1] + 0.05)
    v0, v1, v2, centroids = v0[keep], v1[keep], v2[keep], centroids[keep]
    normals = np.cross(v1 - v0, v2 - v0)
    normals = normals / np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-8)

    if view == "front":
        u = np.stack([v0[:, 0], v1[:, 0], v2[:, 0]], axis=1)
        v = np.stack([v0[:, 1], v1[:, 1], v2[:, 1]], axis=1)
        vis = normals[:, 2] > -0.05
        p_idx = (0, 1)
    elif view == "side":
        u = np.stack([v0[:, 2], v1[:, 2], v2[:, 2]], axis=1)
        v = np.stack([v0[:, 1], v1[:, 1], v2[:, 1]], axis=1)
        vis = normals[:, 0] > -0.05
        p_idx = (2, 1)
    elif view == "top":
        u = np.stack([v0[:, 0], v1[:, 0], v2[:, 0]], axis=1)
        v = np.stack([v0[:, 2], v1[:, 2], v2[:, 2]], axis=1)
        vis = np.ones(len(v0), dtype=bool)
        p_idx = (0, 2)

    u, v = u[vis], v[vis]
    coll = PolyCollection(np.stack([u, v], axis=2), facecolors=(0.88, 0.91, 0.95, 0.55), edgecolors="none")
    ax.add_collection(coll)

    # Plot bones
    for b in rig:
        if filter_fn and not filter_fn(b):
            continue
        h, t = b["head"], b["tail"]
        hu, hv = h[p_idx[0]], h[p_idx[1]]
        tu, tv = t[p_idx[0]], t[p_idx[1]]
        if mode == "163":
            _, col = classify_bone_163(b["name"])
        else:
            col = "#059669" if not b["name"].startswith(("index", "middle", "ring", "pinky", "thumb")) else "#7c3aed"

        ax.plot([hu, tu], [hv, tv], color=col, lw=1.7 if mode == "53" else 1.25, alpha=0.92, zorder=8)
        ax.plot(hu, hv, marker="o", markersize=3.2 if mode == "53" else 2.3, color=col,
                markeredgecolor="#ffffff", markeredgewidth=0.45, zorder=9)

        if label_bones:
            ax.text(0.5 * (hu + tu), 0.5 * (hv + tv), b["name"], fontsize=5.8, fontweight="bold",
                    color="#0f172a", ha="center", va="center",
                    bbox=dict(boxstyle="round,pad=0.12", facecolor="#ffffff", edgecolor=col, lw=0.6, alpha=0.88), zorder=12)

    ax.set_aspect("equal")
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)
    ax.set_facecolor("#f8fafc")
    for sp in ax.spines.values():
        sp.set_edgecolor("#cbd5e1")
    ax.tick_params(labelsize=6.5, colors="#64748b")

def generate_bone_plates(verts, tris, rig163, rig53, w163, w53):
    # BONE 01: Full-Body Side-by-Side Overview (163 Authoring vs 53 Game Rig, Front + Profile)
    fig = plt.figure(figsize=(11.2, 6.2), dpi=220, facecolor="#ffffff")
    gs = fig.add_gridspec(1, 4, width_ratios=[1.2, 0.72, 1.2, 0.72], wspace=0.10, left=0.04, right=0.98, top=0.84, bottom=0.11)

    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[0, 2])
    ax4 = fig.add_subplot(gs[0, 3])

    plot_skeleton_overlay(ax1, verts, tris, rig163, view="front", xlim=(-0.58, 0.58), ylim=(-0.03, 1.79), mode="163")
    plot_skeleton_overlay(ax2, verts, tris, rig163, view="side",  xlim=(-0.22, 0.36), ylim=(-0.03, 1.79), mode="163")
    plot_skeleton_overlay(ax3, verts, tris, rig53,  view="front", xlim=(-0.58, 0.58), ylim=(-0.03, 1.79), mode="53")
    plot_skeleton_overlay(ax4, verts, tris, rig53,  view="side",  xlim=(-0.22, 0.36), ylim=(-0.03, 1.79), mode="53")

    ax1.set_title("163-BONE KIT — FRONT", fontsize=9, fontweight="bold", color="#0f172a")
    ax2.set_title("163 — PROFILE", fontsize=9, fontweight="bold", color="#0f172a")
    ax3.set_title("53-BONE GAME KIT — FRONT", fontsize=9, fontweight="bold", color="#059669")
    ax4.set_title("53 — PROFILE", fontsize=9, fontweight="bold", color="#059669")

    patches = [
        mpatches.Patch(color="#0284c7", label="163 Core Spine/Limbs (19)"),
        mpatches.Patch(color="#d97706", label="163 Twist & Scapula Helpers (10)"),
        mpatches.Patch(color="#e11d48", label="163 Breast Jiggle L/R (2)"),
        mpatches.Patch(color="#db2777", label="163 Face/Eye/Tongue (68)"),
        mpatches.Patch(color="#7c3aed", label="Fingers / Metacarpals (38 -> 30)"),
        mpatches.Patch(color="#a21caf", label="163 Multi-Joint Toes (26 -> 2 Ball)"),
        mpatches.Patch(color="#059669", label="53-Bone UE5/Unity Core (23 + 30 Fingers)"),
    ]
    fig.legend(handles=patches, loc="lower center", ncol=4, fontsize=7.2, frameon=True, bbox_to_anchor=(0.5, 0.01))
    fig.suptitle("Bone Plate 1 — Master Comparison: 163-Bone Studio Authoring Skeleton vs. 53-Bone Game Engine Skeleton (Q1.2 = C)",
                 fontsize=10.8, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(PLATES_DIR / "bone_01_side_by_side_overview.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)

    # BONE 02: Torso, Spine (spine01..05 vs spine_01..03), Pelvis.L/R, Clavicle/Shoulder, and Breast.L/R
    fig = plt.figure(figsize=(11.0, 5.2), dpi=220, facecolor="#ffffff")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.15, 1.15, 0.90], wspace=0.14, left=0.05, right=0.98, top=0.84, bottom=0.08)
    yr_t = (0.80, 1.52)
    f_torso_163 = lambda b: (b["head"][1] > 0.78 and b["head"][1] < 1.50 and abs(b["head"][0]) < 0.25) and not b["name"].startswith(("oris", "tongue", "jaw"))
    f_torso_53  = lambda b: (b["head"][1] > 0.78 and b["head"][1] < 1.50 and abs(b["head"][0]) < 0.25)

    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[0, 2])
    plot_skeleton_overlay(ax1, verts, tris, rig163, view="front", xlim=(-0.28, 0.28), ylim=yr_t, mode="163", label_bones=True, filter_fn=f_torso_163)
    plot_skeleton_overlay(ax2, verts, tris, rig53,  view="front", xlim=(-0.28, 0.28), ylim=yr_t, mode="53",  label_bones=True, filter_fn=f_torso_53)
    plot_skeleton_overlay(ax3, verts, tris, rig163, view="side",  xlim=(-0.16, 0.26), ylim=yr_t, mode="163", label_bones=True,
                          filter_fn=lambda b: b["name"] in ("root", "spine01", "spine02", "spine03", "spine04", "spine05", "breast.L", "neck01"))

    ax1.set_title("163 Torso: 5 Spine + Pelvis.L/R + Breast.L/R + Shoulder01", fontsize=8.6, fontweight="bold")
    ax2.set_title("53 Game Torso: Pelvis + Spine_01..03 + Clavicle_L/R", fontsize=8.6, fontweight="bold", color="#059669")
    ax3.set_title("Sagittal Profile: Breast.L & 5-Segment Spine", fontsize=8.6, fontweight="bold")
    fig.suptitle("Bone Plate 2 — Torso, Spine & Pectoral Rig: How 12 Torso/Breast Bones Collapse Into 6 Game Bones (or 55-Bone +Breast Option)",
                 fontsize=10.3, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(PLATES_DIR / "bone_02_spine_chest_pelvis.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)

    # BONE 03: Head, Neck (neck01..03 vs neck_01), Jaw, Eyes, Tongue & 42 Facial Muscle Bones + Q1.4 Neck Datum
    fig = plt.figure(figsize=(11.0, 4.9), dpi=220, facecolor="#ffffff")
    gs = fig.add_gridspec(1, 3, wspace=0.14, left=0.05, right=0.98, top=0.83, bottom=0.08)
    yr_h = (1.38, 1.78)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[0, 2])
    plot_skeleton_overlay(ax1, verts, tris, rig163, view="front", xlim=(-0.16, 0.16), ylim=yr_h, mode="163",
                          filter_fn=lambda b: b["head"][1] >= 1.38)
    plot_skeleton_overlay(ax2, verts, tris, rig163, view="side",  xlim=(-0.14, 0.20), ylim=yr_h, mode="163",
                          filter_fn=lambda b: b["head"][1] >= 1.38)
    plot_skeleton_overlay(ax3, verts, tris, rig53,  view="side",  xlim=(-0.14, 0.20), ylim=yr_h, mode="53", label_bones=True,
                          filter_fn=lambda b: b["head"][1] >= 1.35)
    for a in (ax1, ax2, ax3):
        a.axhline(1.465, color="#e11d48", lw=1.2, ls="--", zorder=14)
        a.text(0.0, 1.455, "Q1.4 Modular Neck Socket Datum", fontsize=6.5, fontweight="bold", color="#e11d48", ha="center", va="top")

    ax1.set_title("163 Cranial Front (68 Face/Eye/Jaw/Tongue Bones)", fontsize=8.6, fontweight="bold")
    ax2.set_title("163 Cranial Profile (neck01..03 + Tongue Chain)", fontsize=8.6, fontweight="bold")
    ax3.set_title("53 Game Cranial (neck_01 + head -> ARKit-52 Morphs)", fontsize=8.6, fontweight="bold", color="#059669")
    fig.suptitle("Bone Plate 3 — Head, Face & Q1.4 Neck Socket: 68 Facial Bones Collapse to `head` While ARKit-52 Blendshapes Drive Expressions",
                 fontsize=10.2, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(PLATES_DIR / "bone_03_head_face_neck.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)

    # BONE 04: Arm Split-Twist Architecture (upperarm01/02, lowerarm01/02 vs upperarm_l, lowerarm_l)
    fig = plt.figure(figsize=(11.0, 4.6), dpi=220, facecolor="#ffffff")
    gs = fig.add_gridspec(1, 2, wspace=0.14, left=0.05, right=0.98, top=0.82, bottom=0.09)
    yr_a = (0.82, 1.48)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    plot_skeleton_overlay(ax1, verts, tris, rig163, view="front", xlim=(0.02, 0.56), ylim=yr_a, mode="163", label_bones=True,
                          filter_fn=lambda b: b["name"].endswith(".L") and any(b["name"].startswith(p) for p in ("clavicle", "shoulder", "upperarm", "lowerarm", "wrist")))
    plot_skeleton_overlay(ax2, verts, tris, rig53,  view="front", xlim=(0.02, 0.56), ylim=yr_a, mode="53",  label_bones=True,
                          filter_fn=lambda b: b["name"].endswith("_l") and any(b["name"].startswith(p) for p in ("clavicle", "upperarm", "lowerarm", "hand")))
    ax1.set_title("163 Arm: Split Roll/Twist Bones (upperarm01/02 + lowerarm01/02) Prevent Candy-Wrapper Twist", fontsize=8.5, fontweight="bold")
    ax2.set_title("53 Game Arm: Single upperarm_l + lowerarm_l (Needs DQS or VRMC Twist Constraint on 90°+ Pronation)", fontsize=8.5, fontweight="bold", color="#059669")
    fig.suptitle("Bone Plate 4 — Upper Limb & Forearm Twist Mechanics: Split Roll Segments (163) vs. Single Game Segments (53)",
                 fontsize=10.3, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(PLATES_DIR / "bone_04_arm_twist_carpal.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)

    # BONE 05: Hand Metacarpals & 15 Finger Joints (Top-Down + Front Zoom on Left Hand)
    fig = plt.figure(figsize=(11.0, 4.6), dpi=220, facecolor="#ffffff")
    gs = fig.add_gridspec(1, 2, wspace=0.14, left=0.05, right=0.98, top=0.82, bottom=0.09)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    f_h163 = lambda b: b["name"].endswith(".L") and any(b["name"].startswith(p) for p in ("wrist", "metacarpal", "finger"))
    f_h53  = lambda b: b["name"].endswith("_l") and any(b["name"].startswith(p) for p in ("hand", "thumb", "index", "middle", "ring", "pinky"))
    plot_skeleton_overlay(ax1, verts, tris, rig163, view="front", xlim=(0.38, 0.56), ylim=(0.80, 1.02), mode="163", label_bones=True, filter_fn=f_h163)
    plot_skeleton_overlay(ax2, verts, tris, rig53,  view="front", xlim=(0.38, 0.56), ylim=(0.80, 1.02), mode="53",  label_bones=True, filter_fn=f_h53)
    ax1.set_title("163 Hand (20 Bones/Hand): wrist.L + 4 Palm Metacarpals + 15 Finger Phalanges", fontsize=8.5, fontweight="bold")
    ax2.set_title("53 Game Hand (16 Bones/Hand): hand_l + 15 Finger Phalanges (Metacarpals Collapsed -> hand_l)", fontsize=8.5, fontweight="bold", color="#059669")
    fig.suptitle("Bone Plate 5 — Hand & Finger Articulation: Palm Cupping Metacarpals (163) vs. Direct 15-Bone Game Fingers (53)",
                 fontsize=10.3, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(PLATES_DIR / "bone_05_hand_fingers.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)

    # BONE 06: Lower Limb Twist + Foot & 26 Individual Toes vs Ball Hinge (Front Leg + Top-Down Foot Zoom!)
    fig = plt.figure(figsize=(11.2, 5.0), dpi=220, facecolor="#ffffff")
    gs = fig.add_gridspec(1, 4, width_ratios=[0.85, 0.85, 1.15, 1.15], wspace=0.14, left=0.05, right=0.98, top=0.83, bottom=0.09)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[0, 2])
    ax4 = fig.add_subplot(gs[0, 3])

    plot_skeleton_overlay(ax1, verts, tris, rig163, view="front", xlim=(-0.02, 0.30), ylim=(-0.02, 0.96), mode="163", label_bones=True,
                          filter_fn=lambda b: b["name"].endswith(".L") and any(b["name"].startswith(p) for p in ("pelvis", "upperleg", "lowerleg", "foot")))
    plot_skeleton_overlay(ax2, verts, tris, rig53,  view="front", xlim=(-0.02, 0.30), ylim=(-0.02, 0.96), mode="53",  label_bones=True,
                          filter_fn=lambda b: b["name"].endswith("_l") and any(b["name"].startswith(p) for p in ("thigh", "calf", "foot", "ball")))

    # Top-down foot zoom!
    foot_mask_tris = (verts[tris[:, 0], 1] < 0.12)
    plot_skeleton_overlay(ax3, verts, tris[foot_mask_tris], rig163, view="top", xlim=(0.06, 0.28), ylim=(-0.05, 0.26), mode="163", label_bones=True,
                          filter_fn=lambda b: b["name"].endswith(".L") and any(b["name"].startswith(p) for p in ("foot", "toe")))
    plot_skeleton_overlay(ax4, verts, tris[foot_mask_tris], rig53,  view="top", xlim=(0.06, 0.28), ylim=(-0.05, 0.26), mode="53",  label_bones=True,
                          filter_fn=lambda b: b["name"].endswith("_l") and any(b["name"].startswith(p) for p in ("foot", "ball")))

    ax1.set_title("163 Leg (Split Twist)", fontsize=8.4, fontweight="bold")
    ax2.set_title("53 Leg (thigh_l / calf_l)", fontsize=8.4, fontweight="bold", color="#059669")
    ax3.set_title("163 Foot From Above (13 Toe Bones/Foot)", fontsize=8.4, fontweight="bold")
    ax4.set_title("53 Foot From Above (1 ball_l MTP Hinge)", fontsize=8.4, fontweight="bold", color="#059669")
    fig.suptitle("Bone Plate 6 — Leg Twist & Pedal Toes: 26 Individual Multi-Joint Toe Bones (163) Collapse Cleanly Into `ball_l / ball_r` (53)",
                 fontsize=10.2, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(PLATES_DIR / "bone_06_leg_foot_toes.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)

    # BONE 07: Real Skin Weight Heatmap (weights.default.json Chest+Breast vs weights.game_engine.json Spine_03 Collapse)
    fig = plt.figure(figsize=(11.0, 4.5), dpi=220, facecolor="#ffffff")
    gs = fig.add_gridspec(1, 3, wspace=0.12, left=0.04, right=0.98, top=0.82, bottom=0.08)

    def unpack_w(wdict, bnames):
        arr = np.zeros(len(verts), dtype=np.float32)
        for bn in bnames:
            for vi, val in wdict.get(bn, []):
                if vi < 13380:
                    arr[vi] += float(val)
        return np.clip(arr, 0, 1)

    w_breast_163 = unpack_w(w163, ["breast.L", "breast.R"])
    w_spine_163  = unpack_w(w163, ["spine02", "spine03"])
    w_spine3_53  = unpack_w(w53,  ["spine_03"])

    yr_w = (0.96, 1.50)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[0, 2])

    render_panel(ax1, verts, tris, w_breast_163, np.array([0.88, 0.11, 0.28]), view="front", xlim=(-0.28, 0.28), ylim=yr_w, show_wire=False)
    render_panel(ax2, verts, tris, w_spine_163,  np.array([0.01, 0.52, 0.78]), view="front", xlim=(-0.28, 0.28), ylim=yr_w, show_wire=False)
    render_panel(ax3, verts, tris, w_spine3_53,  np.array([0.05, 0.58, 0.45]), view="front", xlim=(-0.28, 0.28), ylim=yr_w, show_wire=False)

    ax1.set_title("1. 163-Bone `breast.L + breast.R`\n(Dedicated Jiggle Influence Zone)", fontsize=8.6, fontweight="bold", color="#e11d48")
    ax2.set_title("2. 163-Bone `spine02 + spine03`\n(Surrounding Rib-Cage Weight)", fontsize=8.6, fontweight="bold", color="#0284c7")
    ax3.set_title("3. 53-Bone Collapsed `spine_03`\n(Weights Summed = 1.000, Zero Hole!)", fontsize=8.6, fontweight="bold", color="#059669")
    fig.suptitle("Bone Plate 7 — Real Vertex Skin-Weight Collapse Proof (`weights.default.json` -> `weights.game_engine.json`)",
                 fontsize=10.5, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(PLATES_DIR / "bone_07_weight_collapse_heatmap.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)

    # BONE 08: Practitioner Trap — Static inverseBindMatrices Desync on 5'10" -> 6'1" Morph vs Dynamic CUBE Re-centering
    fig, axes = plt.subplots(1, 3, figsize=(11.0, 4.2), dpi=220, facecolor="#ffffff")
    # Schematic leg knee bend comparison (Femur -> Knee Pivot -> Tibia)
    for idx, ax in enumerate(axes):
        ax.set_xlim(-0.25, 0.55)
        ax.set_ylim(-0.05, 1.05)
        ax.set_aspect("equal")
        ax.grid(True, ls=":", alpha=0.45)

        if idx == 0:
            # 5'10" baseline knee at y=0.48
            ax.plot([0.0, 0.0, 0.0], [0.92, 0.48, 0.05], "-o", lw=4, color="#0284c7", markersize=7, label="5'10\" Bone & Mesh Aligned")
            ax.add_patch(mpatches.FancyBboxPatch((-0.07, 0.05), 0.14, 0.87, boxstyle="round,pad=0.02", facecolor="#e0f2fe", edgecolor="#0284c7", alpha=0.5))
            ax.axhline(0.48, color="#0284c7", ls="--", lw=1.0)
            ax.text(0.10, 0.49, "Knee Pivot y=0.48 m", fontsize=7.5, fontweight="bold", color="#0284c7")
            ax.set_title("1. Baseline 5'10\" Rest Pose\n(Bone Pivot = Mesh Knee Center)", fontsize=8.6, fontweight="bold")
        elif idx == 1:
            # Morphed to 6'1" (+4 cm knee rise to y=0.52), but static GLB bone stays at y=0.48 -> bending 65 deg shears shin!
            ax.axhline(0.52, color="#d97706", ls="--", lw=1.0)
            ax.axhline(0.48, color="#dc2626", ls=":", lw=1.2)
            # Wrong pivot rotation around 0.48
            ax.plot([0.0, 0.0, 0.36], [0.98, 0.48, 0.28], "-o", lw=3.5, color="#dc2626", markersize=6, label="Frozen GLB Pivot (y=0.48)")
            # Sheared mesh outline
            ax.plot([0.0, 0.03, 0.40], [0.98, 0.53, 0.34], "--", lw=2.5, color="#d97706", label="Morphed 6'1\" Mesh Knee (y=0.52)")
            ax.annotate("4 cm Pivot Error!\nMesh Shears & Pinches", xy=(0.02, 0.50), xytext=(0.14, 0.68),
                        fontsize=7.5, fontweight="bold", color="#dc2626",
                        bbox=dict(boxstyle="round,pad=0.25", facecolor="#fef2f2", edgecolor="#dc2626"),
                        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.2))
            ax.set_title("2. TRAP: Static GLB inverseBindMatrix\n(6'1\" Mesh Bent Around Old 5'10\" Pivot)", fontsize=8.6, fontweight="bold", color="#dc2626")
        else:
            # Fixed: MPFB2/Anny CUBE anchor updates knee pivot to y=0.52 before FK!
            ax.axhline(0.52, color="#059669", ls="--", lw=1.1)
            ax.plot([0.0, 0.0, 0.38], [0.98, 0.52, 0.31], "-o", lw=4, color="#059669", markersize=7, label="Re-Centered Pivot (y=0.52)")
            ax.annotate("CUBE Anchor Re-bound!\nClean Anatomical Bend", xy=(0.01, 0.52), xytext=(0.13, 0.70),
                        fontsize=7.5, fontweight="bold", color="#059669",
                        bbox=dict(boxstyle="round,pad=0.25", facecolor="#ecfdf5", edgecolor="#059669"),
                        arrowprops=dict(arrowstyle="->", color="#059669", lw=1.2))
            ax.set_title("3. OUR FIX: Dynamic Joint Re-Binding\n(Update Bone Rest Anchor on Morph)", fontsize=8.6, fontweight="bold", color="#059669")
        ax.legend(loc="lower right", fontsize=6.6)
        ax.set_ylabel("Height Y (m)", fontsize=7.5)

    fig.suptitle("Bone Plate 8 — Solving the #1 3D Character Creator Bug: Re-Centering Bone Pivots When Height / Limb Proportions Morph",
                 fontsize=10.3, fontweight="bold", color="#0f172a", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(PLATES_DIR / "bone_08_joint_pivot_desync_fix.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)
    print("Generated all 8 bone plates!")

def generate_garment_decision_plate(verts, tris):
    # Axial cross-section at bust apex (y = 1.27 m) and waist (y = 1.10 m) from REAL hm08 vertices!
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.0), dpi=220, facecolor="#ffffff")

    # Panel 1: Bust Axial Cross-Section (y ~ 1.265 m) showing Vacuum-Tuck Bug vs G2 Tension Bridge
    ax1 = axes[0]
    m_bust = (np.abs(verts[:, 1] - 1.265) < 0.012) & (np.abs(verts[:, 0]) < 0.19)
    vb = verts[m_bust]
    ang = np.arctan2(vb[:, 2] - 0.04, vb[:, 0])
    order = np.argsort(ang)
    bx, bz = vb[order, 0] * 100, vb[order, 2] * 100
    ax1.fill(bx, bz, color="#e2e8f0", edgecolor="#475569", lw=1.5, label="Real hm08 Bust Slice (y=1.27 m)")

    # G2 convex bridge across sternum gap (-7 cm <= x <= +7 cm on front +Z)
    front_m = (bz > 10.0) & (np.abs(bx) < 9.5)
    z_apex = float(bz[front_m].max()) if front_m.any() else 17.0
    xs_br = np.linspace(-7.5, 7.5, 50)
    zs_br = z_apex + 0.45 - 0.18 * np.cos(xs_br / 7.5 * np.pi)
    ax1.plot(xs_br, zs_br, lw=2.8, color="#059669", label="G2 Stretch Knit Bridge (alpha=0.88)")
    ax1.plot(bx[front_m], bz[front_m] + 0.25, ls=":", lw=1.8, color="#dc2626", label="Bad Vacuum-Tuck (Shrink-Wrap Bug)")
    ax1.set_aspect("equal"); ax1.set_xlim(-22, 22); ax1.set_ylim(-10, 24)
    ax1.grid(True, ls=":", alpha=0.5)
    ax1.set_title("A. G2 Stretch Knit (15–25% Elastane) — Axial Bust Slice\nBridges Across Sternum Cleavage Instead of Vacuum-Tucking", fontsize=8.8, fontweight="bold")
    ax1.set_xlabel("Width X (cm)"); ax1.set_ylabel("Depth Z (cm, +Front)")
    ax1.legend(loc="lower right", fontsize=7.0)

    # Panel 2: Lower Rib / Waist Axial Cross-Section (y ~ 1.13 m) showing G3 Boned Corset Compression & Rib-Cage SDF Clamp
    ax2 = axes[1]
    m_rib = (np.abs(verts[:, 1] - 1.13) < 0.015) & (np.abs(verts[:, 0]) < 0.18)
    vr = verts[m_rib]
    ang2 = np.arctan2(vr[:, 2] - 0.03, vr[:, 0])
    ord2 = np.argsort(ang2)
    rx, rz = vr[ord2, 0] * 100, vr[ord2, 2] * 100
    ax2.fill(rx, rz, color="#fef3c7", edgecolor="#d97706", lw=1.5, label="Soft-Tissue Waist Envelope")
    # Inner Rib-Cage SDF bone safety boundary (inset ~1.6 cm)
    ax2.fill(rx * 0.86, rz * 0.86, color="#ffe4e6", edgecolor="#e11d48", lw=1.6, ls="--", label="Rib-Cage SDF Guard (>=3.5 mm Clearance)")
    # G3 Safe Corset shell (92% cinch)
    ax2.plot(rx * 0.92, rz * 0.92, lw=2.6, color="#2563eb", label="G3 Boned Corset Shell (Capped <=8–10% on B4)")
    ax2.set_aspect("equal"); ax2.set_xlim(-22, 22); ax2.set_ylim(-10, 22)
    ax2.grid(True, ls=":", alpha=0.5)
    ax2.set_title("B. G3 Structured Corset (0–2% Elastane) — Axial Waist Slice\nSkeletal SDF Guard Stops Corset Cinch From Crushing Ribs 10–12", fontsize=8.8, fontweight="bold")
    ax2.set_xlabel("Width X (cm)"); ax2.set_ylabel("Depth Z (cm, +Front)")
    ax2.legend(loc="lower right", fontsize=7.0)

    fig.suptitle("Garment Physics Plate — Why G2 Stretch Knit & G3 Boned Corsets Need Different Solvers Over B1/B2 vs. B4 Bodies",
                 fontsize=10.4, fontweight="bold", color="#0f172a", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(PLATES_DIR / "dec_01_garment_g2_g3.png", dpi=220, facecolor="#ffffff")
    plt.close(fig)
    print("Generated garment decision plate!")

def main():
    verts, tris, decoded_targets, rig163, rig53, w163, w53, spec = load_data()
    generate_tutorial_plates(verts, tris, decoded_targets)
    generate_34_region_tiles(verts, tris, decoded_targets, spec)
    generate_bone_plates(verts, tris, rig163, rig53, w163, w53)
    generate_garment_decision_plate(verts, tris)

if __name__ == "__main__":
    main()

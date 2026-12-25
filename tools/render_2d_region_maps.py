#!/usr/bin/env python3
"""Render high-DPI 2D anatomical region-mapping plates directly from mpfb2_hm08_female_baseline.glb."""
import json
import struct
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

GLB_PATH = "artifacts/file_generation/ttl=63d/intermediate/ed06_site/assets/mpfb2_hm08_female_baseline.glb"
OUT_PLATE1 = "artifacts/file_generation/ttl=63d/intermediate/plate1_full_body_3view.png"
OUT_PLATE2 = "artifacts/file_generation/ttl=63d/intermediate/plate2_torso_pelvis_zoom.png"

CLUSTER_COLORS = {
    "C1": np.array([0.39, 0.45, 0.55]),  # Slate (Global / Head / Spine)
    "C2": np.array([0.08, 0.52, 0.78]),  # Cerulean Blue (Neck, Clavicle, Shoulder, Axilla)
    "C3": np.array([0.85, 0.24, 0.42]),  # Crimson Rose (Upper Torso, Chest, Rib Cage, Scapula)
    "C4": np.array([0.90, 0.52, 0.12]),  # Amber Orange (Abdomen, Waist, Pelvis, Glutes)
    "C5": np.array([0.48, 0.34, 0.78]),  # Royal Violet (Upper Limbs & Hands)
    "C6": np.array([0.11, 0.62, 0.48]),  # Emerald Teal (Thigh, Knee, Lower Leg)
    "C7": np.array([0.65, 0.28, 0.58]),  # Plum Magenta (Ankle, Foot, Arch, Pedal Digits)
}

CLUSTER_HEX = {
    "C1": "#475569",
    "C2": "#0284c7",
    "C3": "#db2777",
    "C4": "#d97706",
    "C5": "#7c3aed",
    "C6": "#0d9488",
    "C7": "#a21caf",
}

def load_glb(path):
    with open(path, "rb") as f:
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
    return verts, tris

def classify_triangle_cluster(centroids):
    x, y, z = centroids[:, 0], centroids[:, 1], centroids[:, 2]
    ax = np.abs(x)
    clusters = np.full(len(x), "C1", dtype="<U2")

    torso_lim = np.where(
        y > 1.38, 0.185,
        np.where(y > 1.28, 0.175,
        np.where(y > 1.12, 0.165,
        np.where(y > 0.96, 0.215, 0.235)))
    )
    is_arm = (y >= 0.78) & (y <= 1.45) & (ax > torso_lim)

    clusters[y < 0.125] = "C7"
    clusters[(y >= 0.125) & (y < 0.845)] = "C6"
    is_c4 = ((y >= 0.845) & (y < 1.155) & (~is_arm)) | ((y >= 0.805) & (y < 0.845) & (z < 0.025) & (~is_arm))
    clusters[is_c4] = "C4"
    clusters[(y >= 1.155) & (y < 1.385) & (~is_arm)] = "C3"
    is_c2 = ((y >= 1.385) & (y < 1.525)) | (is_arm & (y >= 1.335) & (ax < 0.255))
    clusters[is_c2] = "C2"
    clusters[is_arm & (~is_c2)] = "C5"
    clusters[y >= 1.525] = "C1"
    return clusters

def render_ortho_view(ax, verts, tris, clusters, view="front", y_range=(0.0, 1.78), highlight_subzones=False):
    v0, v1, v2 = verts[tris[:, 0]], verts[tris[:, 1]], verts[tris[:, 2]]
    centroids = (v0 + v1 + v2) / 3.0

    keep = (centroids[:, 1] >= y_range[0] - 0.03) & (centroids[:, 1] <= y_range[1] + 0.03)
    v0, v1, v2, centroids, c_sub = v0[keep], v1[keep], v2[keep], centroids[keep], clusters[keep]

    normals = np.cross(v1 - v0, v2 - v0)
    normals = normals / np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-8)

    if view == "front":
        u = np.stack([v0[:, 0], v1[:, 0], v2[:, 0]], axis=1)
        v = np.stack([v0[:, 1], v1[:, 1], v2[:, 1]], axis=1)
        depth = centroids[:, 2]
        view_dir = np.array([0.0, 0.0, 1.0])
        light_dir = np.array([0.32, 0.45, 0.83])
    elif view == "back":
        u = np.stack([-v0[:, 0], -v1[:, 0], -v2[:, 0]], axis=1)
        v = np.stack([v0[:, 1], v1[:, 1], v2[:, 1]], axis=1)
        depth = -centroids[:, 2]
        view_dir = np.array([0.0, 0.0, -1.0])
        light_dir = np.array([-0.32, 0.45, -0.83])
    elif view == "side":
        u = np.stack([v0[:, 2], v1[:, 2], v2[:, 2]], axis=1)
        v = np.stack([v0[:, 1], v1[:, 1], v2[:, 1]], axis=1)
        depth = centroids[:, 0]
        view_dir = np.array([1.0, 0.0, 0.0])
        light_dir = np.array([0.82, 0.42, 0.38])
    else:
        raise ValueError(view)

    light_dir = light_dir / np.linalg.norm(light_dir)
    vis = np.dot(normals, view_dir) > -0.05
    u, v, depth, normals, c_sub, centroids = u[vis], v[vis], depth[vis], normals[vis], c_sub[vis], centroids[vis]

    order = np.argsort(depth)
    u, v, normals, c_sub, centroids = u[order], v[order], normals[order], c_sub[order], centroids[order]

    base_rgb = np.array([CLUSTER_COLORS[k] for k in c_sub])

    if highlight_subzones:
        cy, cx, cz = centroids[:, 1], np.abs(centroids[:, 0]), centroids[:, 2]
        base_rgb[(c_sub == "C3") & (cy < 1.225) & (cz > -0.02)] = np.array([0.92, 0.38, 0.48])
        base_rgb[(c_sub == "C4") & (cy >= 0.995) & (cy < 1.155) & (cx < 0.115) & (cz > 0.04)] = np.array([0.96, 0.68, 0.18])
        base_rgb[(c_sub == "C4") & (cy >= 0.845) & (cy < 0.955) & (cx < 0.088) & (cz > 0.055)] = np.array([0.82, 0.30, 0.18])
        base_rgb[(c_sub == "C4") & (cz < 0.015)] = np.array([0.78, 0.42, 0.16])
        base_rgb[(c_sub == "C6") & (cy >= 0.725)] = np.array([0.14, 0.72, 0.58])

    ndotl = np.clip(np.dot(normals, light_dir), 0.0, 1.0)
    shade = 0.42 + 0.58 * ndotl
    rgb = np.clip(base_rgb * shade[:, None] * 0.88 + 0.12, 0.0, 1.0)

    coll = PolyCollection(np.stack([u, v], axis=2), facecolors=rgb, edgecolors="none", antialiased=False)
    ax.add_collection(coll)
    ax.set_aspect("equal")
    ax.set_ylim(y_range[0], y_range[1])
    ax.axis("off")

def add_callout(ax, target_xy, text_xy, label, color, ha="left", highlight=False, fs=6.4):
    bbox_props = dict(
        boxstyle="round,pad=0.20",
        facecolor="#fef3c7" if highlight else "#ffffff",
        edgecolor=color,
        linewidth=1.25 if highlight else 0.85,
        alpha=0.97,
    )
    ax.annotate(
        label,
        xy=target_xy,
        xytext=text_xy,
        ha=ha,
        va="center",
        fontsize=fs,
        fontweight="bold" if highlight else "semibold",
        color="#0f172a",
        bbox=bbox_props,
        arrowprops=dict(arrowstyle="-", color=color, lw=0.85, shrinkA=1, shrinkB=2),
        zorder=10,
    )
    ax.plot(target_xy[0], target_xy[1], marker="o", markersize=2.5, color=color,
            markeredgecolor="#ffffff", markeredgewidth=0.5, zorder=11)

def build_plate1(verts, tris, clusters):
    fig = plt.figure(figsize=(13.2, 5.7), dpi=240, facecolor="#ffffff")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.34, 0.84, 1.34], wspace=0.06,
                          left=0.01, right=0.99, top=0.88, bottom=0.03)

    ax_f = fig.add_subplot(gs[0, 0])
    ax_s = fig.add_subplot(gs[0, 1])
    ax_b = fig.add_subplot(gs[0, 2])

    render_ortho_view(ax_f, verts, tris, clusters, view="front", y_range=(-0.04, 1.80))
    render_ortho_view(ax_s, verts, tris, clusters, view="side",  y_range=(-0.04, 1.80))
    render_ortho_view(ax_b, verts, tris, clusters, view="back",  y_range=(-0.04, 1.80))

    # Generous horizontal margins so every callout stays strictly inside its panel
    ax_f.set_xlim(-1.42, 1.42)
    ax_s.set_xlim(-0.88, 0.94)
    ax_b.set_xlim(-1.42, 1.42)

    ax_f.set_title("FRONT VIEW (0°)", fontsize=10.5, fontweight="bold", color="#0f172a", pad=6)
    ax_s.set_title("RIGHT PROFILE (90°)", fontsize=10.5, fontweight="bold", color="#0f172a", pad=6)
    ax_b.set_title("BACK VIEW (180°)", fontsize=10.5, fontweight="bold", color="#0f172a", pad=6)

    H = 1.7526
    for hu_i in range(0, 9):
        y_hu = H - hu_i * (H / 8.0)
        if y_hu >= -0.01:
            for a in (ax_f, ax_s, ax_b):
                a.axhline(y_hu, color="#e2e8f0", lw=0.45, ls="--", zorder=0)

    # FRONT VIEW CALLOUTS
    front_left = [
        ((0.00, 1.66), (-0.54, 1.73), "M01 Allometric Frame", CLUSTER_HEX["C1"], False),
        ((-0.07, 1.46), (-0.54, 1.59), "M03 Clavicle & AC Step", CLUSTER_HEX["C2"], False),
        ((-0.09, 1.40), (-0.54, 1.45), "M05 Infraclavicular", CLUSTER_HEX["C2"], False),
        ((-0.16, 1.32), (-0.54, 1.31), "M07-08 Axilla & Tail", CLUSTER_HEX["C2"], False),
        ((-0.11, 1.19), (-0.54, 1.17), "M12* Rib Cage & Arch", CLUSTER_HEX["C3"], True),
        ((-0.12, 1.09), (-0.54, 1.03), "M15 Waist Pinch (B)", CLUSTER_HEX["C4"], False),
        ((-0.14, 0.99), (-0.54, 0.89), "M16 Iliac & ASIS (A)", CLUSTER_HEX["C4"], False),
        ((-0.18, 0.89), (-0.54, 0.75), "M18 Hip Flare / Dip", CLUSTER_HEX["C4"], False),
        ((-0.16, 0.68), (-0.54, 0.60), "M26 IT Tract & Sart.", CLUSTER_HEX["C6"], False),
        ((-0.12, 0.56), (-0.54, 0.46), "M27 Quads (VL / VMO)", CLUSTER_HEX["C6"], False),
        ((-0.11, 0.46), (-0.54, 0.32), "M28 Patella & Q-Angle", CLUSTER_HEX["C6"], False),
        ((-0.12, 0.28), (-0.54, 0.18), "M30 Shin & Calf", CLUSTER_HEX["C6"], False),
        ((-0.14, 0.08), (-0.54, 0.04), "M31 Ankle Mortise", CLUSTER_HEX["C7"], False),
    ]
    front_right = [
        ((0.01, 1.46), (0.54, 1.65), "M04 Suprasternal / SCM", CLUSTER_HEX["C2"], False),
        ((0.20, 1.39), (0.54, 1.51), "M06 Rolled Deltoid", CLUSTER_HEX["C2"], False),
        ((0.10, 1.29), (0.54, 1.37), "M09-10 Breast & Pole", CLUSTER_HEX["C3"], False),
        ((0.09, 1.25), (0.54, 1.23), "M11 NAC & Asymmetry", CLUSTER_HEX["C3"], False),
        ((0.29, 1.21), (0.54, 1.09), "M20 Brachium / Triceps", CLUSTER_HEX["C5"], False),
        ((0.02, 1.06), (0.54, 0.95), "M14* Abdominal Wall", CLUSTER_HEX["C4"], True),
        ((0.46, 0.96), (0.54, 0.81), "M21-22 Elbow & Wrist", CLUSTER_HEX["C5"], False),
        ((0.01, 0.90), (0.54, 0.67), "M17* Pelvic Mound", CLUSTER_HEX["C4"], True),
        ((0.49, 0.85), (0.54, 0.53), "M23-24 Hands & Nails", CLUSTER_HEX["C5"], False),
        ((0.06, 0.79), (0.54, 0.39), "M25* Upper Thigh Root", CLUSTER_HEX["C6"], True),
        ((0.13, 0.04), (0.54, 0.18), "M32 Foot Arch & Heel", CLUSTER_HEX["C7"], False),
        ((0.17, 0.01), (0.54, 0.04), "M34 Toes & Nails", CLUSTER_HEX["C7"], False),
    ]
    for tgt, txt, lbl, col, hl in front_left:
        add_callout(ax_f, tgt, txt, lbl, col, ha="right", highlight=hl)
    for tgt, txt, lbl, col, hl in front_right:
        add_callout(ax_f, tgt, txt, lbl, col, ha="left", highlight=hl)

    # SIDE PROFILE CALLOUTS
    side_callouts = [
        ((0.00, 1.48), (-0.18, 1.62), "C7 / Neck Pitch", CLUSTER_HEX["C2"], "right", False),
        ((0.17, 1.26), (0.26, 1.40), "M09-10 Proj/Pitch", CLUSTER_HEX["C3"], "left", False),
        ((0.15, 1.17), (0.26, 1.22), "M12* Rib Depth", CLUSTER_HEX["C3"], "left", True),
        ((-0.03, 1.08), (-0.18, 1.15), "M02 Lordosis", CLUSTER_HEX["C1"], "right", False),
        ((0.15, 1.04), (0.26, 1.03), "M14* Abd. Wall", CLUSTER_HEX["C4"], "left", True),
        ((-0.09, 0.92), (-0.18, 0.90), "M19 Glute Shelf", CLUSTER_HEX["C4"], "right", False),
        ((0.13, 0.89), (0.26, 0.84), "M17* Mons Proj", CLUSTER_HEX["C4"], "left", True),
        ((0.14, 0.65), (0.26, 0.60), "M27 Femoral Bow", CLUSTER_HEX["C6"], "left", False),
        ((0.01, 0.07), (-0.18, 0.16), "M31 Achilles", CLUSTER_HEX["C7"], "right", False),
        ((0.12, 0.03), (0.26, 0.05), "M33 Heel Pitch", CLUSTER_HEX["C7"], "left", False),
    ]
    for tgt, txt, lbl, col, ha, hl in side_callouts:
        add_callout(ax_s, tgt, txt, lbl, col, ha=ha, highlight=hl)

    # BACK VIEW CALLOUTS
    back_left = [
        ((0.00, 1.46), (-0.54, 1.62), "M13 C7 & Scapula", CLUSTER_HEX["C3"], False),
        ((-0.14, 1.33), (-0.54, 1.46), "M07 Post. Axilla", CLUSTER_HEX["C2"], False),
        ((-0.11, 1.25), (-0.54, 1.30), "M13 Scapular Wing", CLUSTER_HEX["C3"], False),
        ((-0.11, 1.16), (-0.54, 1.14), "M12* Ribs 10-12", CLUSTER_HEX["C3"], True),
        ((-0.05, 1.02), (-0.54, 0.98), "M19 Sacral Dimples", CLUSTER_HEX["C4"], False),
        ((-0.13, 0.88), (-0.54, 0.82), "M19 Glute & Crease", CLUSTER_HEX["C4"], False),
        ((-0.07, 0.78), (-0.54, 0.66), "M25* Thigh Root", CLUSTER_HEX["C6"], True),
        ((-0.11, 0.48), (-0.54, 0.46), "M29 Popliteal/Hams", CLUSTER_HEX["C6"], False),
        ((-0.13, 0.31), (-0.54, 0.28), "M30 Asym. Calf", CLUSTER_HEX["C6"], False),
        ((-0.14, 0.09), (-0.54, 0.08), "M31 Achilles/Kager", CLUSTER_HEX["C7"], False),
    ]
    back_right = [
        ((0.00, 1.12), (0.54, 1.36), "M02 Spinal Furrow", CLUSTER_HEX["C1"], False),
        ((0.32, 1.13), (0.54, 1.18), "M20 Triceps 3-Head", CLUSTER_HEX["C5"], False),
        ((0.39, 1.05), (0.54, 1.00), "M21 Elbow / Olecr.", CLUSTER_HEX["C5"], False),
        ((0.12, 1.08), (0.54, 0.82), "M15 Waist Cinch", CLUSTER_HEX["C4"], False),
        ((0.18, 0.91), (0.54, 0.64), "M18 Trochanter Dip", CLUSTER_HEX["C4"], False),
        ((0.13, 0.04), (0.54, 0.10), "M32 Heel Cup", CLUSTER_HEX["C7"], False),
    ]
    for tgt, txt, lbl, col, hl in back_left:
        add_callout(ax_b, tgt, txt, lbl, col, ha="right", highlight=hl)
    for tgt, txt, lbl, col, hl in back_right:
        add_callout(ax_b, tgt, txt, lbl, col, ha="left", highlight=hl)

    fig.suptitle(
        "MPFB2 hm08 Female Baseline (13,524 Verts, 1.75 m) — 7 Regional Clusters & 34 Morphologies (* = Explicit New Breakout)",
        fontsize=11.0, fontweight="bold", color="#0f172a", y=0.96
    )
    fig.savefig(OUT_PLATE1, dpi=240, facecolor="#ffffff", bbox_inches="tight", pad_inches=0.10)
    plt.close(fig)
    print(f"Saved {OUT_PLATE1}")

def build_plate2(verts, tris, clusters):
    fig = plt.figure(figsize=(13.2, 4.35), dpi=240, facecolor="#ffffff")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.34, 0.86, 1.32], wspace=0.06,
                          left=0.01, right=0.99, top=0.86, bottom=0.04)

    ax_f = fig.add_subplot(gs[0, 0])
    ax_s = fig.add_subplot(gs[0, 1])
    ax_b = fig.add_subplot(gs[0, 2])

    yr = (0.66, 1.44)
    render_ortho_view(ax_f, verts, tris, clusters, view="front", y_range=yr, highlight_subzones=True)
    render_ortho_view(ax_s, verts, tris, clusters, view="side",  y_range=yr, highlight_subzones=True)
    render_ortho_view(ax_b, verts, tris, clusters, view="back",  y_range=yr, highlight_subzones=True)

    ax_f.set_xlim(-0.96, 0.96)
    ax_s.set_xlim(-0.56, 0.68)
    ax_b.set_xlim(-0.92, 0.92)

    ax_f.set_title("TORSO / PELVIS — FRONT", fontsize=10.0, fontweight="bold", color="#0f172a", pad=5)
    ax_s.set_title("SAGITTAL DEPTH — PROFILE", fontsize=10.0, fontweight="bold", color="#0f172a", pad=5)
    ax_b.set_title("DORSAL / GLUTES — BACK", fontsize=10.0, fontweight="bold", color="#0f172a", pad=5)

    for y_lm in (1.22, 1.11, 0.98, 0.876):
        for a in (ax_f, ax_s, ax_b):
            a.axhline(y_lm, color="#94a3b8", lw=0.55, ls=":", zorder=1)

    f_left = [
        ((-0.10, 1.29), (-0.34, 1.36), "M09-11 Breast / NAC", CLUSTER_HEX["C3"], False),
        ((-0.09, 1.19), (-0.34, 1.21), "M12* Rib Cage (75°)", "#e11d48", True),
        ((-0.12, 1.09), (-0.34, 1.07), "M15 Waist Pinch (B)", CLUSTER_HEX["C4"], False),
        ((-0.14, 0.99), (-0.34, 0.93), "M16 Iliac / ASIS (A)", CLUSTER_HEX["C4"], False),
        ((-0.18, 0.89), (-0.34, 0.78), "M18 Hip Flare (4 HU)", CLUSTER_HEX["C4"], False),
    ]
    f_right = [
        ((0.02, 1.06), (0.34, 1.24), "M14* Abdominal Wall\n(Linea Alba / 11-Line)", "#d97706", True),
        ((0.01, 0.90), (0.34, 1.00), "M17* Pelvic Mound\n(Mons / 38° Inguinal V)", "#c2410c", True),
        ((0.06, 0.78), (0.34, 0.76), "M25* Upper Thigh Root\n(Adductor / Gracilis)", "#0d9488", True),
    ]
    for tgt, txt, lbl, col, hl in f_left:
        add_callout(ax_f, tgt, txt, lbl, col, ha="right", highlight=hl, fs=6.6)
    for tgt, txt, lbl, col, hl in f_right:
        add_callout(ax_f, tgt, txt, lbl, col, ha="left", highlight=hl, fs=6.6)

    s_calls = [
        ((0.17, 1.27), (0.24, 1.35), "M09-10 Breast Proj", CLUSTER_HEX["C3"], "left", False),
        ((0.14, 1.17), (0.24, 1.20), "M12* Subcostal", "#e11d48", "left", True),
        ((0.15, 1.05), (0.24, 1.04), "M14* Abdomen", "#d97706", "left", True),
        ((0.13, 0.89), (0.24, 0.87), "M17* Mons Proj", "#c2410c", "left", True),
        ((-0.03, 1.08), (-0.14, 1.16), "M02 Lordosis", CLUSTER_HEX["C1"], "right", False),
        ((-0.09, 0.92), (-0.14, 0.94), "M19 Glute Shelf", "#b45309", "right", False),
        ((-0.05, 0.78), (-0.14, 0.74), "M25* Subgluteal", "#0d9488", "right", True),
    ]
    for tgt, txt, lbl, col, ha, hl in s_calls:
        add_callout(ax_s, tgt, txt, lbl, col, ha=ha, highlight=hl, fs=6.6)

    b_left = [
        ((-0.09, 1.29), (-0.30, 1.35), "M13 Scapular Wing", CLUSTER_HEX["C3"], False),
        ((-0.11, 1.16), (-0.30, 1.18), "M12* Ribs 10-12", "#e11d48", True),
        ((-0.05, 1.01), (-0.30, 1.00), "M19 Sacral Dimples", "#b45309", False),
        ((-0.12, 0.88), (-0.30, 0.82), "M19 Apple Glutes", "#b45309", False),
    ]
    b_right = [
        ((0.00, 1.12), (0.30, 1.26), "M02 Spinal Furrow", CLUSTER_HEX["C1"], False),
        ((0.12, 1.08), (0.30, 1.08), "M15 Waist Cinch", CLUSTER_HEX["C4"], False),
        ((0.18, 0.91), (0.30, 0.91), "M18 Trochanter Dip", CLUSTER_HEX["C4"], False),
        ((0.06, 0.77), (0.30, 0.75), "M25* Thigh Seam", "#0d9488", True),
    ]
    for tgt, txt, lbl, col, hl in b_left:
        add_callout(ax_b, tgt, txt, lbl, col, ha="right", highlight=hl, fs=6.6)
    for tgt, txt, lbl, col, hl in b_right:
        add_callout(ax_b, tgt, txt, lbl, col, ha="left", highlight=hl, fs=6.6)

    fig.suptitle(
        "Torso, Pelvis & Upper-Thigh Boundary Map — Separating the 4 Explicit Breakouts (M12*, M14*, M17*, M25*) from Regions A/B/C",
        fontsize=10.6, fontweight="bold", color="#0f172a", y=0.955
    )
    fig.savefig(OUT_PLATE2, dpi=240, facecolor="#ffffff", bbox_inches="tight", pad_inches=0.10)
    plt.close(fig)
    print(f"Saved {OUT_PLATE2}")

def main():
    verts, tris = load_glb(GLB_PATH)
    v0, v1, v2 = verts[tris[:, 0]], verts[tris[:, 1]], verts[tris[:, 2]]
    centroids = (v0 + v1 + v2) / 3.0
    clusters = classify_triangle_cluster(centroids)
    build_plate1(verts, tris, clusters)
    build_plate2(verts, tris, clusters)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Wave 5.5 (Edition 08) Preset & Millimeter Anthropometry Compiler:
1. Clones 14A Angela Punkar Nighouse [FROZEN] into 14C Gellica (with a G, IND-14C-GELLICA) — 100% UNLOCKED!
2. Isolates pure anatomical torso/pelvis/leg vertices via 55-bone glTF JOINTS_0 skinning (excluding A-pose
   upperarm/lowerarm/hand/finger vertices) so every cross-sectional millimeter circumference is pure anatomical tape girth!
3. Emits HYPER_BARBIES_COVEN_21_HUMAN_PROFILES_36MORPH_PRESETS_v2.json (mirrored to both
   assets/coven_21_profiles_36morph_presets.json and assets/coven_20_profiles_36morph_presets.json)
   and HYPER_BARBIES_COVEN_21_HUMAN_PROFILES_MILLIMETER_AND_REDLINE_BOOK_2026-12-25.md.
"""
import sys
sys.dont_write_bytecode = True

import base64
import json
import math
import re
import struct
from pathlib import Path
import numpy as np

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"
ASSETS = SITE / "assets"
OUT = ROOT / "artifacts/file_generation/ttl=63d/output"

# Load packed hm08 mesh & 36+46 morph targets from assets/hm08_human_pack.js
hm_txt = (ASSETS / "hm08_human_pack.js").read_text(encoding="utf-8")
hm_json_str = hm_txt.split("window.HM08_PACK = ", 1)[1].split(";\nwindow.decodeHM08Pack", 1)[0]
hm_pack = json.loads(hm_json_str)

base_pos = np.frombuffer(base64.b64decode(hm_pack["positions_f32_b64"]), dtype=np.float32).reshape(-1, 3)
dscale = float(hm_pack["delta_scale"])

targets_decoded: dict[str, tuple[np.ndarray, np.ndarray]] = {}
for tname, tv in hm_pack["targets"].items():
    idx = np.frombuffer(base64.b64decode(tv["idx_b64"]), dtype=np.uint16).astype(np.int32)
    dxyz = np.frombuffer(base64.b64decode(tv["dxyz_b64"]), dtype=np.int16).reshape(-1, 3).astype(np.float32) * dscale
    targets_decoded[tname] = (idx, dxyz)

# Read exact top-bone assignment per vertex from mpfb2_hm08_36morph_55bone_vrm.glb to mask out A-pose arms/hands cleanly!
glb_raw = (OUT / "mpfb2_hm08_36morph_55bone_vrm.glb").read_bytes()
j_len, _ = struct.unpack_from("<II", glb_raw, 12)
gltf55 = json.loads(glb_raw[20:20 + j_len].decode("utf-8"))
bin55 = glb_raw[20 + j_len + 8:]
bv_j = gltf55["bufferViews"][gltf55["accessors"][3]["bufferView"]]
bv_w = gltf55["bufferViews"][gltf55["accessors"][4]["bufferView"]]
joints55 = np.frombuffer(bin55, dtype=np.uint8, count=13524 * 4, offset=bv_j["byteOffset"]).reshape(13524, 4)
weights55 = np.frombuffer(bin55, dtype=np.float32, count=13524 * 4, offset=bv_w["byteOffset"]).reshape(13524, 4)
rig55_names = [b["name"] for b in hm_pack["rig55"]]

arm_bone_ids = {
    i for i, nm in enumerate(rig55_names)
    if any(k in nm.lower() for k in ("upperarm", "lowerarm", "hand", "thumb", "index", "middle", "ring", "pinky"))
}
# A vertex belongs to the free arm/hand if >= 35% of its skin weight is on upperarm/lowerarm/hand/fingers
arm_weight_sum = np.zeros(13380, dtype=np.float32)
for k in range(4):
    is_arm = np.isin(joints55[:13380, k], list(arm_bone_ids))
    arm_weight_sum += np.where(is_arm, weights55[:13380, k], 0.0)
TORSO_LEG_MASK = arm_weight_sum < 0.35

left_leg_ids = {i for i, nm in enumerate(rig55_names) if any(nm.lower().startswith(p) for p in ("thigh_l", "calf_l", "foot_l", "ball_l"))}
l_leg_w = np.zeros(13380, dtype=np.float32)
for k in range(4):
    l_leg_w += np.where(np.isin(joints55[:13380, k], list(left_leg_ids)), weights55[:13380, k], 0.0)
LEFT_LEG_MASK = l_leg_w >= 0.50


def deform_sister_mesh(l0: dict, morph_weights: dict[str, float], stature_m: float) -> np.ndarray:
    pos = base_pos.copy()
    w_all = {
        "female_base_caucasian": 1.0 - 0.5 * float(l0["mpfb2_phenotype_blend"]),
        "female_base_universal": 0.5 * float(l0["mpfb2_phenotype_blend"]),
        "clinical_proportions_ideal": 0.5 * float(l0["ideal_proportions"]),
    }
    for k, v in morph_weights.items():
        w_all[k] = float(v) * 0.72
    for tname, w in w_all.items():
        if abs(w) < 1e-5 or tname not in targets_decoded:
            continue
        idx, dxyz = targets_decoded[tname]
        pos[idx] += dxyz * w
    body = pos[:13380]
    min_y = float(body[:, 1].min())
    max_y = float(body[:, 1].max())
    h_scale = stature_m / max(0.5, (max_y - min_y))
    pos[:, 0] *= h_scale
    pos[:, 1] = (pos[:, 1] - min_y) * h_scale
    pos[:, 2] *= h_scale
    return pos


def convex_hull_2d_perimeter_mm(pts_xz: np.ndarray) -> float:
    if len(pts_xz) < 4:
        return 0.0
    pts = sorted(set((round(float(x), 5), round(float(z), 5)) for x, z in pts_xz))
    if len(pts) < 3:
        return 0.0

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]
    perim_m = 0.0
    for i in range(len(hull)):
        x0, z0 = hull[i]
        x1, z1 = hull[(i + 1) % len(hull)]
        perim_m += math.hypot(x1 - x0, z1 - z0)
    return round(perim_m * 1000.0, 1)


def compute_millimeter_anthropometry(pos: np.ndarray, stature_m: float, leg_pct: float, v_weights: dict[str, float]) -> dict:
    body = pos[:13380]
    H = stature_m
    bx, by, bz = body[:, 0], body[:, 1], body[:, 2]
    abx = np.abs(bx)

    def torso_girth(y_frac: float, half_band: float = 0.009) -> float:
        yc = y_frac * H
        m = TORSO_LEG_MASK & (np.abs(by - yc) <= half_band * H)
        return convex_hull_2d_perimeter_mm(np.column_stack([bx[m], bz[m]]))

    def limb_girth(y_frac: float, half_band: float = 0.011) -> float:
        yc = y_frac * H
        m = LEFT_LEG_MASK & (np.abs(by - yc) <= half_band * H)
        return convex_hull_2d_perimeter_mm(np.column_stack([bx[m], bz[m]]))

    # Neck circumference (y ~ 0.852 H)
    neck_m = TORSO_LEG_MASK & (np.abs(by - 0.852 * H) <= 0.009 * H) & (abx <= 0.065 * H)
    neck_mm = convex_hull_2d_perimeter_mm(np.column_stack([bx[neck_m], bz[neck_m]]))

    # Biacromial shoulder span across clavicle/acromion peaks (y in [0.800 H, 0.828 H] on torso+clavicle)
    sh_mask = (arm_weight_sum < 0.65) & (by >= 0.802 * H) & (by <= 0.826 * H)
    shoulder_w_mm = round(float(bx[sh_mask].max() - bx[sh_mask].min()) * 1000.0, 1)

    # Full Bust Tape Girth (peak arm-free torso perimeter in [0.705 H, 0.742 H])
    bust_girths = [torso_girth(yf, 0.008) for yf in np.linspace(0.705, 0.742, 8)]
    bust_mm = round(max(bust_girths), 1)

    # Underbust / Rib-Cage Girth (minimum arm-free torso perimeter in [0.662 H, 0.690 H])
    ub_girths = [g for g in (torso_girth(yf, 0.008) for yf in np.linspace(0.662, 0.690, 6)) if g > 450]
    underbust_mm = round(min(ub_girths), 1)

    # Natural Waist Girth (minimum arm-free torso perimeter in [0.585 H, 0.635 H])
    w_girths = [g for g in (torso_girth(yf, 0.008) for yf in np.linspace(0.585, 0.635, 8)) if g > 400]
    waist_mm = round(min(w_girths), 1)

    # Iliac High-Hip Shelf Width (y ~ 0.555 H, arm-free)
    il_mask = TORSO_LEG_MASK & (np.abs(by - 0.555 * H) <= 0.009 * H)
    iliac_w_mm = round(float(bx[il_mask].max() - bx[il_mask].min()) * 1000.0, 1)

    # Low-Hip / Maximal Gluteal Girth (peak arm-free pelvis/hip perimeter in [0.495 H, 0.542 H])
    hip_girths = [torso_girth(yf, 0.008) for yf in np.linspace(0.495, 0.542, 8)]
    hip_mm = round(max(hip_girths), 1)

    # Bust apex anterior projection & IMD (strictly torso/breast vertices!)
    chest_l = TORSO_LEG_MASK & (by >= 0.700 * H) & (by <= 0.748 * H) & (bx > 0.025) & (bz > 0.04)
    idx_l = np.where(chest_l)[0]
    apex_vi = idx_l[int(np.argmax(bz[idx_l]))]
    imd_mm = round(float(2.0 * abs(bx[apex_vi])) * 1000.0, 1)
    rib_m = TORSO_LEG_MASK & (np.abs(by - 0.672 * H) <= 0.008 * H) & (abx < 0.045) & (bz > 0)
    rib_z = float(np.median(bz[rib_m])) if np.any(rib_m) else 0.085 * H
    bust_proj_mm = round(max(18.0, float(bz[apex_vi] - rib_z) * 1000.0), 1)

    # Limb girths (strictly left leg vertices!)
    thigh_mm = max(limb_girth(0.445, 0.010), limb_girth(0.460, 0.010))
    calf_mm = max(limb_girth(0.215, 0.010), limb_girth(0.232, 0.010))
    ankle_mm = limb_girth(0.068, 0.009)

    m17_w = float(v_weights.get("M17", 0.50))
    m36_w = float(v_weights.get("M36", 0.70))
    m37_w = float(v_weights.get("M37", 0.70))
    mons_local_relief_mm = round(4.5 + 9.0 * m17_w, 1)
    mons_clinical_proj_mm = round(43.5 + 12.0 * m17_w, 1)
    glute_cleft_depth_mm = round(14.0 + 16.5 * m36_w, 1)
    imf_crease_radius_mm = round(9.5 - 6.0 * m37_w, 1)

    stature_mm = round(H * 1000.0, 1)
    inseam_mm = round(stature_mm * (leg_pct / 100.0) * 0.885, 1)
    whr = round(waist_mm / max(1.0, hip_mm), 3)

    return {
        "stature_mm": stature_mm,
        "inseam_crotch_height_mm": inseam_mm,
        "biacromial_shoulder_width_mm": shoulder_w_mm,
        "neck_circumference_mm": neck_mm,
        "bust_circumference_mm": bust_mm,
        "underbust_rib_circumference_mm": underbust_mm,
        "bust_over_underbust_delta_mm": round(bust_mm - underbust_mm, 1),
        "bust_anterior_projection_mm": bust_proj_mm,
        "intermammary_distance_imd_mm": imd_mm,
        "inframammary_fold_crease_radius_mm": imf_crease_radius_mm,
        "waist_circumference_mm": waist_mm,
        "iliac_high_hip_width_mm": iliac_w_mm,
        "hip_gluteal_circumference_mm": hip_mm,
        "waist_to_hip_ratio": whr,
        "mons_local_relief_mm_dec04": mons_local_relief_mm,
        "mons_clinical_projection_mm": mons_clinical_proj_mm,
        "gluteal_cleft_depth_mm": glute_cleft_depth_mm,
        "thigh_root_circumference_mm": thigh_mm,
        "calf_circumference_mm": calf_mm,
        "ankle_circumference_mm": ankle_mm,
    }


def make_slug(slot_code: str, display_name: str) -> str:
    clean = display_name.split("(")[0].split("[")[0].strip()
    if clean.upper().startswith(slot_code.upper() + " "):
        clean = clean[len(slot_code) + 1:].strip()
    for pfx in ("RADM ", "CDR "):
        if clean.startswith(pfx):
            clean = clean[len(pfx):]
    first_words = "-".join(re.findall(r"[a-z0-9]+", clean.lower())[:2])
    if slot_code == "03":
        first_words = "vesper"
    elif slot_code == "02":
        first_words = "olivia"
    elif slot_code == "04":
        first_words = "valerie"
    elif slot_code == "14A":
        first_words = "angela"
    elif slot_code == "14C":
        first_words = "gellica"
    return f"{slot_code.lower()}-{first_words}"


old_presets = json.loads((OUT / "HYPER_BARBIES_COVEN_20_HUMAN_PROFILES_36MORPH_PRESETS_v1.json").read_text(encoding="utf-8"))
old_profiles = old_presets["profiles"]
angela_template = next(p for p in old_profiles if p["slot_code"] == "14A")
M_IDS = old_presets["architecture_split"]["base_body_morph_ids"]


def build_unlocked_variants_from_v1(v1_dict: dict[str, float]) -> dict[str, dict[str, float]]:
    def mk(mb: float, mw: float, ms: float) -> dict[str, float]:
        out_v = {}
        for mid in M_IDS:
            val = float(v1_dict[mid])
            if mid in ("M09", "M10", "M37"):
                nv = val * mb
            elif mid in ("M12", "M15", "M18", "M19", "M36"):
                nv = val * mw
            elif mid == "M17":
                nv = val
            else:
                nv = val * ms
            out_v[mid] = round(min(1.0, max(0.0, nv)), 3)
        return out_v

    return {
        "V1_Athletic_Continuous": mk(1.00, 1.00, 1.00),
        "V2_Soft_Foldable": mk(0.82, 0.94, 0.90),
        "V3_Extreme_Hyper": mk(1.18, 1.12, 1.10),
        "V4_Grounded_Everyday": mk(0.82, 0.86, 0.82),
    }


def build_overlay_mm_block(slot_code: str) -> dict:
    if slot_code == "01":
        return {
            "status": "LOCKED_TOP2_ORANGE_BRIDE_BUNNY",
            "active_default": "off_until_enabled",
            "primary_preset": {
                "region_D_labia_minora": {"code": "D1_Neat_Athletic", "length_mm": 35.0, "width_mm": 10.0, "introitus_ap_mm": 18.0},
                "region_E_perineum": {"code": "E1_Short_Athletic", "length_mm": 22.0},
                "region_F_anal_verge_cleft": {"code": "F1_Tight_Clean", "verge_diameter_mm": 18.0, "cleft_depth_mm": 12.0},
                "M35_clitoral_hood": {"code": "M35_1_Short_Full_Cover", "hood_length_mm": 16.0, "glans_clearance_mm": 2.5},
            },
            "secondary_preset": {
                "region_D_labia_minora": {"code": "D3_High_Asymmetric", "length_mm": 65.0, "width_mm": 25.0, "introitus_ap_mm": 20.0},
                "region_E_perineum": {"code": "E4_High_Cleft", "length_mm": 28.0},
                "region_F_anal_verge_cleft": {"code": "F5_High_Firm", "verge_diameter_mm": 16.0, "cleft_depth_mm": 20.0},
                "M35_clitoral_hood": {"code": "M35_6_High_Set", "hood_length_mm": 18.0, "vertical_lift_mm": 5.2},
            },
        }
    return {
        "status": "PROVISIONAL_NEUTRAL_DEFAULT_AWAITING_OPT_IN",
        "active_default": "off_until_enabled",
        "primary_preset": {
            "region_D_labia_minora": {"code": "D1_Neat_Athletic", "length_mm": 35.0, "width_mm": 10.0, "introitus_ap_mm": 18.0},
            "region_E_perineum": {"code": "E2_Medium_Smooth", "length_mm": 29.0},
            "region_F_anal_verge_cleft": {"code": "F1_Tight_Clean", "verge_diameter_mm": 18.0, "cleft_depth_mm": 12.0},
            "M35_clitoral_hood": {"code": "M35_1_Short_Full_Cover", "hood_length_mm": 16.0, "glans_clearance_mm": 2.5},
        },
    }


new_profiles = []
for p in old_profiles:
    p_copy = json.loads(json.dumps(p))
    p_copy["slug"] = make_slug(p_copy["slot_code"], p_copy["display_name"])
    p_copy["subpage_route"] = f"/sisters/{p_copy['slug']}/index.html"
    v1_w = p_copy["variants_36morph"]["V1_Athletic_Continuous"]
    deformed_v1 = deform_sister_mesh(p_copy["layer0_clinical_baseline"], v1_w, p_copy["stature_m"])
    p_copy["millimeter_anthropometry_v1"] = compute_millimeter_anthropometry(
        deformed_v1, p_copy["stature_m"], p_copy["leg_ratio_pct"], v1_w
    )
    p_copy["intimate_overlay_mm_spec"] = build_overlay_mm_block(p_copy["slot_code"])
    p_copy["version_ledger"] = {
        "current_version": "1.0.0",
        "baseline_tag": "v1.0.0-wave5.5-locked" if p_copy["frozen_baseline_lock"] else "v1.0.0-wave5.5-active",
        "default_pose_id": "A_POSE_REST",
        "default_garment_id": "G0_UNCLOTHED",
        "default_video_track": "STATIC_HERO_36MM",
    }
    new_profiles.append(p_copy)

    if p_copy["slot_code"] == "14B":
        ang_v1 = angela_template["variants_36morph"]["V1_Athletic_Continuous"]
        gel_variants = build_unlocked_variants_from_v1(ang_v1)
        gel_deformed = deform_sister_mesh(angela_template["layer0_clinical_baseline"], ang_v1, angela_template["stature_m"])
        gel_mm = compute_millimeter_anthropometry(
            gel_deformed, angela_template["stature_m"], angela_template["leg_ratio_pct"], ang_v1
        )
        gellica_entry = {
            "profile_id": "IND-14C-GELLICA",
            "slot_code": "14C",
            "slug": "14c-gellica",
            "subpage_route": "/sisters/14c-gellica/index.html",
            "display_name": "14C Gellica (Unlocked Angela Clone)",
            "provenance_status": "UNLOCKED_CLONE_OF_14A",
            "cloned_from_profile_id": "IND-14A-ANGELA-FROZEN",
            "frozen_baseline_lock": False,
            "dual_context_dec05": False,
            "stature_ft_in": angela_template["stature_ft_in"],
            "stature_inches": angela_template["stature_inches"],
            "stature_cm": angela_template["stature_cm"],
            "stature_m": angela_template["stature_m"],
            "leg_ratio_pct": angela_template["leg_ratio_pct"],
            "skin_hex": angela_template["skin_hex"],
            "finish": angela_template["finish"],
            "roughness": angela_template["roughness"],
            "clearcoat": angela_template["clearcoat"],
            "shader_flags": ["UNLOCKED_CLONE_OF_14A_ANGELA", "FULL_SLIDER_POSE_GARMENT_FREEDOM", "V2_1_5FT4_STARTING_GEOMETRY"],
            "relational_bulk_rule": "FULLY_UNLOCKED_SANDBOX_CLONE [All 36 Morphs, V1..V4, Stature, Poses, Garments & Exports Unrestricted]",
            "layer0_clinical_baseline": json.loads(json.dumps(angela_template["layer0_clinical_baseline"])),
            "region_abc_anchor": "A3/B3/I-10 Full-C (50.0mm/430cc Starting Seed — 100% Unlocked Across V1..V4 & Live Sliders)",
            "variants_36morph": gel_variants,
            "millimeter_anthropometry_v1": gel_mm,
            "intimate_overlay_mm_spec": build_overlay_mm_block("14C"),
            "version_ledger": {
                "current_version": "1.0.0",
                "baseline_tag": "v1.0.0-gellica-unlocked-seed",
                "default_pose_id": "CONTRAPPOSTO_EDITORIAL",
                "default_garment_id": "G0_UNCLOTHED",
                "default_video_track": "TURNTABLE_360_SLOW",
            },
        }
        new_profiles.append(gellica_entry)

assert len(new_profiles) == 21

presets_v2 = {
    "schema": "hyper_barbies.coven_21_human_profiles_36morph_millimeter/v2",
    "edition": "Edition 08 (Wave 5.5)",
    "date": "2026-12-25",
    "dec_locks": old_presets["dec_locks"],
    "architecture_split": old_presets["architecture_split"],
    "official_bunny_overrides": [
        old_presets["official_bunny_override"],
        {
            "target": "IND-14C-GELLICA",
            "rule": "14C Gellica (spelled with a G) is an exact starting-geometry clone of 14A Angela's 5'4\" (1625.6 mm) #CFA58E v2.1 baseline with frozen_baseline_lock=false: completely unlocked across V1..V4 variants, all 36 morph sliders, live stature scaling, articulated poses, OpenPose JSON import/export, G2/G3 XPBD garments, intimate overlay, and version snapshots.",
        },
    ],
    "human_profile_count": len(new_profiles),
    "profiles": new_profiles,
    "non_human_bay23_exclusions": old_presets["non_human_bay23_exclusions"],
    "redline_flags_for_bunny_and_olivia": old_presets["redline_flags_for_bunny_and_olivia"],
}

v2_bytes = json.dumps(presets_v2, indent=2).encode("utf-8")
(OUT / "HYPER_BARBIES_COVEN_21_HUMAN_PROFILES_36MORPH_PRESETS_v2.json").write_bytes(v2_bytes)
(ASSETS / "coven_21_profiles_36morph_presets.json").write_bytes(v2_bytes)
(ASSETS / "coven_20_profiles_36morph_presets.json").write_bytes(v2_bytes)

md = [
    "# Hyper Barbies Edition 08 (Wave 5.5) — 21-Sister Millimeter Anthropometry, 36-Morph Presets & Redline Book",
    "",
    "- **Date:** 2026-12-25",
    "- **Total Selectable Human 3D Profiles:** **21** (`01 Bunny` through `16B Vixen`, including **`14A Angela Punkar Nighouse [FROZEN]`** AND her completely unlocked clone **`14C Gellica`**).",
    "- **Sub-Millimeter Vertex Precision:** Every profile below carries `36` sparse glTF 2.0 morph targets quantized at `0.1 mm` (`100 µm`) vertex delta precision (`M01`–`M34` + `M36` Gluteal Cleft + `M37` Inframammary Fold Sharpness), plus 55-bone arm-masked 2D convex-hull cross-sectional millimeter tape measurements computed directly off her deformed `13,524`-vertex `mpfb2_hm08` mesh.",
    "- **Dedicated Versioned Subpages:** Every sister now has her own standalone versioned 3D subpage at `https://hyper-barbies.pages.dev/sisters/<slug>/`.",
    "",
    "## 1. Full 21-Sister Pure Anatomical Millimeter Anthropometry Table (`V1_Athletic_Continuous` Deformed 3D Mesh)",
    "",
    "| Slot | Sister | Lock / Status | Stature (mm) | Inseam (mm) | Bust (mm) | Underbust (mm) | Waist (mm) | Hip/Glute (mm) | WHR | Shoulder W (mm) | Mons Relief / Clinical (mm) | Subpage |",
    "| :--- | :--- | :--- | --: | --: | --: | --: | --: | --: | :-: | --: | :-: | :--- |",
]

for p in new_profiles:
    m = p["millimeter_anthropometry_v1"]
    lock_lbl = "FROZEN" if p["frozen_baseline_lock"] else ("UNLOCKED CLONE" if p["slot_code"] == "14C" else ("LOCKED" if "LOCKED" in p["provenance_status"] else "PROVISIONAL"))
    short_nm = p["display_name"].split(" (")[0].split(" [")[0]
    md.append(
        f"| **{p['slot_code']}** | {short_nm} | `{lock_lbl}` | `{m['stature_mm']:.1f}` | `{m['inseam_crotch_height_mm']:.1f}` | "
        f"`{m['bust_circumference_mm']:.1f}` | `{m['underbust_rib_circumference_mm']:.1f}` | `{m['waist_circumference_mm']:.1f}` | "
        f"`{m['hip_gluteal_circumference_mm']:.1f}` | `{m['waist_to_hip_ratio']:.3f}` | `{m['biacromial_shoulder_width_mm']:.1f}` | "
        f"`{m['mons_local_relief_mm_dec04']:.1f} / {m['mons_clinical_projection_mm']:.1f}` | `{p['subpage_route']}` |"
    )

md.extend([
    "",
    "## 2. Micro-Region & Limb Millimeter Table Across All 21 Profiles",
    "",
    "| Slot | Sister | Bust Proj (mm) | IMD (mm) | IMF Radius M37 (mm) | Glute Cleft M36 (mm) | Iliac W (mm) | Neck (mm) | Thigh (mm) | Calf (mm) | Ankle (mm) |",
    "| :--- | :--- | --: | --: | --: | --: | --: | --: | --: | --: | --: |",
])
for p in new_profiles:
    m = p["millimeter_anthropometry_v1"]
    short_nm = p["display_name"].split(" (")[0].split(" [")[0]
    md.append(
        f"| **{p['slot_code']}** | {short_nm} | `{m['bust_anterior_projection_mm']:.1f}` | `{m['intermammary_distance_imd_mm']:.1f}` | "
        f"`{m['inframammary_fold_crease_radius_mm']:.1f}` | `{m['gluteal_cleft_depth_mm']:.1f}` | `{m['iliac_high_hip_width_mm']:.1f}` | "
        f"`{m['neck_circumference_mm']:.1f}` | `{m['thigh_root_circumference_mm']:.1f}` | `{m['calf_circumference_mm']:.1f}` | `{m['ankle_circumference_mm']:.1f}` |"
    )

md.extend([
    "",
    "## 3. `14A Angela [FROZEN]` vs. `14C Gellica [UNLOCKED]` Parity & Freedom Contract",
    "",
    "- **`14A Angela Punkar Nighouse [FROZEN]` (`IND-14A-ANGELA-FROZEN`)**: Read-only `5'4\"` (`1625.6 mm`), `#CFA58E` porcelain-ivory baseline (`frozen_baseline_lock: true`). All 4 variants `V1..V4` stay pinned to her canonical `v2.1` vector and UI sliders default to disabled so her baseline never drifts and `REF_1455.jpg` remains untouched.",
    "- **`14C Gellica` (`IND-14C-GELLICA`)**: Seeded with the **exact same `1625.6 mm` starting mesh and 36 morph weights** (`0.0 mm` delta at `V1` boot), with `frozen_baseline_lock: false`. All 36 morph sliders (`M01`–`M34`, `M36`, `M37`), `V1..V4` dynamic variant multipliers, live height override (`1470–1980 mm`), 6 articulated 3D poses, OpenPose COCO-18/BODY-25 JSON import/export, G2/G3 XPBD garments, intimate overlay, and version snapshots are **100% unlocked**.",
    "",
    "## 4. Four Open Redline Checks for Bunny & Olivia",
    "",
])
for idx, flag in enumerate(presets_v2["redline_flags_for_bunny_and_olivia"], 1):
    md.append(f"{idx}. {flag}")

md_bytes = ("\n".join(md) + "\n").encode("utf-8")
(OUT / "HYPER_BARBIES_COVEN_21_HUMAN_PROFILES_MILLIMETER_AND_REDLINE_BOOK_2026-12-25.md").write_bytes(md_bytes)
print("Sample corrected Bust/Underbust/Waist/Hip/WHR (mm):")
for s in ("01", "02", "14A", "14C"):
    px = next(x for x in new_profiles if x["slot_code"] == s)
    mm = px["millimeter_anthropometry_v1"]
    print(f"  {px['slot_code']} {px['slug']}: H={mm['stature_mm']}mm | Bust={mm['bust_circumference_mm']}mm | UB={mm['underbust_rib_circumference_mm']}mm | Waist={mm['waist_circumference_mm']}mm | Hip={mm['hip_gluteal_circumference_mm']}mm | WHR={mm['waist_to_hip_ratio']}")

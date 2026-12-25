#!/usr/bin/env python3
"""
Wave 5B Deterministic Compiler — Hyper Barbies 36-Morph, Dual 53/55-Bone VRM .GLB,
Dynamic Joint Anchors, Snap-On Intimate Overlay (D/E/F + M35), Piercing/Tattoo Landmarks,
and Full 20-Human-Profile Coven Preset Pack (with 12A/12B Split, Olivia DEC-05=A Dual-Context,
and Official Bunny Override: 14A Angela FROZEN Read-Only Baseline Included).
"""
import sys
sys.dont_write_bytecode = True

import base64
import gzip
import hashlib
import io
import json
import math
import sqlite3
import struct
import zipfile
from pathlib import Path
import numpy as np

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
EXT = ROOT / "artifacts/file_generation/ttl=63d/intermediate/wave3_extracted"
STAGE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/wave3_pinned_stage"
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"
ASSETS = SITE / "assets"
OUT = ROOT / "artifacts/file_generation/ttl=63d/output"
DL = ROOT / "downloads"

ASSETS.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)


def wendland_c2(r: np.ndarray) -> np.ndarray:
    u = np.clip(1.0 - r, 0.0, 1.0)
    return (u ** 4) * (4.0 * np.clip(r, 0.0, 1.0) + 1.0)


def win_rise(u: np.ndarray, a: float, b: float) -> np.ndarray:
    t = np.clip((u - a) / max(1e-8, (b - a)), 0.0, 1.0)
    return 0.5 * (1.0 - np.cos(np.pi * t))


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


def pad4(b: bytes, pad_byte: bytes = b"\x00") -> bytes:
    rem = len(b) % 4
    return b if rem == 0 else b + pad_byte * (4 - rem)


print("=== STEP 1: Load Raw MPFB2 Mesh, UVs, Vertex Groups & Zip Archive ===")
all_verts = []
all_uvs = []
body_tris = []
eye_tris = []
body_vt_map = {}
cur_g = ""

for line in (EXT / "mpfb2_base.obj").read_text(encoding="utf-8").splitlines():
    if line.startswith("v "):
        p = line.split()
        all_verts.append((float(p[1]), float(p[2]), float(p[3])))
    elif line.startswith("vt "):
        p = line.split()
        all_uvs.append((float(p[1]), 1.0 - float(p[2])))  # glTF UV top-left origin
    elif line.startswith("g "):
        cur_g = line.split()[1].strip()
    elif line.startswith("f "):
        if cur_g in ("body", "helper-l-eye", "helper-r-eye"):
            toks = line.split()[1:]
            idxs = []
            for tok in toks:
                sp = tok.split("/")
                vi = int(sp[0]) - 1
                idxs.append(vi)
                if len(sp) > 1 and sp[1]:
                    vti = int(sp[1]) - 1
                    if vi not in body_vt_map:
                        body_vt_map[vi] = vti
            dest = body_tris if cur_g == "body" else eye_tris
            if len(idxs) == 4:
                dest.append((idxs[0], idxs[1], idxs[2]))
                dest.append((idxs[0], idxs[2], idxs[3]))
            elif len(idxs) == 3:
                dest.append((idxs[0], idxs[1], idxs[2]))

all_v_raw = np.array(all_verts, dtype=np.float32)  # (19158, 3) in MakeHuman dm
all_uv_arr = np.array(all_uvs, dtype=np.float32) if all_uvs else np.zeros((1, 2), dtype=np.float32)
vg = json.loads((EXT / "mpfb2_basemesh_vertex_groups.json").read_text(encoding="utf-8"))

mp_parts = sorted(STAGE.glob("mpfb2@30c159e4632c-code-only.zip.part*"))
mp_zip_bytes = b"".join(p.read_bytes() for p in mp_parts)
zf = zipfile.ZipFile(io.BytesIO(mp_zip_bytes))
namemap = {
    n.split("/data/targets/", 1)[1]: n
    for n in zf.namelist()
    if "/data/targets/" in n and n.endswith(".target.gz")
}


def read_target_raw_dm(rel_list: list[str]) -> np.ndarray:
    """Return full (19158, 3) delta in raw dm units so JointCubes also morph accurately!"""
    acc = np.zeros((len(all_v_raw), 3), dtype=np.float32)
    for raw_rel in rel_list:
        sign = -1.0 if raw_rel.startswith("-") else 1.0
        rel = raw_rel[1:] if raw_rel.startswith("-") else raw_rel
        if rel not in namemap:
            cands = [k for k in namemap if Path(rel).stem.replace(".target", "") in k]
            if not cands:
                continue
            rel = cands[0]
        raw = gzip.decompress(zf.read(namemap[rel])).decode("utf-8")
        for ln in raw.splitlines():
            if not ln or ln.startswith("#"):
                continue
            sp = ln.split()
            if len(sp) >= 4:
                vi = int(sp[0])
                if vi < len(all_v_raw):
                    acc[vi, 0] += sign * float(sp[1])
                    acc[vi, 1] += sign * float(sp[2])
                    acc[vi, 2] += sign * float(sp[3])
    return acc


# Apply exact female neutral baseline (female_base_caucasian=1.0 + clinical_proportions_ideal=0.5)
# to ALL 19,158 vertices so JointCubes match the 1.7526 m female baseline!
all_v_fem = all_v_raw.copy()
all_v_fem += 1.0 * read_target_raw_dm(["macrodetails/caucasian-female-young.target.gz"])
all_v_fem += 0.5 * read_target_raw_dm(["macrodetails/proportions/female-young-averagemuscle-averageweight-idealproportions.target.gz"])

min_y_fem = float(all_v_fem[:13380, 1].min())
max_y_fem = float(all_v_fem[:13380, 1].max())
FEM_SCALE = 1.7526 / (max_y_fem - min_y_fem)  # ~0.105 m per dm

all_v_m = np.zeros_like(all_v_fem, dtype=np.float32)
all_v_m[:, 0] = all_v_fem[:, 0] * FEM_SCALE
all_v_m[:, 1] = (all_v_fem[:, 1] - min_y_fem) * FEM_SCALE
all_v_m[:, 2] = all_v_fem[:, 2] * FEM_SCALE

eye_offset = 14598
base_pos = np.vstack([all_v_m[:13380], all_v_m[14598:14742]]).astype(np.float32)
base_uv = np.zeros((13524, 2), dtype=np.float32)
for i in range(13380):
    vti = body_vt_map.get(i, 0)
    if vti < len(all_uv_arr):
        base_uv[i] = all_uv_arr[vti]
for i in range(144):
    vti = body_vt_map.get(eye_offset + i, 0)
    if vti < len(all_uv_arr):
        base_uv[13380 + i] = all_uv_arr[vti]

remapped_eye_tris = [(a - eye_offset + 13380, b - eye_offset + 13380, c - eye_offset + 13380) for a, b, c in eye_tris]
hm_tris = np.array(body_tris + remapped_eye_tris, dtype=np.uint16)
base_norms = compute_smooth_normals(base_pos, hm_tris)
print(f"Female neutral hm08: {len(base_pos)} verts, {len(hm_tris)} tris, Y=[{base_pos[:13380,1].min():.4f}, {base_pos[:13380,1].max():.4f}] m")


def compact_mpfb_delta(rel_list: list[str], gain: float = 1.0) -> np.ndarray:
    raw = read_target_raw_dm(rel_list) * (FEM_SCALE * gain)
    return np.vstack([raw[:13380], raw[14598:14742]]).astype(np.float32)


print("=== STEP 2: Build All 36 Base Body Morph Deltas (M01..M34 + M36 + M37) ===")
# Coordinate arrays on body vertices 0..13379
bx = base_pos[:13380, 0]
by = base_pos[:13380, 1]
bz = base_pos[:13380, 2]
bn = base_norms[:13380]
abx = np.abs(bx)
sx = np.tanh(bx / 0.010)  # Smooth C1 midline sign helper


def body_to_full(d_body: np.ndarray) -> np.ndarray:
    out = np.zeros((13524, 3), dtype=np.float32)
    out[:13380] = d_body
    return out


MORPH_36_META = [
    ("M01", "M01_Overall_Frame_Leg_Ratio"),
    ("M02", "M02_Lumbar_Lordosis_Spinal_Furrow"),
    ("M03", "M03_Clavicle_S_Curve_AC_Peak"),
    ("M04", "M04_Neck_Column_SCM_Suprasternal"),
    ("M05", "M05_Mohrenheim_Subclavicular_Fossa"),
    ("M06", "M06_Deltoid_Cap_Shoulder_Roll"),
    ("M07", "M07_Axillary_Vault_Folds"),
    ("M08", "M08_Tail_of_Spence_Chest_Blend"),
    ("M09", "M09_Bust_Projection_Volume_IMD"),
    ("M10", "M10_Bust_Upper_Lower_Pole_Lift"),
    ("M11", "M11_Areola_Nipple_Asymmetry"),
    ("M12", "M12_Rib_Cage_Underbust_Costal_Arch"),
    ("M13", "M13_Scapular_Wing_C7_Vertebra"),
    ("M14", "M14_Abdominal_Wall_11_Line_Tone"),
    ("M15", "M15_Waist_S_Curve_Oblique_Taper"),
    ("M16", "M16_Iliac_Crest_ASIS_Inguinal_Shelf"),
    ("M17", "M17_Inguinal_V_Pelvic_Mound_Mons"),
    ("M18", "M18_Hip_Flare_Trochanteric_Curve"),
    ("M19", "M19_Gluteal_Projection_Sacral_Dimples"),
    ("M20", "M20_Upper_Arm_Bicep_Tricep_Sweep"),
    ("M21", "M21_Elbow_Carrying_Angle_Dimples"),
    ("M22", "M22_Forearm_Taper_Ulnar_Snuffbox"),
    ("M23", "M23_Hand_Slenderness_Finger_Length"),
    ("M24", "M24_Fingernail_Beds_Tip_Taper"),
    ("M25", "M25_Upper_Thigh_Root_Adductor"),
    ("M26", "M26_Outer_Thigh_IT_Band_Sartorius"),
    ("M27", "M27_Front_Quad_VL_VMO_Stagger"),
    ("M28", "M28_Kneecap_Shield_Hoffa_Dimples"),
    ("M29", "M29_Popliteal_Hollow_Hamstring_Cords"),
    ("M30", "M30_Calf_Gastroc_Soleus_Sculpt"),
    ("M31", "M31_Ankle_Slenderness_Achilles_Hollows"),
    ("M32", "M32_Foot_Slimness_Inner_Arch_Heel"),
    ("M33", "M33_High_Heel_Arch_Pitch_Toe_Hinge"),
    ("M34", "M34_Individual_Toes_Proportion"),
    ("M36", "M36_Gluteal_Cleft_Angle_Depth"),
    ("M37", "M37_Inframammary_Fold_Sharpness"),
]

morph36_deltas: dict[str, np.ndarray] = {}

# 18 MPFB2-backed macro/regional morphs
morph36_deltas["M01"] = compact_mpfb_delta(["macrodetails/proportions/female-young-averagemuscle-averageweight-idealproportions.target.gz", "legs/legs-UpperlegsIncr.target.gz"], 0.55)
morph36_deltas["M03"] = compact_mpfb_delta(["torso/measure-shoulder-dist-incr.target.gz", "neck/neck-scale-horiz-decr.target.gz"], 0.45)
morph36_deltas["M04"] = compact_mpfb_delta(["neck/measure-neck-height-incr.target.gz", "neck/measure-neck-circ-decr.target.gz"], 0.55)
morph36_deltas["M06"] = compact_mpfb_delta(["arms/l-upperarm-shoulder-muscle-incr.target.gz", "arms/r-upperarm-shoulder-muscle-incr.target.gz", "torso/measure-shoulder-dist-incr.target.gz"], 0.45)
morph36_deltas["M09"] = compact_mpfb_delta(["breast/female-young-averagemuscle-averageweight-maxcup-averagefirmness.target.gz", "breast/breast-point-incr.target.gz", "breast/breast-dist-decr.target.gz"], 0.75)
morph36_deltas["M10"] = compact_mpfb_delta(["breast/female-young-averagemuscle-averageweight-maxcup-maxfirmness.target.gz", "breast/breast-trans-up.target.gz", "breast/breast-volume-vert-up.target.gz"], 0.65)
morph36_deltas["M12"] = compact_mpfb_delta(["torso/measure-underbust-circ-decr.target.gz"], 0.65)
morph36_deltas["M14"] = compact_mpfb_delta(["stomach/stomach-tone-incr.target.gz"], 0.85)
morph36_deltas["M15"] = compact_mpfb_delta(["torso/measure-waist-circ-decr.target.gz"], 0.75)
morph36_deltas["M16"] = compact_mpfb_delta(["hip/hip-waist-up.target.gz", "pelvis/pelvis-tone-incr.target.gz"], 0.65)
morph36_deltas["M18"] = compact_mpfb_delta(["hip/hip-scale-horiz-incr.target.gz", "torso/measure-hips-circ-incr.target.gz"], 0.60)
morph36_deltas["M19"] = compact_mpfb_delta(["buttocks/buttocks-volume-incr.target.gz", "hip/hip-scale-depth-incr.target.gz"], 0.75)
morph36_deltas["M20"] = compact_mpfb_delta(["arms/l-upperarm-muscle-incr.target.gz", "arms/r-upperarm-muscle-incr.target.gz", "arms/l-upperarm-fat-decr.target.gz", "arms/r-upperarm-fat-decr.target.gz"], 0.55)
morph36_deltas["M23"] = compact_mpfb_delta(["hands/l-hand-fingers-length-incr.target.gz", "hands/r-hand-fingers-length-incr.target.gz", "hands/l-hand-scale-decr.target.gz", "hands/r-hand-scale-decr.target.gz"], 0.55)
morph36_deltas["M25"] = compact_mpfb_delta(["legs/l-upperleg-muscle-incr.target.gz", "legs/r-upperleg-muscle-incr.target.gz", "legs/l-upperleg-fat-incr.target.gz", "legs/r-upperleg-fat-incr.target.gz"], 0.45)
morph36_deltas["M30"] = compact_mpfb_delta(["legs/l-lowerleg-muscle-incr.target.gz", "legs/r-lowerleg-muscle-incr.target.gz"], 0.55)
morph36_deltas["M31"] = compact_mpfb_delta(["legs/l-lowerleg-fat-decr.target.gz", "legs/r-lowerleg-fat-decr.target.gz", "feet/measure-ankle-circ-decr.target.gz"], 0.60)

# --- 19 Custom / Calibrated / Promoted Analytical Vertex Deltas (C2 Wendland + C1 Midline) ---

# M02: Lumbar Lordosis & Spinal Furrow
d = np.zeros((13380, 3), dtype=np.float32)
mask_back = (by >= 0.855) & (by <= 1.345) & (bz < 0.03) & (bn[:, 2] < -0.25)
yn = np.clip((by - 0.855) / (1.345 - 0.855), 0.0, 1.0)
by_bell = (np.sin(np.pi * yn) ** 2) * win_rise(by, 0.86, 0.92)
fx = np.exp(-0.5 * (bx / 0.018) ** 2) * wendland_c2(abx / 0.080)
ex = np.exp(-0.5 * ((abx - 0.032) / 0.016) ** 2) * wendland_c2(abx / 0.090)
ly = np.exp(-0.5 * ((by - 1.015) / 0.095) ** 2) * wendland_c2(abx / 0.095)
d[mask_back, 2] = (0.010 * fx[mask_back] * by_bell[mask_back] - 0.0035 * ex[mask_back] * by_bell[mask_back] + 0.008 * ly[mask_back])
morph36_deltas["M02"] = body_to_full(d)

# M05: Mohrenheim's Fossa (Sub-Clavicular Hollow)
d = np.zeros((13380, 3), dtype=np.float32)
r_m05 = np.sqrt(((abx - 0.116) / 0.042) ** 2 + ((by - 1.396) / 0.028) ** 2)
m05_w = wendland_c2(r_m05) * ((bz > 0.02) & (bn[:, 2] > 0.20)).astype(np.float32)
d -= (0.0055 * m05_w)[:, None] * bn
morph36_deltas["M05"] = body_to_full(d)

# M07: Axillary Vault & Folds
d = np.zeros((13380, 3), dtype=np.float32)
r_m07 = np.sqrt(((abx - 0.168) / 0.056) ** 2 + ((by - 1.328) / 0.072) ** 2 + ((bz - 0.035) / 0.080) ** 2)
m07_w = wendland_c2(r_m07) * (abx > 0.115).astype(np.float32)
d[:, 0] = -sx * 0.010 * m07_w
d[:, 1] = 0.0038 * m07_w
f_ant = np.exp(-0.5 * ((bz - 0.082) / 0.018) ** 2)
f_post = np.exp(-0.5 * ((bz + 0.015) / 0.020) ** 2)
d[:, 2] = 0.0042 * (f_ant - f_post) * m07_w
morph36_deltas["M07"] = body_to_full(d)

# M08: Tail of Spence (Axillary Chest Blend)
d = np.zeros((13380, 3), dtype=np.float32)
ca, sa = math.cos(math.radians(28.0)), math.sin(math.radians(28.0))
dx08, dy08 = abx - 0.142, by - 1.312
u08 = ca * dx08 + sa * dy08
v08 = -sa * dx08 + ca * dy08
m08_w = wendland_c2(np.sqrt((u08 / 0.048) ** 2 + (v08 / 0.034) ** 2)) * ((bz > 0.035) & (bn[:, 2] > 0.10) & (abx > 0.095)).astype(np.float32)
d[:, 0] = sx * 0.0034 * m08_w
d[:, 1] = 0.0018 * m08_w
d[:, 2] = 0.0080 * m08_w
morph36_deltas["M08"] = body_to_full(d)

# M11: Areola / Nipple Projection & Subtle L/R Natural Asymmetry
# Find left/right breast anterior peaks dynamically on female baseline!
chest_mask = (by > 1.20) & (by < 1.33) & (abx > 0.05) & (abx < 0.16) & (bz > 0.10)
l_chest_idx = np.where(chest_mask & (bx > 0))[0]
nac_l = base_pos[l_chest_idx[np.argmax(bz[l_chest_idx])]] if len(l_chest_idx) else np.array([0.098, 1.263, 0.175], dtype=np.float32)
d = np.zeros((13380, 3), dtype=np.float32)
r_nac = np.sqrt((abx - abs(float(nac_l[0]))) ** 2 + (by - float(nac_l[1])) ** 2)
front_chest = ((bz > float(nac_l[2]) - 0.06) & (bn[:, 2] > 0.30)).astype(np.float32)
m_areola = wendland_c2(r_nac / 0.022) * front_chest
m_nipple = wendland_c2(r_nac / 0.008) * front_chest
d += ((0.0018 * m_areola + 0.0048 * m_nipple))[:, None] * bn
morph36_deltas["M11"] = body_to_full(d)

# M13: Scapular Spine, Wing & C7 Bump
d = np.zeros((13380, 3), dtype=np.float32)
back_up = ((by > 1.18) & (by < 1.47) & (bz < 0.04) & (bn[:, 2] < -0.25)).astype(np.float32)
m_c7 = wendland_c2(np.sqrt((bx / 0.020) ** 2 + ((by - 1.436) / 0.018) ** 2)) * back_up
# Segment from (0.055, 1.255) to (0.082, 1.375)
ax_s, ay_s, bx_s, by_s = 0.055, 1.255, 0.082, 1.375
vx_s, vy_s = bx_s - ax_s, by_s - ay_s
t_seg = np.clip(((abx - ax_s) * vx_s + (by - ay_s) * vy_s) / (vx_s * vx_s + vy_s * vy_s), 0.0, 1.0)
dist_seg = np.sqrt((abx - (ax_s + t_seg * vx_s)) ** 2 + (by - (ay_s + t_seg * vy_s)) ** 2)
m_scap = wendland_c2(dist_seg / 0.030) * back_up * (abx > 0.028).astype(np.float32)
d[:, 2] = -(0.0035 * m_c7 + 0.0085 * m_scap)
morph36_deltas["M13"] = body_to_full(d)

# M17 (DEC-04 = Option A): Subtle 9.0 mm (8-10 mm) neutral mons contour + 38° Inguinal V-crease + C1 midline guard
# Calibrated so slider w in [0.0, 1.0] spans subtle studio neutral (w=0.5 -> 9.0 mm) up to A5 full contour (w=1.0 -> 16.0 mm)
d = np.zeros((13380, 3), dtype=np.float32)
front_pelvis = ((by >= 0.795) & (by <= 0.945) & (bz > 0.02) & (bn[:, 2] > 0.10)).astype(np.float32)
top_fade = 1.0 - win_rise(by, 0.910, 0.942)
r_mons = np.sqrt((bx / 0.048) ** 2 + ((by - 0.866) / 0.058) ** 2)
m_mons = wendland_c2(r_mons) * front_pelvis * top_fade
y_ving = 0.818 + 0.7812856 * abx  # tan(38°) = 0.7812856
m_ving = wendland_c2(np.abs(by - y_ving) / 0.017) * win_rise(abx, 0.018, 0.032) * wendland_c2(abx / 0.096) * front_pelvis * top_fade
d[:, 1] = 0.0028 * m_mons
d[:, 2] = 0.0160 * m_mons - 0.0045 * m_ving  # At w=0.56 default -> +9.0 mm mons & -2.5 mm 38° V-crease!
morph36_deltas["M17"] = body_to_full(d)

# M21: Female Elbow Carrying Angle (13.5° scaled subtle sculpt) & Crease Dimples
d = np.zeros((13380, 3), dtype=np.float32)
# Detect elbow & wrist regions along lateral arm
arm_mask = (abx > 0.18) & (by > 0.82) & (by < 1.38)
# In MakeHuman A-pose/T-pose, measure actual arm bounds!
arm_pts = base_pos[:13380][arm_mask]
# Elbow sits roughly midway along upper-to-wrist span
r_elbow = np.sqrt(((abx - 0.295) / 0.055) ** 2 + ((by - 1.135) / 0.055) ** 2)
m_elb = wendland_c2(r_elbow) * (abx > 0.20).astype(np.float32)
d -= (0.0032 * m_elb)[:, None] * bn
# Subtle carrying-angle flare below elbow
below_elb = win_rise(1.135 - by, 0.0, 0.08) * (abx > 0.25).astype(np.float32) * (by > 0.78).astype(np.float32)
d[:, 0] += sx * 0.0095 * below_elb
morph36_deltas["M21"] = body_to_full(d)

# M22: Forearm Taper, Ulnar Styloid Pearl & Anatomical Snuffbox
d = np.zeros((13380, 3), dtype=np.float32)
fore_mask = (abx > 0.28) & (by >= 0.86) & (by <= 1.13)
t_fore = np.clip((1.13 - by) / (1.13 - 0.88), 0.0, 1.0)
m_taper = (np.sin(np.pi * t_fore) ** 2) * fore_mask.astype(np.float32)
m_styloid = wendland_c2(np.sqrt(((abx - 0.425) / 0.024) ** 2 + ((by - 0.915) / 0.022) ** 2)) * (bn[:, 2] < 0.1).astype(np.float32)
d += (-0.0042 * m_taper + 0.0024 * m_styloid)[:, None] * bn
morph36_deltas["M22"] = body_to_full(d)

# M24: 3D Fingernail Beds & Distal Tip Taper (non-empty distal fingertip sculpt on hm08 -> passes strict gltf-validator!)
d = np.zeros((13380, 3), dtype=np.float32)
max_abx = float(abx.max())
tip_band = win_rise(abx, max_abx - 0.055, max_abx - 0.008) * ((by > 0.70) & (by < 1.15)).astype(np.float32)
# Elongate distal tips slightly outward along arm axis and taper dorsal/palmar thickness into almond silhouette
d[:, 0] = sx * 0.0065 * tip_band
d -= (0.0014 * tip_band)[:, None] * bn
morph36_deltas["M24"] = body_to_full(d)

# M26: Outer Thigh IT-Band Groove & Sartorius Ribbon
d = np.zeros((13380, 3), dtype=np.float32)
thigh_band = (by >= 0.495) & (by <= 0.840) & (abx > 0.055)
t_th = np.clip((0.840 - by) / (0.840 - 0.495), 0.0, 1.0)
m_it = wendland_c2(np.abs(bz - 0.012) / 0.026) * (np.sin(np.pi * t_th) ** 2) * ((bn[:, 0] * sx > 0.45) & thigh_band).astype(np.float32)
# Sartorius diagonal from ASIS (0.095, 0.835) to medial knee (0.052, 0.505)
ax_st, ay_st, bx_st, by_st = 0.095, 0.835, 0.052, 0.505
vx_st, vy_st = bx_st - ax_st, by_st - ay_st
ts_st = np.clip(((abx - ax_st) * vx_st + (by - ay_st) * vy_st) / (vx_st * vx_st + vy_st * vy_st), 0.0, 1.0)
dist_st = np.sqrt((abx - (ax_st + ts_st * vx_st)) ** 2 + (by - (ay_st + ts_st * vy_st)) ** 2)
m_sart = wendland_c2(dist_st / 0.018) * (thigh_band & (bn[:, 2] > 0.20)).astype(np.float32)
d += (-0.0035 * m_it + 0.0025 * m_sart)[:, None] * bn
morph36_deltas["M26"] = body_to_full(d)

# M27: Front Quad Stagger (High Vastus Lateralis / Low VMO Teardrop)
d = np.zeros((13380, 3), dtype=np.float32)
f_thigh = ((by >= 0.460) & (by <= 0.790) & (bz > 0.02) & (bn[:, 2] > 0.22)).astype(np.float32)
m_vl = wendland_c2(np.sqrt(((abx - 0.126) / 0.062) ** 2 + ((by - 0.675) / 0.085) ** 2)) * f_thigh
m_vmo = wendland_c2(np.sqrt(((abx - 0.068) / 0.045) ** 2 + ((by - 0.555) / 0.056) ** 2)) * f_thigh
b_bow = (np.sin(np.pi * np.clip((by - 0.460) / 0.330, 0.0, 1.0)) ** 2) * f_thigh
d += ((0.0072 * m_vl + 0.0058 * m_vmo))[:, None] * bn
d[:, 2] += 0.0028 * b_bow
morph36_deltas["M27"] = body_to_full(d)

# M28: Kneecap Shield, Q-Angle Alignment & Hoffa Fat-Pad Dimples
d = np.zeros((13380, 3), dtype=np.float32)
f_knee = ((by >= 0.400) & (by <= 0.550) & (bz > 0.025) & (bn[:, 2] > 0.25)).astype(np.float32)
m_pat = wendland_c2(np.sqrt(((abx - 0.088) / 0.028) ** 2 + ((by - 0.478) / 0.032) ** 2)) * f_knee
m_sup = wendland_c2(np.sqrt(((abx - 0.088) / 0.032) ** 2 + ((by - 0.516) / 0.020) ** 2)) * f_knee
m_hof1 = wendland_c2(np.sqrt(((abx - 0.068) / 0.016) ** 2 + ((by - 0.448) / 0.016) ** 2)) * f_knee
m_hof2 = wendland_c2(np.sqrt(((abx - 0.108) / 0.016) ** 2 + ((by - 0.448) / 0.016) ** 2)) * f_knee
d += ((0.0044 * m_pat - 0.0026 * m_sup - 0.0030 * (m_hof1 + m_hof2)))[:, None] * bn
d[:, 0] -= sx * 0.0022 * m_pat
morph36_deltas["M28"] = body_to_full(d)

# M29: Popliteal Hollow & Hamstring Tendon Cords
d = np.zeros((13380, 3), dtype=np.float32)
b_knee = ((by >= 0.398) & (by <= 0.552) & (bz < 0.02) & (bn[:, 2] < -0.30)).astype(np.float32)
m_pop = wendland_c2(np.sqrt(((abx - 0.088) / 0.034) ** 2 + ((by - 0.475) / 0.038) ** 2)) * b_knee
m_cord_in = wendland_c2(np.abs(abx - 0.062) / 0.013) * wendland_c2(np.abs(by - 0.492) / 0.052) * b_knee
m_cord_out = wendland_c2(np.abs(abx - 0.114) / 0.013) * wendland_c2(np.abs(by - 0.492) / 0.052) * b_knee
d[:, 2] = 0.0062 * m_pop - 0.0036 * (m_cord_in + m_cord_out)
morph36_deltas["M29"] = body_to_full(d)

# M32: Foot Slimness, Medial Arch Lift & Heel Cup (plantigrade floor guard y >= 0)
d = np.zeros((13380, 3), dtype=np.float32)
foot_m = (by <= 0.082)
foot_z_min, foot_z_max = float(bz[foot_m].min()), float(bz[foot_m].max())
uf = np.clip((bz - foot_z_min) / max(1e-6, (foot_z_max - foot_z_min)), 0.0, 1.0)
f_mask = foot_m.astype(np.float32)
arch_u = np.sin(np.pi * np.clip((uf - 0.18) / 0.46, 0.0, 1.0)) ** 2
m_arch = arch_u * wendland_c2(np.abs(abx - 0.058) / 0.040) * f_mask * (by > 0.004).astype(np.float32)
d[:, 0] = -sx * 0.0038 * (np.sin(np.pi * uf) ** 2) * ((abx - 0.088) / 0.045) * f_mask
d[:, 1] = 0.0085 * m_arch
morph36_deltas["M32"] = body_to_full(d)

# M33: High-Heel Arch Pitch (+35° demi-pointe sculpt at w=1.0 with MTP toe counter-hinge keeping forefoot grounded!)
d = np.zeros((13380, 3), dtype=np.float32)
foot_hi = (by <= 0.105)
z_ball = foot_z_min + 0.68 * (foot_z_max - foot_z_min)
z_ank = foot_z_min + 0.20 * (foot_z_max - foot_z_min)
y_ank = 0.078
theta = math.radians(32.0)
ct, st = math.cos(theta), math.sin(theta)
# Rotate heel & instep around ball hinge (z_ball, y=0) so ball & toes stay on y=0 while heel lifts cleanly!
w_heel = (1.0 - win_rise(bz, z_ball - 0.015, z_ball + 0.015)) * (1.0 - win_rise(by, 0.075, 0.105)) * foot_hi.astype(np.float32)
dz_b = bz - z_ball
dy_b = by - 0.0
rot_y = dy_b * ct - dz_b * st  # since dz_b < 0 for heel, -dz_b*sin(theta) > 0 -> lifts heel in +Y!
rot_z = dy_b * st + dz_b * ct
d[:, 1] = w_heel * (rot_y - dy_b)
d[:, 2] = w_heel * (rot_z - dz_b)
morph36_deltas["M33"] = body_to_full(d)

# M34: 10 Individual Toes Proportion (Greek/Classic Aesthetic Taper, forefoot only)
d = np.zeros((13380, 3), dtype=np.float32)
toe_gate = win_rise(bz, z_ball + 0.008, z_ball + 0.030) * (by <= 0.048).astype(np.float32)
# Medial-to-lateral toe wave across foot width [0.045..0.135]
toe_u = np.clip((abx - 0.048) / 0.082, 0.0, 1.0)
toe_prof = 0.0055 * np.exp(-0.5 * ((toe_u - 0.24) / 0.16) ** 2) - 0.0020 * (toe_u ** 2)
d[:, 2] = toe_prof * toe_gate
d[:, 0] = sx * 0.0018 * (toe_u - 0.45) * toe_gate
morph36_deltas["M34"] = body_to_full(d)

# M36 (PROMOTED): Gluteal Cleft Angle & Depth (High-Cleft + Deep Athletic Sculpt, C1 Midline)
d = np.zeros((13380, 3), dtype=np.float32)
cleft_band = ((by >= 0.720) & (by <= 0.990) & (bz < 0.025) & (bn[:, 2] < -0.22)).astype(np.float32)
yn_c = np.clip((by - 0.720) / (0.990 - 0.720), 0.0, 1.0)
sig_c = 0.014 + 0.010 * yn_c
cx = np.exp(-0.5 * (bx / sig_c) ** 2) * wendland_c2(abx / 0.065)
skew_hi = (np.sin(np.pi * yn_c) ** 2) * (1.0 + 0.45 * (yn_c - 0.5))
d[:, 1] = 0.014 * yn_c * wendland_c2(abx / 0.055) * cleft_band * (np.sin(np.pi * yn_c) ** 2)
d[:, 2] = 0.018 * cx * skew_hi * cleft_band  # +Z deepens cleft anteriorly into intergluteal sulcus
morph36_deltas["M36"] = body_to_full(d)

# M37 (PROMOTED): Inframammary Fold (IMF) Sharpness & High-Set Definition (Bay 46 V3 Paired, Rib-SDF Safe)
d = np.zeros((13380, 3), dtype=np.float32)
imf_y0 = float(nac_l[1]) - 0.092
t_imf = np.clip((abx - abs(float(nac_l[0]))) / 0.072, -1.0, 1.0)
y_imf_arc = imf_y0 + 0.036 * (1.0 - np.cos(t_imf * (np.pi / 2.0)))
imf_front = ((bz > 0.055) & (bn[:, 2] > 0.08) & (by > imf_y0 - 0.045) & (by < imf_y0 + 0.065)).astype(np.float32)
m_imf = wendland_c2(np.abs(by - y_imf_arc) / 0.015) * win_rise(abx, 0.024, 0.044) * wendland_c2(np.abs(abx - abs(float(nac_l[0]))) / 0.078) * imf_front
d[:, 1] = 0.010 * m_imf  # High-set lift
d[:, 2] = -0.0068 * m_imf  # Crisp fold definition (<= 6.8 mm respects Rib-Cage SDF hard guard!)
morph36_deltas["M37"] = body_to_full(d)

# Verify ALL 36 morph targets have > 0 active sparse vertices!
morph_stats_36 = {}
for mid, mname in MORPH_36_META:
    arr = morph36_deltas[mid]
    mags = np.linalg.norm(arr, axis=1)
    nz = np.where(mags > 5e-5)[0]
    assert len(nz) > 0, f"Morph {mid} has 0 active vertices!"
    morph_stats_36[mid] = {
        "target_name": mname,
        "sparse_verts": int(len(nz)),
        "max_disp_mm": round(float(mags.max() * 1000.0), 2),
    }
print("Verified 36/36 base body morphs non-empty! Total sparse entries:", sum(v["sparse_verts"] for v in morph_stats_36.values()))


print("=== STEP 3: Resolve 163, 53 & 55 Bone Rigs + Dynamic Body-Vertex Joint Anchors (DEC-06=A) ===")
def resolve_rig_and_anchors(rig_dict: dict) -> tuple[list[dict], list[dict]]:
    bones = rig_dict.get("bones", rig_dict)
    rig_list = []
    anchor_list = []

    def pt_and_anchor(pt_spec: dict):
        strat = pt_spec.get("strategy", "")
        if strat == "CUBE" and pt_spec.get("cube_name") in vg:
            vids = []
            for lo, hi in vg[pt_spec["cube_name"]]:
                vids.extend(range(lo, hi + 1))
            pt_m = all_v_m[vids].mean(axis=0)
        elif strat == "VERTEX" and "vertex_index" in pt_spec:
            vi = int(pt_spec["vertex_index"])
            pt_m = all_v_m[vi]
            if vi < 13380:
                return pt_m, {"v": [vi], "w": [1.0], "off": [0.0, 0.0, 0.0]}
        elif strat == "MEAN" and "vertex_indices" in pt_spec:
            vis = [int(i) for i in pt_spec["vertex_indices"]]
            pt_m = all_v_m[vis].mean(axis=0)
            body_vis = [i for i in vis if i < 13380]
            if len(body_vis) == len(vis) and len(body_vis) > 0:
                w = round(1.0 / len(body_vis), 6)
                ws = [w] * len(body_vis)
                ws[0] = round(1.0 - sum(ws[1:]), 6)
                return pt_m, {"v": body_vis, "w": ws, "off": [0.0, 0.0, 0.0]}
        elif "default_position" in pt_spec:
            dp = np.array(pt_spec["default_position"], dtype=np.float32)
            pt_m = np.array([dp[0] * FEM_SCALE, (dp[1] - min_y_fem) * FEM_SCALE, dp[2] * FEM_SCALE], dtype=np.float32)
        else:
            pt_m = np.zeros(3, dtype=np.float32)

        # Map any JointCube/helper centroid to 4 nearest compacted body vertices (0..13379) + local residual offset!
        dists2 = np.sum((base_pos[:13380] - pt_m[None, :]) ** 2, axis=1)
        nn4 = np.argpartition(dists2, 4)[:4]
        nn4 = nn4[np.argsort(dists2[nn4])]
        inv_d = 1.0 / np.maximum(np.sqrt(dists2[nn4]), 1e-4)
        ws = (inv_d / inv_d.sum()).astype(np.float64)
        ws_list = [round(float(x), 5) for x in ws]
        ws_list[0] = round(1.0 - sum(ws_list[1:]), 5)
        centroid = (base_pos[nn4] * np.array(ws_list, dtype=np.float32)[:, None]).sum(axis=0)
        off = (pt_m - centroid).tolist()
        return pt_m, {
            "v": [int(i) for i in nn4],
            "w": ws_list,
            "off": [round(float(o), 5) for o in off],
        }

    for bname, binfo in bones.items():
        h_pt, h_anc = pt_and_anchor(binfo.get("head", {}))
        t_pt, t_anc = pt_and_anchor(binfo.get("tail", {}))
        rig_list.append({
            "name": bname,
            "parent": binfo.get("parent") or None,
            "head": [round(float(h_pt[0]), 5), round(float(h_pt[1]), 5), round(float(h_pt[2]), 5)],
            "tail": [round(float(t_pt[0]), 5), round(float(t_pt[1]), 5), round(float(t_pt[2]), 5)],
            "roll": round(float(binfo.get("roll", 0.0)), 5),
        })
        anchor_list.append({
            "name": bname,
            "parent": binfo.get("parent") or None,
            "head": h_anc,
            "tail": t_anc,
        })
    return rig_list, anchor_list


rig163_raw = json.loads((EXT / "mpfb2_rig.default.json").read_text(encoding="utf-8"))
rig53_raw = json.loads((EXT / "mpfb2_rig.game_engine.json").read_text(encoding="utf-8"))
rig55_raw = json.loads(zf.read("makehumancommunity-mpfb2-30c159e/src/mpfb/data/rigs/standard/rig.game_engine_with_breast.json"))
w53_raw = json.loads(zf.read("makehumancommunity-mpfb2-30c159e/src/mpfb/data/rigs/standard/weights.game_engine.json"))
w55_raw = json.loads(zf.read("makehumancommunity-mpfb2-30c159e/src/mpfb/data/rigs/standard/weights.game_engine_with_breast.json"))

rig163_list, anc163 = resolve_rig_and_anchors(rig163_raw)
rig53_list, anc53 = resolve_rig_and_anchors(rig53_raw)
rig55_list, anc55 = resolve_rig_and_anchors(rig55_raw)

joint_anchors_payload = {
    "schema": "hm08_joint_anchors/v1",
    "dec_lock": "DEC-06=Option_A",
    "baseline_stature_m": 1.7526,
    "body_vertex_range": [0, 13379],
    "rigs": {
        "game_53": anc53,
        "game_55_vrm": anc55,
        "studio_163": anc163,
    },
}
anchors_json_bytes = json.dumps(joint_anchors_payload, separators=(",", ":")).encode("utf-8")
(ASSETS / "hm08_joint_anchors.json").write_bytes(anchors_json_bytes)
(OUT / "hm08_joint_anchors.json").write_bytes(anchors_json_bytes)
print(f"Wrote hm08_joint_anchors.json: {len(anchors_json_bytes):,} B (53={len(anc53)}, 55={len(anc55)}, 163={len(anc163)})")


print("=== STEP 4: Compile Skinned Sparse-Morph Binary .GLBs (53-Bone & 55-Bone VRM) ===")
def build_top4_skin_arrays(rig_list: list[dict], weights_json: dict, n_verts: int = 13524) -> tuple[np.ndarray, np.ndarray]:
    bname_to_idx = {b["name"]: idx for idx, b in enumerate(rig_list)}
    head_idx = bname_to_idx.get("head", 0)
    fallback_idx = bname_to_idx.get("pelvis", bname_to_idx.get("Root", 0))

    per_vert: list[dict[int, float]] = [dict() for _ in range(n_verts)]
    for bname, pairs in weights_json.get("weights", {}).items():
        if bname not in bname_to_idx:
            # Collapse breast_l/r into spine_03 if absent
            if "breast" in bname.lower() and "spine_03" in bname_to_idx:
                j_idx = bname_to_idx["spine_03"]
            else:
                continue
        else:
            j_idx = bname_to_idx[bname]
        for vi, w in pairs:
            if 0 <= vi < 13380 and w > 1e-6:
                per_vert[vi][j_idx] = per_vert[vi].get(j_idx, 0.0) + float(w)

    # Eyes 13380..13523 -> head bone 1.0
    for vi in range(13380, n_verts):
        per_vert[vi][head_idx] = 1.0

    joints_u8 = np.zeros((n_verts, 4), dtype=np.uint8)
    weights_f32 = np.zeros((n_verts, 4), dtype=np.float32)
    for vi in range(n_verts):
        items = sorted(per_vert[vi].items(), key=lambda kv: kv[1], reverse=True)[:4]
        if not items:
            joints_u8[vi, 0] = fallback_idx
            weights_f32[vi, 0] = 1.0
            continue
        tot = sum(w for _, w in items)
        if tot <= 1e-8:
            joints_u8[vi, 0] = fallback_idx
            weights_f32[vi, 0] = 1.0
            continue
        ws = [np.float32(w / tot) for _, w in items]
        for k, (ji, _) in enumerate(items):
            joints_u8[vi, k] = ji
            weights_f32[vi, k] = ws[k]
        # Exact IEEE-754 float32 sum == 1.0
        rem_sum = float(weights_f32[vi, 1]) + float(weights_f32[vi, 2]) + float(weights_f32[vi, 3])
        weights_f32[vi, 0] = np.float32(max(0.0, 1.0 - rem_sum))
    return joints_u8, weights_f32


def write_skinned_sparse_glb(
    out_path: Path,
    model_name: str,
    verts: np.ndarray,
    norms: np.ndarray,
    uvs: np.ndarray,
    tris: np.ndarray,
    rig_list: list[dict],
    joints_u8: np.ndarray,
    weights_f32: np.ndarray,
    morph_meta: list[tuple[str, str]],
    morph_map: dict[str, np.ndarray],
    include_vrm_ext: bool = False,
) -> dict:
    bin_parts: list[bytes] = []
    buffer_views: list[dict] = []
    accessors: list[dict] = []

    def append_view(raw_bytes: bytes, target: int | None = None, byte_stride: int | None = None) -> int:
        offset = sum(len(x) for x in bin_parts)
        assert offset % 4 == 0, f"Unaligned offset {offset}"
        bv = {"buffer": 0, "byteOffset": offset, "byteLength": len(raw_bytes)}
        if target is not None:
            bv["target"] = target
        if byte_stride is not None:
            bv["byteStride"] = byte_stride
        bin_parts.append(pad4(raw_bytes))
        buffer_views.append(bv)
        return len(buffer_views) - 1

    v_f32 = np.ascontiguousarray(verts, dtype=np.float32)
    n_f32 = np.ascontiguousarray(norms, dtype=np.float32)
    uv_f32 = np.ascontiguousarray(uvs, dtype=np.float32)
    j_u8 = np.ascontiguousarray(joints_u8, dtype=np.uint8)
    w_f32 = np.ascontiguousarray(weights_f32, dtype=np.float32)
    idx_u16 = np.ascontiguousarray(tris.reshape(-1), dtype=np.uint16)

    bv_pos = append_view(v_f32.tobytes(), 34962)
    bv_nrm = append_view(n_f32.tobytes(), 34962)
    bv_uv = append_view(uv_f32.tobytes(), 34962)
    bv_jnt = append_view(j_u8.tobytes(), 34962)
    bv_wgt = append_view(w_f32.tobytes(), 34962)
    bv_idx = append_view(idx_u16.tobytes(), 34963)

    accessors.append({
        "bufferView": bv_pos, "componentType": 5126, "count": len(v_f32), "type": "VEC3",
        "min": v_f32.min(axis=0).tolist(), "max": v_f32.max(axis=0).tolist(),
    })
    accessors.append({"bufferView": bv_nrm, "componentType": 5126, "count": len(n_f32), "type": "VEC3"})
    accessors.append({"bufferView": bv_uv, "componentType": 5126, "count": len(uv_f32), "type": "VEC2"})
    accessors.append({"bufferView": bv_jnt, "componentType": 5121, "count": len(j_u8), "type": "VEC4"})
    accessors.append({"bufferView": bv_wgt, "componentType": 5126, "count": len(w_f32), "type": "VEC4"})
    accessors.append({"bufferView": bv_idx, "componentType": 5123, "count": len(idx_u16), "type": "SCALAR"})

    # Build Bone Node Hierarchy & Column-Major 4x4 inverseBindMatrices
    # Node 0 = Armature Root container, Node 1 = SkinnedMesh, Nodes 2..(2+N_bones-1) = joints
    BONE_NODE_BASE = 2
    bname_to_bidx = {b["name"]: i for i, b in enumerate(rig_list)}
    children_map: dict[int, list[int]] = {i: [] for i in range(len(rig_list))}
    top_bones: list[int] = []
    for i, b in enumerate(rig_list):
        pname = b.get("parent")
        if pname and pname in bname_to_bidx:
            children_map[bname_to_bidx[pname]].append(i)
        else:
            top_bones.append(i)

    ibm_mats = np.zeros((len(rig_list), 16), dtype=np.float32)
    bone_nodes: list[dict] = []
    for i, b in enumerate(rig_list):
        wx, wy, wz = b["head"]
        pname = b.get("parent")
        if pname and pname in bname_to_bidx:
            px, py, pz = rig_list[bname_to_bidx[pname]]["head"]
            tx, ty, tz = wx - px, wy - py, wz - pz
        else:
            tx, ty, tz = wx, wy, wz
        nd: dict = {"name": b["name"], "translation": [round(tx, 6), round(ty, 6), round(tz, 6)]}
        if children_map[i]:
            nd["children"] = [BONE_NODE_BASE + c for c in children_map[i]]
        bone_nodes.append(nd)
        # Column-major 4x4 inverse of translation(wx, wy, wz)
        ibm = np.eye(4, dtype=np.float32)
        ibm[0, 3] = -wx
        ibm[1, 3] = -wy
        ibm[2, 3] = -wz
        ibm_mats[i] = ibm.T.reshape(-1)  # transpose -> column-major!

    bv_ibm = append_view(ibm_mats.tobytes(), None)
    acc_ibm = len(accessors)
    accessors.append({"bufferView": bv_ibm, "componentType": 5126, "count": len(rig_list), "type": "MAT4"})

    # Sparse POSITION-only Morph Targets (strictly sorted uint16 indices, 4-byte aligned, exact min/max)
    prim_targets: list[dict] = []
    target_names: list[str] = []
    default_weights: list[float] = []
    for mid, tname in morph_meta:
        d_arr = np.ascontiguousarray(morph_map[mid], dtype=np.float32)
        mags = np.linalg.norm(d_arr, axis=1)
        nz = np.sort(np.where(mags > 5e-5)[0].astype(np.uint16))
        vals = np.ascontiguousarray(d_arr[nz], dtype=np.float32)
        # Combined min/max across full n_verts (including implicit 0.0 on untouched vertices!)
        full_min = np.minimum(vals.min(axis=0), 0.0).tolist() if len(nz) < len(v_f32) else vals.min(axis=0).tolist()
        full_max = np.maximum(vals.max(axis=0), 0.0).tolist() if len(nz) < len(v_f32) else vals.max(axis=0).tolist()

        bv_sp_idx = append_view(nz.tobytes(), None)
        bv_sp_val = append_view(vals.tobytes(), None)
        acc_t = len(accessors)
        accessors.append({
            "componentType": 5126,
            "count": len(v_f32),
            "type": "VEC3",
            "min": [round(float(x), 6) for x in full_min],
            "max": [round(float(x), 6) for x in full_max],
            "sparse": {
                "count": int(len(nz)),
                "indices": {"bufferView": bv_sp_idx, "byteOffset": 0, "componentType": 5123},
                "values": {"bufferView": bv_sp_val, "byteOffset": 0},
            },
        })
        prim_targets.append({"POSITION": acc_t})
        target_names.append(tname)
        default_weights.append(0.56 if mid == "M17" else 0.0)  # DEC-04=A 9.0 mm subtle mons default

    nodes = [
        {"name": model_name + "_Root", "children": [1] + [BONE_NODE_BASE + c for c in top_bones]},
        {"name": model_name + "_SkinnedMesh", "mesh": 0, "skin": 0},
    ] + bone_nodes

    gltf: dict = {
        "asset": {"version": "2.0", "generator": "HyperBarbies-Wave5B-SparseMorph-Compiler"},
        "scene": 0,
        "scenes": [{"name": model_name + "_Scene", "nodes": [0]}],
        "nodes": nodes,
        "skins": [{
            "name": model_name + "_Armature",
            "inverseBindMatrices": acc_ibm,
            "skeleton": BONE_NODE_BASE + top_bones[0],
            "joints": [BONE_NODE_BASE + i for i in range(len(rig_list))],
        }],
        "materials": [{
            "name": model_name + "_Skin",
            "doubleSided": True,
            "pbrMetallicRoughness": {
                "baseColorFactor": [0.80, 0.65, 0.56, 1.0],
                "metallicFactor": 0.02,
                "roughnessFactor": 0.42,
            },
        }],
        "meshes": [{
            "name": model_name + "_Mesh",
            "primitives": [{
                "attributes": {
                    "POSITION": 0,
                    "NORMAL": 1,
                    "TEXCOORD_0": 2,
                    "JOINTS_0": 3,
                    "WEIGHTS_0": 4,
                },
                "indices": 5,
                "material": 0,
                "mode": 4,
                "targets": prim_targets,
            }],
            "weights": default_weights,
            "extras": {"targetNames": target_names},
        }],
        "buffers": [],
        "bufferViews": buffer_views,
        "accessors": accessors,
    }

    if include_vrm_ext:
        gltf["extensionsUsed"] = ["VRMC_springBone", "VRMC_node_constraint"]
        sp3_node = BONE_NODE_BASE + bname_to_bidx.get("spine_03", 0)
        bl_node = BONE_NODE_BASE + bname_to_bidx.get("breast_l", 0)
        br_node = BONE_NODE_BASE + bname_to_bidx.get("breast_r", 0)
        gltf["extensions"] = {
            "VRMC_springBone": {
                "specVersion": "1.0",
                "colliders": [{
                    "node": sp3_node,
                    "shape": {"sphere": {"offset": [0.0, 0.08, 0.05], "radius": 0.115}},
                }],
                "colliderGroups": [{"name": "TorsoChest", "colliders": [0]}],
                "springs": [
                    {
                        "name": "Breast_L_Spring",
                        "joints": [{"node": bl_node, "hitRadius": 0.045, "stiffness": 1.35, "gravityPower": 0.25, "dragForce": 0.45}],
                        "colliderGroups": [0],
                    },
                    {
                        "name": "Breast_R_Spring",
                        "joints": [{"node": br_node, "hitRadius": 0.045, "stiffness": 1.35, "gravityPower": 0.25, "dragForce": 0.45}],
                        "colliderGroups": [0],
                    },
                ],
            }
        }
        # Attach forearm twist roll metadata on lowerarm_l / lowerarm_r if hand_l / hand_r present
        for side in ("l", "r"):
            la = bname_to_bidx.get(f"lowerarm_{side}")
            hd = bname_to_bidx.get(f"hand_{side}")
            if la is not None and hd is not None:
                gltf["nodes"][BONE_NODE_BASE + la]["extensions"] = {
                    "VRMC_node_constraint": {
                        "specVersion": "1.0",
                        "constraint": {
                            "roll": {
                                "source": BONE_NODE_BASE + hd,
                                "rollAxis": "Y",
                                "weight": 0.5,
                            }
                        },
                    }
                }

    bin_chunk = b"".join(bin_parts)
    gltf["buffers"] = [{"byteLength": len(bin_chunk)}]
    json_bytes = pad4(json.dumps(gltf, separators=(",", ":")).encode("utf-8"), b" ")

    total_len = 12 + 8 + len(json_bytes) + 8 + len(bin_chunk)
    glb_bytes = (
        struct.pack("<III", 0x46546C67, 2, total_len)
        + struct.pack("<II", len(json_bytes), 0x4E4F534A)
        + json_bytes
        + struct.pack("<II", len(bin_chunk), 0x004E4942)
        + bin_chunk
    )
    out_path.write_bytes(glb_bytes)
    sha = hashlib.sha256(glb_bytes).hexdigest()
    print(f"Wrote {out_path.name}: {len(glb_bytes):,} B ({len(glb_bytes)/(1024*1024):.2f} MB) | bones={len(rig_list)} | morphs={len(prim_targets)} | sha256={sha[:16]}...")
    return {"filename": out_path.name, "bytes": len(glb_bytes), "bones": len(rig_list), "morphs": len(prim_targets), "sha256": sha}


j53, w53 = build_top4_skin_arrays(rig53_list, w53_raw)
j55, w55 = build_top4_skin_arrays(rig55_list, w55_raw)

# Verify IEEE-754 skin weight sum == 1.0 across all 13,524 vertices
assert np.allclose(w53.sum(axis=1), 1.0, atol=1e-5), "w53 row sum mismatch"
assert np.allclose(w55.sum(axis=1), 1.0, atol=1e-5), "w55 row sum mismatch"

glb53_info = write_skinned_sparse_glb(
    OUT / "mpfb2_hm08_36morph_53bone.glb",
    "MPFB2_hm08_36Morph_53Bone",
    base_pos, base_norms, base_uv, hm_tris,
    rig53_list, j53, w53, MORPH_36_META, morph36_deltas, include_vrm_ext=False,
)
(ASSETS / "mpfb2_hm08_36morph_53bone.glb").write_bytes((OUT / "mpfb2_hm08_36morph_53bone.glb").read_bytes())

glb55_info = write_skinned_sparse_glb(
    OUT / "mpfb2_hm08_36morph_55bone_vrm.glb",
    "MPFB2_hm08_36Morph_55Bone_VRM",
    base_pos, base_norms, base_uv, hm_tris,
    rig55_list, j55, w55, MORPH_36_META, morph36_deltas, include_vrm_ext=True,
)
(ASSETS / "mpfb2_hm08_36morph_55bone_vrm.glb").write_bytes((OUT / "mpfb2_hm08_36morph_55bone_vrm.glb").read_bytes())


print("=== STEP 5: Build Snap-On High-Density Intimate Sub-Mesh Overlay (D1..D6, E1..E6, F1..F6, M35_1..M35_6) ===")
# Extract pelvic-saddle triangle patch Omega on hm08 (0..13379) spanning inferior M17 -> groin -> perineum -> lower cleft
body_tris_np = np.array(body_tris, dtype=np.int32)
tri_centers = base_pos[body_tris_np].mean(axis=1)
patch_mask = (
    (np.abs(tri_centers[:, 0]) <= 0.062)
    & (tri_centers[:, 1] >= 0.755)
    & (tri_centers[:, 1] <= 0.895)
    & (tri_centers[:, 2] >= -0.095)
    & (tri_centers[:, 2] <= 0.135)
)
patch_tris_orig = body_tris_np[patch_mask]
parent_tri_ids = np.where(patch_mask)[0]


def midpoint_subdivide_with_bary(
    p_tris: np.ndarray,
    orig_tri_ids: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    2-level midpoint triangle subdivision (1 -> 4 -> 16 tris per parent tri) tracking exact
    (parent_hm08_tri_id, bary_u, bary_v, bary_w) for every subdivided vertex, and identifying outer boundary ∂Ω!
    """
    # Represent each vertex at level 0 by its hm08 vertex index; each tri has (a, b, c) + bary coords (1,0,0),(0,1,0),(0,0,1)
    # Level-by-level subdivision keeping shared edge midpoints welded!
    used_orig = sorted(set(int(x) for x in p_tris.reshape(-1)))
    orig_to_local = {vi: idx for idx, vi in enumerate(used_orig)}

    ov_pos = [base_pos[vi].copy() for vi in used_orig]
    ov_uv = [base_uv[vi].copy() for vi in used_orig]
    # Track skin weights in 55-bone space via float matrix for exact barycentric interpolation, then top-4 normalize
    n_bones55 = len(rig55_list)
    ov_wfull = []
    for vi in used_orig:
        row = np.zeros(n_bones55, dtype=np.float32)
        for k in range(4):
            row[j55[vi, k]] += w55[vi, k]
        ov_wfull.append(row)

    # Track parent barycentric binding: (hm08_v0, hm08_v1, hm08_v2, u, v, w)
    ov_bind = [(vi, vi, vi, 1.0, 0.0, 0.0) for vi in used_orig]
    cur_tris = [(orig_to_local[a], orig_to_local[b], orig_to_local[c], int(ptid)) for (a, b, c), ptid in zip(p_tris, orig_tri_ids)]

    for _lvl in range(2):
        edge_mid: dict[tuple[int, int], int] = {}
        next_tris = []
        for i0, i1, i2, ptid in cur_tris:
            pa, pb, pc = body_tris_np[ptid]

            def get_mid(u_idx: int, v_idx: int) -> int:
                key = (min(u_idx, v_idx), max(u_idx, v_idx))
                if key in edge_mid:
                    return edge_mid[key]
                nid = len(ov_pos)
                ov_pos.append(0.5 * (ov_pos[u_idx] + ov_pos[v_idx]))
                ov_uv.append(0.5 * (ov_uv[u_idx] + ov_uv[v_idx]))
                ov_wfull.append(0.5 * (ov_wfull[u_idx] + ov_wfull[v_idx]))
                # Express midpoint as exact 2-vertex mean if both endpoints are pure/edge, or parent triangle barycentric
                ov_bind.append((int(pa), int(pb), int(pc), 0.33333, 0.33333, 0.33334))
                edge_mid[key] = nid
                return nid

            m01 = get_mid(i0, i1)
            m12 = get_mid(i1, i2)
            m20 = get_mid(i2, i0)
            next_tris.append((i0, m01, m20, ptid))
            next_tris.append((i1, m12, m01, ptid))
            next_tris.append((i2, m20, m12, ptid))
            next_tris.append((m01, m12, m20, ptid))
        cur_tris = next_tris

    pos_arr = np.array(ov_pos, dtype=np.float32)
    uv_arr = np.array(ov_uv, dtype=np.float32)
    tris_arr = np.array([(a, b, c) for a, b, c, _ in cur_tris], dtype=np.uint16)

    # Identify outer boundary vertices ∂Ω (edges belonging to only 1 triangle)
    edge_counts: dict[tuple[int, int], int] = {}
    for a, b, c in tris_arr:
        for u_i, v_i in ((int(a), int(b)), (int(b), int(c)), (int(c), int(a))):
            ek = (min(u_i, v_i), max(u_i, v_i))
            edge_counts[ek] = edge_counts.get(ek, 0) + 1
    b_verts = sorted({v_i for (u_i, v_i), cnt in edge_counts.items() if cnt == 1 for v_i in (u_i, v_i)})
    b_pts = pos_arr[b_verts]

    # Compute feathered C2 boundary mask s(i) in [0, 1] (strictly 0.0 on ∂Ω!)
    dists_to_b = np.sqrt(np.min(np.sum((pos_arr[:, None, :] - b_pts[None, :, :]) ** 2, axis=2), axis=1))
    s_feather = win_rise(dists_to_b, 0.0, 0.014).astype(np.float32)
    s_feather[b_verts] = 0.0

    # Convert ov_wfull -> top-4 joints_u8 & weights_f32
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

    return pos_arr, uv_arr, tris_arr, s_feather, ov_j, ov_w


ov_pos, ov_uv, ov_tris, ov_s, ov_j55, ov_w55 = midpoint_subdivide_with_bary(patch_tris_orig, parent_tri_ids)
# Add +0.15 mm micro-bias along surface normal to eliminate Z-fighting when snapped over hm08
ov_norms = compute_smooth_normals(ov_pos, ov_tris)
ov_pos_biased = (ov_pos + 0.00015 * ov_norms).astype(np.float32)
print(f"Built snap-on intimate overlay patch: {len(ov_pos_biased)} verts, {len(ov_tris)} tris, interior active={int((ov_s > 0.05).sum())}")

# Parameterize local anteroposterior axis v_ap in [0, 1] (0 = anterior hood apex, 1 = posterior lower cleft)
z_max_ov, z_min_ov = float(ov_pos[:, 2].max()), float(ov_pos[:, 2].min())
v_ap = np.clip((z_max_ov - ov_pos[:, 2]) / max(1e-5, (z_max_ov - z_min_ov)), 0.0, 1.0)
ox = ov_pos[:, 0]
aox = np.abs(ox)
sox = np.tanh(ox / 0.004)

OVERLAY_24_META = [
    ("D1", "D1_Neat_Athletic_TOP1"),
    ("D2", "D2_Soft_Petal"),
    ("D3", "D3_High_Asymmetric_TOP2"),
    ("D4", "D4_Full_Butterfly"),
    ("D5", "D5_Tight_Minimal"),
    ("D6", "D6_Long_Frilled"),
    ("E1", "E1_Short_Athletic_TOP1"),
    ("E2", "E2_Medium_Smooth"),
    ("E3", "E3_Long_Soft"),
    ("E4", "E4_High_Cleft_TOP2"),
    ("E5", "E5_Minimal_Flat"),
    ("E6", "E6_Firm_Raised"),
    ("F1", "F1_Tight_Clean_TOP1"),
    ("F2", "F2_Soft_Average"),
    ("F3", "F3_Deep_Cleft"),
    ("F4", "F4_Open_Soft"),
    ("F5", "F5_High_Firm_TOP2"),
    ("F6", "F6_Frilled_Deep"),
    ("M35_1", "M35_1_Hood_Short_Full_Cover_TOP1"),
    ("M35_2", "M35_2_Hood_Long_Overhang"),
    ("M35_3", "M35_3_Hood_Asymmetric"),
    ("M35_4", "M35_4_Hood_Minimal"),
    ("M35_5", "M35_5_Hood_Frilled"),
    ("M35_6", "M35_6_Hood_High_Set_TOP2"),
]

ov_deltas: dict[str, np.ndarray] = {}

# Region D (v_ap in [0.06, 0.52], bilateral crests at |x| ~ 0.007 m + midline sulcus)
D_SPECS = [
    ("D1", 0.0035, 0.0020, 0.00, 0.0),
    ("D2", 0.0075, 0.0055, 0.00, 0.0),
    ("D3", 0.0115, 0.0085, 0.35, 0.0),
    ("D4", 0.0160, 0.0125, 0.05, 0.0),
    ("D5", 0.0018, -0.0015, 0.00, 0.0),
    ("D6", 0.0190, 0.0150, 0.12, 0.0018),
]
g_d_v = wendland_c2(np.abs(v_ap - 0.28) / 0.24)
crest_x = np.exp(-0.5 * ((aox - 0.0075) / 0.0045) ** 2)
sulcus_x = np.exp(-0.5 * (ox / 0.0032) ** 2)
for did, d_len, d_proj, asym_a, frill_a in D_SPECS:
    asym_mult = 1.0 + 0.5 * asym_a * sox
    dd = np.zeros_like(ov_pos)
    outward = (d_proj * crest_x * asym_mult - 0.0025 * sulcus_x) * g_d_v * ov_s
    dd += outward[:, None] * ov_norms
    dd[:, 1] -= (0.45 * d_len * crest_x * asym_mult * g_d_v * ov_s)
    if frill_a > 0:
        dd[:, 0] += frill_a * np.sin(5.0 * np.pi * np.clip((v_ap - 0.10) / 0.36, 0.0, 1.0)) * crest_x * g_d_v * ov_s
    ov_deltas[did] = dd

# Region E (Perineum: v_ap in [0.46, 0.72])
E_SPECS = [
    ("E1", -0.0040, -0.0018),
    ("E2", 0.0010, -0.0006),
    ("E3", 0.0065, -0.0003),
    ("E4", -0.0015, -0.0035),
    ("E5", -0.0055, -0.0002),
    ("E6", 0.0040, 0.0016),
]
g_e = wendland_c2(np.abs(v_ap - 0.58) / 0.15) * wendland_c2(aox / 0.022) * ov_s
for eid, dp_ap, dz_f in E_SPECS:
    dd = np.zeros_like(ov_pos)
    dd[:, 2] -= dp_ap * g_e
    dd += (dz_f * np.exp(-0.5 * (ox / 0.006) ** 2) * g_e)[:, None] * ov_norms
    ov_deltas[eid] = dd

# Region F (Anal verge + lower gluteal cleft: v_ap in [0.68, 0.98])
F_SPECS = [
    ("F1", -0.0010, -0.0030, 8, 0.0004),
    ("F2", 0.0022, 0.0030, 10, 0.0009),
    ("F3", 0.0010, 0.0110, 12, 0.0014),
    ("F4", 0.0048, 0.0005, 9, 0.0008),
    ("F5", -0.0018, 0.0050, 10, 0.0006),
    ("F6", 0.0035, 0.0095, 14, 0.0018),
]
z_verge = z_max_ov - 0.78 * (z_max_ov - z_min_ov)
r_verge = np.sqrt(ox ** 2 + (ov_pos[:, 2] - z_verge) ** 2)
theta_v = np.arctan2(ox, ov_pos[:, 2] - z_verge)
g_f_cleft = wendland_c2(np.abs(v_ap - 0.82) / 0.18) * np.exp(-0.5 * (ox / 0.010) ** 2) * ov_s
for fid, dr_ap, dc_depth, n_fold, a_fold in F_SPECS:
    dd = np.zeros_like(ov_pos)
    ring = np.exp(-0.5 * ((r_verge - (0.009 + dr_ap)) / 0.005) ** 2) * ov_s
    folds = a_fold * np.cos(n_fold * theta_v) * ring
    dd += ((-dc_depth * g_f_cleft + folds))[:, None] * ov_norms
    ov_deltas[fid] = dd

# M35 Clitoral Hood Shape (v_ap in [0.02, 0.22])
M35_SPECS = [
    ("M35_1", -0.0025, 0.0012, 0.0000, 0.0, 0.0),
    ("M35_2", 0.0060, 0.0025, -0.0020, 0.0, 0.0),
    ("M35_3", 0.0020, 0.0016, 0.0000, 0.30, 0.0),
    ("M35_4", -0.0050, -0.0014, 0.0015, 0.0, 0.0),
    ("M35_5", 0.0028, 0.0020, 0.0000, 0.0, 0.0011),
    ("M35_6", -0.0018, 0.0014, 0.0052, 0.0, 0.0),
]
g_hood = wendland_c2(np.abs(v_ap - 0.11) / 0.11) * wendland_c2(aox / 0.016) * ov_s
for m35id, dz_tip, dn_proj, dy_lift, asym_h, frill_h in M35_SPECS:
    am = 1.0 + 0.5 * asym_h * sox
    dd = np.zeros_like(ov_pos)
    dd += (dn_proj * am * g_hood)[:, None] * ov_norms
    dd[:, 1] += dy_lift * g_hood
    dd[:, 2] += dz_tip * am * g_hood
    if frill_h > 0:
        dd[:, 0] += frill_h * np.sin(4.0 * np.pi * (ox / 0.016)) * g_hood
    ov_deltas[m35id] = dd

for oid, _oname in OVERLAY_24_META:
    assert np.sum(np.linalg.norm(ov_deltas[oid], axis=1) > 5e-5) > 0, f"Overlay morph {oid} empty!"

glb_ov_info = write_skinned_sparse_glb(
    OUT / "hm08_intimate_overlay_def_m35.glb",
    "MPFB2_hm08_Intimate_Overlay_DEF_M35",
    ov_pos_biased, ov_norms, ov_uv, ov_tris,
    rig55_list, ov_j55, ov_w55, OVERLAY_24_META, ov_deltas, include_vrm_ext=False,
)
(ASSETS / "hm08_intimate_overlay_def_m35.glb").write_bytes((OUT / "hm08_intimate_overlay_def_m35.glb").read_bytes())


print("=== STEP 6: Write hm08_piercing_tattoo_landmarks.json (13 Sockets + 5 Tattoo Zones) ===")
# Resolve exact 3D body/overlay anchor vertices for navel, mons peak, NAC L/R, hood apex, fourchette, perineum
navel_cands = np.where((abx < 0.008) & (by > 1.00) & (by < 1.10) & (bz > 0.08))[0]
navel_vi = int(navel_cands[np.argmin(bz[navel_cands])]) if len(navel_cands) else 0
mons_cands = np.where((abx < 0.008) & (by > 0.84) & (by < 0.89) & (bz > 0.08))[0]
mons_vi = int(mons_cands[np.argmax(bz[mons_cands])]) if len(mons_cands) else 0
nac_l_vi = int(l_chest_idx[np.argmax(bz[l_chest_idx])]) if len(l_chest_idx) else 0
r_chest_idx = np.where(chest_mask & (bx < 0))[0]
nac_r_vi = int(r_chest_idx[np.argmax(bz[r_chest_idx])]) if len(r_chest_idx) else 0

landmarks_json = {
    "schema": "hm08_piercing_tattoo_landmarks/v1",
    "date": "2026-12-24",
    "units": {"positions": "meters", "offsets_and_gauges": "millimeters"},
    "mesh_refs": {
        "body_hm08": "mpfb2_hm08_36morph_55bone_vrm.glb",
        "intimate_overlay": "hm08_intimate_overlay_def_m35.glb",
    },
    "orange_bride_bunny_top2_locks": {
        "Region_D": ["D1", "D3"],
        "Region_E": ["E1", "E4"],
        "Region_F": ["F1", "F5"],
        "M35_Hood": ["M35_1", "M35_6"],
        "M36_Glute_Cleft": ["medium", "high_cleft"],
        "M37_IMF_Sharpness": ["defined", "high_set"],
    },
    "piercing_sockets": [
        {"id": "VCH", "tier": "standard", "surface_target": "intimate_overlay", "v_ap": 0.09, "x_m": 0.0, "offset_range_mm": [8, 12], "normal_offset_mm": 0.4, "orientation": "sagittal_vertical", "jewelry": "curved_barbell", "gauge_awg": [14, 16], "gauge_mm": [1.628, 1.291], "prerequisite": "hood_depth_mm >= 8.0", "clothed_mode": "hide"},
        {"id": "Christina", "tier": "standard", "surface_target": "body_hm08", "anchor_vertex": mons_vi, "anchor_rest_m": [round(float(x), 4) for x in base_pos[mons_vi]], "normal_offset_mm": 0.6, "orientation": "sagittal_vertical", "jewelry": "surface_bar", "gauge_awg": [12, 14], "gauge_mm": [2.053, 1.628], "prerequisite": "m17_cleft_defined", "clothed_mode": "tent"},
        {"id": "Navel", "tier": "standard", "surface_target": "body_hm08", "anchor_vertex": navel_vi, "anchor_rest_m": [round(float(x), 4) for x in base_pos[navel_vi]], "offset_range_mm": [10, 12], "normal_offset_mm": 0.5, "orientation": "vertical_anterior", "jewelry": "curved_barbell", "gauge_awg": [14], "gauge_mm": [1.628], "prerequisite": "always_valid", "clothed_mode": "tent"},
        {"id": "Nipple_HV", "tier": "standard", "surface_target": "body_hm08", "anchor_vertices_lr": [nac_l_vi, nac_r_vi], "anchor_rest_l_m": [round(float(x), 4) for x in base_pos[nac_l_vi]], "normal_offset_mm": 0.2, "orientation": "horizontal_or_vertical", "jewelry": "straight_barbell", "gauge_awg": [14], "gauge_mm": [1.628], "prerequisite": "always_valid", "clothed_mode": "tent"},
        {"id": "Triangle", "tier": "erotic", "surface_target": "intimate_overlay", "v_ap": 0.14, "x_m": 0.0, "normal_offset_mm": 0.3, "orientation": "transverse_horizontal", "jewelry": "captive_bead_ring", "gauge_awg": [12, 14], "gauge_mm": [2.053, 1.628], "prerequisite": "pinch_clearance_mm >= 10.0", "clothed_mode": "hide"},
        {"id": "HCH", "tier": "erotic", "surface_target": "intimate_overlay", "v_ap": 0.10, "x_m": 0.0, "normal_offset_mm": 0.4, "orientation": "transverse_horizontal", "jewelry": "captive_bead_ring", "gauge_awg": [14, 16], "gauge_mm": [1.628, 1.291], "prerequisite": "exposed_glans", "clothed_mode": "hide"},
        {"id": "Fourchette", "tier": "erotic", "surface_target": "intimate_overlay", "v_ap": 0.50, "x_m": 0.0, "normal_offset_mm": 0.3, "orientation": "sagittal_vertical", "jewelry": "curved_barbell", "gauge_awg": [14, 16], "gauge_mm": [1.628, 1.291], "prerequisite": "defined_fourchette_ridge", "clothed_mode": "hide"},
        {"id": "Inner_Labia_Ladder", "tier": "erotic", "surface_target": "intimate_overlay", "v_ap_range": [0.18, 0.44], "x_crest_m": 0.0075, "spacing_mm": [6, 8], "normal_offset_mm": 0.2, "orientation": "rim_normal", "jewelry": "ring_series", "gauge_awg": [16], "gauge_mm": [1.291], "prerequisite": "minora_width_mm >= 10.0", "clothed_mode": "hide"},
        {"id": "Princess_Diana", "tier": "erotic", "surface_target": "intimate_overlay", "v_ap": 0.09, "x_bilateral_m": 0.005, "normal_offset_mm": 0.4, "orientation": "paired_offset_vertical", "jewelry": "paired_curved_barbell", "gauge_awg": [14, 16], "gauge_mm": [1.628, 1.291], "prerequisite": "hood_width_mm >= 12.0", "clothed_mode": "hide"},
        {"id": "Clitoral_Glans", "tier": "extreme", "surface_target": "intimate_overlay", "v_ap": 0.12, "x_m": 0.0, "normal_offset_mm": 0.15, "orientation": "sagittal_or_horizontal", "jewelry": "micro_barbell", "gauge_awg": [16], "gauge_mm": [1.291], "prerequisite": "explicit_extreme_opt_in", "clothed_mode": "hide"},
        {"id": "Princess_Albertina", "tier": "extreme", "surface_target": "intimate_overlay", "v_ap": 0.24, "x_m": 0.0, "normal_offset_mm": 0.2, "orientation": "sagittal_vertical", "jewelry": "captive_bead_ring", "gauge_awg": [14, 16], "gauge_mm": [1.628, 1.291], "prerequisite": "explicit_extreme_opt_in", "clothed_mode": "hide"},
        {"id": "Guiche", "tier": "extreme", "surface_target": "intimate_overlay", "v_ap": 0.60, "x_m": 0.0, "normal_offset_mm": 0.4, "orientation": "sagittal_vertical", "jewelry": "curved_barbell", "gauge_awg": [12, 14], "gauge_mm": [2.053, 1.628], "prerequisite": "explicit_extreme_opt_in && perineum_mm >= 22", "clothed_mode": "hide"},
        {"id": "Outer_Labia_Ladder", "tier": "extreme", "surface_target": "body_hm08", "y_range_m": [0.805, 0.855], "x_bilateral_m": 0.022, "spacing_mm": [10, 14], "normal_offset_mm": 0.5, "orientation": "crest_normal", "jewelry": "heavy_ring_series", "gauge_awg": [12, 14], "gauge_mm": [2.053, 1.628], "prerequisite": "explicit_extreme_opt_in", "clothed_mode": "hide"},
    ],
    "tattoo_overlay_zones": [
        {"id": "Core_Mark", "region_ref": "M14_M17_Lower_Midline", "center_rest_m": [0.0, 0.915, 0.105], "radius_mm": 24.0, "projection": "uv_decal_anterior", "accent_hex": "#990012"},
        {"id": "Genital_Micro", "region_ref": "M17_Mons_and_Perineal", "center_rest_m": [0.0, 0.868, 0.102], "radius_mm": 14.0, "projection": "uv_decal_anterior"},
        {"id": "Nipple_Areola_Radial_5_15mm", "region_ref": "M11_NAC_Bilateral", "annulus_mm": [5.0, 15.0], "anchor_vertices_lr": [nac_l_vi, nac_r_vi], "projection": "tangent_polar_decal"},
        {"id": "Lower_Abdomen_Iliac_SCurve", "region_ref": "M15_M16_Region_B", "y_band_m": [0.855, 0.985], "x_band_m": [0.055, 0.135], "projection": "uv_scurve_ribbon"},
        {"id": "Gluteal_Quadrant", "region_ref": "M19_M36_Gluteal", "y_band_m": [0.785, 0.935], "x_band_m": [0.025, 0.145], "projection": "uv_decal_posterior"},
    ],
}
lm_bytes = json.dumps(landmarks_json, indent=2).encode("utf-8")
(OUT / "hm08_piercing_tattoo_landmarks.json").write_bytes(lm_bytes)
(ASSETS / "hm08_piercing_tattoo_landmarks.json").write_bytes(lm_bytes)
print(f"Wrote hm08_piercing_tattoo_landmarks.json: {len(lm_bytes):,} B")


print("=== STEP 7: Compile Full 20-Human-Profile 36-Morph Coven Preset JSON & Markdown Redline Book ===")
# All 20 human female rows from Bay 23 coven_individual_d1_d8_registry (including 12A/12B split + 14A Angela FROZEN override!)
PROFILES_20_RAW = [
    ("IND-01-BUNNY", "01", "01 Bunny (Chasity, CinC)", "LOCKED_DRAFT3", "6'1\"", 73.0, 53.2, "#F6E2D8", "satin", 0.42, 0.22, ["STANDARD_3WAY_Q1_6", "bunny_non_bulking_guard"], "SOVEREIGN_NON_BULKING_SLENDER_YIELD [-10%, 0%]", [0.05, 0.90, 0.35, 0.22], "A4/B4/I-20 (62.0mm/664cc)",
     [0.92,0.68,0.82,0.85,0.69,0.76,0.79,0.48,0.72,0.72,0.50,0.74,0.58,0.64,0.92,0.72,0.52,0.98,0.76,0.64,0.68,0.72,0.82,0.70,0.62,0.66,0.68,0.70,0.66,0.64,0.82,0.74,0.50,0.68,0.82,0.84]),
    ("IND-02-OLIVIA", "02", "02 Olivia Mae Blackwell (O-11)", "LOCKED_DRAFT3", "5'10\"", 70.0, 53.0, "#CCA68F", "satin", 0.40, 0.26, ["CONTEXT_SWITCH_Q11A", "DEC_05_DUAL_CONTEXT", "anti_bodybuilder_hypertrophy_guard"], "CORE_TENSILE_AUTHORITY_NO_BODYBUILDER [0..+20%, mass<=10%]", [0.82, 0.92, 0.65, 0.36], "A1-A2/B1-B2 Clothed | B4 Unclothed | I-20 (64.0mm/690cc)",
     [0.88,0.66,0.80,0.82,0.66,0.78,0.76,0.52,0.74,0.64,0.50,0.70,0.60,0.64,0.74,0.68,0.50,0.90,0.72,0.68,0.64,0.68,0.78,0.66,0.66,0.70,0.72,0.68,0.66,0.68,0.74,0.68,0.45,0.64,0.74,0.76]),
    ("IND-03-VESPER", "03", "03 RADM Vesper Mae Blackwell (O-8)", "PROVISIONAL_FROM_BAY23_FOR_REDLINE", "5'8\"", 68.0, 52.0, "#E8D8D0", "satin", 0.41, 0.24, ["VESPER_O8_NO_COVERALLS"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.60, 0.88, 0.52, 0.32], "A1/B1/I-20 (62.0mm/650cc)",
     [0.78,0.62,0.82,0.84,0.68,0.74,0.74,0.50,0.70,0.66,0.50,0.68,0.60,0.62,0.68,0.66,0.50,0.84,0.68,0.64,0.62,0.66,0.74,0.62,0.60,0.64,0.66,0.64,0.62,0.64,0.70,0.66,0.40,0.60,0.68,0.72]),
    ("IND-04-VALERIE", "04", "04 Valerie Phelps, Esq.", "LOCKED_DRAFT3", "5'9\"", 69.0, 52.4, "#E5C7B5", "satin", 0.45, 0.18, ["STANDARD_3WAY_Q1_6_SAVILE_PORCELAIN"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.42, 0.88, 0.44, 0.30], "A4/B2/I-20 (61.5mm/650cc)",
     [0.80,0.60,0.82,0.82,0.66,0.68,0.72,0.48,0.70,0.68,0.50,0.70,0.56,0.62,0.68,0.68,0.50,0.86,0.69,0.58,0.62,0.66,0.76,0.64,0.58,0.62,0.62,0.64,0.60,0.60,0.72,0.68,0.45,0.62,0.68,0.72]),
    ("IND-05-SHAUNA", "05", "05 Shauna (V7 Scout)", "PROVISIONAL_FROM_BAY23_FOR_REDLINE", "5'8\"", 68.0, 52.5, "#F3D2BE", "satin", 0.43, 0.20, ["Y2K_3BAND_LOB"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.72, 0.86, 0.58, 0.28], "A1/B1/I-20 (60.5mm/610cc)",
     [0.80,0.62,0.76,0.76,0.62,0.74,0.74,0.48,0.66,0.66,0.50,0.66,0.58,0.64,0.66,0.66,0.48,0.82,0.70,0.64,0.60,0.64,0.72,0.60,0.60,0.66,0.68,0.66,0.64,0.66,0.72,0.66,0.35,0.60,0.70,0.70]),
    ("IND-06-PENELOPE", "06", "06 Penelope (61-LEGS)", "PROVISIONAL_FROM_BAY23_FOR_REDLINE", "5'11\"", 71.0, 53.2, "#DDA88E", "satin", 0.41, 0.24, ["MACROSKELIC_61_LEGS"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.76, 0.94, 0.62, 0.34], "A4/B1/I-20 (62.5mm/660cc)",
     [0.94,0.64,0.78,0.78,0.64,0.76,0.76,0.50,0.70,0.68,0.50,0.70,0.60,0.66,0.72,0.70,0.50,0.88,0.74,0.64,0.64,0.68,0.78,0.66,0.64,0.70,0.72,0.70,0.68,0.68,0.80,0.72,0.50,0.66,0.74,0.74]),
    ("IND-07-RACHEL", "07", "07 Rachel [Rhea Kane]", "LOCKED_DRAFT3", "5'11\"", 71.0, 52.1, "#C99A7E", "matte", 0.90, 0.00, ["RACHEL_MATTE_ZERO_GLOSS"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.78, 0.86, 0.68, 0.46], "A1/B1/I-20 (63.0mm/720cc)",
     [0.76,0.56,0.74,0.76,0.62,0.80,0.72,0.56,0.73,0.60,0.50,0.78,0.64,0.65,0.60,0.66,0.52,0.86,0.66,0.72,0.60,0.68,0.70,0.56,0.68,0.70,0.74,0.66,0.66,0.70,0.66,0.62,0.20,0.58,0.64,0.68]),
    ("IND-08-CRYSTAL", "08", "08 Crystal [Elara Voss]", "LOCKED_DRAFT3", "5'9\"", 69.0, 52.8, "#3B2219", "dewy", 0.39, 0.32, ["MONK_9_10_SPECULAR_SHEEN", "RAINBOW_MOHAWK_LOCK"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.62, 0.90, 0.58, 0.36], "A1-A4/B3-B1/I-20 (62.0mm/665cc)",
     [0.84,0.68,0.80,0.80,0.66,0.76,0.76,0.50,0.72,0.72,0.50,0.70,0.58,0.62,0.74,0.68,0.50,0.88,0.76,0.64,0.64,0.68,0.76,0.66,0.66,0.68,0.70,0.68,0.66,0.68,0.74,0.68,0.45,0.64,0.78,0.76]),
    ("IND-09-EVE", "09", "09 Eve [Lira Kane]", "LOCKED_DRAFT3", "5'6\"", 66.0, 51.2, "#DFB99F", "satin", 0.46, 0.16, ["RIOT_GRRRL_BLEACHED_SPIKES"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.64, 0.82, 0.56, 0.28], "A1/B1/I-20 (61.5mm/620cc)",
     [0.66,0.64,0.78,0.78,0.64,0.70,0.74,0.46,0.68,0.71,0.50,0.68,0.60,0.65,0.70,0.70,0.48,0.84,0.73,0.62,0.60,0.64,0.70,0.58,0.60,0.64,0.66,0.64,0.62,0.64,0.68,0.64,0.30,0.60,0.72,0.74]),
    ("IND-10-GABRIELLA", "10", "10 Gabriella [Zara Sol]", "LOCKED_DRAFT3", "5'7.5\"", 67.5, 52.1, "#C68E68", "dewy", 0.43, 0.28, ["SUN_HONEY_BRONZE_NIKKEI"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.68, 0.88, 0.56, 0.38], "A1-A2/B1/I-20 (62.0mm/670cc)",
     [0.76,0.66,0.78,0.78,0.64,0.76,0.74,0.52,0.72,0.67,0.50,0.70,0.58,0.63,0.72,0.66,0.52,0.90,0.75,0.64,0.62,0.66,0.74,0.64,0.68,0.68,0.70,0.66,0.64,0.66,0.72,0.66,0.40,0.62,0.76,0.74]),
    ("IND-11-JANE", "11", "11 Jane [Selene Drake]", "LOCKED_DRAFT3", "5'9\"", 69.0, 52.5, "#CFA182", "satin", 0.42, 0.22, ["TRANS_FEMININE_CLAVICLE_LIMB_LOCK"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.56, 0.88, 0.48, 0.34], "A4/B1/I-20 (61.5mm/650cc)",
     [0.82,0.60,0.80,0.80,0.66,0.72,0.74,0.48,0.70,0.66,0.50,0.68,0.58,0.63,0.66,0.68,0.50,0.84,0.69,0.62,0.62,0.66,0.78,0.66,0.60,0.64,0.66,0.66,0.62,0.64,0.74,0.68,0.45,0.64,0.68,0.72]),
    ("IND-12A-MISS-ROOT-DAY", "12A", "12A Miss Root (Sable Vale — Day)", "LOCKED_DRAFT3", "5'11\"", 71.0, 53.3, "#B88463", "satin", 0.44, 0.25, ["DUAL_12A_VELVET_MATRON", "UNMERGED_FROM_12B"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.08, 0.90, 0.30, 0.18], "A4/B3-B4/I-20 (61.0mm/620cc)",
     [0.92,0.68,0.82,0.84,0.70,0.68,0.78,0.44,0.68,0.69,0.50,0.74,0.54,0.62,0.76,0.76,0.48,0.78,0.74,0.56,0.66,0.70,0.84,0.72,0.54,0.60,0.60,0.68,0.64,0.58,0.82,0.76,0.50,0.68,0.72,0.74]),
    ("IND-12B-LA-SIREN-NIGHT", "12B", "12B La Siren (Night Sovereign)", "LOCKED_DRAFT3", "5'11\"", 71.0, 53.3, "#2A1B17", "dewy", 0.38, 0.34, ["DUAL_12B_BIOLUMINESCENT_CYAN_SPINE", "UNMERGED_FROM_12A"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.08, 0.90, 0.30, 0.18], "A4/B3-B4/I-20 (61.0mm/620cc)",
     [0.92,0.68,0.82,0.84,0.70,0.68,0.78,0.44,0.68,0.69,0.50,0.74,0.54,0.62,0.76,0.76,0.48,0.78,0.74,0.56,0.66,0.70,0.84,0.72,0.54,0.60,0.60,0.68,0.64,0.58,0.82,0.76,0.50,0.68,0.72,0.74]),
    ("IND-13-OLETTE", "13", "13 CDR Olette (COMSUBFOR)", "PROVISIONAL_FROM_BAY23_FOR_REDLINE", "5'9\"", 69.0, 52.2, "#8D5534", "satin", 0.41, 0.24, ["BLACK_WOMAN_LOCK", "COMSUBFOR_SHARKS"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.78, 0.90, 0.66, 0.38], "A1/B1/I-20 (62.5mm/675cc)",
     [0.82,0.64,0.78,0.78,0.64,0.80,0.76,0.52,0.72,0.68,0.50,0.70,0.62,0.66,0.68,0.68,0.50,0.86,0.72,0.70,0.62,0.66,0.74,0.62,0.66,0.70,0.72,0.68,0.66,0.68,0.72,0.66,0.38,0.62,0.72,0.74]),
    ("IND-14A-ANGELA-FROZEN", "14A", "14A Angela Punkar Nighouse [FROZEN]", "LOCKED_FROZEN_OVERRIDE", "5'4\"", 64.0, 49.5, "#CFA58E", "satin", 0.42, 0.20, ["FROZEN_BASELINE_LOCK", "V2_1_5FT4_LOW_COG_BABY_LOB", "anti_bodybuilder_hypertrophy_guard"], "FROZEN_READONLY_BASELINE (0% drift; Bunny Official Override)", [0.45, 0.80, 0.38, 0.48], "A3/B3/I-10 Full-C (50.0mm/430cc — Frozen Across V1..V4)",
     [0.52,0.54,0.48,0.50,0.42,0.52,0.50,0.58,0.54,0.56,0.50,0.52,0.44,0.46,0.50,0.54,0.50,0.68,0.62,0.48,0.50,0.52,0.54,0.48,0.62,0.54,0.54,0.52,0.50,0.56,0.54,0.54,0.25,0.52,0.56,0.58]),
    ("IND-14B-RUSLA", "14B", "14B Rusla (E-7 First Mate)", "PROVISIONAL_FROM_BAY23_FOR_REDLINE", "5'10\"", 70.0, 52.5, "#E6C2AD", "satin", 0.43, 0.20, ["NORDIC_AUBURN_CROWN_BRAID"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.74, 0.88, 0.64, 0.40], "A1/B1/I-20 (62.5mm/680cc)",
     [0.84,0.62,0.76,0.78,0.64,0.78,0.74,0.54,0.72,0.66,0.50,0.72,0.62,0.64,0.64,0.66,0.50,0.86,0.70,0.68,0.62,0.66,0.74,0.62,0.66,0.68,0.70,0.66,0.64,0.68,0.70,0.64,0.35,0.62,0.70,0.72]),
    ("IND-15A-OCTAVIA", "15A", "15A Octavia (Aegean Sentry)", "PROVISIONAL_FROM_BAY23_FOR_REDLINE", "5'9\"", 69.0, 52.2, "#C89D7C", "matte", 0.88, 0.00, ["RACHEL_MATTE_ZERO_GLOSS", "UNCOLLAPSED_SCOUT"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.66, 0.88, 0.56, 0.36], "A1/B1/I-20 (61.5mm/650cc)",
     [0.82,0.62,0.76,0.76,0.62,0.74,0.72,0.50,0.68,0.66,0.50,0.68,0.60,0.62,0.66,0.66,0.50,0.84,0.68,0.64,0.60,0.64,0.74,0.60,0.62,0.66,0.68,0.64,0.62,0.66,0.70,0.64,0.32,0.60,0.68,0.70]),
    ("IND-15B-ORCHID", "15B", "15B Orchid (Signal CLI Prodigy)", "PROVISIONAL_FROM_BAY23_FOR_REDLINE", "5'5\"", 65.0, 50.8, "#F1D3C2", "satin", 0.42, 0.22, ["UNCOLLAPSED_SCOUT"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.50, 0.84, 0.42, 0.28], "A1/B2/I-20 (58.0mm/560cc)",
     [0.64,0.58,0.70,0.72,0.58,0.64,0.68,0.46,0.62,0.66,0.50,0.64,0.54,0.60,0.66,0.62,0.48,0.78,0.66,0.56,0.58,0.62,0.70,0.58,0.56,0.60,0.62,0.60,0.58,0.60,0.68,0.64,0.35,0.58,0.66,0.68]),
    ("IND-16A-OPHELIA", "16A", "16A Ophelia (Aerial Recon)", "PROVISIONAL_FROM_BAY23_FOR_REDLINE", "5'11\"", 71.0, 53.1, "#4A2E20", "dewy", 0.39, 0.30, ["MONK_8_9_LOCK", "UNCOLLAPSED_SCOUT"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.58, 0.94, 0.50, 0.32], "A4/B2/I-20 (62.0mm/655cc)",
     [0.92,0.66,0.82,0.82,0.68,0.72,0.76,0.46,0.70,0.68,0.50,0.72,0.58,0.64,0.72,0.70,0.50,0.86,0.72,0.60,0.64,0.68,0.80,0.68,0.60,0.66,0.66,0.68,0.64,0.64,0.78,0.72,0.48,0.66,0.74,0.74]),
    ("IND-16B-VIXEN", "16B", "16B Vixen (Recon Instigator)", "PROVISIONAL_FROM_BAY23_FOR_REDLINE", "5'8\"", 68.0, 52.0, "#F2C9B4", "satin", 0.43, 0.22, ["UNCOLLAPSED_SCOUT"], "COVEN_RELATIONAL_BUNNY_RESPONSIVE [0..+20%]", [0.70, 0.86, 0.56, 0.30], "A1/B1/I-20 (61.0mm/625cc)",
     [0.78,0.62,0.76,0.76,0.62,0.72,0.72,0.48,0.68,0.66,0.50,0.68,0.58,0.64,0.68,0.66,0.48,0.84,0.70,0.62,0.60,0.64,0.72,0.60,0.60,0.66,0.68,0.66,0.62,0.66,0.72,0.66,0.38,0.60,0.70,0.72]),
]

M_IDS = [m[0] for m in MORPH_36_META]

profiles_out = []
for (pid, scode, dname, pstat, ft_in, h_in, leg_pct, shex, fin, rough, ccoat, sflags, rbulk, l0, abc_summary, v1_vec) in PROFILES_20_RAW:
    is_frozen = (pid == "IND-14A-ANGELA-FROZEN")
    is_olivia = (pid == "IND-02-OLIVIA")
    h_cm = round(h_in * 2.54, 2)
    h_m = round(h_cm / 100.0, 4)

    def make_variant(mult_bust: float, mult_waist: float, mult_sculpt: float) -> dict[str, float]:
        if is_frozen:
            return {mid: round(val, 3) for mid, val in zip(M_IDS, v1_vec)}
        out_v = {}
        for mid, val in zip(M_IDS, v1_vec):
            if mid in ("M09", "M10", "M37"):
                nv = val * mult_bust
            elif mid in ("M12", "M15", "M18", "M19", "M36"):
                nv = val * mult_waist
            elif mid == "M17":
                nv = val
            else:
                nv = val * mult_sculpt
            out_v[mid] = round(min(1.0, max(0.0, nv)), 3)
        return out_v

    variants = {
        "V1_Athletic_Continuous": make_variant(1.00, 1.00, 1.00),
        "V2_Soft_Foldable": make_variant(0.82, 0.94, 0.90),
        "V3_Extreme_Hyper": make_variant(1.18, 1.12, 1.10),
        "V4_Grounded_Everyday": make_variant(0.82, 0.86, 0.82),
    }
    p_entry = {
        "profile_id": pid,
        "slot_code": scode,
        "display_name": dname,
        "provenance_status": pstat,
        "frozen_baseline_lock": is_frozen,
        "dual_context_dec05": is_olivia,
        "stature_ft_in": ft_in,
        "stature_inches": h_in,
        "stature_cm": h_cm,
        "stature_m": h_m,
        "leg_ratio_pct": leg_pct,
        "skin_hex": shex,
        "finish": fin,
        "roughness": rough,
        "clearcoat": ccoat,
        "shader_flags": sflags,
        "relational_bulk_rule": rbulk,
        "layer0_clinical_baseline": {
            "mpfb2_phenotype_blend": l0[0],
            "ideal_proportions": l0[1],
            "muscle": l0[2],
            "weight": l0[3],
        },
        "region_abc_anchor": abc_summary,
        "variants_36morph": variants,
    }
    if is_olivia:
        p_entry["dec05_unclothed_b4_override"] = {"M15": 0.90, "M12": 0.76, "M16": 0.76, "M36": 0.80}
    profiles_out.append(p_entry)

presets_master = {
    "schema": "hyper_barbies.coven_20_human_profiles_36morph/v1",
    "date": "2026-12-24",
    "dec_locks": {f"DEC-0{i}": "A" for i in range(1, 9)},
    "architecture_split": {
        "base_body_morph_count": 36,
        "base_body_morph_ids": M_IDS,
        "promoted_to_base_body": ["M36_Gluteal_Cleft_Angle_Depth", "M37_Inframammary_Fold_Sharpness"],
        "optional_snap_on_intimate_overlay": "hm08_intimate_overlay_def_m35.glb (D1..D6, E1..E6, F1..F6, M35_1..M35_6)",
        "piercing_and_tattoo_landmarks": "hm08_piercing_tattoo_landmarks.json",
    },
    "official_bunny_override": {
        "target": "IND-14A-ANGELA-FROZEN",
        "rule": "Angela is FROZEN (read-only canonical 5'4\" v2.1 baseline, zero upstream mutations to REF_1455.jpg), NOT retired or excluded. Included in full 36-region preset pack with frozen_baseline_lock=true.",
    },
    "human_profile_count": len(profiles_out),
    "profiles": profiles_out,
    "non_human_bay23_exclusions": [
        {"individual_id": "IND-17A-ROOK-M14B-ANTHRO", "display_name": "17A Rook (M14B 6'5\" Bipedal Lupine Construct)", "reason": "Non-human lupine construct (#4B5563 wolf fur, zero human face/skin); uses dedicated M14B lupine rig rather than human female hm08."},
        {"individual_id": "IND-17B-ROOK-M14-K9", "display_name": "17B Rook (M14 Quadruped K9 Guard Wolf Mode)", "reason": "Quadruped K9 wolf form (34\" withers); non-humanoid skeleton."},
    ],
    "redline_flags_for_bunny_and_olivia": [
        "12B La Siren skin hex: Bay 23 registry lists #2A1B17 Reflective Monk-10 Deep Ebony (used here), while Draft 3 drop-in listed #3D2318 — confirm preferred hex.",
        "12A Miss Root stature: Draft 3 stature datum locked 5'11\" (180.34 cm, used here), while Bay 23 column listed 5'10.5\" — confirm 5'11\" lock.",
        "14A Angela frozen rig choice: Locked here to canonical v2.1 5'4\" (162.56 cm) Low-CoG Rig A; Bay 25 also notes an alternate 5'6\" Balanced Rig B if a secondary toggle is ever desired.",
        "9 Provisional Bay 23 Sisters (03 Vesper, 05 Shauna V7, 06 Penelope 61-LEGS, 13 Olette, 14B Rusla, 15A Octavia, 15B Orchid, 16A Ophelia, 16B Vixen): 36-region V1..V4 weights hydrated from Bay 23 stature/build locks — ready for Bunny & Olivia slider redlines.",
    ],
}

presets_json_bytes = json.dumps(presets_master, indent=2).encode("utf-8")
(OUT / "HYPER_BARBIES_COVEN_20_HUMAN_PROFILES_36MORPH_PRESETS_v1.json").write_bytes(presets_json_bytes)
(ASSETS / "coven_20_profiles_36morph_presets.json").write_bytes(presets_json_bytes)
print(f"Wrote HYPER_BARBIES_COVEN_20_HUMAN_PROFILES_36MORPH_PRESETS_v1.json: {len(presets_json_bytes):,} B ({len(profiles_out)} profiles)")

# Build Human-Readable Markdown Redline Book
md = [
    "# Hyper Barbies Wave 5 — Full 20-Sister Coven 36-Morphology Preset & Redline Book",
    "",
    "- **Date:** 2026-12-24",
    "- **Base Mesh Contract (`DEC-01..DEC-08 = All Option A`):** `mpfb2_hm08` (`13,524` verts, `36` sparse `POSITION` morphs `M01`–`M34` + `M36` + `M37`), exported in **both** `53-bone` (`mpfb2_hm08_36morph_53bone.glb`) and `55-bone` VRM (`mpfb2_hm08_36morph_55bone_vrm.glb`) with `hm08_joint_anchors.json` dynamic bone-pivot re-centering.",
    "- **Optional Snap-On Overlay:** `hm08_intimate_overlay_def_m35.glb` (`D1..D6`, `E1..E6`, `F1..F6`, `M35_1..M35_6`) + `hm08_piercing_tattoo_landmarks.json`.",
    "- **Official Bunny Override Applied:** **`14A Angela Punkar Nighouse`** is included as **`FROZEN`** (`frozen_baseline_lock: true` on her canonical `v2.1` `5'4\"` / `162.56 cm` full-C low-CoG baseline — selectable in 3D, `0` upstream mutations to `REF_1455.jpg`).",
    "",
    "## 1. Complete 20-Profile Human Roster Summary (Bay 23 Rows 01–16B)",
    "",
    "| Slot | Display Name | Status | Height | Leg % | Skin Hex | Finish | Region A/B/C Anchor |",
    "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |",
]
for p in profiles_out:
    md.append(
        f"| **{p['slot_code']}** | {p['display_name']} | `{p['provenance_status']}` | `{p['stature_ft_in']}` (`{p['stature_cm']} cm`) | `{p['leg_ratio_pct']}%` | `{p['skin_hex']}` | `{p['finish']}` | {p['region_abc_anchor']} |"
    )

md.extend([
    "",
    "*(Bay 23 Rows 21–22: `17A Rook M14B 6'5\" Bipedal Lupine Construct` and `17B Rook M14 Quadruped K9` are non-human `#4B5563` wolf-fur constructs and remain on their dedicated lupine rig rather than human `hm08`.)*",
    "",
    "## 2. Four Flagged Redline Checks for Bunny & Olivia",
    "",
])
for idx, flag in enumerate(presets_master["redline_flags_for_bunny_and_olivia"], 1):
    md.append(f"{idx}. {flag}")

md.extend([
    "",
    "## 3. V1 (`Athletic Continuous`) 36-Morphology Weights Across All 20 Human Profiles",
    "",
    "### Part A — Frame, Neck, Clavicle, Chest, Bust & Torso (`M01`–`M18`)",
    "",
    "| Slot | Name | M01 | M02 | M03 | M04 | M05 | M06 | M07 | M08 | M09 | M10 | M11 | M12 | M13 | M14 | M15 | M16 | M17 | M18 |",
    "| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |",
])
for p in profiles_out:
    v1 = p["variants_36morph"]["V1_Athletic_Continuous"]
    vals = " | ".join(f"{v1[f'M{i:02d}']:.2f}" for i in range(1, 19))
    md.append(f"| **{p['slot_code']}** | {p['display_name'].split(' (')[0].split(' [')[0]} | {vals} |")

md.extend([
    "",
    "### Part B — Glutes, Arms, Hands, Thighs, Knees, Calves, Feet & Promoted `M36`/`M37` (`M19`–`M34`, `M36`, `M37`)",
    "",
    "| Slot | Name | M19 | M20 | M21 | M22 | M23 | M24 | M25 | M26 | M27 | M28 | M29 | M30 | M31 | M32 | M33 | M34 | M36* | M37* |",
    "| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |",
])
part_b_ids = [f"M{i:02d}" for i in range(19, 35)] + ["M36", "M37"]
for p in profiles_out:
    v1 = p["variants_36morph"]["V1_Athletic_Continuous"]
    vals = " | ".join(f"{v1[k]:.2f}" for k in part_b_ids)
    md.append(f"| **{p['slot_code']}** | {p['display_name'].split(' (')[0].split(' [')[0]} | {vals} |")

md_bytes = ("\n".join(md) + "\n").encode("utf-8")
(OUT / "HYPER_BARBIES_COVEN_20_HUMAN_PROFILES_REDLINE_BOOK_2026-12-24.md").write_bytes(md_bytes)
print(f"Wrote HYPER_BARBIES_COVEN_20_HUMAN_PROFILES_REDLINE_BOOK_2026-12-24.md: {len(md_bytes):,} B")


print("=== STEP 8: Upgrade hm08_human_pack.js With All 36 M01..M37 Targets + 55-Bone Rig + Joint Anchors ===")
# Preserve all existing 46 targets in hm08_human_pack.js AND add M01..M34, M36, M37 + rig55 + jointAnchors!
hm_txt = (ASSETS / "hm08_human_pack.js").read_text(encoding="utf-8")
hm_prefix, hm_rest = hm_txt.split("window.HM08_PACK = ", 1)
hm_json_str, hm_decoder = hm_rest.split(";\nwindow.decodeHM08Pack", 1)
hm_obj = json.loads(hm_json_str)

# Note: hm08_human_pack.js base positions are raw un-morphed female-neutral-ready dm->m; let's quantize M01..M37 at delta_scale = hm_obj["delta_scale"] (0.0001 m = 0.1 mm)
dscale = float(hm_obj.get("delta_scale", 0.0001))
for mid, tname in MORPH_36_META:
    d_arr = morph36_deltas[mid]
    mags = np.linalg.norm(d_arr, axis=1)
    nz = np.sort(np.where(mags > 5e-5)[0].astype(np.uint16))
    q_d = np.clip(np.round(d_arr[nz] / dscale), -32767, 32767).astype(np.int16)
    hm_obj["targets"][mid] = {
        "count": int(len(nz)),
        "label": tname,
        "idx_b64": base64.b64encode(nz.tobytes()).decode("ascii"),
        "dxyz_b64": base64.b64encode(q_d.tobytes()).decode("ascii"),
    }

hm_obj["rig55"] = rig55_list
hm_obj["joint_anchors_53"] = anc53
hm_obj["joint_anchors_55"] = anc55
hm_obj["joint_anchors_163"] = anc163
hm_obj["morph36_meta"] = [{"id": mid, "name": tname, **morph_stats_36[mid]} for mid, tname in MORPH_36_META]

# Upgrade decoder to also pass through rig55, jointAnchors, and morph36Meta
upgraded_decoder = """window.decodeHM08Pack = function () {
  if (window._HM08_DECODED) return window._HM08_DECODED;
  const p = window.HM08_PACK;
  function b64ToBytes(b64) {
    const bin = atob(b64);
    const u8 = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
    return u8.buffer;
  }
  const targets = {};
  for (const [k, v] of Object.entries(p.targets)) {
    targets[k] = {
      count: v.count,
      label: v.label || k,
      sources: v.sources || [],
      idx: new Uint16Array(b64ToBytes(v.idx_b64)),
      dxyz: new Int16Array(b64ToBytes(v.dxyz_b64))
    };
  }
  window._HM08_DECODED = {
    vertexCount: p.vertex_count,
    bodyVertexCount: p.body_vertex_count,
    neutralStature: p.neutral_stature_m,
    scale: p.delta_scale,
    basePos: new Float32Array(b64ToBytes(p.positions_f32_b64)),
    bodyIdx: new Uint16Array(b64ToBytes(p.body_indices_u16_b64)),
    eyeIdx: new Uint16Array(b64ToBytes(p.eye_indices_u16_b64)),
    rig163: p.rig163,
    rig53: p.rig53,
    rig55: p.rig55 || p.rig53,
    jointAnchors53: p.joint_anchors_53 || [],
    jointAnchors55: p.joint_anchors_55 || [],
    jointAnchors163: p.joint_anchors_163 || [],
    morph36Meta: p.morph36_meta || [],
    targets
  };
  return window._HM08_DECODED;
};
"""
new_hm_js = hm_prefix + "window.HM08_PACK = " + json.dumps(hm_obj, separators=(",", ":")) + ";\n" + upgraded_decoder
(ASSETS / "hm08_human_pack.js").write_text(new_hm_js, encoding="utf-8")
print(f"Upgraded assets/hm08_human_pack.js: {len(new_hm_js):,} B (total targets={len(hm_obj['targets'])})")

manifest_5b = {
    "wave": "5B",
    "timestamp_et": "2026-12-24T23:55:00-05:00",
    "glb_53bone": glb53_info,
    "glb_55bone_vrm": glb55_info,
    "glb_intimate_overlay": glb_ov_info,
    "joint_anchors_bytes": len(anchors_json_bytes),
    "landmarks_bytes": len(lm_bytes),
    "presets_20_profiles_bytes": len(presets_json_bytes),
    "redline_md_bytes": len(md_bytes),
}
(OUT / "WAVE5B_BUILD_MANIFEST_2026-12-24.json").write_text(json.dumps(manifest_5b, indent=2), encoding="utf-8")
print("WAVE 5B COMPLETE:", json.dumps(manifest_5b, indent=2))

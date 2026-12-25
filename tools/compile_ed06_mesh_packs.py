#!/usr/bin/env python3
"""
Compiles:
1. ed06_site/assets/three_bundle.js (esbuild minified window.THREE + THREE.OrbitControls)
2. ed06_site/assets/hm08_human_pack.js (REAL 13,380-vert hm08 body + 144-vert eyes = 13,524 verts, 27,036 tris,
   32 REAL extracted MakeHuman .target.gz morph targets across all 7 clusters + clinical female macrodetails,
   plus exact 163-bone authoring rig and 53-bone game-engine rig resolved to 3D joint positions!)
3. ed06_site/assets/anny_soma_pack.js (REAL 13,718-vert Naver Anny SOMA base_body.obj mesh, 27,420 tris)
"""

import base64
import gzip
import io
import json
import pathlib
import subprocess
import zipfile
import numpy as np

ROOT = pathlib.Path("/working_dir/c_1024de7fe7f992f3")
EXT = ROOT / "artifacts/file_generation/ttl=63d/intermediate/wave3_extracted"
STAGE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/wave3_pinned_stage"
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"
ASSETS = SITE / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

# 1. Bundle Three.js + OrbitControls -> window.THREE via esbuild
entry_js = EXT / "three_entry.mjs"
xp_three = EXT / "three_xpbd/markeasting-THREE-XPBD-63e757b/docs/three"
# Note: OrbitControls.js in docs/three imports './three.module.js' or 'three' - check and patch import cleanly
oc_txt = (xp_three / "OrbitControls.js").read_text(encoding="utf-8")
oc_patched = EXT / "OrbitControls_local.mjs"
oc_patched.write_text(
    oc_txt.replace("'../../../build/three.module.js'", "'./three_xpbd/markeasting-THREE-XPBD-63e757b/docs/three/three.module.js'")
          .replace('"../../../build/three.module.js"', '"./three_xpbd/markeasting-THREE-XPBD-63e757b/docs/three/three.module.js"')
          .replace("'./three.module.js'", "'./three_xpbd/markeasting-THREE-XPBD-63e757b/docs/three/three.module.js'")
          .replace('"./three.module.js"', '"./three_xpbd/markeasting-THREE-XPBD-63e757b/docs/three/three.module.js"')
          .replace("from 'three'", "from './three_xpbd/markeasting-THREE-XPBD-63e757b/docs/three/three.module.js'")
          .replace('from "three"', 'from "./three_xpbd/markeasting-THREE-XPBD-63e757b/docs/three/three.module.js"'),
    encoding="utf-8"
)
entry_js.write_text(
    """import * as THREE_NS from './three_xpbd/markeasting-THREE-XPBD-63e757b/docs/three/three.module.js';
import { OrbitControls } from './OrbitControls_local.mjs';
const THREE = Object.assign({}, THREE_NS, { OrbitControls });
window.THREE = THREE;
""",
    encoding="utf-8"
)
subprocess.run([
    "npx", "--yes", "esbuild", "./three_entry.mjs",
    "--bundle", "--minify", "--format=iife",
    "--outfile=/tmp/three_bundle.js"
], cwd=str(EXT), check=True)
import shutil
shutil.copyfile("/tmp/three_bundle.js", ASSETS / "three_bundle.js")
print("Built three_bundle.js:", (ASSETS / "three_bundle.js").stat().st_size, "B")

# 2. Parse full 19,158-vert mpfb2_base.obj so cube centroids can resolve bone heads/tails accurately!
all_verts = []
body_tris = []
eye_tris = []
cur_g = ""
for line in (EXT / "mpfb2_base.obj").read_text(encoding="utf-8").splitlines():
    if line.startswith("v "):
        p = line.split()
        all_verts.append((float(p[1]), float(p[2]), float(p[3])))
    elif line.startswith("g "):
        cur_g = line.split()[1].strip()
    elif line.startswith("f "):
        if cur_g in ("body", "helper-l-eye", "helper-r-eye"):
            idxs = [int(tok.split("/")[0]) - 1 for tok in line.split()[1:]]
            dest = body_tris if cur_g == "body" else eye_tris
            if len(idxs) == 4:
                dest.append((idxs[0], idxs[1], idxs[2]))
                dest.append((idxs[0], idxs[2], idxs[3]))
            elif len(idxs) == 3:
                dest.append((idxs[0], idxs[1], idxs[2]))

all_v = np.array(all_verts, dtype=np.float32)  # shape (19158, 3), MakeHuman units = decimeters (~16.66 dm = 1.666 m)
vg = json.loads((EXT / "mpfb2_basemesh_vertex_groups.json").read_text(encoding="utf-8"))

# Remap compacted mesh: 0..13379 = body (13,380 verts), 13380..13523 = eyes (144 verts from 14598..14741)
eye_offset = 14598
compact_v = np.vstack([all_v[:13380], all_v[14598:14742]]).astype(np.float32)
# Convert from MakeHuman decimeters (height ~16.66) to meters (height ~1.666 m) and shift feet minY to 0.0!
SCALE = 0.1
min_y_dm = float(all_v[:13380, 1].min())
def to_meters(pts_dm):
    out = np.array(pts_dm, dtype=np.float32) * SCALE
    out[..., 1] -= min_y_dm * SCALE
    return out

compact_v_m = to_meters(compact_v)
print(f"Compact hm08 mesh: {len(compact_v_m)} verts, stature={compact_v_m[:13380,1].max():.4f} m")

remapped_eye_tris = []
for a, b, c in eye_tris:
    remapped_eye_tris.append((a - eye_offset + 13380, b - eye_offset + 13380, c - eye_offset + 13380))

body_idx_np = np.array(body_tris, dtype=np.uint16).reshape(-1)
eye_idx_np = np.array(remapped_eye_tris, dtype=np.uint16).reshape(-1)

# 3. Resolve exact 3D bone head & tail coordinates for BOTH 163-bone rig.default.json and 53-bone rig.game_engine.json
def resolve_point(pt_spec):
    strat = pt_spec.get("strategy", "")
    if strat == "CUBE" and pt_spec.get("cube_name") in vg:
        ranges = vg[pt_spec["cube_name"]]
        vids = []
        for lo, hi in ranges:
            vids.extend(range(lo, hi + 1))
        pt_dm = all_v[vids].mean(axis=0)
    elif strat == "VERTEX" and "vertex_index" in pt_spec:
        pt_dm = all_v[int(pt_spec["vertex_index"])]
    elif strat == "MEAN" and "vertex_indices" in pt_spec:
        pt_dm = all_v[[int(i) for i in pt_spec["vertex_indices"]]].mean(axis=0)
    elif "default_position" in pt_spec:
        pt_dm = np.array(pt_spec["default_position"], dtype=np.float32)
    else:
        pt_dm = np.zeros(3, dtype=np.float32)
    m = to_meters(pt_dm)
    return [round(float(m[0]), 4), round(float(m[1]), 4), round(float(m[2]), 4)]

def extract_rig(rig_path):
    rdata = json.loads(rig_path.read_text(encoding="utf-8"))
    bones = rdata.get("bones", rdata)
    out = []
    for bname, binfo in bones.items():
        h = resolve_point(binfo.get("head", {}))
        t = resolve_point(binfo.get("tail", {}))
        out.append({
            "name": bname,
            "parent": binfo.get("parent") or None,
            "head": h,
            "tail": t
        })
    return out

rig163_list = extract_rig(EXT / "mpfb2_rig.default.json")
rig53_list = extract_rig(EXT / "mpfb2_rig.game_engine.json")
print(f"Resolved rigs: 163-bone={len(rig163_list)} bones, 53-bone={len(rig53_list)} bones")

# 4. Extract REAL MakeHuman .target.gz morph targets across clinical baseline + all 7 regional clusters!
# Note: bilateral l-/r- pairs are summed automatically so symmetric sliders deform both left and right sides evenly!
TARGET_SPECS = {
    # Layer-0 Clinical Female Phenotype Baselines
    "female_base_caucasian": ["macrodetails/caucasian-female-young.target.gz"],
    "female_base_african": ["macrodetails/african-female-young.target.gz"],
    "female_base_asian": ["macrodetails/asian-female-young.target.gz"],
    "female_base_universal": ["macrodetails/universal-female-young-averagemuscle-averageweight.target.gz"],
    "clinical_muscle_max": ["macrodetails/universal-female-young-maxmuscle-averageweight.target.gz", "-macrodetails/universal-female-young-averagemuscle-averageweight.target.gz"],
    "clinical_muscle_min": ["macrodetails/universal-female-young-minmuscle-averageweight.target.gz", "-macrodetails/universal-female-young-averagemuscle-averageweight.target.gz"],
    "clinical_weight_max": ["macrodetails/universal-female-young-averagemuscle-maxweight.target.gz", "-macrodetails/universal-female-young-averagemuscle-averageweight.target.gz"],
    "clinical_weight_min": ["macrodetails/universal-female-young-averagemuscle-minweight.target.gz", "-macrodetails/universal-female-young-averagemuscle-averageweight.target.gz"],
    "clinical_proportions_ideal": ["macrodetails/proportions/female-young-averagemuscle-averageweight-idealproportions.target.gz"],

    # Cluster 1: Craniofacial & Neck
    "c1_neck_slender": ["neck/measure-neck-circ-decr.target.gz"],
    "c1_neck_tall": ["neck/measure-neck-height-incr.target.gz"],
    "c1_lips_full": ["mouth/mouth-scale-vert-incr.target.gz"],
    "c1_cheekbones": ["cheek/l-cheek-bones-incr.target.gz", "cheek/r-cheek-bones-incr.target.gz"],
    "c1_jaw_taper": ["chin/chin-width-decr.target.gz"],

    # Cluster 2: Clavicle, Shoulder & Rib Cage (M12)
    "c2_shoulder_width": ["torso/measure-shoulder-dist-incr.target.gz"],
    "c2_shoulder_narrow": ["torso/measure-shoulder-dist-decr.target.gz"],
    "c2_ribcage_expand": ["torso/measure-underbust-circ-incr.target.gz"],
    "c2_ribcage_taper": ["torso/measure-underbust-circ-decr.target.gz"],
    "c2_chest_depth": ["torso/torso-scale-depth-incr.target.gz"],

    # Cluster 3: Breast Morphometry (Region A)
    "c3_breast_maxcup": ["breast/female-young-averagemuscle-averageweight-maxcup-averagefirmness.target.gz"],
    "c3_breast_mincup": ["breast/female-young-averagemuscle-averageweight-mincup-averagefirmness.target.gz"],
    "c3_breast_firmness_max": ["breast/female-young-averagemuscle-averageweight-maxcup-maxfirmness.target.gz"],
    "c3_breast_firmness_min": ["breast/female-young-averagemuscle-averageweight-maxcup-minfirmness.target.gz"],
    "c3_breast_cleavage_in": ["breast/breast-dist-decr.target.gz"],
    "c3_breast_cleavage_wide": ["breast/breast-dist-incr.target.gz"],
    "c3_breast_lift_up": ["breast/breast-trans-up.target.gz"],
    "c3_breast_projection": ["breast/breast-point-incr.target.gz"],
    "c3_upper_pole_fill": ["breast/breast-volume-vert-up.target.gz"],

    # Cluster 4: Waist & Abdominal Wall (M14)
    "c4_waist_cinch": ["torso/measure-waist-circ-decr.target.gz"],
    "c4_waist_wide": ["torso/measure-waist-circ-incr.target.gz"],
    "c4_abs_tone": ["stomach/stomach-tone-incr.target.gz"],
    "c4_abs_soft_wall": ["stomach/stomach-pregnant-incr.target.gz"],

    # Cluster 5: Pelvis, Hip & Pelvic Mound / Mons (M17)
    "c5_hips_flare": ["hip/hip-scale-horiz-incr.target.gz", "torso/measure-hips-circ-incr.target.gz"],
    "c5_hips_narrow": ["hip/hip-scale-horiz-decr.target.gz"],
    "c5_pelvic_mound_mons": ["pelvis/bulge-incr.target.gz"],
    "c5_pelvis_tone": ["pelvis/pelvis-tone-incr.target.gz"],
    "c5_high_hip_shelf": ["hip/hip-waist-up.target.gz"],

    # Cluster 6: Gluteal Architecture (Region B)
    "c6_glute_volume_up": ["buttocks/buttocks-volume-incr.target.gz"],
    "c6_glute_volume_down": ["buttocks/buttocks-volume-decr.target.gz"],
    "c6_pelvic_depth_ap": ["hip/hip-scale-depth-incr.target.gz"],

    # Cluster 7: Upper Thigh Root (M25), Limbs, Hands & Feet
    "c7_upper_thigh_full": ["legs/l-upperleg-fat-incr.target.gz", "legs/r-upperleg-fat-incr.target.gz"],
    "c7_upper_thigh_sculpt": ["legs/l-upperleg-muscle-incr.target.gz", "legs/r-upperleg-muscle-incr.target.gz"],
    "c7_swan_leg_taper": ["legs/l-lowerleg-fat-decr.target.gz", "legs/r-lowerleg-fat-decr.target.gz", "feet/measure-ankle-circ-decr.target.gz"],
    "c7_calf_sculpt": ["legs/l-lowerleg-muscle-incr.target.gz", "legs/r-lowerleg-muscle-incr.target.gz"],
    "c7_arm_tone": ["arms/l-upperarm-muscle-incr.target.gz", "arms/r-upperarm-muscle-incr.target.gz"],
    "c7_ungual_finger_len": ["hands/l-hand-fingers-length-incr.target.gz", "hands/r-hand-fingers-length-incr.target.gz"],
}

mp_parts = sorted(STAGE.glob("mpfb2@30c159e4632c-code-only.zip.part*"))
packed_targets = {}
with zipfile.ZipFile(io.BytesIO(b"".join(p.read_bytes() for p in mp_parts))) as zf:
    namemap = {n.split("/data/targets/", 1)[1]: n for n in zf.namelist() if "/data/targets/" in n and n.endswith(".target.gz")}
    for key, rel_list in TARGET_SPECS.items():
        acc = np.zeros((13524, 3), dtype=np.float32)
        matched = []
        for raw_rel in rel_list:
            sign = -1.0 if raw_rel.startswith("-") else 1.0
            rel = raw_rel[1:] if raw_rel.startswith("-") else raw_rel
            if rel not in namemap:
                # Try fuzzy fallback if exact filename differs slightly
                cands = [k for k in namemap if pathlib.Path(rel).stem.replace(".target", "") in k]
                if cands:
                    rel = cands[0]
                else:
                    print(f"  [WARN] Missing target {rel} for {key}")
                    continue
            matched.append(rel)
            raw = gzip.decompress(zf.read(namemap[rel])).decode("utf-8")
            for ln in raw.splitlines():
                if not ln or ln.startswith("#"):
                    continue
                sp = ln.split()
                if len(sp) >= 4:
                    vi = int(sp[0])
                    if vi < 13380:
                        acc[vi, 0] += sign * float(sp[1]) * SCALE
                        acc[vi, 1] += sign * float(sp[2]) * SCALE
                        acc[vi, 2] += sign * float(sp[3]) * SCALE
                    elif 14598 <= vi < 14742:
                        acc[vi - 14598 + 13380, 0] += sign * float(sp[1]) * SCALE
                        acc[vi - 14598 + 13380, 1] += sign * float(sp[2]) * SCALE
                        acc[vi - 14598 + 13380, 2] += sign * float(sp[3]) * SCALE
        # Quantize non-zero displacements (> 0.05 mm = 0.00005 m) in units of 0.1 mm (Int16 -> +/- 3.27 m range!)
        mag = np.linalg.norm(acc, axis=1)
        nz = np.where(mag > 5e-5)[0].astype(np.uint16)
        q_deltas = np.clip(np.round(acc[nz] * 10000.0), -32767, 32767).astype(np.int16)
        packed_targets[key] = {
            "count": int(len(nz)),
            "sources": matched,
            "idx_b64": base64.b64encode(nz.tobytes()).decode("ascii"),
            "dxyz_b64": base64.b64encode(q_deltas.tobytes()).decode("ascii"),
        }
        print(f"  Target {key:26s}: {len(nz):5d} active verts | sources={matched}")

hm08_payload = {
    "mesh_id": "MPFB2_HM08_ANATOMICAL_SEAMLESS_V2",
    "vertex_count": int(len(compact_v_m)),
    "body_vertex_count": 13380,
    "eye_vertex_start": 13380,
    "body_tri_count": int(len(body_tris)),
    "eye_tri_count": int(len(remapped_eye_tris)),
    "neutral_stature_m": round(float(compact_v_m[:13380, 1].max()), 4),
    "positions_f32_b64": base64.b64encode(compact_v_m.astype(np.float32).tobytes()).decode("ascii"),
    "body_indices_u16_b64": base64.b64encode(body_idx_np.tobytes()).decode("ascii"),
    "eye_indices_u16_b64": base64.b64encode(eye_idx_np.tobytes()).decode("ascii"),
    "delta_scale": 0.0001,
    "targets": packed_targets,
    "rig_163": rig163_list,
    "rig_53": rig53_list,
}

hm08_js = (
    "// Auto-generated from makehumancommunity/mpfb2@30c159e4632c (CC0 basemesh + targets + 163/53 rigs)\n"
    "window.HM08_PACK = " + json.dumps(hm08_payload, separators=(",", ":")) + ";\n"
    """window.decodeHM08Pack = function() {
  const P = window.HM08_PACK;
  if (P._decoded) return P._decoded;
  function b64ToBuf(b64) {
    const bin = atob(b64);
    const u8 = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
    return u8.buffer;
  }
  const basePos = new Float32Array(b64ToBuf(P.positions_f32_b64));
  const bodyIdx = new Uint16Array(b64ToBuf(P.body_indices_u16_b64));
  const eyeIdx = new Uint16Array(b64ToBuf(P.eye_indices_u16_b64));
  const targets = {};
  for (const [k, t] of Object.entries(P.targets)) {
    targets[k] = {
      count: t.count,
      sources: t.sources,
      idx: new Uint16Array(b64ToBuf(t.idx_b64)),
      dxyz: new Int16Array(b64ToBuf(t.dxyz_b64))
    };
  }
  P._decoded = { basePos, bodyIdx, eyeIdx, targets, scale: P.delta_scale, rig163: P.rig_163, rig53: P.rig_53, neutralStature: P.neutral_stature_m };
  return P._decoded;
};
"""
)
(ASSETS / "hm08_human_pack.js").write_text(hm08_js, encoding="utf-8")
print("Wrote hm08_human_pack.js:", (ASSETS / "hm08_human_pack.js").stat().st_size, "B")

# 5. Also compile Naver Anny SOMA base_body.obj (13,718 verts, 27,420 tris) -> anny_soma_pack.js
anny_v = []
anny_tris = []
for line in (EXT / "anny_base_body.obj").read_text(encoding="utf-8").splitlines():
    if line.startswith("v "):
        p = line.split()
        anny_v.append((float(p[1]), float(p[2]), float(p[3])))
    elif line.startswith("f "):
        idxs = [int(tok.split("/")[0]) - 1 for tok in line.split()[1:]]
        if len(idxs) == 4:
            anny_tris.append((idxs[0], idxs[1], idxs[2]))
            anny_tris.append((idxs[0], idxs[2], idxs[3]))
        elif len(idxs) == 3:
            anny_tris.append((idxs[0], idxs[1], idxs[2]))

anny_np = np.array(anny_v, dtype=np.float32)
# Check Anny orientation (Z-up vs Y-up!)
rngs = anny_np.max(axis=0) - anny_np.min(axis=0)
print("Anny raw axis ranges (X,Y,Z):", rngs)
if rngs[2] > rngs[1] * 1.5:
    # Convert Z-up (Blender/Anny) -> Three.js Y-up: (x, z, -y) or (x, z, y)
    # Check nose/toe direction
    anny_yup = np.stack([anny_np[:, 0], anny_np[:, 2], -anny_np[:, 1]], axis=1)
else:
    anny_yup = anny_np.copy()
anny_yup[:, 1] -= anny_yup[:, 1].min()
# Normalize scale if in decimeters or cm
max_h = float(anny_yup[:, 1].max())
if max_h > 5.0:
    anny_yup *= (0.1 if max_h < 30.0 else 0.01)
print(f"Anny SOMA mesh: {len(anny_yup)} verts, {len(anny_tris)} tris, stature={anny_yup[:,1].max():.4f} m")

anny_payload = {
    "mesh_id": "NAVER_ANNY_SOMA_BASE_BODY_APACHE2",
    "vertex_count": int(len(anny_yup)),
    "tri_count": int(len(anny_tris)),
    "stature_m": round(float(anny_yup[:, 1].max()), 4),
    "positions_f32_b64": base64.b64encode(anny_yup.astype(np.float32).tobytes()).decode("ascii"),
    "indices_u16_b64": base64.b64encode(np.array(anny_tris, dtype=np.uint16).reshape(-1).tobytes()).decode("ascii"),
}
anny_js = (
    "// Auto-generated from naver/anny@8f35dc2df1c4 (Apache-2.0 SOMA base_body.obj)\n"
    "window.ANNY_SOMA_PACK = " + json.dumps(anny_payload, separators=(",", ":")) + ";\n"
    """window.decodeAnnyPack = function() {
  const P = window.ANNY_SOMA_PACK;
  if (P._decoded) return P._decoded;
  function b64ToBuf(b64) {
    const bin = atob(b64);
    const u8 = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
    return u8.buffer;
  }
  P._decoded = {
    basePos: new Float32Array(b64ToBuf(P.positions_f32_b64)),
    indices: new Uint16Array(b64ToBuf(P.indices_u16_b64)),
    stature: P.stature_m
  };
  return P._decoded;
};
"""
)
(ASSETS / "anny_soma_pack.js").write_text(anny_js, encoding="utf-8")
print("Wrote anny_soma_pack.js:", (ASSETS / "anny_soma_pack.js").stat().st_size, "B")

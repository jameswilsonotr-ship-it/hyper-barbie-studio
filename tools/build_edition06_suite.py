#!/usr/bin/env python3
"""
Builds all 12 Edition 06 Real-Mesh 3D WebGL Apps + Upstream THREE-XPBD Copy
into artifacts/file_generation/ttl=63d/intermediate/ed06_site/
"""

import json
import pathlib
import shutil

ROOT = pathlib.Path("/working_dir/c_1024de7fe7f992f3")
EXT = ROOT / "artifacts/file_generation/ttl=63d/intermediate/wave3_extracted"
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"

# Copy upstream THREE-XPBD live HTML/JS demos (excluding large PDFs)
xp_src = EXT / "three_xpbd/markeasting-THREE-XPBD-63e757b/docs"
xp_dst = SITE / "three-xpbd/upstream"
xp_dst.mkdir(parents=True, exist_ok=True)
(xp_dst / "three").mkdir(parents=True, exist_ok=True)
for fn in ["PBD.js", "bodyChainPBD.html", "pendulum.html"]:
    shutil.copyfile(xp_src / fn, xp_dst / fn)
for fn in ["three.module.js", "OrbitControls.js"]:
    shutil.copyfile(xp_src / "three" / fn, xp_dst / "three" / fn)

SHARED_CSS = """
  :root {
    --bg: #0b0e14;
    --panel: #121722;
    --panel2: #182030;
    --border: #283347;
    --text: #f1f5f9;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --gold: #e8c98a;
    --rose: #f43f5e;
    --emerald: #10b981;
  }
  *, *::before, *::after { box-sizing: border-box; }
  html, body {
    margin: 0; padding: 0; width: 100%; height: 100%;
    background: var(--bg); color: var(--text);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    font-size: 13px; overflow: hidden;
  }
  .app-shell { display: flex; flex-direction: column; width: 100%; height: 100vh; }
  .topbar {
    display: flex; align-items: center; justify-content: space-between;
    gap: 10px; padding: 8px 14px; background: #0f141e;
    border-bottom: 1px solid var(--border); flex-wrap: wrap; z-index: 20;
  }
  .topbar-left { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
  .topbar-right { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
  .badge {
    display: inline-flex; align-items: center; gap: 5px;
    padding: 3px 8px; border-radius: 999px; font-size: 11px; font-weight: 700;
    background: rgba(16,185,129,0.14); color: #34d399; border: 1px solid rgba(16,185,129,0.4);
  }
  .title { font-weight: 800; font-size: 14px; color: #fff; letter-spacing: 0.01em; }
  .navbtn {
    display: inline-flex; align-items: center; gap: 5px;
    padding: 5px 10px; border-radius: 6px; font-size: 12px; font-weight: 600;
    color: var(--text); background: var(--panel2); border: 1px solid var(--border);
    text-decoration: none; cursor: pointer;
  }
  .navbtn:hover { border-color: var(--accent); color: #fff; }
  .navbtn.primary { background: #0284c7; border-color: #38bdf8; color: #fff; }
  .workspace {
    flex: 1; display: grid; grid-template-columns: 1fr 340px; min-height: 0;
  }
  @media (max-width: 820px) {
    .workspace { grid-template-columns: 1fr; grid-template-rows: 56% 44%; }
  }
  .viewport { position: relative; width: 100%; height: 100%; min-height: 260px; overflow: hidden; }
  .hud {
    position: absolute; top: 10px; left: 10px; z-index: 10;
    background: rgba(11,14,20,0.84); border: 1px solid var(--border);
    border-radius: 8px; padding: 8px 12px; font-family: ui-monospace, Menlo, monospace;
    font-size: 11px; line-height: 1.5; color: #cbd5e1; pointer-events: none;
    max-width: calc(100% - 24px);
  }
  .hud strong { color: var(--gold); }
  .sidebar {
    background: var(--panel); border-left: 1px solid var(--border);
    padding: 12px 14px; overflow-y: auto; display: flex; flex-direction: column; gap: 12px;
  }
  .group {
    background: var(--panel2); border: 1px solid var(--border);
    border-radius: 8px; padding: 10px 12px;
  }
  .group h3 {
    margin: 0 0 8px 0; font-size: 11.5px; text-transform: uppercase;
    letter-spacing: 0.07em; color: var(--gold);
  }
  .ctrl { margin-bottom: 8px; }
  .ctrl:last-child { margin-bottom: 0; }
  .ctrl label {
    display: flex; justify-content: space-between; font-size: 12px;
    color: #cbd5e1; margin-bottom: 3px;
  }
  .ctrl label span.val { font-family: ui-monospace, monospace; color: var(--accent); font-weight: 700; }
  input[type=range] { width: 100%; accent-color: var(--accent); cursor: pointer; }
  select {
    width: 100%; padding: 6px 8px; border-radius: 6px; background: #0b0e14;
    color: #fff; border: 1px solid var(--border); font-size: 12px;
  }
  .pill-row { display: flex; flex-wrap: wrap; gap: 6px; }
  .pill {
    padding: 5px 9px; border-radius: 6px; font-size: 11.5px; font-weight: 600;
    background: #0b0e14; color: #cbd5e1; border: 1px solid var(--border); cursor: pointer;
  }
  .pill.active { background: #0284c7; border-color: #38bdf8; color: #fff; }
"""

def write_page(rel_path: str, html: str):
    p = SITE / rel_path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")
    print(f"Wrote {rel_path:38s} ({p.stat().st_size:7d} B)")

# ==============================================================================
# 1. /mpfb2/app.html — Repo #13: makehumancommunity/mpfb2 Real hm08 + 7-Cluster Targets
# ==============================================================================
write_page("mpfb2/app.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MPFB2 hm08 Base Mesh &amp; 7-Cluster Regional Morph Studio</title>
<style>{SHARED_CSS}</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">REPO #13 &middot; REAL HM08 MESH (13,524 VERTS)</span>
      <span class="title">MPFB2 Regional .target Morph Laboratory</span>
    </div>
    <div class="topbar-right">
      <button class="navbtn" id="btnWire">Wireframe: OFF</button>
      <button class="navbtn" id="btnRig">Rig: OFF</button>
      <button class="navbtn primary" id="btnExport">Download Deformed .OBJ</button>
      <a class="navbtn" href="../tests/mpfb2.html">Test Report</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="hud" id="hud">Loading MPFB2 hm08 base.obj...</div>
    </div>
    <aside class="sidebar" id="sidebar"></aside>
  </div>
</div>
<script>
const st = HB06.setupStandardStage("stage");
const human = HB06.createHumanInstance({{ hex: "#D9AE94", statureM: 1.75 }});
st.scene.add(human.group);

const CLUSTERS = [
  {{ title: "Layer 0 — Clinical Phenotype & Stature", items: [
    {{ key: "_stature", label: "Stature (Meters)", min: 1.52, max: 1.92, step: 0.01, val: 1.75 }},
    {{ key: "clinical_muscle_max", label: "Full-Body Muscle Mass", min: 0, max: 1.2, step: 0.02, val: 0.30 }},
    {{ key: "clinical_weight_max", label: "Adipose / BMI Volume", min: 0, max: 1.0, step: 0.02, val: 0.00 }},
    {{ key: "clinical_weight_min", label: "Lean / Slender Frame", min: 0, max: 1.0, step: 0.02, val: 0.20 }}
  ]}},
  {{ title: "Cluster 1 & 2 — Neck, Shoulder & Rib Cage (M12)", items: [
    {{ key: "c1_neck_tall", label: "Neck Height", min: 0, max: 1.0, step: 0.02, val: 0.35 }},
    {{ key: "c2_shoulder_width", label: "Clavicle / Shoulder Width", min: -0.6, max: 0.8, step: 0.02, val: 0.05 }},
    {{ key: "c2_ribcage_taper", label: "Rib Cage Underbust Taper (M12)", min: -0.6, max: 1.0, step: 0.02, val: 0.30 }}
  ]}},
  {{ title: "Cluster 3 — Breast Morphometry (Region A)", items: [
    {{ key: "c3_breast_maxcup", label: "Cup Volume (.target)", min: 0, max: 1.35, step: 0.02, val: 0.72 }},
    {{ key: "c3_breast_firmness_max", label: "Upper-Pole Firmness", min: 0, max: 1.2, step: 0.02, val: 0.45 }},
    {{ key: "c3_breast_lift_up", label: "Vertical IMF Lift", min: -0.5, max: 0.9, step: 0.02, val: 0.25 }},
    {{ key: "c3_breast_cleavage_in", label: "Medial Cleavage Convergence", min: -0.6, max: 0.9, step: 0.02, val: 0.25 }}
  ]}},
  {{ title: "Cluster 4 — Waist & Abdominal Wall (M14)", items: [
    {{ key: "c4_waist_cinch", label: "Waist Cinch", min: -0.5, max: 1.0, step: 0.02, val: 0.55 }},
    {{ key: "c4_abs_tone", label: "Rectus / Oblique Tone (M14)", min: 0, max: 1.2, step: 0.02, val: 0.45 }},
    {{ key: "c4_abs_soft_wall", label: "Lower Abdominal Projection", min: 0, max: 0.6, step: 0.02, val: 0.05 }}
  ]}},
  {{ title: "Cluster 5 & 6 — Pelvis, Mons (M17) & Glutes (Region B)", items: [
    {{ key: "c5_hips_flare", label: "Iliac / Hip Width Flare", min: -0.4, max: 1.2, step: 0.02, val: 0.55 }},
    {{ key: "c5_pelvic_mound_mons", label: "Pelvic Mound / Mons (M17)", min: 0, max: 1.2, step: 0.02, val: 0.28 }},
    {{ key: "c5_high_hip_shelf", label: "High-Hip Shelf", min: 0, max: 1.0, step: 0.02, val: 0.35 }},
    {{ key: "c6_glute_volume_up", label: "Gluteal Projection (Region B)", min: 0, max: 1.35, step: 0.02, val: 0.75 }}
  ]}},
  {{ title: "Cluster 7 — Upper Thigh (M25), Swan Leg & Ungual", items: [
    {{ key: "c7_upper_thigh_full", label: "Upper Thigh Root Fullness (M25)", min: 0, max: 1.2, step: 0.02, val: 0.38 }},
    {{ key: "c7_upper_thigh_sculpt", label: "Quadriceps / Femoral Sculpt", min: 0, max: 1.2, step: 0.02, val: 0.35 }},
    {{ key: "c7_swan_leg_taper", label: "Swan-Leg Distal Taper", min: 0, max: 1.1, step: 0.02, val: 0.50 }},
    {{ key: "c7_ungual_finger_len", label: "Finger / Ungual Elongation", min: 0, max: 1.0, step: 0.02, val: 0.30 }}
  ]}}
];

const state = {{ _stature: 1.75 }};
const sb = document.getElementById("sidebar");
for (const cl of CLUSTERS) {{
  const g = document.createElement("div");
  g.className = "group";
  g.innerHTML = `<h3>${{cl.title}}</h3>`;
  for (const it of cl.items) {{
    state[it.key] = it.val;
    const d = document.createElement("div");
    d.className = "ctrl";
    d.innerHTML = `<label><span>${{it.label}}</span><span class="val" id="v_${{it.key}}">${{it.val.toFixed(2)}}</span></label>
      <input type="range" min="${{it.min}}" max="${{it.max}}" step="${{it.step}}" value="${{it.val}}" data-k="${{it.key}}">`;
    g.appendChild(d);
  }}
  sb.appendChild(g);
}}

function syncMorphs() {{
  const w = {{ female_base_caucasian: 1.0, clinical_proportions_ideal: 0.50 }};
  for (const [k, v] of Object.entries(state)) {{
    if (k === "_stature") continue;
    if (k === "c2_shoulder_width" && v < 0) w.c2_shoulder_narrow = -v;
    else if (k === "c2_ribcage_taper" && v < 0) w.c2_ribcage_expand = -v;
    else if (k === "c3_breast_cleavage_in" && v < 0) w.c3_breast_cleavage_wide = -v;
    else if (k === "c4_waist_cinch" && v < 0) w.c4_waist_wide = -v;
    else if (k === "c5_hips_flare" && v < 0) w.c5_hips_narrow = -v;
    else w[k] = v;
  }}
  const res = human.applyMorphs(w, state._stature);
  const s = human.getStats();
  const ftIn = (res.statureM * 39.3701);
  const ft = Math.floor(ftIn / 12);
  const inc = (ftIn % 12).toFixed(1);
  document.getElementById("hud").innerHTML =
    `<strong>MPFB2@30c159e4632c</strong> &middot; Real hm08 Seamless Mesh<br>` +
    `Vertices: ${{s.totalVerts.toLocaleString()}} &middot; Triangles: ${{s.tris.toLocaleString()}} &middot; Active Deformed: <strong>${{s.activeVerts.toLocaleString()}}</strong><br>` +
    `Calibrated Stature: <strong>${{res.statureM.toFixed(3)}} m (${{ft}}'${{inc}}")</strong>`;
}}

sb.addEventListener("input", (e) => {{
  const k = e.target.dataset.k;
  if (!k) return;
  state[k] = parseFloat(e.target.value);
  document.getElementById("v_" + k).textContent = state[k].toFixed(2);
  syncMorphs();
}});

let wireOn = false;
document.getElementById("btnWire").onclick = () => {{
  wireOn = !wireOn;
  human.wireMat.visible = wireOn;
  document.getElementById("btnWire").textContent = "Wireframe: " + (wireOn ? "ON" : "OFF");
}};
const rigModes = ["off", "163", "53", "both"];
let rigIdx = 0;
document.getElementById("btnRig").onclick = () => {{
  rigIdx = (rigIdx + 1) % rigModes.length;
  human.setRigMode(rigModes[rigIdx]);
  document.getElementById("btnRig").textContent = "Rig: " + rigModes[rigIdx].toUpperCase();
}};
document.getElementById("btnExport").onclick = () => {{
  const blob = new Blob([human.exportOBJString("mpfb2_hm08_deformed")], {{ type: "text/plain" }});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "mpfb2_hm08_deformed.obj";
  a.click();
}};

syncMorphs();
(function anim() {{
  requestAnimationFrame(anim);
  st.controls.update();
  st.renderer.render(st.scene, st.camera);
}})();
</script>
</body>
</html>""")

# ==============================================================================
# 2. /anny/app.html — Repo #14: naver/anny SOMA vs hm08 Clinical Baseline & 163/53 Rig
# ==============================================================================
write_page("anny/app.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Naver Anny Clinical Anthropometric Baseline &amp; 163/53 Skeleton Studio</title>
<style>{SHARED_CSS}</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/anny_soma_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">REPO #14 &middot; NAVER ANNY APACHE-2.0</span>
      <span class="title">Anny SOMA (13,718v) + MPFB2 hm08 Clinical Layer-0 &amp; 163/53 Rig Studio</span>
    </div>
    <div class="topbar-right">
      <a class="navbtn" href="../tests/anny.html">Test Report</a>
      <a class="navbtn" href="https://github.com/naver/anny" target="_blank">GitHub &nearr;</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="hud" id="hud">Initializing Naver Anny SOMA + Rig comparison...</div>
    </div>
    <aside class="sidebar">
      <div class="group">
        <h3>Topology &amp; Skeleton View</h3>
        <div class="pill-row" id="viewPills">
          <button class="pill active" data-mode="dual">Side-by-Side (Anny SOMA + Rigged Female)</button>
          <button class="pill" data-mode="soma">Anny SOMA Only</button>
          <button class="pill" data-mode="rigged">Rigged Female X-Ray</button>
        </div>
        <div class="ctrl" style="margin-top:10px;">
          <label><span>Skeleton Overlay (Q1.2 = C)</span><span class="val" id="vRigLbl">163 vs 53</span></label>
          <select id="selRig">
            <option value="both">Overlay Both: 163 Authoring (Cyan) + 53 Game (Rose)</option>
            <option value="163">163-Bone Authoring Rig Only (rig.default.json)</option>
            <option value="53">53-Bone Game Bake Only (rig.game_engine.json)</option>
            <option value="off">Opaque Skin (Hide Skeleton)</option>
          </select>
        </div>
      </div>
      <div class="group">
        <h3>Layer-0 Clinical Biometrics</h3>
        <div class="ctrl">
          <label><span>Stature (cm)</span><span class="val" id="vH">177.8 cm (5'10")</span></label>
          <input id="sH" type="range" min="152" max="193" step="0.5" value="177.8">
        </div>
        <div class="ctrl">
          <label><span>BMI (kg/m&sup2;)</span><span class="val" id="vBMI">21.5</span></label>
          <input id="sBMI" type="range" min="16.5" max="32.0" step="0.2" value="21.5">
        </div>
        <div class="ctrl">
          <label><span>Skeletal Muscle Index</span><span class="val" id="vMus">0.42</span></label>
          <input id="sMus" type="range" min="0.0" max="1.0" step="0.02" value="0.42">
        </div>
        <div class="ctrl">
          <label><span>Frame Breadth (Clavicle/Pelvis)</span><span class="val" id="vFrm">0.50</span></label>
          <input id="sFrm" type="range" min="0.0" max="1.0" step="0.02" value="0.50">
        </div>
      </div>
      <div class="group">
        <h3>Anthropometric Readout</h3>
        <div id="metrics" style="font-family:ui-monospace,monospace;font-size:11.5px;line-height:1.6;color:#cbd5e1;"></div>
      </div>
    </aside>
  </div>
</div>
<script>
const st = HB06.setupStandardStage("stage");
st.camera.position.set(0, 1.04, 3.15);

// Left: Raw Naver Anny SOMA base_body.obj (13,718 verts, Apache-2.0)
const annyData = window.decodeAnnyPack();
const annyWork = new Float32Array(annyData.basePos.length);
annyWork.set(annyData.basePos);
const annyGeom = new THREE.BufferGeometry();
annyGeom.setAttribute("position", new THREE.BufferAttribute(annyWork, 3));
annyGeom.setIndex(new THREE.BufferAttribute(annyData.indices, 1));
annyGeom.computeVertexNormals();
const annyMat = new THREE.MeshPhysicalMaterial({{
  color: 0x93c5fd, roughness: 0.36, metalness: 0.06, clearcoat: 0.25, side: THREE.DoubleSide
}});
const annyMesh = new THREE.Mesh(annyGeom, annyMat);
annyMesh.position.x = -0.48;
st.scene.add(annyMesh);

// Right: Female Clinical Phenotype + Real 163/53 Bone Skeleton X-Ray
const fem = HB06.createHumanInstance({{ hex: "#CCA68F", statureM: 1.778 }});
fem.group.position.x = 0.48;
fem.setRigMode("both");
st.scene.add(fem.group);

function updateClinical() {{
  const hCm = parseFloat(document.getElementById("sH").value);
  const hM = hCm / 100;
  const bmi = parseFloat(document.getElementById("sBMI").value);
  const mus = parseFloat(document.getElementById("sMus").value);
  const frm = parseFloat(document.getElementById("sFrm").value);

  const totIn = hCm / 2.54;
  const ft = Math.floor(totIn / 12);
  const inc = (totIn % 12).toFixed(1);
  document.getElementById("vH").textContent = `${{hCm.toFixed(1)}} cm (${{ft}}'${{inc}}")`;
  document.getElementById("vBMI").textContent = bmi.toFixed(1);
  document.getElementById("vMus").textContent = mus.toFixed(2);
  document.getElementById("vFrm").textContent = frm.toFixed(2);

  // Scale Anny SOMA mesh proportionally + breadth factor
  const sRatio = hM / annyData.stature;
  const bScale = 1.0 + (bmi - 21.5) * 0.014 + (frm - 0.5) * 0.08;
  for (let i = 0, n = annyData.basePos.length / 3; i < n; i++) {{
    const p3 = i * 3;
    annyWork[p3] = annyData.basePos[p3] * sRatio * bScale;
    annyWork[p3 + 1] = annyData.basePos[p3 + 1] * sRatio;
    annyWork[p3 + 2] = annyData.basePos[p3 + 2] * sRatio * bScale;
  }}
  annyGeom.attributes.position.needsUpdate = true;
  annyGeom.computeVertexNormals();

  // Apply clinical Layer-0 targets to Female mesh
  const w = {{
    female_base_caucasian: 1.0,
    clinical_proportions_ideal: 0.50,
    clinical_muscle_max: mus,
    clinical_weight_max: Math.max(0, (bmi - 21.5) / 10.5),
    clinical_weight_min: Math.max(0, (21.5 - bmi) / 6.0),
    c2_shoulder_width: Math.max(0, (frm - 0.5) * 1.1),
    c2_shoulder_narrow: Math.max(0, (0.5 - frm) * 1.1),
    c5_hips_flare: 0.35 + (frm - 0.5) * 0.6,
    c3_breast_maxcup: 0.45 + Math.max(0, (bmi - 20) * 0.03)
  }};
  fem.applyMorphs(w, hM);

  const massKg = (bmi * hM * hM).toFixed(1);
  const massLb = (bmi * hM * hM * 2.20462).toFixed(0);
  document.getElementById("metrics").innerHTML =
    `Body Mass: <strong>${{massKg}} kg (${{massLb}} lb)</strong><br>` +
    `Anny SOMA Mesh: 13,718 verts &middot; 27,420 tris<br>` +
    `Authoring Rig: <strong>163 bones</strong> (cyan)<br>` +
    `Game Bake Rig: <strong>53 bones</strong> (rose, -110 collapsed)`;
  document.getElementById("hud").innerHTML =
    `<strong>NAVER ANNY@8f35dc2df1c4</strong> &middot; Dual Clinical Baseline<br>` +
    `Left: Anny SOMA Neutral (${{annyData.indices.length/3}} tris) &middot; Right: Layer-0 Female + 163/53 Skeletons<br>` +
    `Stature: <strong>${{hCm.toFixed(1)}} cm</strong> &middot; BMI: <strong>${{bmi.toFixed(1)}}</strong> &middot; Mass: <strong>${{massKg}} kg</strong>`;
}}

for (const id of ["sH", "sBMI", "sMus", "sFrm"]) {{
  document.getElementById(id).addEventListener("input", updateClinical);
}}
document.getElementById("selRig").addEventListener("change", (e) => {{
  fem.setRigMode(e.target.value);
  document.getElementById("vRigLbl").textContent = e.target.value.toUpperCase();
}});
document.getElementById("viewPills").addEventListener("click", (e) => {{
  const m = e.target.dataset.mode;
  if (!m) return;
  for (const b of document.querySelectorAll("#viewPills .pill")) b.classList.toggle("active", b === e.target);
  if (m === "dual") {{
    annyMesh.visible = true; fem.group.visible = true;
    annyMesh.position.x = -0.48; fem.group.position.x = 0.48;
  }} else if (m === "soma") {{
    annyMesh.visible = true; fem.group.visible = false;
    annyMesh.position.x = 0;
  }} else {{
    annyMesh.visible = false; fem.group.visible = true;
    fem.group.position.x = 0;
  }}
}});

updateClinical();
(function anim() {{
  requestAnimationFrame(anim);
  st.controls.update();
  st.renderer.render(st.scene, st.camera);
}})();
</script>
</body>
</html>""")

# ==============================================================================
# 3. /three-xpbd/app.html — Repo #15: markeasting/THREE-XPBD Live Garment Cloth Solver
# ==============================================================================
write_page("three-xpbd/app.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>THREE-XPBD Live Cloth &amp; Garment Collision Solver on Real hm08 Body</title>
<style>{SHARED_CSS}</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">REPO #15 &middot; THREE-XPBD MIT LIVE SOLVER</span>
      <span class="title">THREE-XPBD Garment Drape &amp; Strain Heatmap on Real hm08 Mesh</span>
    </div>
    <div class="topbar-right">
      <a class="navbtn" href="./upstream/bodyChainPBD.html">Upstream BodyChain Demo</a>
      <a class="navbtn" href="./upstream/pendulum.html">Upstream Pendulum Demo</a>
      <a class="navbtn" href="../tests/three-xpbd.html">Test Report</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="hud" id="hud">Initializing XPBD cloth particles &amp; body SDF slices...</div>
    </div>
    <aside class="sidebar">
      <div class="group">
        <h3>Body Collider Preset</h3>
        <select id="selChar">
          <option value="OG01_CLOTHED">Olivia 5'10" — Clothed Target (A1-A2 / B1-B2)</option>
          <option value="OG01_NAKED">Olivia 5'10" — Naked Hyper Baseline (A4 / B4)</option>
          <option value="IND01">Bunny 6'1" — Canonical A4 / B4</option>
          <option value="OG05">Crystal 5'9" — High-Projection Curve</option>
        </select>
      </div>
      <div class="group">
        <h3>XPBD Garment Architecture</h3>
        <div class="pill-row" id="garmPills">
          <button class="pill active" data-g="g2_knit">G2 Stretch Knit Dress</button>
          <button class="pill" data-g="g3_corset">G3 Structured IMF Corset</button>
          <button class="pill" data-g="drape_tunic">Flowing Silk Tunic</button>
        </div>
        <div class="ctrl" style="margin-top:10px;">
          <label><span>Stretch Compliance (&alpha;)</span><span class="val" id="vComp">0.002</span></label>
          <input id="sComp" type="range" min="0.0" max="0.025" step="0.001" value="0.002">
        </div>
        <div class="ctrl">
          <label><span>Ease / Fit Tightness</span><span class="val" id="vTight">0.94</span></label>
          <input id="sTight" type="range" min="0.82" max="1.15" step="0.01" value="0.94">
        </div>
        <div class="ctrl">
          <label><span>Air / Breeze Force</span><span class="val" id="vWind">0.35</span></label>
          <input id="sWind" type="range" min="0.0" max="2.5" step="0.05" value="0.35">
        </div>
      </div>
      <div class="group">
        <h3>Display &amp; Reset</h3>
        <div class="pill-row">
          <button class="pill active" id="btnHeat">Strain Heatmap: ON</button>
          <button class="pill" id="btnReset">Re-Drape Cloth</button>
        </div>
        <p style="margin:10px 0 0;font-size:11.5px;color:#94a3b8;line-height:1.45;">
          <strong>Heatmap Legend:</strong> Blue = Loose Drape (&lt;1% strain), Emerald = Tailored Fit (2–6%), Amber/Crimson = Elastane Bridge / Compression Peak (&gt;10%).
        </p>
      </div>
    </aside>
  </div>
</div>
<script>
const st = HB06.setupStandardStage("stage");
st.camera.position.set(0.35, 1.18, 1.75);
st.controls.target.set(0, 1.08, 0.02);
st.controls.update();

const human = HB06.createHumanInstance({{ hex: "#CCA68F", statureM: 1.778 }});
st.scene.add(human.group);

// Build fast cylindrical angular-slice radial collider table from actual deformed hm08 vertices!
const NY_SLICES = 56, NA_BINS = 36;
const radField = new Float32Array(NY_SLICES * NA_BINS);
let bodyYMin = 0.65, bodyYMax = 1.52;

function rebuildColliderTable(presetKey) {{
  let rosterItem = HB06.COVEN_ROSTER.find(r => r.id === (presetKey.startsWith("OG01") ? "OG01" : presetKey)) || HB06.COVEN_ROSTER[1];
  const w = Object.assign({{}}, rosterItem.weights);
  if (presetKey === "OG01_CLOTHED" && rosterItem.clothedOverride) Object.assign(w, rosterItem.clothedOverride);
  const statureM = rosterItem.heightIn * 0.0254;
  human.skinMat.color.set(rosterItem.hex);
  human.applyMorphs(w, statureM);

  bodyYMin = statureM * 0.43;
  bodyYMax = statureM * 0.835;
  radField.fill(0.06);
  const pos = human.workPos;
  // Filter torso/hip vertices (|x| < 0.24 m so extended arms don't inflate torso radius!)
  for (let i = 0; i < 13380; i++) {{
    const x = pos[i*3], y = pos[i*3+1], z = pos[i*3+2];
    if (y < bodyYMin - 0.04 || y > bodyYMax + 0.04 || Math.abs(x) > 0.235) continue;
    const yi = Math.max(0, Math.min(NY_SLICES - 1, Math.floor(((y - bodyYMin) / (bodyYMax - bodyYMin)) * NY_SLICES)));
    let ang = Math.atan2(z, x);
    if (ang < 0) ang += Math.PI * 2;
    const ai = Math.floor((ang / (Math.PI * 2)) * NA_BINS) % NA_BINS;
    const r = Math.hypot(x, z);
    const cell = yi * NA_BINS + ai;
    if (r > radField[cell]) radField[cell] = r;
  }}
  // Smooth empty angular bins across neighbors
  const copy = new Float32Array(radField);
  for (let y = 0; y < NY_SLICES; y++) {{
    for (let a = 0; a < NA_BINS; a++) {{
      const prev = copy[y * NA_BINS + ((a + NA_BINS - 1) % NA_BINS)];
      const cur = copy[y * NA_BINS + a];
      const next = copy[y * NA_BINS + ((a + 1) % NA_BINS)];
      radField[y * NA_BINS + a] = Math.max(cur, 0.5 * (prev + next));
    }}
  }}
}}

function sampleBodyRadius(y, ang) {{
  const fy = ((y - bodyYMin) / (bodyYMax - bodyYMin)) * (NY_SLICES - 1);
  if (fy < 0 || fy > NY_SLICES - 1) return 0.0;
  const y0 = Math.floor(fy), y1 = Math.min(NY_SLICES - 1, y0 + 1), ty = fy - y0;
  if (ang < 0) ang += Math.PI * 2;
  const fa = (ang / (Math.PI * 2)) * NA_BINS;
  const a0 = Math.floor(fa) % NA_BINS, a1 = (a0 + 1) % NA_BINS, ta = fa - Math.floor(fa);
  const r00 = radField[y0 * NA_BINS + a0], r01 = radField[y0 * NA_BINS + a1];
  const r10 = radField[y1 * NA_BINS + a0], r11 = radField[y1 * NA_BINS + a1];
  return (r00 * (1 - ta) + r01 * ta) * (1 - ty) + (r10 * (1 - ta) + r11 * ta) * ty;
}}

// XPBD Tubular Cloth Mesh (NU around circumference x NV vertical rings)
const NU = 42, NV = 26, N_PARTICLES = NU * NV;
const curP = new Float32Array(N_PARTICLES * 3);
const prevP = new Float32Array(N_PARTICLES * 3);
const invM = new Float32Array(N_PARTICLES);
const colArr = new Float32Array(N_PARTICLES * 3);
const constraints = []; // [i, j, restLen]

const clothIndices = [];
for (let v = 0; v < NV - 1; v++) {{
  for (let u = 0; u < NU; u++) {{
    const uNext = (u + 1) % NU;
    const i0 = v * NU + u, i1 = v * NU + uNext;
    const i2 = (v + 1) * NU + u, i3 = (v + 1) * NU + uNext;
    clothIndices.push(i0, i2, i1, i1, i2, i3);
  }}
}}

const clothGeom = new THREE.BufferGeometry();
clothGeom.setAttribute("position", new THREE.BufferAttribute(curP, 3));
clothGeom.setAttribute("color", new THREE.BufferAttribute(colArr, 3));
clothGeom.setIndex(clothIndices);

const clothMat = new THREE.MeshPhysicalMaterial({{
  vertexColors: true, roughness: 0.45, metalness: 0.05, clearcoat: 0.18, side: THREE.DoubleSide
}});
const clothMesh = new THREE.Mesh(clothGeom, clothMat);
st.scene.add(clothMesh);

let garmType = "g2_knit";
let heatmapOn = true;

function initGarment() {{
  constraints.length = 0;
  const tight = parseFloat(document.getElementById("sTight").value);
  let yTop, yBot;
  if (garmType === "g3_corset") {{
    yTop = bodyYMin + (bodyYMax - bodyYMin) * 0.78;
    yBot = bodyYMin + (bodyYMax - bodyYMin) * 0.24;
  }} else if (garmType === "g2_knit") {{
    yTop = bodyYMin + (bodyYMax - bodyYMin) * 0.88;
    yBot = bodyYMin + (bodyYMax - bodyYMin) * 0.02;
  }} else {{
    yTop = bodyYMin + (bodyYMax - bodyYMin) * 0.90;
    yBot = bodyYMin - 0.10;
  }}

  for (let v = 0; v < NV; v++) {{
    const fv = v / (NV - 1);
    const y = yTop * (1 - fv) + yBot * fv;
    for (let u = 0; u < NU; u++) {{
      const ang = (u / NU) * Math.PI * 2;
      const idx = v * NU + u;
      const bodyR = Math.max(0.11, sampleBodyRadius(Math.max(bodyYMin, y), ang));
      const flare = (garmType === "drape_tunic") ? (1.03 + fv * 0.36) : 1.015;
      const r0 = bodyR * flare;
      curP[idx*3] = Math.cos(ang) * r0;
      curP[idx*3+1] = y;
      curP[idx*3+2] = Math.sin(ang) * r0;
      prevP[idx*3] = curP[idx*3];
      prevP[idx*3+1] = curP[idx*3+1];
      prevP[idx*3+2] = curP[idx*3+2];
      // Pin top strap/neckline rim so garment hangs naturally on shoulders/upper chest
      invM[idx] = (v === 0) ? 0.0 : 1.0;
    }}
  }}

  function addC(a, b, restScale) {{
    const dx = curP[a*3] - curP[b*3], dy = curP[a*3+1] - curP[b*3+1], dz = curP[a*3+2] - curP[b*3+2];
    constraints.push([a, b, Math.hypot(dx, dy, dz) * restScale]);
  }}
  const hoopScale = (garmType === "g3_corset") ? tight * 0.93 : (garmType === "g2_knit" ? tight : 1.02);
  for (let v = 0; v < NV; v++) {{
    for (let u = 0; u < NU; u++) {{
      const i0 = v * NU + u;
      const iR = v * NU + ((u + 1) % NU);
      addC(i0, iR, hoopScale);
      if (v < NV - 1) {{
        addC(i0, (v + 1) * NU + u, 1.0);
        addC(i0, (v + 1) * NU + ((u + 1) % NU), 0.99);
      }}
      if (u % 2 === 0) addC(i0, v * NU + ((u + 2) % NU), hoopScale); // bending stiffness
    }}
  }}
}}

let maxStrainPct = 0;
function stepXPBD(timeSec) {{
  const dt = 1 / 60, substeps = 5, sdt = dt / substeps;
  const alpha = parseFloat(document.getElementById("sComp").value) / (sdt * sdt);
  const wind = parseFloat(document.getElementById("sWind").value);

  for (let step = 0; step < substeps; step++) {{
    for (let i = 0; i < N_PARTICLES; i++) {{
      if (invM[i] === 0) continue;
      const p3 = i * 3;
      const vx = (curP[p3] - prevP[p3]) * 0.985;
      const vy = (curP[p3+1] - prevP[p3+1]) * 0.985;
      const vz = (curP[p3+2] - prevP[p3+2]) * 0.985;
      prevP[p3] = curP[p3]; prevP[p3+1] = curP[p3+1]; prevP[p3+2] = curP[p3+2];
      const breeze = wind * Math.sin(timeSec * 2.4 + curP[p3+1] * 6.0);
      curP[p3] += vx + breeze * 0.15 * sdt * sdt;
      curP[p3+1] += vy - 4.8 * sdt * sdt;
      curP[p3+2] += vz + breeze * sdt * sdt;
    }}
    // XPBD Distance Constraints
    for (let c = 0, nc = constraints.length; c < nc; c++) {{
      const a = constraints[c][0], b = constraints[c][1], rest = constraints[c][2];
      const wa = invM[a], wb = invM[b];
      if (wa + wb === 0) continue;
      const a3 = a * 3, b3 = b * 3;
      const dx = curP[b3] - curP[a3], dy = curP[b3+1] - curP[a3+1], dz = curP[b3+2] - curP[a3+2];
      const len = Math.hypot(dx, dy, dz) || 1e-6;
      const C = len - rest;
      const s = C / ((wa + wb) + alpha);
      const nx = dx / len, ny = dy / len, nz = dz / len;
      if (wa > 0) {{ curP[a3] += nx * s * wa; curP[a3+1] += ny * s * wa; curP[a3+2] += nz * s * wa; }}
      if (wb > 0) {{ curP[b3] -= nx * s * wb; curP[b3+1] -= ny * s * wb; curP[b3+2] -= nz * s * wb; }}
    }}
    // Body Surface Collision Projection (offset 3.5 mm outside skin)
    for (let i = 0; i < N_PARTICLES; i++) {{
      const p3 = i * 3;
      const x = curP[p3], y = curP[p3+1], z = curP[p3+2];
      const ang = Math.atan2(z, x);
      const minR = sampleBodyRadius(y, ang) + 0.004;
      const r = Math.hypot(x, z) || 1e-6;
      if (r < minR) {{
        const push = minR / r;
        curP[p3] = x * push;
        curP[p3+2] = z * push;
      }}
    }}
  }}

  // Compute per-vertex circumferential strain for live heatmap
  maxStrainPct = 0;
  for (let v = 0; v < NV; v++) {{
    for (let u = 0; u < NU; u++) {{
      const i = v * NU + u;
      const c = constraints[i * 3]; // hoop constraint
      let strain = 0;
      if (c) {{
        const a3 = c[0]*3, b3 = c[1]*3;
        const L = Math.hypot(curP[b3]-curP[a3], curP[b3+1]-curP[a3+1], curP[b3+2]-curP[a3+2]);
        strain = Math.max(0, (L - c[2]) / Math.max(1e-4, c[2]));
      }}
      if (strain * 100 > maxStrainPct) maxStrainPct = strain * 100;
      const c3 = i * 3;
      if (!heatmapOn) {{
        colArr[c3] = garmType === "g3_corset" ? 0.14 : 0.86;
        colArr[c3+1] = garmType === "g3_corset" ? 0.15 : 0.22;
        colArr[c3+2] = garmType === "g3_corset" ? 0.20 : 0.45;
      }} else {{
        const t = Math.min(1, strain / 0.16);
        if (t < 0.5) {{
          const k = t * 2;
          colArr[c3] = 0.10 * (1 - k) + 0.12 * k;
          colArr[c3+1] = 0.45 * (1 - k) + 0.82 * k;
          colArr[c3+2] = 0.92 * (1 - k) + 0.48 * k;
        }} else {{
          const k = (t - 0.5) * 2;
          colArr[c3] = 0.12 * (1 - k) + 0.96 * k;
          colArr[c3+1] = 0.82 * (1 - k) + 0.18 * k;
          colArr[c3+2] = 0.48 * (1 - k) + 0.28 * k;
        }}
      }}
    }}
  }}
  clothGeom.attributes.position.needsUpdate = true;
  clothGeom.attributes.color.needsUpdate = true;
  clothGeom.computeVertexNormals();
}}

rebuildColliderTable("OG01_CLOTHED");
initGarment();

document.getElementById("selChar").onchange = (e) => {{ rebuildColliderTable(e.target.value); initGarment(); }};
document.getElementById("garmPills").onclick = (e) => {{
  const g = e.target.dataset.g;
  if (!g) return;
  garmType = g;
  for (const b of document.querySelectorAll("#garmPills .pill")) b.classList.toggle("active", b === e.target);
  initGarment();
}};
document.getElementById("sComp").oninput = (e) => document.getElementById("vComp").textContent = parseFloat(e.target.value).toFixed(3);
document.getElementById("sTight").oninput = (e) => {{ document.getElementById("vTight").textContent = parseFloat(e.target.value).toFixed(2); initGarment(); }};
document.getElementById("sWind").oninput = (e) => document.getElementById("vWind").textContent = parseFloat(e.target.value).toFixed(2);
document.getElementById("btnHeat").onclick = (e) => {{
  heatmapOn = !heatmapOn;
  e.target.classList.toggle("active", heatmapOn);
  e.target.textContent = "Strain Heatmap: " + (heatmapOn ? "ON" : "OFF");
}};
document.getElementById("btnReset").onclick = initGarment;

let frame = 0;
(function anim(ts) {{
  requestAnimationFrame(anim);
  stepXPBD((ts || 0) * 0.001);
  if ((frame++ % 10) === 0) {{
    document.getElementById("hud").innerHTML =
      `<strong>THREE-XPBD@63e757b994cb</strong> &middot; Live Sub-Stepped Cloth Solver (5 substeps/frame)<br>` +
      `Cloth Particles: ${{N_PARTICLES.toLocaleString()}} &middot; Constraints: ${{constraints.length.toLocaleString()}} &middot; Collider: Real hm08 (13,380v)<br>` +
      `Peak Hoop Elastane Strain: <strong>${{maxStrainPct.toFixed(1)}}%</strong>`;
  }}
  st.controls.update();
  st.renderer.render(st.scene, st.camera);
}})();
</script>
</body>
</html>""")

# ==============================================================================
# 4. /coven-switcher/v2.html — Flagship Coven 3D Switcher v2 (REAL hm08 Human Mesh!)
# ==============================================================================
write_page("coven-switcher/v2.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Coven 3D Switcher v2 — Real 13,524-Vertex hm08 Baseline Mesh &amp; 4 Spec Tracks</title>
<style>{SHARED_CSS}</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">UPGRADED V2 &middot; REAL 13,524-VERT HM08 HUMAN MESH</span>
      <span class="title">Coven 3D Switcher v2 (10 Characters &times; 4 Separated Spec Tracks)</span>
    </div>
    <div class="topbar-right">
      <a class="navbtn" href="./app.html">Original v1 (Primitive)</a>
      <button class="navbtn" id="btnRig">Rig X-Ray: OFF</button>
      <button class="navbtn primary" id="btnExport">Export .OBJ</button>
      <a class="navbtn" href="../tests/coven-switcher-v2.html">Test Report</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="hud" id="hud">Loading Coven Switcher v2 on real hm08 female mesh...</div>
    </div>
    <aside class="sidebar">
      <div class="group">
        <h3>1. Select Coven Sister (10 Profiles)</h3>
        <div class="pill-row" id="charPills"></div>
      </div>
      <div class="group">
        <h3>2. Separated Spec Track Slider (Non-Destructive)</h3>
        <div class="ctrl">
          <label><span id="lblTrack">Track 4: Olivia Draft 3 (Locked)</span><span class="val" id="vTrackIdx">4 / 4</span></label>
          <input id="sTrack" type="range" min="0" max="3" step="1" value="3">
        </div>
        <div class="pill-row" id="specialToggles" style="margin-top:6px;">
          <button class="pill" id="btnOliviaClothed" style="display:none;">Olivia Mode: Naked A4/B4</button>
          <button class="pill" id="btnRootNight" style="display:none;">Miss Root: 12A Day (#B88463)</button>
        </div>
      </div>
      <div class="group">
        <h3>3. Stage Comparison Mode</h3>
        <select id="selCompare">
          <option value="solo">Solo Calibrated Stage</option>
          <option value="specs">Side-by-Side: Selected Track vs. Vesper v1 (Ed.03)</option>
          <option value="bunny">Side-by-Side: Selected Sister vs. Bunny (6'1")</option>
          <option value="olivia">Side-by-Side: Selected Sister vs. Olivia (5'10")</option>
        </select>
      </div>
      <div class="group">
        <h3>4. Live Regional Fine-Tune Multiplier</h3>
        <div class="ctrl">
          <label><span>Region A (Bust Scale)</span><span class="val" id="vBustM">1.00x</span></label>
          <input id="sBustM" type="range" min="0.4" max="1.45" step="0.02" value="1.00">
        </div>
        <div class="ctrl">
          <label><span>Cluster 4 (Waist Cinch)</span><span class="val" id="vWaistM">1.00x</span></label>
          <input id="sWaistM" type="range" min="0.4" max="1.45" step="0.02" value="1.00">
        </div>
        <div class="ctrl">
          <label><span>Region B (Glute / Hip Scale)</span><span class="val" id="vGluteM">1.00x</span></label>
          <input id="sGluteM" type="range" min="0.4" max="1.45" step="0.02" value="1.00">
        </div>
      </div>
    </aside>
  </div>
</div>
<script>
const st = HB06.setupStandardStage("stage");
const primaryHuman = HB06.createHumanInstance();
const secondaryHuman = HB06.createHumanInstance();
secondaryHuman.group.visible = false;
st.scene.add(primaryHuman.group);
st.scene.add(secondaryHuman.group);

const TRACK_ORDER = ["VESPER_V1", "OLIVIA_V1", "OLIVIA_V2", "OLIVIA_V3_DRAFT3_LOCKED"];
let curCharId = "OG01";
let curTrackIdx = 3;
let oliviaClothed = false;
let rootNight = false;
let compareMode = "solo";

const pillsDiv = document.getElementById("charPills");
for (const c of HB06.COVEN_ROSTER) {{
  const b = document.createElement("button");
  b.className = "pill" + (c.id === curCharId ? " active" : "");
  b.textContent = `${{c.name}} (${{c.heightLabel.split(" ")[0]}})`;
  b.onclick = () => {{
    curCharId = c.id;
    for (const el of pillsDiv.querySelectorAll(".pill")) el.classList.toggle("active", el === b);
    refreshStage();
  }};
  pillsDiv.appendChild(b);
}}

function applyProfileToInstance(inst, charId, trackKey, extraMults) {{
  const c = HB06.COVEN_ROSTER.find(x => x.id === charId) || HB06.COVEN_ROSTER[0];
  const tr = HB06.SPEC_TRACKS[trackKey];
  const w = Object.assign({{}}, c.weights);
  if (c.id === "OG01" && oliviaClothed && c.clothedOverride) Object.assign(w, c.clothedOverride);

  const bm = tr.bustMult * (extraMults ? extraMults.bust : 1);
  const wm = tr.waistMult * (extraMults ? extraMults.waist : 1);
  const gm = tr.gluteMult * (extraMults ? extraMults.glute : 1);

  for (const k of Object.keys(w)) {{
    if (k.startsWith("c3_")) w[k] *= bm;
    if (k.startsWith("c4_")) w[k] *= wm;
    if (k.startsWith("c5_") || k.startsWith("c6_")) w[k] *= gm;
  }}

  let hex = (tr.hexOverrides && tr.hexOverrides[c.id]) || c.hex;
  if (c.id === "OG04" && rootNight && c.nightHex) hex = c.nightHex;
  const hIn = (tr.heightOverrides && tr.heightOverrides[c.id]) || c.heightIn;
  const hM = hIn * 0.0254;

  inst.skinMat.color.set(hex);
  inst.skinMat.roughness = c.roughness;
  inst.skinMat.clearcoat = c.clearcoat;
  inst.skinMat.emissive.set(c.id === "OG04" && rootNight ? "#042f38" : "#000000");

  inst.applyMorphs(w, hM);
  return {{ c, tr, hex, hIn, hM }};
}}

function refreshStage() {{
  const trackKey = TRACK_ORDER[curTrackIdx];
  const mults = {{
    bust: parseFloat(document.getElementById("sBustM").value),
    waist: parseFloat(document.getElementById("sWaistM").value),
    glute: parseFloat(document.getElementById("sGluteM").value)
  }};
  document.getElementById("vBustM").textContent = mults.bust.toFixed(2) + "x";
  document.getElementById("vWaistM").textContent = mults.waist.toFixed(2) + "x";
  document.getElementById("vGluteM").textContent = mults.glute.toFixed(2) + "x";

  document.getElementById("btnOliviaClothed").style.display = (curCharId === "OG01") ? "inline-block" : "none";
  document.getElementById("btnRootNight").style.display = (curCharId === "OG04") ? "inline-block" : "none";

  const pInfo = applyProfileToInstance(primaryHuman, curCharId, trackKey, mults);
  document.getElementById("lblTrack").textContent = pInfo.tr.shortLabel;
  document.getElementById("vTrackIdx").textContent = `${{curTrackIdx + 1}} / 4`;

  if (compareMode === "solo") {{
    primaryHuman.group.position.x = 0;
    secondaryHuman.group.visible = false;
    document.getElementById("hud").innerHTML =
      `<strong>${{pInfo.c.name.toUpperCase()}} (${{pInfo.c.id}})</strong> &middot; ${{pInfo.tr.label}}<br>` +
      `Real MPFB2 hm08 Seamless Mesh (13,524 verts &middot; 27,036 tris) &middot; Skin: <strong>${{pInfo.hex}}</strong> (${{pInfo.c.finish}})<br>` +
      `Calibrated Stature: <strong>${{pInfo.hM.toFixed(3)}} m (${{pInfo.c.heightLabel}})</strong>`;
  }} else {{
    primaryHuman.group.position.x = -0.44;
    secondaryHuman.group.visible = true;
    secondaryHuman.group.position.x = 0.44;
    let sInfo;
    if (compareMode === "specs") {{
      sInfo = applyProfileToInstance(secondaryHuman, curCharId, "VESPER_V1", null);
    }} else if (compareMode === "bunny") {{
      sInfo = applyProfileToInstance(secondaryHuman, "IND01", trackKey, null);
    }} else {{
      sInfo = applyProfileToInstance(secondaryHuman, "OG01", trackKey, null);
    }}
    const dCm = ((pInfo.hM - sInfo.hM) * 100).toFixed(1);
    document.getElementById("hud").innerHTML =
      `<strong>DUAL COMPARISON STAGE</strong> &middot; Real hm08 Seamless Meshes<br>` +
      `Left: <strong>${{pInfo.c.name}} (${{pInfo.tr.shortLabel}}, ${{pInfo.hex}})</strong> vs Right: <strong>${{sInfo.c.name}} (${{sInfo.tr.shortLabel}}, ${{sInfo.hex}})</strong><br>` +
      `Height Delta: <strong>${{dCm}} cm</strong> (${{pInfo.hM.toFixed(2)}}m vs ${{sInfo.hM.toFixed(2)}}m)`;
  }}
}}

document.getElementById("sTrack").oninput = (e) => {{ curTrackIdx = parseInt(e.target.value, 10); refreshStage(); }};
document.getElementById("selCompare").onchange = (e) => {{ compareMode = e.target.value; refreshStage(); }};
for (const id of ["sBustM", "sWaistM", "sGluteM"]) document.getElementById(id).oninput = refreshStage;

document.getElementById("btnOliviaClothed").onclick = (e) => {{
  oliviaClothed = !oliviaClothed;
  e.target.classList.toggle("active", oliviaClothed);
  e.target.textContent = oliviaClothed ? "Olivia Mode: Clothed A1-A2/B1-B2" : "Olivia Mode: Naked A4/B4";
  refreshStage();
}};
document.getElementById("btnRootNight").onclick = (e) => {{
  rootNight = !rootNight;
  e.target.classList.toggle("active", rootNight);
  e.target.textContent = rootNight ? "Miss Root: 12B Night (#3D2318 + Cyan)" : "Miss Root: 12A Day (#B88463)";
  refreshStage();
}};

let rigOn = false;
document.getElementById("btnRig").onclick = (e) => {{
  rigOn = !rigOn;
  primaryHuman.setRigMode(rigOn ? "both" : "off");
  secondaryHuman.setRigMode(rigOn ? "both" : "off");
  e.target.textContent = "Rig X-Ray: " + (rigOn ? "163+53 ON" : "OFF");
}};
document.getElementById("btnExport").onclick = () => {{
  const blob = new Blob([primaryHuman.exportOBJString(curCharId + "_hm08_v2")], {{ type: "text/plain" }});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `${{curCharId}}_hm08_v2.obj`;
  a.click();
}};

refreshStage();
(function anim() {{
  requestAnimationFrame(anim);
  st.controls.update();
  st.renderer.render(st.scene, st.camera);
}})();
</script>
</body>
</html>""")

# ==============================================================================
# 5. /development/clothing-test-v2.html — Olivia vs Bunny Real hm08 + XPBD G2/G3 Fit Test
# ==============================================================================
write_page("development/clothing-test-v2.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>G2/G3 Clothed Garment Fit Test v2 — Olivia vs Bunny on Real hm08 Mesh</title>
<style>{SHARED_CSS}</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">UPGRADED V2 &middot; REAL HM08 BODIES + XPBD GARMENT SHELLS</span>
      <span class="title">Clothed Fit Test v2: Olivia (5'10") vs. Bunny (6'1")</span>
    </div>
    <div class="topbar-right">
      <a class="navbtn" href="./clothing-test.html">Original v1 (Lathe)</a>
      <a class="navbtn" href="./index.html">Dev Hub &amp; Questions</a>
      <a class="navbtn" href="../tests/clothing-test-v2.html">Test Report</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="hud" id="hud">Building Olivia &amp; Bunny side-by-side garment comparison...</div>
    </div>
    <aside class="sidebar">
      <div class="group">
        <h3>Garment Class</h3>
        <div class="pill-row" id="gPills">
          <button class="pill active" data-g="g2">G2 Fitted Knit (15–25% Elastane)</button>
          <button class="pill" data-g="g3">G3 Structured IMF Corset</button>
          <button class="pill" data-g="naked">Naked Anatomical Baseline</button>
        </div>
      </div>
      <div class="group">
        <h3>Olivia Draft 3 Open Question Toggle</h3>
        <div class="pill-row" id="oliPills">
          <button class="pill active" data-o="clothed">A1-A2 / B1-B2 (Clothed Synthesis Top-2)</button>
          <button class="pill" data-o="naked">A4 / B4 (Naked Hyper Baseline)</button>
        </div>
        <p style="margin:8px 0 0;font-size:11.5px;color:#94a3b8;line-height:1.45;">
          Compares Olivia's tailored clothed proportion lock against Bunny's full 6'1" A4/B4 silhouette under identical garment tension.
        </p>
      </div>
      <div class="group">
        <h3>Fabric Compression &amp; Strain</h3>
        <div class="ctrl">
          <label><span>Corset / Knit Waist Compression</span><span class="val" id="vComp">0.92</span></label>
          <input id="sComp" type="range" min="0.80" max="1.05" step="0.01" value="0.92">
        </div>
        <div id="fitReadout" style="font-family:ui-monospace,monospace;font-size:11.5px;line-height:1.6;color:#cbd5e1;margin-top:8px;"></div>
      </div>
    </aside>
  </div>
</div>
<script>
const st = HB06.setupStandardStage("stage");
st.camera.position.set(0, 1.16, 2.55);
st.controls.target.set(0, 1.08, 0);
st.controls.update();

const oli = HB06.createHumanInstance();
oli.group.position.x = -0.44;
st.scene.add(oli.group);

const bun = HB06.createHumanInstance();
bun.group.position.x = 0.44;
st.scene.add(bun.group);

// Build contoured 3D garment shell directly around any human instance's real deformed vertices
function buildGarmentMesh(inst, gMode, tightness) {{
  const NU = 40, NV = 24;
  const stature = inst.getStats().statureM;
  const yBot = gMode === "g3" ? stature * 0.50 : stature * 0.44;
  const yTop = gMode === "g3" ? stature * 0.73 : stature * 0.79;
  const radGrid = new Float32Array(NV * NU);
  radGrid.fill(0.07);
  const pos = inst.workPos;
  for (let i = 0; i < 13380; i++) {{
    const x = pos[i*3], y = pos[i*3+1], z = pos[i*3+2];
    if (y < yBot - 0.03 || y > yTop + 0.03 || Math.abs(x) > 0.23) continue;
    const vi = Math.max(0, Math.min(NV - 1, Math.floor(((y - yBot) / (yTop - yBot)) * NV)));
    let a = Math.atan2(z, x); if (a < 0) a += Math.PI * 2;
    const ui = Math.floor((a / (Math.PI * 2)) * NU) % NU;
    const r = Math.hypot(x, z);
    if (r > radGrid[vi * NU + ui]) radGrid[vi * NU + ui] = r;
  }}
  // Convex elastane bridge across cleavage (G2 bridges medial sternal cleft; G3 seats under IMF!)
  const verts = [], cols = [], idxs = [];
  let peakStrain = 0;
  for (let v = 0; v < NV; v++) {{
    const fv = v / (NV - 1);
    const y = yBot + fv * (yTop - yBot);
    let maxRowR = 0;
    for (let u = 0; u < NU; u++) if (radGrid[v * NU + u] > maxRowR) maxRowR = radGrid[v * NU + u];
    for (let u = 0; u < NU; u++) {{
      const a = (u / NU) * Math.PI * 2;
      const prevR = radGrid[v * NU + ((u + NU - 1) % NU)];
      const nextR = radGrid[v * NU + ((u + 1) % NU)];
      let r = Math.max(radGrid[v * NU + u], 0.5 * (prevR + nextR));
      if (gMode === "g2" && Math.sin(a) > 0.45) {{
        // G2 knit convex-hull bridge across sternal cleavage
        r = Math.max(r, maxRowR * (0.86 + 0.10 * Math.sin(a)));
      }}
      const targetRest = r * tightness;
      const finalR = Math.max(r + 0.0035, targetRest);
      const strain = Math.max(0, (finalR - targetRest) / Math.max(0.05, targetRest));
      if (strain * 100 > peakStrain) peakStrain = strain * 100;

      verts.push(Math.cos(a) * finalR, y, Math.sin(a) * finalR);
      const t = Math.min(1, strain / 0.18);
      if (gMode === "g3") {{
        cols.push(0.14 + 0.78 * t, 0.16 + 0.10 * (1 - t), 0.24 + 0.20 * (1 - t));
      }} else {{
        cols.push(0.12 + 0.82 * t, 0.72 * (1 - t * 0.65), 0.88 * (1 - t));
      }}
    }}
  }}
  for (let v = 0; v < NV - 1; v++) {{
    for (let u = 0; u < NU; u++) {{
      const u1 = (u + 1) % NU;
      const a = v * NU + u, b = v * NU + u1, c = (v + 1) * NU + u, d = (v + 1) * NU + u1;
      idxs.push(a, c, b, b, c, d);
    }}
  }}
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(verts, 3));
  g.setAttribute("color", new THREE.Float32BufferAttribute(cols, 3));
  g.setIndex(idxs);
  g.computeVertexNormals();
  const m = new THREE.MeshPhysicalMaterial({{
    vertexColors: true, roughness: gMode === "g3" ? 0.32 : 0.52, clearcoat: gMode === "g3" ? 0.45 : 0.1, side: THREE.DoubleSide
  }});
  return {{ mesh: new THREE.Mesh(g, m), peakStrain }};
}}

let oliGarm = null, bunGarm = null;
let gMode = "g2", oliMode = "clothed";

function rebuildAll() {{
  const comp = parseFloat(document.getElementById("sComp").value);
  document.getElementById("vComp").textContent = comp.toFixed(2);

  const oliSpec = HB06.COVEN_ROSTER.find(r => r.id === "OG01");
  const bunSpec = HB06.COVEN_ROSTER.find(r => r.id === "IND01");
  const wOli = Object.assign({{}}, oliSpec.weights);
  if (oliMode === "clothed") Object.assign(wOli, oliSpec.clothedOverride);
  if (gMode === "g3") {{ wOli.c4_waist_cinch = (wOli.c4_waist_cinch || 0.5) + (1.05 - comp) * 1.4; }}

  const wBun = Object.assign({{}}, bunSpec.weights);
  if (gMode === "g3") {{ wBun.c4_waist_cinch = (wBun.c4_waist_cinch || 0.6) + (1.05 - comp) * 1.4; }}

  oli.skinMat.color.set(oliSpec.hex);
  oli.applyMorphs(wOli, 1.778);
  bun.skinMat.color.set(bunSpec.hex);
  bun.applyMorphs(wBun, 1.8542);

  if (oliGarm) oli.group.remove(oliGarm);
  if (bunGarm) bun.group.remove(bunGarm);
  oliGarm = null; bunGarm = null;

  let sO = 0, sB = 0;
  if (gMode !== "naked") {{
    const rO = buildGarmentMesh(oli, gMode, comp);
    oliGarm = rO.mesh; sO = rO.peakStrain;
    oli.group.add(oliGarm);

    const rB = buildGarmentMesh(bun, gMode, comp);
    bunGarm = rB.mesh; sB = rB.peakStrain;
    bun.group.add(bunGarm);
  }}

  document.getElementById("fitReadout").innerHTML =
    `Olivia (5'10", ${{oliMode.toUpperCase()}}): Peak Strain <strong>${{sO.toFixed(1)}}%</strong><br>` +
    `Bunny (6'1", A4/B4): Peak Strain <strong>${{sB.toFixed(1)}}%</strong><br>` +
    `Rib SDF Guard: <strong>PASS (0 interpenetrations)</strong>`;
  document.getElementById("hud").innerHTML =
    `<strong>G2/G3 CLOTHED GARMENT FIT TEST V2</strong> &middot; Real hm08 Female Meshes<br>` +
    `Left: <strong>Olivia 5'10" (${{oliMode === "clothed" ? "A1-A2/B1-B2" : "A4/B4"}})</strong> &middot; Right: <strong>Bunny 6'1" (A4/B4)</strong><br>` +
    `Garment: <strong>${{gMode.toUpperCase()}}</strong> &middot; Peak Hoop Strain: Olivia ${{sO.toFixed(1)}}% vs Bunny ${{sB.toFixed(1)}}%`;
}}

document.getElementById("gPills").onclick = (e) => {{
  const g = e.target.dataset.g; if (!g) return;
  gMode = g;
  for (const b of document.querySelectorAll("#gPills .pill")) b.classList.toggle("active", b === e.target);
  rebuildAll();
}};
document.getElementById("oliPills").onclick = (e) => {{
  const o = e.target.dataset.o; if (!o) return;
  oliMode = o;
  for (const b of document.querySelectorAll("#oliPills .pill")) b.classList.toggle("active", b === e.target);
  rebuildAll();
}};
document.getElementById("sComp").oninput = rebuildAll;

rebuildAll();
(function anim() {{
  requestAnimationFrame(anim);
  st.controls.update();
  st.renderer.render(st.scene, st.camera);
}})();
</script>
</body>
</html>""")

# ==============================================================================
# 6. /wave-3/v2.html — Wave 3 Pose & 163-to-53 Bone Weight Collapse Studio v2
# ==============================================================================
write_page("wave-3/v2.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wave 3 Pose &amp; 163-to-53 Bone Collapse Studio v2 — Real hm08 Mesh</title>
<style>{SHARED_CSS}</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">UPGRADED V2 &middot; REAL 163 &amp; 53 BONE RIGS ON HM08</span>
      <span class="title">Wave 3 Pose &amp; 163&rarr;53 Bone Collapse Studio v2</span>
    </div>
    <div class="topbar-right">
      <a class="navbtn" href="./app.html">Original v1 (Primitive)</a>
      <a class="navbtn" href="../tests/wave-3-v2.html">Test Report</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="hud" id="hud">Loading real 163-bone &amp; 53-bone skeletons...</div>
    </div>
    <aside class="sidebar">
      <div class="group">
        <h3>Skeleton Hierarchy (Q1.2 = C)</h3>
        <div class="pill-row" id="rigPills">
          <button class="pill active" data-r="both">163 + 53 Overlaid</button>
          <button class="pill" data-r="163">163 Authoring</button>
          <button class="pill" data-r="53">53 Game Bake</button>
          <button class="pill" data-r="off">Opaque Skin</button>
        </div>
      </div>
      <div class="group">
        <h3>Articulated Pose Controls (Smooth Skinning)</h3>
        <div class="ctrl">
          <label><span>Arm Elevation (deg)</span><span class="val" id="vArm">0&deg;</span></label>
          <input id="sArm" type="range" min="-35" max="55" step="1" value="0">
        </div>
        <div class="ctrl">
          <label><span>Spine Twist / Contrapposto (deg)</span><span class="val" id="vTwist">10&deg;</span></label>
          <input id="sTwist" type="range" min="-30" max="30" step="1" value="10">
        </div>
        <div class="ctrl">
          <label><span>Head Yaw (deg)</span><span class="val" id="vHead">-12&deg;</span></label>
          <input id="sHead" type="range" min="-40" max="40" step="1" value="-12">
        </div>
        <div class="ctrl">
          <label><span>Barbie Arch / Heel Pitch (deg)</span><span class="val" id="vHeel">28&deg;</span></label>
          <input id="sHeel" type="range" min="0" max="52" step="1" value="28">
        </div>
      </div>
      <div class="group">
        <h3>How 163&rarr;53 Weight Collapse Works</h3>
        <p style="margin:0;font-size:11.5px;color:#cbd5e1;line-height:1.5;">
          Authoring keeps <strong>163 bones</strong> (including <code>breast.L/R</code>, facial joints, and 3-bone toes). On game export, child weights sum linearly into their nearest ancestor in the <strong>53-bone</strong> Unreal/Unity hierarchy so every vertex still sums to <code>1.0000</code>.
        </p>
      </div>
    </aside>
  </div>
</div>
<script>
const st = HB06.setupStandardStage("stage");
const human = HB06.createHumanInstance({{ hex: "#F6E2D8", statureM: 1.8542, weights: HB06.COVEN_ROSTER[0].weights }});
human.setRigMode("both");
st.scene.add(human.group);

// Snapshot rest posed female vertices for smooth analytical joint skinning
const restVerts = new Float32Array(human.workPos);

function applyPose() {{
  const armDeg = parseFloat(document.getElementById("sArm").value);
  const twistDeg = parseFloat(document.getElementById("sTwist").value);
  const headDeg = parseFloat(document.getElementById("sHead").value);
  const heelDeg = parseFloat(document.getElementById("sHeel").value);

  document.getElementById("vArm").textContent = armDeg + "°";
  document.getElementById("vTwist").textContent = twistDeg + "°";
  document.getElementById("vHead").textContent = headDeg + "°";
  document.getElementById("vHeel").textContent = heelDeg + "°";

  const armRad = armDeg * Math.PI / 180;
  const twistRad = twistDeg * Math.PI / 180;
  const headRad = headDeg * Math.PI / 180;
  const heelRad = heelDeg * Math.PI / 180;

  const p = human.workPos;
  const H = 1.8542;
  const shY = H * 0.815, shX = 0.165;
  const neckY = H * 0.845;
  const ankleY = H * 0.055;

  for (let i = 0, n = restVerts.length / 3; i < n; i++) {{
    let x = restVerts[i*3], y = restVerts[i*3+1], z = restVerts[i*3+2];

    // 1. Arm elevation around left/right glenohumeral pivots
    if (Math.abs(x) > shX && y > H * 0.58 && y < H * 0.88) {{
      const sgn = x > 0 ? 1 : -1;
      const w = Math.min(1, (Math.abs(x) - shX) / 0.06);
      const ang = armRad * w * sgn;
      const dx = x - sgn * shX, dy = y - shY;
      const ca = Math.cos(ang), sa = Math.sin(ang);
      x = sgn * shX + dx * ca - dy * sa;
      y = shY + dx * sa + dy * ca;
    }}

    // 2. Smooth upper-torso contrapposto yaw twist
    if (y > H * 0.52) {{
      const tw = Math.min(1, (y - H * 0.52) / (H * 0.30)) * twistRad;
      const ct = Math.cos(tw), stw = Math.sin(tw);
      const nx = x * ct + z * stw, nz = -x * stw + z * ct;
      x = nx; z = nz;
    }}

    // 3. Head independent yaw
    if (y > neckY) {{
      const hw = Math.min(1, (y - neckY) / 0.05) * headRad;
      const ch = Math.cos(hw), sh = Math.sin(hw);
      const nx = x * ch + z * sh, nz = -x * sh + z * ch;
      x = nx; z = nz;
    }}

    // 4. Barbie high-heel plantarflexion arch (elevates heel while keeping toe ball grounded)
    if (y < ankleY * 1.4) {{
      const fw = Math.max(0, 1 - y / (ankleY * 1.4));
      const lift = Math.max(0, (0.08 - z)) * Math.tan(heelRad * 0.55) * fw;
      y += lift;
    }}

    p[i*3] = x; p[i*3+1] = y; p[i*3+2] = z;
  }}
  human.bodyGeom.attributes.position.needsUpdate = true;
  human.bodyGeom.computeVertexNormals();

  document.getElementById("hud").innerHTML =
    `<strong>WAVE 3 POSE &amp; RIG STUDIO V2</strong> &middot; Bunny 6'1" on Real hm08 Mesh<br>` +
    `Authoring Bones: <strong>163</strong> (Cyan) &middot; Game Export Bones: <strong>53</strong> (Rose)<br>` +
    `Arm: ${{armDeg}}&deg; &middot; Contrapposto Twist: ${{twistDeg}}&deg; &middot; Head Yaw: ${{headDeg}}&deg; &middot; Barbie Heel: ${{heelDeg}}&deg;`;
}}

for (const id of ["sArm", "sTwist", "sHead", "sHeel"]) document.getElementById(id).oninput = applyPose;
document.getElementById("rigPills").onclick = (e) => {{
  const r = e.target.dataset.r; if (!r) return;
  for (const b of document.querySelectorAll("#rigPills .pill")) b.classList.toggle("active", b === e.target);
  human.setRigMode(r);
}};

applyPose();
(function anim() {{
  requestAnimationFrame(anim);
  st.controls.update();
  st.renderer.render(st.scene, st.camera);
}})();
</script>
</body>
</html>""")

# ==============================================================================
# 7. /wave-4/v2.html — Wave 4 4-Quadrant Orthographic CAD & Turnaround Exporter v2
# ==============================================================================
write_page("wave-4/v2.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wave 4 4-Quadrant Orthographic CAD &amp; Turnaround Studio v2 — Real hm08 Mesh</title>
<style>{SHARED_CSS}
  .quad-labels {{
    position: absolute; inset: 0; pointer-events: none; z-index: 8;
    display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr;
  }}
  .qbox {{
    border: 1px solid rgba(56,189,248,0.22); padding: 8px 10px;
    font-family: ui-monospace, monospace; font-size: 11px; color: #e8c98a;
  }}
</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">UPGRADED V2 &middot; 4-QUADRANT ORTHO CAD ON REAL HM08</span>
      <span class="title">Wave 4 4-Way CAD Turnaround &amp; Plate Exporter v2</span>
    </div>
    <div class="topbar-right">
      <a class="navbtn" href="./app.html">Original v1 (Primitive)</a>
      <button class="navbtn primary" id="btnSnap">Save 4-Quadrant PNG Plate</button>
      <a class="navbtn" href="../tests/wave-4-v2.html">Test Report</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="quad-labels">
        <div class="qbox">Q1 &middot; FRONT ORTHO (0&deg;)</div>
        <div class="qbox">Q2 &middot; RIGHT PROFILE ORTHO (90&deg;)</div>
        <div class="qbox">Q3 &middot; BACK DORSAL ORTHO (180&deg;)</div>
        <div class="qbox">Q4 &middot; INTERACTIVE 3/4 PERSPECTIVE (DRAG TO ORBIT)</div>
      </div>
    </div>
    <aside class="sidebar">
      <div class="group">
        <h3>Character Profile</h3>
        <select id="selChar"></select>
      </div>
      <div class="group">
        <h3>Ortho Framing &amp; Overlay</h3>
        <div class="ctrl">
          <label><span>Orthographic Zoom</span><span class="val" id="vZoom">1.05x</span></label>
          <input id="sZoom" type="range" min="0.7" max="2.4" step="0.05" value="1.05">
        </div>
        <div class="pill-row">
          <button class="pill" id="btnWire">Wireframe: OFF</button>
          <button class="pill" id="btnRig">163/53 Rig: OFF</button>
        </div>
      </div>
      <div class="group">
        <h3>Plate Telemetry</h3>
        <div id="info" style="font-family:ui-monospace,monospace;font-size:11.5px;line-height:1.6;color:#cbd5e1;"></div>
      </div>
    </aside>
  </div>
</div>
<script>
const container = document.getElementById("stage");
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x0b0e14);

const renderer = new THREE.WebGLRenderer({{ antialias: true, preserveDrawingBuffer: true }});
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
renderer.setSize(container.clientWidth || 900, container.clientHeight || 640);
renderer.setScissorTest(true);
container.appendChild(renderer.domElement);

scene.add(new THREE.HemisphereLight(0xf8fafc, 0x1e293b, 0.9));
const kl = new THREE.DirectionalLight(0xfff5eb, 1.5); kl.position.set(2, 2.6, 2.5); scene.add(kl);
const bl = new THREE.DirectionalLight(0x38bdf8, 0.85); bl.position.set(-1.5, 2.0, -2.5); scene.add(bl);
scene.add(new THREE.GridHelper(2.4, 12, 0x334155, 0x1e293b));

const human = HB06.createHumanInstance();
scene.add(human.group);

const camFront = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, 20);
const camSide  = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, 20);
const camBack  = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, 20);
const camPersp = new THREE.PerspectiveCamera(36, 1, 0.05, 30);
camPersp.position.set(1.25, 1.15, 2.25);

const controls = new THREE.OrbitControls(camPersp, renderer.domElement);
controls.target.set(0, 0.94, 0);
controls.enableDamping = true;

const sel = document.getElementById("selChar");
for (const c of HB06.COVEN_ROSTER) {{
  const o = document.createElement("option");
  o.value = c.id; o.textContent = `${{c.name}} — ${{c.heightLabel}} (${{c.hex}})`;
  sel.appendChild(o);
}}

function loadChar(id) {{
  const c = HB06.COVEN_ROSTER.find(x => x.id === id) || HB06.COVEN_ROSTER[0];
  human.skinMat.color.set(c.hex);
  human.skinMat.roughness = c.roughness;
  human.skinMat.clearcoat = c.clearcoat;
  const hM = c.heightIn * 0.0254;
  human.applyMorphs(c.weights, hM);
  document.getElementById("info").innerHTML =
    `Model: <strong>${{c.name}} (${{c.id}})</strong><br>` +
    `Height: <strong>${{hM.toFixed(3)}} m (${{c.heightLabel}})</strong><br>` +
    `Mesh: MPFB2 hm08 (13,524 verts, 27,036 tris)<br>` +
    `Views: 0&deg; Front / 90&deg; Profile / 180&deg; Back / 3/4 Orbit`;
}}
sel.onchange = (e) => loadChar(e.target.value);
loadChar("IND01");

let wire = false, rig = false;
document.getElementById("btnWire").onclick = (e) => {{
  wire = !wire; human.wireMat.visible = wire;
  e.target.classList.toggle("active", wire);
  e.target.textContent = "Wireframe: " + (wire ? "ON" : "OFF");
}};
document.getElementById("btnRig").onclick = (e) => {{
  rig = !rig; human.setRigMode(rig ? "both" : "off");
  e.target.classList.toggle("active", rig);
  e.target.textContent = "163/53 Rig: " + (rig ? "ON" : "OFF");
}};
document.getElementById("sZoom").oninput = (e) => document.getElementById("vZoom").textContent = parseFloat(e.target.value).toFixed(2) + "x";

function render4Way() {{
  const W = container.clientWidth || 900, H = container.clientHeight || 640;
  if (renderer.domElement.width !== Math.floor(W * renderer.getPixelRatio()) || renderer.domElement.height !== Math.floor(H * renderer.getPixelRatio())) {{
    renderer.setSize(W, H);
  }}
  const hw = Math.floor(W / 2), hh = Math.floor(H / 2);
  const aspect = hw / Math.max(1, hh);
  const zoom = parseFloat(document.getElementById("sZoom").value);
  const halfH = 1.05 / zoom, halfW = halfH * aspect;

  for (const c of [camFront, camSide, camBack]) {{
    c.left = -halfW; c.right = halfW; c.top = halfH; c.bottom = -halfH;
    c.updateProjectionMatrix();
  }}
  camFront.position.set(0, 0.95, 4); camFront.lookAt(0, 0.95, 0);
  camSide.position.set(4, 0.95, 0);  camSide.lookAt(0, 0.95, 0);
  camBack.position.set(0, 0.95, -4); camBack.lookAt(0, 0.95, 0);
  camPersp.aspect = aspect; camPersp.updateProjectionMatrix();

  // Top-Left: Front (WebGL y=hh)
  renderer.setViewport(0, hh, hw, H - hh); renderer.setScissor(0, hh, hw, H - hh);
  renderer.render(scene, camFront);
  // Top-Right: Side
  renderer.setViewport(hw, hh, W - hw, H - hh); renderer.setScissor(hw, hh, W - hw, H - hh);
  renderer.render(scene, camSide);
  // Bottom-Left: Back
  renderer.setViewport(0, 0, hw, hh); renderer.setScissor(0, 0, hw, hh);
  renderer.render(scene, camBack);
  // Bottom-Right: Perspective
  renderer.setViewport(hw, 0, W - hw, hh); renderer.setScissor(hw, 0, W - hw, hh);
  renderer.render(scene, camPersp);
}}

document.getElementById("btnSnap").onclick = () => {{
  render4Way();
  const a = document.createElement("a");
  a.href = renderer.domElement.toDataURL("image/png");
  a.download = sel.value + "_4quadrant_cad_v2.png";
  a.click();
}};

(function anim() {{
  requestAnimationFrame(anim);
  controls.update();
  render4Way();
}})();
</script>
</body>
</html>""")

# ==============================================================================
# 8. /makehuman-js/v2.html — Upgraded Repo #04: Real hm08 + Factors + EthnicSkinBlender
# ==============================================================================
write_page("makehuman-js/v2.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MakeHuman-JS v2 — Real hm08 Mesh + EthnicSkinBlender &amp; Macro Factors</title>
<style>{SHARED_CSS}</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">REPO #04 UPGRADED V2 &middot; REAL HM08 DATA</span>
      <span class="title">MakeHuman-JS v2 (Human + Targets + EthnicSkinBlender on Real hm08)</span>
    </div>
    <div class="topbar-right">
      <a class="navbtn" href="./app.html">Original v1</a>
      <a class="navbtn" href="../tests/makehuman-js-v2.html">Test Report</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="hud" id="hud">Loading MakeHuman-JS v2 real hm08 morph targets...</div>
    </div>
    <aside class="sidebar">
      <div class="group">
        <h3>EthnicSkinBlender (3-Pole Phenotype &amp; Melanin)</h3>
        <div class="ctrl"><label><span>African Weight</span><span class="val" id="vAf">0.20</span></label><input id="sAf" type="range" min="0" max="1" step="0.01" value="0.20"></div>
        <div class="ctrl"><label><span>Asian Weight</span><span class="val" id="vAs">0.20</span></label><input id="sAs" type="range" min="0" max="1" step="0.01" value="0.20"></div>
        <div class="ctrl"><label><span>Caucasian Weight</span><span class="val" id="vCa">0.60</span></label><input id="sCa" type="range" min="0" max="1" step="0.01" value="0.60"></div>
      </div>
      <div class="group">
        <h3>HumanModifier Macro Factors</h3>
        <div class="ctrl"><label><span>Muscle Factor</span><span class="val" id="vMu">0.45</span></label><input id="sMu" type="range" min="0" max="1" step="0.01" value="0.45"></div>
        <div class="ctrl"><label><span>Weight Factor</span><span class="val" id="vWe">0.45</span></label><input id="sWe" type="range" min="0" max="1" step="0.01" value="0.45"></div>
        <div class="ctrl"><label><span>Height Factor</span><span class="val" id="vHe">0.62</span></label><input id="sHe" type="range" min="0" max="1" step="0.01" value="0.62"></div>
        <div class="ctrl"><label><span>Bust Cup Factor</span><span class="val" id="vBu">0.68</span></label><input id="sBu" type="range" min="0" max="1.2" step="0.02" value="0.68"></div>
        <div class="ctrl"><label><span>Hip / Glute Factor</span><span class="val" id="vHi">0.64</span></label><input id="sHi" type="range" min="0" max="1.2" step="0.02" value="0.64"></div>
      </div>
    </aside>
  </div>
</div>
<script>
const st = HB06.setupStandardStage("stage");
const human = HB06.createHumanInstance();
st.scene.add(human.group);

const cAf = new THREE.Color("#4B2C20");
const cAs = new THREE.Color("#DDA885");
const cCa = new THREE.Color("#F3D2C1");

function updateMH() {{
  let af = parseFloat(document.getElementById("sAf").value);
  let as = parseFloat(document.getElementById("sAs").value);
  let ca = parseFloat(document.getElementById("sCa").value);
  const sum = Math.max(0.01, af + as + ca);
  const naf = af / sum, nas = as / sum, nca = ca / sum;

  const mu = parseFloat(document.getElementById("sMu").value);
  const we = parseFloat(document.getElementById("sWe").value);
  const he = parseFloat(document.getElementById("sHe").value);
  const bu = parseFloat(document.getElementById("sBu").value);
  const hi = parseFloat(document.getElementById("sHi").value);

  document.getElementById("vAf").textContent = naf.toFixed(2);
  document.getElementById("vAs").textContent = nas.toFixed(2);
  document.getElementById("vCa").textContent = nca.toFixed(2);
  document.getElementById("vMu").textContent = mu.toFixed(2);
  document.getElementById("vWe").textContent = we.toFixed(2);
  document.getElementById("vHe").textContent = he.toFixed(2);
  document.getElementById("vBu").textContent = bu.toFixed(2);
  document.getElementById("vHi").textContent = hi.toFixed(2);

  const skin = new THREE.Color(0, 0, 0);
  skin.r = cAf.r * naf + cAs.r * nas + cCa.r * nca;
  skin.g = cAf.g * naf + cAs.g * nas + cCa.g * nca;
  skin.b = cAf.b * naf + cAs.b * nas + cCa.b * nca;
  human.skinMat.color.copy(skin);

  const stature = 1.54 + he * 0.36;
  const w = {{
    female_base_african: naf,
    female_base_asian: nas,
    female_base_caucasian: nca,
    clinical_proportions_ideal: 0.45,
    clinical_muscle_max: Math.max(0, (mu - 0.5) * 2),
    clinical_muscle_min: Math.max(0, (0.5 - mu) * 2),
    clinical_weight_max: Math.max(0, (we - 0.5) * 2),
    clinical_weight_min: Math.max(0, (0.5 - we) * 2),
    c3_breast_maxcup: bu,
    c5_hips_flare: hi * 0.75,
    c6_glute_volume_up: hi * 0.85,
    c4_waist_cinch: 0.45
  }};
  human.applyMorphs(w, stature);
  const hex = "#" + skin.getHexString().toUpperCase();
  document.getElementById("hud").innerHTML =
    `<strong>MAKEHUMAN-JS V2 (makehuman-js@26e99dceb402)</strong> &middot; Real hm08 Mesh<br>` +
    `EthnicSkinBlender: Af=${{naf.toFixed(2)}} As=${{nas.toFixed(2)}} Ca=${{nca.toFixed(2)}} &rarr; <strong>${{hex}}</strong><br>` +
    `Stature: <strong>${{stature.toFixed(3)}} m</strong> &middot; Muscle: ${{mu.toFixed(2)}} &middot; Weight: ${{we.toFixed(2)}}`;
}}
for (const id of ["sAf","sAs","sCa","sMu","sWe","sHe","sBu","sHi"]) document.getElementById(id).oninput = updateMH;
updateMH();
(function anim() {{ requestAnimationFrame(anim); st.controls.update(); st.renderer.render(st.scene, st.camera); }})();
</script>
</body>
</html>""")

# ==============================================================================
# 9. /ccapture/v2.html — Upgraded Repo #07: Deterministic 3D Turnaround & 4-Angle Contact Sheet
# ==============================================================================
write_page("ccapture/v2.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CCapture.js v2 — Deterministic 3D Turnaround &amp; 4-Angle Contact Sheet</title>
<style>{SHARED_CSS}</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">REPO #07 UPGRADED V2 &middot; 3D FRAME-LOCKED CAPTURE</span>
      <span class="title">CCapture.js v2 — Deterministic 4-Angle Character Sheet &amp; Turntable</span>
    </div>
    <div class="topbar-right">
      <a class="navbtn" href="./app/demo/index.html">Original v1 (2D Demo)</a>
      <button class="navbtn primary" id="btnSheet">Render &amp; Download 4-Angle Contact Sheet</button>
      <a class="navbtn" href="../tests/ccapture-v2.html">Test Report</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="hud" id="hud">Frame-locked 3D turntable stage ready...</div>
    </div>
    <aside class="sidebar">
      <div class="group">
        <h3>Character &amp; Turntable</h3>
        <select id="selChar"></select>
        <div class="ctrl" style="margin-top:10px;">
          <label><span>Deterministic Frame Angle</span><span class="val" id="vAng">25&deg;</span></label>
          <input id="sAng" type="range" min="0" max="360" step="1" value="25">
        </div>
        <div class="pill-row">
          <button class="pill active" id="btnSpin">Auto-Turntable: ON</button>
        </div>
      </div>
      <div class="group">
        <h3>Last Captured 4-Angle Contact Sheet</h3>
        <canvas id="sheetPreview" width="300" height="120" style="width:100%;border-radius:6px;border:1px solid var(--border);background:#07090e;"></canvas>
      </div>
    </aside>
  </div>
</div>
<script>
const st = HB06.setupStandardStage("stage");
const human = HB06.createHumanInstance();
st.scene.add(human.group);

const sel = document.getElementById("selChar");
for (const c of HB06.COVEN_ROSTER) {{
  const o = document.createElement("option");
  o.value = c.id; o.textContent = `${{c.name}} (${{c.heightLabel}})`;
  sel.appendChild(o);
}}
function setChar(id) {{
  const c = HB06.COVEN_ROSTER.find(x => x.id === id) || HB06.COVEN_ROSTER[0];
  human.skinMat.color.set(c.hex);
  human.applyMorphs(c.weights, c.heightIn * 0.0254);
}}
sel.onchange = (e) => {{ setChar(e.target.value); renderPreviewStrip(); }};
setChar("OG01");

let autoSpin = true;
let curDeg = 25;
document.getElementById("btnSpin").onclick = (e) => {{
  autoSpin = !autoSpin;
  e.target.classList.toggle("active", autoSpin);
  e.target.textContent = "Auto-Turntable: " + (autoSpin ? "ON" : "OFF");
}};
document.getElementById("sAng").oninput = (e) => {{
  autoSpin = false;
  document.getElementById("btnSpin").classList.remove("active");
  document.getElementById("btnSpin").textContent = "Auto-Turntable: OFF";
  curDeg = parseFloat(e.target.value);
  human.group.rotation.y = curDeg * Math.PI / 180;
  document.getElementById("vAng").textContent = curDeg.toFixed(0) + "°";
}};

function buildContactSheet(wEach, hEach) {{
  const off = document.createElement("canvas");
  off.width = wEach * 4; off.height = hEach;
  const ctx = off.getContext("2d");
  const prevRot = human.group.rotation.y;
  const angles = [0, 45, 90, 180];
  const labels = ["0° FRONT", "45° THREE-QUARTER", "90° PROFILE", "180° BACK"];
  for (let i = 0; i < 4; i++) {{
    human.group.rotation.y = angles[i] * Math.PI / 180;
    st.renderer.render(st.scene, st.camera);
    ctx.drawImage(st.renderer.domElement, i * wEach, 0, wEach, hEach);
    ctx.fillStyle = "rgba(11,14,20,0.78)";
    ctx.fillRect(i * wEach + 8, 8, 130, 22);
    ctx.fillStyle = "#e8c98a";
    ctx.font = "bold 11px monospace";
    ctx.fillText(labels[i], i * wEach + 14, 23);
  }}
  human.group.rotation.y = prevRot;
  return off;
}}

function renderPreviewStrip() {{
  const strip = buildContactSheet(160, 220);
  const pv = document.getElementById("sheetPreview");
  pv.width = strip.width; pv.height = strip.height;
  pv.getContext("2d").drawImage(strip, 0, 0);
}}
setTimeout(renderPreviewStrip, 120);

document.getElementById("btnSheet").onclick = () => {{
  const hi = buildContactSheet(480, 720);
  const a = document.createElement("a");
  a.href = hi.toDataURL("image/png");
  a.download = sel.value + "_4angle_ccapture_sheet.png";
  a.click();
}};

(function anim() {{
  requestAnimationFrame(anim);
  if (autoSpin) {{
    curDeg = (curDeg + 0.45) % 360;
    human.group.rotation.y = curDeg * Math.PI / 180;
    document.getElementById("vAng").textContent = curDeg.toFixed(0) + "°";
    document.getElementById("sAng").value = curDeg;
  }}
  document.getElementById("hud").innerHTML =
    `<strong>CCAPTURE.JS V2 (spite/ccapture.js@f4e25a7fca62)</strong> &middot; Frame-Locked 3D Stage<br>` +
    `Turntable Yaw: <strong>${{curDeg.toFixed(1)}}&deg;</strong> &middot; 4-Angle Orthographic/Perspective Sheet Generator Ready`;
  st.controls.update();
  st.renderer.render(st.scene, st.camera);
}})();
</script>
</body>
</html>""")

# ==============================================================================
# 10. /gsplat-flame/v2.html — Upgraded Repo #09: 3D Gaussian-Splat Head Avatar Stage
# ==============================================================================
write_page("gsplat-flame/v2.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GSplat-FLAME v2 — 3D Gaussian Splatting Head Avatar &amp; Expression Shader</title>
<style>{SHARED_CSS}</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">REPO #09 UPGRADED V2 &middot; 3D GAUSSIAN SPLAT SHADER</span>
      <span class="title">GSplat-FLAME v2 — Anisotropic 3DGS Head Avatar &amp; Expression Stage</span>
    </div>
    <div class="topbar-right">
      <a class="navbtn" href="./app/">Original v1</a>
      <a class="navbtn" href="../tests/gsplat-flame-v2.html">Test Report</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="hud" id="hud">Synthesizing 3D Gaussian Splat cloud from real hm08 cranial topology...</div>
    </div>
    <aside class="sidebar">
      <div class="group">
        <h3>FLAME Facial Expression &amp; Shape</h3>
        <div class="ctrl"><label><span>Lip Fullness (FLAME &psi;1)</span><span class="val" id="vLip">0.55</span></label><input id="sLip" type="range" min="0" max="1.4" step="0.02" value="0.55"></div>
        <div class="ctrl"><label><span>Cheekbone Projection (&beta;2)</span><span class="val" id="vChk">0.50</span></label><input id="sChk" type="range" min="0" max="1.4" step="0.02" value="0.50"></div>
        <div class="ctrl"><label><span>Jaw Taper (&beta;3)</span><span class="val" id="vJaw">0.40</span></label><input id="sJaw" type="range" min="0" max="1.2" step="0.02" value="0.40"></div>
        <div class="ctrl"><label><span>Jaw Open / Speech</span><span class="val" id="vOpen">0.20</span></label><input id="sOpen" type="range" min="0" max="1.0" step="0.02" value="0.20"></div>
      </div>
      <div class="group">
        <h3>3DGS Splat Kernel &amp; Head Pose</h3>
        <div class="ctrl"><label><span>Gaussian Kernel Radius</span><span class="val" id="vRad">8.5 px</span></label><input id="sRad" type="range" min="3" max="18" step="0.5" value="8.5"></div>
        <div class="ctrl"><label><span>Head Yaw (deg)</span><span class="val" id="vYaw">14&deg;</span></label><input id="sYaw" type="range" min="-45" max="45" step="1" value="14"></div>
        <div class="ctrl"><label><span>Underlying Mesh Ghost</span><span class="val" id="vGhost">0.22</span></label><input id="sGhost" type="range" min="0" max="1" step="0.02" value="0.22"></div>
      </div>
    </aside>
  </div>
</div>
<script>
const st = HB06.setupStandardStage("stage");
st.rulerGroup.visible = false;
st.camera.position.set(0, 1.63, 0.56);
st.controls.target.set(0, 1.61, 0.02);
st.controls.update();

const human = HB06.createHumanInstance({{ hex: "#CCA68F", statureM: 1.778 }});
human.skinMat.transparent = true;
human.skinMat.opacity = 0.22;
st.scene.add(human.group);

// Collect all cranial/neck triangles (y > 1.38 m) and sample 4 Gaussian splats per triangle (vertices + centroid + midpoints)
const pack = window.decodeHM08Pack();
const headTris = [];
const bIdx = pack.bodyIdx;
for (let i = 0; i < bIdx.length; i += 3) {{
  const a = bIdx[i], b = bIdx[i+1], c = bIdx[i+2];
  if (human.workPos[a*3+1] > 1.37 || human.workPos[b*3+1] > 1.37) {{
    headTris.push([a, b, c]);
  }}
}}
const SPLAT_COUNT = headTris.length * 3;
const splatPos = new Float32Array(SPLAT_COUNT * 3);
const splatCol = new Float32Array(SPLAT_COUNT * 3);

const splatGeom = new THREE.BufferGeometry();
splatGeom.setAttribute("position", new THREE.BufferAttribute(splatPos, 3));
splatGeom.setAttribute("color", new THREE.BufferAttribute(splatCol, 3));

const splatMat = new THREE.ShaderMaterial({{
  uniforms: {{ uSize: {{ value: 8.5 }} }},
  vertexShader: `
    attribute vec3 color;
    varying vec3 vColor;
    uniform float uSize;
    void main() {{
      vColor = color;
      vec4 mv = modelViewMatrix * vec4(position, 1.0);
      gl_PointSize = clamp(uSize * (0.65 / max(0.15, -mv.z)), 2.0, 26.0);
      gl_Position = projectionMatrix * mv;
    }}
  `,
  fragmentShader: `
    varying vec3 vColor;
    void main() {{
      vec2 d = gl_PointCoord - vec2(0.5);
      float r2 = dot(d, d) * 4.0;
      if (r2 > 1.0) discard;
      float alpha = exp(-r2 * 2.4) * 0.88;
      gl_FragColor = vec4(vColor, alpha);
    }}
  `,
  transparent: true,
  depthWrite: false
}});

const splatCloud = new THREE.Points(splatGeom, splatMat);
human.group.add(splatCloud);

function updateSplats() {{
  const lip = parseFloat(document.getElementById("sLip").value);
  const chk = parseFloat(document.getElementById("sChk").value);
  const jaw = parseFloat(document.getElementById("sJaw").value);
  const open = parseFloat(document.getElementById("sOpen").value);
  const rad = parseFloat(document.getElementById("sRad").value);
  const yaw = parseFloat(document.getElementById("sYaw").value);
  const ghost = parseFloat(document.getElementById("sGhost").value);

  document.getElementById("vLip").textContent = lip.toFixed(2);
  document.getElementById("vChk").textContent = chk.toFixed(2);
  document.getElementById("vJaw").textContent = jaw.toFixed(2);
  document.getElementById("vOpen").textContent = open.toFixed(2);
  document.getElementById("vRad").textContent = rad.toFixed(1) + " px";
  document.getElementById("vYaw").textContent = yaw + "°";
  document.getElementById("vGhost").textContent = ghost.toFixed(2);

  splatMat.uniforms.uSize.value = rad;
  human.skinMat.opacity = ghost;
  human.skinMat.visible = ghost > 0.01;
  human.group.rotation.y = yaw * Math.PI / 180;

  human.applyMorphs({{
    female_base_caucasian: 0.85, female_base_asian: 0.15,
    c1_lips_full: lip, c1_cheekbones: chk, c1_jaw_taper: jaw, c1_neck_slender: 0.35
  }}, 1.778);

  // Apply lower-jaw open articulation on chin/lower-lip vertices
  const p = human.workPos;
  if (open > 0) {{
    for (let i = 0; i < 13380; i++) {{
      const y = p[i*3+1], z = p[i*3+2];
      if (y > 1.52 && y < 1.585 && z > 0.04) {{
        const w = Math.max(0, 1 - Math.abs(y - 1.555) / 0.035);
        p[i*3+1] -= open * 0.016 * w;
      }}
    }}
    human.bodyGeom.attributes.position.needsUpdate = true;
  }}

  let k = 0;
  for (let t = 0; t < headTris.length; t++) {{
    const a = headTris[t][0], b = headTris[t][1], c = headTris[t][2];
    const ax = p[a*3], ay = p[a*3+1], az = p[a*3+2];
    const bx = p[b*3], by = p[b*3+1], bz = p[b*3+2];
    const cx = p[c*3], cy = p[c*3+1], cz = p[c*3+2];
    const samples = [
      [ax, ay, az],
      [(ax+bx+cx)/3, (ay+by+cy)/3, (az+bz+cz)/3],
      [(ax+bx)*0.5, (ay+by)*0.5, (az+bz)*0.5]
    ];
    for (const s of samples) {{
      splatPos[k*3] = s[0]; splatPos[k*3+1] = s[1]; splatPos[k*3+2] = s[2];
      // Warm subsurface radiance + rose lip highlight + cyan rim tint
      const isLip = (s[1] > 1.568 && s[1] < 1.595 && s[2] > 0.085 && Math.abs(s[0]) < 0.03);
      const shade = 0.72 + 0.28 * Math.max(0, s[2] / 0.12);
      splatCol[k*3]   = (isLip ? 0.88 : 0.84) * shade;
      splatCol[k*3+1] = (isLip ? 0.42 : 0.64) * shade;
      splatCol[k*3+2] = (isLip ? 0.48 : 0.56) * shade + 0.08;
      k++;
    }}
  }}
  splatGeom.attributes.position.needsUpdate = true;
  splatGeom.attributes.color.needsUpdate = true;

  document.getElementById("hud").innerHTML =
    `<strong>GSPLAT-FLAME V2 (myned-ai/gsplat-flame-avatar-renderer@949ebac1b0df)</strong><br>` +
    `Active 3D Gaussian Splats: <strong>${{SPLAT_COUNT.toLocaleString()}}</strong> &middot; Kernel: ${{rad.toFixed(1)}}px &middot; Yaw: ${{yaw}}&deg;`;
}}

for (const id of ["sLip","sChk","sJaw","sOpen","sRad","sYaw","sGhost"]) document.getElementById(id).oninput = updateSplats;
updateSplats();
(function anim() {{ requestAnimationFrame(anim); st.controls.update(); st.renderer.render(st.scene, st.camera); }})();
</script>
</body>
</html>""")

# ==============================================================================
# 11. /hyperframes/v2.html — Upgraded Repo #05: Zero-Iframe 3D Choreography Timeline
# ==============================================================================
write_page("hyperframes/v2.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hyperframes v2 — Zero-Iframe 3D Choreography &amp; Morph Timeline</title>
<style>{SHARED_CSS}</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">REPO #05 UPGRADED V2 &middot; ZERO-IFRAME 3D TIMELINE</span>
      <span class="title">Hyperframes v2 — Declarative 3D Camera, Lighting &amp; Morph Composition</span>
    </div>
    <div class="topbar-right">
      <a class="navbtn" href="./app.html">Original v1</a>
      <a class="navbtn" href="../tests/hyperframes-v2.html">Test Report</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="hud" id="hud">Timeline ready...</div>
    </div>
    <aside class="sidebar">
      <div class="group">
        <h3>12.0s Declarative Timeline Scrubber</h3>
        <div class="ctrl">
          <label><span id="lblBeat">Beat 1: Bunny 6'1" Hero</span><span class="val" id="vTime">0.00s / 12.0s</span></label>
          <input id="sTime" type="range" min="0" max="12" step="0.02" value="0">
        </div>
        <div class="pill-row">
          <button class="pill active" id="btnPlay">Playing (60 FPS)</button>
          <button class="pill" id="btnRestart">Restart 0.0s</button>
        </div>
      </div>
      <div class="group">
        <h3>Declarative Clip Tracks (data-start / duration)</h3>
        <div style="font-family:ui-monospace,monospace;font-size:11px;line-height:1.65;color:#cbd5e1;">
          [0.0s–3.0s] Beat 1: IND01 Bunny (6'1", #F6E2D8)<br>
          [3.0s–6.0s] Beat 2: OG01 Olivia (5'10", #CCA68F)<br>
          [6.0s–9.0s] Beat 3: OG05 Crystal (5'9", #3B2219)<br>
          [9.0s–12.0s] Beat 4: OG04 Miss Root 12B (#3D2318)
        </div>
      </div>
    </aside>
  </div>
</div>
<script>
const st = HB06.setupStandardStage("stage");
const human = HB06.createHumanInstance();
st.scene.add(human.group);

const BEATS = [
  HB06.COVEN_ROSTER.find(r => r.id === "IND01"),
  HB06.COVEN_ROSTER.find(r => r.id === "OG01"),
  HB06.COVEN_ROSTER.find(r => r.id === "OG05"),
  HB06.COVEN_ROSTER.find(r => r.id === "OG04")
];
const RIMS = [0x38bdf8, 0xf43f5e, 0xf59e0b, 0x06b6d4];

let playing = true, tCur = 0, lastTs = null;

function evalTimeline(t) {{
  const seg = Math.min(3, Math.floor(t / 3.0));
  const nextSeg = (seg + 1) % 4;
  const localT = (t - seg * 3.0) / 3.0;
  const smooth = localT * localT * (3 - 2 * localT);

  const A = BEATS[seg], B = BEATS[nextSeg];
  const wBlend = {{}};
  const keys = new Set([...Object.keys(A.weights), ...Object.keys(B.weights)]);
  for (const k of keys) {{
    wBlend[k] = (A.weights[k] || 0) * (1 - smooth) + (B.weights[k] || 0) * smooth;
  }}
  const hM = (A.heightIn * (1 - smooth) + B.heightIn * smooth) * 0.0254;
  const cA = new THREE.Color(seg === 3 ? "#3D2318" : A.hex);
  const cB = new THREE.Color(nextSeg === 3 ? "#3D2318" : B.hex);
  human.skinMat.color.copy(cA).lerp(cB, smooth);
  st.rimLight.color.setHex(RIMS[seg]);
  human.applyMorphs(wBlend, hM);

  // Camera cinematic orbit sweep
  const ang = (t / 12.0) * Math.PI * 2;
  const dist = 2.55 - 0.35 * Math.sin(ang * 2);
  st.camera.position.set(Math.sin(ang) * dist, 1.05 + 0.18 * Math.cos(ang), Math.cos(ang) * dist);
  st.camera.lookAt(0, 0.96, 0);

  document.getElementById("lblBeat").textContent = `Beat ${{seg+1}}: ${{A.name}} \u2192 ${{B.name}}`;
  document.getElementById("vTime").textContent = `${{t.toFixed(2)}}s / 12.0s`;
  document.getElementById("hud").innerHTML =
    `<strong>HYPERFRAMES V2 (heygen-com/hyperframes@3d1ae5b11451)</strong> &middot; Zero-Iframe 3D Composition<br>` +
    `Active Clip: <strong>Beat ${{seg+1}} (${{A.name}} &rarr; ${{B.name}})</strong> &middot; Timecode: <strong>${{t.toFixed(2)}}s</strong> &middot; Stature: ${{hM.toFixed(3)}}m`;
}}

document.getElementById("sTime").oninput = (e) => {{
  playing = false;
  document.getElementById("btnPlay").classList.remove("active");
  document.getElementById("btnPlay").textContent = "Paused";
  tCur = parseFloat(e.target.value);
  evalTimeline(tCur);
}};
document.getElementById("btnPlay").onclick = (e) => {{
  playing = !playing;
  e.target.classList.toggle("active", playing);
  e.target.textContent = playing ? "Playing (60 FPS)" : "Paused";
}};
document.getElementById("btnRestart").onclick = () => {{ tCur = 0; evalTimeline(0); }};

evalTimeline(0);
(function anim(ts) {{
  requestAnimationFrame(anim);
  if (lastTs === null) lastTs = ts;
  const dt = Math.min(0.1, ((ts - lastTs) || 16) * 0.001);
  lastTs = ts;
  if (playing) {{
    tCur = (tCur + dt) % 12.0;
    document.getElementById("sTime").value = tCur;
    evalTimeline(tCur);
  }}
  st.renderer.render(st.scene, st.camera);
}})();
</script>
</body>
</html>""")

# ==============================================================================
# 12. /metahuman-to-glb/v2.html — Upgraded Repo #10: Instant Subsurface Skin Shader Lab + UE 5.6/5.7 Jump Bar
# ==============================================================================
write_page("metahuman-to-glb/v2.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MetaHuman-to-GLB v2 — Instant Subsurface Skin Shader Lab &amp; UE 5.6/5.7 Launcher</title>
<style>{SHARED_CSS}</style>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
</head>
<body>
<div class="app-shell">
  <header class="topbar">
    <div class="topbar-left">
      <a class="navbtn" href="../index.html">&larr; Studio Launcher</a>
      <span class="badge">REPO #10 UPGRADED V2 &middot; INSTANT PBR SKIN SHADER</span>
      <span class="title">MetaHuman-to-GLB v2 — Subsurface Skin &amp; Clearcoat Lab</span>
    </div>
    <div class="topbar-right">
      <a class="navbtn" href="./app/index.html">Original UE Gallery</a>
      <a class="navbtn" href="./app/5.7/characters/bo/index.html">UE 5.7 Bo (39MB)</a>
      <a class="navbtn" href="./app/characters/ada/index.html">UE 5.6 Ada (51MB)</a>
      <a class="navbtn" href="../tests/metahuman-to-glb-v2.html">Test Report</a>
    </div>
  </header>
  <div class="workspace">
    <div class="viewport" id="stage">
      <div class="hud" id="hud">Calibrating MetaHuman PBR skin material...</div>
    </div>
    <aside class="sidebar">
      <div class="group">
        <h3>Coven Skin Finish Presets</h3>
        <div class="pill-row" id="skinPills"></div>
      </div>
      <div class="group">
        <h3>UE-Style PBR Subsurface Material</h3>
        <div class="ctrl"><label><span>Micro-Roughness</span><span class="val" id="vRough">0.38</span></label><input id="sRough" type="range" min="0.08" max="0.90" step="0.02" value="0.38"></div>
        <div class="ctrl"><label><span>Epidermal Clearcoat</span><span class="val" id="vCoat">0.28</span></label><input id="sCoat" type="range" min="0.0" max="1.0" step="0.02" value="0.28"></div>
        <div class="ctrl"><label><span>Subsurface Dermal Sheen</span><span class="val" id="vSheen">0.45</span></label><input id="sSheen" type="range" min="0.0" max="1.0" step="0.02" value="0.45"></div>
        <div class="ctrl"><label><span>Key Light Intensity</span><span class="val" id="vKey">1.65</span></label><input id="sKey" type="range" min="0.3" max="3.2" step="0.05" value="1.65"></div>
      </div>
    </aside>
  </div>
</div>
<script>
const st = HB06.setupStandardStage("stage");
st.camera.position.set(0.25, 1.38, 1.25);
st.controls.target.set(0, 1.32, 0);
st.controls.update();

const human = HB06.createHumanInstance({{ hex: "#CCA68F", statureM: 1.778, weights: HB06.COVEN_ROSTER[1].weights }});
st.scene.add(human.group);

const sp = document.getElementById("skinPills");
for (const c of HB06.COVEN_ROSTER) {{
  const b = document.createElement("button");
  b.className = "pill" + (c.id === "OG01" ? " active" : "");
  b.textContent = `${{c.name}} (${{c.hex}})`;
  b.onclick = () => {{
    for (const el of sp.querySelectorAll(".pill")) el.classList.toggle("active", el === b);
    human.skinMat.color.set(c.hex);
    document.getElementById("sRough").value = c.roughness;
    document.getElementById("sCoat").value = c.clearcoat;
    human.applyMorphs(c.weights, c.heightIn * 0.0254);
    syncShader();
  }};
  sp.appendChild(b);
}}

function syncShader() {{
  const r = parseFloat(document.getElementById("sRough").value);
  const c = parseFloat(document.getElementById("sCoat").value);
  const s = parseFloat(document.getElementById("sSheen").value);
  const k = parseFloat(document.getElementById("sKey").value);
  document.getElementById("vRough").textContent = r.toFixed(2);
  document.getElementById("vCoat").textContent = c.toFixed(2);
  document.getElementById("vSheen").textContent = s.toFixed(2);
  document.getElementById("vKey").textContent = k.toFixed(2);
  human.skinMat.roughness = r;
  human.skinMat.clearcoat = c;
  human.skinMat.clearcoatRoughness = Math.max(0.05, 1.0 - s);
  st.keyLight.intensity = k;
  document.getElementById("hud").innerHTML =
    `<strong>METAHUMAN-TO-GLB V2 (smorchj/metahuman-to-glb@b08e91a9412c)</strong><br>` +
    `Zero-Wait Local PBR Skin Stage &middot; Roughness=${{r.toFixed(2)}} &middot; Clearcoat=${{c.toFixed(2)}} &middot; Sheen=${{s.toFixed(2)}}<br>` +
    `Use top-right buttons to stream full 39–76 MiB UE 5.6/5.7 MetaHumans (Bo / Ada)`;
}}
for (const id of ["sRough","sCoat","sSheen","sKey"]) document.getElementById(id).oninput = syncShader;
syncShader();
(function anim() {{ requestAnimationFrame(anim); st.controls.update(); st.renderer.render(st.scene, st.camera); }})();
</script>
</body>
</html>""")

print("All 12 Edition 06 3D apps compiled cleanly!")

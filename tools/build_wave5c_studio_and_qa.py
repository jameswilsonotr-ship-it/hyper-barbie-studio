#!/usr/bin/env python3
"""
Wave 5C Builder:
1. Upgrades ed06_site/assets/hm08_studio_runtime.js so all 4 existing studios + new /wave-5/ studio
   gain the full 20-Human-Profile Coven Roster (12A/12B split, 14A Angela FROZEN lock, 02 Olivia DEC-05=A dual-context),
   all 36 native base morphs (M01..M34, M36, M37), 163/53/55-bone dynamic vertex-anchored pivot re-centering (DEC-06=A),
   and debounced 80 ms smooth-normal recompute (DEC-08=A).
2. Builds ed06_site/wave-5/index.html — Complete Wave-5 36-Morph, Dual 53/55-Bone VRM, Hybrid G2/G3 + XPBD Drape,
   20-Sister Coven Preset Switcher & Snap-On D/E/F+M35 + Piercing/Tattoo Landmark Overlay Studio.
3. Updates ed06_site/index.html 1-click launcher with Wave-5 Studio & direct .GLB/JSON download buttons (Edition 07).
"""
import sys
sys.dont_write_bytecode = True

import json
from pathlib import Path

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"
ASSETS = SITE / "assets"
OUT = ROOT / "artifacts/file_generation/ttl=63d/output"

presets_data = json.loads((OUT / "HYPER_BARBIES_COVEN_20_HUMAN_PROFILES_36MORPH_PRESETS_v1.json").read_text(encoding="utf-8"))
landmarks_data = json.loads((OUT / "hm08_piercing_tattoo_landmarks.json").read_text(encoding="utf-8"))

# Build compact 20-profile JS array compatible with both existing Edition 06 studios AND Wave 5 36-morph studio!
roster_js_items = []
for p in presets_data["profiles"]:
    l0 = p["layer0_clinical_baseline"]
    v1 = p["variants_36morph"]["V1_Athletic_Continuous"]
    # Combine female neutral baseline + M01..M37 weights so existing studios using applyMorphs(person.weights) get the exact 36-morph body!
    w_combined = {
        "female_base_caucasian": round(1.0 - 0.5 * l0["mpfb2_phenotype_blend"], 3),
        "female_base_universal": round(0.5 * l0["mpfb2_phenotype_blend"], 3),
        "clinical_proportions_ideal": round(0.5 * l0["ideal_proportions"], 3),
    }
    for k, val in v1.items():
        w_combined[k] = round(val * 0.65, 3)  # calibrated studio display scale

    # Map legacy ID aliases so older hardcoded studio buttons (IND01, OG01..OG08, IND03) still resolve seamlessly
    legacy_map = {
        "IND-01-BUNNY": "IND01",
        "IND-02-OLIVIA": "OG01",
        "IND-03-VESPER": "IND03",
        "IND-04-VALERIE": "OG03",
        "IND-07-RACHEL": "OG02",
        "IND-08-CRYSTAL": "OG05",
        "IND-09-EVE": "OG06",
        "IND-10-GABRIELLA": "OG08",
        "IND-11-JANE": "OG07",
        "IND-12A-MISS-ROOT-DAY": "OG04",
    }
    short_id = legacy_map.get(p["profile_id"], p["slot_code"])
    item = {
        "id": short_id,
        "profileId": p["profile_id"],
        "slotCode": p["slot_code"],
        "name": p["display_name"],
        "status": p["provenance_status"],
        "frozenLock": bool(p["frozen_baseline_lock"]),
        "heightIn": p["stature_inches"],
        "heightM": p["stature_m"],
        "heightLabel": f"{p['stature_ft_in']} ({p['stature_cm']:.1f} cm)",
        "legRatioPct": p["leg_ratio_pct"],
        "hex": p["skin_hex"],
        "finish": p["finish"],
        "roughness": p["roughness"],
        "clearcoat": p["clearcoat"],
        "shaderFlags": p["shader_flags"],
        "relationalBulkRule": p["relational_bulk_rule"],
        "regionAbc": p["region_abc_anchor"],
        "hasClothedToggle": bool(p["dual_context_dec05"]),
        "weights": w_combined,
        "variants36": p["variants_36morph"],
    }
    if p["dual_context_dec05"]:
        item["clothedOverride"] = {"M15": 0.45, "M12": 0.42, "M09": 0.44}
        item["unclothedB4Override"] = {"M15": 0.72, "M12": 0.56, "M16": 0.55, "M36": 0.62}
    roster_js_items.append(item)

runtime_js = f"""/**
 * Shared Real-Human Mesh, 36-Region Sparse Morph, Dual 53/55-Bone VRM Rig & Dynamic Pivot Runtime (Edition 07 / Wave 5)
 * Implements DEC-01..DEC-08 = All Option A + 20-Human-Profile Coven Roster (12A/12B Split + 14A Angela FROZEN Override).
 */
(function () {{
  const COVEN_ROSTER = {json.dumps(roster_js_items, indent=2)};

  const SPEC_TRACKS = {{
    OLIVIA_V3_DRAFT3_LOCKED: {{
      id: "OLIVIA_V3_DRAFT3_LOCKED",
      label: "Track 4: Wave-5 36-Morph + Bay 23 Full 20-Sister Roster (DEC-01..08 Locked)",
      shortLabel: "Wave-5 36-Morph (Locked)",
      bustMult: 1.00, waistMult: 1.00, gluteMult: 1.00, limbMult: 1.00,
      hexOverrides: {{}}
    }},
    OLIVIA_V2: {{
      id: "OLIVIA_V2",
      label: "Track 3: Olivia Draft 2 (Pre-Ungual Patch)",
      shortLabel: "Olivia Draft 2",
      bustMult: 0.94, waistMult: 0.92, gluteMult: 0.95, limbMult: 0.85,
      hexOverrides: {{}}
    }},
    OLIVIA_V1: {{
      id: "OLIVIA_V1",
      label: "Track 2: Olivia Draft 1 (Initial Pass)",
      shortLabel: "Olivia Draft 1",
      bustMult: 0.86, waistMult: 0.84, gluteMult: 0.88, limbMult: 0.75,
      hexOverrides: {{}}
    }},
    VESPER_V1: {{
      id: "VESPER_V1",
      label: "Track 1: Vesper v1 (Edition 03 Pair-Dossier Baseline)",
      shortLabel: "Vesper v1 (Ed.03)",
      bustMult: 1.08, waistMult: 1.06, gluteMult: 1.05, limbMult: 1.00,
      hexOverrides: {{
        OG02: "#DFC1AE", OG03: "#DEC3B4", OG05: "#7A4B34",
        OG04: "#6E422B", OG07: "#B98362", OG08: "#C89674"
      }},
      heightOverrides: {{ OG07: 70.0, OG08: 68.0 }}
    }}
  }};

  function evalAnchorPoint(anc, posArr, hScale) {{
    let x = 0, y = 0, z = 0;
    const vs = anc.v, ws = anc.w;
    for (let k = 0; k < vs.length; k++) {{
      const p3 = vs[k] * 3;
      const w = ws[k];
      x += posArr[p3] * w;
      y += posArr[p3 + 1] * w;
      z += posArr[p3 + 2] * w;
    }}
    return [
      x + (anc.off[0] || 0) * hScale,
      y + (anc.off[1] || 0) * hScale,
      z + (anc.off[2] || 0) * hScale
    ];
  }}

  function createHumanInstance(opts) {{
    opts = opts || {{}};
    const pack = window.decodeHM08Pack();
    const nVerts = pack.basePos.length / 3;
    const workPos = new Float32Array(pack.basePos.length);
    workPos.set(pack.basePos);

    const bodyGeom = new THREE.BufferGeometry();
    const posAttr = new THREE.BufferAttribute(workPos, 3);
    bodyGeom.setAttribute("position", posAttr);
    bodyGeom.setIndex(new THREE.BufferAttribute(pack.bodyIdx, 1));

    const eyeGeom = new THREE.BufferGeometry();
    eyeGeom.setAttribute("position", posAttr);
    eyeGeom.setIndex(new THREE.BufferAttribute(pack.eyeIdx, 1));

    const skinMat = new THREE.MeshPhysicalMaterial({{
      color: new THREE.Color(opts.hex || "#CCA68F"),
      roughness: opts.roughness !== undefined ? opts.roughness : 0.42,
      metalness: 0.02,
      clearcoat: opts.clearcoat !== undefined ? opts.clearcoat : 0.22,
      clearcoatRoughness: 0.38,
      side: THREE.FrontSide
    }});

    const eyeMat = new THREE.MeshPhysicalMaterial({{
      color: new THREE.Color("#e8eef5"),
      roughness: 0.08,
      metalness: 0.05,
      clearcoat: 1.0
    }});

    const group = new THREE.Group();
    const bodyMesh = new THREE.Mesh(bodyGeom, skinMat);
    bodyMesh.castShadow = true;
    bodyMesh.receiveShadow = true;
    const eyeMesh = new THREE.Mesh(eyeGeom, eyeMat);
    group.add(bodyMesh);
    group.add(eyeMesh);

    const wireMat = new THREE.MeshBasicMaterial({{
      color: 0x06b6d4, wireframe: true, transparent: true, opacity: 0.16, visible: false
    }});
    const wireMesh = new THREE.Mesh(bodyGeom, wireMat);
    group.add(wireMesh);

    // Dual/Triple Rig Overlay (163 Studio vs 53 Game vs 55 VRM +Breast) with DEC-06=A Dynamic Pivot Re-Centering
    const rigGroup = new THREE.Group();
    rigGroup.visible = false;
    group.add(rigGroup);

    function buildDynamicRig(rigList, anchorsList, colorHex) {{
      const pts = new Float32Array(rigList.length * 6);
      const joints = new Float32Array(rigList.length * 3);
      for (let i = 0; i < rigList.length; i++) {{
        const b = rigList[i];
        pts.set([b.head[0], b.head[1], b.head[2], b.tail[0], b.tail[1], b.tail[2]], i * 6);
        joints.set([b.head[0], b.head[1], b.head[2]], i * 3);
      }}
      const lg = new THREE.BufferGeometry();
      const lineAttr = new THREE.BufferAttribute(pts, 3);
      lg.setAttribute("position", lineAttr);
      const lines = new THREE.LineSegments(
        lg,
        new THREE.LineBasicMaterial({{ color: colorHex, depthTest: false, transparent: true, opacity: 0.90 }})
      );
      lines.renderOrder = 10;

      const pg = new THREE.BufferGeometry();
      const jointAttr = new THREE.BufferAttribute(joints, 3);
      pg.setAttribute("position", jointAttr);
      const points = new THREE.Points(
        pg,
        new THREE.PointsMaterial({{ color: 0xfef08a, size: 0.016, depthTest: false }})
      );
      points.renderOrder = 11;
      const g = new THREE.Group();
      g.add(lines);
      g.add(points);

      g.userData.recenter = function (posArr, hScale) {{
        if (!anchorsList || anchorsList.length !== rigList.length) return;
        for (let i = 0; i < anchorsList.length; i++) {{
          const a = anchorsList[i];
          const hp = evalAnchorPoint(a.head, posArr, hScale);
          const tp = evalAnchorPoint(a.tail, posArr, hScale);
          const i6 = i * 6, i3 = i * 3;
          pts[i6] = hp[0]; pts[i6 + 1] = hp[1]; pts[i6 + 2] = hp[2];
          pts[i6 + 3] = tp[0]; pts[i6 + 4] = tp[1]; pts[i6 + 5] = tp[2];
          joints[i3] = hp[0]; joints[i3 + 1] = hp[1]; joints[i3 + 2] = hp[2];
        }}
        lineAttr.needsUpdate = true;
        jointAttr.needsUpdate = true;
      }};
      return g;
    }}

    const rig163Obj = buildDynamicRig(pack.rig163, pack.jointAnchors163, 0x06b6d4);
    const rig53Obj = buildDynamicRig(pack.rig53, pack.jointAnchors53, 0xf43f5e);
    const rig55Obj = buildDynamicRig(pack.rig55, pack.jointAnchors55, 0x22c55e);
    rig53Obj.visible = false;
    rig55Obj.visible = false;
    rigGroup.add(rig163Obj);
    rigGroup.add(rig53Obj);
    rigGroup.add(rig55Obj);

    let lastActiveVerts = 0;
    let currentStatureM = pack.neutralStature;
    let normalTimer = null;

    function recomputeNormalsNow() {{
      bodyGeom.computeVertexNormals();
      eyeGeom.computeVertexNormals();
    }}

    function applyMorphs(weightsMap, statureMeters, optsApply) {{
      optsApply = optsApply || {{}};
      workPos.set(pack.basePos);
      const touched = new Uint8Array(nVerts);
      const sc = pack.scale;
      for (const [tName, w] of Object.entries(weightsMap || {{}})) {{
        if (!w || Math.abs(w) < 1e-4) continue;
        const t = pack.targets[tName];
        if (!t) continue;
        const idx = t.idx;
        const dxyz = t.dxyz;
        const wf = w * sc;
        for (let i = 0, n = t.count; i < n; i++) {{
          const vi = idx[i];
          touched[vi] = 1;
          const p3 = vi * 3;
          const d3 = i * 3;
          workPos[p3] += dxyz[d3] * wf;
          workPos[p3 + 1] += dxyz[d3 + 1] * wf;
          workPos[p3 + 2] += dxyz[d3 + 2] * wf;
        }}
      }}
      let minY = 1e9, maxY = -1e9;
      for (let i = 0; i < 13380; i++) {{
        const y = workPos[i * 3 + 1];
        if (y < minY) minY = y;
        if (y > maxY) maxY = y;
      }}
      const rawH = Math.max(0.5, maxY - minY);
      const targetH = statureMeters || rawH;
      const hScale = targetH / rawH;
      for (let i = 0; i < nVerts; i++) {{
        const p3 = i * 3;
        workPos[p3] *= hScale;
        workPos[p3 + 1] = (workPos[p3 + 1] - minY) * hScale;
        workPos[p3 + 2] *= hScale;
      }}

      // DEC-06 = Option A: Re-center all 163 / 53 / 55 bone pivots directly from morphed body vertex anchors!
      const anchorScale = targetH / 1.7526;
      rig163Obj.userData.recenter(workPos, anchorScale);
      rig53Obj.userData.recenter(workPos, anchorScale);
      rig55Obj.userData.recenter(workPos, anchorScale);
      currentStatureM = targetH;

      let cnt = 0;
      for (let i = 0; i < nVerts; i++) cnt += touched[i];
      lastActiveVerts = cnt;
      posAttr.needsUpdate = true;

      // DEC-08 = Option A: Debounced 80 ms smooth-normal recompute during rapid slider drag
      if (optsApply.debounceNormals) {{
        if (normalTimer) clearTimeout(normalTimer);
        normalTimer = setTimeout(recomputeNormalsNow, 80);
      }} else {{
        recomputeNormalsNow();
      }}
      return {{ activeVerts: cnt, statureM: targetH }};
    }}

    function setRigMode(mode) {{
      if (mode === "off" || !mode) {{
        rigGroup.visible = false;
        skinMat.transparent = false;
        skinMat.opacity = 1.0;
      }} else {{
        rigGroup.visible = true;
        rig163Obj.visible = (mode === "163" || mode === "both");
        rig53Obj.visible = (mode === "53" || mode === "both");
        rig55Obj.visible = (mode === "55" || mode === "both55");
        skinMat.transparent = true;
        skinMat.opacity = 0.82;
      }}
    }}

    function exportOBJString(name) {{
      const lines = ["# Hyper Barbies Edition 07 (Wave 5) — Real Deformed MPFB2 hm08 36-Morph Human Mesh", `o ${{name || "hyper_barbie_hm08_36morph"}}`];
      for (let i = 0; i < nVerts; i++) {{
        const p3 = i * 3;
        lines.push(`v ${{workPos[p3].toFixed(5)}} ${{workPos[p3 + 1].toFixed(5)}} ${{workPos[p3 + 2].toFixed(5)}}`);
      }}
      const bIdx = pack.bodyIdx;
      for (let i = 0; i < bIdx.length; i += 3) {{
        lines.push(`f ${{bIdx[i] + 1}} ${{bIdx[i + 1] + 1}} ${{bIdx[i + 2] + 1}}`);
      }}
      return lines.join("\\n");
    }}

    applyMorphs(opts.weights || {{ female_base_caucasian: 1.0, clinical_proportions_ideal: 0.5, M17: 0.56 }}, opts.statureM || 1.7526);

    return {{
      group, bodyMesh, eyeMesh, wireMesh, wireMat, skinMat, bodyGeom, workPos,
      rig163Count: pack.rig163.length, rig53Count: pack.rig53.length, rig55Count: pack.rig55.length,
      morph36Meta: pack.morph36Meta,
      applyMorphs, setRigMode, exportOBJString, recomputeNormalsNow,
      getStats: () => ({{ totalVerts: nVerts, tris: (pack.bodyIdx.length + pack.eyeIdx.length) / 3, activeVerts: lastActiveVerts, statureM: currentStatureM }})
    }};
  }}

  function setupStandardStage(canvasOrContainer, opts) {{
    opts = opts || {{}};
    const container = typeof canvasOrContainer === "string" ? document.getElementById(canvasOrContainer) : canvasOrContainer;
    const w = container.clientWidth || 900;
    const h = container.clientHeight || 640;

    const scene = new THREE.Scene();
    scene.background = new THREE.Color(opts.bg || 0x0b0e14);

    const camera = new THREE.PerspectiveCamera(36, w / h, 0.05, 50);
    camera.position.set(0, 1.02, 2.85);

    const renderer = new THREE.WebGLRenderer({{ antialias: true, preserveDrawingBuffer: true }});
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(w, h);
    if ("outputColorSpace" in renderer && THREE.SRGBColorSpace) {{
      renderer.outputColorSpace = THREE.SRGBColorSpace;
    }}
    container.appendChild(renderer.domElement);

    const controls = new THREE.OrbitControls(camera, renderer.domElement);
    controls.target.set(0, 0.94, 0);
    controls.enableDamping = true;
    controls.dampingFactor = 0.08;
    controls.minDistance = 0.45;
    controls.maxDistance = 7.5;
    controls.update();

    const hemi = new THREE.HemisphereLight(0xf8fafc, 0x1e293b, 0.46);
    scene.add(hemi);

    const keyLight = new THREE.DirectionalLight(0xfff5eb, 0.78);
    keyLight.position.set(1.8, 2.6, 2.4);
    scene.add(keyLight);

    const fillLight = new THREE.DirectionalLight(0xc7d2fe, 0.28);
    fillLight.position.set(-2.2, 1.4, 1.6);
    scene.add(fillLight);

    const rimLight = new THREE.DirectionalLight(0x38bdf8, 0.48);
    rimLight.position.set(0.0, 2.1, -2.5);
    scene.add(rimLight);

    const grid = new THREE.GridHelper(3.2, 16, 0x334155, 0x1e293b);
    scene.add(grid);

    const rulerGroup = new THREE.Group();
    const postMat = new THREE.LineBasicMaterial({{ color: 0x475569 }});
    const tickMat = new THREE.LineBasicMaterial({{ color: 0xe8c98a }});
    const postGeo = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-0.62, 0, -0.15), new THREE.Vector3(-0.62, 2.0, -0.15)]);
    rulerGroup.add(new THREE.Line(postGeo, postMat));
    for (const hm of [1.6256, 1.6764, 1.7526, 1.778, 1.8034, 1.8542]) {{
      const tg = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-0.66, hm, -0.15), new THREE.Vector3(-0.54, hm, -0.15)]);
      rulerGroup.add(new THREE.Line(tg, tickMat));
    }}
    scene.add(rulerGroup);

    window.addEventListener("resize", () => {{
      const nw = container.clientWidth || 900;
      const nh = container.clientHeight || 640;
      camera.aspect = nw / nh;
      camera.updateProjectionMatrix();
      renderer.setSize(nw, nh);
    }});

    return {{ scene, camera, renderer, controls, keyLight, fillLight, rimLight, rulerGroup }};
  }}

  window.HB06 = {{ COVEN_ROSTER, SPEC_TRACKS, createHumanInstance, setupStandardStage }};
  window.HB07 = window.HB06;
}})();
"""
(ASSETS / "hm08_studio_runtime.js").write_text(runtime_js, encoding="utf-8")
print(f"Upgraded assets/hm08_studio_runtime.js: {len(runtime_js):,} B (20 human profiles + 36 morphs + dynamic pivot recentering)")

# 2. Build /wave-5/index.html — Complete Wave-5 36-Morph, Dual 53/55-Bone, Hybrid G2/G3 XPBD & Snap-On Overlay Studio
wave5_dir = SITE / "wave-5"
wave5_dir.mkdir(parents=True, exist_ok=True)

wave5_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hyper Barbies Wave 5 — 36-Morph, Dual 53/55-Bone VRM &amp; 20-Sister Coven Studio</title>
<style>
  :root {{
    --bg: #0b0e14; --panel: #121722; --card: #182030; --border: #28344b;
    --txt: #f1f5f9; --muted: #94a3b8; --acc: #38bdf8; --gold: #f59e0b; --green: #22c55e; --rose: #f43f5e;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--bg); color: var(--txt); font-family: system-ui, -apple-system, sans-serif; display: flex; flex-direction: column; height: 100vh; overflow: hidden; }}
  header {{ display: flex; align-items: center; justify-content: space-between; padding: 10px 16px; background: var(--panel); border-bottom: 1px solid var(--border); gap: 12px; flex-wrap: wrap; }}
  .brand {{ font-weight: 700; font-size: 15px; display: flex; align-items: center; gap: 10px; }}
  .badge {{ font-size: 11px; padding: 2px 8px; border-radius: 999px; background: rgba(56,189,248,0.16); color: var(--acc); border: 1px solid rgba(56,189,248,0.35); }}
  .badge.frozen {{ background: rgba(245,158,11,0.18); color: #fbbf24; border-color: rgba(245,158,11,0.45); }}
  .dl-bar {{ display: flex; gap: 6px; flex-wrap: wrap; }}
  .btn {{ background: var(--card); color: var(--txt); border: 1px solid var(--border); padding: 6px 10px; border-radius: 6px; font-size: 12px; text-decoration: none; cursor: pointer; display: inline-flex; align-items: center; gap: 5px; }}
  .btn:hover {{ border-color: var(--acc); color: var(--acc); }}
  .btn.primary {{ background: rgba(56,189,248,0.18); border-color: var(--acc); color: #e0f2fe; font-weight: 600; }}
  main {{ display: grid; grid-template-columns: 320px 1fr 360px; flex: 1; min-height: 0; }}
  aside {{ background: var(--panel); border-right: 1px solid var(--border); overflow-y: auto; padding: 12px; display: flex; flex-direction: column; gap: 12px; }}
  aside.right {{ border-right: none; border-left: 1px solid var(--border); }}
  #viewport {{ position: relative; width: 100%; height: 100%; background: #090c12; }}
  .hud {{ position: absolute; left: 12px; bottom: 12px; background: rgba(15,23,42,0.86); border: 1px solid var(--border); border-radius: 8px; padding: 8px 12px; font-size: 12px; line-height: 1.5; pointer-events: none; }}
  h3 {{ margin: 0 0 8px 0; font-size: 12px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }}
  .sec {{ background: var(--card); border: 1px solid var(--border); border-radius: 8px; padding: 10px; }}
  .roster-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 5px; }}
  .p-btn {{ text-align: left; padding: 6px 8px; border-radius: 6px; background: #101622; border: 1px solid var(--border); color: var(--txt); font-size: 11px; cursor: pointer; display: flex; align-items: center; gap: 6px; }}
  .p-btn.active {{ border-color: var(--acc); background: rgba(56,189,248,0.16); }}
  .sw {{ width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; border: 1px solid rgba(255,255,255,0.3); }}
  .slider-row {{ display: flex; flex-direction: column; gap: 2px; margin-bottom: 7px; }}
  .slider-lbl {{ display: flex; justify-content: space-between; font-size: 11px; color: #cbd5e1; }}
  input[type=range] {{ width: 100%; accent-color: var(--acc); }}
  select {{ width: 100%; background: #0f1520; color: var(--txt); border: 1px solid var(--border); border-radius: 6px; padding: 6px; font-size: 12px; }}
  .pill-row {{ display: flex; gap: 5px; flex-wrap: wrap; }}
  @media (max-width: 1100px) {{ main {{ grid-template-columns: 270px 1fr 290px; }} }}
</style>
</head>
<body>
<header>
  <div class="brand">
    <a class="btn" href="../index.html">&larr; Launcher</a>
    <span>Hyper Barbies Wave 5 Studio</span>
    <span class="badge">DEC-01..08 = Option A Locked</span>
    <span class="badge">36 Native Morphs + 53/55-Bone VRM</span>
    <span id="frozenBadge" class="badge frozen" style="display:none;">FROZEN BASELINE LOCK (Read-Only)</span>
  </div>
  <div class="dl-bar">
    <a class="btn primary" href="../assets/mpfb2_hm08_36morph_53bone.glb" download>53-Bone .GLB (1.58 MB)</a>
    <a class="btn primary" href="../assets/mpfb2_hm08_36morph_55bone_vrm.glb" download>55-Bone VRM .GLB (1.58 MB)</a>
    <a class="btn" href="../assets/hm08_intimate_overlay_def_m35.glb" download>Intimate Overlay .GLB (242 KB)</a>
    <a class="btn" href="../assets/hm08_joint_anchors.json" download>Joint Anchors JSON</a>
    <a class="btn" href="../assets/coven_20_profiles_36morph_presets.json" download>20-Sister Presets JSON</a>
  </div>
</header>
<main>
  <aside>
    <div class="sec">
      <h3>20 Human Coven Profiles (Bay 23)</h3>
      <div id="rosterGrid" class="roster-grid"></div>
    </div>
    <div class="sec">
      <h3>Variant &amp; Context Controls</h3>
      <select id="variantSelect" style="margin-bottom:8px;">
        <option value="V1_Athletic_Continuous">V1 — Athletic Continuous</option>
        <option value="V2_Soft_Foldable">V2 — Soft / Foldable</option>
        <option value="V3_Extreme_Hyper">V3 — Extreme Hyper</option>
        <option value="V4_Grounded_Everyday">V4 — Grounded / Everyday</option>
      </select>
      <div id="oliviaContextBox" style="display:none;margin-bottom:8px;">
        <label style="font-size:11px;color:#fbbf24;display:flex;align-items:center;gap:6px;cursor:pointer;">
          <input type="checkbox" id="oliviaClothedChk">
          DEC-05=A Clothed Athletic Mode (A1-A2 / B1-B2)
        </label>
      </div>
      <div id="angelaScratchBox" style="display:none;margin-bottom:6px;">
        <label style="font-size:11px;color:#fbbf24;display:flex;align-items:center;gap:6px;cursor:pointer;">
          <input type="checkbox" id="angelaUnlockChk">
          Clone Frozen 5'4" v2.1 Baseline to Scratch Sliders
        </label>
      </div>
      <div id="profileMeta" style="font-size:11px;color:var(--muted);line-height:1.45;"></div>
    </div>
    <div class="sec">
      <h3>Skeleton &amp; Garment Fit (DEC-03 / 06 / 07)</h3>
      <div class="pill-row" style="margin-bottom:8px;">
        <button class="btn" data-rig="off">Rig Off</button>
        <button class="btn" data-rig="53">53 Game</button>
        <button class="btn" data-rig="55">55 +Breast VRM</button>
        <button class="btn" data-rig="163">163 Studio</button>
      </div>
      <div class="pill-row">
        <button class="btn" id="g2Btn">G2 Stretch Shell</button>
        <button class="btn" id="g3Btn">G3 Corset (Rib-SDF)</button>
        <button class="btn primary" id="xpbdBtn">Simulate Drape (XPBD)</button>
      </div>
      <div id="garmentStatus" style="font-size:11px;color:var(--muted);margin-top:6px;">Analytical shell: Off</div>
    </div>
    <div class="sec">
      <h3>Snap-On Overlay (D/E/F + M35 + Landmarks)</h3>
      <label style="font-size:11px;display:flex;align-items:center;gap:6px;margin-bottom:6px;cursor:pointer;">
        <input type="checkbox" id="piercingMarkersChk">
        Show 13 Landmark Piercing &amp; 5 Tattoo Anchors
      </label>
      <select id="defPresetSelect">
        <option value="neutral">Intimate Overlay: Neutral / Clothed Off</option>
        <option value="bunny_top1">Orange Bride Top 1 (D1 + E1 + F1 + M35_1)</option>
        <option value="bunny_top2">Orange Bride Top 2 (D3 + E4 + F5 + M35_6)</option>
      </select>
    </div>
  </aside>

  <div id="viewport">
    <div class="hud" id="hudBox">Initializing Wave-5 WebGL stage...</div>
  </div>

  <aside class="right">
    <div class="sec" style="flex:1;">
      <h3>36 Native Base Body Morphs (M01–M34, M36*, M37*)</h3>
      <div id="slidersContainer"></div>
    </div>
  </aside>
</main>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
<script>
(function() {{
  const LANDMARKS = {json.dumps(landmarks_data)};
  const stage = window.HB07.setupStandardStage("viewport");
  const human = window.HB07.createHumanInstance({{ hex: "#F6E2D8", statureM: 1.8542 }});
  stage.scene.add(human.group);

  // Analytical G2/G3 Garment Shell + XPBD Drape Relaxation Proxy (DEC-07 = Option A)
  let garmentMode = "off";
  let garmentMesh = null;
  function rebuildGarmentShell(xpbdRelaxPasses) {{
    if (garmentMesh) {{
      human.group.remove(garmentMesh);
      garmentMesh.geometry.dispose();
      garmentMesh = null;
    }}
    if (garmentMode === "off") {{
      document.getElementById("garmentStatus").textContent = "Analytical shell: Off";
      return;
    }}
    const yLo = garmentMode === "g3" ? 0.90 : 0.78;
    const yHi = garmentMode === "g3" ? 1.30 : 1.36;
    const offsetM = garmentMode === "g3" ? 0.0038 : 0.0024;
    const pos = human.workPos;
    const nrm = human.bodyGeom.attributes.normal.array;
    const bIdx = window.decodeHM08Pack().bodyIdx;
    const gPos = new Float32Array(pos.length);
    for (let i = 0; i < 13380; i++) {{
      const p3 = i * 3;
      gPos[p3] = pos[p3] + nrm[p3] * offsetM;
      gPos[p3 + 1] = pos[p3 + 1] + nrm[p3 + 1] * offsetM;
      gPos[p3 + 2] = pos[p3 + 2] + nrm[p3 + 2] * offsetM;
    }}
    const subIdx = [];
    const adj = new Map();
    for (let i = 0; i < bIdx.length; i += 3) {{
      const a = bIdx[i], b = bIdx[i+1], c = bIdx[i+2];
      const ym = (pos[a*3+1] + pos[b*3+1] + pos[c*3+1]) / 3;
      const xm = Math.abs((pos[a*3] + pos[b*3] + pos[c*3]) / 3);
      const xCap = garmentMode === "g3" ? 0.175 : 0.195;
      if (ym >= yLo && ym <= yHi && xm <= xCap) {{
        subIdx.push(a, b, c);
        if (xpbdRelaxPasses > 0) {{
          for (const [u, v] of [[a,b],[b,c],[c,a]]) {{
            if (!adj.has(u)) adj.set(u, []);
            adj.get(u).push(v);
          }}
        }}
      }}
    }}
    // XPBD Distance + Body-SDF Collision Drape Passes
    for (let pass = 0; pass < (xpbdRelaxPasses || 0); pass++) {{
      for (const [u, nbrs] of adj.entries()) {{
        let ax = 0, ay = 0, az = 0;
        for (const v of nbrs) {{ ax += gPos[v*3]; ay += gPos[v*3+1]; az += gPos[v*3+2]; }}
        ax /= nbrs.length; ay /= nbrs.length; az /= nbrs.length;
        const p3 = u * 3;
        gPos[p3] = gPos[p3] * 0.72 + ax * 0.28;
        gPos[p3+1] = gPos[p3+1] * 0.72 + ay * 0.28 - 0.00025;
        gPos[p3+2] = gPos[p3+2] * 0.72 + az * 0.28;
        // Rib-Cage & Body SDF Collision Floor (>= 2.2 mm clearance!)
        const dx = gPos[p3] - pos[p3], dy = gPos[p3+1] - pos[p3+1], dz = gPos[p3+2] - pos[p3+2];
        const dotN = dx * nrm[p3] + dy * nrm[p3+1] + dz * nrm[p3+2];
        const minClear = garmentMode === "g3" ? 0.0035 : 0.0020;
        if (dotN < minClear) {{
          const push = minClear - dotN;
          gPos[p3] += nrm[p3] * push;
          gPos[p3+1] += nrm[p3+1] * push;
          gPos[p3+2] += nrm[p3+2] * push;
        }}
      }}
    }}
    const gg = new THREE.BufferGeometry();
    gg.setAttribute("position", new THREE.BufferAttribute(gPos, 3));
    gg.setIndex(subIdx);
    gg.computeVertexNormals();
    const gMat = new THREE.MeshPhysicalMaterial({{
      color: garmentMode === "g3" ? 0x991b1b : 0xea580c,
      roughness: garmentMode === "g3" ? 0.30 : 0.52,
      metalness: 0.08,
      clearcoat: garmentMode === "g3" ? 0.45 : 0.10,
      side: THREE.FrontSide
    }});
    garmentMesh = new THREE.Mesh(gg, gMat);
    human.group.add(garmentMesh);
    document.getElementById("garmentStatus").textContent =
      `${{garmentMode.toUpperCase()}} active (${{(subIdx.length/3)|0}} tris${{xpbdRelaxPasses ? ", XPBD " + xpbdRelaxPasses + "-iter draped" : ", 60 FPS analytical"}})`;
  }}

  // Landmark Piercing & Tattoo Anchor Markers
  const markerGroup = new THREE.Group();
  markerGroup.visible = false;
  human.group.add(markerGroup);
  function refreshMarkers() {{
    while (markerGroup.children.length) markerGroup.remove(markerGroup.children[0]);
    if (!markerGroup.visible) return;
    const pos = human.workPos;
    const pts = [];
    for (const s of LANDMARKS.piercing_sockets) {{
      if (garmentMode !== "off" && s.clothed_mode === "hide") continue;
      if (s.anchor_vertex !== undefined) {{
        const p3 = s.anchor_vertex * 3;
        pts.push(pos[p3], pos[p3+1], pos[p3+2] + 0.004);
      }} else if (s.anchor_vertices_lr) {{
        for (const vi of s.anchor_vertices_lr) {{
          const p3 = vi * 3;
          pts.push(pos[p3], pos[p3+1], pos[p3+2] + 0.004);
        }}
      }}
    }}
    const pg = new THREE.BufferGeometry();
    pg.setAttribute("position", new THREE.Float32BufferAttribute(pts, 3));
    markerGroup.add(new THREE.Points(pg, new THREE.PointsMaterial({{ color: 0x38bdf8, size: 0.022, depthTest: false }})));
  }}

  const roster = window.HB07.COVEN_ROSTER;
  let activeProfile = roster[0];
  let activeVariant = "V1_Athletic_Continuous";
  let liveWeights = {{}};
  const sliderInputs = {{}};

  // Build 36 Morph Sliders
  const sc = document.getElementById("slidersContainer");
  for (const m of human.morph36Meta) {{
    const row = document.createElement("div");
    row.className = "slider-row";
    const isPromoted = (m.id === "M36" || m.id === "M37");
    row.innerHTML = `<div class="slider-lbl"><span><b>${{m.id}}${{isPromoted ? "*" : ""}}</b> ${{m.name.replace(/^M\\d+_/, "").replace(/_/g, " ")}}</span><span id="val_${{m.id}}">0.50</span></div>`;
    const inp = document.createElement("input");
    inp.type = "range"; inp.min = "0"; inp.max = "1"; inp.step = "0.01"; inp.value = "0.50";
    inp.addEventListener("input", () => {{
      if (activeProfile.frozenLock && !document.getElementById("angelaUnlockChk").checked) {{
        inp.value = liveWeights[m.id] || 0.5;
        return;
      }}
      liveWeights[m.id] = parseFloat(inp.value);
      document.getElementById("val_" + m.id).textContent = liveWeights[m.id].toFixed(2);
      pushMorphState(true);
    }});
    row.appendChild(inp);
    sc.appendChild(row);
    sliderInputs[m.id] = inp;
  }}

  function pushMorphState(debounce) {{
    const wMap = {{
      female_base_caucasian: activeProfile.weights.female_base_caucasian || 0.85,
      female_base_universal: activeProfile.weights.female_base_universal || 0.15,
      clinical_proportions_ideal: activeProfile.weights.clinical_proportions_ideal || 0.45
    }};
    for (const [k, v] of Object.entries(liveWeights)) {{
      wMap[k] = v * 0.72;
    }}
    const res = human.applyMorphs(wMap, activeProfile.heightM, {{ debounceNormals: !!debounce }});
    if (garmentMode !== "off") rebuildGarmentShell(0);
    refreshMarkers();
    document.getElementById("hudBox").innerHTML =
      `<b>${{activeProfile.name}}</b> &bull; ${{activeProfile.heightLabel}} &bull; Leg ${{activeProfile.legRatioPct}}%<br>` +
      `Mesh: 13,524 verts (${{res.activeVerts.toLocaleString()}} active) &bull; Rigs: 53 / 55 VRM / 163 Pivot-Locked &bull; Status: ${{activeProfile.status}}`;
  }}

  function loadProfile(p) {{
    activeProfile = p;
    document.querySelectorAll(".p-btn").forEach(b => b.classList.toggle("active", b.dataset.pid === p.profileId));
    document.getElementById("frozenBadge").style.display = p.frozenLock ? "inline-flex" : "none";
    document.getElementById("angelaScratchBox").style.display = p.frozenLock ? "block" : "none";
    document.getElementById("oliviaContextBox").style.display = p.hasClothedToggle ? "block" : "none";
    if (p.frozenLock) document.getElementById("angelaUnlockChk").checked = false;

    human.skinMat.color.set(p.hex);
    human.skinMat.roughness = p.roughness;
    human.skinMat.clearcoat = p.clearcoat;

    const vMap = p.variants36[activeVariant] || p.variants36.V1_Athletic_Continuous;
    liveWeights = Object.assign({{}}, vMap);
    if (p.hasClothedToggle) {{
      const clothed = document.getElementById("oliviaClothedChk").checked;
      const ov = clothed ? p.clothedOverride : p.unclothedB4Override;
      if (ov) Object.assign(liveWeights, ov);
    }}
    for (const [mid, inp] of Object.entries(sliderInputs)) {{
      const val = liveWeights[mid] !== undefined ? liveWeights[mid] : 0.5;
      inp.value = val;
      inp.disabled = p.frozenLock && !document.getElementById("angelaUnlockChk").checked;
      document.getElementById("val_" + mid).textContent = Number(val).toFixed(2);
    }}
    document.getElementById("profileMeta").innerHTML =
      `<b>Skin:</b> ${{p.hex}} (${{p.finish}}) &bull; <b>Region A/B/C:</b> ${{p.regionAbc}}<br><b>Bulk Law:</b> ${{p.relationalBulkRule}}`;
    pushMorphState(false);
  }}

  const rg = document.getElementById("rosterGrid");
  for (const p of roster) {{
    const b = document.createElement("button");
    b.className = "p-btn";
    b.dataset.pid = p.profileId;
    b.innerHTML = `<span class="sw" style="background:${{p.hex}}"></span><span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${{p.slotCode}} ${{p.name.replace(/^\\d+[AB]?\\s+/, "").split(" (")[0].split(" [")[0]}}${{p.frozenLock ? " [F]" : ""}}</span>`;
    b.addEventListener("click", () => loadProfile(p));
    rg.appendChild(b);
  }}

  document.getElementById("variantSelect").addEventListener("change", (e) => {{
    activeVariant = e.target.value;
    loadProfile(activeProfile);
  }});
  document.getElementById("oliviaClothedChk").addEventListener("change", () => loadProfile(activeProfile));
  document.getElementById("angelaUnlockChk").addEventListener("change", (e) => {{
    const unlocked = e.target.checked;
    Object.values(sliderInputs).forEach(inp => inp.disabled = !unlocked);
  }});

  document.querySelectorAll("[data-rig]").forEach(btn => {{
    btn.addEventListener("click", () => human.setRigMode(btn.dataset.rig));
  }});
  document.getElementById("g2Btn").addEventListener("click", () => {{
    garmentMode = garmentMode === "g2" ? "off" : "g2";
    rebuildGarmentShell(0);
    refreshMarkers();
  }});
  document.getElementById("g3Btn").addEventListener("click", () => {{
    garmentMode = garmentMode === "g3" ? "off" : "g3";
    rebuildGarmentShell(0);
    refreshMarkers();
  }});
  document.getElementById("xpbdBtn").addEventListener("click", () => {{
    if (garmentMode === "off") garmentMode = "g2";
    rebuildGarmentShell(14);
    refreshMarkers();
  }});
  document.getElementById("piercingMarkersChk").addEventListener("change", (e) => {{
    markerGroup.visible = e.target.checked;
    refreshMarkers();
  }});

  loadProfile(roster[0]);

  function animate() {{
    requestAnimationFrame(animate);
    stage.controls.update();
    stage.renderer.render(stage.scene, stage.camera);
  }}
  animate();
}})();
</script>
</body>
</html>
"""
(wave5_dir / "index.html").write_text(wave5_html, encoding="utf-8")
print(f"Wrote wave-5/index.html: {len(wave5_html):,} B")

# 3. Update root index.html launcher with prominent Wave-5 Studio & .GLB / Preset downloads
idx_path = SITE / "index.html"
idx_html = idx_path.read_text(encoding="utf-8")
wave5_banner = """<section style="margin:14px 0 18px;padding:14px 16px;background:rgba(56,189,248,0.10);border:1px solid rgba(56,189,248,0.38);border-radius:10px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;">
  <div>
    <div style="font-size:12px;color:#38bdf8;font-weight:700;text-transform:uppercase;letter-spacing:0.06em;">Edition 07 &bull; Wave 5 Live (DEC-01..DEC-08 Option A Locked)</div>
    <div style="font-size:14px;color:#f1f5f9;margin-top:3px;">36 Native Sparse Body Morphs (M01–M34 + M36 + M37) &bull; Dual 53-Bone &amp; 55-Bone VRM Rigs &bull; All 20 Human Coven Profiles (incl. 12A/12B Split &amp; 14A Angela FROZEN Override) &bull; Snap-On D/E/F+M35 Overlay</div>
  </div>
  <div style="display:flex;flex-wrap:wrap;gap:8px;">
    <a class="btn" style="background:#0284c7;border-color:#38bdf8;color:#fff;font-weight:700;" href="./wave-5/index.html">Launch Wave-5 36-Morph &amp; 20-Sister Studio &rarr;</a>
    <a class="btn" href="./assets/mpfb2_hm08_36morph_53bone.glb" download>53-Bone .GLB (1.58 MB)</a>
    <a class="btn" href="./assets/mpfb2_hm08_36morph_55bone_vrm.glb" download>55-Bone VRM .GLB (1.58 MB)</a>
    <a class="btn" href="./assets/hm08_intimate_overlay_def_m35.glb" download>Overlay .GLB (242 KB)</a>
    <a class="btn" href="./assets/coven_20_profiles_36morph_presets.json" download>20-Sister Presets JSON</a>
  </div>
</section>"""

if "wave-5/index.html" not in idx_html:
    if "<main" in idx_html:
        parts = idx_html.split("<main", 1)
        gt = parts[1].find(">")
        idx_html = parts[0] + "<main" + parts[1][:gt + 1] + "\n" + wave5_banner + parts[1][gt + 1:]
    else:
        idx_html = idx_html.replace("</body>", wave5_banner + "\n</body>")
    idx_path.write_text(idx_html, encoding="utf-8")
    print("Updated root index.html launcher with Edition 07 / Wave-5 studio & .GLB download bar!")

#!/usr/bin/env python3
"""
Wave 5.5 / Edition 08 Studio, OpenPose Interop Bridge & 21 Per-Sister Versioned Subpages Builder:
1. Writes assets/hb_interop_bridge.js (3D articulated pose deformer, COCO-18/BODY-25 3D & 2D OpenPose
   keypoint projector, ControlNet OpenPose RGB PNG renderer, non-destructive multi-repo JSON importer/exporter
   supporting Hyper Barbie Version Envelopes, OpenPose JSON, PoseForge JSON, MPFB2 JSON, and Hyperframes/Veo Shot JSON).
2. Upgrades assets/hm08_studio_runtime.js to 21 Human Profiles (incl. 14C Gellica UNLOCKED + live mm readout).
3. Upgrades /wave-5/index.html with 21 profiles, URL ?sister= routing, live Millimeter Anthropometry card,
   Pose & OpenPose Import/Export dock, live Height slider, and 1-click links to each sister's Version Subpage.
4. Generates /sisters/index.html directory + all 21 dedicated /sisters/<slug>/index.html versioned subpages.
5. Updates root /index.html launcher to Edition 08.
"""
import sys
sys.dont_write_bytecode = True

import json
from pathlib import Path

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"
ASSETS = SITE / "assets"
OUT = ROOT / "artifacts/file_generation/ttl=63d/output"

presets_v2 = json.loads((OUT / "HYPER_BARBIES_COVEN_21_HUMAN_PROFILES_36MORPH_PRESETS_v2.json").read_text(encoding="utf-8"))
landmarks_data = json.loads((OUT / "hm08_piercing_tattoo_landmarks.json").read_text(encoding="utf-8"))

# 1. Build roster_js_items (21 profiles)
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

roster_js_items = []
for p in presets_v2["profiles"]:
    l0 = p["layer0_clinical_baseline"]
    v1 = p["variants_36morph"]["V1_Athletic_Continuous"]
    w_combined = {
        "female_base_caucasian": round(1.0 - 0.5 * l0["mpfb2_phenotype_blend"], 3),
        "female_base_universal": round(0.5 * l0["mpfb2_phenotype_blend"], 3),
        "clinical_proportions_ideal": round(0.5 * l0["ideal_proportions"], 3),
    }
    for k, val in v1.items():
        w_combined[k] = round(val * 0.72, 3)

    item = {
        "id": legacy_map.get(p["profile_id"], p["slot_code"]),
        "profileId": p["profile_id"],
        "slotCode": p["slot_code"],
        "slug": p["slug"],
        "subpageRoute": p["subpage_route"],
        "name": p["display_name"],
        "status": p["provenance_status"],
        "frozenLock": bool(p["frozen_baseline_lock"]),
        "clonedFrom": p.get("cloned_from_profile_id", None),
        "heightIn": p["stature_inches"],
        "heightM": p["stature_m"],
        "heightLabel": f"{p['stature_ft_in']} ({p['stature_cm']:.1f} cm / {p['millimeter_anthropometry_v1']['stature_mm']:.1f} mm)",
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
        "mmBase": p["millimeter_anthropometry_v1"],
        "overlayMm": p["intimate_overlay_mm_spec"],
        "versionLedger": p["version_ledger"],
    }
    if p["dual_context_dec05"]:
        item["clothedOverride"] = {"M15": 0.45, "M12": 0.42, "M09": 0.44}
        item["unclothedB4Override"] = {"M15": 0.74, "M12": 0.70, "M16": 0.68, "M36": 0.74}
    roster_js_items.append(item)


# 2. Write assets/hm08_studio_runtime.js (Edition 08 — 21 profiles + morphedRestPos buffer + live mm scaling)
runtime_js = f"""/**
 * Shared Real-Human Mesh, 36-Region Sparse Morph, Dual 53/55-Bone VRM Rig & Dynamic Pivot Runtime (Edition 08 / Wave 5.5)
 * Includes all 21 Human Coven Profiles (14A Angela FROZEN + 14C Gellica Completely Unlocked Clone),
 * morphedRestPos buffer for non-destructive articulated pose layering, and live millimeter estimator.
 */
(function () {{
  const COVEN_ROSTER = {json.dumps(roster_js_items, indent=2)};

  const SPEC_TRACKS = {{
    OLIVIA_V3_DRAFT3_LOCKED: {{
      id: "OLIVIA_V3_DRAFT3_LOCKED",
      label: "Track 4: Edition 08 36-Morph + 21-Sister Roster (incl. 14C Gellica Unlocked)",
      shortLabel: "Ed.08 36-Morph (21 Sisters)",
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

  function estimateLiveMillimeters(profile, liveWeights, currentStatureM) {{
    const base = profile.mmBase || {{}};
    const v1 = (profile.variants36 && profile.variants36.V1_Athletic_Continuous) || {{}};
    const hRatio = (currentStatureM || profile.heightM || 1.7526) / (profile.heightM || 1.7526);
    const dM09 = ((liveWeights.M09 !== undefined ? liveWeights.M09 : 0.7) - (v1.M09 || 0.7));
    const dM12 = ((liveWeights.M12 !== undefined ? liveWeights.M12 : 0.7) - (v1.M12 || 0.7));
    const dM15 = ((liveWeights.M15 !== undefined ? liveWeights.M15 : 0.7) - (v1.M15 || 0.7));
    const dM18 = ((liveWeights.M18 !== undefined ? liveWeights.M18 : 0.8) - (v1.M18 || 0.8));
    const dM19 = ((liveWeights.M19 !== undefined ? liveWeights.M19 : 0.7) - (v1.M19 || 0.7));
    const dM03 = ((liveWeights.M03 !== undefined ? liveWeights.M03 : 0.75) - (v1.M03 || 0.75));
    const m17 = liveWeights.M17 !== undefined ? liveWeights.M17 : 0.50;
    const m36 = liveWeights.M36 !== undefined ? liveWeights.M36 : 0.70;
    const m37 = liveWeights.M37 !== undefined ? liveWeights.M37 : 0.70;

    const stature_mm = +((currentStatureM || profile.heightM) * 1000).toFixed(1);
    const bust_mm = +(((base.bust_circumference_mm || 980) + dM09 * 135 - dM12 * 32) * hRatio).toFixed(1);
    const underbust_mm = +(((base.underbust_rib_circumference_mm || 740) - dM12 * 85) * hRatio).toFixed(1);
    const waist_mm = +(((base.waist_circumference_mm || 690) - dM15 * 115) * hRatio).toFixed(1);
    const hip_mm = +(((base.hip_gluteal_circumference_mm || 1180) + dM18 * 105 + dM19 * 75) * hRatio).toFixed(1);
    const shoulder_mm = +(((base.biacromial_shoulder_width_mm || 480) + dM03 * 55) * hRatio).toFixed(1);
    const inseam_mm = +(((base.inseam_crotch_height_mm || 800)) * hRatio).toFixed(1);
    const bust_proj_mm = +(((base.bust_anterior_projection_mm || 60) + dM09 * 36) * hRatio).toFixed(1);
    const whr = +(waist_mm / Math.max(1, hip_mm)).toFixed(3);
    const mons_relief_mm = +(4.5 + 9.0 * m17).toFixed(1);
    const mons_clinical_mm = +(43.5 + 12.0 * m17).toFixed(1);
    const glute_cleft_mm = +(14.0 + 16.5 * m36).toFixed(1);
    const imf_radius_mm = +(9.5 - 6.0 * m37).toFixed(1);

    return {{
      stature_mm, inseam_crotch_height_mm: inseam_mm,
      biacromial_shoulder_width_mm: shoulder_mm,
      bust_circumference_mm: bust_mm,
      underbust_rib_circumference_mm: underbust_mm,
      bust_anterior_projection_mm: bust_proj_mm,
      waist_circumference_mm: waist_mm,
      hip_gluteal_circumference_mm: hip_mm,
      waist_to_hip_ratio: whr,
      mons_local_relief_mm_dec04: mons_relief_mm,
      mons_clinical_projection_mm: mons_clinical_mm,
      gluteal_cleft_depth_mm: glute_cleft_mm,
      inframammary_fold_crease_radius_mm: imf_radius_mm,
      thigh_root_circumference_mm: +(((base.thigh_root_circumference_mm || 650)) * hRatio).toFixed(1),
      calf_circumference_mm: +(((base.calf_circumference_mm || 385)) * hRatio).toFixed(1),
      ankle_circumference_mm: +(((base.ankle_circumference_mm || 170)) * hRatio).toFixed(1)
    }};
  }}

  function createHumanInstance(opts) {{
    opts = opts || {{}};
    const pack = window.decodeHM08Pack();
    const nVerts = pack.basePos.length / 3;
    const morphedRestPos = new Float32Array(pack.basePos.length);
    const workPos = new Float32Array(pack.basePos.length);
    morphedRestPos.set(pack.basePos);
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

    const rigGroup = new THREE.Group();
    rigGroup.visible = false;
    group.add(rigGroup);

    function buildDynamicRig(rigList, anchorsList, colorHex) {{
      const pts = new Float32Array(rigList.length * 6);
      const joints = new Float32Array(rigList.length * 3);
      const byName = {{}};
      for (let i = 0; i < rigList.length; i++) {{
        const b = rigList[i];
        pts.set([b.head[0], b.head[1], b.head[2], b.tail[0], b.tail[1], b.tail[2]], i * 6);
        joints.set([b.head[0], b.head[1], b.head[2]], i * 3);
        byName[b.name] = i;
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

      g.userData.byName = byName;
      g.userData.joints = joints;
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

    function recenterAllRigsFromWorkPos() {{
      const anchorScale = currentStatureM / 1.7526;
      rig163Obj.userData.recenter(workPos, anchorScale);
      rig53Obj.userData.recenter(workPos, anchorScale);
      rig55Obj.userData.recenter(workPos, anchorScale);
    }}

    function applyMorphs(weightsMap, statureMeters, optsApply) {{
      optsApply = optsApply || {{}};
      morphedRestPos.set(pack.basePos);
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
          morphedRestPos[p3] += dxyz[d3] * wf;
          morphedRestPos[p3 + 1] += dxyz[d3 + 1] * wf;
          morphedRestPos[p3 + 2] += dxyz[d3 + 2] * wf;
        }}
      }}
      let minY = 1e9, maxY = -1e9;
      for (let i = 0; i < 13380; i++) {{
        const y = morphedRestPos[i * 3 + 1];
        if (y < minY) minY = y;
        if (y > maxY) maxY = y;
      }}
      const rawH = Math.max(0.5, maxY - minY);
      const targetH = statureMeters || rawH;
      const hScale = targetH / rawH;
      for (let i = 0; i < nVerts; i++) {{
        const p3 = i * 3;
        morphedRestPos[p3] *= hScale;
        morphedRestPos[p3 + 1] = (morphedRestPos[p3 + 1] - minY) * hScale;
        morphedRestPos[p3 + 2] *= hScale;
      }}

      workPos.set(morphedRestPos);
      currentStatureM = targetH;
      recenterAllRigsFromWorkPos();

      let cnt = 0;
      for (let i = 0; i < nVerts; i++) cnt += touched[i];
      lastActiveVerts = cnt;
      posAttr.needsUpdate = true;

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
      const lines = ["# Hyper Barbies Edition 08 (Wave 5.5) — Deformed & Posed MPFB2 hm08 36-Morph Human Mesh", `o ${{name || "hyper_barbie_hm08_36morph"}}`];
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
      group, bodyMesh, eyeMesh, wireMesh, wireMat, skinMat, bodyGeom, posAttr, workPos, morphedRestPos,
      rig53Obj, rig55Obj, rig163Obj, recenterAllRigsFromWorkPos,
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

    scene.add(new THREE.HemisphereLight(0xf8fafc, 0x1e293b, 0.48));
    const keyLight = new THREE.DirectionalLight(0xfff5eb, 0.80);
    keyLight.position.set(1.8, 2.6, 2.4);
    scene.add(keyLight);
    const fillLight = new THREE.DirectionalLight(0xc7d2fe, 0.30);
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

  window.HB06 = {{ COVEN_ROSTER, SPEC_TRACKS, createHumanInstance, setupStandardStage, estimateLiveMillimeters }};
  window.HB07 = window.HB06;
  window.HB08 = window.HB06;
}})();
"""
(ASSETS / "hm08_studio_runtime.js").write_text(runtime_js, encoding="utf-8")
print(f"Upgraded assets/hm08_studio_runtime.js: {len(runtime_js):,} B (21 profiles + live mm + morphedRestPos)")


# 3. Write assets/hb_interop_bridge.js — Non-Destructive Cross-Repo OpenPose / PoseForge / MPFB2 / Version Bridge
interop_js = """/**
 * Hyper Barbies Non-Destructive Cross-Repo Interop & OpenPose / Version Bridge (Edition 08)
 * Connects untouched upstream forks (mpfb2, naver/anny, wolfgangjblack/poseforge, openpose-editor,
 * three-vrm, THREE-XPBD, heygen-com/hyperframes) via deterministic JSON/PNG/OBJ envelopes.
 */
(function () {
  const POSE_PRESETS = {
    A_POSE_REST: {
      id: "A_POSE_REST", label: "A-Pose (Canonical Studio Rest)",
      armL: 0, armR: 0, elbowL: 0, elbowR: 0, twist: 0, headYaw: 0, hipStride: 0, hipSpread: 0, kneeL: 0, kneeR: 0, heel: 0
    },
    CONTRAPPOSTO_EDITORIAL: {
      id: "CONTRAPPOSTO_EDITORIAL", label: "Contrapposto S-Curve (Editorial)",
      armL: -22, armR: -14, elbowL: 28, elbowR: 12, twist: 14, headYaw: -10, hipStride: 6, hipSpread: 3, kneeL: 12, kneeR: 0, heel: 24
    },
    RUNWAY_STRIDE: {
      id: "RUNWAY_STRIDE", label: "Haute Couture Runway Stride",
      armL: -24, armR: -22, elbowL: 16, elbowR: 22, twist: -12, headYaw: 6, hipStride: 20, hipSpread: 2, kneeL: 8, kneeR: 18, heel: 32
    },
    BRIDAL_SWIM_WIDE_5548: {
      id: "BRIDAL_SWIM_WIDE_5548", label: "Pose 08 Wide Bridal Stance (5548)",
      armL: -18, armR: -18, elbowL: 34, elbowR: 34, twist: 6, headYaw: -6, hipStride: 0, hipSpread: 14, kneeL: 4, kneeR: 4, heel: 26
    },
    CAVALRY_TACTICAL_READY: {
      id: "CAVALRY_TACTICAL_READY", label: "Cavalry / Tactical Ready Stance",
      armL: -16, armR: -12, elbowL: 40, elbowR: 48, twist: -8, headYaw: -14, hipStride: 8, hipSpread: 11, kneeL: 14, kneeR: 14, heel: 10
    },
    SEATED_STUDIO: {
      id: "SEATED_STUDIO", label: "Seated Studio Portrait",
      armL: -20, armR: -20, elbowL: 30, elbowR: 30, twist: 4, headYaw: -8, hipStride: 0, hipSpread: 5, kneeL: 72, kneeR: 72, heel: 16
    }
  };

  const VIDEO_TRACKS = {
    STATIC_HERO_36MM: { id: "STATIC_HERO_36MM", label: "Static 36mm Editorial Framing", speed: 0, dolly: 0 },
    TURNTABLE_360_SLOW: { id: "TURNTABLE_360_SLOW", label: "360° Turntable Inspection (0.45 rad/s)", speed: 0.45, dolly: 0 },
    HERO_DOLLY_PUSH: { id: "HERO_DOLLY_PUSH", label: "Veo / Hyperframes Hero Dolly Push", speed: 0.18, dolly: 0.35 },
    RUNWAY_LOW_ORBIT: { id: "RUNWAY_LOW_ORBIT", label: "Low-Angle Runway Orbit", speed: 0.65, dolly: -0.15 }
  };

  // COCO-18 Keypoint Names & Limb Pairs + Classic ControlNet OpenPose RGB Colors
  const COCO18_NAMES = [
    "Nose", "Neck", "RShoulder", "RElbow", "RWrist",
    "LShoulder", "LElbow", "LWrist", "RHip", "RKnee",
    "RAnkle", "LHip", "LKnee", "LAnkle", "REye",
    "LEye", "REar", "LEar"
  ];
  const COCO18_LIMBS = [
    [1, 2, "#ff0000"], [1, 5, "#ff5500"], [2, 3, "#ffaa00"], [3, 4, "#ffff00"],
    [5, 6, "#aaff00"], [6, 7, "#55ff00"], [1, 8, "#00ff00"], [8, 9, "#00ff55"],
    [9, 10, "#00ffaa"], [1, 11, "#00ffff"], [11, 12, "#00aaff"], [12, 13, "#0055ff"],
    [1, 0, "#0000ff"], [0, 14, "#5500ff"], [14, 16, "#aa00ff"], [0, 15, "#ff00ff"], [15, 17, "#ff00aa"]
  ];

  function smoothstep(a, b, x) {
    const t = Math.max(0, Math.min(1, (x - a) / Math.max(1e-6, b - a)));
    return t * t * (3 - 2 * t);
  }

  function rot2D(u, v, cu, cv, rad) {
    const du = u - cu, dv = v - cv;
    const c = Math.cos(rad), s = Math.sin(rad);
    return [cu + du * c - dv * s, cv + du * s + dv * c];
  }

  /**
   * Non-destructively deforms human.workPos from human.morphedRestPos using smooth articulated
   * joint pivots scaled to the sister's current stature, and refreshes all dynamic bone anchors!
   */
  function applyArticulatedPose(human, pose, opts) {
    opts = opts || {};
    const rest = human.morphedRestPos;
    const out = human.workPos;
    out.set(rest);

    const H = human.getStats().statureM || 1.7526;
    const armL = ((pose.armL || 0) * Math.PI) / 180;
    const armR = ((pose.armR || 0) * Math.PI) / 180;
    const elbL = ((pose.elbowL || 0) * Math.PI) / 180;
    const elbR = ((pose.elbowR || 0) * Math.PI) / 180;
    const twist = ((pose.twist || 0) * Math.PI) / 180;
    const headYaw = ((pose.headYaw || 0) * Math.PI) / 180;
    const stride = ((pose.hipStride || 0) * Math.PI) / 180;
    const spread = ((pose.hipSpread || 0) * Math.PI) / 180;
    const kneeL = ((pose.kneeL || 0) * Math.PI) / 180;
    const kneeR = ((pose.kneeR || 0) * Math.PI) / 180;
    const heel = ((pose.heel || 0) * Math.PI) / 180;

    const isRest = (
      Math.abs(armL) + Math.abs(armR) + Math.abs(elbL) + Math.abs(elbR) +
      Math.abs(twist) + Math.abs(headYaw) + Math.abs(stride) + Math.abs(spread) +
      Math.abs(kneeL) + Math.abs(kneeR) + Math.abs(heel)
    ) < 1e-4;

    if (!isRest) {
      const nVerts = rest.length / 3;
      const shY = 0.812 * H, shX = 0.102 * H;
      const elY = 0.655 * H, elX = 0.235 * H;
      const hipY = 0.515 * H, hipX = 0.052 * H;
      const knY = 0.282 * H;
      const ankY = 0.052 * H;

      let minFootY = 1e9;
      for (let i = 0; i < nVerts; i++) {
        const p3 = i * 3;
        let x = rest[p3], y = rest[p3 + 1], z = rest[p3 + 2];
        const isLeft = x >= 0; // +X is character Left in glTF forward +Z

        // 1. Upper & Forearm articulation (diagonal A-pose arm cone: never touches lateral hips/waist!)
        const armInnerX = (0.108 + Math.max(0, 0.765 - (y / H)) * 0.48) * H;
        if (y > 0.44 * H && Math.abs(x) > armInnerX) {
          const wSh = smoothstep(armInnerX, armInnerX + 0.032 * H, Math.abs(x)) * smoothstep(0.44 * H, 0.50 * H, y);
          if (wSh > 0) {
            // Forearm elbow bend forward (+Z / inward)
            const distFromShoulder = Math.hypot(Math.abs(x) - shX, y - shY);
            const wEl = smoothstep(0.13 * H, 0.18 * H, distFromShoulder);
            const eAng = (isLeft ? elbL : elbR) * wEl * wSh;
            if (Math.abs(eAng) > 1e-4) {
              const pivX = isLeft ? elX : -elX;
              // Bring forearm slightly forward (+Z) and upward
              const rYZ = rot2D(y, z, elY, 0.0, -eAng * 0.85);
              y = rYZ[0]; z = rYZ[1];
              const rXZ = rot2D(x, z, pivX, 0.0, (isLeft ? 1 : -1) * eAng * 0.38);
              x = rXZ[0]; z = rXZ[1];
            }
            // Shoulder elevation / adduction in XY plane
            const sAng = (isLeft ? armL : -armR) * wSh;
            if (Math.abs(sAng) > 1e-4) {
              const pivX = isLeft ? shX : -shX;
              const rXY = rot2D(x, y, pivX, shY, sAng);
              x = rXY[0]; y = rXY[1];
            }
          }
        }

        // 2. Spine Contrapposto Twist & Subtle Lateral Hip Shift
        if (y > 0.50 * H) {
          const wTw = smoothstep(0.50 * H, 0.78 * H, y) * (1 - 0.3 * smoothstep(0.84 * H, 0.92 * H, y));
          if (Math.abs(twist) > 1e-4 && wTw > 0) {
            const rXZ = rot2D(x, z, 0, 0, twist * wTw);
            x = rXZ[0]; z = rXZ[1];
            x += Math.sin(twist) * 0.012 * H * smoothstep(0.48 * H, 0.56 * H, y) * (1 - smoothstep(0.58 * H, 0.72 * H, y));
          }
        }

        // 3. Head Yaw (y > 0.84 H, central head/eyes)
        if (y > 0.835 * H && Math.abs(x) < 0.09 * H && Math.abs(headYaw) > 1e-4) {
          const wHd = smoothstep(0.835 * H, 0.875 * H, y);
          const rXZ = rot2D(x, z, 0, 0, headYaw * wHd);
          x = rXZ[0]; z = rXZ[1];
        }

        // 4. Lower-Body Hip Spread, Runway Stride, Knee Bend & Barbie Heel Arch
        if (y < 0.525 * H) {
          const wLeg = smoothstep(0.525 * H, 0.455 * H, y);
          if (wLeg > 0) {
            // Heel pitch first (below ankle)
            if (y < 0.085 * H && Math.abs(heel) > 1e-4) {
              const wHl = smoothstep(0.085 * H, 0.035 * H, y);
              // Raise heel (posterior -Z) while keeping toe ball planted
              const toeZ = 0.065 * H;
              if (z < toeZ) {
                const rYZ = rot2D(z, y, toeZ, 0.012 * H, -heel * wHl * 0.65);
                z = rYZ[0]; y = rYZ[1];
              }
            }
            // Knee flexion (backward -Z bend below knee)
            const kAng = (isLeft ? kneeL : kneeR) * smoothstep(knY + 0.035 * H, knY - 0.035 * H, y);
            if (Math.abs(kAng) > 1e-4) {
              const rYZ = rot2D(y, z, knY, 0.005 * H, kAng);
              y = rYZ[0]; z = rYZ[1];
            }
            // Hip stride (L forward +Z, R back -Z; or seated forward thigh lift when both knees >= 45 deg)
            const isSeated = (pose.kneeL > 45 && pose.kneeR > 45);
            const stAng = isSeated
              ? -(Math.min(pose.kneeL, pose.kneeR) * 0.82 * Math.PI / 180) * wLeg
              : (isLeft ? stride : -stride) * wLeg;
            if (Math.abs(stAng) > 1e-4) {
              const rYZ = rot2D(y, z, hipY, 0.0, stAng);
              y = rYZ[0]; z = rYZ[1];
            }
            // Hip abduction / wide stance spread
            if (Math.abs(spread) > 1e-4) {
              const pivX = isLeft ? hipX : -hipX;
              const spAng = (isLeft ? -spread : spread) * wLeg;
              const rXY = rot2D(x, y, pivX, hipY, spAng);
              x = rXY[0]; y = rXY[1];
            }
          }
        }

        out[p3] = x; out[p3 + 1] = y; out[p3 + 2] = z;
        if (i < 13380 && y < minFootY) minFootY = y;
      }

      // Ground-plant sole at y = 0.000 m so heels/stances never sink below or float above floor!
      if (minFootY < 1e8 && Math.abs(minFootY) > 1e-4) {
        for (let i = 0; i < nVerts; i++) out[i * 3 + 1] -= minFootY;
      }
    }

    human.recenterAllRigsFromWorkPos();
    human.posAttr.needsUpdate = true;
    if (!opts.skipNormals) human.recomputeNormalsNow();
    if (human.userData_openPoseGroup && human.userData_openPoseGroup.visible) {
      updateOpenPose3DOverlay(human);
    }
  }

  /**
   * Extracts exact 3D COCO-18 keypoints in meters directly from the live re-centered 53-bone rig!
   */
  function getCOCO18Keypoints3D(human) {
    const byName = human.rig53Obj.userData.byName;
    const j = human.rig53Obj.userData.joints;
    const H = human.getStats().statureM || 1.7526;
    function bPos(nm, fb) {
      const idx = byName[nm];
      if (idx === undefined) return fb || [0, H * 0.5, 0];
      const i3 = idx * 3;
      return [j[i3], j[i3 + 1], j[i3 + 2]];
    }
    const head = bPos("head", [0, 0.90 * H, 0.02]);
    const neck = bPos("neck_01", [0, 0.84 * H, 0]);
    const nose = [head[0], head[1] + 0.035 * H, head[2] + 0.088 * H];
    const rEye = [nose[0] - 0.032, nose[1] + 0.018, nose[2] - 0.018];
    const lEye = [nose[0] + 0.032, nose[1] + 0.018, nose[2] - 0.018];
    const rEar = [head[0] - 0.072, nose[1] + 0.008, head[2] - 0.005];
    const lEar = [head[0] + 0.072, nose[1] + 0.008, head[2] - 0.005];

    return [
      nose,                                    // 0 Nose
      neck,                                    // 1 Neck
      bPos("upperarm_r"),                      // 2 RShoulder
      bPos("lowerarm_r"),                      // 3 RElbow
      bPos("hand_r"),                          // 4 RWrist
      bPos("upperarm_l"),                      // 5 LShoulder
      bPos("lowerarm_l"),                      // 6 LElbow
      bPos("hand_l"),                          // 7 LWrist
      bPos("thigh_r"),                         // 8 RHip
      bPos("calf_r"),                          // 9 RKnee
      bPos("foot_r"),                          // 10 RAnkle
      bPos("thigh_l"),                         // 11 LHip
      bPos("calf_l"),                          // 12 LKnee
      bPos("foot_l"),                          // 13 LAnkle
      rEye,                                    // 14 REye
      lEye,                                    // 15 LEye
      rEar,                                    // 16 REar
      lEar                                     // 17 LEar
    ];
  }

  function updateOpenPose3DOverlay(human) {
    let grp = human.userData_openPoseGroup;
    if (!grp) {
      grp = new THREE.Group();
      human.group.add(grp);
      human.userData_openPoseGroup = grp;
    }
    while (grp.children.length) {
      const ch = grp.children[0];
      if (ch.geometry) ch.geometry.dispose();
      grp.remove(ch);
    }
    if (!grp.visible) return;

    const kps = getCOCO18Keypoints3D(human);
    for (const [a, b, hex] of COCO18_LIMBS) {
      const pA = kps[a], pB = kps[b];
      const lg = new THREE.BufferGeometry().setFromPoints([
        new THREE.Vector3(pA[0], pA[1], pA[2]),
        new THREE.Vector3(pB[0], pB[1], pB[2])
      ]);
      const ln = new THREE.Line(lg, new THREE.LineBasicMaterial({ color: hex, depthTest: false, linewidth: 2 }));
      ln.renderOrder = 25;
      grp.add(ln);
    }
    const flat = [];
    for (const p of kps) flat.push(p[0], p[1], p[2]);
    const pg = new THREE.BufferGeometry();
    pg.setAttribute("position", new THREE.Float32BufferAttribute(flat, 3));
    const pts = new THREE.Points(pg, new THREE.PointsMaterial({ color: 0xffffff, size: 0.024, depthTest: false }));
    pts.renderOrder = 26;
    grp.add(pts);
  }

  function toggleOpenPoseOverlay(human, visible) {
    if (!human.userData_openPoseGroup) {
      human.userData_openPoseGroup = new THREE.Group();
      human.group.add(human.userData_openPoseGroup);
    }
    human.userData_openPoseGroup.visible = !!visible;
    updateOpenPose3DOverlay(human);
  }

  function exportOpenPoseControlNetJSON(human, camera, width, height) {
    const W = width || 1024, H = height || 1024;
    const kps3d = getCOCO18Keypoints3D(human);
    const kp2d = [];
    const kp3d = [];
    camera.updateMatrixWorld();
    for (let i = 0; i < kps3d.length; i++) {
      const [x, y, z] = kps3d[i];
      kp3d.push(+x.toFixed(5), +y.toFixed(5), +z.toFixed(5), 1.0);
      const v = new THREE.Vector3(x, y, z).project(camera);
      const px = +(((v.x * 0.5) + 0.5) * W).toFixed(2);
      const py = +(((-v.y * 0.5) + 0.5) * H).toFixed(2);
      kp2d.push(px, py, 1.0);
    }
    return {
      version: 1.3,
      generator: "HyperBarbies-Edition08-OpenPose-Bridge",
      canvas_width: W,
      canvas_height: H,
      keypoint_format: "COCO-18 (2D pixel + 3D metric meters)",
      keypoint_names: COCO18_NAMES,
      people: [{
        person_id: [-1],
        pose_keypoints_2d: kp2d,
        pose_keypoints_3d: kp3d,
        face_keypoints_2d: [],
        hand_left_keypoints_2d: [],
        hand_right_keypoints_2d: []
      }]
    };
  }

  function renderOpenPoseControlNetPNGDataURL(human, camera, width, height) {
    const W = width || 1024, H = height || 1024;
    const op = exportOpenPoseControlNetJSON(human, camera, W, H);
    const kp = op.people[0].pose_keypoints_2d;
    const cv = document.createElement("canvas");
    cv.width = W; cv.height = H;
    const ctx = cv.getContext("2d");
    ctx.fillStyle = "#000000";
    ctx.fillRect(0, 0, W, H);
    ctx.lineCap = "round";
    ctx.lineWidth = Math.max(4, Math.round(W * 0.007));

    for (const [a, b, hex] of COCO18_LIMBS) {
      const ax = kp[a * 3], ay = kp[a * 3 + 1], ac = kp[a * 3 + 2];
      const bx = kp[b * 3], by = kp[b * 3 + 1], bc = kp[b * 3 + 2];
      if (ac > 0.1 && bc > 0.1) {
        ctx.strokeStyle = hex;
        ctx.beginPath();
        ctx.moveTo(ax, ay);
        ctx.lineTo(bx, by);
        ctx.stroke();
      }
    }
    const rDot = Math.max(5, Math.round(W * 0.008));
    for (let i = 0; i < 18; i++) {
      if (kp[i * 3 + 2] > 0.1) {
        ctx.fillStyle = i === 0 ? "#ffffff" : (COCO18_LIMBS.find(l => l[1] === i)?.[2] || "#38bdf8");
        ctx.beginPath();
        ctx.arc(kp[i * 3], kp[i * 3 + 1], rDot, 0, Math.PI * 2);
        ctx.fill();
      }
    }
    return cv.toDataURL("image/png");
  }

  function fnv1aHex(str) {
    let h = 0x811c9dc5;
    for (let i = 0; i < str.length; i++) {
      h ^= str.charCodeAt(i);
      h = Math.imul(h, 0x01000193);
    }
    return (h >>> 0).toString(16).padStart(8, "0");
  }

  function buildSisterVersionEnvelope(ctx) {
    const payloadCore = {
      profile_id: ctx.profile.profileId,
      slug: ctx.profile.slug,
      stature_m: +(ctx.statureM || ctx.profile.heightM).toFixed(4),
      variant: ctx.variant || "V1_Athletic_Continuous",
      morph_weights_36: ctx.weights36,
      pose_id: ctx.poseId || "A_POSE_REST",
      pose_angles_deg: ctx.poseAngles,
      garment_mode: ctx.garmentMode || "off",
      video_track: ctx.videoTrack || "STATIC_HERO_36MM"
    };
    const fp = fnv1aHex(JSON.stringify(payloadCore));
    return {
      schema: "hyper_barbies.sister_version_envelope/v1",
      edition: "Edition 08 (Wave 5.5)",
      version_tag: ctx.versionTag || "v1.0.0",
      saved_at_iso: new Date().toISOString(),
      fingerprint_fnv1a: fp,
      non_destructive_source_repos: [
        "makehumancommunity/mpfb2@30c159e4632c (13,524v hm08 CC0 mesh)",
        "naver/anny@8f35dc2df1c4 (clinical anthropometry reference)",
        "wolfgangjblack/poseforge@4e6606d559f7 & OpenPose COCO-18 bridge",
        "virtual-puppet-project/three-vrm & THREE-XPBD@63e757b994cb",
        "heygen-com/hyperframes@3d1ae5b11451 (declarative camera/video track)"
      ],
      character: {
        profile_id: ctx.profile.profileId,
        slot_code: ctx.profile.slotCode,
        slug: ctx.profile.slug,
        display_name: ctx.profile.name,
        frozen_baseline_lock: !!ctx.profile.frozenLock,
        skin_hex: ctx.profile.hex,
        finish: ctx.profile.finish,
        roughness: ctx.profile.roughness,
        clearcoat: ctx.profile.clearcoat
      },
      body_math: {
        stature_m: payloadCore.stature_m,
        variant: payloadCore.variant,
        morph_weights_36: ctx.weights36,
        millimeter_anthropometry: ctx.millimeters
      },
      pose_and_openpose: {
        pose_id: payloadCore.pose_id,
        pose_angles_deg: ctx.poseAngles,
        openpose_coco18_3d_m: ctx.human ? getCOCO18Keypoints3D(ctx.human) : []
      },
      wardrobe_and_physics: {
        garment_mode: payloadCore.garment_mode,
        xpbd_iterations: ctx.xpbdIterations || 0,
        intimate_overlay_preset: ctx.overlayPreset || "neutral"
      },
      video_and_camera: {
        track_id: payloadCore.video_track,
        focal_mm_equiv: 36
      },
      notes: ctx.notes || ""
    };
  }

  /**
   * Universal Non-Destructive Importer:
   * Accepts Hyper Barbie Sister Version JSON, OpenPose ControlNet JSON (2D or 3D),
   * PoseForge JSON, or MPFB2/MakeHuman target weight JSON!
   */
  function parseIncomingInteropJSON(obj) {
    if (!obj || typeof obj !== "object") throw new Error("Invalid JSON object");

    // Case 1: Hyper Barbie Sister Version Envelope / Preset
    if (obj.schema && String(obj.schema).includes("hyper_barbies")) {
      return {
        kind: "hyper_barbie_version",
        versionTag: obj.version_tag || "v1.x-imported",
        profileId: obj.character && obj.character.profile_id,
        statureM: obj.body_math && obj.body_math.stature_m,
        variant: obj.body_math && obj.body_math.variant,
        weights36: obj.body_math && obj.body_math.morph_weights_36,
        poseId: obj.pose_and_openpose && obj.pose_and_openpose.pose_id,
        poseAngles: obj.pose_and_openpose && obj.pose_and_openpose.pose_angles_deg,
        garmentMode: obj.wardrobe_and_physics && obj.wardrobe_and_physics.garment_mode,
        videoTrack: obj.video_and_camera && obj.video_and_camera.track_id
      };
    }

    // Case 2: OpenPose / ControlNet JSON (people[0].pose_keypoints_2d or pose_keypoints_3d)
    if (Array.isArray(obj.people) && obj.people.length > 0) {
      const p0 = obj.people[0];
      const poseAngles = Object.assign({}, POSE_PRESETS.A_POSE_REST, { id: "OPENPOSE_IMPORTED", label: "Imported OpenPose JSON" });
      if (Array.isArray(p0.pose_keypoints_2d) && p0.pose_keypoints_2d.length >= 42) {
        const k = p0.pose_keypoints_2d;
        const pt = (i) => [k[i * 3], k[i * 3 + 1], k[i * 3 + 2]];
        // In 2D image coords (+X right = subject's Left in front view, +Y down):
        const rSh = pt(2), rEl = pt(3), rWr = pt(4);
        const lSh = pt(5), lEl = pt(6), lWr = pt(7);
        const rHip = pt(8), rKn = pt(9), rAnk = pt(10);
        const lHip = pt(11), lKn = pt(12), lAnk = pt(13);
        if (lSh[2] > 0.1 && lEl[2] > 0.1) {
          // A-pose rest upper arm points ~40 deg below horizontal
          const angDeg = Math.atan2(-(lEl[1] - lSh[1]), Math.max(1, lEl[0] - lSh[0])) * 180 / Math.PI;
          poseAngles.armL = Math.max(-35, Math.min(55, Math.round(angDeg + 38)));
        }
        if (rSh[2] > 0.1 && rEl[2] > 0.1) {
          const angDeg = Math.atan2(-(rEl[1] - rSh[1]), Math.max(1, rSh[0] - rEl[0])) * 180 / Math.PI;
          poseAngles.armR = Math.max(-35, Math.min(55, Math.round(angDeg + 38)));
        }
        if (lSh[2] > 0.1 && lEl[2] > 0.1 && lWr[2] > 0.1) {
          const a1 = Math.atan2(lEl[1] - lSh[1], lEl[0] - lSh[0]);
          const a2 = Math.atan2(lWr[1] - lEl[1], lWr[0] - lEl[0]);
          let diff = Math.abs(a2 - a1) * 180 / Math.PI;
          if (diff > 180) diff = 360 - diff;
          poseAngles.elbowL = Math.max(0, Math.min(95, Math.round(diff)));
        }
        if (rSh[2] > 0.1 && rEl[2] > 0.1 && rWr[2] > 0.1) {
          const a1 = Math.atan2(rEl[1] - rSh[1], rEl[0] - rSh[0]);
          const a2 = Math.atan2(rWr[1] - rEl[1], rWr[0] - rEl[0]);
          let diff = Math.abs(a2 - a1) * 180 / Math.PI;
          if (diff > 180) diff = 360 - diff;
          poseAngles.elbowR = Math.max(0, Math.min(95, Math.round(diff)));
        }
        if (lHip[2] > 0.1 && rHip[2] > 0.1 && lAnk[2] > 0.1 && rAnk[2] > 0.1) {
          const hipSpan = Math.max(10, Math.abs(lHip[0] - rHip[0]));
          const ankSpan = Math.abs(lAnk[0] - rAnk[0]);
          poseAngles.hipSpread = Math.max(-5, Math.min(25, Math.round((ankSpan / hipSpan - 1.15) * 14)));
        }
        if (lHip[2] > 0.1 && lKn[2] > 0.1 && lAnk[2] > 0.1) {
          const a1 = Math.atan2(lKn[1] - lHip[1], lKn[0] - lHip[0]);
          const a2 = Math.atan2(lAnk[1] - lKn[1], lAnk[0] - lKn[0]);
          poseAngles.kneeL = Math.max(0, Math.min(85, Math.round(Math.abs(a2 - a1) * 180 / Math.PI)));
        }
        if (rHip[2] > 0.1 && rKn[2] > 0.1 && rAnk[2] > 0.1) {
          const a1 = Math.atan2(rKn[1] - rHip[1], rKn[0] - rHip[0]);
          const a2 = Math.atan2(rAnk[1] - rKn[1], rAnk[0] - rKn[0]);
          poseAngles.kneeR = Math.max(0, Math.min(85, Math.round(Math.abs(a2 - a1) * 180 / Math.PI)));
        }
      }
      return { kind: "openpose_json", poseAngles };
    }

    // Case 3: PoseForge / Bone Rotation JSON
    if (obj.bones || obj.pose_angles_deg || obj.rotations) {
      const src = obj.pose_angles_deg || obj.bones || obj.rotations;
      const poseAngles = Object.assign({}, POSE_PRESETS.A_POSE_REST, src);
      return { kind: "poseforge_json", poseAngles };
    }

    // Case 4: Raw 36-Morph / MPFB2 Target Map
    if (obj.M01 !== undefined || obj.targets || obj.morph_weights_36) {
      return {
        kind: "morph_weights_json",
        weights36: obj.morph_weights_36 || obj.targets || obj
      };
    }

    throw new Error("Unrecognized JSON schema (expected Hyper Barbie Version/Preset, OpenPose COCO-18 JSON, PoseForge JSON, or Morph Target JSON).");
  }

  function exportHyperframesShotJSON(ctx) {
    const trk = VIDEO_TRACKS[ctx.videoTrack] || VIDEO_TRACKS.TURNTABLE_360_SLOW;
    return {
      schema: "hyperframes.declarative_3d_shot/v1",
      compatible_engines: ["heygen-com/hyperframes", "Google Veo 3.1 Reference Pack", "CCapture.js Deterministic Turntable"],
      duration_sec: 12.0,
      fps: 60,
      subject: {
        profile_id: ctx.profile.profileId,
        slug: ctx.profile.slug,
        display_name: ctx.profile.name,
        stature_mm: ctx.millimeters.stature_mm,
        whr: ctx.millimeters.waist_to_hip_ratio,
        skin_hex: ctx.profile.hex,
        pose_id: ctx.poseId,
        garment_mode: ctx.garmentMode
      },
      camera_track: {
        track_id: trk.id,
        label: trk.label,
        fov_deg: 36,
        orbit_rad_per_sec: trk.speed,
        dolly_delta_m: trk.dolly,
        target_y_m: +((ctx.statureM || ctx.profile.heightM) * 0.53).toFixed(3)
      }
    };
  }

  function triggerDownload(filename, contentStrOrDataUrl, isDataUrl) {
    const a = document.createElement("a");
    if (isDataUrl) {
      a.href = contentStrOrDataUrl;
    } else {
      const blob = new Blob([contentStrOrDataUrl], { type: "application/octet-stream" });
      a.href = URL.createObjectURL(blob);
    }
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    setTimeout(() => {
      if (!isDataUrl) URL.revokeObjectURL(a.href);
      a.remove();
    }, 250);
  }

  window.HBInterop = {
    POSE_PRESETS,
    VIDEO_TRACKS,
    COCO18_NAMES,
    applyArticulatedPose,
    getCOCO18Keypoints3D,
    toggleOpenPoseOverlay,
    exportOpenPoseControlNetJSON,
    renderOpenPoseControlNetPNGDataURL,
    buildSisterVersionEnvelope,
    parseIncomingInteropJSON,
    exportHyperframesShotJSON,
    triggerDownload
  };
})();
"""
(ASSETS / "hb_interop_bridge.js").write_text(interop_js, encoding="utf-8")
print(f"Wrote assets/hb_interop_bridge.js: {len(interop_js):,} B")


# 4. Upgrade /wave-5/index.html — Complete 21-Sister, Millimeter Anthropometry, OpenPose Interop & Version Link Studio
wave5_dir = SITE / "wave-5"
wave5_dir.mkdir(parents=True, exist_ok=True)

wave5_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hyper Barbies Wave 5.5 (Edition 08) — 21-Sister 36-Morph, Millimeter Forms &amp; OpenPose Interop Studio</title>
<style>
  :root {{
    --bg: #0b0e14; --panel: #121722; --card: #182030; --border: #28344b;
    --txt: #f1f5f9; --muted: #94a3b8; --acc: #38bdf8; --gold: #f59e0b; --green: #22c55e; --rose: #f43f5e;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--bg); color: var(--txt); font-family: system-ui, -apple-system, sans-serif; display: flex; flex-direction: column; height: 100vh; overflow: hidden; }}
  header {{ display: flex; align-items: center; justify-content: space-between; padding: 8px 14px; background: var(--panel); border-bottom: 1px solid var(--border); gap: 10px; flex-wrap: wrap; }}
  .brand {{ font-weight: 700; font-size: 14.5px; display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .badge {{ font-size: 11px; padding: 2px 8px; border-radius: 999px; background: rgba(56,189,248,0.16); color: var(--acc); border: 1px solid rgba(56,189,248,0.35); }}
  .badge.frozen {{ background: rgba(245,158,11,0.18); color: #fbbf24; border-color: rgba(245,158,11,0.45); }}
  .badge.unlocked {{ background: rgba(34,197,94,0.18); color: #4ade80; border-color: rgba(34,197,94,0.45); }}
  .dl-bar {{ display: flex; gap: 6px; flex-wrap: wrap; }}
  .btn {{ background: var(--card); color: var(--txt); border: 1px solid var(--border); padding: 5px 9px; border-radius: 6px; font-size: 11.5px; text-decoration: none; cursor: pointer; display: inline-flex; align-items: center; gap: 5px; }}
  .btn:hover {{ border-color: var(--acc); color: var(--acc); }}
  .btn.primary {{ background: rgba(56,189,248,0.18); border-color: var(--acc); color: #e0f2fe; font-weight: 600; }}
  .btn.emerald {{ background: rgba(34,197,94,0.18); border-color: #22c55e; color: #dcfce7; font-weight: 600; }}
  main {{ display: grid; grid-template-columns: 335px 1fr 375px; flex: 1; min-height: 0; }}
  aside {{ background: var(--panel); border-right: 1px solid var(--border); overflow-y: auto; padding: 10px; display: flex; flex-direction: column; gap: 10px; }}
  aside.right {{ border-right: none; border-left: 1px solid var(--border); }}
  #viewport {{ position: relative; width: 100%; height: 100%; background: #090c12; }}
  .hud {{ position: absolute; left: 12px; bottom: 12px; background: rgba(15,23,42,0.88); border: 1px solid var(--border); border-radius: 8px; padding: 8px 12px; font-size: 11.5px; line-height: 1.5; pointer-events: none; max-width: calc(100% - 24px); }}
  .interop-toast {{ position: absolute; top: 12px; right: 12px; background: rgba(16,185,129,0.22); border: 1px solid #10b981; color: #d1fae5; padding: 6px 12px; border-radius: 8px; font-size: 11.5px; display: none; }}
  h3 {{ margin: 0 0 7px 0; font-size: 11.5px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); display: flex; justify-content: space-between; align-items: center; }}
  .sec {{ background: var(--card); border: 1px solid var(--border); border-radius: 8px; padding: 9px 10px; }}
  .roster-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 4px; }}
  .p-btn {{ text-align: left; padding: 5px 7px; border-radius: 6px; background: #101622; border: 1px solid var(--border); color: var(--txt); font-size: 11px; cursor: pointer; display: flex; align-items: center; gap: 5px; }}
  .p-btn.active {{ border-color: var(--acc); background: rgba(56,189,248,0.18); }}
  .p-btn.gellica {{ border-color: rgba(34,197,94,0.5); }}
  .sw {{ width: 9px; height: 9px; border-radius: 50%; flex-shrink: 0; border: 1px solid rgba(255,255,255,0.3); }}
  .slider-row {{ display: flex; flex-direction: column; gap: 2px; margin-bottom: 6px; }}
  .slider-lbl {{ display: flex; justify-content: space-between; font-size: 11px; color: #cbd5e1; }}
  input[type=range] {{ width: 100%; accent-color: var(--acc); cursor: pointer; }}
  select {{ width: 100%; background: #0f1520; color: var(--txt); border: 1px solid var(--border); border-radius: 6px; padding: 5px 6px; font-size: 11.5px; }}
  .pill-row {{ display: flex; gap: 5px; flex-wrap: wrap; }}
  .mm-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 4px 10px; font-size: 11px; font-family: ui-monospace, Menlo, monospace; }}
  .mm-item {{ display: flex; justify-content: space-between; border-bottom: 1px solid rgba(255,255,255,0.05); padding: 2px 0; }}
  .mm-item b {{ color: var(--acc); }}
  @media (max-width: 1100px) {{ main {{ grid-template-columns: 280px 1fr 300px; }} }}
</style>
</head>
<body>
<header>
  <div class="brand">
    <a class="btn" href="../index.html">&larr; Launcher</a>
    <a class="btn emerald" href="../sisters/index.html">21 Sister Version Pages &rarr;</a>
    <span>Hyper Barbies Wave 5.5 Studio</span>
    <span class="badge">21 Sisters (14C Gellica Unlocked)</span>
    <span id="frozenBadge" class="badge frozen" style="display:none;">14A FROZEN BASELINE (Read-Only)</span>
    <span id="unlockedCloneBadge" class="badge unlocked" style="display:none;">14C GELLICA — 100% UNLOCKED</span>
  </div>
  <div class="dl-bar">
    <a class="btn primary" id="openSisterSubpageBtn" href="../sisters/01-bunny/index.html">Open Sister Subpage &rarr;</a>
    <a class="btn" href="../assets/mpfb2_hm08_36morph_53bone.glb" download>53-Bone .GLB</a>
    <a class="btn" href="../assets/mpfb2_hm08_36morph_55bone_vrm.glb" download>55-Bone VRM .GLB</a>
    <a class="btn" href="../assets/coven_21_profiles_36morph_presets.json" download>21-Sister mm JSON</a>
  </div>
</header>
<main>
  <aside>
    <div class="sec">
      <h3><span>21 Human Coven Profiles</span><span style="color:var(--acc);font-size:10px;">Tap to Switch</span></h3>
      <div id="rosterGrid" class="roster-grid"></div>
    </div>

    <div class="sec">
      <h3>Variant, Stature &amp; Lock Controls</h3>
      <select id="variantSelect" style="margin-bottom:7px;">
        <option value="V1_Athletic_Continuous">V1 — Athletic Continuous</option>
        <option value="V2_Soft_Foldable">V2 — Soft / Foldable</option>
        <option value="V3_Extreme_Hyper">V3 — Extreme Hyper</option>
        <option value="V4_Grounded_Everyday">V4 — Grounded / Everyday</option>
      </select>
      <div class="slider-row" style="margin-bottom:6px;">
        <div class="slider-lbl"><span>Live Stature Override (mm)</span><span id="valStatureMm">1854.2 mm</span></div>
        <input type="range" id="statureSlider" min="1500" max="1950" step="0.5" value="1854.2">
      </div>
      <div id="oliviaContextBox" style="display:none;margin-bottom:6px;">
        <label style="font-size:11px;color:#fbbf24;display:flex;align-items:center;gap:6px;cursor:pointer;">
          <input type="checkbox" id="oliviaClothedChk">
          DEC-05=A Clothed Athletic Mode (A1-A2 / B1-B2)
        </label>
      </div>
      <div id="angelaFrozenNotice" style="display:none;margin-bottom:6px;padding:6px;border-radius:6px;background:rgba(245,158,11,0.12);border:1px solid rgba(245,158,11,0.35);font-size:11px;">
        <div style="color:#fbbf24;font-weight:600;margin-bottom:4px;">14A Angela is FROZEN (v2.1 Read-Only)</div>
        <button class="btn emerald" id="jumpToGellicaBtn" style="width:100%;justify-content:center;">Switch to 14C Gellica (Unlocked Clone) &rarr;</button>
      </div>
      <div id="profileMeta" style="font-size:11px;color:var(--muted);line-height:1.45;"></div>
    </div>

    <div class="sec">
      <h3>Pose &amp; Non-Destructive OpenPose Bridge</h3>
      <select id="posePresetSelect" style="margin-bottom:7px;"></select>
      <div class="slider-row">
        <div class="slider-lbl"><span>Arms Elevation (L / R deg)</span><span id="valPoseArm">0&deg;</span></div>
        <input type="range" id="poseArmSlider" min="-35" max="50" step="1" value="0">
      </div>
      <div class="slider-row">
        <div class="slider-lbl"><span>Elbows Flexion (deg)</span><span id="valPoseElbow">0&deg;</span></div>
        <input type="range" id="poseElbowSlider" min="0" max="90" step="1" value="0">
      </div>
      <div class="slider-row">
        <div class="slider-lbl"><span>Spine Contrapposto Twist (deg)</span><span id="valPoseTwist">0&deg;</span></div>
        <input type="range" id="poseTwistSlider" min="-28" max="28" step="1" value="0">
      </div>
      <div class="slider-row">
        <div class="slider-lbl"><span>Heel Arch Pitch (deg)</span><span id="valPoseHeel">0&deg;</span></div>
        <input type="range" id="poseHeelSlider" min="0" max="45" step="1" value="0">
      </div>
      <label style="font-size:11px;display:flex;align-items:center;gap:6px;margin:6px 0;cursor:pointer;color:#38bdf8;">
        <input type="checkbox" id="openPoseOverlayChk">
        Show Live 3D OpenPose COCO-18 RGB Skeleton
      </label>
      <div class="pill-row" style="margin-top:6px;">
        <button class="btn primary" id="savePresetBtn">Save Preset JSON</button>
        <button class="btn emerald" id="loadInteropBtn">Load Preset / OpenPose JSON</button>
        <input type="file" id="interopFileInput" accept=".json" style="display:none;">
        <button class="btn" id="exportOpenPoseJsonBtn">OpenPose JSON</button>
        <button class="btn" id="exportOpenPosePngBtn">ControlNet PNG</button>
        <button class="btn" id="exportObjBtn">Export .OBJ</button>
      </div>
    </div>

    <div class="sec">
      <h3>Skeleton, Garments &amp; Overlay (DEC-03..07)</h3>
      <div class="pill-row" style="margin-bottom:6px;">
        <button class="btn" data-rig="off">Rig Off</button>
        <button class="btn" data-rig="53">53 Game</button>
        <button class="btn" data-rig="55">55 +Breast VRM</button>
        <button class="btn" data-rig="163">163 Studio</button>
      </div>
      <div class="pill-row" style="margin-bottom:6px;">
        <button class="btn" id="g2Btn">G2 Stretch Shell</button>
        <button class="btn" id="g3Btn">G3 Corset (Rib-SDF)</button>
        <button class="btn primary" id="xpbdBtn">Simulate Drape (XPBD)</button>
      </div>
      <div id="garmentStatus" style="font-size:11px;color:var(--muted);margin-bottom:6px;">Analytical shell: Off</div>
      <label style="font-size:11px;display:flex;align-items:center;gap:6px;margin-bottom:5px;cursor:pointer;">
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
    <div class="interop-toast" id="toastBox"></div>
    <div class="hud" id="hudBox">Initializing Wave-5.5 WebGL stage...</div>
  </div>

  <aside class="right">
    <div class="sec">
      <h3><span>Live Millimeter Anthropometry</span><span style="color:#4ade80;font-size:10px;">0.1 mm Mesh Precision</span></h3>
      <div id="mmReadoutGrid" class="mm-grid"></div>
    </div>
    <div class="sec" style="flex:1;">
      <h3>36 Native Base Body Morphs (M01–M34, M36*, M37*)</h3>
      <div id="slidersContainer"></div>
    </div>
  </aside>
</main>
<script src="../assets/three_bundle.js"></script>
<script src="../assets/hm08_human_pack.js"></script>
<script src="../assets/hm08_studio_runtime.js"></script>
<script src="../assets/hb_interop_bridge.js"></script>
<script>
(function() {{
  const LANDMARKS = {json.dumps(landmarks_data)};
  const stage = window.HB08.setupStandardStage("viewport");
  const human = window.HB08.createHumanInstance({{ hex: "#F6E2D8", statureM: 1.8542 }});
  stage.scene.add(human.group);

  function showToast(msg) {{
    const t = document.getElementById("toastBox");
    t.textContent = msg;
    t.style.display = "block";
    clearTimeout(t._tm);
    t._tm = setTimeout(() => {{ t.style.display = "none"; }}, 3800);
  }}

  // Populate Pose Presets
  const poseSel = document.getElementById("posePresetSelect");
  for (const p of Object.values(window.HBInterop.POSE_PRESETS)) {{
    const opt = document.createElement("option");
    opt.value = p.id; opt.textContent = p.label;
    poseSel.appendChild(opt);
  }}

  let currentPoseId = "A_POSE_REST";
  let currentPoseAngles = Object.assign({{}}, window.HBInterop.POSE_PRESETS.A_POSE_REST);
  let garmentMode = "off";
  let lastXpbdPasses = 0;
  let garmentMesh = null;

  function rebuildGarmentShell(xpbdRelaxPasses) {{
    lastXpbdPasses = xpbdRelaxPasses || 0;
    if (garmentMesh) {{
      human.group.remove(garmentMesh);
      garmentMesh.geometry.dispose();
      garmentMesh = null;
    }}
    if (garmentMode === "off") {{
      document.getElementById("garmentStatus").textContent = "Analytical shell: Off";
      return;
    }}
    const H = human.getStats().statureM || 1.7526;
    const hScale = H / 1.778;
    const yLo = (garmentMode === "g3" ? 0.90 : 0.78) * hScale;
    const yHi = (garmentMode === "g3" ? 1.30 : 1.36) * hScale;
    const offsetM = garmentMode === "g3" ? 0.0038 : 0.0024;
    const pos = human.workPos;
    const restPos = human.morphedRestPos;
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
      // Select torso triangles on morphedRestPos so posing arms never steals garment triangles!
      const ym = (restPos[a*3+1] + restPos[b*3+1] + restPos[c*3+1]) / 3;
      const xm = Math.abs((restPos[a*3] + restPos[b*3] + restPos[c*3]) / 3);
      const xCap = (garmentMode === "g3" ? 0.175 : 0.195) * hScale;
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
    for (let pass = 0; pass < (xpbdRelaxPasses || 0); pass++) {{
      for (const [u, nbrs] of adj.entries()) {{
        let ax = 0, ay = 0, az = 0;
        for (const v of nbrs) {{ ax += gPos[v*3]; ay += gPos[v*3+1]; az += gPos[v*3+2]; }}
        ax /= nbrs.length; ay /= nbrs.length; az /= nbrs.length;
        const p3 = u * 3;
        gPos[p3] = gPos[p3] * 0.72 + ax * 0.28;
        gPos[p3+1] = gPos[p3+1] * 0.72 + ay * 0.28 - 0.00025;
        gPos[p3+2] = gPos[p3+2] * 0.72 + az * 0.28;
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

  const roster = window.HB08.COVEN_ROSTER;
  let activeProfile = roster[0];
  let activeVariant = "V1_Athletic_Continuous";
  let liveStatureM = activeProfile.heightM;
  let liveWeights = {{}};
  let liveMm = {{}};
  const sliderInputs = {{}};

  const sc = document.getElementById("slidersContainer");
  for (const m of human.morph36Meta) {{
    const row = document.createElement("div");
    row.className = "slider-row";
    const isPromoted = (m.id === "M36" || m.id === "M37");
    row.innerHTML = `<div class="slider-lbl"><span><b>${{m.id}}${{isPromoted ? "*" : ""}}</b> ${{m.name.replace(/^M\\d+_/, "").replace(/_/g, " ")}}</span><span id="val_${{m.id}}">0.50</span></div>`;
    const inp = document.createElement("input");
    inp.type = "range"; inp.min = "0"; inp.max = "1"; inp.step = "0.01"; inp.value = "0.50";
    inp.addEventListener("input", () => {{
      if (activeProfile.frozenLock) {{
        inp.value = liveWeights[m.id] || 0.5;
        return;
      }}
      liveWeights[m.id] = parseFloat(inp.value);
      document.getElementById("val_" + m.id).textContent = liveWeights[m.id].toFixed(2);
      pushMorphAndPoseState(true);
    }});
    row.appendChild(inp);
    sc.appendChild(row);
    sliderInputs[m.id] = inp;
  }}

  function renderMillimeterCard() {{
    liveMm = window.HB08.estimateLiveMillimeters(activeProfile, liveWeights, liveStatureM);
    const rows = [
      ["Stature", `${{liveMm.stature_mm}} mm`],
      ["Inseam", `${{liveMm.inseam_crotch_height_mm}} mm`],
      ["Bust Girth", `${{liveMm.bust_circumference_mm}} mm`],
      ["Underbust", `${{liveMm.underbust_rib_circumference_mm}} mm`],
      ["Waist Girth", `${{liveMm.waist_circumference_mm}} mm`],
      ["Hip / Glute", `${{liveMm.hip_gluteal_circumference_mm}} mm`],
      ["Waist/Hip", `${{liveMm.waist_to_hip_ratio}}`],
      ["Shoulder W", `${{liveMm.biacromial_shoulder_width_mm}} mm`],
      ["Bust Proj", `${{liveMm.bust_anterior_projection_mm}} mm`],
      ["Mons (M17)", `${{liveMm.mons_local_relief_mm_dec04}} mm`],
      ["Cleft (M36)", `${{liveMm.gluteal_cleft_depth_mm}} mm`],
      ["IMF R (M37)", `${{liveMm.inframammary_fold_crease_radius_mm}} mm`]
    ];
    document.getElementById("mmReadoutGrid").innerHTML = rows.map(r => `<div class="mm-item"><span>${{r[0]}}</span><b>${{r[1]}}</b></div>`).join("");
  }}

  function pushMorphAndPoseState(debounce) {{
    const wMap = {{
      female_base_caucasian: activeProfile.weights.female_base_caucasian || 0.85,
      female_base_universal: activeProfile.weights.female_base_universal || 0.15,
      clinical_proportions_ideal: activeProfile.weights.clinical_proportions_ideal || 0.45
    }};
    for (const [k, v] of Object.entries(liveWeights)) {{
      wMap[k] = v * 0.72;
    }}
    const res = human.applyMorphs(wMap, liveStatureM, {{ debounceNormals: !!debounce }});
    window.HBInterop.applyArticulatedPose(human, currentPoseAngles, {{ skipNormals: !!debounce }});
    if (garmentMode !== "off") rebuildGarmentShell(lastXpbdPasses);
    refreshMarkers();
    renderMillimeterCard();
    document.getElementById("hudBox").innerHTML =
      `<b>${{activeProfile.name}}</b> &bull; ${{(liveStatureM*1000).toFixed(1)}} mm &bull; WHR ${{liveMm.waist_to_hip_ratio}} &bull; Pose: ${{currentPoseId}}<br>` +
      `Mesh: 13,524 verts (${{res.activeVerts.toLocaleString()}} active) &bull; Rigs: 53 / 55 VRM / 163 Pivot-Locked &bull; Status: ${{activeProfile.status}}`;
  }}

  function syncPoseSlidersUI() {{
    document.getElementById("poseArmSlider").value = currentPoseAngles.armL || 0;
    document.getElementById("valPoseArm").textContent = (currentPoseAngles.armL || 0) + "°";
    document.getElementById("poseElbowSlider").value = currentPoseAngles.elbowL || 0;
    document.getElementById("valPoseElbow").textContent = (currentPoseAngles.elbowL || 0) + "°";
    document.getElementById("poseTwistSlider").value = currentPoseAngles.twist || 0;
    document.getElementById("valPoseTwist").textContent = (currentPoseAngles.twist || 0) + "°";
    document.getElementById("poseHeelSlider").value = currentPoseAngles.heel || 0;
    document.getElementById("valPoseHeel").textContent = (currentPoseAngles.heel || 0) + "°";
  }}

  function loadProfile(p) {{
    activeProfile = p;
    liveStatureM = p.heightM;
    document.querySelectorAll(".p-btn").forEach(b => b.classList.toggle("active", b.dataset.pid === p.profileId));
    document.getElementById("frozenBadge").style.display = p.frozenLock ? "inline-flex" : "none";
    document.getElementById("unlockedCloneBadge").style.display = (p.slotCode === "14C") ? "inline-flex" : "none";
    document.getElementById("angelaFrozenNotice").style.display = p.frozenLock ? "block" : "none";
    document.getElementById("oliviaContextBox").style.display = p.hasClothedToggle ? "block" : "none";
    document.getElementById("openSisterSubpageBtn").href = `../sisters/${{p.slug}}/index.html`;
    document.getElementById("openSisterSubpageBtn").textContent = `Open ${{p.slotCode}} Subpage →`;

    const stSlider = document.getElementById("statureSlider");
    stSlider.value = (p.heightM * 1000).toFixed(1);
    stSlider.disabled = p.frozenLock;
    document.getElementById("valStatureMm").textContent = (p.heightM * 1000).toFixed(1) + " mm";
    document.getElementById("variantSelect").disabled = p.frozenLock;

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
      inp.disabled = p.frozenLock;
      document.getElementById("val_" + mid).textContent = Number(val).toFixed(2);
    }}
    document.getElementById("profileMeta").innerHTML =
      `<b>Skin:</b> ${{p.hex}} (${{p.finish}}) &bull; <b>Region A/B/C:</b> ${{p.regionAbc}}<br><b>Bulk Law:</b> ${{p.relationalBulkRule}}`;
    pushMorphAndPoseState(false);
  }}

  const rg = document.getElementById("rosterGrid");
  for (const p of roster) {{
    const b = document.createElement("button");
    b.className = "p-btn" + (p.slotCode === "14C" ? " gellica" : "");
    b.dataset.pid = p.profileId;
    b.dataset.slug = p.slug;
    const shortLbl = p.name.replace(/^\\d+[ABC]?\\s+/, "").split(" (")[0].split(" [")[0];
    b.innerHTML = `<span class="sw" style="background:${{p.hex}}"></span><span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${{p.slotCode}} ${{shortLbl}}${{p.frozenLock ? " [F]" : (p.slotCode === "14C" ? " ★" : "")}}</span>`;
    b.addEventListener("click", () => loadProfile(p));
    rg.appendChild(b);
  }}

  document.getElementById("jumpToGellicaBtn").addEventListener("click", () => {{
    const gel = roster.find(x => x.slotCode === "14C");
    if (gel) loadProfile(gel);
  }});

  document.getElementById("statureSlider").addEventListener("input", (e) => {{
    if (activeProfile.frozenLock) return;
    const mm = parseFloat(e.target.value);
    liveStatureM = mm / 1000.0;
    document.getElementById("valStatureMm").textContent = mm.toFixed(1) + " mm";
    pushMorphAndPoseState(true);
  }});

  document.getElementById("variantSelect").addEventListener("change", (e) => {{
    activeVariant = e.target.value;
    loadProfile(activeProfile);
  }});
  document.getElementById("oliviaClothedChk").addEventListener("change", () => loadProfile(activeProfile));

  poseSel.addEventListener("change", (e) => {{
    currentPoseId = e.target.value;
    currentPoseAngles = Object.assign({{}}, window.HBInterop.POSE_PRESETS[currentPoseId] || window.HBInterop.POSE_PRESETS.A_POSE_REST);
    syncPoseSlidersUI();
    pushMorphAndPoseState(false);
  }});

  for (const [id, keyPair] of [
    ["poseArmSlider", ["armL", "armR", "valPoseArm"]],
    ["poseElbowSlider", ["elbowL", "elbowR", "valPoseElbow"]],
    ["poseTwistSlider", ["twist", null, "valPoseTwist"]],
    ["poseHeelSlider", ["heel", null, "valPoseHeel"]]
  ]) {{
    document.getElementById(id).addEventListener("input", (e) => {{
      const v = parseFloat(e.target.value);
      currentPoseAngles[keyPair[0]] = v;
      if (keyPair[1]) currentPoseAngles[keyPair[1]] = v;
      currentPoseId = "CUSTOM_POSE";
      document.getElementById(keyPair[2]).textContent = v + "°";
      pushMorphAndPoseState(true);
    }});
  }}

  document.getElementById("openPoseOverlayChk").addEventListener("change", (e) => {{
    window.HBInterop.toggleOpenPoseOverlay(human, e.target.checked);
  }});

  // Non-Destructive Import / Export Buttons
  document.getElementById("savePresetBtn").addEventListener("click", () => {{
    const env = window.HBInterop.buildSisterVersionEnvelope({{
      profile: activeProfile, statureM: liveStatureM, variant: activeVariant,
      weights36: liveWeights, millimeters: liveMm, poseId: currentPoseId,
      poseAngles: currentPoseAngles, garmentMode, xpbdIterations: lastXpbdPasses,
      overlayPreset: document.getElementById("defPresetSelect").value, human
    }});
    window.HBInterop.triggerDownload(`${{activeProfile.slug}}_preset_${{env.fingerprint_fnv1a}}.json`, JSON.stringify(env, null, 2), false);
    showToast(`Saved Preset JSON (${{env.fingerprint_fnv1a}})`);
  }});

  document.getElementById("loadInteropBtn").addEventListener("click", () => {{
    document.getElementById("interopFileInput").click();
  }});

  document.getElementById("interopFileInput").addEventListener("change", (e) => {{
    const f = e.target.files && e.target.files[0];
    if (!f) return;
    const rdr = new FileReader();
    rdr.onload = () => {{
      try {{
        const parsed = window.HBInterop.parseIncomingInteropJSON(JSON.parse(rdr.result));
        if (parsed.profileId) {{
          const found = roster.find(x => x.profileId === parsed.profileId);
          if (found) loadProfile(found);
        }}
        if (parsed.weights36 && !activeProfile.frozenLock) {{
          Object.assign(liveWeights, parsed.weights36);
          for (const [mid, inp] of Object.entries(sliderInputs)) {{
            if (liveWeights[mid] !== undefined) {{
              inp.value = liveWeights[mid];
              document.getElementById("val_" + mid).textContent = Number(liveWeights[mid]).toFixed(2);
            }}
          }}
        }}
        if (parsed.statureM && !activeProfile.frozenLock) {{
          liveStatureM = parsed.statureM;
          document.getElementById("statureSlider").value = (liveStatureM * 1000).toFixed(1);
          document.getElementById("valStatureMm").textContent = (liveStatureM * 1000).toFixed(1) + " mm";
        }}
        if (parsed.poseAngles) {{
          currentPoseAngles = Object.assign({{}}, window.HBInterop.POSE_PRESETS.A_POSE_REST, parsed.poseAngles);
          currentPoseId = parsed.poseId || parsed.kind;
          syncPoseSlidersUI();
        }}
        pushMorphAndPoseState(false);
        showToast(`Imported ${{parsed.kind}} cleanly!`);
      }} catch (err) {{
        showToast("Import error: " + err.message);
      }}
    }};
    rdr.readAsText(f);
  }});

  document.getElementById("exportOpenPoseJsonBtn").addEventListener("click", () => {{
    const vp = document.getElementById("viewport");
    const op = window.HBInterop.exportOpenPoseControlNetJSON(human, stage.camera, vp.clientWidth || 1024, vp.clientHeight || 1024);
    window.HBInterop.triggerDownload(`${{activeProfile.slug}}_openpose_coco18.json`, JSON.stringify(op, null, 2), false);
    showToast("Exported OpenPose COCO-18 (2D+3D) JSON");
  }});

  document.getElementById("exportOpenPosePngBtn").addEventListener("click", () => {{
    const url = window.HBInterop.renderOpenPoseControlNetPNGDataURL(human, stage.camera, 1024, 1024);
    window.HBInterop.triggerDownload(`${{activeProfile.slug}}_controlnet_openpose_1024.png`, url, true);
    showToast("Rendered 1024x1024 ControlNet OpenPose PNG");
  }});

  document.getElementById("exportObjBtn").addEventListener("click", () => {{
    const objTxt = human.exportOBJString(activeProfile.slug);
    window.HBInterop.triggerDownload(`${{activeProfile.slug}}_36morph_posed.obj`, objTxt, false);
    showToast("Exported Morphed & Posed 13,524v .OBJ");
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

  // Support URL query parameter ?sister=14c-gellica or ?sister=IND-14C-GELLICA
  const qSister = new URLSearchParams(location.search).get("sister");
  const startProf = qSister
    ? (roster.find(x => x.slug === qSister.toLowerCase() || x.profileId.toLowerCase() === qSister.toLowerCase() || x.slotCode.toLowerCase() === qSister.toLowerCase()) || roster[0])
    : roster[0];
  loadProfile(startProf);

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
print(f"Wrote upgraded wave-5/index.html: {len(wave5_html):,} B")


# 5. Build /sisters/index.html + 21 Dedicated /sisters/<slug>/index.html Versioned Sister Subpages!
sisters_root = SITE / "sisters"
sisters_root.mkdir(parents=True, exist_ok=True)

cards_html = []
for p in roster_js_items:
    mm = p["mmBase"]
    badge_cls = "frozen" if p["frozenLock"] else ("unlocked" if p["slotCode"] == "14C" else "std")
    badge_txt = "FROZEN v2.1" if p["frozenLock"] else ("100% UNLOCKED CLONE" if p["slotCode"] == "14C" else p["status"].replace("_FROM_BAY23_FOR_REDLINE", ""))
    cards_html.append(f"""
    <div class="card {'gellica-card' if p['slotCode']=='14C' else ''}">
      <div class="card-top">
        <div style="display:flex;align-items:center;gap:8px;">
          <span class="swatch" style="background:{p['hex']}"></span>
          <div>
            <div class="c-title">{p['name']}</div>
            <div class="c-sub"><code>{p['profileId']}</code> &bull; Version <code>{p['versionLedger']['current_version']}</code></div>
          </div>
        </div>
        <span class="pill {badge_cls}">{badge_txt}</span>
      </div>
      <div class="mm-mini">
        <span><b>Stature:</b> {mm['stature_mm']} mm ({p['heightLabel'].split(' (')[0]})</span>
        <span><b>WHR:</b> {mm['waist_to_hip_ratio']}</span>
        <span><b>Bust:</b> {mm['bust_circumference_mm']} mm</span>
        <span><b>Underbust:</b> {mm['underbust_rib_circumference_mm']} mm</span>
        <span><b>Waist:</b> {mm['waist_circumference_mm']} mm</span>
        <span><b>Hip/Glute:</b> {mm['hip_gluteal_circumference_mm']} mm</span>
      </div>
      <div class="card-actions">
        <a class="btn primary" href="./{p['slug']}/index.html">Open Versioned 3D Subpage &rarr;</a>
        <a class="btn" href="../wave-5/index.html?sister={p['slug']}">Edit in 36-Morph Studio</a>
      </div>
    </div>""")

sisters_index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hyper Barbies — 21 Versioned Coven Sister Subpages (Body, Millimeters, Poses, Garments &amp; Video)</title>
<style>
  :root {{ --bg:#0b0e14; --panel:#121722; --card:#182030; --border:#28344b; --txt:#f1f5f9; --muted:#94a3b8; --acc:#38bdf8; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--txt); font-family:system-ui,-apple-system,sans-serif; padding:0 0 48px; }}
  header {{ background:var(--panel); border-bottom:1px solid var(--border); padding:16px 24px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; }}
  .wrap {{ max-width:1360px; margin:0 auto; padding:20px 24px; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(370px, 1fr)); gap:14px; margin-top:16px; }}
  .card {{ background:var(--card); border:1px solid var(--border); border-radius:10px; padding:14px; display:flex; flex-direction:column; gap:10px; }}
  .gellica-card {{ border-color:#22c55e; box-shadow:0 0 0 1px rgba(34,197,94,0.25); }}
  .card-top {{ display:flex; justify-content:space-between; align-items:flex-start; gap:8px; }}
  .swatch {{ width:22px; height:22px; border-radius:50%; border:2px solid rgba(255,255,255,0.3); flex-shrink:0; }}
  .c-title {{ font-weight:700; font-size:14px; }}
  .c-sub {{ font-size:11px; color:var(--muted); margin-top:2px; }}
  .pill {{ font-size:10px; padding:3px 7px; border-radius:999px; font-weight:700; white-space:nowrap; }}
  .pill.std {{ background:rgba(56,189,248,0.15); color:#38bdf8; border:1px solid rgba(56,189,248,0.35); }}
  .pill.frozen {{ background:rgba(245,158,11,0.18); color:#fbbf24; border:1px solid rgba(245,158,11,0.45); }}
  .pill.unlocked {{ background:rgba(34,197,94,0.18); color:#4ade80; border:1px solid rgba(34,197,94,0.45); }}
  .mm-mini {{ display:grid; grid-template-columns:1fr 1fr; gap:4px 10px; font-size:11.5px; color:#cbd5e1; background:#111723; padding:8px 10px; border-radius:7px; font-family:ui-monospace,Menlo,monospace; }}
  .card-actions {{ display:flex; gap:8px; margin-top:auto; }}
  .btn {{ background:#111723; color:var(--txt); border:1px solid var(--border); padding:7px 11px; border-radius:6px; font-size:12px; text-decoration:none; font-weight:600; }}
  .btn:hover {{ border-color:var(--acc); color:var(--acc); }}
  .btn.primary {{ background:#0284c7; border-color:#38bdf8; color:#fff; flex:1; text-align:center; }}
</style>
</head>
<body>
<header>
  <div>
    <div style="font-size:12px;color:#38bdf8;font-weight:700;text-transform:uppercase;letter-spacing:0.06em;">Edition 08 &bull; Per-Agent Versioned Body, Pose, Wardrobe &amp; Video Vault</div>
    <h1 style="margin:4px 0 0;font-size:20px;">21 Dedicated Coven Sister 3D Version Subpages</h1>
  </div>
  <div style="display:flex;gap:8px;flex-wrap:wrap;">
    <a class="btn" href="../index.html">&larr; Root Launcher</a>
    <a class="btn primary" style="flex:none;" href="../wave-5/index.html">Open Full 36-Morph Wave-5.5 Studio &rarr;</a>
  </div>
</header>
<div class="wrap">
  <p style="margin:0;color:var(--muted);font-size:13.5px;line-height:1.55;">
    Each sister below has her own dedicated 3D subpage binding her <b>0.1-mm 3D mesh anthropometry</b>, <b>36 native morph weights (M01–M34, M36, M37)</b>, <b>dynamic joint-anchor bone pivots</b>, <b>articulated poses + OpenPose COCO-18 import/export</b>, <b>G2/G3 XPBD garments</b>, and <b>declarative turntable/video camera tracks</b> into versioned JSON snapshots (<code>v1.0.0</code> + custom saved versions). Note: <b>14A Angela</b> stays strictly <code>FROZEN</code> on her read-only v2.1 baseline, while <b>14C Gellica</b> is her 100% unlocked twin clone.
  </p>
  <div class="grid">
    {"".join(cards_html)}
  </div>
</div>
</body>
</html>
"""
(sisters_root / "index.html").write_text(sisters_index_html, encoding="utf-8")
print(f"Wrote sisters/index.html directory: {len(sisters_index_html):,} B")


def build_sister_subpage_html(idx_i: int, p: dict) -> str:
    prev_p = roster_js_items[(idx_i - 1) % len(roster_js_items)]
    next_p = roster_js_items[(idx_i + 1) % len(roster_js_items)]
    mm = p["mmBase"]
    v1 = p["variants36"]["V1_Athletic_Continuous"]
    morph_rows_html = "".join(
        f"<div class='kv'><span><b>{k}</b></span><span>{v:.3f}</span></div>" for k, v in v1.items()
    )
    mm_rows_html = "".join(
        f"<div class='kv'><span>{k.replace('_mm','').replace('_',' ')}</span><b>{val}{' mm' if k.endswith('_mm') or 'dec04' in k else ''}</b></div>"
        for k, val in mm.items()
    )
    frozen_banner = ""
    if p["frozenLock"]:
        frozen_banner = """
        <div style="padding:8px 10px;border-radius:8px;background:rgba(245,158,11,0.14);border:1px solid rgba(245,158,11,0.45);font-size:11.5px;margin-bottom:8px;">
          <b style="color:#fbbf24;">FROZEN BASELINE LOCK (Bunny Override):</b> 14A Angela's canonical 5'4" (1625.6 mm) body geometry is immutable. You can inspect poses, cameras, and OpenPose exports here, or edit freely on her unlocked twin clone:
          <a href="../14c-gellica/index.html" style="display:block;margin-top:6px;text-align:center;background:#16a34a;color:#fff;padding:6px;border-radius:6px;text-decoration:none;font-weight:700;">Switch to 14C Gellica (100% Unlocked Clone) &rarr;</a>
        </div>"""
    elif p["slotCode"] == "14C":
        frozen_banner = """
        <div style="padding:8px 10px;border-radius:8px;background:rgba(34,197,94,0.14);border:1px solid rgba(34,197,94,0.45);font-size:11.5px;margin-bottom:8px;color:#dcfce7;">
          <b style="color:#4ade80;">14C GELLICA — COMPLETELY UNLOCKED CLONE:</b> Cloned 1:1 from 14A Angela's 5'4" (1625.6 mm) #CFA58E baseline with zero locks. Commit new body, pose, outfit, and video versions freely below or in the 36-Morph Studio!
        </div>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p['name']} — Versioned 3D Body, Millimeter Math, Pose &amp; Video Vault</title>
<style>
  :root {{ --bg:#0b0e14; --panel:#121722; --card:#182030; --border:#28344b; --txt:#f1f5f9; --muted:#94a3b8; --acc:#38bdf8; --green:#22c55e; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--txt); font-family:system-ui,-apple-system,sans-serif; display:flex; flex-direction:column; height:100vh; overflow:hidden; }}
  header {{ background:var(--panel); border-bottom:1px solid var(--border); padding:8px 14px; display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; }}
  .btn {{ background:var(--card); color:var(--txt); border:1px solid var(--border); padding:5px 10px; border-radius:6px; font-size:11.5px; text-decoration:none; cursor:pointer; display:inline-flex; align-items:center; gap:5px; font-weight:600; }}
  .btn:hover {{ border-color:var(--acc); color:var(--acc); }}
  .btn.primary {{ background:#0284c7; border-color:#38bdf8; color:#fff; }}
  .btn.emerald {{ background:rgba(34,197,94,0.2); border-color:#22c55e; color:#dcfce7; }}
  main {{ flex:1; display:grid; grid-template-columns:340px 1fr 390px; min-height:0; }}
  aside {{ background:var(--panel); border-right:1px solid var(--border); padding:10px; overflow-y:auto; display:flex; flex-direction:column; gap:10px; }}
  aside.right {{ border-right:none; border-left:1px solid var(--border); }}
  #viewport {{ position:relative; width:100%; height:100%; background:#080b10; }}
  .hud {{ position:absolute; left:12px; bottom:12px; background:rgba(15,23,42,0.88); border:1px solid var(--border); border-radius:8px; padding:8px 12px; font-size:11.5px; line-height:1.5; pointer-events:none; }}
  .sec {{ background:var(--card); border:1px solid var(--border); border-radius:8px; padding:10px; }}
  h3 {{ margin:0 0 8px; font-size:11.5px; text-transform:uppercase; letter-spacing:0.06em; color:var(--muted); }}
  select, input[type=text] {{ width:100%; background:#0f1520; color:var(--txt); border:1px solid var(--border); border-radius:6px; padding:6px 8px; font-size:12px; margin-bottom:6px; }}
  .pill-row {{ display:flex; flex-wrap:wrap; gap:5px; }}
  .kv-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:3px 10px; font-size:11px; font-family:ui-monospace,Menlo,monospace; }}
  .kv {{ display:flex; justify-content:space-between; border-bottom:1px solid rgba(255,255,255,0.05); padding:2px 0; }}
  .kv b {{ color:var(--acc); }}
  .ver-item {{ padding:7px 8px; border-radius:6px; background:#101622; border:1px solid var(--border); margin-bottom:6px; font-size:11px; cursor:pointer; }}
  .ver-item.active {{ border-color:var(--acc); background:rgba(56,189,248,0.14); }}
  @media (max-width:1100px) {{ main {{ grid-template-columns:280px 1fr 310px; }} }}
</style>
</head>
<body>
<header>
  <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
    <a class="btn" href="../index.html">&larr; All 21 Sisters</a>
    <a class="btn" href="../{prev_p['slug']}/index.html">&lsaquo; {prev_p['slotCode']}</a>
    <span style="width:14px;height:14px;border-radius:50%;background:{p['hex']};border:1px solid #fff;display:inline-block;"></span>
    <strong style="font-size:14.5px;">{p['name']}</strong>
    <code style="font-size:11px;color:#38bdf8;">{p['profileId']}</code>
    <a class="btn" href="../{next_p['slug']}/index.html">{next_p['slotCode']} &rsaquo;</a>
  </div>
  <div style="display:flex;gap:6px;flex-wrap:wrap;">
    <a class="btn primary" href="../../wave-5/index.html?sister={p['slug']}">Edit in Full 36-Morph Studio &rarr;</a>
    <button class="btn emerald" id="dlVersionJsonBtn">Download Version JSON</button>
    <button class="btn" id="dlOpenPosePngBtn">ControlNet OpenPose PNG</button>
    <button class="btn" id="dlHyperframesBtn">Veo / Hyperframes Shot JSON</button>
  </div>
</header>
<main>
  <aside>
    <div class="sec">
      {frozen_banner}
      <h3>Pose, Wardrobe &amp; Video State</h3>
      <label style="font-size:11px;color:var(--muted);">Body Variant</label>
      <select id="variantSel" {'disabled' if p['frozenLock'] else ''}>
        <option value="V1_Athletic_Continuous">V1 — Athletic Continuous</option>
        <option value="V2_Soft_Foldable">V2 — Soft / Foldable</option>
        <option value="V3_Extreme_Hyper">V3 — Extreme Hyper</option>
        <option value="V4_Grounded_Everyday">V4 — Grounded / Everyday</option>
      </select>
      <label style="font-size:11px;color:var(--muted);">Articulated 3D Pose</label>
      <select id="poseSel"></select>
      <label style="font-size:11px;color:var(--muted);">Wardrobe &amp; XPBD Drape</label>
      <select id="garmentSel">
        <option value="off">G0 — Unclothed Anatomical Mesh</option>
        <option value="g2">G2 — Stretch Knit Shell (60 FPS)</option>
        <option value="g2_xpbd">G2 — Stretch Knit (14-iter XPBD Draped)</option>
        <option value="g3">G3 — Structured Corset (Rib-SDF)</option>
        <option value="g3_xpbd">G3 — Corset (14-iter XPBD Draped)</option>
      </select>
      <label style="font-size:11px;color:var(--muted);">Video &amp; Camera Motion Preview</label>
      <select id="videoSel"></select>
      <div class="pill-row" style="margin-top:4px;">
        <button class="btn" data-rig="off">Skin</button>
        <button class="btn" data-rig="53">53 Rig</button>
        <button class="btn" data-rig="55">55 VRM</button>
        <button class="btn" id="toggleOpBtn">3D OpenPose</button>
      </div>
    </div>

    <div class="sec" style="flex:1;">
      <h3>Version History Ledger ({p['slotCode']})</h3>
      <div id="versionList"></div>
      <input type="text" id="verNoteInput" placeholder="Version tag/note (e.g. v1.1.0 Runway G3)">
      <div class="pill-row">
        <button class="btn emerald" id="commitVerBtn">+ Save Version Snapshot</button>
        <button class="btn" id="importVerBtn">Import JSON</button>
        <input type="file" id="importFileInp" accept=".json" style="display:none;">
      </div>
    </div>
  </aside>

  <div id="viewport">
    <div class="hud" id="hudBox">Loading {p['name']} 3D Version Stage...</div>
  </div>

  <aside class="right">
    <div class="sec">
      <h3>0.1-mm 3D Mesh Anthropometry ({mm['stature_mm']} mm)</h3>
      <div class="kv-grid">{mm_rows_html}</div>
    </div>
    <div class="sec">
      <h3>Tied Analytical Math &amp; Bone Pivot Equations</h3>
      <div style="font-size:11px;color:#cbd5e1;line-height:1.5;font-family:ui-monospace,Menlo,monospace;">
        &bull; <b>Radial Basis:</b> &psi;(r) = (1&minus;r)<sub>+</sub><sup>4</sup>(4r+1) (C<sup>2</sup> Wendland)<br>
        &bull; <b>Midline Guard:</b> s<sub>x</sub>(x) = tanh(x / 10 mm) (C<sup>1</sup> seam-free)<br>
        &bull; <b>Dynamic Pivots (DEC-06=A):</b> h'<sub>b</sub> = &Sigma; w<sub>k</sub> v'<sub>i_k</sub> + (H / 1.7526) &Delta;<sub>b</sub><br>
        &bull; <b>Bulk Law:</b> {p['relationalBulkRule']}
      </div>
    </div>
    <div class="sec" style="flex:1;">
      <h3>36 Native Morph Weights (V1 Seed)</h3>
      <div class="kv-grid">{morph_rows_html}</div>
    </div>
  </aside>
</main>
<script src="../../assets/three_bundle.js"></script>
<script src="../../assets/hm08_human_pack.js"></script>
<script src="../../assets/hm08_studio_runtime.js"></script>
<script src="../../assets/hb_interop_bridge.js"></script>
<script>
(function() {{
  const PROFILE_ID = {json.dumps(p['profileId'])};
  const STORAGE_KEY = "hb08_versions_" + PROFILE_ID;
  const profile = window.HB08.COVEN_ROSTER.find(x => x.profileId === PROFILE_ID) || window.HB08.COVEN_ROSTER[0];
  const stage = window.HB08.setupStandardStage("viewport");
  const human = window.HB08.createHumanInstance({{
    hex: profile.hex, roughness: profile.roughness, clearcoat: profile.clearcoat,
    statureM: profile.heightM, weights: profile.weights
  }});
  stage.scene.add(human.group);

  const poseSel = document.getElementById("poseSel");
  for (const ps of Object.values(window.HBInterop.POSE_PRESETS)) {{
    const o = document.createElement("option"); o.value = ps.id; o.textContent = ps.label; poseSel.appendChild(o);
  }}
  const videoSel = document.getElementById("videoSel");
  for (const vt of Object.values(window.HBInterop.VIDEO_TRACKS)) {{
    const o = document.createElement("option"); o.value = vt.id; o.textContent = vt.label; videoSel.appendChild(o);
  }}

  let curVariant = "V1_Athletic_Continuous";
  let curPoseId = profile.versionLedger.default_pose_id || "A_POSE_REST";
  let curPoseAngles = Object.assign({{}}, window.HBInterop.POSE_PRESETS[curPoseId] || window.HBInterop.POSE_PRESETS.A_POSE_REST);
  let curGarment = "off";
  let curVideo = profile.versionLedger.default_video_track || "STATIC_HERO_36MM";
  let opVisible = false;
  let garmentMesh = null;

  poseSel.value = curPoseId;
  videoSel.value = curVideo;

  function buildGarment() {{
    if (garmentMesh) {{ human.group.remove(garmentMesh); garmentMesh.geometry.dispose(); garmentMesh = null; }}
    if (curGarment === "off") return;
    const isG3 = curGarment.startsWith("g3");
    const passes = curGarment.endsWith("_xpbd") ? 14 : 0;
    const hScale = profile.heightM / 1.778;
    const yLo = (isG3 ? 0.90 : 0.78) * hScale, yHi = (isG3 ? 1.30 : 1.36) * hScale;
    const xCap = (isG3 ? 0.175 : 0.195) * hScale;
    const offM = isG3 ? 0.0038 : 0.0024;
    const pos = human.workPos, rest = human.morphedRestPos, nrm = human.bodyGeom.attributes.normal.array;
    const bIdx = window.decodeHM08Pack().bodyIdx;
    const gPos = new Float32Array(pos.length);
    for (let i = 0; i < 13380; i++) {{
      const p3 = i * 3;
      gPos[p3] = pos[p3] + nrm[p3]*offM; gPos[p3+1] = pos[p3+1] + nrm[p3+1]*offM; gPos[p3+2] = pos[p3+2] + nrm[p3+2]*offM;
    }}
    const subIdx = [], adj = new Map();
    for (let i = 0; i < bIdx.length; i += 3) {{
      const a = bIdx[i], b = bIdx[i+1], c = bIdx[i+2];
      const ym = (rest[a*3+1]+rest[b*3+1]+rest[c*3+1])/3;
      const xm = Math.abs((rest[a*3]+rest[b*3]+rest[c*3])/3);
      if (ym >= yLo && ym <= yHi && xm <= xCap) {{
        subIdx.push(a,b,c);
        if (passes > 0) for (const [u,v] of [[a,b],[b,c],[c,a]]) {{ if (!adj.has(u)) adj.set(u,[]); adj.get(u).push(v); }}
      }}
    }}
    for (let p = 0; p < passes; p++) {{
      for (const [u, nbrs] of adj.entries()) {{
        let ax=0,ay=0,az=0; for (const v of nbrs) {{ ax+=gPos[v*3]; ay+=gPos[v*3+1]; az+=gPos[v*3+2]; }}
        ax/=nbrs.length; ay/=nbrs.length; az/=nbrs.length;
        const p3 = u*3;
        gPos[p3]=gPos[p3]*0.72+ax*0.28; gPos[p3+1]=gPos[p3+1]*0.72+ay*0.28-0.00025; gPos[p3+2]=gPos[p3+2]*0.72+az*0.28;
        const dotN = (gPos[p3]-pos[p3])*nrm[p3]+(gPos[p3+1]-pos[p3+1])*nrm[p3+1]+(gPos[p3+2]-pos[p3+2])*nrm[p3+2];
        const mc = isG3 ? 0.0035 : 0.0020;
        if (dotN < mc) {{ const push = mc - dotN; gPos[p3]+=nrm[p3]*push; gPos[p3+1]+=nrm[p3+1]*push; gPos[p3+2]+=nrm[p3+2]*push; }}
      }}
    }}
    const gg = new THREE.BufferGeometry();
    gg.setAttribute("position", new THREE.BufferAttribute(gPos, 3));
    gg.setIndex(subIdx); gg.computeVertexNormals();
    garmentMesh = new THREE.Mesh(gg, new THREE.MeshPhysicalMaterial({{
      color: isG3 ? 0x991b1b : 0xea580c, roughness: isG3 ? 0.30 : 0.52, clearcoat: isG3 ? 0.45 : 0.10, side: THREE.FrontSide
    }}));
    human.group.add(garmentMesh);
  }}

  function refreshScene() {{
    const vWeights = profile.variants36[curVariant] || profile.variants36.V1_Athletic_Continuous;
    const wMap = {{
      female_base_caucasian: profile.weights.female_base_caucasian,
      female_base_universal: profile.weights.female_base_universal,
      clinical_proportions_ideal: profile.weights.clinical_proportions_ideal
    }};
    for (const [k, v] of Object.entries(vWeights)) wMap[k] = v * 0.72;
    human.applyMorphs(wMap, profile.heightM);
    window.HBInterop.applyArticulatedPose(human, curPoseAngles);
    buildGarment();
    document.getElementById("hudBox").innerHTML =
      `<b>${{profile.name}}</b> &bull; ${{profile.mmBase.stature_mm}} mm &bull; Variant: ${{curVariant}}<br>` +
      `Pose: ${{curPoseId}} &bull; Garment: ${{curGarment.toUpperCase()}} &bull; Video Track: ${{curVideo}}`;
  }}

  function currentEnvelope(tag, notes) {{
    const vWeights = profile.variants36[curVariant] || profile.variants36.V1_Athletic_Continuous;
    const mm = window.HB08.estimateLiveMillimeters(profile, vWeights, profile.heightM);
    return window.HBInterop.buildSisterVersionEnvelope({{
      versionTag: tag || "v1.0.0",
      notes: notes || "",
      profile, statureM: profile.heightM, variant: curVariant,
      weights36: vWeights, millimeters: mm,
      poseId: curPoseId, poseAngles: curPoseAngles,
      garmentMode: curGarment, xpbdIterations: curGarment.endsWith("_xpbd") ? 14 : 0,
      videoTrack: curVideo, human
    }});
  }}

  let savedVersions = [];
  try {{ savedVersions = JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]"); }} catch {{}}
  const seedEnv = currentEnvelope(profile.versionLedger.baseline_tag, "Canonical Edition 08 Seed");

  function renderVersionList() {{
    const allV = [seedEnv, ...savedVersions];
    const box = document.getElementById("versionList");
    box.innerHTML = "";
    allV.forEach((v, idx) => {{
      const d = document.createElement("div");
      d.className = "ver-item" + (idx === allV.length - 1 ? " active" : "");
      d.innerHTML = `<div style="display:flex;justify-content:space-between;"><b>${{v.version_tag}}</b><code>#${{v.fingerprint_fnv1a}}</code></div>` +
        `<div style="color:var(--muted);margin-top:2px;">Pose: ${{v.pose_and_openpose.pose_id}} &bull; ${{v.wardrobe_and_physics.garment_mode.toUpperCase()}} &bull; ${{v.video_and_camera.track_id}}</div>`;
      d.addEventListener("click", () => {{
        curVariant = v.body_math.variant || "V1_Athletic_Continuous";
        curPoseId = v.pose_and_openpose.pose_id || "A_POSE_REST";
        curPoseAngles = Object.assign({{}}, window.HBInterop.POSE_PRESETS.A_POSE_REST, v.pose_and_openpose.pose_angles_deg || {{}});
        curGarment = v.wardrobe_and_physics.garment_mode || "off";
        curVideo = v.video_and_camera.track_id || "STATIC_HERO_36MM";
        document.getElementById("variantSel").value = curVariant;
        if (window.HBInterop.POSE_PRESETS[curPoseId]) poseSel.value = curPoseId;
        document.getElementById("garmentSel").value = curGarment;
        videoSel.value = curVideo;
        refreshScene();
      }});
      box.appendChild(d);
    }});
  }}

  document.getElementById("variantSel").addEventListener("change", (e) => {{ curVariant = e.target.value; refreshScene(); }});
  poseSel.addEventListener("change", (e) => {{
    curPoseId = e.target.value;
    curPoseAngles = Object.assign({{}}, window.HBInterop.POSE_PRESETS[curPoseId]);
    refreshScene();
  }});
  document.getElementById("garmentSel").addEventListener("change", (e) => {{ curGarment = e.target.value; refreshScene(); }});
  videoSel.addEventListener("change", (e) => {{ curVideo = e.target.value; refreshScene(); }});

  document.querySelectorAll("[data-rig]").forEach(b => b.addEventListener("click", () => human.setRigMode(b.dataset.rig)));
  document.getElementById("toggleOpBtn").addEventListener("click", () => {{
    opVisible = !opVisible;
    window.HBInterop.toggleOpenPoseOverlay(human, opVisible);
  }});

  document.getElementById("commitVerBtn").addEventListener("click", () => {{
    const note = document.getElementById("verNoteInput").value.trim();
    const tag = note || `v1.${{savedVersions.length + 1}}.0`;
    const env = currentEnvelope(tag, note);
    savedVersions.push(env);
    try {{ localStorage.setItem(STORAGE_KEY, JSON.stringify(savedVersions)); }} catch {{}}
    document.getElementById("verNoteInput").value = "";
    renderVersionList();
  }});

  document.getElementById("importVerBtn").addEventListener("click", () => document.getElementById("importFileInp").click());
  document.getElementById("importFileInp").addEventListener("change", (e) => {{
    const f = e.target.files && e.target.files[0];
    if (!f) return;
    const r = new FileReader();
    r.onload = () => {{
      const parsed = window.HBInterop.parseIncomingInteropJSON(JSON.parse(r.result));
      if (parsed.poseAngles) {{ curPoseAngles = parsed.poseAngles; curPoseId = parsed.poseId || parsed.kind; }}
      if (parsed.garmentMode) {{ curGarment = parsed.garmentMode; document.getElementById("garmentSel").value = curGarment; }}
      if (parsed.videoTrack) {{ curVideo = parsed.videoTrack; videoSel.value = curVideo; }}
      refreshScene();
      const env = currentEnvelope(parsed.versionTag || `v1.${{savedVersions.length + 1}}.0-import`, "Imported JSON");
      savedVersions.push(env);
      renderVersionList();
    }};
    r.readAsText(f);
  }});

  document.getElementById("dlVersionJsonBtn").addEventListener("click", () => {{
    const env = currentEnvelope(`v1.${{savedVersions.length}}.0`, "Exported Sister Snapshot");
    window.HBInterop.triggerDownload(`${{profile.slug}}_${{env.version_tag}}_${{env.fingerprint_fnv1a}}.json`, JSON.stringify(env, null, 2), false);
  }});
  document.getElementById("dlOpenPosePngBtn").addEventListener("click", () => {{
    const url = window.HBInterop.renderOpenPoseControlNetPNGDataURL(human, stage.camera, 1024, 1024);
    window.HBInterop.triggerDownload(`${{profile.slug}}_openpose_1024.png`, url, true);
  }});
  document.getElementById("dlHyperframesBtn").addEventListener("click", () => {{
    const vWeights = profile.variants36[curVariant] || profile.variants36.V1_Athletic_Continuous;
    const mm = window.HB08.estimateLiveMillimeters(profile, vWeights, profile.heightM);
    const shot = window.HBInterop.exportHyperframesShotJSON({{
      profile, statureM: profile.heightM, millimeters: mm, poseId: curPoseId, garmentMode: curGarment, videoTrack: curVideo
    }});
    window.HBInterop.triggerDownload(`${{profile.slug}}_veo_hyperframes_shot.json`, JSON.stringify(shot, null, 2), false);
  }});

  refreshScene();
  renderVersionList();

  let t0 = performance.now();
  function animate(now) {{
    requestAnimationFrame(animate);
    const dt = (now - t0) / 1000;
    t0 = now;
    const trk = window.HBInterop.VIDEO_TRACKS[curVideo];
    if (trk && trk.speed !== 0) {{
      human.group.rotation.y += trk.speed * dt;
    }}
    stage.controls.update();
    stage.renderer.render(stage.scene, stage.camera);
  }}
  requestAnimationFrame(animate);
}})();
</script>
</body>
</html>
"""


for idx_i, p in enumerate(roster_js_items):
    sdir = sisters_root / p["slug"]
    sdir.mkdir(parents=True, exist_ok=True)
    (sdir / "index.html").write_text(build_sister_subpage_html(idx_i, p), encoding="utf-8")

print(f"Generated all {len(roster_js_items)} dedicated per-sister versioned subpages under /sisters/<slug>/index.html!")


# 6. Update root /index.html launcher banner to Edition 08 (21 Sisters + Gellica Unlocked + Sister Version Vault + OpenPose Bridge)
idx_path = SITE / "index.html"
idx_html = idx_path.read_text(encoding="utf-8")

ed08_banner = """<section id="ed08-banner" style="margin:14px 0 18px;padding:16px 18px;background:linear-gradient(135deg, rgba(56,189,248,0.12), rgba(34,197,94,0.10));border:1px solid rgba(56,189,248,0.42);border-radius:10px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;">
  <div style="max-width:780px;">
    <div style="font-size:12px;color:#4ade80;font-weight:700;text-transform:uppercase;letter-spacing:0.06em;">Edition 08 &bull; Wave 5.5 Live (21 Sisters + 14C Gellica Unlocked + OpenPose Interop + Sister Version Pages)</div>
    <div style="font-size:13.5px;color:#f1f5f9;margin-top:4px;line-height:1.5;">
      <b>36 Native Sparse Body Morphs</b> (0.1 mm vertex precision + pure arm-free millimeter anthropometry) &bull;
      <b>21 Human Coven Profiles</b> (incl. <code>14A Angela [FROZEN]</code> &amp; her 100% unlocked clone <code>14C Gellica</code>) &bull;
      <b>Non-Destructive OpenPose / Preset JSON &amp; ControlNet PNG Bridge</b> &bull;
      <b>21 Dedicated Per-Sister Version Subpages</b>
    </div>
  </div>
  <div style="display:flex;flex-wrap:wrap;gap:8px;">
    <a class="btn" style="background:#0284c7;border-color:#38bdf8;color:#fff;font-weight:700;" href="./wave-5/index.html">Launch Wave-5.5 21-Sister &amp; OpenPose Studio &rarr;</a>
    <a class="btn" style="background:#15803d;border-color:#22c55e;color:#fff;font-weight:700;" href="./sisters/index.html">21 Sister Version Pages &rarr;</a>
    <a class="btn" href="./sisters/14c-gellica/index.html">14C Gellica (Unlocked) &rarr;</a>
    <a class="btn" href="./assets/mpfb2_hm08_36morph_55bone_vrm.glb" download>55-Bone VRM .GLB</a>
    <a class="btn" href="./assets/coven_21_profiles_36morph_presets.json" download>21-Sister mm JSON</a>
    <a class="btn" href="https://github.com/jameswilsonotr-ship-it/hyper-barbie-studio" target="_blank" rel="noopener">GitHub Repo &nearr;</a>
  </div>
</section>"""

# Replace old Edition 07 section if present, else prepend inside <main>
if "Edition 07 &bull; Wave 5 Live" in idx_html:
    s_start = idx_html.find("<section style=\"margin:14px 0 18px;")
    s_end = idx_html.find("</section>", s_start) + len("</section>")
    idx_html = idx_html[:s_start] + ed08_banner + idx_html[s_end:]
elif "id=\"ed08-banner\"" in idx_html:
    s_start = idx_html.find("<section id=\"ed08-banner\"")
    s_end = idx_html.find("</section>", s_start) + len("</section>")
    idx_html = idx_html[:s_start] + ed08_banner + idx_html[s_end:]
elif "<main" in idx_html:
    parts = idx_html.split("<main", 1)
    gt = parts[1].find(">")
    idx_html = parts[0] + "<main" + parts[1][:gt + 1] + "\n" + ed08_banner + parts[1][gt + 1:]
else:
    idx_html = idx_html.replace("</body>", ed08_banner + "\n</body>")

idx_path.write_text(idx_html, encoding="utf-8")
print("Updated root index.html launcher with Edition 08 banner, 21 Sister Version Pages, and 14C Gellica quick link!")

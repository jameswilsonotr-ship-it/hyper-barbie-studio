#!/usr/bin/env python3
"""
1-Pass Visual Polish from view_file Inspection of Edition 09 WebGL Renders:
1. Smooth Slot B breast-cup perimeter feathering (hermite f^2*(3-2f) + perimeter normal blending with base mesh) -> zero lower-cup seam shadow.
2. Filter Tailor Seams (#2E2E2E) AND G2/G3 Garment Shells using rest-pose topology coordinates (human.morphedRestPos) + smooth boundary vertex snapping -> zero posed-arm stray lines on #2E2E2E Tailor rings and smooth clean G2/G3 swimsuit edges!
3. D1-D8 Plate Exporter:
   - Hide garment mesh during D4 Plain & D4 Tailor passes (D4 = bare #808080 body + Slot B poles; D6A = 0%-skin hollow garment; D7 = headless posed rig).
   - Hide floor GridHelper during D4 / D6A / D7 studio plate renders for clean studio backgrounds.
   - Slice 5-layer Jigsaw crops BEFORE stamping top-left view badges, and widen view badges to 204 px so labels never clip.
   - De-collide Q15 Height-Datum right-hand text labels (>= 15 px vertical spacing) and display clean character names (01 Bunny, 02 Olivia, 13 Olette, 04 Valerie, 03 Vesper).
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
INTER = ROOT / "artifacts/file_generation/ttl=63d/intermediate"

js_path = INTER / "build_wave6_js_engines.py"
txt = js_path.read_text(encoding="utf-8")

# 1. Smooth Hermite feathering + perimeter normal blend in evalBarycentricSlot
old_eval = """        const bOff = bias * fth[i]; // strictly 0.000 mm on perimeter boundary!
        outPos[i3] = bx + nx * bOff;
        outPos[i3 + 1] = by + ny * bOff;
        outPos[i3 + 2] = bz + nz * bOff;
      }

      for (const m of slotPack.morphs) {
        let w = weightsObj[m.code] || 0;
        if (morphAttenFn) w = morphAttenFn(m.code, w);
        if (Math.abs(w) < 1e-4) continue;
        const ws = w * hScale;
        const idxs = m.idx;
        const dxyz = m.dxyz;
        for (let k = 0; k < m.count; k++) {
          const vi3 = idxs[k] * 3;
          const k3 = k * 3;
          outPos[vi3] += dxyz[k3] * ws;
          outPos[vi3 + 1] += dxyz[k3 + 1] * ws;
          outPos[vi3 + 2] += dxyz[k3 + 2] * ws;
        }
      }
      recomputeIndexedNormals(outPos, slotPack.tris, outNrm);"""

new_eval = """        const fRaw = fth[i];
        const fSmooth = fRaw * fRaw * (3.0 - 2.0 * fRaw);
        const bOff = bias * fSmooth; // strictly 0.000 mm on perimeter boundary!
        outPos[i3] = bx + nx * bOff;
        outPos[i3 + 1] = by + ny * bOff;
        outPos[i3 + 2] = bz + nz * bOff;
      }

      for (const m of slotPack.morphs) {
        let w = weightsObj[m.code] || 0;
        if (morphAttenFn) w = morphAttenFn(m.code, w);
        if (Math.abs(w) < 1e-4) continue;
        const ws = w * hScale;
        const idxs = m.idx;
        const dxyz = m.dxyz;
        for (let k = 0; k < m.count; k++) {
          const vi = idxs[k];
          const fRaw = fth[vi];
          const fSmooth = fRaw * fRaw * (3.0 - 2.0 * fRaw);
          const wEff = ws * (0.20 + 0.80 * fSmooth);
          const vi3 = vi * 3;
          const k3 = k * 3;
          outPos[vi3] += dxyz[k3] * wEff;
          outPos[vi3 + 1] += dxyz[k3 + 1] * wEff;
          outPos[vi3 + 2] += dxyz[k3 + 2] * wEff;
        }
      }
      recomputeIndexedNormals(outPos, slotPack.tris, outNrm);
      // Seamlessly blend overlay perimeter normals into base body normals so zero rim shadow appears!
      for (let i = 0; i < slotPack.vertCount; i++) {
        const fRaw = fth[i];
        if (fRaw < 0.55) {
          const blend = Math.max(0, Math.min(1, fRaw / 0.55));
          const i3 = i * 3;
          const v0 = pv[i3] * 3, v1 = pv[i3 + 1] * 3, v2 = pv[i3 + 2] * 3;
          const w0 = pw[i3], w1 = pw[i3 + 1], w2 = pw[i3 + 2];
          const bnx = bn[v0] * w0 + bn[v1] * w1 + bn[v2] * w2;
          const bny = bn[v0 + 1] * w0 + bn[v1 + 1] * w1 + bn[v2 + 1] * w2;
          const bnz = bn[v0 + 2] * w0 + bn[v1 + 2] * w1 + bn[v2 + 2] * w2;
          let nx = bnx * (1 - blend) + outNrm[i3] * blend;
          let ny = bny * (1 - blend) + outNrm[i3 + 1] * blend;
          let nz = bnz * (1 - blend) + outNrm[i3 + 2] * blend;
          const nl = Math.hypot(nx, ny, nz) || 1.0;
          outNrm[i3] = nx / nl; outNrm[i3 + 1] = ny / nl; outNrm[i3 + 2] = nz / nl;
        }
      }"""

assert old_eval in txt, "old_eval not found"
txt = txt.replace(old_eval, new_eval, 1)

# 2. Filter G2/G3 triangles in rest-pose topology coordinates (morphedRestPos) + smooth boundary edge relaxation,
#    AND filter #2E2E2E Tailor rings by rest-pose torso mask so posed arms/hands NEVER create horizontal stray lines!
old_garment_filter = """      // Filter triangles belonging to G2 (Orange-Girl Cutout Swimsuit) or G3 (Bandeau + Boyshorts)
      const selTris = [];
      for (let t = 0; t < bIdx.length; t += 3) {
        const a = bIdx[t], b = bIdx[t + 1], c = bIdx[t + 2];
        if (a >= 13380 || b >= 13380 || c >= 13380) continue;
        const cx = (wp[a * 3] + wp[b * 3] + wp[c * 3]) / 3;
        const cy = (wp[a * 3 + 1] + wp[b * 3 + 1] + wp[c * 3 + 1]) / 3;
        const cz = (wp[a * 3 + 2] + wp[b * 3 + 2] + wp[c * 3 + 2]) / 3;
        const yN = cy / H;
        const axN = Math.abs(cx) / H;

        // Exclude arms strictly
        const armCut = 0.112 + Math.max(0, 0.765 - yN) * 0.45;
        if (yN > 0.65 && axN > armCut) continue;

        let keep = false;
        if (state.garmentId === "G2_ORANGE_GIRL") {
          // High-leg cutout monokini:
          // 1) Upper chest halter/cup band: yN in [0.675..0.805] (plus narrow halter straps up to 0.835)
          const inCup = (yN >= 0.675 && yN <= 0.790 && axN <= 0.125);
          const inStrap = (yN > 0.790 && yN <= 0.838 && axN >= 0.032 && axN <= 0.068 && cz > -0.04 * H);
          // 2) Signature Orange-Girl front/back center bridge with deep lateral waist cutouts!
          const inWaistBridge = (yN >= 0.560 && yN < 0.675 && ((cz >= 0 && axN <= 0.048) || (cz < 0 && yN <= 0.605 && axN <= 0.095)));
          // 3) High-leg pelvic brief saddle: yN in [0.465..0.560] tapering narrower toward groin
          const briefMaxW = 0.042 + smoothstep(0.465, 0.555, yN) * 0.088;
          const inBrief = (yN >= 0.465 && yN < 0.560 && axN <= briefMaxW);
          keep = inCup || inStrap || inWaistBridge || inBrief;
        } else if (state.garmentId === "G3_BANDEAU_BOYSHORTS") {
          // Clean two-piece QA pair: Bandeau [0.688..0.778] + Boyshorts [0.452..0.562]
          const inBandeau = (yN >= 0.688 && yN <= 0.778 && axN <= 0.126);
          const inBoyshorts = (yN >= 0.452 && yN <= 0.562 && axN <= 0.145);
          keep = inBandeau || inBoyshorts;
        }
        if (keep) selTris.push(a, b, c);
      }"""

new_garment_filter = """      // Filter triangles in REST-POSE coordinates (human.morphedRestPos) so arm poses never pollute garment topology,
      // then relax garment hem boundary vertices along boundary edges to eliminate triangle sawtooth!
      const rp = human.morphedRestPos;
      function insideGarmentField(vi) {
        const rx = rp[vi * 3] / H, ry = rp[vi * 3 + 1] / H, rz = rp[vi * 3 + 2] / H;
        const ax = Math.abs(rx);
        // Strict rest-pose arm & shoulder exclusion (in A-pose, torso is strictly ax <= 0.118)
        if (ry > 0.68 && ax > 0.112) return false;
        if (state.garmentId === "G2_ORANGE_GIRL") {
          const inCup = (ry >= 0.682 && ry <= 0.785 && ax <= 0.106);
          const inStrap = (ry > 0.785 && ry <= 0.836 && ax >= 0.028 && ax <= 0.066 && rz > -0.03);
          const waistW = 0.046 + Math.pow(Math.abs(ry - 0.620) / 0.065, 2.0) * 0.048;
          const inWaistBridge = (ry >= 0.555 && ry < 0.682 && ((rz >= -0.01 && ax <= waistW) || (rz < -0.01 && ry <= 0.595 && ax <= 0.092)));
          const briefMaxW = 0.036 + smoothstep(0.468, 0.555, ry) * 0.088;
          const inBrief = (ry >= 0.468 && ry < 0.555 && ax <= briefMaxW);
          return inCup || inStrap || inWaistBridge || inBrief;
        } else if (state.garmentId === "G3_BANDEAU_BOYSHORTS") {
          const inBandeau = (ry >= 0.690 && ry <= 0.776 && ax <= 0.106);
          const inBoyshorts = (ry >= 0.456 && ry <= 0.560 && ax <= 0.136);
          return inBandeau || inBoyshorts;
        }
        return false;
      }

      const vIn = new Uint8Array(13380);
      for (let i = 0; i < 13380; i++) if (insideGarmentField(i)) vIn[i] = 1;

      const selTris = [];
      const edgeUseCount = new Map();
      const addEdge = (u, v) => {
        const k = u < v ? (u * 16384 + v) : (v * 16384 + u);
        edgeUseCount.set(k, (edgeUseCount.get(k) || 0) + 1);
      };
      for (let t = 0; t < bIdx.length; t += 3) {
        const a = bIdx[t], b = bIdx[t + 1], c = bIdx[t + 2];
        if (a >= 13380 || b >= 13380 || c >= 13380) continue;
        if ((vIn[a] + vIn[b] + vIn[c]) >= 2) {
          selTris.push(a, b, c);
          addEdge(a, b); addEdge(b, c); addEdge(c, a);
        }
      }
      // Smooth garment hem boundary vertices (edges with count === 1) over 3 tangential passes for clean hems!
      const boundaryNbrs = new Map();
      for (const [k, cnt] of edgeUseCount.entries()) {
        if (cnt === 1) {
          const u = Math.floor(k / 16384), v = k % 16384;
          if (!boundaryNbrs.has(u)) boundaryNbrs.set(u, []);
          if (!boundaryNbrs.has(v)) boundaryNbrs.set(v, []);
          boundaryNbrs.get(u).push(v);
          boundaryNbrs.get(v).push(u);
        }
      }
      for (let pass = 0; pass < 3; pass++) {
        const updates = [];
        for (const [u, nbrs] of boundaryNbrs.entries()) {
          if (nbrs.length >= 2) {
            const p3 = u * 3, n0 = nbrs[0] * 3, n1 = nbrs[1] * 3;
            let nx = gPos[p3] * 0.40 + (gPos[n0] + gPos[n1]) * 0.30;
            let ny = gPos[p3 + 1] * 0.40 + (gPos[n0 + 1] + gPos[n1 + 1]) * 0.30;
            let nz = gPos[p3 + 2] * 0.40 + (gPos[n0 + 2] + gPos[n1 + 2]) * 0.30;
            const dotN = (nx - wp[p3]) * bn[p3] + (ny - wp[p3 + 1]) * bn[p3 + 1] + (nz - wp[p3 + 2]) * bn[p3 + 2];
            const minClear = 0.0018 * hScale;
            if (dotN < minClear) {
              const push = minClear - dotN;
              nx += bn[p3] * push; ny += bn[p3 + 1] * push; nz += bn[p3 + 2] * push;
            }
            updates.push([p3, nx, ny, nz]);
          }
        }
        for (const [p3, nx, ny, nz] of updates) { gPos[p3] = nx; gPos[p3 + 1] = ny; gPos[p3 + 2] = nz; }
      }"""

assert old_garment_filter in txt, "old_garment_filter not found"
txt = txt.replace(old_garment_filter, new_garment_filter, 1)

# 2b. Fix rebuildTailorSeams to filter using rest-pose coordinates (rp) so posed arms NEVER enter torso rings!
old_tailor = """      const H = human.getStats().statureM || 1.7526;
      const wp = human.workPos;
      const lineMat = new THREE.LineBasicMaterial({ color: 0x2e2e2e, linewidth: 2 });

      // 6 horizontal anthropometric & jigsaw circumference rings (Neck/Collar, Bust, Underbust, Waist, Pelvis/Glute, Knee)
      const yFracs = [0.832, 0.726, 0.682, 0.608, 0.528, 0.285];
      for (const yf of yFracs) {
        const yTarget = yf * H;
        const tol = 0.011 * H;
        const ringPts = [];
        for (let i = 0; i < 13380; i++) {
          const p3 = i * 3;
          const x = wp[p3], y = wp[p3 + 1], z = wp[p3 + 2];
          if (Math.abs(y - yTarget) > tol) continue;
          const armCut = (0.110 + Math.max(0, 0.765 - yf) * 0.46) * H;
          if (yf > 0.52 && Math.abs(x) > armCut) continue;
          if (yf < 0.48 && x < 0) continue; // right leg ring clean loop
          const cx = yf < 0.48 ? 0.055 * H : 0.0;
          ringPts.push({ ang: Math.atan2(z, x - cx), x, y: yTarget, z });
        }"""

new_tailor = """      const H = human.getStats().statureM || 1.7526;
      const wp = human.workPos;
      const rp = human.morphedRestPos;
      const lineMat = new THREE.LineBasicMaterial({ color: 0x2e2e2e, linewidth: 2 });

      // 6 horizontal anthropometric & jigsaw circumference rings (filtered in REST topology rp so posed arms never cross!)
      const yFracs = [0.832, 0.726, 0.682, 0.608, 0.528, 0.285];
      for (const yf of yFracs) {
        const yTarget = yf * H;
        const tol = 0.010 * H;
        const ringPts = [];
        for (let i = 0; i < 13380; i++) {
          const p3 = i * 3;
          const rx = rp[p3], ry = rp[p3 + 1];
          if (Math.abs(ry - yTarget) > tol) continue;
          // In rest A-pose, torso is strictly |rx| <= 0.122 * H! Posed arms/wrists have |rx| >= 0.16 * H in rp!
          if (yf > 0.50 && Math.abs(rx) > 0.128 * H) continue;
          if (yf < 0.48 && rx < 0.01 * H) continue; // single leg ring clean loop
          const x = wp[p3], y = wp[p3 + 1], z = wp[p3 + 2];
          let sumX = 0;
          ringPts.push({ x, y, z });
        }
        if (ringPts.length >= 10) {
          const meanX = ringPts.reduce((s, p) => s + p.x, 0) / ringPts.length;
          const meanZ = ringPts.reduce((s, p) => s + p.z, 0) / ringPts.length;
          for (const p of ringPts) p.ang = Math.atan2(p.z - meanZ, p.x - meanX);"""

old_tailor_tail = """        if (ringPts.length >= 10) {
          ringPts.sort((a, b) => a.ang - b.ang);
          const v3s = ringPts.map((p) => new THREE.Vector3(p.x * 1.004, p.y, p.z * 1.004));
          v3s.push(v3s[0].clone());
          tailorGroup.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(v3s), lineMat));
        }"""

new_tailor_tail = """          ringPts.sort((a, b) => a.ang - b.ang);
          const v3s = ringPts.map((p) => new THREE.Vector3(meanX + (p.x - meanX) * 1.012, p.y, meanZ + (p.z - meanZ) * 1.012));
          v3s.push(v3s[0].clone());
          tailorGroup.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(v3s), lineMat));
        }"""

assert old_tailor in txt and old_tailor_tail in txt, "old_tailor not found"
txt = txt.replace(old_tailor, new_tailor, 1).replace(old_tailor_tail, new_tailor_tail, 1)

# 3. D1-D8 Plate Exporter polish:
#    - Hide floor grid during studio plate renders (expose grid in stage or scan scene for GridHelper)
#    - Force garmentId = "NONE" on D4 Plain & D4 Tailor (D4 is bare mannequin!), keep garment on D6A & D7
#    - Stamp top-left view badges (width 208px) ONLY when !modeConfig.omitBadges (or stamp after clean front capture)
#    - De-collide Q15 Height Lineup right-hand labels & clean display names!
old_d1d8_render = """    if (modeConfig.forceGarmentId) st.garmentId = modeConfig.forceGarmentId;
    dualCtrl.updateAll(0);

    const H = human.getStats().statureM || 1.7526;
    stage.scene.background = new THREE.Color(modeConfig.bgHex !== undefined ? modeConfig.bgHex : 0xf1f5f9);
    if (stage.rulerGroup) stage.rulerGroup.visible = false;"""

new_d1d8_render = """    if (modeConfig.forceGarmentId !== undefined) st.garmentId = modeConfig.forceGarmentId;
    // On bare D4 clay/tailor exports, keep Slot B poles visible in #808080 clay!
    const prevSlotB = st.slotBAttached;
    if (modeConfig.ensureSlotBPoles && !st.frozenLock) st.slotBAttached = true;
    dualCtrl.updateAll(0);

    const H = human.getStats().statureM || 1.7526;
    stage.scene.background = new THREE.Color(modeConfig.bgHex !== undefined ? modeConfig.bgHex : 0xf1f5f9);
    if (stage.rulerGroup) stage.rulerGroup.visible = false;
    const hiddenHelpers = [];
    stage.scene.traverse((obj) => {
      if (obj.type === "GridHelper" && obj.visible) { obj.visible = false; hiddenHelpers.push(obj); }
    });"""

old_d1d8_badge_restore = """      ctx.drawImage(stage.renderer.domElement, idx * panelW, 0, panelW, panelH);
      // Crisp studio label badge
      ctx.fillStyle = "rgba(15, 23, 42, 0.84)";
      ctx.fillRect(idx * panelW + 8, 8, 152, 24);
      ctx.fillStyle = "#f8fafc";
      ctx.font = "bold 11px Inter, sans-serif";
      ctx.fillText(yw.code + " (" + modeConfig.tag + ")", idx * panelW + 14, 24);
    }

    // Restore live viewport cleanly
    Object.assign(st, savedState);"""

new_d1d8_badge_restore = """      ctx.drawImage(stage.renderer.domElement, idx * panelW, 0, panelW, panelH);
      if (idx === 0) sheet._cleanFrontCanvas = (() => {
        const fc = document.createElement("canvas"); fc.width = panelW; fc.height = panelH;
        fc.getContext("2d").drawImage(stage.renderer.domElement, 0, 0, panelW, panelH);
        return fc;
      })();
      // Crisp studio label badge (wide enough for full tag without clipping)
      ctx.fillStyle = "rgba(15, 23, 42, 0.88)";
      ctx.fillRect(idx * panelW + 8, 8, 214, 24);
      ctx.fillStyle = "#f8fafc";
      ctx.font = "bold 10.5px Inter, sans-serif";
      ctx.fillText(yw.code + " • " + modeConfig.tag, idx * panelW + 14, 24);
    }

    // Restore live viewport cleanly
    st.slotBAttached = prevSlotB;
    for (const hObj of hiddenHelpers) hObj.visible = true;
    Object.assign(st, savedState);"""

old_jigsaw_src = """  function slice5LayerJigsawSheet(frontOr4ViewCanvas) {
    // Slices the 000_FRONT panel (leftmost quarter of 4-view sheet) into the 5 interlocking jigsaw crops!
    const srcW = Math.floor(frontOr4ViewCanvas.width / 4);
    const srcH = frontOr4ViewCanvas.height;"""

new_jigsaw_src = """  function slice5LayerJigsawSheet(frontOr4ViewCanvas) {
    // Slices the clean unbadged 000_FRONT panel into the 5 interlocking jigsaw crops!
    const srcCanvas = frontOr4ViewCanvas._cleanFrontCanvas || frontOr4ViewCanvas;
    const srcW = frontOr4ViewCanvas._cleanFrontCanvas ? srcCanvas.width : Math.floor(frontOr4ViewCanvas.width / 4);
    const srcH = srcCanvas.height;"""

txt = txt.replace("ctx.drawImage(frontOr4ViewCanvas, 0, yTopPx,", "ctx.drawImage(srcCanvas, 0, yTopPx,")

old_q15_ticks = """    for (const t of ticks) {
      const y = Math.round(floorY - t.m * pxPerMeter);
      ctx.strokeStyle = "#334155";
      ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(40, y); ctx.lineTo(c.width - 20, y); ctx.stroke();
      ctx.fillStyle = "#94a3b8";
      ctx.font = "11px Inter, sans-serif";
      ctx.fillText(t.label, c.width - 310, y - 4);
    }"""

new_q15_ticks = """    // Sort ticks tall -> short and enforce >= 15 px vertical separation on right-hand text callouts!
    const sortedTicks = ticks.slice().sort((a, b) => b.m - a.m);
    let lastLabelY = -999;
    for (const t of sortedTicks) {
      const y = Math.round(floorY - t.m * pxPerMeter);
      ctx.strokeStyle = "#334155";
      ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(40, y); ctx.lineTo(c.width - 345, y); ctx.stroke();
      const labelY = Math.max(y + 3, lastLabelY + 16);
      lastLabelY = labelY;
      ctx.strokeStyle = "#475569";
      ctx.beginPath(); ctx.moveTo(c.width - 345, y); ctx.lineTo(c.width - 326, labelY - 3); ctx.stroke();
      ctx.fillStyle = "#cbd5e1";
      ctx.font = "11px Inter, sans-serif";
      ctx.fillText(t.label, c.width - 320, labelY);
    }"""

old_q15_name = 'ctx.fillText((p.slot_code || "") + " " + (p.display_name || "").split(" ")[1], cx - 36, floorY + 18);'
new_q15_name = """const shortNm = (p.display_name || "").replace(/^\\d+[A-Z]?\\s+/, "").replace(/^(RADM|CDR|LCDR)\\s+/i, "").split(/[\\s(\\[—]/)[0];
      ctx.fillText((p.slot_code || "") + " " + shortNm, cx - 34, floorY + 18);"""

old_pack_calls = """    const d4PlainCanvas = render4ViewComposite(stage, human, dualCtrl, {
      shaderMode: "CLAY_808080", tag: "D4_PLAIN_808080", bgHex: 0xe2e8f0
    });
    const d4TailorCanvas = render4ViewComposite(stage, human, dualCtrl, {
      shaderMode: "TAILOR_2E2E2E", tag: "D4_TAILOR_2E2E2E", bgHex: 0xe2e8f0
    });"""

new_pack_calls = """    const d4PlainCanvas = render4ViewComposite(stage, human, dualCtrl, {
      shaderMode: "CLAY_808080", forceGarmentId: "NONE", ensureSlotBPoles: true, tag: "D4_PLAIN_808080", bgHex: 0xe2e8f0
    });
    const d4TailorCanvas = render4ViewComposite(stage, human, dualCtrl, {
      shaderMode: "TAILOR_2E2E2E", forceGarmentId: "NONE", ensureSlotBPoles: true, tag: "D4_TAILOR_2E2E2E", bgHex: 0xe2e8f0
    });"""

for old_s, new_s in [
    (old_d1d8_render, new_d1d8_render),
    (old_d1d8_badge_restore, new_d1d8_badge_restore),
    (old_jigsaw_src, new_jigsaw_src),
    (old_q15_ticks, new_q15_ticks),
    (old_q15_name, new_q15_name),
    (old_pack_calls, new_pack_calls),
]:
    assert old_s in txt, f"Missing block: {old_s[:60]}"
    txt = txt.replace(old_s, new_s, 1)

js_path.write_text(txt, encoding="utf-8")
print("Applied all 4 visual polish fixes cleanly!")

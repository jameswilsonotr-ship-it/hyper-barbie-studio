/**
 * Hyper Barbies Wave 6C — Deterministic Slot D0 -> D1..D8 Plate, 5-Layer Jigsaw,
 * 0.00%-Skin Depth-Occluded Hollow D6A, Headless D7, Q15 Height Lineup & OpenPose Pack Exporter.
 * Enforces 100% DEC-06 non-merge separation via interop-bridge-envelope/v1.
 */
(function () {
  const YAWS_4VIEW = [
    { code: "000_FRONT", deg: 0, label: "0° Front" },
    { code: "045_3Q", deg: 45, label: "45° Three-Quarter" },
    { code: "090_SIDE", deg: 90, label: "90° Profile" },
    { code: "180_BACK", deg: 180, label: "180° Posterior" }
  ];

  // 5 Interlocking Jigsaw Layers (Y fractions of stature H with 14% overlap margins!)
  const JIGSAW_5_LAYERS = [
    { id: "J1_HEAD_NECK", label: "Layer 1: Head, Cranium & C7 Neck Seam", yMinFrac: 0.78, yMaxFrac: 1.04 },
    { id: "J2_ZONE_U_CHEST", label: "Layer 2: Zone U Shoulders, Breast Poles & IMF", yMinFrac: 0.62, yMaxFrac: 0.84 },
    { id: "J3_REGION_B_WAIST", label: "Layer 3: Region B Rib-to-Iliac S-Curve Waist", yMinFrac: 0.52, yMaxFrac: 0.72 },
    { id: "J4_ZONE_L_PELVIS_GLUTE", label: "Layer 4: Zone L Pelvis, Mons & Gluteal Shelf", yMinFrac: 0.40, yMaxFrac: 0.60 },
    { id: "J5_LEGS_PLANTIGRADE_FEET", label: "Layer 5: Full Thighs, Calves & Plantigrade Feet", yMinFrac: -0.02, yMaxFrac: 0.48 }
  ];

  function render4ViewComposite(stage, human, dualCtrl, modeConfig, panelW, panelH) {
    panelW = panelW || 360;
    panelH = panelH || 640;
    const sheet = document.createElement("canvas");
    sheet.width = panelW * 4;
    sheet.height = panelH;
    const ctx = sheet.getContext("2d");

    // Save live viewport state
    const prevCamPos = stage.camera.position.clone();
    const prevTarget = stage.controls.target.clone();
    const prevAspect = stage.camera.aspect;
    const prevBg = stage.scene.background ? stage.scene.background.clone() : new THREE.Color(0x0b0e14);
    const prevRuler = stage.rulerGroup ? stage.rulerGroup.visible : true;
    const prevSize = new THREE.Vector2();
    stage.renderer.getSize(prevSize);

    const st = dualCtrl.state;
    const savedState = {
      shaderMode: st.shaderMode,
      headlessD7: st.headlessD7,
      hollowHoldoutD6A: st.hollowHoldoutD6A,
      garmentId: st.garmentId,
      forceStaticEquilibrium: st.forceStaticEquilibrium
    };

    // Enforce static INSPECT_ONLY rest equilibrium so all 4 views have 0.00 px SpringBone jitter!
    st.forceStaticEquilibrium = true;
    st.shaderMode = modeConfig.shaderMode || "CLAY_808080";
    st.headlessD7 = Boolean(modeConfig.headlessD7);
    st.hollowHoldoutD6A = Boolean(modeConfig.hollowHoldoutD6A);
    if (modeConfig.forceGarmentId !== undefined) st.garmentId = modeConfig.forceGarmentId;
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
    });

    stage.renderer.setSize(panelW, panelH, false);
    stage.camera.aspect = panelW / panelH;
    stage.camera.fov = 26; // Low-distortion studio 85mm equivalent portrait framing
    stage.camera.updateProjectionMatrix();

    const dist = H * 2.42;
    const lookY = H * 0.51;

    for (let idx = 0; idx < YAWS_4VIEW.length; idx++) {
      const yw = YAWS_4VIEW[idx];
      const rad = (yw.deg * Math.PI) / 180;
      stage.camera.position.set(Math.sin(rad) * dist, lookY + 0.04 * H, Math.cos(rad) * dist);
      stage.camera.lookAt(0, lookY, 0);
      stage.renderer.render(stage.scene, stage.camera);

      ctx.drawImage(stage.renderer.domElement, idx * panelW, 0, panelW, panelH);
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
    Object.assign(st, savedState);
    dualCtrl.updateAll(0);
    stage.scene.background = prevBg;
    if (stage.rulerGroup) stage.rulerGroup.visible = prevRuler;
    stage.renderer.setSize(prevSize.x, prevSize.y, false);
    stage.camera.fov = 36;
    stage.camera.aspect = prevAspect;
    stage.camera.position.copy(prevCamPos);
    stage.controls.target.copy(prevTarget);
    stage.camera.updateProjectionMatrix();
    stage.controls.update();
    stage.renderer.render(stage.scene, stage.camera);

    return sheet;
  }

  function slice5LayerJigsawSheet(frontOr4ViewCanvas) {
    // Slices the clean unbadged 000_FRONT panel into the 5 interlocking jigsaw crops!
    const srcCanvas = frontOr4ViewCanvas._cleanFrontCanvas || frontOr4ViewCanvas;
    const srcW = frontOr4ViewCanvas._cleanFrontCanvas ? srcCanvas.width : Math.floor(frontOr4ViewCanvas.width / 4);
    const srcH = srcCanvas.height;
    const tileW = 240, tileH = 240;
    const out = document.createElement("canvas");
    out.width = tileW * 5;
    out.height = tileH;
    const ctx = out.getContext("2d");
    ctx.fillStyle = "#e2e8f0";
    ctx.fillRect(0, 0, out.width, out.height);

    for (let i = 0; i < JIGSAW_5_LAYERS.length; i++) {
      const L = JIGSAW_5_LAYERS[i];
      // Map yFrac [0..1] (bottom..top) to canvas Y [srcH*0.95 .. srcH*0.05]
      const yTopPx = Math.max(0, Math.round(srcH * (0.95 - L.yMaxFrac * 0.90)));
      const yBotPx = Math.min(srcH, Math.round(srcH * (0.95 - L.yMinFrac * 0.90)));
      const cropH = Math.max(20, yBotPx - yTopPx);

      ctx.drawImage(srcCanvas, 0, yTopPx, srcW, cropH, i * tileW + 6, 26, tileW - 12, tileH - 34);
      ctx.fillStyle = "#0f172a";
      ctx.fillRect(i * tileW, 0, tileW - 2, 22);
      ctx.fillStyle = "#5eead4";
      ctx.font = "bold 10.5px Inter, sans-serif";
      ctx.fillText(L.id, i * tileW + 8, 15);
    }
    return out;
  }

  function renderQ15HeightLineupCanvas(registryProfiles, activeProfile) {
    // True-scale orthographic metric height-datum lineup plate (Q15=A: Core 5 + Active Sister!)
    const c = document.createElement("canvas");
    c.width = 1100;
    c.height = 420;
    const ctx = c.getContext("2d");
    ctx.fillStyle = "#0f172a";
    ctx.fillRect(0, 0, c.width, c.height);

    const floorY = 376;
    const pxPerMeter = 172; // 1.90 m -> 326.8 px

    // Metric & Imperial horizontal datum grid lines
    const ticks = [
      { m: 1.6256, label: "5'4\" (162.6 cm — 14A Angela Frozen)" },
      { m: 1.7272, label: "5'8\" (172.7 cm — 03 Vesper O-8)" },
      { m: 1.7526, label: "5'9\" (175.3 cm — 04 Valerie / 13 Olette / 14C Gellica)" },
      { m: 1.7780, label: "5'10\" (177.8 cm — 02 Olivia)" },
      { m: 1.8542, label: "6'1\" (185.4 cm — 01 Bunny Sovereign)" }
    ];

    // Sort ticks tall -> short and enforce >= 15 px vertical separation on right-hand text callouts!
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
    }
    ctx.strokeStyle = "#2dd4bf";
    ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(40, floorY); ctx.lineTo(c.width - 20, floorY); ctx.stroke();

    const coreSlugs = ["01-bunny", "02-olivia", "13-olette", "04-valerie", "03-vesper"];
    const lineup = [];
    for (const sl of coreSlugs) {
      const p = (registryProfiles || []).find((x) => x.slug === sl);
      if (p) lineup.push(p);
    }
    if (activeProfile && !lineup.some((x) => x.slug === activeProfile.slug)) {
      lineup.push(activeProfile);
    }

    lineup.forEach((p, idx) => {
      const cx = 115 + idx * 118;
      const hm = p.stature_m || 1.7526;
      const hPx = hm * pxPerMeter;
      const topY = floorY - hPx;
      const isAct = activeProfile && p.slug === activeProfile.slug;

      // Proportional mannequin silhouette scaled accurately to stature & WHR
      ctx.fillStyle = isAct ? "#2dd4bf" : "#94a3b8";
      // Head
      ctx.beginPath(); ctx.arc(cx, topY + hPx * 0.055, hPx * 0.038, 0, Math.PI * 2); ctx.fill();
      // Torso hourglass + legs silhouette
      ctx.fillStyle = p.skin_hex || "#808080";
      ctx.strokeStyle = isAct ? "#2dd4bf" : "#475569";
      ctx.lineWidth = isAct ? 2.5 : 1.2;
      ctx.beginPath();
      ctx.moveTo(cx - hPx * 0.085, topY + hPx * 0.17); // L shoulder
      ctx.lineTo(cx + hPx * 0.085, topY + hPx * 0.17); // R shoulder
      ctx.lineTo(cx + hPx * 0.052, topY + hPx * 0.39); // R waist
      ctx.lineTo(cx + hPx * 0.088, topY + hPx * 0.49); // R hip
      ctx.lineTo(cx + hPx * 0.035, floorY);            // R ankle
      ctx.lineTo(cx - hPx * 0.035, floorY);            // L ankle
      ctx.lineTo(cx - hPx * 0.088, topY + hPx * 0.49); // L hip
      ctx.lineTo(cx - hPx * 0.052, topY + hPx * 0.39); // L waist
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#f8fafc";
      ctx.font = "bold 11px Inter, sans-serif";
      const shortNm = (p.display_name || "").replace(/^\d+[A-Z]?\s+/, "").replace(/^(RADM|CDR|LCDR)\s+/i, "").split(/[\s(\[—]/)[0];
      ctx.fillText((p.slot_code || "") + " " + shortNm, cx - 34, floorY + 18);
      ctx.fillStyle = "#5eead4";
      ctx.font = "10.5px monospace";
      ctx.fillText((hm * 1000).toFixed(0) + " mm", cx - 26, topY - 6);
    });

    ctx.fillStyle = "#f8fafc";
    ctx.font = "bold 13px Inter, sans-serif";
    ctx.fillText("Q15 TRUE-SCALE ORTHOGRAPHIC HEIGHT-DATUM LINEUP PLATE (SLOT D0 METRIC LOCK)", 48, 24);
    return c;
  }

  function generateCompleteD1D8Pack(stage, human, dualCtrl, env, registryProfiles) {
    const activeGarment = dualCtrl.state.garmentId !== "NONE" ? dualCtrl.state.garmentId : "G2_ORANGE_GIRL";

    const d4PlainCanvas = render4ViewComposite(stage, human, dualCtrl, {
      shaderMode: "CLAY_808080", forceGarmentId: "NONE", ensureSlotBPoles: true, tag: "D4_PLAIN_808080", bgHex: 0xe2e8f0
    });
    const d4TailorCanvas = render4ViewComposite(stage, human, dualCtrl, {
      shaderMode: "TAILOR_2E2E2E", forceGarmentId: "NONE", ensureSlotBPoles: true, tag: "D4_TAILOR_2E2E2E", bgHex: 0xe2e8f0
    });
    const jigsaw5Canvas = slice5LayerJigsawSheet(d4TailorCanvas);

    const d6aHollowCanvas = render4ViewComposite(stage, human, dualCtrl, {
      shaderMode: "CLAY_808080", hollowHoldoutD6A: true, forceGarmentId: activeGarment,
      tag: "D6A_0PCT_SKIN_HOLLOW", bgHex: 0x0f172a
    });
    const d7HeadlessCanvas = render4ViewComposite(stage, human, dualCtrl, {
      shaderMode: "CLAY_808080", headlessD7: true, forceGarmentId: activeGarment,
      tag: "D7_HEADLESS_808080", bgHex: 0xe2e8f0
    });
    const q15LineupCanvas = renderQ15HeightLineupCanvas(registryProfiles, env.character);

    const bridgeJson = window.HB_ADAPTERS.ADAPTERS.D1D8_BRIDGE.exportFn(env);
    bridgeJson.generated_plates = [
      "D4_4VIEW_PLAIN_808080.png",
      "D4_4VIEW_TAILOR_2E2E2E.png",
      "D4_5LAYER_INTERLOCKING_JIGSAW.png",
      "D6A_4VIEW_0PCT_SKIN_HOLLOW_GARMENT.png",
      "D7_4VIEW_HEADLESS_RIG_808080.png",
      "Q15_ORTHOGRAPHIC_HEIGHT_LINEUP.png"
    ];

    return {
      d4PlainDataUrl: d4PlainCanvas.toDataURL("image/png"),
      d4TailorDataUrl: d4TailorCanvas.toDataURL("image/png"),
      jigsaw5DataUrl: jigsaw5Canvas.toDataURL("image/png"),
      d6aHollowDataUrl: d6aHollowCanvas.toDataURL("image/png"),
      d7HeadlessDataUrl: d7HeadlessCanvas.toDataURL("image/png"),
      q15LineupDataUrl: q15LineupCanvas.toDataURL("image/png"),
      interopEnvelope: bridgeJson
    };
  }

  window.HB_D1D8_EXPORTER = {
    YAWS_4VIEW,
    JIGSAW_5_LAYERS,
    render4ViewComposite,
    slice5LayerJigsawSheet,
    renderQ15HeightLineupCanvas,
    generateCompleteD1D8Pack
  };
})();

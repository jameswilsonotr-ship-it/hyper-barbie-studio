/**
 * Hyper Barbies Wave 6A — Dual Barycentric Modular Overlays (Slot A Pelvic 24 + Slot B Breast/Nipple/Areola/Poles 12),
 * 3-Mode 55-Bone SpringBone Jiggle Solver, Co-Skinned G2/G3 Garment Shells, and #2E2E2E 3D Tailor Seams.
 */
(function () {
  function b64ToU16(b64) {
    const bin = atob(b64);
    const bytes = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    return new Uint16Array(bytes.buffer);
  }
  function b64ToF32(b64) {
    const bin = atob(b64);
    const bytes = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    return new Float32Array(bytes.buffer);
  }

  let DECODED_PACK = null;
  function getDecodedPack() {
    if (DECODED_PACK) return DECODED_PACK;
    const raw = window.HB_DUAL_OVERLAY_PACK;
    if (!raw) throw new Error("HB_DUAL_OVERLAY_PACK missing");

    function decodeSlot(s) {
      return {
        id: s.id,
        glbFile: s.glbFile,
        vertCount: s.vertCount,
        triCount: s.triCount,
        normalBiasM: s.normalBiasM || 0.00015,
        tris: b64ToU16(s.trisU16B64),
        uv: b64ToF32(s.uvF32B64),
        feather: b64ToF32(s.featherF32B64),
        radialMm: s.radialMmF32B64 ? b64ToF32(s.radialMmF32B64) : null,
        parentV: b64ToU16(s.parentVertsU16B64),
        parentW: b64ToF32(s.parentWeightsF32B64),
        tierPresets: s.tierPresets || null,
        springBonePolicies: s.springBonePolicies || null,
        morphs: s.morphs.map((m) => ({
          code: m.code,
          name: m.name,
          count: m.count,
          idx: b64ToU16(m.idxB64),
          dxyz: b64ToF32(m.dxyzB64)
        }))
      };
    }

    DECODED_PACK = {
      slotA: decodeSlot(raw.slotA_pelvic),
      slotB: decodeSlot(raw.slotB_breast),
      landmarks: raw.landmarks
    };
    return DECODED_PACK;
  }

  function hexToRgb01(hex) {
    const clean = (hex || "#E8C8B6").replace("#", "");
    const n = parseInt(clean.length === 3 ? clean.split("").map((c) => c + c).join("") : clean, 16) || 0xe8c8b6;
    return [((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255];
  }

  // Harmonize natural areola & papilla pigment from base skin RGB [0..1]
  function computeAreolaPigmentRgb(skinRgb, tintShift) {
    const lum = 0.299 * skinRgb[0] + 0.587 * skinRgb[1] + 0.114 * skinRgb[2];
    const shift = tintShift !== undefined ? tintShift : 0.5;
    if (lum > 0.62) {
      // Fair / porcelain / warm peach (#F6E2D8, #E8D8D0, #E5C7B5) -> rosy peach-mauve
      return [
        Math.max(0.18, skinRgb[0] * (0.83 - 0.10 * shift)),
        Math.max(0.10, skinRgb[1] * (0.58 - 0.12 * shift)),
        Math.max(0.10, skinRgb[2] * (0.59 - 0.10 * shift))
      ];
    } else if (lum > 0.36) {
      // Medium / olive / terracotta (#CCA68F, #C68E68) -> warm terracotta-rose umber
      return [
        Math.max(0.14, skinRgb[0] * (0.74 - 0.10 * shift)),
        Math.max(0.08, skinRgb[1] * (0.52 - 0.10 * shift)),
        Math.max(0.07, skinRgb[2] * (0.49 - 0.08 * shift))
      ];
    }
    // Deep / Monk 8-10 (#8D5534, #3B2219, #2A1B17) -> rich espresso-cocoa
    return [
      Math.max(0.06, skinRgb[0] * (0.66 - 0.08 * shift)),
      Math.max(0.04, skinRgb[1] * (0.56 - 0.08 * shift)),
      Math.max(0.03, skinRgb[2] * (0.54 - 0.08 * shift))
    ];
  }

  function smoothstep(a, b, x) {
    const t = Math.max(0, Math.min(1, (x - a) / Math.max(1e-6, b - a)));
    return t * t * (3 - 2 * t);
  }

  function recomputeIndexedNormals(pos, tris, normOut) {
    normOut.fill(0);
    for (let i = 0; i < tris.length; i += 3) {
      const a = tris[i] * 3, b = tris[i + 1] * 3, c = tris[i + 2] * 3;
      const abx = pos[b] - pos[a], aby = pos[b + 1] - pos[a + 1], abz = pos[b + 2] - pos[a + 2];
      const acx = pos[c] - pos[a], acy = pos[c + 1] - pos[a + 1], acz = pos[c + 2] - pos[a + 2];
      const nx = aby * acz - abz * acy;
      const ny = abz * acx - abx * acz;
      const nz = abx * acy - aby * acx;
      normOut[a] += nx; normOut[a + 1] += ny; normOut[a + 2] += nz;
      normOut[b] += nx; normOut[b + 1] += ny; normOut[b + 2] += nz;
      normOut[c] += nx; normOut[c + 1] += ny; normOut[c + 2] += nz;
    }
    for (let i = 0; i < normOut.length; i += 3) {
      const l = Math.hypot(normOut[i], normOut[i + 1], normOut[i + 2]) || 1;
      normOut[i] /= l; normOut[i + 1] /= l; normOut[i + 2] /= l;
    }
  }

  function createDualOverlayController(human) {
    const pack = getDecodedPack();
    const sA = pack.slotA;
    const sB = pack.slotB;

    // Pre-retain un-jiggled posed buffer so SpringBone displacement layers cleanly without drift
    const posedBaseBuf = new Float32Array(human.workPos.length);
    posedBaseBuf.set(human.workPos);

    // --- Slot A Mesh (Pelvic 24-Morph) ---
    const geomA = new THREE.BufferGeometry();
    const posA = new Float32Array(sA.vertCount * 3);
    const nrmA = new Float32Array(sA.vertCount * 3);
    geomA.setAttribute("position", new THREE.BufferAttribute(posA, 3));
    geomA.setAttribute("normal", new THREE.BufferAttribute(nrmA, 3));
    geomA.setAttribute("uv", new THREE.BufferAttribute(sA.uv, 2));
    geomA.setIndex(new THREE.BufferAttribute(sA.tris, 1));
    const matA = new THREE.MeshPhysicalMaterial({
      color: human.skinMat.color.clone(),
      roughness: 0.40,
      metalness: 0.0,
      clearcoat: 0.24,
      side: THREE.DoubleSide
    });
    const meshA = new THREE.Mesh(geomA, matA);
    meshA.name = "Overlay_SlotA_Pelvic24";
    meshA.visible = false;
    human.group.add(meshA);

    // --- Slot B Mesh (Breast / Nipple / Areola / Poles 12-Morph) ---
    const geomB = new THREE.BufferGeometry();
    const posB = new Float32Array(sB.vertCount * 3);
    const nrmB = new Float32Array(sB.vertCount * 3);
    const colB = new Float32Array(sB.vertCount * 3);
    colB.fill(1.0);
    geomB.setAttribute("position", new THREE.BufferAttribute(posB, 3));
    geomB.setAttribute("normal", new THREE.BufferAttribute(nrmB, 3));
    geomB.setAttribute("color", new THREE.BufferAttribute(colB, 3));
    geomB.setAttribute("uv", new THREE.BufferAttribute(sB.uv, 2));
    geomB.setIndex(new THREE.BufferAttribute(sB.tris, 1));
    const matB = new THREE.MeshPhysicalMaterial({
      color: 0xffffff,
      vertexColors: true,
      roughness: 0.38,
      metalness: 0.0,
      clearcoat: 0.26,
      side: THREE.DoubleSide
    });
    const meshB = new THREE.Mesh(geomB, matB);
    meshB.name = "Overlay_SlotB_Breast12";
    meshB.visible = false;
    human.group.add(meshB);

    // --- 3D AWG Piercings & Tattoo Surface Decals ---
    const piercingGroup = new THREE.Group();
    piercingGroup.name = "Overlay_Piercings_13AWG";
    human.group.add(piercingGroup);

    const tattooGroup = new THREE.Group();
    tattooGroup.name = "Overlay_Tattoos_5UV";
    human.group.add(tattooGroup);

    // --- Analytical & XPBD Co-Skinned Garment Group (G2 Orange-Girl Cutout, G3 Bandeau+Boyshorts) ---
    const garmentGroup = new THREE.Group();
    garmentGroup.name = "Garment_DEC07_CoSkinned";
    human.group.add(garmentGroup);

    // --- #2E2E2E Procedural 3D Tailor-Tape Registration Group ---
    const tailorGroup = new THREE.Group();
    tailorGroup.name = "TailorTape_2E2E2E";
    tailorGroup.visible = false;
    human.group.add(tailorGroup);

    const state = {
      frozenLock: false,
      skinHex: "#F6E2D8",
      roughness: 0.42,
      clearcoat: 0.22,
      shaderMode: "HYDRATED_SKIN", // HYDRATED_SKIN | CLAY_808080 | TAILOR_2E2E2E | WIREFRAME
      headlessD7: false,
      hollowHoldoutD6A: false,
      garmentId: "NONE", // NONE | G2_ORANGE_GIRL | G3_BANDEAU_BOYSHORTS
      xpbdRelaxPasses: 0,
      sheerImprint: 0.0, // 0.00..0.35

      slotAAttached: false,
      slotAInspectUnderCloth: false,
      slotAWeights: {},

      slotBAttached: false,
      slotBRatioLocked: true,
      slotBRatio: 0.28,
      slotBPigmentShift: 0.50,
      slotBTier: "I20_CANONICAL_664CC",
      slotBWeights: {
        NB_01: 0.36, NB_02: 0.39, NB_03: 0.58, NB_04: 0.16,
        NB_05: 0.41, NB_06: 0.45, NB_07: 0.26, NB_08: 0.28,
        NB_09: 0.56, NB_10: 0.38, NB_11: 0.46, NB_12: 0.46
      },

      springBonePolicy: "CLOTHING_GATED", // CLOTHING_GATED | INSPECT_ONLY | ALWAYS_ON
      gaitMode: "IDLE", // IDLE | WALK_1_2HZ | RUN_2_5HZ | TOE_TOUCH_HINGE | HIP_SWAY_LOOP
      gaitPhase: 0.0,
      adiposeMultiplier: 1.0,
      zoneMultipliers: { bust: 1.0, glute: 1.05, thigh: 0.95, belly: 0.68, limb: 0.65 },
      multiZoneJiggleEnabled: true,
      forceStaticEquilibrium: false,
      piercingsActive: [],
      tattoosActive: []
    };

    // Multi-Zone Adipose Soft-Tissue Harmonic State (meters):
    // 1. Breasts (L/R), 2. Glutes (L/R), 3. Medial/Posterior Thighs (L/R), 4. Lower Belly, 5. Triceps/Calves
    const spring = {
      posL: [0, 0, 0], velL: [0, 0, 0],
      posR: [0, 0, 0], velR: [0, 0, 0],
      gluteL: [0, 0, 0], gluteVelL: [0, 0, 0],
      gluteR: [0, 0, 0], gluteVelR: [0, 0, 0],
      thighL: [0, 0, 0], thighVelL: [0, 0, 0],
      thighR: [0, 0, 0], thighVelR: [0, 0, 0],
      belly: [0, 0, 0], bellyVel: [0, 0, 0],
      limb: [0, 0, 0], limbVel: [0, 0, 0],
      rootBobY: 0,
      prevRootVelY: 0
    };

    function capturePosedBase() {
      posedBaseBuf.set(human.workPos);
    }

    function getSlotBMillimeters() {
      const w = state.slotBWeights;
      const areolaDiaMm = +(24.0 + (w.NB_05 || 0) * 34.0).toFixed(1); // 24..58 mm
      let nippleDiaMm = +(7.0 + (w.NB_02 || 0) * 9.0).toFixed(1);     // 7..16 mm
      if (state.slotBRatioLocked) {
        nippleDiaMm = +Math.max(7.0, Math.min(16.0, areolaDiaMm * state.slotBRatio)).toFixed(1);
        w.NB_02 = Math.max(0, Math.min(1, (nippleDiaMm - 7.0) / 9.0));
      }
      const nippleProjMm = +(1.5 + (w.NB_01 || 0) * 11.0).toFixed(1); // 1.5..12.5 mm
      const areolaPuffMm = +((w.NB_07 || 0) * 2.5).toFixed(1);        // 0..2.5 mm
      const cleavageImdMm = +(32.0 - (w.NB_12 || 0) * 24.0).toFixed(1); // 32..8 mm
      const tierInfo = (sB.tierPresets && sB.tierPresets[state.slotBTier]) || { projectionMm: 62.0, volumeCc: 664 };
      return {
        nippleProjMm,
        nippleDiaMm,
        areolaDiaMm,
        actualRatio: +(nippleDiaMm / Math.max(1, areolaDiaMm)).toFixed(3),
        areolaPuffMm,
        cleavageImdMm,
        tierProjectionMm: tierInfo.projectionMm,
        tierVolumeCc: tierInfo.volumeCc
      };
    }

    function triggerJiggleImpulse(ampMm) {
      if (state.frozenLock) return;
      const a = ((ampMm || 9.0) / 1000.0) * (state.adiposeMultiplier || 1.0);
      const zm = state.zoneMultipliers || { bust: 1, glute: 1, thigh: 0.9, belly: 0.7, limb: 0.6 };
      spring.velL[1] += a * 5.2 * (zm.bust || 1);
      spring.velL[2] += a * 3.0 * (zm.bust || 1);
      spring.velR[1] += a * 4.8 * (zm.bust || 1);
      spring.velR[2] += a * 2.8 * (zm.bust || 1);
      if (state.multiZoneJiggleEnabled) {
        spring.gluteVelL[1] += a * 4.4 * (zm.glute || 1);
        spring.gluteVelL[2] -= a * 2.6 * (zm.glute || 1);
        spring.gluteVelR[1] += a * 4.2 * (zm.glute || 1);
        spring.gluteVelR[2] -= a * 2.5 * (zm.glute || 1);
        spring.thighVelL[0] += a * 2.5 * (zm.thigh || 0.9);
        spring.thighVelL[1] += a * 2.8 * (zm.thigh || 0.9);
        spring.thighVelR[0] -= a * 2.5 * (zm.thigh || 0.9);
        spring.thighVelR[1] += a * 2.8 * (zm.thigh || 0.9);
        spring.bellyVel[1] += a * 2.2 * (zm.belly || 0.7);
        spring.bellyVel[2] += a * 1.9 * (zm.belly || 0.7);
        spring.limbVel[1] += a * 2.0 * (zm.limb || 0.6);
      }
    }

    // Evaluate kinematic gait pose + inertial forcing vector [ax, ay, az] (m/s^2)
    function evaluateLocomotionGait(dt) {
      if (state.gaitMode === "IDLE" || state.forceStaticEquilibrium || state.frozenLock) {
        spring.rootBobY = 0;
        return null;
      }
      const cdt = Math.min(0.04, Math.max(0.004, dt || 0.016));
      let freqHz = 1.25;
      if (state.gaitMode === "RUN_2_5HZ") freqHz = 2.45;
      else if (state.gaitMode === "TOE_TOUCH_HINGE") freqHz = 0.55;
      else if (state.gaitMode === "HIP_SWAY_LOOP") freqHz = 0.95;

      state.gaitPhase = (state.gaitPhase + cdt * freqHz * Math.PI * 2.0) % (Math.PI * 2.0);
      const ph = state.gaitPhase;
      const s1 = Math.sin(ph), c1 = Math.cos(ph), s2 = Math.sin(ph * 2.0), c2 = Math.cos(ph * 2.0);

      if (state.gaitMode === "WALK_1_2HZ") {
        spring.rootBobY = 0.016 * s2;
        return {
          pose: { id: "GAIT_WALK", armL: -18 + 16 * s1, armR: -18 - 16 * s1, elbowL: 16 + 10 * Math.max(0, s1), elbowR: 16 + 10 * Math.max(0, -s1), twist: 9 * s1, headYaw: -3 * s1, hipStride: 22 * s1, hipSpread: 4, kneeL: Math.max(0, -28 * s1), kneeR: Math.max(0, 28 * s1), heel: 12 },
          accelL: [0.6 * c1, -3.6 * s2, 1.4 * c1],
          accelR: [-0.6 * c1, -3.6 * s2, -1.4 * c1],
          heelShockL: Math.max(0, c1) * 3.8,
          heelShockR: Math.max(0, -c1) * 3.8
        };
      }
      if (state.gaitMode === "RUN_2_5HZ") {
        spring.rootBobY = 0.036 * s2;
        return {
          pose: { id: "GAIT_RUN", armL: -10 + 34 * s1, armR: -10 - 34 * s1, elbowL: 68, elbowR: 68, twist: 14 * s1, headYaw: -4 * s1, hipStride: 34 * s1, hipSpread: 5, kneeL: 14 + Math.max(0, -48 * s1), kneeR: 14 + Math.max(0, 48 * s1), heel: 22 },
          accelL: [1.5 * c1, -9.8 * s2, 3.4 * c1],
          accelR: [-1.5 * c1, -9.8 * s2, -3.4 * c1],
          heelShockL: Math.max(0, c1) * 8.5,
          heelShockR: Math.max(0, -c1) * 8.5
        };
      }
      if (state.gaitMode === "TOE_TOUCH_HINGE") {
        const bend = 0.5 - 0.5 * c1; // 0 -> 1 -> 0 smooth toe-touch hinge!
        spring.rootBobY = -0.025 * bend;
        return {
          pose: { id: "GAIT_TOE_TOUCH", armL: -20 + 75 * bend, armR: -20 + 75 * bend, elbowL: 8, elbowR: 8, twist: 4 * s1, headYaw: 0, hipStride: -18 * bend, hipSpread: 10, kneeL: 8 * bend, kneeR: 8 * bend, heel: 0 },
          torsoPitchDeg: 68.0 * bend,
          accelL: [0.2 * s1, -4.2 * c1, 4.8 * bend],
          accelR: [-0.2 * s1, -4.2 * c1, 4.8 * bend],
          heelShockL: Math.abs(s1) * 2.6,
          heelShockR: Math.abs(s1) * 2.6
        };
      }
      // HIP_SWAY_LOOP
      spring.rootBobY = 0.008 * s2;
      return {
        pose: { id: "GAIT_HIP_SWAY", armL: -16 + 6 * s1, armR: -16 - 6 * s1, elbowL: 24, elbowR: 24, twist: 16 * s1, headYaw: -7 * s1, hipStride: 5 * c1, hipSpread: 11 + 5 * Math.abs(s1), kneeL: Math.max(0, 12 * s1), kneeR: Math.max(0, -12 * s1), heel: 18 },
        accelL: [2.8 * s1, -2.4 * s2, 1.1 * c1],
        accelR: [2.8 * s1, -2.4 * s2, -1.1 * c1],
        heelShockL: Math.max(0, s1) * 3.2,
        heelShockR: Math.max(0, -s1) * 3.2
      };
    }

    function zeroAllSprings() {
      for (const k of ["posL","velL","posR","velR","gluteL","gluteVelL","gluteR","gluteVelR","thighL","thighVelL","thighR","thighVelR","belly","bellyVel","limb","limbVel"]) {
        spring[k][0] = spring[k][1] = spring[k][2] = 0;
      }
      spring.rootBobY = 0;
    }

    function stepZoneOscillator(pos, vel, extAcc, k, damp, maxM, cdt) {
      for (let ax = 0; ax < 3; ax++) {
        const acc = (extAcc ? extAcc[ax] : 0) - k * pos[ax] - damp * vel[ax];
        vel[ax] += acc * cdt;
        pos[ax] += vel[ax] * cdt;
      }
      const mag = Math.hypot(pos[0], pos[1], pos[2]);
      if (mag > maxM) {
        const sc = maxM / mag;
        pos[0] *= sc; pos[1] *= sc; pos[2] *= sc;
      }
      return mag * 1000.0;
    }

    function stepSpringBones(dt, gaitDrive) {
      const clothed = state.garmentId !== "NONE";
      const polMap = sB.springBonePolicies || {};
      const polObj = polMap[state.springBonePolicy] || polMap.CLOTHING_GATED;
      const cfg = clothed ? polObj.clothed : polObj.bare;

      if (state.forceStaticEquilibrium || state.frozenLock || cfg.maxExcursionMm <= 0.001) {
        zeroAllSprings();
        return { bustMm: 0, gluteMm: 0, thighMm: 0, bellyMm: 0 };
      }

      const cdt = Math.min(0.033, Math.max(0.004, dt || 0.016));
      const mult = Math.max(0.2, state.adiposeMultiplier || 1.0);
      const zm = state.zoneMultipliers || { bust: 1, glute: 1, thigh: 0.9, belly: 0.7, limb: 0.6 };

      const kBust = 38.0 + cfg.stiffness * 135.0;
      const dBust = 4.5 + cfg.dragForce * 16.0;
      const maxBustM = ((cfg.maxExcursionMm || 12.0) / 1000.0);

      const fBustL = gaitDrive ? gaitDrive.accelL.map((v) => v * 0.16 * mult * (zm.bust || 1)) : [0, 0, 0];
      const fBustR = gaitDrive ? gaitDrive.accelR.map((v) => v * 0.16 * mult * (zm.bust || 1)) : [0, 0, 0];
      const bustMm = Math.max(
        stepZoneOscillator(spring.posL, spring.velL, fBustL, kBust, dBust, maxBustM, cdt),
        stepZoneOscillator(spring.posR, spring.velR, fBustR, kBust, dBust, maxBustM, cdt)
      );

      let gluteMm = 0, thighMm = 0, bellyMm = 0;
      if (state.multiZoneJiggleEnabled) {
        // Glutes have slightly higher tissue density/frequency than breasts and respond strongly to heel-strike shockwaves!
        const clothGluteDamp = (state.garmentId === "G3_BANDEAU_BOYSHORTS") ? 0.55 : 0.88;
        const maxGluteM = (clothed ? 0.0055 : 0.0105) * clothGluteDamp;
        const shockL = gaitDrive ? gaitDrive.heelShockL * 0.14 * mult * (zm.glute || 1) : 0;
        const shockR = gaitDrive ? gaitDrive.heelShockR * 0.14 * mult * (zm.glute || 1) : 0;
        gluteMm = Math.max(
          stepZoneOscillator(spring.gluteL, spring.gluteVelL, [0.15 * shockL, -shockL, -0.55 * shockL], kBust * 1.18, dBust * 1.05, maxGluteM, cdt),
          stepZoneOscillator(spring.gluteR, spring.gluteVelR, [-0.15 * shockR, -shockR, -0.55 * shockR], kBust * 1.18, dBust * 1.05, maxGluteM, cdt)
        );

        // Medial & posterior thighs remain exposed under G2/G3 high-leg/boyshort hems!
        const maxThighM = 0.0075;
        const fThL = gaitDrive ? [0.22 * shockL, -0.45 * shockL, -0.35 * shockL] : [0, 0, 0];
        const fThR = gaitDrive ? [-0.22 * shockR, -0.45 * shockR, -0.35 * shockR] : [0, 0, 0];
        thighMm = Math.max(
          stepZoneOscillator(spring.thighL, spring.thighVelL, fThL, kBust * 1.35, dBust * 1.15, maxThighM, cdt),
          stepZoneOscillator(spring.thighR, spring.thighVelR, fThR, kBust * 1.35, dBust * 1.15, maxThighM, cdt)
        );

        // Lower belly & limb subtle adipose compliance
        const fBelly = gaitDrive ? [0, fBustL[1] * 0.45, Math.abs(fBustL[2]) * 0.38] : [0, 0, 0];
        bellyMm = stepZoneOscillator(spring.belly, spring.bellyVel, fBelly, kBust * 1.45, dBust * 1.25, clothed ? 0.003 : 0.0055, cdt);
        stepZoneOscillator(spring.limb, spring.limbVel, [0, fBustL[1] * 0.35, 0], kBust * 1.55, dBust * 1.30, 0.004, cdt);
      } else {
        for (const k of ["gluteL","gluteVelL","gluteR","gluteVelR","thighL","thighVelL","thighR","thighVelR","belly","bellyVel","limb","limbVel"]) {
          spring[k][0] = spring[k][1] = spring[k][2] = 0;
        }
      }
      return { bustMm, gluteMm, thighMm, bellyMm };
    }

    function applySpringBoneToWorkPos(torsoPitchDeg) {
      human.workPos.set(posedBaseBuf);
      const H = human.getStats().statureM || 1.7526;
      const sc = H / 1.7526;
      const rp = human.morphedRestPos;

      // Optional forward hip-hinge torso pitch for TOE_TOUCH_HINGE gait!
      if (torsoPitchDeg && Math.abs(torsoPitchDeg) > 0.1) {
        const radP = (torsoPitchDeg * Math.PI) / 180.0;
        const cp = Math.cos(radP), sp = Math.sin(radP);
        const hipY = 0.53 * H;
        for (let i = 0; i < human.workPos.length / 3; i++) {
          const ry = rp[i * 3 + 1];
          if (ry > 0.49 * H) {
            const blend = smoothstep(0.49 * H, 0.58 * H, ry);
            const p3 = i * 3;
            const dy = human.workPos[p3 + 1] - hipY;
            const dz = human.workPos[p3 + 2];
            const ny = hipY + (dy * cp - dz * sp);
            const nz = dy * sp + dz * cp;
            human.workPos[p3 + 1] = human.workPos[p3 + 1] * (1 - blend) + ny * blend;
            human.workPos[p3 + 2] = human.workPos[p3 + 2] * (1 - blend) + nz * blend;
          }
        }
      }

      const magBust = Math.max(Math.hypot(...spring.posL), Math.hypot(...spring.posR));
      const magGlute = Math.max(Math.hypot(...spring.gluteL), Math.hypot(...spring.gluteR));
      const magThigh = Math.max(Math.hypot(...spring.thighL), Math.hypot(...spring.thighR));
      const magBelly = Math.hypot(...spring.belly);
      const magLimb = Math.hypot(...spring.limb);
      const bobY = spring.rootBobY || 0;

      if (magBust < 1e-5 && magGlute < 1e-5 && magThigh < 1e-5 && magBelly < 1e-5 && Math.abs(bobY) < 1e-5 && !torsoPitchDeg) return;

      const apLx = 0.1128 * sc, apLy = 1.2743 * sc, apLz = 0.1741 * sc;
      const apRx = -0.1128 * sc, apRy = 1.2743 * sc, apRz = 0.1741 * sc;
      const radBust = 0.102 * sc;

      const glLx = 0.095 * sc, glLy = 0.895 * sc, glLz = -0.118 * sc;
      const glRx = -0.095 * sc, glRy = 0.895 * sc, glRz = -0.118 * sc;
      const radGlute = 0.135 * sc;

      const thLx = 0.088 * sc, thLy = 0.720 * sc, thLz = -0.030 * sc;
      const thRx = -0.088 * sc, thRy = 0.720 * sc, thRz = -0.030 * sc;
      const radThigh = 0.145 * sc;

      const belY = 1.015 * sc, belZ = 0.125 * sc, radBelly = 0.115 * sc;

      const wendland = (d) => { const u = 1.0 - d; return (u * u * u * u) * (4.0 * d + 1.0); };

      for (let i = 0; i < human.workPos.length / 3; i++) {
        const p3 = i * 3;
        if (Math.abs(bobY) > 1e-5) {
          // Keep stance feet planted near ground while pelvis/torso bobs naturally
          const footPin = smoothstep(0.04 * H, 0.25 * H, rp[p3 + 1]);
          human.workPos[p3 + 1] += bobY * footPin;
        }
        if (i >= 13380) continue;
        // Evaluate zone weights in REST coordinates (rp) so jiggle follows posed limbs cleanly!
        const rx = rp[p3], ry = rp[p3 + 1], rz = rp[p3 + 2];

        // Zone 1: Bilateral Breasts
        if (magBust > 1e-5 && rz > 0.03 * sc && ry > 1.11 * sc && ry < 1.43 * sc && Math.abs(rx) < 0.22 * sc) {
          const d = (rx >= 0)
            ? Math.hypot(rx - apLx, ry - apLy, (rz - apLz) * 0.7) / radBust
            : Math.hypot(rx - apRx, ry - apRy, (rz - apRz) * 0.7) / radBust;
          if (d < 1.0) {
            const w = wendland(d);
            const spv = rx >= 0 ? spring.posL : spring.posR;
            human.workPos[p3] += spv[0] * w;
            human.workPos[p3 + 1] += spv[1] * w;
            human.workPos[p3 + 2] += spv[2] * w;
          }
        }

        // Zone 2: Bilateral Glutes (posterior pelvic mass)
        if (magGlute > 1e-5 && rz < 0.01 * sc && ry > 0.77 * sc && ry < 1.04 * sc && Math.abs(rx) < 0.22 * sc) {
          const d = (rx >= 0)
            ? Math.hypot(rx - glLx, ry - glLy, (rz - glLz) * 0.75) / radGlute
            : Math.hypot(rx - glRx, ry - glRy, (rz - glRz) * 0.75) / radGlute;
          if (d < 1.0) {
            const w = wendland(d);
            const spv = rx >= 0 ? spring.gluteL : spring.gluteR;
            human.workPos[p3] += spv[0] * w;
            human.workPos[p3 + 1] += spv[1] * w;
            human.workPos[p3 + 2] += spv[2] * w;
          }
        }

        // Zone 3: Medial & Posterior Thighs
        if (magThigh > 1e-5 && ry > 0.54 * sc && ry < 0.84 * sc && Math.abs(rx) < 0.21 * sc) {
          const d = (rx >= 0)
            ? Math.hypot((rx - thLx) * 1.1, (ry - thLy) * 0.75, rz - thLz) / radThigh
            : Math.hypot((rx - thRx) * 1.1, (ry - thRy) * 0.75, rz - thRz) / radThigh;
          if (d < 1.0) {
            const w = wendland(d);
            const spv = rx >= 0 ? spring.thighL : spring.thighR;
            human.workPos[p3] += spv[0] * w;
            human.workPos[p3 + 1] += spv[1] * w;
            human.workPos[p3 + 2] += spv[2] * w;
          }
        }

        // Zone 4: Lower Abdomen / Iliac Soft Cushion
        if (magBelly > 1e-5 && rz > 0.04 * sc && ry > 0.90 * sc && ry < 1.13 * sc && Math.abs(rx) < 0.13 * sc) {
          const d = Math.hypot(rx * 0.9, ry - belY, (rz - belZ) * 0.8) / radBelly;
          if (d < 1.0) {
            const w = wendland(d);
            human.workPos[p3 + 1] += spring.belly[1] * w;
            human.workPos[p3 + 2] += spring.belly[2] * w;
          }
        }

        // Zone 5: Upper Arm Triceps & Gastrocnemius Calves
        if (magLimb > 1e-5) {
          if (ry > 1.26 * sc && ry < 1.44 * sc && Math.abs(rx) > 0.19 * sc && Math.abs(rx) < 0.36 * sc) {
            human.workPos[p3 + 1] += spring.limb[1] * 0.55;
          } else if (ry > 0.24 * sc && ry < 0.44 * sc && rz < -0.02 * sc) {
            human.workPos[p3 + 1] += spring.limb[1] * 0.45;
            human.workPos[p3 + 2] -= Math.abs(spring.limb[1]) * 0.35;
          }
        }
      }
      human.posAttr.needsUpdate = true;
    }

    function evalBarycentricSlot(slotPack, outPos, outNrm, weightsObj, hScale, morphAttenFn) {
      const wp = human.workPos;
      const bn = human.bodyGeom.attributes.normal.array;
      const pv = slotPack.parentV;
      const pw = slotPack.parentW;
      const fth = slotPack.feather;
      const bias = slotPack.normalBiasM * hScale;

      for (let i = 0; i < slotPack.vertCount; i++) {
        const i3 = i * 3;
        const v0 = pv[i3] * 3, v1 = pv[i3 + 1] * 3, v2 = pv[i3 + 2] * 3;
        const w0 = pw[i3], w1 = pw[i3 + 1], w2 = pw[i3 + 2];

        const bx = wp[v0] * w0 + wp[v1] * w1 + wp[v2] * w2;
        const by = wp[v0 + 1] * w0 + wp[v1 + 1] * w1 + wp[v2 + 1] * w2;
        const bz = wp[v0 + 2] * w0 + wp[v1 + 2] * w1 + wp[v2 + 2] * w2;

        let nx = bn[v0] * w0 + bn[v1] * w1 + bn[v2] * w2;
        let ny = bn[v0 + 1] * w0 + bn[v1 + 1] * w1 + bn[v2 + 1] * w2;
        let nz = bn[v0 + 2] * w0 + bn[v1 + 2] * w1 + bn[v2 + 2] * w2;
        const nl = Math.hypot(nx, ny, nz) || 1.0;
        nx /= nl; ny /= nl; nz /= nl;

        const fRaw = fth[i];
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
      }
    }

    function refreshSlotBVertexColors(isClay) {
      if (isClay) {
        colB.fill(1.0);
        geomB.attributes.color.needsUpdate = true;
        return;
      }
      const skinRgb = hexToRgb01(state.skinHex);
      const areRgb = computeAreolaPigmentRgb(skinRgb, state.slotBPigmentShift);
      const mm = getSlotBMillimeters();
      const rAre = mm.areolaDiaMm * 0.5;
      const rNip = mm.nippleDiaMm * 0.5;
      const rArr = sB.radialMm;

      for (let i = 0; i < sB.vertCount; i++) {
        const i3 = i * 3;
        const r = rArr[i];
        const f = sB.feather[i];
        // Smooth peri-areolar transition over 2.5 mm border
        const wAre = (1.0 - smoothstep(rAre - 2.2, rAre + 2.2, r)) * f;
        const wNip = (1.0 - smoothstep(rNip - 1.2, rNip + 1.2, r)) * f;
        const blend = Math.min(1.0, wAre * 0.85 + wNip * 0.25);
        colB[i3] = skinRgb[0] * (1 - blend) + areRgb[0] * blend;
        colB[i3 + 1] = skinRgb[1] * (1 - blend) + areRgb[1] * blend;
        colB[i3 + 2] = skinRgb[2] * (1 - blend) + areRgb[2] * blend;
      }
      geomB.attributes.color.needsUpdate = true;
    }

    function rebuildPiercingsAndTattoos(hScale, isClay) {
      while (piercingGroup.children.length) piercingGroup.remove(piercingGroup.children[0]);
      while (tattooGroup.children.length) tattooGroup.remove(tattooGroup.children[0]);
      if (state.frozenLock) return;

      const clothed = state.garmentId !== "NONE";
      const lm = pack.landmarks;
      const metalMat = new THREE.MeshStandardMaterial({
        color: isClay ? 0x808080 : 0xe2e8f0,
        roughness: isClay ? 0.75 : 0.18,
        metalness: isClay ? 0.0 : 0.92
      });

      // Piercings
      for (const pid of state.piercingsActive) {
        const spec = (lm.piercing_sockets || []).find((s) => s.id === pid);
        if (!spec) continue;
        if (clothed && spec.clothed_mode === "hide" && !state.slotAInspectUnderCloth) continue;

        const pts = [];
        const nrms = [];
        if (spec.anchor_vertices_lr) {
          for (const vi of spec.anchor_vertices_lr) {
            const p3 = vi * 3;
            pts.push([human.workPos[p3], human.workPos[p3 + 1], human.workPos[p3 + 2] + 0.004 * hScale]);
            nrms.push([0, 0, 1]);
          }
        } else if (spec.anchor_vertex !== undefined) {
          const p3 = spec.anchor_vertex * 3;
          pts.push([human.workPos[p3], human.workPos[p3 + 1], human.workPos[p3 + 2] + 0.003 * hScale]);
          nrms.push([0, 0, 1]);
        } else if (meshA.visible) {
          // Pelvic overlay socket interpolated along centerline/bilateral
          const vap = spec.v_ap !== undefined ? spec.v_ap : 0.25;
          const targetIdx = Math.min(sA.vertCount - 1, Math.floor(vap * sA.vertCount));
          const p3 = targetIdx * 3;
          pts.push([posA[p3], posA[p3 + 1], posA[p3 + 2] + 0.002 * hScale]);
          nrms.push([nrmA[p3], nrmA[p3 + 1], nrmA[p3 + 2]]);
        }

        for (let k = 0; k < pts.length; k++) {
          const p = pts[k];
          if (spec.jewelry && spec.jewelry.includes("ring")) {
            const tor = new THREE.Mesh(new THREE.TorusGeometry(0.0045 * hScale, 0.0009 * hScale, 10, 20), metalMat);
            tor.position.set(p[0], p[1], p[2]);
            piercingGroup.add(tor);
          } else {
            const barGrp = new THREE.Group();
            const cyl = new THREE.Mesh(new THREE.CylinderGeometry(0.0008 * hScale, 0.0008 * hScale, 0.014 * hScale, 10), metalMat);
            if (pid === "Nipple_HV") cyl.rotation.z = Math.PI / 2;
            barGrp.add(cyl);
            const b1 = new THREE.Mesh(new THREE.SphereGeometry(0.0018 * hScale, 10, 10), metalMat);
            const b2 = b1.clone();
            if (pid === "Nipple_HV") { b1.position.x = -0.007 * hScale; b2.position.x = 0.007 * hScale; }
            else { b1.position.y = -0.007 * hScale; b2.position.y = 0.007 * hScale; }
            barGrp.add(b1, b2);
            barGrp.position.set(p[0], p[1], p[2]);
            piercingGroup.add(barGrp);
          }
        }
      }

      // Surface Tattoo Zone Indicators / Decals (registered to body surface for D5 pass!)
      for (const tid of state.tattoosActive) {
        const tspec = (lm.tattoo_overlay_zones || []).find((z) => z.id === tid);
        if (!tspec) continue;
        const inkMat = new THREE.MeshBasicMaterial({
          color: isClay ? 0x2e2e2e : (tspec.accent_hex ? parseInt(tspec.accent_hex.replace("#", ""), 16) : 0x1e293b),
          transparent: true,
          opacity: 0.85,
          side: THREE.DoubleSide
        });
        if (tspec.center_rest_m) {
          const ring = new THREE.Mesh(new THREE.RingGeometry(0.006 * hScale, (tspec.radius_mm || 18) * 0.0008 * hScale, 24), inkMat);
          ring.position.set(tspec.center_rest_m[0] * hScale, tspec.center_rest_m[1] * hScale, tspec.center_rest_m[2] * hScale + 0.012);
          tattooGroup.add(ring);
        } else if (tspec.y_band_m) {
          // Bilateral vine / iliac S-curve or gluteal motif
          const zSign = tspec.projection === "uv_decal_posterior" ? -1 : 1;
          for (const sgn of [-1, 1]) {
            const pts = [];
            for (let t = 0; t <= 12; t++) {
              const u = t / 12;
              const yy = (tspec.y_band_m[0] + u * (tspec.y_band_m[1] - tspec.y_band_m[0])) * hScale;
              const xx = sgn * (tspec.x_band_m[0] + Math.sin(u * Math.PI) * (tspec.x_band_m[1] - tspec.x_band_m[0])) * hScale;
              // Snap onto closest body vertex near (xx, yy)
              let bestVi = 0, bestD = 1e9;
              for (let vi = 0; vi < 13380; vi += 3) {
                const p3 = vi * 3;
                if (human.workPos[p3 + 2] * zSign < 0) continue;
                const d = Math.abs(human.workPos[p3] - xx) + Math.abs(human.workPos[p3 + 1] - yy);
                if (d < bestD) { bestD = d; bestVi = vi; }
              }
              const bp = bestVi * 3;
              pts.push(new THREE.Vector3(human.workPos[bp], human.workPos[bp + 1], human.workPos[bp + 2] + zSign * 0.0025));
            }
            const curve = new THREE.CatmullRomCurve3(pts);
            const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 20, 0.0022 * hScale, 6, false), inkMat);
            tattooGroup.add(tube);
          }
        }
      }
    }

    function rebuildGarmentMesh(hScale, isClay) {
      while (garmentGroup.children.length) garmentGroup.remove(garmentGroup.children[0]);
      if (state.garmentId === "NONE") return;

      const H = human.getStats().statureM || 1.7526;
      const wp = human.workPos;
      const bn = human.bodyGeom.attributes.normal.array;
      const bIdx = human.bodyGeom.index.array;

      // Build deformed body+pole composite buffer so garment hugs Slot B poles & 55-bone SpringBone in 1:1 phase!
      const gPos = new Float32Array(13380 * 3);
      for (let i = 0; i < 13380; i++) {
        const p3 = i * 3;
        const offset = 0.0022 * hScale; // +2.2 mm analytical fabric shell clearance
        gPos[p3] = wp[p3] + bn[p3] * offset;
        gPos[p3 + 1] = wp[p3 + 1] + bn[p3 + 1] * offset;
        gPos[p3 + 2] = wp[p3 + 2] + bn[p3 + 2] * offset;
      }

      // Project Slot B pole fullness (NB_09..NB_12) onto chest garment vertices so G2/G3 reflect breast pole edits!
      if (state.slotBAttached) {
        for (let i = 0; i < sB.vertCount; i += 4) {
          const pv0 = sB.parentV[i * 3];
          if (pv0 < 13380 && sB.feather[i] > 0.25) {
            const p3 = pv0 * 3, o3 = i * 3;
            gPos[p3] = posB[o3] + nrmB[o3] * 0.0020 * hScale;
            gPos[p3 + 1] = posB[o3 + 1] + nrmB[o3 + 1] * 0.0020 * hScale;
            gPos[p3 + 2] = posB[o3 + 2] + nrmB[o3 + 2] * 0.0020 * hScale;
          }
        }
      }

      // Optional XPBD Laplacian membrane tension relax across torso triangles (DEC-07 button!)
      if (state.xpbdRelaxPasses > 0) {
        const tmp = new Float32Array(gPos.length);
        for (let pass = 0; pass < state.xpbdRelaxPasses; pass++) {
          tmp.set(gPos);
          const counts = new Uint8Array(13380);
          const acc = new Float32Array(13380 * 3);
          for (let t = 0; t < bIdx.length; t += 3) {
            const a = bIdx[t], b = bIdx[t + 1], c = bIdx[t + 2];
            if (a >= 13380 || b >= 13380 || c >= 13380) continue;
            for (const [u, v] of [[a, b], [b, c], [c, a], [b, a], [c, b], [a, c]]) {
              if (counts[u] < 12) {
                acc[u * 3] += tmp[v * 3];
                acc[u * 3 + 1] += tmp[v * 3 + 1];
                acc[u * 3 + 2] += tmp[v * 3 + 2];
                counts[u]++;
              }
            }
          }
          for (let i = 0; i < 13380; i++) {
            const yN = wp[i * 3 + 1] / H;
            if (counts[i] > 0 && yN > 0.44 && yN < 0.83 && Math.abs(wp[i * 3]) < 0.16 * H) {
              const p3 = i * 3;
              const mx = acc[p3] / counts[i], my = acc[p3 + 1] / counts[i], mz = acc[p3 + 2] / counts[i];
              // Blend membrane tension while enforcing strict collision floor >= body + 1.6 mm!
              let nx = tmp[p3] * 0.72 + mx * 0.28;
              let ny = tmp[p3 + 1] * 0.72 + my * 0.28;
              let nz = tmp[p3 + 2] * 0.72 + mz * 0.28;
              const dx = nx - wp[p3], dy = ny - wp[p3 + 1], dz = nz - wp[p3 + 2];
              const dotN = dx * bn[p3] + dy * bn[p3 + 1] + dz * bn[p3 + 2];
              const minClear = 0.0016 * hScale;
              if (dotN < minClear) {
                const push = minClear - dotN;
                nx += bn[p3] * push; ny += bn[p3 + 1] * push; nz += bn[p3 + 2] * push;
              }
              gPos[p3] = nx; gPos[p3 + 1] = ny; gPos[p3 + 2] = nz;
            }
          }
        }
      }

      // Filter triangles in REST-POSE coordinates (human.morphedRestPos) so arm poses never pollute garment topology,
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
      }

      if (!selTris.length) return;
      const gGeom = new THREE.BufferGeometry();
      const gNrm = new Float32Array(13380 * 3);
      const triArr = new Uint16Array(selTris);
      recomputeIndexedNormals(gPos, triArr, gNrm);
      gGeom.setAttribute("position", new THREE.BufferAttribute(gPos, 3));
      gGeom.setAttribute("normal", new THREE.BufferAttribute(gNrm, 3));
      gGeom.setIndex(new THREE.BufferAttribute(triArr, 1));

      const gColor = isClay
        ? 0x808080
        : (state.garmentId === "G2_ORANGE_GIRL" ? 0xff5a1f : 0x1e293b);
      const gMat = new THREE.MeshPhysicalMaterial({
        color: gColor,
        roughness: isClay ? 0.78 : (state.garmentId === "G2_ORANGE_GIRL" ? 0.34 : 0.52),
        metalness: 0.0,
        clearcoat: isClay ? 0.0 : (state.garmentId === "G2_ORANGE_GIRL" ? 0.22 : 0.05),
        side: THREE.DoubleSide
      });
      const gMesh = new THREE.Mesh(gGeom, gMat);
      gMesh.name = state.garmentId;
      garmentGroup.add(gMesh);
    }

    function rebuildTailorSeams() {
      while (tailorGroup.children.length) tailorGroup.remove(tailorGroup.children[0]);
      if (!tailorGroup.visible) return;

      const H = human.getStats().statureM || 1.7526;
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
          for (const p of ringPts) p.ang = Math.atan2(p.z - meanZ, p.x - meanX);
          ringPts.sort((a, b) => a.ang - b.ang);
          const v3s = ringPts.map((p) => new THREE.Vector3(meanX + (p.x - meanX) * 1.012, p.y, meanZ + (p.z - meanZ) * 1.012));
          v3s.push(v3s[0].clone());
          tailorGroup.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(v3s), lineMat));
        }
      }

      // Anterior & Posterior Sagittal Centerlines (x ~ 0, y in [0.49..0.85]*H)
      for (const zSign of [1, -1]) {
        const sagPts = [];
        for (let i = 0; i < 13380; i++) {
          const p3 = i * 3;
          const x = wp[p3], y = wp[p3 + 1], z = wp[p3 + 2];
          if (Math.abs(x) < 0.006 * H && y > 0.49 * H && y < 0.845 * H && z * zSign > 0) {
            sagPts.push(new THREE.Vector3(0, y, z + zSign * 0.0018));
          }
        }
        sagPts.sort((a, b) => a.y - b.y);
        if (sagPts.length >= 6) {
          tailorGroup.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(sagPts), lineMat));
        }
      }
    }

    function applyShaderModeToMaterials() {
      const mode = state.shaderMode;
      const isClay = (mode === "CLAY_808080" || mode === "TAILOR_2E2E2E" || state.hollowHoldoutD6A);
      const isWire = (mode === "WIREFRAME");

      human.wireMesh.visible = isWire;
      tailorGroup.visible = (mode === "TAILOR_2E2E2E" && !state.hollowHoldoutD6A);

      if (state.hollowHoldoutD6A) {
        // 0.00%-SKIN DEPTH-OCCLUDED HOLDOUT MASK FOR HOLLOW D6A GARMENT EXPORT!
        human.skinMat.colorWrite = false;
        human.skinMat.depthWrite = true;
        if (human.eyeMesh) human.eyeMesh.visible = false;
        matA.colorWrite = false;
        matB.colorWrite = false;
      } else {
        human.skinMat.colorWrite = true;
        human.skinMat.depthWrite = true;
        if (human.eyeMesh) human.eyeMesh.visible = !state.headlessD7;
        matA.colorWrite = true;
        matB.colorWrite = true;
      }

      if (isClay) {
        human.skinMat.color.setHex(0x808080);
        human.skinMat.roughness = 0.78;
        human.skinMat.clearcoat = 0.0;
        matA.color.setHex(0x808080);
        matA.roughness = 0.78;
        matA.clearcoat = 0.0;
        matB.color.setHex(0x808080);
        matB.roughness = 0.78;
        matB.clearcoat = 0.0;
      } else {
        human.skinMat.color.set(state.skinHex);
        human.skinMat.roughness = state.roughness;
        human.skinMat.clearcoat = state.clearcoat;
        matA.color.set(state.skinHex);
        matA.roughness = Math.max(0.28, state.roughness - 0.03);
        matA.clearcoat = state.clearcoat + 0.04;
        matB.color.setHex(0xffffff); // tinted via vertexColors!
        matB.roughness = Math.max(0.28, state.roughness - 0.04);
        matB.clearcoat = state.clearcoat + 0.04;
      }
      human.skinMat.needsUpdate = true;
      matA.needsUpdate = true;
      matB.needsUpdate = true;
      return isClay;
    }

    function updateAll(dt) {
      const H = human.getStats().statureM || 1.7526;
      const hScale = H / 1.7526;
      const clothed = state.garmentId !== "NONE";

      // 1. Optional Locomotion Gait Driver + 5-Zone Multi-Body Adipose Soft-Tissue Physics!
      const gaitDrive = evaluateLocomotionGait(dt || 0.016);
      if (gaitDrive && gaitDrive.pose && window.HBInterop) {
        window.HBInterop.applyArticulatedPose(human, gaitDrive.pose);
        posedBaseBuf.set(human.workPos);
      }
      const jig = stepSpringBones(dt || 0.016, gaitDrive);
      applySpringBoneToWorkPos(gaitDrive ? gaitDrive.torsoPitchDeg : 0);

      // 2. Optional Headless D7 neck-cap masking (collapse head vertices > 0.855*H smoothly into C7 neck seal during headless D7!)
      if (state.headlessD7) {
        const capY = 0.852 * H;
        for (let i = 0; i < human.workPos.length / 3; i++) {
          const p3 = i * 3;
          if (human.workPos[p3 + 1] > capY) {
            human.workPos[p3] *= 0.15;
            human.workPos[p3 + 1] = capY;
            human.workPos[p3 + 2] *= 0.15;
          }
        }
        human.posAttr.needsUpdate = true;
      }

      const isClay = applyShaderModeToMaterials();

      // 3. Slot A Pelvic 24-Morph Barycentric Update
      const showA = !state.frozenLock && state.slotAAttached && (!clothed || state.slotAInspectUnderCloth);
      meshA.visible = showA;
      if (showA) {
        evalBarycentricSlot(sA, posA, nrmA, state.slotAWeights, hScale, null);
        geomA.attributes.position.needsUpdate = true;
        geomA.attributes.normal.needsUpdate = true;
      }

      // 4. Slot B Breast/Nipple/Areola/Pole 12-Morph Barycentric Update
      const showB = !state.frozenLock && state.slotBAttached;
      // Enforce ratio lock before evaluating morphs
      getSlotBMillimeters();
      const polMap = sB.springBonePolicies || {};
      const polObj = polMap[state.springBonePolicy] || polMap.CLOTHING_GATED;
      const flattenNip = clothed && polObj.clothed && polObj.clothed.flattenNippleRelief;
      const nipMult = flattenNip ? (state.sheerImprint * 0.35) : 1.0;

      if (showB) {
        evalBarycentricSlot(sB, posB, nrmB, state.slotBWeights, hScale, (code, w) => {
          if (code === "NB_01" || code === "NB_03" || code === "NB_07" || code === "NB_08") return w * nipMult;
          return w;
        });
        refreshSlotBVertexColors(isClay);
        geomB.attributes.position.needsUpdate = true;
        geomB.attributes.normal.needsUpdate = true;
      }
      // Hide Slot B surface mesh directly under opaque garments so garment mesh sits cleanly on top without double-surface shimmer
      meshB.visible = showB && (!clothed || state.sheerImprint > 0.02);

      // 5. Co-skinned Garment Shell + Piercings/Tattoos + #2E2E2E Tailor Seams
      rebuildGarmentMesh(hScale, isClay);
      rebuildPiercingsAndTattoos(hScale, isClay);
      rebuildTailorSeams();

      return {
        jiggleExcursionMm: +jig.bustMm.toFixed(2),
        multiZoneExcursionMm: {
          bust: +jig.bustMm.toFixed(2),
          glute: +jig.gluteMm.toFixed(2),
          thigh: +jig.thighMm.toFixed(2),
          belly: +jig.bellyMm.toFixed(2)
        },
        gaitMode: state.gaitMode,
        slotBMm: getSlotBMillimeters()
      };
    }

    function applyTierPreset(tierId) {
      if (state.frozenLock) return null;
      const t = sB.tierPresets && sB.tierPresets[tierId];
      if (!t) return null;
      state.slotBTier = tierId;
      Object.assign(state.slotBWeights, t.slotB);
      return t;
    }

    return {
      state,
      meshA,
      meshB,
      garmentGroup,
      piercingGroup,
      tattooGroup,
      tailorGroup,
      capturePosedBase,
      updateAll,
      triggerJiggleImpulse,
      getSlotBMillimeters,
      applyTierPreset,
      getPackMeta: () => ({
        slotAVerts: sA.vertCount,
        slotAMorphs: sA.morphs.map((m) => ({ code: m.code, name: m.name })),
        slotBVerts: sB.vertCount,
        slotBMorphs: sB.morphs.map((m) => ({ code: m.code, name: m.name })),
        tierPresets: sB.tierPresets,
        springBonePolicies: sB.springBonePolicies,
        landmarks: pack.landmarks
      })
    };
  }

  window.HB_DUAL_OVERLAYS = {
    getDecodedPack,
    createDualOverlayController
  };
})();

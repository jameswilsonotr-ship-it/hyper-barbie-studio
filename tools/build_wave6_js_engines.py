#!/usr/bin/env python3
"""
Wave 6A/6B/6C Core JS Engines Builder:
1. site/assets/hb_modular_overlays_and_jiggle.js
   - Dual Barycentric Overlays: Slot A Pelvic (2,237v, 24 morphs + 13 3D AWG piercings + 5 tattoo decals)
     and Slot B Breast/Nipple/Areola/Poles (5,714v, 12 morphs NB_01..NB_12 + ratio lock + skin-harmonized pigment ring).
   - 3-Mode 55-Bone J_Sec_L/R_Bust1 SpringBone Solver (CLOTHING_GATED default, INSPECT_ONLY, ALWAYS_ON)
     with 1:1 co-skinned DEC-07 G2 (Orange-Girl Cutout) & G3 (Bandeau + Boyshorts) garment shells + XPBD relax.
   - Procedural 3D #2E2E2E Tailor-Tape Registration Seams for native D4 Tailor passes.
2. site/assets/adapters/hb_adapters_all.js & site/assets/hb_universal_dock.js
   - hb-universal-character-envelope/v1 + 8 non-destructive adapters (mpfb2, anny, poseforge, openpose, vrm, xpbd, cinema, d1d8_bridge)
   - Universal Transfer Bar (Copy/Paste JSON Clipboard, File Save/Load, 1-Click Jump to Hosted App via localStorage/BroadcastChannel, #hb1= URL hash).
3. site/assets/hb_d1d8_plate_exporter.js
   - Deterministic Slot D0 -> D1..D8 WebGL Plate & Jigsaw Exporter (0/45/90/180 #808080 Plain & #2E2E2E Tailor D4,
     5-layer interlocking jigsaw crops, 0.00%-skin depth-holdout D6A hollow garments, headless D7, Q15 height lineup,
     COCO-18 OpenPose PNGs, and DEC-06 isolated interop-bridge-envelope/v1 JSON).
"""
import sys
sys.dont_write_bytecode = True

from pathlib import Path

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"
ASSETS = SITE / "assets"
ADAPTERS = ASSETS / "adapters"
ADAPTERS.mkdir(parents=True, exist_ok=True)


# ==============================================================================
# 1. site/assets/hb_modular_overlays_and_jiggle.js
# ==============================================================================
overlays_js = r"""/**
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
"""
(ASSETS / "hb_modular_overlays_and_jiggle.js").write_text(overlays_js, encoding="utf-8")
print(f"Wrote site/assets/hb_modular_overlays_and_jiggle.js: {len(overlays_js):,} B")


# ==============================================================================
# 2. site/assets/adapters/hb_adapters_all.js & site/assets/hb_universal_dock.js
# ==============================================================================
adapters_js = r"""/**
 * Hyper Barbies Wave 6B — Universal Character Envelope v1 & 8 Non-Destructive System Adapters
 * Bridges Unified Studio <-> MPFB2, Anny (Naver), PoseForge, OpenPose COCO-18, three-vrm (55-Bone VRM),
 * THREE-XPBD Cloth, Hyperframes/CCapture/Veo 3.1, and Rockstar/Homegrown D1-D8 (interop-bridge-envelope/v1).
 * Keeps all 8 upstream GitHub forks on jameswilsonotr-ship-it 100% untouched on main!
 */
(function () {
  const BUS_KEY = "hb:universal:handoff:v1";
  const CLONES_KEY = "hb:registry:user_clones:v1";
  const SNAPSHOTS_KEY = "hb:registry:snapshots:v1";
  const CHANNEL_NAME = "hb_universal_bus_v1";

  const HOSTED_APPS = [
    { id: "studio", label: "Unified N=50+ Studio (/studio/)", url: "/studio/index.html" },
    { id: "sisters", label: "Sisters Roster Directory (/sisters/)", url: "/sisters/index.html" },
    { id: "mpfb2", label: "MPFB2 Phenotype Lab (/mpfb2/)", url: "/mpfb2/app.html" },
    { id: "anny", label: "Anny Parametric Lab (/anny/)", url: "/anny/app.html" },
    { id: "poseforge", label: "Pose & Dual-Rig Lab (/wave-3/)", url: "/wave-3/v2.html" },
    { id: "xpbd", label: "THREE-XPBD Cloth Lab (/three-xpbd/)", url: "/three-xpbd/app.html" },
    { id: "hyperframes", label: "Hyperframes Cinema Lab (/hyperframes/)", url: "/hyperframes/v2.html" },
    { id: "ccapture", label: "CCapture Turntable Lab (/ccapture/)", url: "/ccapture/v2.html" },
    { id: "wave5", label: "Classic Wave-5 Workbench (/wave-5/)", url: "/wave-5/index.html" }
  ];

  function namespacedBodyMorphs(weights36) {
    const out = {};
    for (const [k, v] of Object.entries(weights36 || {})) {
      if (/^M\d+$/.test(k)) out["HB_" + k] = +Number(v).toFixed(4);
      else if (/^HB_M\d+$/.test(k)) out[k] = +Number(v).toFixed(4);
    }
    return out;
  }

  function unnamespaceBodyMorphs(nsWeights) {
    const out = {};
    for (const [k, v] of Object.entries(nsWeights || {})) {
      if (k.startsWith("HB_M")) out[k.slice(3)] = +Number(v).toFixed(4);
      else if (/^M\d+$/.test(k)) out[k] = +Number(v).toFixed(4);
    }
    return out;
  }

  function buildUniversalEnvelope(ctx) {
    const prof = ctx.profile || {};
    const body36 = namespacedBodyMorphs(ctx.bodyWeights || {});
    return {
      schema: "hb-universal-character-envelope/v1",
      exported_at: new Date().toISOString(),
      source_app: ctx.sourceApp || window.location.pathname,
      dec06_non_merge_isolated: true,
      character: {
        profile_id: prof.profile_id || prof.profileId || "CUSTOM-SISTER",
        slug: prof.slug || "custom-sister",
        display_name: prof.display_name || prof.name || "Custom Sister",
        cohort_group: prof.cohort_group || "CUSTOM",
        frozen_baseline_lock: Boolean(prof.frozen_baseline_lock || prof.frozenLock),
        cloned_from: prof.cloned_from_profile_id || prof.clonedFrom || null,
        version_tag: ctx.versionTag || "v1.0.0-wave6",
        stature_m: +(ctx.statureM || prof.stature_m || prof.heightM || 1.7526).toFixed(4),
        skin_hex: ctx.skinHex || prof.skin_hex || prof.hex || "#E8C8B6",
        finish: prof.finish || "satin",
        roughness: prof.roughness !== undefined ? prof.roughness : 0.42,
        clearcoat: prof.clearcoat !== undefined ? prof.clearcoat : 0.22
      },
      body_morphs_36: body36,
      millimeter_anthropometry: ctx.liveMm || {},
      overlay_slot_a_pelvic_24: {
        attached: Boolean(ctx.slotAAttached),
        inspect_under_cloth: Boolean(ctx.slotAInspectUnderCloth),
        weights: Object.assign({}, ctx.slotAWeights || {}),
        piercings_active: (ctx.piercingsActive || []).slice(),
        tattoos_active: (ctx.tattoosActive || []).slice()
      },
      overlay_slot_b_breast_12: {
        attached: Boolean(ctx.slotBAttached),
        tier_preset: ctx.slotBTier || "I20_CANONICAL_664CC",
        nipple_areola_ratio_locked: ctx.slotBRatioLocked !== false,
        nipple_areola_ratio: +(ctx.slotBRatio || 0.28).toFixed(3),
        pigment_shift: +(ctx.slotBPigmentShift !== undefined ? ctx.slotBPigmentShift : 0.50).toFixed(3),
        weights: Object.assign({}, ctx.slotBWeights || {}),
        millimeters: ctx.slotBMm || {},
        springbone_policy: ctx.springBonePolicy || "CLOTHING_GATED"
      },
      rig_and_pose: {
        rig_variant: ctx.rigVariant || "55bone_vrm",
        pose_preset_id: (ctx.pose && ctx.pose.id) || "A_POSE_REST",
        articulated_angles_deg: Object.assign({}, ctx.pose || {}),
        coco18_keypoints_3d_m: ctx.keypoints3d || []
      },
      garment_and_shader: {
        garment_id: ctx.garmentId || "NONE",
        sheer_imprint: +(ctx.sheerImprint || 0).toFixed(3),
        xpbd_relax_passes: ctx.xpbdRelaxPasses || 0,
        shader_mode: ctx.shaderMode || "HYDRATED_SKIN"
      }
    };
  }

  // --- 8 Non-Destructive Format Adapters ---
  const ADAPTERS = {
    UNIVERSAL_V1: {
      id: "UNIVERSAL_V1",
      label: "Hyper Barbies Universal Envelope v1 (.hb.json)",
      ext: ".hb.json",
      exportFn: (env) => env,
      importFn: (obj) => obj
    },
    MPFB2: {
      id: "MPFB2",
      label: "MPFB2 / MakeHuman Phenotype Target (.mpfb2.json)",
      ext: ".mpfb2.json",
      exportFn: (env) => ({
        format: "mpfb2-phenotype-adapter/v1",
        upstream_repo: "jameswilsonotr-ship-it/mpfb2 (untouched fork)",
        character_name: env.character.display_name,
        stature_cm: +(env.character.stature_m * 100).toFixed(2),
        skin_hex: env.character.skin_hex,
        macrodetails: {
          age: 0.28,
          gender_female: 1.0,
          muscle: env.body_morphs_36.HB_M14 || 0.62,
          weight: env.body_morphs_36.HB_M09 || 0.65,
          proportions: env.body_morphs_36.HB_M01 || 0.85
        },
        hm08_36morph_targets: env.body_morphs_36,
        overlay_slot_a: env.overlay_slot_a_pelvic_24,
        overlay_slot_b: env.overlay_slot_b_breast_12
      }),
      importFn: (obj) => ({
        schema: "hb-universal-character-envelope/v1",
        character: {
          display_name: obj.character_name || "MPFB2 Imported Sister",
          stature_m: obj.stature_cm ? obj.stature_cm / 100 : 1.7526,
          skin_hex: obj.skin_hex || "#E8C8B6"
        },
        body_morphs_36: obj.hm08_36morph_targets || {
          HB_M01: (obj.macrodetails && obj.macrodetails.proportions) || 0.8,
          HB_M09: (obj.macrodetails && obj.macrodetails.weight) || 0.7,
          HB_M14: (obj.macrodetails && obj.macrodetails.muscle) || 0.64
        },
        overlay_slot_a_pelvic_24: obj.overlay_slot_a || {},
        overlay_slot_b_breast_12: obj.overlay_slot_b || {}
      })
    },
    ANNY: {
      id: "ANNY",
      label: "Naver Anny Anthropometric Phenotype (.anny.json)",
      ext: ".anny.json",
      exportFn: (env) => {
        const mm = env.millimeter_anthropometry || {};
        return {
          format: "naver-anny-adapter/v1",
          license: "Apache-2.0",
          upstream_repo: "jameswilsonotr-ship-it/anny (untouched fork)",
          stature_m: env.character.stature_m,
          anthropometry_mm: mm,
          fitted_phenotype: {
            gender: 1.0,
            height_norm: +Math.max(0, Math.min(1, (env.character.stature_m - 1.50) / 0.40)).toFixed(3),
            bust_norm: env.body_morphs_36.HB_M09 || 0.7,
            waist_taper_norm: env.body_morphs_36.HB_M15 || 0.72,
            hip_glute_norm: env.body_morphs_36.HB_M18 || 0.85
          },
          hb_envelope_backref: env
        };
      },
      importFn: (obj) => {
        if (obj.hb_envelope_backref) return obj.hb_envelope_backref;
        const ph = obj.fitted_phenotype || obj;
        return {
          schema: "hb-universal-character-envelope/v1",
          character: {
            display_name: "Anny Fitted Sister",
            stature_m: obj.stature_m || (1.50 + (ph.height_norm || 0.63) * 0.40)
          },
          body_morphs_36: {
            HB_M09: ph.bust_norm !== undefined ? ph.bust_norm : 0.70,
            HB_M15: ph.waist_taper_norm !== undefined ? ph.waist_taper_norm : 0.72,
            HB_M18: ph.hip_glute_norm !== undefined ? ph.hip_glute_norm : 0.85
          }
        };
      }
    },
    POSEFORGE: {
      id: "POSEFORGE",
      label: "PoseForge / CharacterCreator Skeleton (.poseforge.json)",
      ext: ".poseforge.json",
      exportFn: (env) => ({
        format: "poseforge-skeleton-adapter/v1",
        upstream_repo: "jameswilsonotr-ship-it/CharacterCreator (untouched fork)",
        rig_variant: env.rig_and_pose.rig_variant,
        stature_m: env.character.stature_m,
        pose_preset_id: env.rig_and_pose.pose_preset_id,
        articulated_angles_deg: env.rig_and_pose.articulated_angles_deg,
        coco18_keypoints_3d_m: env.rig_and_pose.coco18_keypoints_3d_m
      }),
      importFn: (obj) => ({
        schema: "hb-universal-character-envelope/v1",
        rig_and_pose: {
          rig_variant: obj.rig_variant || "55bone_vrm",
          pose_preset_id: obj.pose_preset_id || "CUSTOM",
          articulated_angles_deg: obj.articulated_angles_deg || obj.joints || {}
        }
      })
    },
    OPENPOSE: {
      id: "OPENPOSE",
      label: "OpenPose ControlNet COCO-18 2D+3D (.openpose.json)",
      ext: ".openpose.json",
      exportFn: (env) => {
        const kps3d = env.rig_and_pose.coco18_keypoints_3d_m || [];
        const flat2d = [];
        for (const p of kps3d) {
          if (!p) { flat2d.push(0, 0, 0); continue; }
          const px = Math.round(512 + p[0] * 440);
          const py = Math.round(940 - p[1] * 460);
          flat2d.push(px, py, 1.0);
        }
        return {
          version: 1.3,
          canvas_width: 1024,
          canvas_height: 1024,
          people: [{ person_id: [-1], pose_keypoints_2d: flat2d, pose_keypoints_3d_meters: kps3d }],
          hb_pose_angles_deg: env.rig_and_pose.articulated_angles_deg
        };
      },
      importFn: (obj) => {
        if (obj.hb_pose_angles_deg) {
          return { schema: "hb-universal-character-envelope/v1", rig_and_pose: { articulated_angles_deg: obj.hb_pose_angles_deg } };
        }
        // Analytic 2D keypoint limb angle recovery when importing external ControlNet OpenPose JSON!
        const p0 = (obj.people && obj.people[0] && obj.people[0].pose_keypoints_2d) || [];
        const pose = { id: "OPENPOSE_IK_IMPORT", armL: 0, armR: 0, elbowL: 0, elbowR: 0, twist: 0, headYaw: 0, hipStride: 0, hipSpread: 0, kneeL: 0, kneeR: 0, heel: 0 };
        if (p0.length >= 42) {
          const lSh = [p0[15], p0[16]], lEl = [p0[18], p0[19]];
          const rSh = [p0[6], p0[7]], rEl = [p0[9], p0[10]];
          if (p0[17] > 0.2 && p0[20] > 0.2) {
            const angL = Math.atan2(-(lEl[1] - lSh[1]), Math.abs(lEl[0] - lSh[0])) * 180 / Math.PI;
            pose.armL = Math.max(-45, Math.min(85, Math.round(angL + 25)));
          }
          if (p0[8] > 0.2 && p0[11] > 0.2) {
            const angR = Math.atan2(-(rEl[1] - rSh[1]), Math.abs(rEl[0] - rSh[0])) * 180 / Math.PI;
            pose.armR = Math.max(-45, Math.min(85, Math.round(angR + 25)));
          }
        }
        return { schema: "hb-universal-character-envelope/v1", rig_and_pose: { articulated_angles_deg: pose } };
      }
    },
    VRM_55BONE: {
      id: "VRM_55BONE",
      label: "three-vrm 1.0 SpringBone Descriptor (.vrm-meta.json)",
      ext: ".vrm-meta.json",
      exportFn: (env) => ({
        format: "vrmc-springbone-descriptor/v1.0",
        upstream_repo: "jameswilsonotr-ship-it/three-vrm (untouched fork)",
        glb_asset: "/assets/mpfb2_hm08_36morph_55bone_vrm.glb",
        overlay_slot_b_glb: "/assets/hm08_breast_nipple_areola_overlay.glb",
        springbone_policy: env.overlay_slot_b_breast_12.springbone_policy,
        secondary_bust_joints: ["J_Sec_L_Bust1", "J_Sec_R_Bust1"],
        character: env.character,
        body_morphs_36: env.body_morphs_36,
        slot_b_morphs_12: env.overlay_slot_b_breast_12.weights
      }),
      importFn: (obj) => ({
        schema: "hb-universal-character-envelope/v1",
        character: obj.character || {},
        body_morphs_36: obj.body_morphs_36 || {},
        overlay_slot_b_breast_12: {
          attached: true,
          springbone_policy: obj.springbone_policy || "CLOTHING_GATED",
          weights: obj.slot_b_morphs_12 || {}
        }
      })
    },
    XPBD_CLOTH: {
      id: "XPBD_CLOTH",
      label: "THREE-XPBD Garment Collider & Drape (.xpbd.json)",
      ext: ".xpbd.json",
      exportFn: (env) => ({
        format: "three-xpbd-drape-envelope/v1",
        garment_id: env.garment_and_shader.garment_id,
        xpbd_relax_passes: env.garment_and_shader.xpbd_relax_passes || 4,
        sheer_imprint: env.garment_and_shader.sheer_imprint,
        co_skinned_springbone_policy: env.overlay_slot_b_breast_12.springbone_policy,
        hb_envelope: env
      }),
      importFn: (obj) => obj.hb_envelope || obj
    },
    CINEMA_VEO: {
      id: "CINEMA_VEO",
      label: "Hyperframes / CCapture / Veo 3.1 Shot (.cinema.json)",
      ext: ".cinema.json",
      exportFn: (env) => ({
        format: "hyperframes-veo31-shot-spec/v1",
        upstream_repo: "jameswilsonotr-ship-it/hyperframes (untouched fork)",
        subject: env.character,
        turnaround_yaws_deg: [0, 45, 90, 180],
        focal_length_mm: 85,
        springbone_policy: env.overlay_slot_b_breast_12.springbone_policy,
        pose: env.rig_and_pose,
        garment: env.garment_and_shader
      }),
      importFn: (obj) => ({
        schema: "hb-universal-character-envelope/v1",
        character: obj.subject || {},
        rig_and_pose: obj.pose || {},
        garment_and_shader: obj.garment || {}
      })
    },
    D1D8_BRIDGE: {
      id: "D1D8_BRIDGE",
      label: "D1-D8 Slot D0 Interop Envelope (interop-bridge-envelope/v1)",
      ext: ".d1d8-envelope.json",
      exportFn: (env) => ({
        schema: "interop-bridge-envelope/v1",
        dec06_non_merge_compliance: "STRICT_SEPARATION_PRESERVED (Homegrown IND-*/AGENTIFY-* != Rockstar GAID-*)",
        slot_d0_source: "hyper-barbies-3d-studio-wave6",
        character_identity: env.character,
        namespaced_3d_morphs: env.body_morphs_36,
        slot_a_pelvic_24: env.overlay_slot_a_pelvic_24,
        slot_b_breast_12: env.overlay_slot_b_breast_12,
        millimeter_truth: env.millimeter_anthropometry,
        d1_d8_slot_mapping: {
          D0_3D_Mesh_Truth: "mpfb2_hm08_36morph_55bone_vrm.glb + dual barycentric overlays",
          D4_Clay_And_Tailor: "0/45/90/180 deg #808080 Plain + #2E2E2E Tailor + 5-Layer Interlocking Jigsaw",
          D5_Tattoo_Piercing: env.overlay_slot_a_pelvic_24.tattoos_active,
          D6A_Hollow_Garment: "0.00%-skin WebGL depth-holdout #808080 garment (" + env.garment_and_shader.garment_id + ")",
          D7_Headless_Rig: "0.00%-skin headless posed #808080 rig (static INSPECT_ONLY SpringBone lock)",
          D8_Hydration_Targets: ["google-antigravity-agy-1.5.27", "gemini-spark-image-gen"]
        },
        pose_and_coco18: env.rig_and_pose
      }),
      importFn: (obj) => ({
        schema: "hb-universal-character-envelope/v1",
        character: obj.character_identity || {},
        body_morphs_36: obj.namespaced_3d_morphs || {},
        overlay_slot_a_pelvic_24: obj.slot_a_pelvic_24 || {},
        overlay_slot_b_breast_12: obj.slot_b_breast_12 || {},
        rig_and_pose: obj.pose_and_coco18 || {}
      })
    },
    BAY46_V3: {
      id: "BAY46_V3",
      label: "Original Bay 46 Breast CAD Spec (bay46.morphometry.cad.v3.json)",
      ext: ".bay46.json",
      exportFn: (env) => {
        const sb = env.overlay_slot_b_breast_12 || {};
        const w = sb.weights || {};
        const mm = env.millimeter_anthropometry || {};
        const sbMm = sb.millimeters || {};
        const areDia = sbMm.areolaDiaMm || +(24.0 + (w.NB_05 || 0.41) * 34.0).toFixed(1);
        const nipDia = sbMm.nippleDiaMm || +(7.0 + (w.NB_02 || 0.39) * 9.0).toFixed(1);
        const nipProj = sbMm.nippleProjMm || +(1.5 + (w.NB_01 || 0.36) * 11.0).toFixed(1);
        return {
          schema_version: "bay46.morphometry.cad.v3",
          preset_id: (env.character && env.character.slug) || "custom-sister",
          units: "mm",
          asymmetry_mode: (w.NB_04 || 0) > 0.05 ? "independent_LR" : "symmetric",
          terminology_mode: "clinical_mm",
          base_frame: {
            profile: (env.character && env.character.slug) || "01-bunny",
            display_name: env.character && env.character.display_name,
            stature_m: env.character && env.character.stature_m,
            skin_hex: env.character && env.character.skin_hex,
            posture: "upright"
          },
          thorax: {
            chest_circumference_mm: mm.bust_circumference_mm || 1000.0,
            underbust_rib_mm: mm.underbust_rib_circumference_mm || 740.0,
            medial_gap_min: +(((sbMm.cleavageImdMm || 18.0) / 10.0)).toFixed(2)
          },
          attachment_footprint: {
            medial_cleavage_tightness: +(w.NB_12 !== undefined ? w.NB_12 : 0.46).toFixed(3),
            lateral_axillary_tail_blend: +(w.NB_11 !== undefined ? w.NB_11 : 0.46).toFixed(3)
          },
          conus_shape: {
            tier_preset: sb.tier_preset || "I20_CANONICAL_664CC",
            projection_max: +(((sbMm.tierProjectionMm || 62.0) / 10.0)).toFixed(2),
            upper_pole_beta: +(w.NB_09 !== undefined ? w.NB_09 : 0.54).toFixed(3),
            lower_pole_convexity: +(w.NB_10 !== undefined ? w.NB_10 : 0.38).toFixed(3)
          },
          nac: {
            areola_diameter: areDia,
            nipple_diameter: nipDia,
            nipple_projection: nipProj,
            nipple_to_areola_ratio: +(nipDia / Math.max(1, areDia)).toFixed(3),
            secondary_mound_puff_mm: sbMm.areolaPuffMm !== undefined ? sbMm.areolaPuffMm : 2.0
          },
          bilateral_asymmetry_delta: {
            enabled: (w.NB_04 || 0) > 0.05,
            splay_weight: +(w.NB_04 || 0.16).toFixed(3)
          },
          derived_telemetry: {
            estimated_volume_cc: sbMm.tierVolumeCc || 664,
            springbone_policy: sb.springbone_policy || "CLOTHING_GATED"
          },
          hb_envelope_backref: env
        };
      },
      importFn: (obj) => {
        if (obj.hb_envelope_backref) return obj.hb_envelope_backref;
        const nac = obj.nac || {};
        const con = obj.conus_shape || {};
        const att = obj.attachment_footprint || {};
        const areDia = nac.areola_diameter || 38.0;
        const nipDia = nac.nipple_diameter || 10.8;
        const nipProj = nac.nipple_projection || 10.5;
        return {
          schema: "hb-universal-character-envelope/v1",
          character: {
            slug: obj.preset_id || (obj.base_frame && obj.base_frame.profile) || "01-bunny",
            display_name: (obj.base_frame && obj.base_frame.display_name) || obj.preset_id || "Bay 46 Imported Preset",
            stature_m: (obj.base_frame && obj.base_frame.stature_m) || 1.7526,
            skin_hex: (obj.base_frame && obj.base_frame.skin_hex) || "#F6E2D8"
          },
          overlay_slot_b_breast_12: {
            attached: true,
            tier_preset: con.tier_preset || "I20_CANONICAL_664CC",
            nipple_areola_ratio_locked: true,
            nipple_areola_ratio: +(nipDia / Math.max(1, areDia)).toFixed(3),
            springbone_policy: (obj.derived_telemetry && obj.derived_telemetry.springbone_policy) || "CLOTHING_GATED",
            weights: {
              NB_01: +Math.max(0, Math.min(1, (nipProj - 1.5) / 11.0)).toFixed(3),
              NB_02: +Math.max(0, Math.min(1, (nipDia - 7.0) / 9.0)).toFixed(3),
              NB_03: 0.58,
              NB_04: (obj.bilateral_asymmetry_delta && obj.bilateral_asymmetry_delta.splay_weight) || 0.16,
              NB_05: +Math.max(0, Math.min(1, (areDia - 24.0) / 34.0)).toFixed(3),
              NB_06: 0.45,
              NB_07: +Math.max(0, Math.min(1, ((nac.secondary_mound_puff_mm || 2.0) / 2.5))).toFixed(3),
              NB_08: 0.28,
              NB_09: con.upper_pole_beta !== undefined ? con.upper_pole_beta : 0.54,
              NB_10: con.lower_pole_convexity !== undefined ? con.lower_pole_convexity : 0.38,
              NB_11: att.lateral_axillary_tail_blend !== undefined ? att.lateral_axillary_tail_blend : 0.46,
              NB_12: att.medial_cleavage_tightness !== undefined ? att.medial_cleavage_tightness : 0.46
            }
          }
        };
      }
    }
  };

  function autoParseAnyJson(rawText) {
    const obj = typeof rawText === "string" ? JSON.parse(rawText) : rawText;
    let env = null;
    if (obj.schema === "hb-universal-character-envelope/v1") env = obj;
    else if (obj.schema === "interop-bridge-envelope/v1") env = ADAPTERS.D1D8_BRIDGE.importFn(obj);
    else if (obj.format === "mpfb2-phenotype-adapter/v1" || obj.hm08_36morph_targets) env = ADAPTERS.MPFB2.importFn(obj);
    else if (obj.format === "naver-anny-adapter/v1" || obj.fitted_phenotype) env = ADAPTERS.ANNY.importFn(obj);
    else if (obj.format === "poseforge-skeleton-adapter/v1" || obj.articulated_angles_deg) env = ADAPTERS.POSEFORGE.importFn(obj);
    else if (obj.people && Array.isArray(obj.people)) env = ADAPTERS.OPENPOSE.importFn(obj);
    else if (obj.format === "vrmc-springbone-descriptor/v1.0") env = ADAPTERS.VRM_55BONE.importFn(obj);
    else if (obj.format === "three-xpbd-drape-envelope/v1") env = ADAPTERS.XPBD_CLOTH.importFn(obj);
    else if (obj.format === "hyperframes-veo31-shot-spec/v1") env = ADAPTERS.CINEMA_VEO.importFn(obj);
    else if (obj.schema_version === "bay46.morphometry.cad.v3" || obj.nac) env = ADAPTERS.BAY46_V3.importFn(obj);
    else env = obj;

    if (env && env.body_morphs_36) {
      env._rawBodyWeights = unnamespaceBodyMorphs(env.body_morphs_36);
    }
    return env;
  }

  // Compact URL #hb1= hash codec
  function encodeCompactHash(env) {
    const slim = {
      c: env.character && env.character.slug,
      h: env.character && env.character.stature_m,
      a: env.overlay_slot_a_pelvic_24 && env.overlay_slot_a_pelvic_24.attached ? 1 : 0,
      b: env.overlay_slot_b_breast_12 && env.overlay_slot_b_breast_12.attached ? 1 : 0,
      bt: env.overlay_slot_b_breast_12 && env.overlay_slot_b_breast_12.tier_preset,
      sp: env.overlay_slot_b_breast_12 && env.overlay_slot_b_breast_12.springbone_policy,
      p: env.rig_and_pose && env.rig_and_pose.pose_preset_id,
      g: env.garment_and_shader && env.garment_and_shader.garment_id,
      s: env.garment_and_shader && env.garment_and_shader.shader_mode
    };
    const b64 = btoa(unescape(encodeURIComponent(JSON.stringify(slim)))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
    return "#hb1=" + b64;
  }

  function decodeCompactHash(hashStr) {
    const h = (hashStr || window.location.hash || "").replace(/^#/, "");
    if (!h.startsWith("hb1=")) return null;
    try {
      let b64 = h.slice(4).replace(/-/g, "+").replace(/_/g, "/");
      while (b64.length % 4) b64 += "=";
      return JSON.parse(decodeURIComponent(escape(atob(b64))));
    } catch (_e) {
      return null;
    }
  }

  // Site root auto-resolver (works on both https://hyper-barbies.pages.dev/ and offline file://!)
  let SITE_ROOT_HREF = "/";
  try {
    if (typeof document !== "undefined" && document.currentScript && document.currentScript.src) {
      SITE_ROOT_HREF = new URL("../../", document.currentScript.src).href;
    }
  } catch (_e) {}

  function resolveSiteUrl(targetUrl) {
    if (!targetUrl) return targetUrl;
    if (/^https?:\/\//i.test(targetUrl)) return targetUrl;
    const clean = targetUrl.replace(/^\//, "");
    try {
      if (typeof window !== "undefined" && window.location && window.location.protocol === "file:") {
        return new URL(clean, SITE_ROOT_HREF).href;
      }
    } catch (_e) {}
    return targetUrl;
  }

  // Browser Bus: localStorage + window.name (for offline file:// tab hops) + BroadcastChannel
  let bc = null;
  try {
    if (typeof BroadcastChannel !== "undefined") bc = new BroadcastChannel(CHANNEL_NAME);
  } catch (_e) {}

  function pushLiveHandoff(env) {
    const raw = JSON.stringify(env);
    try { localStorage.setItem(BUS_KEY, raw); } catch (_e) {}
    try { if (typeof window !== "undefined") window.name = "HB_BUS_V1:" + raw; } catch (_e) {}
    try { if (bc) bc.postMessage({ type: "HB_HANDOFF_V1", envelope: env }); } catch (_e) {}
  }

  function readLiveHandoff() {
    try {
      const raw = localStorage.getItem(BUS_KEY);
      if (raw) return autoParseAnyJson(raw);
    } catch (_e) {}
    try {
      if (typeof window !== "undefined" && typeof window.name === "string" && window.name.startsWith("HB_BUS_V1:")) {
        return autoParseAnyJson(window.name.slice("HB_BUS_V1:".length));
      }
    } catch (_e) {}
    return null;
  }

  function jumpToHostedApp(targetUrl, env) {
    if (env) pushLiveHandoff(env);
    const resolved = resolveSiteUrl(targetUrl);
    const sep = resolved.includes("?") ? "&" : "?";
    window.location.href = resolved + sep + "handoff=v1";
  }

  // User Clones & Version Snapshots Storage (scales 30 -> 50 -> 200+ in browser!)
  function loadUserClones() {
    try { return JSON.parse(localStorage.getItem(CLONES_KEY) || "[]"); } catch (_e) { return []; }
  }
  function saveUserClones(list) {
    try { localStorage.setItem(CLONES_KEY, JSON.stringify(list)); } catch (_e) {}
  }
  function loadVersionSnapshots(slug) {
    try {
      const all = JSON.parse(localStorage.getItem(SNAPSHOTS_KEY) || "{}");
      return slug ? (all[slug] || []) : all;
    } catch (_e) { return slug ? [] : {}; }
  }
  function saveVersionSnapshot(slug, label, env) {
    const all = loadVersionSnapshots(null);
    if (!all[slug]) all[slug] = [];
    const snap = {
      snapshot_id: "snap-" + Date.now(),
      version_label: label || ("v1." + (all[slug].length + 1)),
      saved_at: new Date().toISOString(),
      envelope: env
    };
    all[slug].unshift(snap);
    try { localStorage.setItem(SNAPSHOTS_KEY, JSON.stringify(all)); } catch (_e) {}
    return snap;
  }

  // Cloudflare Zero-Redeploy Edge Preset Vault Client (Cloudflare Worker / KV alternate loading route!)
  const DEFAULT_CLOUD_VAULT_ENDPOINT = "https://hb-preset-vault.james-wilson-otr.workers.dev/api/presets";

  function getCloudVaultEndpoint() {
    try { return localStorage.getItem("hb:cloud_vault_url") || window.HB_CLOUD_VAULT_URL || DEFAULT_CLOUD_VAULT_ENDPOINT; }
    catch (_e) { return DEFAULT_CLOUD_VAULT_ENDPOINT; }
  }

  async function cloudSavePreset(slug, env, label) {
    const cleanSlug = (slug || (env && env.character && env.character.slug) || "custom").toLowerCase();
    // Always mirror locally first so offline / file:// works instantaneously!
    const localSnap = saveVersionSnapshot(cleanSlug, label || "cloud-sync", env);
    const url = getCloudVaultEndpoint().replace(/\/$/, "") + "/" + encodeURIComponent(cleanSlug);
    try {
      const resp = await fetch(url, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ slug: cleanSlug, label: label || localSnap.version_label, updated_at: new Date().toISOString(), envelope: env })
      });
      if (resp.ok) {
        const j = await resp.json();
        return { ok: true, mode: "CLOUDFLARE_EDGE_KV", url, receipt: j, localSnap };
      }
    } catch (_e) {}
    return { ok: true, mode: "LOCAL_CACHE_FALLBACK", url, localSnap };
  }

  async function cloudLoadPreset(slug) {
    const cleanSlug = (slug || "01-bunny").toLowerCase();
    const url = getCloudVaultEndpoint().replace(/\/$/, "") + "/" + encodeURIComponent(cleanSlug);
    try {
      const resp = await fetch(url + "?cb=" + Date.now(), { headers: { "Accept": "application/json" } });
      if (resp.ok) {
        const j = await resp.json();
        if (j && (j.envelope || j.schema)) {
          return { ok: true, mode: "CLOUDFLARE_EDGE_KV", envelope: autoParseAnyJson(j.envelope || j), meta: j };
        }
      }
    } catch (_e) {}
    const snaps = loadVersionSnapshots(cleanSlug);
    if (snaps && snaps.length && snaps[0].envelope) {
      return { ok: true, mode: "LOCAL_SNAPSHOT_CACHE", envelope: autoParseAnyJson(snaps[0].envelope), meta: snaps[0] };
    }
    return { ok: false, mode: "NO_SAVED_OVERRIDE" };
  }

  function buildEmailPresetMailto(env) {
    const ch = (env && env.character) || {};
    const sb = (env && env.overlay_slot_b_breast_12 && env.overlay_slot_b_breast_12.millimeters) || {};
    const mm = (env && env.millimeter_anthropometry) || {};
    const hash = encodeCompactHash(env);
    const liveLink = "https://hyper-barbies.pages.dev/studio/index.html?char=" + encodeURIComponent(ch.slug || "01-bunny") + hash;
    const subj = "[Hyper Barbies Preset] " + (ch.display_name || ch.slug || "Character") + " (" + (ch.version_tag || "Edition 10") + ")";
    const body = [
      "Hyper Barbies 3D Studio — Character & Dual-Overlay Preset Packet",
      "Character: " + (ch.display_name || ch.slug),
      "Stature: " + (((ch.stature_m || 1.7526) * 1000).toFixed(1)) + " mm | Skin Hex: " + (ch.skin_hex || "#F6E2D8"),
      "Bust / Waist / Hip: " + (mm.bust_circumference_mm || "-") + " / " + (mm.waist_circumference_mm || "-") + " / " + (mm.hip_gluteal_circumference_mm || "-") + " mm (WHR " + (mm.waist_to_hip_ratio || "-") + ")",
      "Slot B Breast/NAC: Nipple " + (sb.nippleProjMm || "-") + "x" + (sb.nippleDiaMm || "-") + " mm | Areola " + (sb.areolaDiaMm || "-") + " mm (Ratio " + (sb.actualRatio || "-") + ")",
      "",
      "1-Click Live Studio Link:",
      liveLink,
      "",
      "Compact Bay 46 CAD JSON:",
      JSON.stringify(ADAPTERS.BAY46_V3.exportFn(env))
    ].join("\n");
    return { subject: subj, body, liveLink, mailtoUrl: "mailto:?subject=" + encodeURIComponent(subj) + "&body=" + encodeURIComponent(body) };
  }

  window.HB_ADAPTERS = {
    BUS_KEY,
    DEFAULT_CLOUD_VAULT_ENDPOINT,
    HOSTED_APPS,
    ADAPTERS,
    cloudSavePreset,
    cloudLoadPreset,
    buildEmailPresetMailto,
    namespacedBodyMorphs,
    unnamespaceBodyMorphs,
    buildUniversalEnvelope,
    autoParseAnyJson,
    encodeCompactHash,
    decodeCompactHash,
    pushLiveHandoff,
    readLiveHandoff,
    jumpToHostedApp,
    loadUserClones,
    saveUserClones,
    loadVersionSnapshots,
    saveVersionSnapshot,
    onBusMessage: (fn) => { if (bc) bc.addEventListener("message", (ev) => fn(ev.data)); }
  };
})();
"""
(ADAPTERS / "hb_adapters_all.js").write_text(adapters_js, encoding="utf-8")
print(f"Wrote site/assets/adapters/hb_adapters_all.js: {len(adapters_js):,} B")


dock_js = r"""/**
 * Hyper Barbies Wave 6B — Universal Transfer Bar (hb_universal_dock.js)
 * Auto-mounts a sleek, non-destructive top/bottom transfer bar on ANY hosted sub-lab
 * (MPFB2, Anny, THREE-XPBD, PoseForge/Wave-3, Hyperframes, CCapture, Coven-Switcher, Wave-5)
 * providing Copy JSON, Paste JSON, Save/Load File, 1-Click Jump to Hosted App, and #hb1= URL Hash!
 */
(function () {
  function mountUniversalDock(opts) {
    opts = opts || {};
    if (document.getElementById("hb-universal-transfer-dock")) return;
    const api = window.HB_ADAPTERS;
    if (!api) return;

    const bar = document.createElement("div");
    bar.id = "hb-universal-transfer-dock";
    bar.style.cssText = [
      "position:fixed", "bottom:0", "left:0", "right:0", "z-index:9999",
      "background:rgba(11,15,25,0.95)", "border-top:1px solid #1e293b",
      "backdrop-filter:blur(8px)", "padding:6px 12px", "display:flex",
      "align-items:center", "gap:8px", "flex-wrap:wrap",
      "font-family:Inter,-apple-system,sans-serif", "font-size:12px", "color:#e2e8f0"
    ].join(";");

    const appOpts = api.HOSTED_APPS.map((a) => `<option value="${a.url}">${a.label}</option>`).join("");
    const fmtOpts = Object.values(api.ADAPTERS).map((f) => `<option value="${f.id}">${f.label}</option>`).join("");

    bar.innerHTML = `
      <span style="font-weight:700;color:#2dd4bf;letter-spacing:0.03em;">HB UNIVERSAL BUS</span>
      <select id="hb-dock-format" style="background:#161e2e;color:#f8fafc;border:1px solid #334155;border-radius:4px;padding:3px 6px;font-size:11.5px;max-width:210px;">${fmtOpts}</select>
      <button id="hb-dock-copy" style="background:#1e293b;color:#f8fafc;border:1px solid #475569;border-radius:4px;padding:3px 8px;cursor:pointer;font-size:11.5px;">Copy JSON</button>
      <button id="hb-dock-paste" style="background:#1e293b;color:#f8fafc;border:1px solid #475569;border-radius:4px;padding:3px 8px;cursor:pointer;font-size:11.5px;">Paste JSON</button>
      <button id="hb-dock-save" style="background:#1e293b;color:#f8fafc;border:1px solid #475569;border-radius:4px;padding:3px 8px;cursor:pointer;font-size:11.5px;">Save File</button>
      <label style="background:#1e293b;color:#f8fafc;border:1px solid #475569;border-radius:4px;padding:3px 8px;cursor:pointer;font-size:11.5px;">
        Load File <input id="hb-dock-file" type="file" accept=".json" style="display:none;">
      </label>
      <button id="hb-dock-hash" style="background:#1e293b;color:#93c5fd;border:1px solid #334155;border-radius:4px;padding:3px 8px;cursor:pointer;font-size:11.5px;">#Hash Link</button>
      <span style="margin-left:auto;display:flex;align-items:center;gap:6px;">
        <select id="hb-dock-jump-sel" style="background:#161e2e;color:#f8fafc;border:1px solid #0d9488;border-radius:4px;padding:3px 6px;font-size:11.5px;">${appOpts}</select>
        <button id="hb-dock-jump-btn" style="background:#0d9488;color:#ffffff;border:none;border-radius:4px;padding:4px 10px;cursor:pointer;font-weight:700;font-size:11.5px;">Jump to App -&gt;</button>
      </span>
      <span id="hb-dock-status" style="color:#94a3b8;font-size:11px;min-width:120px;">Ready</span>
    `;
    document.body.appendChild(bar);

    // Paste modal for sandbox/clipboard fallback
    const modal = document.createElement("div");
    modal.id = "hb-dock-modal";
    modal.style.cssText = "display:none;position:fixed;inset:0;z-index:10000;background:rgba(0,0,0,0.75);align-items:center;justify-content:center;padding:20px;";
    modal.innerHTML = `
      <div style="background:#0f172a;border:1px solid #334155;border-radius:8px;padding:16px;width:min(680px,95vw);color:#f8fafc;font-family:Inter,sans-serif;">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
          <strong id="hb-modal-title">Universal JSON Clipboard Envelope</strong>
          <button id="hb-modal-close" style="background:none;border:none;color:#94a3b8;cursor:pointer;font-size:16px;">X</button>
        </div>
        <textarea id="hb-modal-ta" style="width:100%;height:260px;background:#020617;color:#a7f3d0;border:1px solid #334155;border-radius:4px;padding:8px;font-family:monospace;font-size:11.5px;"></textarea>
        <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:10px;">
          <button id="hb-modal-apply" style="background:#0d9488;color:#fff;border:none;border-radius:4px;padding:6px 14px;cursor:pointer;font-weight:700;">Load Into Scene</button>
        </div>
      </div>
    `;
    document.body.appendChild(modal);

    const statusEl = document.getElementById("hb-dock-status");
    const setStatus = (msg) => { if (statusEl) statusEl.textContent = msg; };

    function getCurrentEnv() {
      if (opts.getEnvelope) return opts.getEnvelope();
      if (window.HB_STUDIO_APP && window.HB_STUDIO_APP.getEnvelope) return window.HB_STUDIO_APP.getEnvelope();
      return api.readLiveHandoff() || api.buildUniversalEnvelope({ sourceApp: window.location.pathname });
    }

    function applyImportedEnv(env) {
      api.pushLiveHandoff(env);
      if (opts.onEnvelope) opts.onEnvelope(env);
      else if (window.HB_STUDIO_APP && window.HB_STUDIO_APP.applyEnvelope) window.HB_STUDIO_APP.applyEnvelope(env);
      setStatus("Loaded: " + ((env.character && env.character.display_name) || "Envelope v1"));
    }

    function getFormattedPayload() {
      const fmtId = document.getElementById("hb-dock-format").value;
      const ad = api.ADAPTERS[fmtId] || api.ADAPTERS.UNIVERSAL_V1;
      const env = getCurrentEnv();
      return { adapter: ad, jsonStr: JSON.stringify(ad.exportFn(env), null, 2), env };
    }

    document.getElementById("hb-dock-copy").addEventListener("click", async () => {
      const { adapter, jsonStr, env } = getFormattedPayload();
      api.pushLiveHandoff(env);
      try {
        await navigator.clipboard.writeText(jsonStr);
        setStatus("Copied " + adapter.id + " JSON (" + jsonStr.length + " B)");
      } catch (_e) {
        document.getElementById("hb-modal-title").textContent = "Copy " + adapter.label;
        document.getElementById("hb-modal-ta").value = jsonStr;
        modal.style.display = "flex";
      }
    });

    document.getElementById("hb-dock-paste").addEventListener("click", () => {
      document.getElementById("hb-modal-title").textContent = "Paste JSON (Auto-Detects Universal / MPFB2 / Anny / PoseForge / OpenPose / D1-D8)";
      document.getElementById("hb-modal-ta").value = "";
      modal.style.display = "flex";
    });

    document.getElementById("hb-modal-close").addEventListener("click", () => { modal.style.display = "none"; });
    document.getElementById("hb-modal-apply").addEventListener("click", () => {
      try {
        const env = api.autoParseAnyJson(document.getElementById("hb-modal-ta").value);
        applyImportedEnv(env);
        modal.style.display = "none";
      } catch (err) {
        setStatus("JSON Error: " + err.message);
      }
    });

    document.getElementById("hb-dock-save").addEventListener("click", () => {
      const { adapter, jsonStr, env } = getFormattedPayload();
      const slug = (env.character && env.character.slug) || "sister";
      const blob = new Blob([jsonStr], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = slug + adapter.ext;
      a.click();
      setStatus("Saved " + slug + adapter.ext);
    });

    document.getElementById("hb-dock-file").addEventListener("change", (ev) => {
      const f = ev.target.files && ev.target.files[0];
      if (!f) return;
      const r = new FileReader();
      r.onload = () => {
        try {
          const env = api.autoParseAnyJson(r.result);
          applyImportedEnv(env);
        } catch (err) {
          setStatus("File Error: " + err.message);
        }
      };
      r.readAsText(f);
    });

    document.getElementById("hb-dock-hash").addEventListener("click", async () => {
      const env = getCurrentEnv();
      const hash = api.encodeCompactHash(env);
      const url = window.location.origin + "/studio/index.html" + hash;
      window.history.replaceState(null, "", hash);
      try { await navigator.clipboard.writeText(url); } catch (_e) {}
      setStatus("Permalink ready (" + hash.length + " chars)");
    });

    document.getElementById("hb-dock-jump-btn").addEventListener("click", () => {
      const targetUrl = document.getElementById("hb-dock-jump-sel").value;
      api.jumpToHostedApp(targetUrl, getCurrentEnv());
    });

    // Auto-hydrate if ?handoff=v1 is in URL!
    if (window.location.search.includes("handoff=v1")) {
      const incoming = api.readLiveHandoff();
      if (incoming) setTimeout(() => applyImportedEnv(incoming), 120);
    }
  }

  window.HB_UNIVERSAL_DOCK = { mountUniversalDock };
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", () => {
      if (!window.HB_DISABLE_AUTO_DOCK) mountUniversalDock();
    });
  } else if (!window.HB_DISABLE_AUTO_DOCK) {
    mountUniversalDock();
  }
})();
"""
(ASSETS / "hb_universal_dock.js").write_text(dock_js, encoding="utf-8")
print(f"Wrote site/assets/hb_universal_dock.js: {len(dock_js):,} B")


# ==============================================================================
# 3. site/assets/hb_d1d8_plate_exporter.js (Wave 6C Deterministic Slot D0 -> D1..D8)
# ==============================================================================
d1d8_js = r"""/**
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
"""
(ASSETS / "hb_d1d8_plate_exporter.js").write_text(d1d8_js, encoding="utf-8")
print(f"Wrote site/assets/hb_d1d8_plate_exporter.js: {len(d1d8_js):,} B")

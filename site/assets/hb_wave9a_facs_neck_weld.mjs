/**
 * Hyper Barbies 3D Studio — Wave 9A: FACS / FLAME / MetaHuman C7 Neck-Seam Welder & ARKit-52 Driver
 * Compatible with Three.js WebGL2 (/studio/index.html) and native three@0.188.0 ESM (/studio/r188.html).
 * Enforces <= 0.1 mm C7 ring-boundary weld, cross-seam normal transfer, DetachedBindMode shared skeleton,
 * 52 canonical Apple ARKit blendshapes -> VRM 1.0 preset synthesis, facs_v1 UNIVERSAL_V1 envelope,
 * and atomic STUDIO_PBR / CLAY_808080 / TAILOR_2E2E2E / D6A_HOLLOW render-mode guard.
 */

export const ARKIT_52_GROUPS = Object.freeze({
  eyes: [
    'eyeBlinkLeft', 'eyeBlinkRight',
    'eyeLookDownLeft', 'eyeLookDownRight',
    'eyeLookInLeft', 'eyeLookInRight',
    'eyeLookOutLeft', 'eyeLookOutRight',
    'eyeLookUpLeft', 'eyeLookUpRight',
    'eyeSquintLeft', 'eyeSquintRight',
    'eyeWideLeft', 'eyeWideRight',
  ],
  brows: [
    'browDownLeft', 'browDownRight',
    'browInnerUp', 'browOuterUpLeft', 'browOuterUpRight',
  ],
  jaw: [
    'jawForward', 'jawLeft', 'jawRight', 'jawOpen',
  ],
  mouth: [
    'mouthClose', 'mouthFunnel', 'mouthPucker', 'mouthLeft', 'mouthRight',
    'mouthSmileLeft', 'mouthSmileRight', 'mouthFrownLeft', 'mouthFrownRight',
    'mouthDimpleLeft', 'mouthDimpleRight', 'mouthStretchLeft', 'mouthStretchRight',
    'mouthRollLower', 'mouthRollUpper', 'mouthShrugLower', 'mouthShrugUpper',
    'mouthPressLeft', 'mouthPressRight', 'mouthLowerDownLeft', 'mouthLowerDownRight',
    'mouthUpperUpLeft', 'mouthUpperUpRight',
  ],
  cheeksNose: [
    'cheekPuff', 'cheekSquintLeft', 'cheekSquintRight',
    'noseSneerLeft', 'noseSneerRight',
  ],
  tongue: [
    'tongueOut',
  ],
});

export const ARKIT_52_LIST = Object.freeze([
  ...ARKIT_52_GROUPS.eyes,
  ...ARKIT_52_GROUPS.brows,
  ...ARKIT_52_GROUPS.jaw,
  ...ARKIT_52_GROUPS.mouth,
  ...ARKIT_52_GROUPS.cheeksNose,
  ...ARKIT_52_GROUPS.tongue,
]);

export const RENDER_MODE_TABLE = Object.freeze({
  STUDIO_PBR:    Object.freeze({ sss: 1, envInt: 1.0, hex: null,     roughness: null }),
  CLAY_808080:   Object.freeze({ sss: 0, envInt: 0.0, hex: 0x808080, roughness: 0.92 }),
  TAILOR_2E2E2E: Object.freeze({ sss: 0, envInt: 0.0, hex: 0x2e2e2e, roughness: 0.88 }),
  D6A_HOLLOW:    Object.freeze({ sss: 0, envInt: 0.0, hex: 0x808080, roughness: 1.00 }),
});

export const SUBMESH_RENDER_ORDER = Object.freeze({
  SKIN_BODY_HEAD: 0,
  EYEBALLS_TEETH_TONGUE: 1,
  EYELASH_ALPHA_CUTOUT: 2,
  CORNEA_TEAR_GLOSS: 3,
});

const clamp01 = (v) => (v < 0 ? 0 : v > 1 ? 1 : v);
const smoothstep = (e0, e1, x) => {
  const t = clamp01((x - e0) / (e1 - e0 || 1e-6));
  return t * t * (3 - 2 * t);
};

/**
 * Compute VRM 1.0 preset expression weights from a sparse ARKit-52 dictionary.
 */
export function synthesizeVRM10FromARKit52(arkit = {}) {
  const g = (k) => clamp01(Number(arkit[k] || 0));
  return {
    happy: clamp01(0.5 * (g('mouthSmileLeft') + g('mouthSmileRight')) + 0.35 * (g('cheekSquintLeft') + g('cheekSquintRight')) + 0.15 * (g('eyeSquintLeft') + g('eyeSquintRight'))),
    angry: clamp01(0.5 * (g('browDownLeft') + g('browDownRight')) + 0.3 * (g('noseSneerLeft') + g('noseSneerRight')) + 0.2 * (g('mouthFrownLeft') + g('mouthFrownRight'))),
    sad: clamp01(0.6 * g('browInnerUp') + 0.3 * (g('mouthFrownLeft') + g('mouthFrownRight')) + 0.2 * g('mouthShrugLower')),
    relaxed: clamp01(0.45 * (g('eyeBlinkLeft') + g('eyeBlinkRight')) * 0.35 + 0.35 * (g('mouthSmileLeft') + g('mouthSmileRight'))),
    surprised: clamp01(0.4 * g('browInnerUp') + 0.25 * (g('browOuterUpLeft') + g('browOuterUpRight')) + 0.25 * (g('eyeWideLeft') + g('eyeWideRight')) + 0.35 * g('jawOpen')),
    aa: clamp01(0.85 * g('jawOpen') + 0.15 * (g('mouthLowerDownLeft') + g('mouthLowerDownRight'))),
    ih: clamp01(0.5 * (g('mouthStretchLeft') + g('mouthStretchRight')) + 0.25 * (g('mouthUpperUpLeft') + g('mouthUpperUpRight')) + 0.15 * g('jawOpen')),
    ou: clamp01(0.7 * g('mouthPucker') + 0.3 * g('mouthFunnel')),
    ee: clamp01(0.45 * (g('mouthStretchLeft') + g('mouthStretchRight')) + 0.3 * (g('mouthSmileLeft') + g('mouthSmileRight')) + 0.15 * g('jawOpen')),
    oh: clamp01(0.75 * g('mouthFunnel') + 0.45 * g('jawOpen')),
    blink: Math.max(g('eyeBlinkLeft'), g('eyeBlinkRight')),
    blinkLeft: g('eyeBlinkLeft'),
    blinkRight: g('eyeBlinkRight'),
    lookUp: clamp01(0.5 * (g('eyeLookUpLeft') + g('eyeLookUpRight'))),
    lookDown: clamp01(0.5 * (g('eyeLookDownLeft') + g('eyeLookDownRight'))),
    lookLeft: clamp01(0.5 * (g('eyeLookOutLeft') + g('eyeLookInRight'))),
    lookRight: clamp01(0.5 * (g('eyeLookInLeft') + g('eyeLookOutRight'))),
  };
}

/**
 * Build a UNIVERSAL_V1-compatible facs_v1 JSON envelope extension.
 */
export function buildFacsV1Envelope(arkit52 = {}, opts = {}) {
  const clean = {};
  for (const k of ARKIT_52_LIST) {
    if (arkit52[k] !== undefined && Number(arkit52[k]) !== 0) {
      clean[k] = clamp01(Number(arkit52[k]));
    }
  }
  return {
    schema: 'UNIVERSAL_V1',
    extensions: {
      facs_v1: {
        version: '1.0.0',
        sourceSpace: 'arkit52',
        handedness: 'subject_relative',
        timestampMs: opts.timestampMs ?? 0,
        arkit52: clean,
        vrm10Synthesized: synthesizeVRM10FromARKit52(clean),
        vrm10Overrides: {
          overrideBlink: opts.overrideBlink || 'blend',
          overrideMouth: opts.overrideMouth || 'none',
          overrideLookAt: opts.overrideLookAt || 'none',
        },
        flameDelta: {
          exp100: opts.exp100 || [],
          jawPoseAxisAngle: opts.jawPoseAxisAngle || [0, 0, 0],
          leftEyePoseAxisAngle: opts.leftEyePoseAxisAngle || [0, 0, 0],
          rightEyePoseAxisAngle: opts.rightEyePoseAxisAngle || [0, 0, 0],
        },
        targets: {
          webgl2_r188: { morphDictionaryMode: 'sparse', clamp: [0.0, 1.0], maxConcurrentMorphs: 24 },
          blender_cycles: { shapeKeyPrefix: '', keyframeInterp: 'LINEAR' },
          veo_cinema: { promptCueWeights: opts.promptCueWeights || { intensity: 0.0, primaryAction: 'neutral' } },
        },
      },
    },
  };
}

/**
 * Parameterize an ordered closed boundary loop by normalized arc length s in [0, 1).
 */
export function parameterizeRingByArcLength(ringIndices, posAttr) {
  const n = ringIndices.length;
  const segLen = new Float64Array(n);
  let total = 0;
  for (let i = 0; i < n; i++) {
    const a = ringIndices[i];
    const b = ringIndices[(i + 1) % n];
    const dx = posAttr.getX(b) - posAttr.getX(a);
    const dy = posAttr.getY(b) - posAttr.getY(a);
    const dz = posAttr.getZ(b) - posAttr.getZ(a);
    segLen[i] = Math.hypot(dx, dy, dz);
    total += segLen[i];
  }
  const params = new Float64Array(n);
  let acc = 0;
  for (let i = 0; i < n; i++) {
    params[i] = total > 0 ? acc / total : i / n;
    acc += segLen[i];
  }
  return { ringIndices, params, totalLength: total };
}

/**
 * Build a deterministic O(K_collar) neckWeldMap projecting head boundary + collar rings
 * onto the body C7 ring by arc-length barycentric interpolation (handles M != N).
 */
export function buildNeckWeldMap(bodyRing, bodyPosAttr, headRing, headPosAttr, collarRings = [], dCollar = 0.03) {
  const bRing = parameterizeRingByArcLength(bodyRing, bodyPosAttr);
  const hRing = parameterizeRingByArcLength(headRing, headPosAttr);
  const bN = bRing.ringIndices.length;
  const map = [];

  function findBodySegment(s) {
    for (let i = 0; i < bN; i++) {
      const s0 = bRing.params[i];
      const s1 = i + 1 < bN ? bRing.params[i + 1] : 1.0;
      if (s >= s0 && s <= s1) {
        const u = (s - s0) / Math.max(s1 - s0, 1e-8);
        return { bodyA: bRing.ringIndices[i], bodyB: bRing.ringIndices[(i + 1) % bN], baryU: u };
      }
    }
    return { bodyA: bRing.ringIndices[bN - 1], bodyB: bRing.ringIndices[0], baryU: 0 };
  }

  for (let i = 0; i < hRing.ringIndices.length; i++) {
    const seg = findBodySegment(hRing.params[i]);
    map.push({ headIdx: hRing.ringIndices[i], ...seg, falloff: 1.0 });
  }
  for (const cr of collarRings) {
    const falloff = 1.0 - smoothstep(0.0, dCollar, cr.geodesicDistM);
    if (falloff <= 1e-4) continue;
    const seg = findBodySegment(cr.arcS);
    map.push({ headIdx: cr.headIdx, ...seg, falloff });
  }
  return map;
}

/**
 * Snap head collar vertices to the deformed body C7 ring (<= 0.1 mm gap) and average boundary normals.
 * Works with any Three.js BufferAttribute-compatible object (including computeMorphedAttributes outputs).
 */
export function applyNeckWeldAndNormals(bodyPosAttr, bodyNormAttr, headPosAttr, headNormAttr, neckWeldMap) {
  let maxBoundaryGapM = 0;
  for (const e of neckWeldMap) {
    const { headIdx, bodyA, bodyB, baryU: u, falloff } = e;
    const tx = bodyPosAttr.getX(bodyA) * (1 - u) + bodyPosAttr.getX(bodyB) * u;
    const ty = bodyPosAttr.getY(bodyA) * (1 - u) + bodyPosAttr.getY(bodyB) * u;
    const tz = bodyPosAttr.getZ(bodyA) * (1 - u) + bodyPosAttr.getZ(bodyB) * u;

    const hx = headPosAttr.getX(headIdx) + (tx - headPosAttr.getX(headIdx)) * falloff;
    const hy = headPosAttr.getY(headIdx) + (ty - headPosAttr.getY(headIdx)) * falloff;
    const hz = headPosAttr.getZ(headIdx) + (tz - headPosAttr.getZ(headIdx)) * falloff;
    headPosAttr.setXYZ(headIdx, hx, hy, hz);

    if (falloff > 0.999) {
      const gap = Math.hypot(hx - tx, hy - ty, hz - tz);
      if (gap > maxBoundaryGapM) maxBoundaryGapM = gap;
      if (bodyNormAttr && headNormAttr) {
        const nx = bodyNormAttr.getX(bodyA) * (1 - u) + bodyNormAttr.getX(bodyB) * u + headNormAttr.getX(headIdx);
        const ny = bodyNormAttr.getY(bodyA) * (1 - u) + bodyNormAttr.getY(bodyB) * u + headNormAttr.getY(headIdx);
        const nz = bodyNormAttr.getZ(bodyA) * (1 - u) + bodyNormAttr.getZ(bodyB) * u + headNormAttr.getZ(headIdx);
        const inv = 1 / (Math.hypot(nx, ny, nz) || 1);
        headNormAttr.setXYZ(headIdx, nx * inv, ny * inv, nz * inv);
      }
    }
  }
  headPosAttr.needsUpdate = true;
  if (headNormAttr) headNormAttr.needsUpdate = true;
  return { weldedCount: neckWeldMap.length, maxBoundaryGapM };
}

/**
 * Atomic render-mode switch ensuring body and attached head materials flip SSS + IBL on the exact same frame.
 */
export function applyRenderModeAtomic(mode, sharedDermalUniforms, skinMaterials = []) {
  const cfg = RENDER_MODE_TABLE[mode];
  if (!cfg) throw new Error(`Unknown render mode: ${mode}`);
  if (sharedDermalUniforms?.uSSSEnabled) {
    sharedDermalUniforms.uSSSEnabled.value = cfg.sss;
  }
  for (const m of skinMaterials) {
    m.envMapIntensity = cfg.envInt;
    m.userData = m.userData || {};
    if (cfg.hex !== null) {
      if (m.userData._origMap === undefined) m.userData._origMap = m.map ?? null;
      if (m.userData._origRoughness === undefined) m.userData._origRoughness = m.roughness ?? 0.55;
      if (m.color?.setHex) m.color.setHex(cfg.hex);
      m.roughness = cfg.roughness;
      m.map = null;
    } else if (m.userData._origMap !== undefined) {
      if (m.color?.setHex) m.color.setHex(0xffffff);
      m.map = m.userData._origMap;
      m.roughness = m.userData._origRoughness;
    }
    m.needsUpdate = cfg.hex !== m.userData._lastClayHex;
    m.userData._lastClayHex = cfg.hex;
  }
  return { mode, uSSSEnabled: cfg.sss, envMapIntensity: cfg.envInt, materialCount: skinMaterials.length };
}

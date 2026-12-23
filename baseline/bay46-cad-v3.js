(function () {
      'use strict';

      /* =====================================================================
       * 1. TERMINOLOGY DICTIONARY (PLAIN <-> MEDICAL)
       * ===================================================================== */
      const I18N = {
        plain: {
          sec_frame: 'Base Body Profile',
          lbl_rigBlend: 'Frame Blend (Bunny ↔ Olivia)',
          sec_presets: 'Morphometry Presets',
          sec_posture: 'Posture Gravity',
          sec_derived: 'Live Derived Landmarks',
          lbl_snSbbReadout: 'Upper Takeoff (SN-SBB)',
          lbl_adBwReadout: 'Areola / Width Ratio',
          lbl_nmlReadout: 'Center-to-Nipple (N-ML)',
          lbl_snNGeoReadout: 'Neck-to-Nipple Tape',
          sec_attach: 'Chest Attachment & Footprint',
          lbl_footprintHeight: 'Footprint Length / Upper Takeoff',
          lbl_highSet: 'Under-Crease Height (High-Set)',
          lbl_rootWidth: 'Root Width at Chest Wall',
          lbl_superiorTaper: 'Taper Rate Along Footprint',
          lbl_medialTightness: 'Inner Cleavage Tightness',
          lbl_imd: 'Cleavage Gap / Center Spacing',
          lbl_lateralTail: 'Underarm Tail Blend',
          sec_mound: 'Mound Shape',
          lbl_P: 'Projection (Forward Depth)',
          lbl_BW: 'Max Base Width',
          lbl_gamma: 'Torpedo Taper (Pointiness)',
          lbl_phi: 'Lateral Splay Angle',
          lbl_theta: 'Mound Pitch / Up-Tilt',
          lbl_kappaLow: 'Lower-Pole Fullness',
          lbl_beta: 'Upper-Pole Slope Factor',
          lbl_upsMode: 'Upper-Pole Slope Profile',
          sec_nac: 'Nipple-Areola Landmarks',
          lbl_nacAD: 'Areola Diameter',
          lbl_nacND: 'Nipple Diameter',
          lbl_nacNP: 'Nipple Projection',
          lbl_nacH: 'Horizontal Offset (Lat:Med)',
          lbl_nacV: 'Vertical Position (Top:Bot)',
          lbl_nacPitch: 'Nipple Up/Down Pitch',
          sec_asym: 'Natural L/R Asymmetry',
          lbl_linkLR: 'Link L/R',
          lbl_volDeltaL: 'Left Volume Delta',
          lbl_imfDeltaL: 'Left Under-Crease Delta',
          lbl_splayDeltaL: 'Left Side Offset',
          lbl_volDeltaR: 'Right Volume Delta',
          lbl_imfDeltaR: 'Right Under-Crease Delta',
          lbl_splayDeltaR: 'Right Side Offset',
          sec_render: 'Render Mode',
          sec_bg: 'Studio Backdrop',
          sec_overlays: 'CAD Overlays',
          sec_exports: 'Website & Still-Image Export Suite',
          tele_snn: 'SN-N',
          tele_nimf: 'N-IMF',
          tele_mallucci: 'Mallucci 2D / 3D Vol',
          tele_regnault: 'Ptosis',
          tele_vol: 'Est. Vol'
        },
        medical: {
          sec_frame: 'Somatotype Thoracic Frame',
          lbl_rigBlend: 'Somatotype Blend (Willowy -30% ↔ Athletic +20%)',
          sec_presets: 'Anthropometric Presets',
          sec_posture: 'Gravitational Vector Posture',
          sec_derived: 'Clinical Anthropometry Readouts',
          lbl_snSbbReadout: 'SN–SBB (Superior Border)',
          lbl_adBwReadout: 'AD/BW (Rule of Thirds)',
          lbl_nmlReadout: 'N–ML (Nipple-Midline)',
          lbl_snNGeoReadout: 'SN–N Geodesic Tape',
          sec_attach: 'Blondeel Footprint & Pectoral Attachment',
          lbl_footprintHeight: 'Footprint Height (FH / SN-SBB Coupled)',
          lbl_highSet: 'IMF Vertical Level Anchor (IMF)',
          lbl_rootWidth: 'Chest-Wall Root Width (RW)',
          lbl_superiorTaper: 'Superior Taper Exponent (UPS-k)',
          lbl_medialTightness: 'Medial Parasternal Onset (MPO)',
          lbl_imd: 'Intermammary Distance (IMD / B-B)',
          lbl_lateralTail: 'Lateral Mammary Fold / Tail of Spence (LMF)',
          sec_mound: 'Breast Conus Morphometry',
          lbl_P: 'Maximal Anterior Projection (MPP / BP)',
          lbl_BW: 'Breast Base Width (BW / BBW)',
          lbl_gamma: 'Conus Taper Exponent (γ)',
          lbl_phi: 'Lateral Axis Divergence (φ)',
          lbl_theta: 'Sagittal Conus Pitch (θ)',
          lbl_kappaLow: 'Lower-Pole Convexity (LPC / κ_low)',
          lbl_beta: 'Upper-Pole Slope Factor (UPS / β)',
          lbl_upsMode: 'Upper-Pole Slope Contour (UPS)',
          sec_nac: 'Nipple-Areola Complex (NAC)',
          lbl_nacAD: 'Areolar Diameter (AD)',
          lbl_nacND: 'Papilla / Nipple Diameter (ND)',
          lbl_nacNP: 'Nipple Projection (NP)',
          lbl_nacH: 'NAC Horizontal Meridian (Lat:Med)',
          lbl_nacV: 'NAC Vertical Meridian (U:L)',
          lbl_nacPitch: 'Sagittal Nipple Angulation (NA)',
          sec_asym: 'Physiological Bilateral Asymmetry',
          lbl_linkLR: 'Bilateral Lock (Δ=0)',
          lbl_volDeltaL: 'Left Parenchymal Volume (ΔV_L)',
          lbl_imfDeltaL: 'Left IMF Level Delta (ΔIMF_L)',
          lbl_splayDeltaL: 'Left N-ML / LMF Offset (ΔN-ML_L)',
          lbl_volDeltaR: 'Right Parenchymal Volume (ΔV_R)',
          lbl_imfDeltaR: 'Right IMF Level Delta (ΔIMF_R)',
          lbl_splayDeltaR: 'Right N-ML / LMF Offset (ΔN-ML_R)',
          sec_render: 'Surface Visualization Mode',
          sec_bg: 'Photogrammetry Backdrop',
          sec_overlays: 'Clinical Landmark Vectors',
          sec_exports: 'Export & Schema Interop',
          tele_snn: 'SN–N',
          tele_nimf: 'N–IMF',
          tele_mallucci: 'U:L (2D / 3D)',
          tele_regnault: 'Regnault',
          tele_vol: 'Vol (cc)'
        }
      };

      /* =====================================================================
       * 2. BASE BODY RIG PROFILES & PRESETS
       * ===================================================================== */
      const RIG_BUNNY = {
        name: 'Bunny Extra-Willowy (-30%)',
        torsoScaleY: 1.10,
        neckLen: 12.2,
        neckRad: 4.5,
        shoulderHalfW: 16.4,
        ribHalfW: 11.2,
        ribDepthAnt: 5.2,
        ribDepthPost: 5.0,
        waistHalfW: 8.8,
        hipHalfW: 11.6,
        clavicleSharpness: 1.05,
        sternalDepth: 0.72,
        abdomenSoftness: 0.42,
        armRadius: 3.65,
        armLength: 13.5
      };

      const RIG_OLIVIA = {
        name: 'Olivia Stockier Athletic (+20%)',
        torsoScaleY: 0.96,
        neckLen: 9.8,
        neckRad: 5.9,
        shoulderHalfW: 20.6,
        ribHalfW: 15.6,
        ribDepthAnt: 6.7,
        ribDepthPost: 6.4,
        waistHalfW: 13.8,
        hipHalfW: 16.4,
        clavicleSharpness: 0.45,
        sternalDepth: 0.38,
        abdomenSoftness: 0.88, // soft-strong grounded core, zero six-pack
        armRadius: 5.4,
        armLength: 13.0
      };

      const PRESETS = {
        baseline: {
          P: 4.6, BW: 12.2, rootWidth: 10.6, footprintHeight: 11.8, superiorTaper: 1.50,
          medialTightness: 0.48, imd: 2.3, lateralTail: 0.45, gamma: 1.65, phi: 14,
          theta: 14, kappaLow: 0.42, beta: 0.48, upsMode: 'concave', highSet: 0.58,
          nacAD: 38, nacND: 12, nacNP: 8, nacH: 40, nacV: 50, nacPitch: 18
        },
        p30: {
          P: 5.6, BW: 13.1, rootWidth: 11.2, footprintHeight: 12.6, superiorTaper: 1.58,
          medialTightness: 0.56, imd: 2.0, lateralTail: 0.52, gamma: 1.82, phi: 16,
          theta: 18, kappaLow: 0.46, beta: 0.54, upsMode: 'concave', highSet: 0.65,
          nacAD: 40, nacND: 13, nacNP: 8.5, nacH: 40, nacV: 50, nacPitch: 20
        },
        p40: {
          P: 6.2, BW: 13.8, rootWidth: 11.5, footprintHeight: 13.2, superiorTaper: 1.64,
          medialTightness: 0.62, imd: 1.8, lateralTail: 0.56, gamma: 1.96, phi: 18,
          theta: 22, kappaLow: 0.44, beta: 0.57, upsMode: 'linear', highSet: 0.72,
          nacAD: 40, nacND: 13, nacNP: 9, nacH: 40, nacV: 50, nacPitch: 20
        },
        p50: {
          // Bunny's dialed +50% peak defaults
          P: 6.7, BW: 14.3, rootWidth: 11.6, footprintHeight: 13.6, superiorTaper: 1.70,
          medialTightness: 0.66, imd: 1.7, lateralTail: 0.58, gamma: 2.12, phi: 19,
          theta: 26, kappaLow: 0.39, beta: 0.59, upsMode: 'concave', highSet: 0.78,
          nacAD: 40, nacND: 13, nacNP: 9, nacH: 40, nacV: 50, nacPitch: 20
        },
        olivia_bridal: {
          // Balanced athletic bridal defaults for Olivia +20%
          P: 6.4, BW: 14.8, rootWidth: 13.2, footprintHeight: 13.8, superiorTaper: 1.55,
          medialTightness: 0.58, imd: 2.2, lateralTail: 0.62, gamma: 1.78, phi: 16,
          theta: 16, kappaLow: 0.52, beta: 0.54, upsMode: 'linear', highSet: 0.62,
          nacAD: 42, nacND: 13, nacNP: 9, nacH: 40, nacV: 50, nacPitch: 18
        }
      };

      /* =====================================================================
       * 3. APPLICATION STATE
       * ===================================================================== */
      const state = {
        rigBlend: 0.0, // 0 = Bunny -30%, 1 = Olivia +20%
        presetId: 'p50',
        posture: 'upright', // upright | forward45 | supine
        termMode: 'plain',  // plain | medical
        renderMode: 'hybrid', // wire | clay | hybrid | curvature
        bgMode: 'dark',     // dark | neutral | light
        showNacRings: true,
        showCalipers: true,
        showFootprint: false,

        // Morphometry parameters (cm / deg / mm)
        P: 6.7,
        BW: 14.3,
        rootWidth: 11.6,
        footprintHeight: 13.6,
        superiorTaper: 1.70,
        medialTightness: 0.66,
        imd: 1.7,
        lateralTail: 0.58,
        gamma: 2.12,
        phi: 19,
        theta: 26,
        kappaLow: 0.39,
        beta: 0.59,
        upsMode: 'concave',
        highSet: 0.78,

        // NAC
        nacAD: 40,
        nacND: 13,
        nacNP: 9,
        nacH: 40, // 40:60 lat:med per Lewin et al. 2016
        nacV: 50, // 50:50 sup:inf
        nacPitch: 20,

        // Asymmetry
        linkLR: true,
        volDeltaL: 0,
        imfDeltaL: 0,
        splayDeltaL: 0,
        volDeltaR: 0,
        imfDeltaR: 0,
        splayDeltaR: 0
      };

      // Derived telemetry populated every geometry rebuild
      const telemetry = {
        snToNippleChordCm: 20.8,
        snToNippleGeoCm: 21.4,
        nToImfCm: 6.4,
        superiorRootYCm: -9.6,
        imfYCm: -23.2,
        mallucciUpperPct: 45,
        mallucciLowerPct: 55,
        volUpperPct: 38,
        volLowerPct: 62,
        regnaultGrade: 'Grade 0',
        estVolLeftCc: 342,
        estVolRightCc: 342,
        estVolMeanCc: 342,
        nmlCm: 9.8,
        adBwRatio: 0.28,
        nacL: { x: 8.5, y: -19.5, z: 11.5, nx: 0.25, ny: 0.3, nz: 0.92 },
        nacR: { x: -8.5, y: -19.5, z: 11.5, nx: -0.25, ny: 0.3, nz: 0.92 },
        imfL: { x: 8.0, y: -23.2, z: 5.2 },
        imfR: { x: -8.0, y: -23.2, z: 5.2 },
        snPoint: { x: 0, y: 0, z: 4.5 }
      };

      /* =====================================================================
       * 4. MATH HELPERS & INTERPOLATED RIG
       * ===================================================================== */
      function lerp(a, b, t) { return a + (b - a) * t; }
      function clamp(v, lo, hi) { return v < lo ? lo : (v > hi ? hi : v); }
      function smoothstep(edge0, edge1, x) {
        const t = clamp((x - edge0) / (edge1 - edge0), 0, 1);
        return t * t * (3 - 2 * t);
      }

      function getActiveRig() {
        const t = state.rigBlend;
        return {
          torsoScaleY: lerp(RIG_BUNNY.torsoScaleY, RIG_OLIVIA.torsoScaleY, t),
          neckLen: lerp(RIG_BUNNY.neckLen, RIG_OLIVIA.neckLen, t),
          neckRad: lerp(RIG_BUNNY.neckRad, RIG_OLIVIA.neckRad, t),
          shoulderHalfW: lerp(RIG_BUNNY.shoulderHalfW, RIG_OLIVIA.shoulderHalfW, t),
          ribHalfW: lerp(RIG_BUNNY.ribHalfW, RIG_OLIVIA.ribHalfW, t),
          ribDepthAnt: lerp(RIG_BUNNY.ribDepthAnt, RIG_OLIVIA.ribDepthAnt, t),
          ribDepthPost: lerp(RIG_BUNNY.ribDepthPost, RIG_OLIVIA.ribDepthPost, t),
          waistHalfW: lerp(RIG_BUNNY.waistHalfW, RIG_OLIVIA.waistHalfW, t),
          hipHalfW: lerp(RIG_BUNNY.hipHalfW, RIG_OLIVIA.hipHalfW, t),
          clavicleSharpness: lerp(RIG_BUNNY.clavicleSharpness, RIG_OLIVIA.clavicleSharpness, t),
          sternalDepth: lerp(RIG_BUNNY.sternalDepth, RIG_OLIVIA.sternalDepth, t),
          abdomenSoftness: lerp(RIG_BUNNY.abdomenSoftness, RIG_OLIVIA.abdomenSoftness, t),
          armRadius: lerp(RIG_BUNNY.armRadius, RIG_OLIVIA.armRadius, t),
          armLength: lerp(RIG_BUNNY.armLength, RIG_OLIVIA.armLength, t)
        };
      }

      // Piecewise smooth spline evaluator for torso half-width and AP depths
      function evalSpline(y, pts) {
        if (y >= pts[0][0]) return pts[0][1];
        const last = pts.length - 1;
        if (y <= pts[last][0]) return pts[last][1];
        for (let i = 0; i < last; i++) {
          const y0 = pts[i][0], y1 = pts[i + 1][0];
          if (y <= y0 && y >= y1) {
            const u = (y0 - y) / (y0 - y1);
            // Hermite smooth interpolation
            const s = u * u * (3 - 2 * u);
            return lerp(pts[i][1], pts[i + 1][1], s);
          }
        }
        return pts[last][1];
      }

      /* =====================================================================
       * 5. PROCEDURAL ANATOMICAL UPPER TORSO + DELTOID/ARM STUBS (~7,392 V)
       * ===================================================================== */
      const TORSO_RINGS = 92;
      const TORSO_SEGS = 72;
      const ARM_RINGS = 16;
      const ARM_SEGS = 24;

      // Non-uniform vertical Y distribution in normalized torso units (neck +11.5 to abdomen -40)
      function buildTorsoYLevels() {
        const ys = [];
        // 12 rings: neck (+11.5 down to +2.0)
        for (let i = 0; i < 12; i++) ys.push(lerp(11.5, 2.0, i / 12));
        // 14 rings: trapezius & clavicle (+2.0 down to -3.5)
        for (let i = 0; i < 14; i++) ys.push(lerp(2.0, -3.5, i / 14));
        // 46 rings: dense chest / pectoral takeoff / NAC / IMF (-3.5 down to -26.0)
        for (let i = 0; i < 46; i++) ys.push(lerp(-3.5, -26.0, i / 46));
        // 20 rings: lower ribcage & natural abdomen (-26.0 down to -40.0)
        for (let i = 0; i < 20; i++) ys.push(lerp(-26.0, -40.0, i / 19));
        return ys;
      }
      const BASE_Y_LEVELS = buildTorsoYLevels();

      // Build unified indexed BufferGeometry once, then update positions/normals/colors in-place
      function createAnatomicalGeometry() {
        const torsoVertCount = TORSO_RINGS * TORSO_SEGS;
        const armVertCount = 2 * ARM_RINGS * ARM_SEGS;
        const totalVerts = torsoVertCount + armVertCount;

        const positions = new Float32Array(totalVerts * 3);
        const colors = new Float32Array(totalVerts * 3);
        const indices = [];

        // Torso quads -> triangles
        for (let r = 0; r < TORSO_RINGS - 1; r++) {
          for (let c = 0; c < TORSO_SEGS; c++) {
            const cNext = (c + 1) % TORSO_SEGS;
            const a = r * TORSO_SEGS + c;
            const b = r * TORSO_SEGS + cNext;
            const d = (r + 1) * TORSO_SEGS + c;
            const e = (r + 1) * TORSO_SEGS + cNext;
            indices.push(a, d, b);
            indices.push(b, d, e);
          }
        }

        // Left & Right arm stub tubes
        for (let side = 0; side < 2; side++) {
          const offset = torsoVertCount + side * ARM_RINGS * ARM_SEGS;
          for (let r = 0; r < ARM_RINGS - 1; r++) {
            for (let c = 0; c < ARM_SEGS; c++) {
              const cNext = (c + 1) % ARM_SEGS;
              const a = offset + r * ARM_SEGS + c;
              const b = offset + r * ARM_SEGS + cNext;
              const d = offset + (r + 1) * ARM_SEGS + c;
              const e = offset + (r + 1) * ARM_SEGS + cNext;
              if (side === 0) {
                indices.push(a, b, d);
                indices.push(b, e, d);
              } else {
                indices.push(a, d, b);
                indices.push(b, d, e);
              }
            }
          }
        }

        const geom = new THREE.BufferGeometry();
        geom.setAttribute('position', new THREE.BufferAttribute(positions, 3));
        geom.setAttribute('color', new THREE.BufferAttribute(colors, 3));
        geom.setIndex(indices);
        return { geom, torsoVertCount, totalVerts };
      }

      // Compute side-specific morph parameters (including L/R asymmetry & posture gravity)
      function getSideParams(sideSign, rig) {
        const isLeft = sideSign > 0;
        const volPct = state.linkLR ? 0 : (isLeft ? state.volDeltaL : state.volDeltaR);
        const imfMm = state.linkLR ? 0 : (isLeft ? state.imfDeltaL : state.imfDeltaR);
        const splayMm = state.linkLR ? 0 : (isLeft ? state.splayDeltaL : state.splayDeltaR);

        const volScale = Math.pow(1 + volPct / 100, 0.36);

        // Posture gravity modifiers
        let pGrav = 1.0, dropGrav = 0.0, splayGrav = 0.0, upFillGrav = 0.0;
        if (state.posture === 'forward45') {
          pGrav = 1.18;
          dropGrav = -1.1;
          splayGrav = -3.5;
          upFillGrav = -0.10;
        } else if (state.posture === 'supine') {
          pGrav = 0.72;
          dropGrav = 1.4;
          splayGrav = 11.0;
          upFillGrav = 0.12;
        }

        const imfBaseY = lerp(-24.8, -19.6, state.highSet) * rig.torsoScaleY + imfMm * 0.1 + dropGrav * 0.25;
        const fh = clamp(state.footprintHeight * Math.pow(volScale, 0.5), 8.5, 18.0);
        // Coupled superior root so y_sbb never exceeds clavicle line (-3.0 cm)
        const sbbY = Math.min(-3.2, imfBaseY + fh);
        const effFH = Math.max(7.5, sbbY - imfBaseY);

        const P = state.P * volScale * pGrav;
        const BW = state.BW * Math.pow(volScale, 0.65);
        const RW = clamp(state.rootWidth * Math.pow(volScale, 0.5), 7.5, BW * 1.05);
        const phiRad = (state.phi + splayGrav + splayMm * 0.45) * Math.PI / 180;
        const thetaRad = (state.theta + (state.posture === 'forward45' ? -10 : state.posture === 'supine' ? 8 : 0)) * Math.PI / 180;

        // Center X on ribcage
        const halfImd = state.imd * 0.5;
        const xc = sideSign * (halfImd + RW * 0.48 + splayMm * 0.08);
        // Apex Y determined by vertical ratio + lower pole fullness + posture
        const vFrac = state.nacV / 100; // 0.50 default
        const yc = sbbY - effFH * clamp(vFrac + (state.kappaLow - 0.45) * 0.14 - (thetaRad * 0.12), 0.32, 0.74) + dropGrav * 0.65;

        return {
          sideSign,
          P,
          BW,
          RW,
          imfY: imfBaseY,
          sbbY,
          effFH,
          xc,
          yc,
          phiRad,
          thetaRad,
          gamma: state.gamma,
          kappaLow: state.kappaLow,
          beta: clamp(state.beta + upFillGrav, 0.1, 1.0),
          superiorTaper: state.superiorTaper,
          medialTightness: state.medialTightness,
          lateralTail: state.lateralTail,
          upsMode: state.upsMode,
          volScale,
          dropGrav
        };
      }

      // Base ribcage surface evaluation at (yRaw, theta)
      function evalTorsoBase(yRaw, theta, rig) {
        const y = yRaw >= 0 ? yRaw * (rig.neckLen / 11.5) : yRaw * rig.torsoScaleY;
        const cosT = Math.cos(theta);
        const sinT = Math.sin(theta);

        // Width profile W(yRaw)
        const wPts = [
          [11.5, rig.neckRad * 0.96],
          [6.5,  rig.neckRad * 0.98],
          [2.5,  rig.neckRad * 1.18],
          [0.0,  rig.neckRad * 1.72],
          [-2.8, rig.shoulderHalfW * 0.92],
          [-5.5, rig.shoulderHalfW * 1.00],
          [-9.5, rig.ribHalfW * 1.07],
          [-14.5, rig.ribHalfW * 1.03],
          [-21.5, rig.ribHalfW * 0.98],
          [-26.5, lerp(rig.ribHalfW, rig.waistHalfW, 0.62)],
          [-31.5, rig.waistHalfW],
          [-36.5, lerp(rig.waistHalfW, rig.hipHalfW, 0.55)],
          [-40.0, rig.hipHalfW]
        ];
        const W = evalSpline(yRaw, wPts);

        // Anterior depth D_ant(yRaw)
        const dAntPts = [
          [11.5, rig.neckRad * 0.92],
          [3.5,  rig.neckRad * 0.94],
          [0.0,  rig.ribDepthAnt * 0.78],
          [-4.5, rig.ribDepthAnt * 0.95],
          [-12.0, rig.ribDepthAnt * 1.04],
          [-21.5, rig.ribDepthAnt * 0.98],
          [-27.5, rig.ribDepthAnt * lerp(0.84, 0.96, rig.abdomenSoftness)],
          [-33.5, rig.ribDepthAnt * lerp(0.86, 1.05, rig.abdomenSoftness)],
          [-40.0, rig.ribDepthAnt * lerp(0.90, 1.08, rig.abdomenSoftness)]
        ];
        const Dant = evalSpline(yRaw, dAntPts);

        // Posterior depth D_post(yRaw)
        const dPostPts = [
          [11.5, rig.neckRad * 0.96],
          [3.5,  rig.neckRad * 1.02],
          [0.0,  rig.ribDepthPost * 0.92],
          [-6.5, rig.ribDepthPost * 1.12],
          [-16.0, rig.ribDepthPost * 1.08],
          [-26.5, rig.ribDepthPost * 0.92],
          [-33.5, rig.ribDepthPost * 0.86],
          [-40.0, rig.ribDepthPost * 1.02]
        ];
        const Dpost = evalSpline(yRaw, dPostPts);

        // Physiological S-curve spine offset z_spine(yRaw)
        const zSpine =
          0.95 * Math.exp(-Math.pow((yRaw - 4.0) / 5.5, 2)) -
          1.25 * Math.exp(-Math.pow((yRaw + 11.0) / 8.5, 2)) +
          0.90 * Math.exp(-Math.pow((yRaw + 30.0) / 7.5, 2));

        // Subtle superelliptical cross-section (squarer shoulders/ribcage, rounder neck/waist)
        const cSq = 0.055 * smoothstep(2.0, -5.0, yRaw) * smoothstep(-36.0, -18.0, yRaw);
        let x = W * sinT * (1 + cSq * Math.pow(Math.sin(2 * theta), 2));
        let z = (cosT >= 0 ? Dant * Math.pow(cosT, 0.88) : -Dpost * Math.pow(-cosT, 0.92)) + zSpine;

        // 1. Suprasternal notch hollow & SCM neck ridges
        if (yRaw > -3.0 && cosT > 0.2) {
          const snHollow = -0.68 * Math.exp(-(x * x) / 2.2 - Math.pow(yRaw - 0.1, 2) / 1.4);
          const scmDist = Math.abs(Math.abs(x) - lerp(0.85, 3.6, clamp(yRaw / 10.5, 0, 1)));
          const scmRidge = 0.28 * rig.clavicleSharpness *
            Math.exp(-(scmDist * scmDist) / 0.9) *
            smoothstep(-0.3, 1.8, yRaw) * smoothstep(11.2, 8.0, yRaw);
          z += (snHollow + scmRidge) * smoothstep(0.2, 0.6, cosT);
        }

        // 2. Bilateral clavicle ridge & supraclavicular hollow
        if (yRaw < 3.5 && yRaw > -6.0 && cosT > 0.15) {
          const ax = Math.abs(x);
          const yClav = -0.9 + 0.12 * ax - 0.0038 * ax * ax;
          const clavBand = smoothstep(1.2, 3.0, ax) * smoothstep(rig.shoulderHalfW * 0.95, rig.shoulderHalfW * 0.72, ax);
          const clavRidge = 0.56 * rig.clavicleSharpness * clavBand * Math.exp(-Math.pow((yRaw - yClav) / 1.05, 2));
          const supraHollow = -0.42 * rig.clavicleSharpness * clavBand * Math.exp(-Math.pow((yRaw - (yClav + 1.8)) / 1.35, 2));
          z += (clavRidge + supraHollow) * smoothstep(0.15, 0.55, cosT);
        }

        // 3. Anterior sternal furrow & posterior paraspinal groove
        if (yRaw < -2.0 && yRaw > -25.0 && cosT > 0.5) {
          const sternalEnv = smoothstep(-2.0, -5.5, yRaw) * smoothstep(-25.0, -19.0, yRaw);
          z -= rig.sternalDepth * sternalEnv * Math.exp(-(x * x) / 3.4);
        }
        if (yRaw < -2.0 && cosT < -0.5) {
          const spineEnv = smoothstep(-1.5, -6.0, yRaw);
          z += 0.65 * spineEnv * Math.exp(-(x * x) / 3.8);
        }

        // 4. Axillary recess & anterior axillary fold (pectoralis tendon into shoulder)
        if (yRaw < -4.0 && yRaw > -17.0) {
          const latMask = Math.pow(Math.abs(sinT), 3.0);
          const axRecess = -1.25 * latMask * Math.exp(-Math.pow((yRaw + 12.2) / 2.4, 2));
          x += Math.sign(x) * axRecess * 0.72;
          // Anterior axillary fold sweeping diagonally into anterior humerus
          if (cosT > 0.1 && Math.abs(sinT) > 0.45) {
            const foldY = -9.2 + 0.25 * (Math.abs(x) - rig.ribHalfW * 0.65);
            const foldRidge = 0.52 * Math.exp(-Math.pow((yRaw - foldY) / 1.8, 2)) *
              smoothstep(0.45, 0.82, Math.abs(sinT)) * smoothstep(0.1, 0.55, cosT);
            z += foldRidge;
          }
        }

        // 5. Gentle costal arch flare & natural smooth abdomen (ZERO six-pack abs)
        if (yRaw < -20.0 && cosT > 0.2) {
          const costal = 0.24 * rig.clavicleSharpness *
            Math.exp(-Math.pow((yRaw + 24.5) / 2.4, 2)) *
            smoothstep(2.5, 6.5, Math.abs(x)) * smoothstep(13.0, 9.0, Math.abs(x));
          // Soft natural lower abdomen contour (subtle umbilical dimple at -34.5)
          const bellySoft = 0.45 * rig.abdomenSoftness *
            Math.exp(-Math.pow((yRaw + 34.0) / 5.8, 2)) *
            Math.exp(-(x * x) / (rig.waistHalfW * rig.waistHalfW * 0.75));
          const navel = -0.32 * Math.exp(-(x * x) / 0.85 - Math.pow((yRaw + 34.5) / 0.95, 2));
          z += (costal + bellySoft + navel) * smoothstep(0.2, 0.65, cosT);
        }

        return { x, y, z };
      }

      // Evaluate continuous C2 chest-wall displacement field for one side
      function evalBreastSide(x, y, z, sp) {
        const s = sp.sideSign;
        // Midline sternal guard (ensures smooth sternum even under strong L/R asymmetry)
        const sternalGuard = smoothstep(-0.8, 1.4, s * x - state.imd * 0.35);
        if (sternalGuard <= 0.0001) return { dx: 0, dy: 0, dz: 0, weight: 0 };

        // Normalized vertical coordinate relative to footprint [imfY .. sbbY]
        const hSpan = sp.effFH;
        const vNorm = (y - sp.imfY) / hSpan; // 0 at IMF, 1 at SBB
        if (vNorm < -0.25 || vNorm > 1.38) return { dx: 0, dy: 0, dz: 0, weight: 0 };

        // Horizontal half-width transitions smoothly from rootWidth at edges to BW at maximum fullness
        const vPeak = clamp((sp.yc - sp.imfY) / hSpan, 0.25, 0.65);
        const bwBlend = Math.exp(-Math.pow((vNorm - vPeak) / 0.38, 2));
        const effHalfW = lerp(sp.RW * 0.5, sp.BW * 0.5, bwBlend * 0.85);

        // Medial vs lateral asymmetry in horizontal span (medial tightness steepens inner wall)
        const dxRaw = x - sp.xc;
        const isMedial = (s * dxRaw) < 0;
        const medScale = isMedial ? lerp(1.05, 0.72, sp.medialTightness) : 1.08;
        const u = dxRaw / (effHalfW * medScale);
        const v = (y - sp.yc) / (y >= sp.yc ? Math.max(2.0, sp.sbbY - sp.yc) : Math.max(2.0, sp.yc - sp.imfY));

        const r2 = u * u + v * v;
        if (r2 > 2.25) return { dx: 0, dy: 0, dz: 0, weight: 0 };
        const r = Math.sqrt(r2);

        // Upper-pole pectoral takeoff vs lower-pole convexity (C1-smooth blend across y = sp.yc)
        let slopeExp = sp.superiorTaper;
        if (sp.upsMode === 'concave') slopeExp *= 1.18;
        else if (sp.upsMode === 'convex') slopeExp *= 0.72;
        const betaMod = lerp(1.22, 0.78, sp.beta);
        const upperProf = Math.exp(-1.55 * Math.pow(r, slopeExp * betaMod)) * smoothstep(1.38, 0.08, r);
        const pImf = lerp(1.12, 0.52, sp.kappaLow);
        const lowerProf = r < 1.08 ? Math.pow(Math.max(0, 1 - (r / 1.08) * (r / 1.08)), pImf) : 0;
        const poleBlend = smoothstep(-0.38, 0.38, v);
        const profile = lerp(lowerProf, upperProf, poleBlend);

        // Conus / torpedo taper modulation (gamma)
        const conusSharp = Math.pow(clamp(profile, 0, 1), lerp(0.75, 1.35, (sp.gamma - 1.1) / 1.9));
        let dz = sp.P * conusSharp;

        // Subtle inward IMF crease right along y = imfY (prevents self-intersection, seats cleanly on ribcage)
        if (Math.abs(u) < 1.12) {
          const imfBand = Math.exp(-Math.pow((y - sp.imfY) / 0.72, 2)) * smoothstep(1.12, 0.25, Math.abs(u));
          dz -= (0.28 + 0.35 * sp.kappaLow) * imfBand;
        }

        // Lateral Tail of Spence blending toward anterior axillary fold
        if (sp.lateralTail > 0.01 && s * dxRaw > 0 && y > sp.yc - 1.5) {
          const uTail = (s * dxRaw - effHalfW * 0.62) / (effHalfW * 0.65);
          const vTail = (y - (sp.yc + (sp.sbbY - sp.yc) * 0.55)) / 3.8;
          const rotU = uTail * 0.82 - vTail * 0.57;
          const rotV = uTail * 0.57 + vTail * 0.82;
          const tailLobe = Math.exp(-(rotU * rotU * 1.1 + rotV * rotV * 2.4));
          dz += sp.P * 0.22 * sp.lateralTail * tailLobe;
        }

        // Directional projection vector (lateral splay phi + sagittal pitch theta)
        const splayX = s * dz * Math.sin(sp.phiRad) * 0.65;
        const pitchY = dz * Math.sin(sp.thetaRad) * 0.30 - (sp.kappaLow * 0.65 * Math.pow(conusSharp, 1.3));

        // Guard application
        const finalZ = dz * sternalGuard;
        return {
          dx: splayX * sternalGuard,
          dy: pitchY * sternalGuard,
          dz: finalZ,
          weight: conusSharp * sternalGuard
        };
      }

      /* =====================================================================
       * 6. THREE.JS SCENE SETUP + CUSTOM TOUCH & MOUSE CAMERA CONTROLLER
       * ===================================================================== */
      const canvas = document.getElementById('gl-canvas');
      const viewportPane = document.getElementById('viewport-pane');

      const renderer = new THREE.WebGLRenderer({
        canvas: canvas,
        antialias: true,
        preserveDrawingBuffer: true,
        powerPreference: 'high-performance'
      });
      renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

      const scene = new THREE.Scene();
      scene.background = new THREE.Color(0x0f131a);

      const camera = new THREE.PerspectiveCamera(36, 1, 0.5, 400);

      // Studio 3-point clinical lighting
      const hemiLight = new THREE.HemisphereLight(0xdbeafe, 0x1e293b, 0.65);
      scene.add(hemiLight);

      const keyLight = new THREE.DirectionalLight(0xfff7ed, 0.92);
      keyLight.position.set(32, 38, 48);
      scene.add(keyLight);

      const fillLight = new THREE.DirectionalLight(0x93c5fd, 0.48);
      fillLight.position.set(-36, 12, 30);
      scene.add(fillLight);

      const rimLight = new THREE.DirectionalLight(0x38bdf8, 0.42);
      rimLight.position.set(0, 22, -45);
      scene.add(rimLight);

      // Anatomical mesh + wireframe overlay
      const { geom: torsoGeom, torsoVertCount, totalVerts } = createAnatomicalGeometry();

      const clayMat = new THREE.MeshStandardMaterial({
        vertexColors: true,
        roughness: 0.54,
        metalness: 0.04,
        side: THREE.DoubleSide
      });
      const torsoMesh = new THREE.Mesh(torsoGeom, clayMat);
      scene.add(torsoMesh);

      const wireMat = new THREE.MeshBasicMaterial({
        color: 0x38bdf8,
        wireframe: true,
        transparent: true,
        opacity: 0.22
      });
      const torsoWire = new THREE.Mesh(torsoGeom, wireMat);
      scene.add(torsoWire);

      // Clinical overlays group (NAC rings, pitch vectors, SN-N & N-IMF calipers, footprint borders)
      const overlayGroup = new THREE.Group();
      scene.add(overlayGroup);

      // Subtle reference grid floor far below torso
      const gridHelper = new THREE.GridHelper(64, 16, 0x263449, 0x182130);
      gridHelper.position.set(0, -45, 0);
      scene.add(gridHelper);

      /* =====================================================================
       * 7. MESH UPDATE, NAC SURFACE RELIEF, CURVATURE COLORING & TELEMETRY
       * ===================================================================== */
      function rebuildAnatomicalMesh() {
        const rig = getActiveRig();
        const spL = getSideParams(+1, rig);
        const spR = getSideParams(-1, rig);

        const pos = torsoGeom.attributes.position;
        const col = torsoGeom.attributes.color;

        // First pass: evaluate torso + continuous chest displacement
        const snBase = evalTorsoBase(0, 0, rig);
        telemetry.snPoint = { x: snBase.x, y: snBase.y, z: snBase.z };

        // Compute exact NAC surface anchor points (Lewin 40:60 lateral:medial, 50:50 vertical)
        function computeNacAnchor(sp) {
          const latFrac = (50 - state.nacH) / 100; // 40:60 => +0.10 lateral shift
          const xStart = sp.xc + sp.sideSign * (sp.BW * 0.5) * latFrac * 1.1;
          const yStart = sp.yc;
          // Estimate theta on torso cylinder
          const approxW = rig.ribHalfW;
          const sinT = clamp(xStart / Math.max(1, approxW), -0.88, 0.88);
          const theta = Math.asin(sinT);
          const yRaw = yStart / rig.torsoScaleY;
          const base = evalTorsoBase(yRaw, theta, rig);
          const d = evalBreastSide(base.x, base.y, base.z, sp);
          const px = base.x + d.dx;
          const py = base.y + d.dy;
          const pz = base.z + d.dz;

          // Pitch & lateral yaw unit normal
          const pitchRad = state.nacPitch * Math.PI / 180;
          const yawRad = sp.sideSign * (sp.phiRad * 0.85 + latFrac * 0.35);
          const ny = Math.sin(pitchRad);
          const horiz = Math.cos(pitchRad);
          const nx = Math.sin(yawRad) * horiz;
          const nz = Math.cos(yawRad) * horiz;
          return { x: px, y: py, z: pz, nx, ny, nz };
        }

        const nacL = computeNacAnchor(spL);
        const nacR = computeNacAnchor(spR);
        telemetry.nacL = nacL;
        telemetry.nacR = nacR;

        // Compute IMF surface points directly below NAC
        function computeImfAnchor(sp, nac) {
          const sinT = clamp(nac.x / Math.max(1, rig.ribHalfW), -0.88, 0.88);
          const base = evalTorsoBase(sp.imfY / rig.torsoScaleY, Math.asin(sinT), rig);
          return { x: base.x, y: base.y, z: base.z };
        }
        telemetry.imfL = computeImfAnchor(spL, nacL);
        telemetry.imfR = computeImfAnchor(spR, nacR);

        const areolaRadCm = (state.nacAD * 0.1) * 0.5;
        const nippleRadCm = (state.nacND * 0.1) * 0.5;
        const nippleProjCm = state.nacNP * 0.1;

        // Numerical integration accumulators for volume & Mallucci 2D vs 3D
        let volLeftUpper = 0, volLeftLower = 0;
        let volRightUpper = 0, volRightLower = 0;
        let lowestContourYL = spL.imfY;
        let lowestContourYR = spR.imfY;

        // Evaluate torso vertices
        for (let r = 0; r < TORSO_RINGS; r++) {
          const yRaw = BASE_Y_LEVELS[r];
          const dyRing = r < TORSO_RINGS - 1 ? Math.abs(BASE_Y_LEVELS[r] - BASE_Y_LEVELS[r + 1]) * rig.torsoScaleY : 0.6;
          for (let c = 0; c < TORSO_SEGS; c++) {
            const idx = r * TORSO_SEGS + c;
            const theta = (c / TORSO_SEGS) * Math.PI * 2;
            const b = evalTorsoBase(yRaw, theta, rig);
            let x = b.x, y = b.y, z = b.z;
            let dispWeight = 0;

            if (Math.cos(theta) > -0.15 && yRaw < -1.0 && yRaw > -32.0) {
              const dL = evalBreastSide(x, y, z, spL);
              const dR = evalBreastSide(x, y, z, spR);
              x += dL.dx + dR.dx;
              y += dL.dy + dR.dy;
              z += dL.dz + dR.dz;
              dispWeight = Math.max(dL.weight, dR.weight);

              // Volume element integration (approximate dA * dz in cm^3)
              const dArc = (2 * Math.PI * rig.ribHalfW) / TORSO_SEGS;
              const dVolL = Math.max(0, dL.dz) * dArc * dyRing;
              const dVolR = Math.max(0, dR.dz) * dArc * dyRing;
              if (dL.dz > 0.05) {
                if (y >= nacL.y) volLeftUpper += dVolL; else volLeftLower += dVolL;
                if (dL.dz > 0.35 && y < lowestContourYL) lowestContourYL = y;
              }
              if (dR.dz > 0.05) {
                if (y >= nacR.y) volRightUpper += dVolR; else volRightLower += dVolR;
                if (dR.dz > 0.35 && y < lowestContourYR) lowestContourYR = y;
              }
            }

            // Subtle geometric NAC surface relief (areola plateau + smooth papilla apex)
            let nacTint = 0;
            if (Math.cos(theta) > 0.25) {
              const checkNac = (nac) => {
                const dx = x - nac.x, dy = y - nac.y, dz = z - nac.z;
                const dist = Math.sqrt(dx * dx + dy * dy + dz * dz);
                if (dist < areolaRadCm * 1.15) {
                  const areolaEnv = smoothstep(areolaRadCm * 1.12, areolaRadCm * 0.72, dist);
                  const papEnv = dist < nippleRadCm * 1.45 ? Math.cos(clamp(dist / (nippleRadCm * 1.45), 0, 1) * Math.PI * 0.5) : 0;
                  const relief = 0.09 * areolaEnv + (nippleProjCm * 0.42) * Math.pow(papEnv, 1.5);
                  x += nac.nx * relief;
                  y += nac.ny * relief;
                  z += nac.nz * relief;
                  nacTint = Math.max(nacTint, areolaEnv * 0.55 + papEnv * 0.45);
                }
              };
              checkNac(nacL);
              checkNac(nacR);
            }

            pos.setXYZ(idx, x, y, z);

            // Vertex colors: clinical clay OR curvature heatmap
            if (state.renderMode === 'curvature') {
              // Map displacement + curvature intensity to blue -> cyan -> emerald -> amber -> rose
              const kVal = clamp(dispWeight * 1.05 + nacTint * 0.35, 0, 1);
              let cr, cg, cb;
              if (kVal < 0.33) {
                const t = kVal / 0.33;
                cr = lerp(0.14, 0.10, t); cg = lerp(0.28, 0.68, t); cb = lerp(0.58, 0.85, t);
              } else if (kVal < 0.66) {
                const t = (kVal - 0.33) / 0.33;
                cr = lerp(0.10, 0.92, t); cg = lerp(0.68, 0.78, t); cb = lerp(0.85, 0.22, t);
              } else {
                const t = (kVal - 0.66) / 0.34;
                cr = lerp(0.92, 0.95, t); cg = lerp(0.78, 0.28, t); cb = lerp(0.22, 0.38, t);
              }
              col.setXYZ(idx, cr, cg, cb);
            } else {
              // Clean neutral clinical studio clay (subtle warm-ivory mannequin tint + subtle NAC shading)
              const baseR = lerp(0.76, 0.72, state.rigBlend);
              const baseG = lerp(0.73, 0.68, state.rigBlend);
              const baseB = lerp(0.72, 0.66, state.rigBlend);
              col.setXYZ(
                idx,
                lerp(baseR, 0.62, nacTint * 0.55),
                lerp(baseG, 0.52, nacTint * 0.55),
                lerp(baseB, 0.54, nacTint * 0.55)
              );
            }
          }
        }

        // Second pass: Continuous Deltoid Caps + Short Upper-Arm Stubs (20° A-pose)
        const armAngle = 20 * Math.PI / 180;
        for (let side = 0; side < 2; side++) {
          const s = side === 0 ? 1 : -1;
          const offset = torsoVertCount + side * ARM_RINGS * ARM_SEGS;
          const shoulderY = -5.0 * rig.torsoScaleY;
          const shoulderX = s * (rig.shoulderHalfW * 0.88);
          const shoulderZ = -0.5;

          for (let r = 0; r < ARM_RINGS; r++) {
            const t = r / (ARM_RINGS - 1); // 0 = deltoid cap inset, 1 = distal upper-arm stub
            const axialDist = t * rig.armLength;
            // Centerline along 20° abduction
            const cx = shoulderX + s * (Math.sin(armAngle) * axialDist + (1 - t) * 0.4);
            const cy = shoulderY - Math.cos(armAngle) * axialDist + (1 - smoothstep(0, 0.35, t)) * 1.1;
            const cz = shoulderZ - 0.35 * Math.sin(t * Math.PI);

            // Deltoid swell tapering cleanly into upper arm & closing gently at distal cap
            const deltoidSwell = 1 + 0.32 * Math.exp(-Math.pow((t - 0.18) / 0.22, 2));
            const distalCap = t > 0.92 ? Math.cos(((t - 0.92) / 0.08) * Math.PI * 0.46) : 1.0;
            const rad = rig.armRadius * lerp(1.02, 0.78, t) * deltoidSwell * distalCap;

            for (let c = 0; c < ARM_SEGS; c++) {
              const idx = offset + r * ARM_SEGS + c;
              const ang = (c / ARM_SEGS) * Math.PI * 2;
              // Local frame perpendicular to 20° arm axis
              const ux = Math.cos(armAngle) * s;
              const uy = Math.sin(armAngle);
              const lx = Math.cos(ang) * rad;
              const lz = Math.sin(ang) * rad * 0.94;

              // Blend proximal rings inward to seat seamlessly inside the torso deltoid/axilla
              const proxTuck = (1 - smoothstep(0, 0.28, t)) * (Math.cos(ang) < 0 ? 1.35 : 0.65);
              const px = cx + ux * lx - s * proxTuck * 1.8;
              const py = cy + uy * lx;
              const pz = cz + lz;

              pos.setXYZ(idx, px, py, pz);

              if (state.renderMode === 'curvature') {
                col.setXYZ(idx, 0.16, 0.32, 0.56);
              } else {
                const baseR = lerp(0.75, 0.71, state.rigBlend);
                const baseG = lerp(0.72, 0.67, state.rigBlend);
                const baseB = lerp(0.71, 0.65, state.rigBlend);
                col.setXYZ(idx, baseR, baseG, baseB);
              }
            }
          }
        }

        pos.needsUpdate = true;
        col.needsUpdate = true;
        torsoGeom.computeVertexNormals();

        // Update derived clinical telemetry
        const sn = telemetry.snPoint;
        const dxSN = nacL.x - sn.x, dySN = nacL.y - sn.y, dzSN = nacL.z - sn.z;
        const chordL = Math.sqrt(dxSN * dxSN + dySN * dySN + dzSN * dzSN);
        const geoL = chordL * (1.03 + 0.012 * (spL.P / 6.5));

        const dxNI = nacL.x - telemetry.imfL.x, dyNI = nacL.y - telemetry.imfL.y, dzNI = nacL.z - telemetry.imfL.z;
        const nImfArc = Math.sqrt(dxNI * dxNI + dyNI * dyNI + dzNI * dzNI) * 1.08;

        // Mallucci 2D linear pole height ratio (above vs below horizontal nipple meridian)
        const upper2D = Math.max(0.5, spL.sbbY - nacL.y);
        const lower2D = Math.max(0.5, nacL.y - lowestContourYL);
        const mUp = Math.round((upper2D / (upper2D + lower2D)) * 100);
        const mLo = 100 - mUp;

        // 3D volumetric split (above vs below nipple plane)
        const totVolL = Math.max(10, volLeftUpper + volLeftLower);
        const totVolR = Math.max(10, volRightUpper + volRightLower);
        const vUp = Math.round((volLeftUpper / totVolL) * 100);
        const vLo = 100 - vUp;

        // Deterministic Regnault ptosis grade
        let regnault = 'Grade 0';
        if (nacL.y <= lowestContourYL + 0.7 && nacL.y < spL.imfY - 1.0) {
          regnault = 'Grade III';
        } else if (nacL.y < spL.imfY - 1.0) {
          regnault = 'Grade II';
        } else if (nacL.y <= spL.imfY + 0.4) {
          regnault = 'Grade I';
        } else if (lowestContourYL < spL.imfY - 1.4 && nImfArc > 7.5) {
          regnault = 'Pseudoptosis';
        }

        telemetry.snToNippleChordCm = chordL;
        telemetry.snToNippleGeoCm = geoL;
        telemetry.nToImfCm = nImfArc;
        telemetry.superiorRootYCm = spL.sbbY;
        telemetry.imfYCm = spL.imfY;
        telemetry.mallucciUpperPct = mUp;
        telemetry.mallucciLowerPct = mLo;
        telemetry.volUpperPct = vUp;
        telemetry.volLowerPct = vLo;
        telemetry.regnaultGrade = regnault;
        telemetry.estVolLeftCc = Math.round(totVolL);
        telemetry.estVolRightCc = Math.round(totVolR);
        telemetry.estVolMeanCc = Math.round((totVolL + totVolR) * 0.5);
        telemetry.nmlCm = Math.abs(nacL.x);
        telemetry.adBwRatio = (state.nacAD * 0.1) / Math.max(1, state.BW);

        rebuildClinicalOverlays(spL, spR, rig);
        updateTelemetryDOM();
      }

      /* =====================================================================
       * 8. CLINICAL OVERLAYS (NAC RINGS, PITCH VECTORS, CALIPERS, FOOTPRINT)
       * ===================================================================== */
      function clearGroup(group) {
        while (group.children.length > 0) {
          const child = group.children.pop();
          if (child.geometry) child.geometry.dispose();
          if (child.material) child.material.dispose();
        }
      }

      function makeLine(points, colorHex, opacity) {
        const g = new THREE.BufferGeometry().setFromPoints(points);
        const m = new THREE.LineBasicMaterial({ color: colorHex, transparent: true, opacity: opacity || 0.9 });
        return new THREE.Line(g, m);
      }

      function rebuildClinicalOverlays(spL, spR, rig) {
        clearGroup(overlayGroup);

        const sides = [
          { sp: spL, nac: telemetry.nacL, imf: telemetry.imfL },
          { sp: spR, nac: telemetry.nacR, imf: telemetry.imfR }
        ];

        // 1. NAC Areola Rings & Pitch Vector Axes
        if (state.showNacRings) {
          const areolaR = (state.nacAD * 0.1) * 0.5;
          const nippleR = (state.nacND * 0.1) * 0.5;
          sides.forEach(({ nac }) => {
            const nVec = new THREE.Vector3(nac.nx, nac.ny, nac.nz).normalize();
            const upRef = new THREE.Vector3(0, 1, 0);
            const t1 = new THREE.Vector3().crossVectors(upRef, nVec).normalize();
            const t2 = new THREE.Vector3().crossVectors(nVec, t1).normalize();
            const center = new THREE.Vector3(nac.x, nac.y, nac.z).addScaledVector(nVec, 0.22);

            // Areola ring
            const ringPts = [];
            for (let i = 0; i <= 36; i++) {
              const a = (i / 36) * Math.PI * 2;
              const p = center.clone()
                .addScaledVector(t1, Math.cos(a) * areolaR)
                .addScaledVector(t2, Math.sin(a) * areolaR);
              ringPts.push(p);
            }
            overlayGroup.add(makeLine(ringPts, 0x38bdf8, 0.9));

            // Nipple ring
            const nipPts = [];
            for (let i = 0; i <= 24; i++) {
              const a = (i / 24) * Math.PI * 2;
              const p = center.clone()
                .addScaledVector(nVec, state.nacNP * 0.04)
                .addScaledVector(t1, Math.cos(a) * nippleR)
                .addScaledVector(t2, Math.sin(a) * nippleR);
              nipPts.push(p);
            }
            overlayGroup.add(makeLine(nipPts, 0xfbbf24, 0.95));

            // Sagittal pitch vector axis
            const vecTip = center.clone().addScaledVector(nVec, 3.6);
            overlayGroup.add(makeLine([center, vecTip], 0xfbbf24, 0.95));
          });
        }

        // 2. SN-N & N-IMF Calipers
        if (state.showCalipers) {
          const snP = new THREE.Vector3(telemetry.snPoint.x, telemetry.snPoint.y, telemetry.snPoint.z + 0.35);
          sides.forEach(({ nac, imf }) => {
            const nacP = new THREE.Vector3(nac.x, nac.y, nac.z + 0.45);
            const imfP = new THREE.Vector3(imf.x, imf.y, imf.z + 0.45);
            overlayGroup.add(makeLine([snP, nacP], 0x34d399, 0.72));
            overlayGroup.add(makeLine([nacP, imfP], 0xf472b6, 0.78));
          });
        }

        // 3. Footprint Border & IMF Curve
        if (state.showFootprint) {
          sides.forEach(({ sp }) => {
            const fpPts = [];
            for (let i = 0; i <= 40; i++) {
              const a = (i / 40) * Math.PI * 2;
              const x = sp.xc + Math.cos(a) * (sp.RW * 0.5);
              const y = lerp(sp.imfY, sp.sbbY, 0.5 + 0.5 * Math.sin(a));
              const sinT = clamp(x / Math.max(1, rig.ribHalfW), -0.9, 0.9);
              const b = evalTorsoBase(y / rig.torsoScaleY, Math.asin(sinT), rig);
              fpPts.push(new THREE.Vector3(b.x, b.y, b.z + 0.25));
            }
            overlayGroup.add(makeLine(fpPts, 0xa78bfa, 0.85));
          });
        }
      }

      /* =====================================================================
       * 9. CUSTOM ZERO-CDN TOUCH + MOUSE ORBIT / PINCH-ZOOM / PAN CONTROLLER
       * ===================================================================== */
      const camState = {
        theta: 0.0,       // horizontal azimuth (rad)
        phi: 1.52,        // polar angle from +Y (rad)
        radius: 66.0,     // distance in cm
        targetX: 0.0,
        targetY: -16.5,   // centered on upper torso
        targetZ: 0.0,
        // Smoothed actuals
        curTheta: 0.0,
        curPhi: 1.52,
        curRadius: 66.0,
        curTargetX: 0.0,
        curTargetY: -16.5,
        curTargetZ: 0.0
      };

      const VIEW_PRESETS = [
        { name: 'FRONT',   theta: 0.0,    phi: 1.52, radius: 66, targetY: -16.5 },
        { name: '3/4-L',   theta: 0.62,   phi: 1.50, radius: 64, targetY: -16.5 },
        { name: '3/4-R',   theta: -0.62,  phi: 1.50, radius: 64, targetY: -16.5 },
        { name: 'PROFILE', theta: 1.55,   phi: 1.52, radius: 62, targetY: -16.5 },
        { name: 'ABOVE',   theta: 0.0,    phi: 0.68, radius: 64, targetY: -15.0 },
        { name: 'BELOW',   theta: 0.0,    phi: 2.18, radius: 64, targetY: -18.5 }
      ];
      let viewPresetIdx = 0;

      function applyCameraPreset(idx) {
        viewPresetIdx = idx % VIEW_PRESETS.length;
        const vp = VIEW_PRESETS[viewPresetIdx];
        camState.theta = vp.theta;
        camState.phi = vp.phi;
        camState.radius = vp.radius;
        camState.targetX = 0;
        camState.targetY = vp.targetY;
        camState.targetZ = 0;
        updateViewPill();
      }

      function updateViewPill() {
        const el = document.getElementById('view-indicator');
        if (el) el.textContent = VIEW_PRESETS[viewPresetIdx].name + ' · ' + totalVerts.toLocaleString() + 'V';
      }

      // Pointer & multi-touch state
      let isDragging = false;
      let dragMode = 'rotate'; // rotate | pan
      let lastX = 0, lastY = 0;
      let pinchDist = 0, pinchMidY = 0;

      canvas.addEventListener('mousedown', (e) => {
        isDragging = true;
        dragMode = (e.button === 2 || e.shiftKey) ? 'pan' : 'rotate';
        lastX = e.clientX;
        lastY = e.clientY;
      });
      canvas.addEventListener('contextmenu', (e) => e.preventDefault());
      window.addEventListener('mousemove', (e) => {
        if (!isDragging) return;
        const dx = e.clientX - lastX;
        const dy = e.clientY - lastY;
        lastX = e.clientX;
        lastY = e.clientY;
        if (dragMode === 'rotate') {
          camState.theta -= dx * 0.0085;
          camState.phi = clamp(camState.phi - dy * 0.0085, 0.25, 2.75);
        } else {
          camState.targetY = clamp(camState.targetY + dy * 0.12, -36, 6);
          camState.targetX = clamp(camState.targetX - dx * 0.08, -18, 18);
        }
      });
      window.addEventListener('mouseup', () => { isDragging = false; });

      canvas.addEventListener('wheel', (e) => {
        e.preventDefault();
        camState.radius = clamp(camState.radius * (1 + e.deltaY * 0.001), 24, 135);
      }, { passive: false });

      // Touch gestures: 1-finger rotate, 2-finger pinch-zoom + vertical pan
      canvas.addEventListener('touchstart', (e) => {
        if (e.touches.length === 1) {
          isDragging = true;
          dragMode = 'rotate';
          lastX = e.touches[0].clientX;
          lastY = e.touches[0].clientY;
        } else if (e.touches.length === 2) {
          isDragging = false;
          const t0 = e.touches[0], t1 = e.touches[1];
          pinchDist = Math.hypot(t1.clientX - t0.clientX, t1.clientY - t0.clientY);
          pinchMidY = (t0.clientY + t1.clientY) * 0.5;
        }
      }, { passive: true });

      canvas.addEventListener('touchmove', (e) => {
        e.preventDefault();
        if (e.touches.length === 1 && isDragging) {
          const dx = e.touches[0].clientX - lastX;
          const dy = e.touches[0].clientY - lastY;
          lastX = e.touches[0].clientX;
          lastY = e.touches[0].clientY;
          camState.theta -= dx * 0.0095;
          camState.phi = clamp(camState.phi - dy * 0.0095, 0.25, 2.75);
        } else if (e.touches.length === 2) {
          const t0 = e.touches[0], t1 = e.touches[1];
          const newDist = Math.hypot(t1.clientX - t0.clientX, t1.clientY - t0.clientY);
          const newMidY = (t0.clientY + t1.clientY) * 0.5;
          if (pinchDist > 4) {
            const ratio = pinchDist / Math.max(4, newDist);
            camState.radius = clamp(camState.radius * ratio, 24, 135);
          }
          const dyMid = newMidY - pinchMidY;
          camState.targetY = clamp(camState.targetY + dyMid * 0.14, -36, 6);
          pinchDist = newDist;
          pinchMidY = newMidY;
        }
      }, { passive: false });

      canvas.addEventListener('touchend', () => { isDragging = false; pinchDist = 0; });

      function resizeViewport() {
        const w = viewportPane.clientWidth || 320;
        const h = viewportPane.clientHeight || 320;
        renderer.setSize(w, h, false);
        camera.aspect = w / h;
        camera.updateProjectionMatrix();
      }
      window.addEventListener('resize', resizeViewport);

      function animate() {
        requestAnimationFrame(animate);
        const damp = 0.14;
        camState.curTheta += (camState.theta - camState.curTheta) * damp;
        camState.curPhi += (camState.phi - camState.curPhi) * damp;
        camState.curRadius += (camState.radius - camState.curRadius) * damp;
        camState.curTargetX += (camState.targetX - camState.curTargetX) * damp;
        camState.curTargetY += (camState.targetY - camState.curTargetY) * damp;
        camState.curTargetZ += (camState.targetZ - camState.curTargetZ) * damp;

        const sinPhi = Math.sin(camState.curPhi);
        camera.position.set(
          camState.curTargetX + camState.curRadius * sinPhi * Math.sin(camState.curTheta),
          camState.curTargetY + camState.curRadius * Math.cos(camState.curPhi),
          camState.curTargetZ + camState.curRadius * sinPhi * Math.cos(camState.curTheta)
        );
        camera.lookAt(camState.curTargetX, camState.curTargetY, camState.curTargetZ);
        renderer.render(scene, camera);
      }

      /* =====================================================================
       * 10. RENDER MODES, BACKDROPS & UI SYNC
       * ===================================================================== */
      function applyRenderMode() {
        if (state.renderMode === 'wire') {
          torsoMesh.visible = false;
          torsoWire.visible = true;
          wireMat.opacity = 0.82;
          wireMat.color.setHex(state.bgMode === 'light' ? 0x0369a1 : 0x38bdf8);
        } else if (state.renderMode === 'clay') {
          torsoMesh.visible = true;
          torsoWire.visible = false;
        } else if (state.renderMode === 'hybrid') {
          torsoMesh.visible = true;
          torsoWire.visible = true;
          wireMat.opacity = 0.20;
          wireMat.color.setHex(state.bgMode === 'light' ? 0x1e293b : 0x38bdf8);
        } else if (state.renderMode === 'curvature') {
          torsoMesh.visible = true;
          torsoWire.visible = true;
          wireMat.opacity = 0.12;
          wireMat.color.setHex(0xffffff);
        }
        document.querySelectorAll('.render-btn').forEach((b) => {
          b.classList.toggle('active', b.dataset.render === state.renderMode);
        });
        rebuildAnatomicalMesh();
      }

      function applyBackdropMode() {
        if (state.bgMode === 'dark') {
          scene.background.setHex(0x0f131a);
          viewportPane.style.background = '#0f131a';
          gridHelper.visible = true;
        } else if (state.bgMode === 'neutral') {
          scene.background.setHex(0x808080);
          viewportPane.style.background = '#808080';
          gridHelper.visible = false;
        } else {
          scene.background.setHex(0xf4f5f7);
          viewportPane.style.background = '#f4f5f7';
          gridHelper.visible = false;
        }
        document.querySelectorAll('.bg-btn').forEach((b) => {
          b.classList.toggle('active', b.dataset.bg === state.bgMode);
        });
        applyRenderMode();
      }

      function applyTerminology() {
        const dict = I18N[state.termMode] || I18N.plain;
        document.querySelectorAll('[data-i18n]').forEach((el) => {
          const k = el.getAttribute('data-i18n');
          if (dict[k]) el.textContent = dict[k];
        });
        document.getElementById('btn-term-plain').classList.toggle('active', state.termMode === 'plain');
        document.getElementById('btn-term-med').classList.toggle('active', state.termMode === 'medical');
      }

      function updateTelemetryDOM() {
        document.getElementById('tele-snn').textContent = telemetry.snToNippleChordCm.toFixed(1) + ' cm';
        document.getElementById('tele-nimf').textContent = telemetry.nToImfCm.toFixed(1) + ' cm';
        document.getElementById('tele-mallucci').textContent =
          telemetry.mallucciUpperPct + ':' + telemetry.mallucciLowerPct + ' / ' +
          telemetry.volUpperPct + ':' + telemetry.volLowerPct;

        const regEl = document.getElementById('tele-regnault');
        regEl.textContent = telemetry.regnaultGrade;
        regEl.className = 'tele-val ' + (telemetry.regnaultGrade === 'Grade 0' ? 'good' : 'warn');

        const volText = state.linkLR
          ? telemetry.estVolMeanCc + ' cc'
          : 'L ' + telemetry.estVolLeftCc + ' / R ' + telemetry.estVolRightCc + ' cc';
        document.getElementById('tele-vol').textContent = volText;

        document.getElementById('read-snSbb').textContent = Math.abs(telemetry.superiorRootYCm).toFixed(1) + ' cm';
        document.getElementById('read-adBw').textContent =
          telemetry.adBwRatio.toFixed(2) + ' (' + Math.round(telemetry.adBwRatio * 100) + '%)';
        document.getElementById('read-nml').textContent = telemetry.nmlCm.toFixed(1) + ' cm';
        document.getElementById('read-snNGeo').textContent = telemetry.snToNippleGeoCm.toFixed(1) + ' cm';
      }

      function syncAllControlsFromState() {
        const setSlider = (id, val, fmt) => {
          const inp = document.getElementById('ctrl-' + id);
          const lbl = document.getElementById('val-' + id);
          if (inp) inp.value = val;
          if (lbl) lbl.textContent = fmt(val);
        };

        setSlider('rigBlend', state.rigBlend, (v) => {
          const pct = Math.round(v * 100);
          return pct === 0 ? '0% (Bunny)' : pct === 100 ? '100% (Olivia)' : pct + '% Blend';
        });
        document.getElementById('lbl-rig-summary').textContent =
          state.rigBlend < 0.35 ? '6\'1" Willowy (-30%)' :
          state.rigBlend > 0.65 ? '5\'10" Athletic (+20%)' : 'Blended Frame';
        document.getElementById('btn-frame-bunny').classList.toggle('active', state.rigBlend < 0.5);
        document.getElementById('btn-frame-olivia').classList.toggle('active', state.rigBlend >= 0.5);

        setSlider('footprintHeight', state.footprintHeight, (v) => Number(v).toFixed(1) + ' cm');
        setSlider('highSet', state.highSet, (v) => Number(v).toFixed(2));
        setSlider('rootWidth', state.rootWidth, (v) => Number(v).toFixed(1) + ' cm');
        setSlider('superiorTaper', state.superiorTaper, (v) => Number(v).toFixed(2));
        setSlider('medialTightness', state.medialTightness, (v) => Number(v).toFixed(2));
        setSlider('imd', state.imd, (v) => Number(v).toFixed(1) + ' cm');
        setSlider('lateralTail', state.lateralTail, (v) => Number(v).toFixed(2));

        setSlider('P', state.P, (v) => Number(v).toFixed(1) + ' cm');
        setSlider('BW', state.BW, (v) => Number(v).toFixed(1) + ' cm');
        setSlider('gamma', state.gamma, (v) => Number(v).toFixed(2));
        setSlider('phi', state.phi, (v) => Math.round(v) + '°');
        setSlider('theta', state.theta, (v) => (v > 0 ? '+' : '') + Math.round(v) + '°');
        setSlider('kappaLow', state.kappaLow, (v) => Number(v).toFixed(2));
        setSlider('beta', state.beta, (v) => Number(v).toFixed(2));

        setSlider('nacAD', state.nacAD, (v) => Math.round(v) + ' mm');
        setSlider('nacND', state.nacND, (v) => Number(v).toFixed(1) + ' mm');
        setSlider('nacNP', state.nacNP, (v) => Number(v).toFixed(1) + ' mm');
        setSlider('nacH', state.nacH, (v) => Math.round(v) + ':' + (100 - Math.round(v)));
        setSlider('nacV', state.nacV, (v) => Math.round(v) + ':' + (100 - Math.round(v)));
        setSlider('nacPitch', state.nacPitch, (v) => (v > 0 ? '+' : '') + Math.round(v) + '°');

        setSlider('volDeltaL', state.volDeltaL, (v) => (v > 0 ? '+' : '') + Math.round(v) + '%');
        setSlider('imfDeltaL', state.imfDeltaL, (v) => (v > 0 ? '+' : '') + Math.round(v) + ' mm');
        setSlider('splayDeltaL', state.splayDeltaL, (v) => (v > 0 ? '+' : '') + Math.round(v) + ' mm');
        setSlider('volDeltaR', state.volDeltaR, (v) => (v > 0 ? '+' : '') + Math.round(v) + '%');
        setSlider('imfDeltaR', state.imfDeltaR, (v) => (v > 0 ? '+' : '') + Math.round(v) + ' mm');
        setSlider('splayDeltaR', state.splayDeltaR, (v) => (v > 0 ? '+' : '') + Math.round(v) + ' mm');

        document.getElementById('ctrl-linkLR').checked = state.linkLR;
        const asymBox = document.getElementById('asym-controls');
        if (state.linkLR) {
          asymBox.classList.add('opacity-45', 'pointer-events-none');
        } else {
          asymBox.classList.remove('opacity-45', 'pointer-events-none');
        }

        document.querySelectorAll('.ups-btn').forEach((b) => {
          b.classList.toggle('active', b.dataset.ups === state.upsMode);
        });
        document.querySelectorAll('.posture-btn').forEach((b) => {
          b.classList.toggle('active', b.dataset.posture === state.posture);
        });
        document.querySelectorAll('.preset-btn').forEach((b) => {
          b.classList.toggle('active', b.dataset.preset === state.presetId);
        });
        document.getElementById('ctrl-showNacRings').checked = state.showNacRings;
        document.getElementById('ctrl-showCalipers').checked = state.showCalipers;
        document.getElementById('ctrl-showFootprint').checked = state.showFootprint;
      }

      /* =====================================================================
       * 11. SHARED SCHEMA SERIALIZATION (`bay46.morphometry.cad.v3`)
       * ===================================================================== */
      function buildExportJSON() {
        const rig = getActiveRig();
        const upsConcavity = state.upsMode === 'concave' ? -0.22 : state.upsMode === 'linear' ? 0.0 : 0.22;
        return {
          schema_version: 'bay46.morphometry.cad.v3',
          preset_id: state.presetId,
          units: 'mm',
          asymmetry_mode: state.linkLR ? 'symmetric' : 'independent_LR',
          terminology_mode: state.termMode,
          base_frame: {
            profile: state.rigBlend < 0.5 ? 'bunny_willowy_minus30' : 'olivia_athletic_plus20',
            rig_blend: Number(state.rigBlend.toFixed(3)),
            posture: state.posture
          },
          thorax: {
            sternal_notch_y: 0.0,
            chest_width: Number((rig.ribHalfW * 20).toFixed(1)),
            chest_depth: Number(((rig.ribDepthAnt + rig.ribDepthPost) * 10).toFixed(1)),
            imf_y_anchor: Number((telemetry.imfYCm * 10).toFixed(1)),
            medial_gap_min: Number((state.imd * 10).toFixed(1))
          },
          attachment_footprint: {
            footprint_height: Number((state.footprintHeight * 10).toFixed(1)),
            root_width_at_chest_wall: Number((state.rootWidth * 10).toFixed(1)),
            max_base_width: Number((state.BW * 10).toFixed(1)),
            superior_taper_exponent: Number(state.superiorTaper.toFixed(2)),
            medial_cleavage_tightness: Number(state.medialTightness.toFixed(2)),
            lateral_extension_angle_deg: Number(state.phi.toFixed(1)),
            lateral_axillary_tail_blend: Number(state.lateralTail.toFixed(2))
          },
          conus_shape: {
            projection_max: Number((state.P * 10).toFixed(1)),
            torpedo_taper_gamma: Number(state.gamma.toFixed(2)),
            mound_pitch_theta_deg: Number(state.theta.toFixed(1)),
            upper_pole_slope_profile: state.upsMode,
            upper_pole_concavity: upsConcavity,
            upper_pole_beta: Number(state.beta.toFixed(2)),
            lower_pole_convexity: Number(state.kappaLow.toFixed(2)),
            high_set_anchor: Number(state.highSet.toFixed(2))
          },
          nac: {
            horizontal_ratio_lateral: Number((1 - state.nacH / 100).toFixed(2)),
            horizontal_ratio_label: state.nacH + ':' + (100 - state.nacH),
            vertical_ratio_from_top: Number((state.nacV / 100).toFixed(2)),
            areola_diameter: Number(state.nacAD.toFixed(1)),
            nipple_diameter: Number(state.nacND.toFixed(1)),
            nipple_projection: Number(state.nacNP.toFixed(1)),
            tilt_pitch_deg: Number(state.nacPitch.toFixed(1)),
            tilt_yaw_deg: Number((state.phi * 0.65).toFixed(1))
          },
          bilateral_asymmetry_delta: {
            enabled: !state.linkLR,
            left: { vol_pct: state.volDeltaL, imf_mm: state.imfDeltaL, nml_splay_mm: state.splayDeltaL },
            right: { vol_pct: state.volDeltaR, imf_mm: state.imfDeltaR, nml_splay_mm: state.splayDeltaR }
          },
          right_side_delta: {
            enabled: !state.linkLR,
            vol_pct_delta: state.volDeltaR - state.volDeltaL,
            imf_y_anchor_delta: state.imfDeltaR - state.imfDeltaL,
            nml_splay_delta: state.splayDeltaR - state.splayDeltaL
          },
          plain_english_summary: {
            body_build: state.rigBlend < 0.5 ? 'Bunny -30% Extra-Willowy' : 'Olivia +20% Stockier Athletic',
            forward_projection_cm: Number(state.P.toFixed(1)),
            max_width_cm: Number(state.BW.toFixed(1)),
            chest_root_width_cm: Number(state.rootWidth.toFixed(1)),
            cleavage_gap_cm: Number(state.imd.toFixed(1)),
            upper_slope: state.upsMode,
            areola_mm: state.nacAD,
            nipple_mm: state.nacND,
            nipple_proj_mm: state.nacNP
          },
          derived_telemetry: {
            sn_to_nipple_chord_mm: Number((telemetry.snToNippleChordCm * 10).toFixed(1)),
            sn_to_nipple_geodesic_mm: Number((telemetry.snToNippleGeoCm * 10).toFixed(1)),
            nipple_to_imf_mm: Number((telemetry.nToImfCm * 10).toFixed(1)),
            superior_root_y_mm: Number((telemetry.superiorRootYCm * 10).toFixed(1)),
            areola_to_base_ratio: Number(telemetry.adBwRatio.toFixed(3)),
            mallucci_linear_pole_ratio: telemetry.mallucciUpperPct + ':' + telemetry.mallucciLowerPct,
            volumetric_pole_ratio_3d: telemetry.volUpperPct + ':' + telemetry.volLowerPct,
            regnault_ptosis_grade: telemetry.regnaultGrade,
            estimated_volume_cc: telemetry.estVolMeanCc,
            estimated_volume_left_cc: telemetry.estVolLeftCc,
            estimated_volume_right_cc: telemetry.estVolRightCc
          }
        };
      }

      function applyImportedJSON(obj) {
        if (!obj || typeof obj !== 'object') throw new Error('Invalid JSON object');
        if (obj.base_frame) {
          if (typeof obj.base_frame.rig_blend === 'number') state.rigBlend = clamp(obj.base_frame.rig_blend, 0, 1);
          if (obj.base_frame.posture) state.posture = obj.base_frame.posture;
        }
        if (obj.preset_id) state.presetId = obj.preset_id;
        if (obj.thorax && typeof obj.thorax.medial_gap_min === 'number') {
          state.imd = clamp(obj.thorax.medial_gap_min / 10, 0.8, 4.8);
        }
        if (obj.attachment_footprint) {
          const af = obj.attachment_footprint;
          if (typeof af.footprint_height === 'number') state.footprintHeight = clamp(af.footprint_height / 10, 9.0, 17.5);
          if (typeof af.root_width_at_chest_wall === 'number') state.rootWidth = clamp(af.root_width_at_chest_wall / 10, 8.5, 16.5);
          if (typeof af.max_base_width === 'number') state.BW = clamp(af.max_base_width / 10, 9.5, 18.0);
          if (typeof af.superior_taper_exponent === 'number') state.superiorTaper = clamp(af.superior_taper_exponent, 0.9, 2.8);
          if (typeof af.medial_cleavage_tightness === 'number') state.medialTightness = clamp(af.medial_cleavage_tightness, 0.1, 1.0);
          if (typeof af.lateral_extension_angle_deg === 'number') state.phi = clamp(af.lateral_extension_angle_deg, 0, 35);
          if (typeof af.lateral_axillary_tail_blend === 'number') state.lateralTail = clamp(af.lateral_axillary_tail_blend, 0, 1);
        }
        if (obj.conus_shape) {
          const cs = obj.conus_shape;
          if (typeof cs.projection_max === 'number') state.P = clamp(cs.projection_max / 10, 2.5, 11.5);
          if (typeof cs.torpedo_taper_gamma === 'number') state.gamma = clamp(cs.torpedo_taper_gamma, 1.1, 3.0);
          if (typeof cs.mound_pitch_theta_deg === 'number') state.theta = clamp(cs.mound_pitch_theta_deg, -15, 35);
          if (typeof cs.lower_pole_convexity === 'number') state.kappaLow = clamp(cs.lower_pole_convexity, 0.1, 0.95);
          if (typeof cs.upper_pole_beta === 'number') state.beta = clamp(cs.upper_pole_beta, 0.15, 1.0);
          if (typeof cs.high_set_anchor === 'number') state.highSet = clamp(cs.high_set_anchor, 0, 1);
          if (cs.upper_pole_slope_profile) state.upsMode = cs.upper_pole_slope_profile;
          else if (typeof cs.upper_pole_concavity === 'number') {
            state.upsMode = cs.upper_pole_concavity < -0.05 ? 'concave' : cs.upper_pole_concavity > 0.05 ? 'convex' : 'linear';
          }
        }
        if (obj.nac) {
          const n = obj.nac;
          if (typeof n.areola_diameter === 'number') state.nacAD = clamp(n.areola_diameter, 26, 56);
          if (typeof n.nipple_diameter === 'number') state.nacND = clamp(n.nipple_diameter, 8, 18);
          if (typeof n.nipple_projection === 'number') state.nacNP = clamp(n.nipple_projection, 4, 14);
          if (typeof n.tilt_pitch_deg === 'number') state.nacPitch = clamp(n.tilt_pitch_deg, -20, 35);
          if (typeof n.horizontal_ratio_lateral === 'number') state.nacH = clamp(Math.round((1 - n.horizontal_ratio_lateral) * 100), 30, 70);
          if (typeof n.vertical_ratio_from_top === 'number') state.nacV = clamp(Math.round(n.vertical_ratio_from_top * 100), 35, 65);
        }
        if (obj.bilateral_asymmetry_delta) {
          const ba = obj.bilateral_asymmetry_delta;
          state.linkLR = !ba.enabled;
          if (ba.left) {
            state.volDeltaL = clamp(ba.left.vol_pct || 0, -25, 25);
            state.imfDeltaL = clamp(ba.left.imf_mm || 0, -15, 15);
            state.splayDeltaL = clamp(ba.left.nml_splay_mm || 0, -15, 15);
          }
          if (ba.right) {
            state.volDeltaR = clamp(ba.right.vol_pct || 0, -25, 25);
            state.imfDeltaR = clamp(ba.right.imf_mm || 0, -15, 15);
            state.splayDeltaR = clamp(ba.right.nml_splay_mm || 0, -15, 15);
          }
        } else if (obj.right_side_delta && obj.right_side_delta.enabled) {
          state.linkLR = false;
          state.volDeltaR = clamp(obj.right_side_delta.vol_pct_delta || 0, -25, 25);
          state.imfDeltaR = clamp(obj.right_side_delta.imf_y_anchor_delta || 0, -15, 15);
        }
        syncAllControlsFromState();
        rebuildAnatomicalMesh();
        saveToLocalStorage();
      }

      /* =====================================================================
       * 12. TRUE VECTOR ORTHOGRAPHIC 3-VIEW CAD SVG GENERATOR
       * ===================================================================== */
      function generateThreeViewSVG() {
        const pos = torsoGeom.attributes.position;
        const W = 900, H = 420;
        const scale = 5.4;

        // Project a 3D point into Front (0°), 3/4 (38°), or Side (90°)
        function projectView(x, y, z, yawRad, cx, cy) {
          const rx = x * Math.cos(yawRad) + z * Math.sin(yawRad);
          return [cx + rx * scale, cy - (y + 15) * scale];
        }

        function buildPathsForView(yawRad, cx, cy) {
          let paths = '';
          // Horizontal contour rings (every 4th ring)
          for (let r = 0; r < TORSO_RINGS; r += 4) {
            let d = '';
            for (let c = 0; c <= TORSO_SEGS; c++) {
              const ci = c % TORSO_SEGS;
              const idx = r * TORSO_SEGS + ci;
              const [px, py] = projectView(pos.getX(idx), pos.getY(idx), pos.getZ(idx), yawRad, cx, cy);
              d += (c === 0 ? 'M' : 'L') + px.toFixed(1) + ',' + py.toFixed(1);
            }
            paths += '<path d="' + d + '" fill="none" stroke="#38bdf8" stroke-opacity="0.38" stroke-width="0.8"/>';
          }
          // Vertical anatomical meridians (every 6th segment)
          for (let c = 0; c < TORSO_SEGS; c += 6) {
            let d = '';
            for (let r = 0; r < TORSO_RINGS; r++) {
              const idx = r * TORSO_SEGS + c;
              const [px, py] = projectView(pos.getX(idx), pos.getY(idx), pos.getZ(idx), yawRad, cx, cy);
              d += (r === 0 ? 'M' : 'L') + px.toFixed(1) + ',' + py.toFixed(1);
            }
            paths += '<path d="' + d + '" fill="none" stroke="#93c5fd" stroke-opacity="0.52" stroke-width="0.9"/>';
          }
          // NAC markers
          [telemetry.nacL, telemetry.nacR].forEach((n) => {
            const [nx, ny] = projectView(n.x, n.y, n.z, yawRad, cx, cy);
            const ar = (state.nacAD * 0.05) * scale;
            paths += '<circle cx="' + nx.toFixed(1) + '" cy="' + ny.toFixed(1) + '" r="' + ar.toFixed(1) + '" fill="none" stroke="#fbbf24" stroke-width="1.3"/>';
            paths += '<circle cx="' + nx.toFixed(1) + '" cy="' + ny.toFixed(1) + '" r="2.2" fill="#fbbf24"/>';
          });
          // SN-N caliper on left side
          const [snx, sny] = projectView(telemetry.snPoint.x, telemetry.snPoint.y, telemetry.snPoint.z, yawRad, cx, cy);
          const [nlx, nly] = projectView(telemetry.nacL.x, telemetry.nacL.y, telemetry.nacL.z, yawRad, cx, cy);
          paths += '<line x1="' + snx.toFixed(1) + '" y1="' + sny.toFixed(1) + '" x2="' + nlx.toFixed(1) + '" y2="' + nly.toFixed(1) + '" stroke="#34d399" stroke-width="1.2" stroke-dasharray="3,2"/>';
          return paths;
        }

        const frameName = state.rigBlend < 0.5 ? 'Bunny -30% Willowy' : 'Olivia +20% Athletic';
        const svg = [
          '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + W + ' ' + H + '" width="100%" style="background:#0b0e14;border-radius:8px;">',
          '<rect width="' + W + '" height="' + H + '" fill="#0b0e14"/>',
          '<line x1="300" y1="24" x2="300" y2="365" stroke="#1f293b" stroke-width="1"/>',
          '<line x1="600" y1="24" x2="600" y2="365" stroke="#1f293b" stroke-width="1"/>',
          '<text x="150" y="22" fill="#94a3b8" font-family="monospace" font-size="11" text-anchor="middle">FRONT (0°)</text>',
          '<text x="450" y="22" fill="#94a3b8" font-family="monospace" font-size="11" text-anchor="middle">THREE-QUARTER (38°)</text>',
          '<text x="750" y="22" fill="#94a3b8" font-family="monospace" font-size="11" text-anchor="middle">SAGITTAL PROFILE (90°)</text>',
          buildPathsForView(0, 150, 200),
          buildPathsForView(0.66, 450, 200),
          buildPathsForView(Math.PI * 0.5, 750, 200),
          '<rect x="12" y="372" width="876" height="36" rx="6" fill="#111620" stroke="#252f42"/>',
          '<text x="24" y="394" fill="#e2e8f0" font-family="monospace" font-size="11">',
          'BAY 46 CAD v3 · ' + frameName + ' · SN-N ' + telemetry.snToNippleChordCm.toFixed(1) + 'cm · N-IMF ' + telemetry.nToImfCm.toFixed(1) + 'cm · Mallucci 2D ' + telemetry.mallucciUpperPct + ':' + telemetry.mallucciLowerPct + ' / 3D ' + telemetry.volUpperPct + ':' + telemetry.volLowerPct + ' · ' + telemetry.regnaultGrade + ' · ' + telemetry.estVolMeanCc + 'cc',
          '</text>',
          '</svg>'
        ].join('');
        return svg;
      }

      /* =====================================================================
       * 13. CLIPBOARD, DOWNLOAD, TOAST & SAFE LOCALSTORAGE
       * ===================================================================== */
      let toastTimer = null;
      function showToast(msg) {
        const el = document.getElementById('toast');
        el.textContent = msg;
        el.classList.add('show');
        if (toastTimer) clearTimeout(toastTimer);
        toastTimer = setTimeout(() => el.classList.remove('show'), 2200);
      }

      function copyTextSafe(text) {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(() => {
            showToast('Copied to clipboard');
          }).catch(() => fallbackCopy(text));
        } else {
          fallbackCopy(text);
        }
      }

      function fallbackCopy(text) {
        const ta = document.createElement('textarea');
        ta.value = text;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.focus();
        ta.select();
        try {
          document.execCommand('copy');
          showToast('Copied to clipboard');
        } catch (e) {
          showToast('Select text manually to copy');
        }
        document.body.removeChild(ta);
      }

      function downloadBlob(content, filename, mime) {
        const blob = content instanceof Blob ? content : new Blob([content], { type: mime });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = filename;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        setTimeout(() => URL.revokeObjectURL(url), 1000);
      }

      function saveToLocalStorage() {
        try {
          window.localStorage.setItem('bay46_v3_cad_state', JSON.stringify(state));
        } catch (e) { /* ignore storage quota/privacy restrictions */ }
      }

      function loadFromLocalStorage() {
        try {
          const raw = window.localStorage.getItem('bay46_v3_cad_state');
          if (raw) {
            const parsed = JSON.parse(raw);
            Object.keys(state).forEach((k) => {
              if (parsed[k] !== undefined) state[k] = parsed[k];
            });
          }
        } catch (e) { /* ignore */ }
      }

      /* =====================================================================
       * 14. MODAL & EXPORT HANDLERS
       * ===================================================================== */
      const modalBackdrop = document.getElementById('modal-backdrop');
      const modalTitle = document.getElementById('modal-title');
      const paneJson = document.getElementById('modal-pane-json');
      const panePng = document.getElementById('modal-pane-png');
      const paneSvg = document.getElementById('modal-pane-svg');
      let lastPngDataUrl = '';
      let lastSvgString = '';

      function openModal(mode) {
        paneJson.classList.add('hidden');
        panePng.classList.add('hidden');
        paneSvg.classList.add('hidden');

        if (mode === 'json') {
          modalTitle.textContent = 'JSON Specification (bay46.morphometry.cad.v3)';
          document.getElementById('json-textarea').value = JSON.stringify(buildExportJSON(), null, 2);
          paneJson.classList.remove('hidden');
        } else if (mode === 'png') {
          modalTitle.textContent = 'Clean Still PNG Capture (Zero UI Chrome)';
          // Render cleanly at current viewport aspect
          renderer.render(scene, camera);
          lastPngDataUrl = renderer.domElement.toDataURL('image/png');
          document.getElementById('png-preview-img').src = lastPngDataUrl;
          panePng.classList.remove('hidden');
        } else if (mode === 'svg') {
          modalTitle.textContent = 'Orthographic 3-View Vector CAD SVG';
          lastSvgString = generateThreeViewSVG();
          document.getElementById('svg-preview-box').innerHTML = lastSvgString;
          paneSvg.classList.remove('hidden');
        }
        modalBackdrop.classList.add('open');
      }

      function closeModal() {
        modalBackdrop.classList.remove('open');
      }

      /* =====================================================================
       * 15. EVENT WIRING
       * ===================================================================== */
      // Top bar frame pills
      document.getElementById('btn-frame-bunny').addEventListener('click', () => {
        state.rigBlend = 0.0;
        Object.assign(state, PRESETS.p50);
        state.presetId = 'p50';
        syncAllControlsFromState();
        rebuildAnatomicalMesh();
        saveToLocalStorage();
        showToast('Loaded Bunny (-30%) +50% Peak');
      });

      document.getElementById('btn-frame-olivia').addEventListener('click', () => {
        state.rigBlend = 1.0;
        Object.assign(state, PRESETS.olivia_bridal);
        state.presetId = 'p40';
        syncAllControlsFromState();
        rebuildAnatomicalMesh();
        saveToLocalStorage();
        showToast('Loaded Olivia (+20%) Athletic Bridal');
      });

      // Terminology toggle
      document.getElementById('btn-term-plain').addEventListener('click', () => {
        state.termMode = 'plain';
        applyTerminology();
        saveToLocalStorage();
      });
      document.getElementById('btn-term-med').addEventListener('click', () => {
        state.termMode = 'medical';
        applyTerminology();
        saveToLocalStorage();
      });

      // Desktop fullscreen viewport toggle
      document.getElementById('btn-desktop-fs').addEventListener('click', () => {
        const ws = document.getElementById('workspace');
        ws.classList.toggle('desktop-fullscreen');
        document.getElementById('btn-desktop-fs').textContent =
          ws.classList.contains('desktop-fullscreen') ? '◧ Split' : '⛶ Full';
        setTimeout(resizeViewport, 50);
      });

      // Mobile expand/collapse canvas
      document.getElementById('btn-mobile-expand').addEventListener('click', () => {
        const ws = document.getElementById('workspace');
        ws.classList.toggle('mobile-expanded');
        document.getElementById('btn-mobile-expand').textContent =
          ws.classList.contains('mobile-expanded') ? 'Collapse' : 'Expand';
        setTimeout(resizeViewport, 240);
      });

      // Inspector tabs
      document.querySelectorAll('.tab-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
          const target = btn.dataset.tab;
          document.querySelectorAll('.tab-btn').forEach((b) => b.classList.toggle('active', b === btn));
          document.querySelectorAll('.tab-panel').forEach((p) => {
            p.classList.toggle('hidden', p.dataset.panel !== target);
          });
        });
      });

      // Right-edge thumb rail
      document.getElementById('rail-zoom-in').addEventListener('click', () => {
        camState.radius = clamp(camState.radius - 8, 24, 135);
      });
      document.getElementById('rail-zoom-out').addEventListener('click', () => {
        camState.radius = clamp(camState.radius + 8, 24, 135);
      });
      document.getElementById('rail-pan-up').addEventListener('click', () => {
        camState.targetY = clamp(camState.targetY + 2.8, -36, 6);
      });
      document.getElementById('rail-pan-down').addEventListener('click', () => {
        camState.targetY = clamp(camState.targetY - 2.8, -36, 6);
      });
      document.getElementById('rail-view-cycle').addEventListener('click', () => {
        applyCameraPreset(viewPresetIdx + 1);
      });
      document.getElementById('rail-snap-png').addEventListener('click', () => openModal('png'));

      // Presets
      document.querySelectorAll('.preset-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
          const id = btn.dataset.preset;
          if (PRESETS[id]) {
            Object.assign(state, PRESETS[id]);
            state.presetId = id;
            syncAllControlsFromState();
            rebuildAnatomicalMesh();
            saveToLocalStorage();
          }
        });
      });

      // Posture buttons
      document.querySelectorAll('.posture-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
          state.posture = btn.dataset.posture;
          syncAllControlsFromState();
          rebuildAnatomicalMesh();
          saveToLocalStorage();
        });
      });

      // Upper pole slope buttons
      document.querySelectorAll('.ups-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
          state.upsMode = btn.dataset.ups;
          syncAllControlsFromState();
          rebuildAnatomicalMesh();
          saveToLocalStorage();
        });
      });

      // Render & backdrop buttons
      document.querySelectorAll('.render-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
          state.renderMode = btn.dataset.render;
          applyRenderMode();
          saveToLocalStorage();
        });
      });
      document.querySelectorAll('.bg-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
          state.bgMode = btn.dataset.bg;
          applyBackdropMode();
          saveToLocalStorage();
        });
      });

      // Sliders binding
      const SLIDER_KEYS = [
        'rigBlend', 'footprintHeight', 'highSet', 'rootWidth', 'superiorTaper',
        'medialTightness', 'imd', 'lateralTail', 'P', 'BW', 'gamma', 'phi',
        'theta', 'kappaLow', 'beta', 'nacAD', 'nacND', 'nacNP', 'nacH', 'nacV',
        'nacPitch', 'volDeltaL', 'imfDeltaL', 'splayDeltaL', 'volDeltaR',
        'imfDeltaR', 'splayDeltaR'
      ];
      SLIDER_KEYS.forEach((key) => {
        const el = document.getElementById('ctrl-' + key);
        if (!el) return;
        el.addEventListener('input', () => {
          state[key] = parseFloat(el.value);
          syncAllControlsFromState();
          rebuildAnatomicalMesh();
          saveToLocalStorage();
        });
      });

      // Asymmetry toggles & quick buttons
      document.getElementById('ctrl-linkLR').addEventListener('change', (e) => {
        state.linkLR = e.target.checked;
        syncAllControlsFromState();
        rebuildAnatomicalMesh();
        saveToLocalStorage();
      });
      document.getElementById('btn-asym-natural').addEventListener('click', () => {
        state.linkLR = false;
        state.volDeltaL = 6;
        state.imfDeltaL = 2;
        state.splayDeltaL = 3;
        state.volDeltaR = 0;
        state.imfDeltaR = -2;
        state.splayDeltaR = 0;
        syncAllControlsFromState();
        rebuildAnatomicalMesh();
        saveToLocalStorage();
      });
      document.getElementById('btn-asym-reset').addEventListener('click', () => {
        state.volDeltaL = 0; state.imfDeltaL = 0; state.splayDeltaL = 0;
        state.volDeltaR = 0; state.imfDeltaR = 0; state.splayDeltaR = 0;
        syncAllControlsFromState();
        rebuildAnatomicalMesh();
        saveToLocalStorage();
      });

      // Overlay checkboxes
      ['showNacRings', 'showCalipers', 'showFootprint'].forEach((k) => {
        document.getElementById('ctrl-' + k).addEventListener('change', (e) => {
          state[k] = e.target.checked;
          rebuildAnatomicalMesh();
          saveToLocalStorage();
        });
      });

      // Export & Modal buttons
      document.getElementById('btn-open-export').addEventListener('click', () => openModal('json'));
      document.getElementById('btn-view-json').addEventListener('click', () => openModal('json'));
      document.getElementById('btn-view-png').addEventListener('click', () => openModal('png'));
      document.getElementById('btn-view-svg').addEventListener('click', () => openModal('svg'));
      document.getElementById('btn-reset-cam').addEventListener('click', () => applyCameraPreset(0));
      document.getElementById('btn-close-modal').addEventListener('click', closeModal);
      modalBackdrop.addEventListener('click', (e) => { if (e.target === modalBackdrop) closeModal(); });

      document.getElementById('btn-switch-svg').addEventListener('click', () => openModal('svg'));
      document.getElementById('btn-switch-png').addEventListener('click', () => openModal('png'));
      document.getElementById('btn-png-to-json').addEventListener('click', () => openModal('json'));
      document.getElementById('btn-svg-to-json').addEventListener('click', () => openModal('json'));

      document.getElementById('btn-copy-json').addEventListener('click', () => {
        copyTextSafe(document.getElementById('json-textarea').value);
      });
      document.getElementById('btn-dl-json').addEventListener('click', () => {
        downloadBlob(document.getElementById('json-textarea').value, 'bay46_morphometry_cad_v3.json', 'application/json');
      });
      document.getElementById('btn-load-json').addEventListener('click', () => {
        try {
          const parsed = JSON.parse(document.getElementById('json-textarea').value);
          applyImportedJSON(parsed);
          showToast('Loaded JSON into 3D CAD Studio');
          closeModal();
        } catch (err) {
          showToast('Invalid JSON format');
        }
      });

      document.getElementById('btn-dl-png').addEventListener('click', () => {
        if (!lastPngDataUrl) return;
        const a = document.createElement('a');
        a.href = lastPngDataUrl;
        a.download = 'bay46_v3_cad_still.png';
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
      });

      document.getElementById('btn-copy-svg').addEventListener('click', () => {
        copyTextSafe(lastSvgString);
      });
      document.getElementById('btn-dl-svg').addEventListener('click', () => {
        downloadBlob(lastSvgString, 'bay46_v3_three_view.svg', 'image/svg+xml');
      });

      /* =====================================================================
       * 16. BOOTSTRAP
       * ===================================================================== */
      loadFromLocalStorage();
      syncAllControlsFromState();
      applyTerminology();
      applyBackdropMode();
      resizeViewport();
      updateViewPill();
      animate();
    })();

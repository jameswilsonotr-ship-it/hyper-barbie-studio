/**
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

/**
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

/**
 * Hyper Barbies Wave 8 (Tracks W8-B & W8-E) — Procedural Softbox Studio IBL (`RoomEnvironment` CubeMap),
 * WebGL2 Subsurface Skin Scattering (`onBeforeCompile` Dermal Wrap + Grazing Translucency with strict
 * `#808080` Clay Isolation Guard), and Deterministic Zero-Server 360° Turntable MP4 Video Exporter
 * (WebCodecs + Mediabunny v1.66.8 primary, frame-stepped MediaRecorder fallback).
 */
(function () {
  "use strict";

  function createProceduralRoomEnvCubeTexture(THREE) {
    // 6-face procedural softbox studio matching Three.js RoomEnvironment lighting ratios (+X,-X,+Y,-Y,+Z,-Z)
    const size = 128;
    const faces = [
      { bg: ["#1e2636", "#111722"], rect: { x: 22, y: 18, w: 72, h: 68, col: "rgba(255,240,222,0.92)" } }, // +X warm key softbox
      { bg: ["#1a2436", "#0f1520"], rect: { x: 28, y: 26, w: 68, h: 62, col: "rgba(195,220,255,0.68)" } }, // -X cool fill softbox
      { bg: ["#283348", "#182030"], rect: { x: 24, y: 24, w: 80, h: 80, col: "rgba(255,248,240,0.85)" } }, // +Y overhead softbox
      { bg: ["#0b0f17", "#070a10"], rect: null },                                                           // -Y matte dark studio floor
      { bg: ["#18202f", "#0e131d"], rect: { x: 36, y: 34, w: 56, h: 48, col: "rgba(255,232,218,0.42)" } }, // +Z gentle frontal bounce
      { bg: ["#152234", "#0c121c"], rect: { x: 30, y: 16, w: 68, h: 74, col: "rgba(135,215,255,0.78)" } }  // -Z crisp rim strip
    ];

    const canvases = faces.map((f) => {
      const c = document.createElement("canvas");
      c.width = size;
      c.height = size;
      const ctx = c.getContext("2d");
      const g = ctx.createLinearGradient(0, 0, 0, size);
      g.addColorStop(0, f.bg[0]);
      g.addColorStop(1, f.bg[1]);
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, size, size);
      if (f.rect) {
        const rg = ctx.createRadialGradient(
          f.rect.x + f.rect.w * 0.5, f.rect.y + f.rect.h * 0.5, 4,
          f.rect.x + f.rect.w * 0.5, f.rect.y + f.rect.h * 0.5, f.rect.w * 0.72
        );
        rg.addColorStop(0, f.rect.col);
        rg.addColorStop(1, "rgba(255,255,255,0.0)");
        ctx.fillStyle = rg;
        ctx.fillRect(0, 0, size, size);
      }
      return c;
    });

    const cubeTex = new THREE.CubeTexture(canvases);
    if (THREE.SRGBColorSpace && "colorSpace" in cubeTex) {
      cubeTex.colorSpace = THREE.SRGBColorSpace;
    }
    cubeTex.needsUpdate = true;
    return cubeTex;
  }

  function attachSubsurfaceSkinShader(THREE, mat, opts) {
    if (!mat || mat.userData._hbSSSWired) return mat;
    opts = opts || {};
    const uniforms = {
      uSSSEnabled: { value: opts.enabled !== false ? 1.0 : 0.0 },
      uSSSStrength: { value: opts.strength !== undefined ? opts.strength : 0.22 },
      uSSSColor: { value: new THREE.Color(opts.sssHex || "#d94832") }
    };
    mat.userData._hbSSSWired = true;
    mat.userData.sssUniforms = uniforms;
    mat.customProgramCacheKey = function () { return "hb_wave8_dermal_sss_v1"; };

    mat.onBeforeCompile = function (shader) {
      shader.uniforms.uSSSEnabled = uniforms.uSSSEnabled;
      shader.uniforms.uSSSStrength = uniforms.uSSSStrength;
      shader.uniforms.uSSSColor = uniforms.uSSSColor;

      shader.fragmentShader =
        "uniform float uSSSEnabled;\nuniform float uSSSStrength;\nuniform vec3 uSSSColor;\n" +
        shader.fragmentShader;

      // Separate grazing dermal scatter + warm sub-epidermal wrap right before tonemapping
      const targetChunk = "#include <tonemapping_fragment>";
      const sssPatch = `
        if ( uSSSEnabled > 0.5 ) {
          vec3 hbN = normalize( vNormal );
          vec3 hbV = normalize( vViewPosition );
          float hbNdotV = clamp( dot( hbN, hbV ), 0.0, 1.0 );
          float hbRim = pow( 1.0 - hbNdotV, 2.35 );
          float hbLuma = dot( gl_FragColor.rgb, vec3( 0.299, 0.587, 0.114 ) );
          float hbTerminator = smoothstep( 0.03, 0.38, hbLuma ) * ( 1.0 - smoothstep( 0.42, 0.88, hbLuma ) );
          vec3 hbScatter = uSSSColor * ( hbTerminator * 0.55 + hbRim * 0.32 ) * uSSSStrength;
          gl_FragColor.rgb += clamp( hbScatter, vec3( 0.0 ), vec3( 0.16 ) );
        }
        #include <tonemapping_fragment>
      `;
      if (shader.fragmentShader.includes(targetChunk)) {
        shader.fragmentShader = shader.fragmentShader.replace(targetChunk, sssPatch);
      }
    };
    mat.needsUpdate = true;
    return mat;
  }

  function enhanceStudioMaterials(THREE, stage, human, dualCtrl) {
    const envCube = createProceduralRoomEnvCubeTexture(THREE);
    stage.scene.environment = envCube;
    stage.studioEnvCube = envCube;

    const mats = [human && human.skinMat];
    // Collect Slot A and Slot B overlay meshes if attached inside human.group
    if (human && human.group) {
      human.group.traverse((obj) => {
        if (obj && obj.isMesh && obj.material && obj !== human.eyeMesh && obj !== human.wireMesh) {
          if (obj.material.type === "MeshPhysicalMaterial" || obj.material.type === "MeshStandardMaterial") {
            if (!mats.includes(obj.material)) mats.push(obj.material);
          }
        }
      });
    }

    mats.forEach((m) => {
      if (!m) return;
      m.envMap = envCube;
      m.envMapIntensity = 0.52;
      attachSubsurfaceSkinShader(THREE, m, { enabled: true, strength: 0.22 });
    });

    let sssUserEnabled = true;

    function syncMaterialIsolation() {
      const mode = dualCtrl && dualCtrl.state ? dualCtrl.state.shaderMode : "HYDRATED_SKIN";
      const isHoldout = Boolean(dualCtrl && dualCtrl.state && dualCtrl.state.hollowHoldoutD6A);
      const isHydratedSkin = (mode === "HYDRATED_SKIN" && !isHoldout && sssUserEnabled);

      stage.scene.environment = isHydratedSkin ? envCube : null;
      mats.forEach((m) => {
        if (!m) return;
        m.envMap = isHydratedSkin ? envCube : null;
        m.envMapIntensity = isHydratedSkin ? 0.52 : 0.0;
        if (m.userData && m.userData.sssUniforms) {
          m.userData.sssUniforms.uSSSEnabled.value = isHydratedSkin ? 1.0 : 0.0;
        }
      });
    }

    if (dualCtrl && typeof dualCtrl.updateAll === "function" && !dualCtrl._hbWave8Wrapped) {
      const origUpdate = dualCtrl.updateAll.bind(dualCtrl);
      dualCtrl.updateAll = function () {
        const r = origUpdate.apply(this, arguments);
        syncMaterialIsolation();
        return r;
      };
      dualCtrl._hbWave8Wrapped = true;
    }

    syncMaterialIsolation();

    return {
      envCube,
      setSSSEnabled: function (flag) {
        sssUserEnabled = Boolean(flag);
        syncMaterialIsolation();
        return sssUserEnabled;
      },
      isSSSEnabled: function () { return sssUserEnabled; },
      syncMaterialIsolation
    };
  }

  async function ensureMediabunnyLoaded(scriptUrl) {
    if (window.Mediabunny) return window.Mediabunny;
    return new Promise((resolve) => {
      const s = document.createElement("script");
      s.src = scriptUrl || "../assets/vendor/mediabunny/dist/bundles/mediabunny.min.cjs";
      s.onload = () => resolve(window.Mediabunny || null);
      s.onerror = () => resolve(null);
      document.head.appendChild(s);
    });
  }

  /**
   * Deterministic 360° Turntable Video Exporter (Track W8-E)
   * Route 1: WebCodecs VideoEncoder + Mediabunny Mp4OutputFormat (100% deterministic MP4, 0 COOP/COEP headers).
   * Route 2: Frame-stepped MediaRecorder fallback (MP4/WebM) for headless SwiftShader or legacy browsers.
   */
  async function exportTurntableVideo(opts) {
    opts = opts || {};
    const stage = opts.stage || (window.HB_STUDIO_APP && window.HB_STUDIO_APP.stage);
    const human = opts.human || (window.HB_STUDIO_APP && window.HB_STUDIO_APP.human);
    if (!stage || !stage.renderer || !stage.scene || !stage.camera) {
      throw new Error("Active 3D WebGL stage not found on this page.");
    }

    const fps = opts.fps || 30;
    const durationSec = opts.durationSec || 6;
    const totalFrames = opts.totalFrames || Math.round(fps * durationSec);
    const onProgress = typeof opts.onProgress === "function" ? opts.onProgress : function () {};
    const slug = opts.slug || (window.HB_STUDIO_APP && window.HB_STUDIO_APP.getActiveSlug && window.HB_STUDIO_APP.getActiveSlug()) || "hyper-barbie";

    const srcCanvas = stage.renderer.domElement;
    // Enforce even pixel dimensions required by H.264 / YUV420p encoders
    const encW = Math.max(320, srcCanvas.width & ~1);
    const encH = Math.max(240, srcCanvas.height & ~1);
    const workCanvas = document.createElement("canvas");
    workCanvas.width = encW;
    workCanvas.height = encH;
    const wctx = workCanvas.getContext("2d");

    const targetGroup = (human && human.group) ? human.group : stage.scene;
    const savedRotY = targetGroup.rotation.y;

    function renderTurntableFrame(frameIdx) {
      const angle = (frameIdx / totalFrames) * Math.PI * 2;
      targetGroup.rotation.y = savedRotY + angle;
      stage.renderer.render(stage.scene, stage.camera);
      wctx.drawImage(srcCanvas, 0, 0, encW, encH);
    }

    let blob = null;
    let ext = "mp4";
    let engineUsed = "WEBCODECS_MEDIABUNNY_MP4";

    try {
      const MB = await ensureMediabunnyLoaded(opts.mediabunnyUrl);
      let canUseWebCodecs = Boolean(MB && typeof window.VideoEncoder !== "undefined");
      if (canUseWebCodecs) {
        const codecStr = (encW * encH > 1280 * 720) ? "avc1.640028" : "avc1.42001f";
        try {
          let sup = await window.VideoEncoder.isConfigSupported({
            codec: codecStr, width: encW, height: encH, bitrate: 6000000, framerate: fps
          });
          if (!sup || !sup.supported) {
            sup = await window.VideoEncoder.isConfigSupported({
              codec: "avc1.42001f", width: encW, height: encH, bitrate: 5000000, framerate: fps, hardwareAcceleration: "prefer-software"
            });
          }
          canUseWebCodecs = Boolean(sup && sup.supported);
        } catch (_e) {
          canUseWebCodecs = false;
        }
      }

      if (canUseWebCodecs) {
        const output = new MB.Output({
          format: new MB.Mp4OutputFormat(),
          target: new MB.BufferTarget()
        });
        const videoSource = new MB.CanvasSource(workCanvas, {
          codec: "avc",
          bitrate: 6000000
        });
        output.addVideoTrack(videoSource, { frameRate: fps });
        await output.start();

        for (let i = 0; i < totalFrames; i++) {
          renderTurntableFrame(i);
          await videoSource.add(i / fps, 1 / fps);
          if (i % 15 === 0 || i === totalFrames - 1) {
            onProgress(Math.round(((i + 1) / totalFrames) * 100), i + 1, totalFrames, engineUsed);
            await new Promise((r) => setTimeout(r, 0));
          }
        }
        await output.finalize();
        blob = new Blob([output.target.buffer], { type: "video/mp4" });
        ext = "mp4";
      } else {
        // Route 2: Frame-stepped MediaRecorder fallback
        const candidates = [
          { mime: "video/mp4;codecs=avc1.42001f", ext: "mp4" },
          { mime: "video/mp4", ext: "mp4" },
          { mime: "video/webm;codecs=vp9", ext: "webm" },
          { mime: "video/webm;codecs=vp8", ext: "webm" },
          { mime: "video/webm", ext: "webm" }
        ];
        const chosen = candidates.find((c) => typeof MediaRecorder !== "undefined" && MediaRecorder.isTypeSupported(c.mime)) || { mime: "video/webm", ext: "webm" };
        ext = chosen.ext;
        engineUsed = "MEDIARECORDER_FRAMESTEP_" + ext.toUpperCase();

        const stream = workCanvas.captureStream(0);
        const track = stream.getVideoTracks()[0];
        const chunks = [];
        const rec = new MediaRecorder(stream, { mimeType: chosen.mime, videoBitsPerSecond: 6000000 });
        rec.ondataavailable = (e) => { if (e.data && e.data.size > 0) chunks.push(e.data); };
        const stopPromise = new Promise((resolve) => { rec.onstop = resolve; });
        rec.start();

        for (let i = 0; i < totalFrames; i++) {
          renderTurntableFrame(i);
          if (track && typeof track.requestFrame === "function") track.requestFrame();
          if (i % 15 === 0 || i === totalFrames - 1) {
            onProgress(Math.round(((i + 1) / totalFrames) * 100), i + 1, totalFrames, engineUsed);
          }
          await new Promise((r) => setTimeout(r, 16));
        }
        rec.stop();
        await stopPromise;
        blob = new Blob(chunks, { type: chosen.mime });
      }
    } finally {
      targetGroup.rotation.y = savedRotY;
      stage.renderer.render(stage.scene, stage.camera);
    }

    const filename = `${slug}_360_turntable_${encW}x${encH}_${fps}fps.${ext}`;
    if (opts.autoDownload !== false && blob && blob.size > 0) {
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 10000);
    }

    return {
      status: "OK",
      engine: engineUsed,
      filename,
      mimeType: blob ? blob.type : "",
      bytes: blob ? blob.size : 0,
      width: encW,
      height: encH,
      fps,
      totalFrames
    };
  }

  window.HB_WAVE8 = {
    createProceduralRoomEnvCubeTexture,
    attachSubsurfaceSkinShader,
    enhanceStudioMaterials,
    exportTurntableVideo
  };
})();

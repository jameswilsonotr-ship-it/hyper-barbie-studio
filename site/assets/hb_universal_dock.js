/**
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
      <button id="hb-dock-mp4" style="background:#7c2d12;color:#fed7aa;border:1px solid #ea580c;border-radius:4px;padding:3px 9px;cursor:pointer;font-weight:700;font-size:11.5px;" title="Deterministic 360° Turntable Video Export (WebCodecs + Mediabunny MP4)">&#127916; Export 360&deg; MP4</button>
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

    const mp4Btn = document.getElementById("hb-dock-mp4");
    if (mp4Btn) {
      mp4Btn.addEventListener("click", async () => {
        if (!window.HB_WAVE8 || !window.HB_WAVE8.exportTurntableVideo) {
          if (typeof setStatus === "function") setStatus("Video exporter loading...", "#fbbf24");
          return;
        }
        mp4Btn.disabled = true;
        const origTxt = mp4Btn.innerHTML;
        try {
          const res = await window.HB_WAVE8.exportTurntableVideo({
            stage: opts.stage || (window.HB_STUDIO_APP && window.HB_STUDIO_APP.stage),
            human: opts.human || (window.HB_STUDIO_APP && window.HB_STUDIO_APP.human),
            onProgress: (pct, cur, tot, eng) => {
              mp4Btn.textContent = "Encoding " + pct + "%";
              if (typeof setStatus === "function") setStatus(eng + " (" + cur + "/" + tot + ")", "#38bdf8");
            }
          });
          if (typeof setStatus === "function") {
            setStatus("Saved " + res.filename + " (" + Math.round(res.bytes / 1024) + " KB)", "#34d399");
          }
        } catch (err) {
          if (typeof setStatus === "function") setStatus("MP4 err: " + (err && err.message || err), "#f87171");
        } finally {
          mp4Btn.disabled = false;
          mp4Btn.innerHTML = origTxt;
        }
      });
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

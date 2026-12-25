# Hyper Barbies — Edition 11 OpenSpec (LOCKED `OS7-Q1..Q12` + LOCKED `OS8-Q1..Q5` Wave 8 Launch Plan)

- **Date:** 2026-12-25
- **Status:** **ALL DECISIONS LOCKED (`OS7-Q1..Q12` = Option A, `OS8-Q1..Q5` = Option A) — Ready for Wave 8 Parallel Subagent Execution**
- **Live Production Hub (Ed 10):** https://hyper-barbies.pages.dev/ (Deploy `7c0efdef-fed1-493e-9439-8868513eda3d`)
- **Preset Vault Worker:** https://hb-preset-vault.james-wilson-otr.workers.dev/api/presets
- **GitHub Repo (Backup):** https://github.com/jameswilsonotr-ship-it/hyper-barbie-studio/commit/661dde4cf147eb79070d6e7a653999f682b3533f
- **Canonical Drive Folder (`04_openspec`):** https://drive.google.com/drive/folders/1-N06QOnSafTmma3PoGfD6CWjHmZIwKU-
- **Edition 11 Visual Verification PNG:** https://drive.google.com/file/d/1zY9Q05LAMftwv1WRy8QI6PverkxgUgkh/view?usp=drivesdk
- **Safety / Scope Locks:** Pure 3D/visual studio & OpenSpec lane — `0` Blogger posts, `0` `project_registry_v2` SQLite mutations, `0` Seat S11 Cavalry touches, `0` `061573.xyz` touches, `14A Angela [FROZEN]` strictly read-only, `DEC-06` isolation active, zero secrets embedded.

---

## 1. `OS7-Q1` through `OS7-Q12` — Formally Locked (All Option A)

| ID | Decision Area | Locked Choice |
| :--- | :--- | :--- |
| **OS7-Q1** | Arm/Hand Rest Pose | **Option A — LOCKED:** Natural relaxed A-pose baseline (no half-raised elbows or claw posture). |
| **OS7-Q2** | Studio Lighting Rig | **Option A — LOCKED:** Balanced Three-Point + Softbox Bounce + `ACESFilmicToneMapping` + `PCFSoftShadowMap` (plus `RoomEnvironment` / `PMREM` in Wave 8). |
| **OS7-Q3** | Slot B Breast / Areola Transition | **Option A — LOCKED:** Softened boundary blend + slight dome profile on areolae. |
| **OS7-Q4** | Grounding / Contact Shadow | **Option A — LOCKED:** Soft radial contact shadow disc under feet (`y=0.002`) + matte shadow-receiving studio floor. |
| **OS7-Q5** | Full-Body Framing & Scale | **Option A — LOCKED:** Full head cleanly inside frame; **Fixed Yardstick World Scale ON by default** so `6'1"` Bunny genuinely towers over `5'4"` Gellica against a labeled `0–200 cm` / `5'4"–6'1"` wall. |
| **OS7-Q6** | Baseline Overlays Scope | **Option A — LOCKED:** Keep all 31 bespoke human baselines (Core 5, Coven 21, 21 Cheng Shi, 14C Gellica, 14A Angela `[FROZEN]`, Real GP24) on one unified data-driven shell. |
| **OS7-Q7** | Secondary Motion & Gaits | **Option A — LOCKED:** Retain locomotion gaits (`Idle`, `Walk`, `Run`, `Toe-Touch`, `Sway`) + 5-Zone adipose jiggle (Bust, Glutes, Thighs, Belly, plus spring-damped soft-tissue hooks). |
| **OS7-Q8** | Slot D0 → D1–D8 Exporter | **Option A — LOCKED:** Freeze physics at static equilibrium and export `#808080` pure clay / `#2E2E2E` tailor / `0.00%`-skin hollow `D6A` / headless `D7`. |
| **OS7-Q9** | Browser WebGL/WebGPU Lane | **Option A — LOCKED (DO NOT FORFEIT):** Keep 100% browser WebGL/WebGPU route in parallel sharing the exact same JSON preset envelope (`hb_universal_envelope` / `bay46.morphometry.cad.v3`). |
| **OS7-Q10** | `naver/anny` Integration | **Option A — LOCKED:** Promote already-staged `naver/anny` (`anny_soma_pack.js`, `naver_anny_soma_baseline.glb`) alongside `mpfb2_hm08` as dual clinical validation + target v0.6.2 (`104-bone` + `facial_actions="all"` + `local_changes="all"`). |
| **OS7-Q11** | High-End Render / AI-3D Lanes | **Option A — LOCKED:** Parallel off-browser lanes (Blender MCP Cycles + `TRELLIS.2` on Colab/RunPod + 3D AI Studio / Hunyuan3D API) fed by the same JSON presets. |
| **OS7-Q12** | Pixel-Perfect Video / MP4 Output | **Option A — LOCKED:** Wire deterministic frame-stepped MP4/GIF export in the browser via already-staged `ccapture.js` / `hyperframes` / `poseforge` (`ffmpeg.wasm`). |

---

## 2. `OS8-Q1` through `OS8-Q5` — Formally Locked (All Option A)

| ID | Decision Area | Locked Choice |
| :--- | :--- | :--- |
| **OS8-Q1** | First Polish Pass on Edition 11 Browser Studio | **Option A — LOCKED:** Dial `keyLight` (`1.35` → `0.95`) and `toneMappingExposure` (`1.06` → `0.92`) for deeper clavicle/rib-cage micro-shading, shift yardstick header clearance so the top toolbar doesn't overlap `6'1"`, widen `/anny/app.html` side-by-side X-spacing (`+0.18 m`), then deploy Edition 11 to Cloudflare Pages. |
| **OS8-Q2** | Three.js `RoomEnvironment` / `PMREM` + SSS Upgrade | **Option A — LOCKED:** Pin full Three.js r170+ ES modules (or WebGPU build) alongside the `three_bundle.js` fallback so skin renders with real HDRI reflections and screen-space subsurface scattering. |
| **OS8-Q3** | Batch Pin Prior-Art Repos into Smuggler's Cove | **Option A — LOCKED:** Run a parallel subagent wave to download, SHA-256 Merkle-verify, split into `<= 7.0 MB` `.zip` shards, and upload the 6 new prior-art pins to `Smuggler's Cove/repos/`. |
| **OS8-Q4** | First Live Off-Browser 3D Render Pipeline | **Option A — LOCKED:** Start with `ahujasid/mcp-for-blender` + `naver/anny` v0.6.2 (zero GPU rental cost, immediate Cycles + HDRI realism jump), then run `TRELLIS.2-4B` on Colab `A100` / RunPod for new assets. |
| **OS8-Q5** | Browser MP4 Video Export in Studio UI | **Option A — LOCKED:** Expose one-click `Export 360° Turntable MP4` using already-staged `ccapture.js` / `hyperframes` / `poseforge` directly inside the Universal Transfer Bar. |

---

## 3. Edition 11 Quick Browser Rescue — Verified Baseline

Patched in sandbox `ed06_site/assets/hm08_studio_runtime.js` and `ed06_site/studio/index.html` (`node --check` clean) and verified visually via headless Chromium (`EDITION11_RESCUE_AND_ANNY_TEST_GRID_2026-12-25.png`):
- Balanced Three-Point + Bounce studio lighting + `ACESFilmicToneMapping` + `PCFSoftShadowMap`.
- Matte shadow-receiving studio floor + soft radial contact shadow disc under feet (`y=0.002`).
- Matte skin shader (`roughness: 0.56`, `clearcoat: 0.06`, `sheen` removed after visual check caught `three_bundle.js` hiding `bodyMesh`).
- Labeled `0–200 cm` / golden Coven datum yardstick wall + **`Yardstick Lock` fixed world camera ON by default** (`dist = 3.35`, `cam.y = 1.06`, `target.y = 0.96`).
- Staged `/anny/app.html` (`Anny SOMA Neutral 13,718v` + `MPFB2 hm08` X-ray) verified rendering cleanly live in WebGL.

---

## 4. `TRELLIS.2-4B` Colab vs. RunPod vs. Browser Parallel Matrix

| Route | GPU / VRAM | Feasibility | Primary Role |
| :--- | :--- | :--- | :--- |
| **Colab Free (`T4`)** | 16 GB | **No / Avoid** (OOM without heavy offload) | Python asset compilers, `naver/anny` exports, archive draining. |
| **Colab Pro (`L4`)** | 24 GB | **Tight / Borderline** | Quick single-asset tests at reduced settings. |
| **Colab Pro+ (`A100`)** | 40–80 GB | **Comfortable — Recommended on Colab** | Batch image-to-3D `.glb` generation (`MIT` license). |
| **RunPod (`4090`/`A6000`/`L40S`)** | 24–48 GB | **Ideal for bulk batches** | Parallel `TRELLIS.2` + Blender Cycles HDRI + FACS head welds. |
| **Browser WebGL / WebGPU** | Phone / Desktop | **Live 60 FPS parallel route** | Primary interactive editor, JSON import/export, `ccapture.js`/`hyperframes`/`poseforge` MP4 export. |

---

## 5. Wave 8 Parallel Subagent Launch Queue (Start Here Next Session)

1. **Track W8-A (`OS8-Q1`):** Apply final exposure (`0.92`), `keyLight` (`0.95`), yardstick header clearance, and `/anny/app.html` `+0.18 m` spacing fixes; re-capture 4-panel verification grid.
2. **Track W8-B (`OS8-Q2`):** Add Three.js r170+ ES module option with `RoomEnvironment`, `PMREMGenerator`, and SSS skin shader while keeping `three_bundle.js` fallback intact.
3. **Track W8-C (`OS8-Q3`):** Pin & SHA-256 shard (`<= 7.0 MB` `.zip`) into `Smuggler's Cove/repos/` (`1t0VKWMDIhoHv1uTXZUc1fxEfSHx-n9Di`):
   - `P1`: `naver/anny` v0.6.2 (Apache 2.0)
   - `P1`: `ahujasid/mcp-for-blender` v2.7.0 (MIT/GPL-3.0+)
   - `P2`: `microsoft/TRELLIS.2-4B` (MIT)
   - `P2`: `Flux159/mcp-game-asset-gen` (MIT)
   - `P3`: `nirholas/threews-3d-studio`
   - `P3`: Three.js `RoomEnvironment` / `PMREMGenerator` / `ContactShadows` / SSS addons
4. **Track W8-D (`OS8-Q4`):** Scaffold Blender MCP + `naver/anny` v0.6.2 Cycles render script reading `hb_universal_envelope` JSON directly (zero GPU rental cost).
5. **Track W8-E (`OS8-Q5`):** Wire one-click `Export 360° Turntable MP4` in the Universal Transfer Bar via staged `ccapture.js` / `hyperframes` / `poseforge`.

---

## 6. Deployment & GitHub Push Status

- Sandbox verified `/usr/bin/git` and `/usr/bin/npx` present; no `gh` CLI or live GitHub/Cloudflare API tokens in this container.
- All Edition 11 edits live in sandbox `ed06_site/` and are mirrored with visual proof directly in Drive `04_openspec`, ready for one-shot push to `jameswilsonotr-ship-it/hyper-barbie-studio` and Cloudflare Pages (`hyper-barbies.pages.dev`) once credentials are active.

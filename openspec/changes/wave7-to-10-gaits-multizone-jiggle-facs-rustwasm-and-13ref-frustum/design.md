# Design: Waves 7–10 Multi-Bay Architecture, Prior-Art Matrix & OS7-Q1..OS7-Q8 Ballot

## Context

1. **Wave 6.5 (`Edition 10`) Shipped Foundation**:
   - **31 Bespoke Baselines**: `22` human Coven profiles (`01 Bunny` through `21 Cheng Shi` from `SSOT_164B` Row 21 + unlocked `14C Gellica`; `14A Angela FROZEN`; non-human `17 Rook` excluded) + `9` verified Dec 24 `GP24` Run 15 characters (`23 Marisol Vega` through `31 Nadia Khoury`).
   - **Zero-Redeploy Cloudflare KV Preset Vault**: `hb-preset-vault` Cloudflare Worker + `HB_PRESET_VAULT_KV` (`< 250 KB` JSON footprint, avoiding the `96%` full `fleet-cryo-r2-202612` R2 bucket) serving live `GET/POST /api/presets/:slug` with `HTTP 423` freeze protection on `14a-angela`, paired with `BAY46_V3` (`bay46.morphometry.cad.v3`) JSON import/export, `Reset`, and `Email Preset`.
   - **First-Pass Gaits & 5-Zone Jiggle**: Live kinematic joint acceleration (`a = (v_t - v_{t-1})/dt`) driving damped harmonic response across `Breasts L/R`, `Glutes L/R`, `Inner/Posterior Thighs L/R`, `Lower Belly`, and `Triceps/Calves`.
2. **2025–2026 3D, Motion & Movie Prior-Art Audit**:
   - **Viral ~1.7 MB Rust AI-Agent 3D Suite (`wrong-nebula`)**:
     - `wrong-nebula/sculta` (`v0.4.7`, `9a2e4ca`, `1.7 MB` Rust / `0.9 MB` WASM, `Sculta-Pipe` DSL, 20 export formats): **GPL-3.0-or-later** -> MUST remain an external CLI/Colab sidecar + `.sculta` text export adapter (never linked into client JS).
     - `wrong-nebula/bonedry` (`d9e3474`, `1.50 MB` Rust / `693 KB` gz WASM `bonedry-3d`, **MIT OR Apache-2.0**): Zero-foot-slide Overgrowth stride-wheel locomotion, Holden closed-form springs, XPBD cloth/hair, and `.usda` (`UsdSkel` + `points.timeSamples`) + `.ue.glb`/`.godot.glb`/`.unity.glb` export -> SAFE to pin & self-host on Cloudflare Pages!
     - `wrong-nebula/hullyeah` (`v0.4.0`, `8f1f97c`, `1.5 MB` Rust / `567 KB` gz WASM `hullyeah-3d`, **MIT OR Apache-2.0**): Pure-quad retopology, UV packing, and `KHR_mesh_quantization` (`2.07x` `.glb` compression) -> SAFE to pin & self-host!
   - **Web Locomotion, Soft-Body & Deterministic MP4 Recording**:
     - `PabloMesquida/three-procedural-locomotion v0.12.0` (MIT, `0` deps, `0.1–0.2 ms/char`) + `@pixiv/three-vrm-animation v3.6.1` (MIT) + `100STYLE` BVH (`CC BY 4.0`).
     - `holtsetio/softbodies` (`5d304d3`, MIT, Three.js WebGPU + TSL tetrahedral volume-preserving soft-body solver).
     - `spite/ccapture.js v2.0.0` (MIT, 2026 WebCodecs H.264/AV1 MP4 + WebGL2 GPU motion blur; requires `hookDate: false`) + `Vanilagy/mediabunny` (MPL-2.0, `17 KB` gz, replacing deprecated `mp4-muxer`) + `@theatre/core` (Apache-2.0 runtime timeline).
3. **4-Day Fleet Frustum, FACS & OpenUSD Shader Integration**:
   - `Q1.4` `neck_01` socket (`DEC-01`): `362` oral verts (`136` teeth + `226` tongue) + `120` lashes + `ARKit-52` / `FACS AU1–AU64`.
   - `frustum_lod_culler.py` + `priority_ref_board_packer.py` (`rockstar-d1-d8-studio-pipeline v3.5.2`): `3` frustum zones × `6` camera yaws × `3` garment occlusion tiers -> `2048x1536` `#808080` Asymmetric `HERO_2X + SUPPORT_1X` 13-reference board (`F-07` area ratio `>= 1.85`).
   - `Sceneify v1.1 S0–S4` + `RQ_VIS_05` (`40/120/280/620 GSM` XPBD drape) + `RQ_VIS_06` (`3DSN-UVL-MPSD` surface-normal print & `cos(theta)` rigid logo lock).

## Goals / Non-Goals

- **Goals**:
  - Sequence Waves 7, 8, 9, and 10 cleanly so each bay delivers a self-contained, testable capability without destabilizing live `hyper-barbies.pages.dev`.
  - Enforce strict license hygiene (`MIT / Apache-2.0 / MPL-2.0 / CC0 / CC BY 4.0` in-browser; `GPL-3.0` external CLI/DSL firewall; `AGPL-3.0` & `CC BY-NC-ND` excluded).
  - Bridge 3D mesh/pose/camera telemetry directly into `13`-reference `F-07` boards and OpenUSD/Python high-end fabric & lighting passes while preserving `DEC-06` database isolation.
- **Non-Goals**:
  - Merging `v27_15`, `v27_14`, or Bay 23 databases (prohibited by `DEC-06`).
  - Mutating `14A Angela` (`FROZEN`) or Seat S11 Project Cavalry equine rigs.
  - Dumping binary video renders into `fleet-cryo-r2-202612` (`96%` full).

## Decisions

### OpenSpec Ballot (`OS7-Q1` through `OS7-Q8`) — Recommended Locks (`Option A`)

1. **`OS7-Q1` (Bay 7 Locomotion Architecture)**:
   - **Option A (Recommended)**: Hybrid Dual-Source Locomotion — combine zero-dependency procedural gait synthesis (`three-procedural-locomotion v0.12.0` + `bonedry-3d` stride-wheel zero-foot-slide solver) for continuous speed/stride/hip-sway/toe-touch sliders with curated `.vrma` motion clips (`@pixiv/three-vrm-animation` converted from commercial-safe `100STYLE` CC BY 4.0 BVH).
   - **Option B**: Baked static `.glb` animation clips only (heavier `.glb` payloads, no real-time stride or height adaptation across `5'4"` to `6'1"`).
2. **`OS7-Q2` (Bay 7 Full-Body Multi-Zone Adipose Soft-Tissue Solver)**:
   - **Option A (Recommended)**: Two-Gear Adipose Physics — Gear 1 runs deterministic 60 FPS CPU multi-zone acceleration-driven semi-implicit Verlet/Spring dynamics across all 5 fat-pad zones (`Breasts`, `Glutes`, `Inner/Posterior Thighs`, `Lower Belly`, `Triceps/Calves`) on every mobile/desktop WebGL2 device (auto-damped under `CLOTHING_GATED`, frozen to `0.000 mm` rest during `INSPECT_ONLY` & `D1-D8` plate exports); Gear 2 unlocks optional WebGPU tetrahedral volume-preserving soft-body simulation (`holtsetio/softbodies` TSL) on desktop WebGPU GPUs.
   - **Option B**: WebGPU-only tetrahedral physics (breaks mobile WebGL2 fallback and SwiftShader headless QA).
3. **`OS7-Q3` (Bay 7 Deterministic Zero-Server Movie Recording)**:
   - **Option A (Recommended)**: Client-Side Frame-Accurate WebCodecs MP4 Recorder (`ccapture.js v2.0.0` `TimeWarp` + `Vanilagy/mediabunny` H.264/AV1 MP4 muxer with `hookDate: false` + `@theatre/core` camera/keyframe tracks), downloading `.mp4` directly to the user's device or Drive without touching R2 storage.
   - **Option B**: Real-time `MediaRecorder` WebM stream only (drops frames on heavy shaders and lacks deterministic motion blur).
4. **`OS7-Q4` (Bay 8 `Q1.4` Facial Welding, `FACS / ARKit-52` & `362v` Oral Rig)**:
   - **Option A (Recommended)**: Modular `Q1.4` `neck_01` Socket Weld — keep the clean `13,524`-vertex headless/ovoid body `.glb` intact for `D4/D7` mannequin passes, and snap-weld a modular per-sister `Q1.4` Head Cartridge (`FACS AU1–AU64` + `ARKit-52` sparse blendshapes + `362`-vertex teeth/tongue + `120` lashes + Clean `MK0` `A2/A3` yaw texture projection) at the `neck_01` boundary loop (`0.000 mm` seam error), collapsing facial bones into `head` when exporting strict `53/55`-bone game `.glb`s.
   - **Option B**: Permanently fuse all `163` facial/oral bones and `362` teeth/tongue vertices into the base `D4` mannequin `.glb` (breaks `DEC-01` headless `D7` / clean `D4` clay workflows).
5. **`OS7-Q5` (Bay 9 Viral Rust/WASM 3D Modelers & Copyleft Firewall)**:
   - **Option A (Recommended)**: Self-host permissive MIT/Apache-2.0 WASM crates (`wrong-nebula/bonedry` `693 KB` gz, `wrong-nebula/hullyeah` `567 KB` gz, `elalish/manifold v4.0.0`) directly on `hyper-barbies.pages.dev/wasm/` AND add Adapter #11 (`SCULTA_PIPE_DSL` + `.usda` / `build123d` Python export) while keeping **GPL-3.0** `wrong-nebula/sculta v0.4.7` strictly isolated as an external CLI/Colab sidecar (`EL4CTEO/rust-blender-mcp` Apache-2.0 for headless Blender).
   - **Option B**: Bundle `sculta` WASM directly inside the studio JS bundle (triggers GPL-3.0 copyleft contamination across the entire Studio codebase).
6. **`OS7-Q6` (Bay 10 Python / OpenUSD High-End Fabric, Shadow & Camera Shaders)**:
   - **Option A (Recommended)**: Dual-Stage Shader Handoff — export `.usda` (`UsdSkel` + `RQ_VIS_05` `40/120/280/620 GSM` XPBD cloth tension + `RQ_VIS_06` `cos(theta)` rigid logo UV lock + focal-length `24/50/85/135mm` camera & key/rim/fill shadow rig) from `/studio/` to an off-box Python/Colab/Blender renderer (`build123d` / `Sceneify S0–S4` / `G0–G6`) for offline raytraced shadow & fabric passes.
   - **Option B**: Attempt full raytraced multi-bounce cloth & subsurface rendering inside mobile browser WebGL2 (thermal throttling and low SPP noise).
7. **`OS7-Q7` (Bay 10 `13`-Reference Frustum × Occlusion `D8` Hydration Board)**:
   - **Option A (Recommended)**: Embed 3D camera frustum & garment-occlusion telemetry (`CLOSEUP_HEAD_BUST | WAIST_UP_3Q | FULL_BODY_WIDE`, yaw `000/045/090/180°`, `EXPOSED_SKIN | PARTIAL_OCCLUSION | FULL_GARMENT_OCCLUSION`) into every `Slot D0` export and auto-pack the **13-Reference `2048x1536` `#808080` Asymmetric `HERO_2X + SUPPORT_1X` Board** (`frustum_lod_culler.py` + `priority_ref_board_packer.py`, enforcing **`F-07 >= 1.85`**) alongside `interop-bridge-envelope/v1` under strict `DEC-06` isolation.
   - **Option B**: Flat unweighted collage of all character plates without frustum culling (dilutes facial/fabric pixel budget and violates `F-07`).
8. **`OS7-Q8` (Cloudflare Preset Vault & Multi-Bay Rollout Sequence)**:
   - **Option A (Recommended)**: Keep live preset mutations on `hb-preset-vault` (Cloudflare Worker + `HB_PRESET_VAULT_KV`, `< 1 MB` JSON, zero R2 bloat, zero Pages redeploys for slider tweaks) and execute sequentially: **Bay 7 (Gaits + 5-Zone Soft-Tissue + MP4 Capture)** -> **Bay 8 (`Q1.4` FACS/ARKit-52 + `362v` Oral Head Weld)** -> **Bay 9 (Pinned Rust/WASM `bonedry`/`hullyeah` + `.usda`/`Sculta` Adapters)** -> **Bay 10 (`Sceneify/RQ_VIS` Python/USD Shaders + `13`-Ref `F-07` `D8` Hydration Automation)**.
   - **Option B**: Build Bays 7–10 simultaneously in one monolithic rewrite before testing individual bays.

## Data Model

```json
{
  "schema": "hb-multibay-envelope/v2-draft",
  "base_envelope": "hb-universal-character-envelope/v1",
  "cloud_vault_kv_key": "preset:14c-gellica",
  "bay7_motion_and_adipose": {
    "locomotion_engine": "three-procedural-locomotion@0.12.0+vrma",
    "gait_id": "RUN_2_5HZ",
    "zones_5": ["bust_lr", "glutes_lr", "thighs_lr", "lower_belly", "triceps_calves"],
    "solver_tier": "CPU_VERLET_60FPS | WEBGPU_TETRA_SOFTBODY",
    "recorder": "ccapture@2.0.0+mediabunny-mp4"
  },
  "bay8_q14_facs_head": {
    "socket_bone": "neck_01",
    "oral_submesh_verts": 362,
    "eyelash_verts": 120,
    "arkit52_weights": {},
    "facs_au_weights": {},
    "mk0_clean_face_lock_gaid": "GAID-A2-MK0-CLEAN-000"
  },
  "bay9_rust_wasm_exports": {
    "in_browser_wasm": ["bonedry-3d@d9e3474", "hullyeah-3d@0.4.0", "manifold-3d@4.0.0"],
    "external_gpl_firewall_dsl": "sculta-pipe@0.4.7",
    "usd_skel_export": true
  },
  "bay10_usd_and_13ref_frustum": {
    "frustum_zone": "WAIST_UP_3Q",
    "camera_yaw": "THREE_QUARTER_LEFT",
    "occlusion_tier": "PARTIAL_OCCLUSION",
    "focal_length_mm": 85,
    "cloth_gsm_preset": 120,
    "f07_hero_support_area_ratio_min": 1.85,
    "max_packed_references": 13,
    "dec06_non_merge_isolated": true
  }
}
```

## Risks / Trade-offs

- **GPL-3.0 Copyleft Contamination (`wrong-nebula/sculta` & `mcp-for-blender v2.4+`)** -> Mitigated by keeping `sculta` strictly outside the browser bundle (emitting text-only `Sculta-Pipe` scripts / `.usda`) and using Apache-2.0 `EL4CTEO/rust-blender-mcp` + MIT/Apache-2.0 `bonedry` and `hullyeah` in-browser.
- **`fleet-cryo-r2-202612` 96% Capacity (`9.63 / 10 GB`)** -> Mitigated by storing JSON presets in Cloudflare KV (`HB_PRESET_VAULT_KV`, `< 250 KB` for 31 profiles) and streaming recorded `.mp4` clips / `D1-D8` packs directly to local downloads or Google Drive.
- **Secondary Motion Polluting `0.1 mm` Anthropometry or `D4/D6A` Jigsaw Registration** -> Mitigated by enforcing `INSPECT_ONLY` (`0.000 mm` static rest equilibrium across all 5 adipose zones and gait bones) automatically whenever `0.1 mm` tape measurements or `Slot D0 -> D1..D8` / `13`-Ref exports run.

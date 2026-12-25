#!/usr/bin/env python3
"""
Scaffolds and strict-validates the Extended Multi-Bay OpenSpec Change Package:
  openspec/changes/wave7-to-10-gaits-multizone-jiggle-facs-rustwasm-and-13ref-frustum/
alongside wave6-unified-studio-dual-overlays-and-d1d8-bridge inside wave6_openspec_repo,
runs openspec_spark_validator.py --strict (0 errors, 0 warnings), syncs openspec_wave6_extracted
for GitHub backup, emits OPENSPEC_EXPLORE_WAVE7_TO_10_GAITS_FACS_RUSTWASM_AND_13REF_PIPELINE_2026-12-25.md,
and packages OPENSPEC_WAVE7_TO_10_EXTENDED_MULTIBAY_PACKAGE_2026-12-25.zip (< 8 MB) in output/.
"""
import sys
sys.dont_write_bytecode = True

import shutil
import subprocess
import zipfile
from pathlib import Path

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
INTER = ROOT / "artifacts/file_generation/ttl=63d/intermediate"
OUT = ROOT / "artifacts/file_generation/ttl=63d/output"
REPO = INTER / "wave6_openspec_repo"
EXTRACT = INTER / "openspec_wave6_extracted"
VALIDATOR = ROOT / "skills/user/openspec-explore/scripts/openspec_spark_validator.py"

CHG_ID = "wave7-to-10-gaits-multizone-jiggle-facs-rustwasm-and-13ref-frustum"
CHG_DIR = REPO / "openspec/changes" / CHG_ID
if CHG_DIR.exists():
    shutil.rmtree(CHG_DIR)
CHG_DIR.mkdir(parents=True, exist_ok=True)

(CHG_DIR / ".openspec.yaml").write_text(
    "schema: spec-driven\ncreated: 2026-12-25\nstatus: explore-proposed\n",
    encoding="utf-8",
)

proposal_md = """# Proposal: Extended Multi-Bay Roadmap (Waves 7–10) — Production Locomotion & Multi-Zone Soft-Tissue, Q1.4 FACS/ARKit-52 Facial Weld, Permissive Rust/WASM 3D Kernels, and 13-Reference Frustum × Python/USD D8 Bridge

## Why

Wave 6.5 (`Edition 10`, shipped live on `https://hyper-barbies.pages.dev/`) closes the immediate baseline gap across all **31 human profiles** (`22` Coven human characters including `21 Cheng Shi` and unlocked `14C Gellica` + `9` verified Dec 24 Agentify Run 15 `GP24` cohort profiles; keeping `14A Angela` strictly `FROZEN` and non-human `17 Rook` excluded), stands up a zero-redeploy **Cloudflare KV Live Preset Vault (`hb-preset-vault`)** + Original Bay 46 Breast CAD v3 (`bay46.morphometry.cad.v3`) JSON/Email/Reset workflow, wires first-pass procedural locomotion gaits (`Walk 1.2 Hz`, `Run 2.5 Hz`, `Toe-Touch Hinge`, `Hip-Sway`) driving 5-zone adipose jiggle, and exports Batch 1 (`Core 5 + 14C Gellica`) `Slot D0 -> D1..D8` studio packs.

To transform Hyper Barbies from an interactive 3D anthropometric mesh studio into a complete character-to-cinema production pipeline without bloating or breaking the unified `N=50+` UI, we need a clean, bay-by-bay OpenSpec roadmap (`Wave 7 -> Wave 10`) grounded in 2025–2026 open-source prior art and our past 4 days of fleet frustum, FACS, and OpenUSD shader engineering.

## What Changes

- **Bay / Wave 7 (`locomotion-multizone-softtissue-and-mp4-recorder`)**: Upgrades first-pass harmonic gaits to zero-foot-slide procedural locomotion (`PabloMesquida/three-procedural-locomotion v0.12.0`, MIT) + commercial-safe `.vrma` motion clips (`@pixiv/three-vrm-animation v3.6.1` + `100STYLE` CC BY 4.0 BVH), scales 5-zone adipose dynamics (`Breasts`, `Glutes`, `Inner/Posterior Thighs`, `Lower Belly`, `Triceps/Calves`) to optional WebGPU tetrahedral volume-preserving cages (`holtsetio/softbodies`, MIT), and adds deterministic client-side 60 FPS MP4 movie recording (`spite/ccapture.js v2.0.0` + `Vanilagy/mediabunny` MPL-2.0 + `@theatre/core` Apache-2.0).
- **Bay / Wave 8 (`q14-facs-arkit52-and-362v-oral-head-weld`)**: Replaces the neutral `#808080` ovoid studio head cap via the `DEC-01` `Q1.4` `neck_01` socket, welding per-sister facial topology, the `362`-vertex oral sub-mesh (`136` teeth + `226` tongue) + `120` eyelashes, dual `ARKit-52` + Ekman `FACS AU1–AU64` blendshape drivers, and Clean `MK0` `A2/A3` single-yaw face locks (`000/045/090/180°`).
- **Bay / Wave 9 (`permissive-rust-wasm-3d-kernels-and-sculta-firewall`)**: Pins and self-hosts the permissive `~1.5 MB` Rust/WASM 3D kernels (`wrong-nebula/bonedry` `693 KB` gz WASM MIT/Apache-2.0 for stride-wheel walks & `UsdSkel` `.usda` export; `wrong-nebula/hullyeah` `567 KB` gz WASM MIT/Apache-2.0 for pure-quad retopo & `2.07x` `KHR_mesh_quantization` `.glb` compression; `elalish/manifold v4.0.0` Apache-2.0 WASM booleans) while isolating copyleft `wrong-nebula/sculta v0.4.7` (`1.7 MB` Rust AI-agent `Sculta-Pipe` SDF modeler, **GPL-3.0-or-later**) behind an external `.sculta`/`.usda` adapter & CLI/Colab sidecar firewall.
- **Bay / Wave 10 (`python-usd-fabric-lighting-and-13ref-frustum-d8-bridge`)**: Connects `Slot D0` 3D exports directly into Python/OpenUSD fabric, BRDF lighting, shadow, and focal-length (`24/50/85/135mm`) camera shaders (`Sceneify v1.1 S0–S4`, `G0–G6`, `RQ_VIS_05` `40/120/280/620 GSM` XPBD cloth, `RQ_VIS_06` `cos(theta)` rigid logo lock) and the **13-Reference Camera-Frustum × Garment-Occlusion LOD Culler (`frustum_lod_culler.py` + `F-07 priority_ref_board_packer.py` `>= 1.85` hero area ratio)** for zero-drift `D8` photoreal hydration.

## Capabilities

- `locomotion-multizone-softtissue-and-mp4-recorder`: Zero-foot-slide procedural & `.vrma` locomotion gaits, 5-zone adipose soft-tissue physics (CPU spring + WebGPU tetrahedral mode), and zero-server 60 FPS WebCodecs MP4 capture.
- `q14-facs-arkit52-and-362v-oral-head-weld`: Modular `Q1.4` `neck_01` head/face boundary weld, `362`-vertex teeth/tongue + `120` lash sub-mesh, and dual `ARKit-52` + `FACS AU1–AU64` facial rig preserving `53/55`-bone game export compatibility.
- `permissive-rust-wasm-3d-kernels-and-sculta-firewall`: Self-hosted permissive Rust/WASM 3D crates (`bonedry-3d`, `hullyeah-3d`, `manifold-3d`) on Cloudflare Pages + GPL-3.0 firewall adapter for `wrong-nebula/sculta` `Sculta-Pipe` DSL and `gumyr/build123d` Python CAD.
- `python-usd-fabric-lighting-and-13ref-frustum-d8-bridge`: OpenUSD/Python `RQ_VIS_05/06` fabric/lighting/camera visualization + automated `13`-reference `frustum_lod_culler.py` & `F-07` `2048x1536` `#808080` Hero-2x reference board generation under strict `DEC-06` isolation.

## Impact

- Zero disruption to the live Edition 10 `/studio/` 5-tab layout (`Wave 7–10` capabilities slot cleanly into Tab 4 `Pose/Motion/Cam` and Tab 5 `D1-D8/USD/13-Ref`).
- Preserves 100% `14A Angela FROZEN` immutability, 100% `8`-fork upstream GitHub cleanliness, `SPK-01` secret hygiene, and `DEC-06` database non-merge isolation (`v27_15` vs `v27_14` vs Bay 23).
"""
(CHG_DIR / "proposal.md").write_text(proposal_md, encoding="utf-8")

design_md = """# Design: Waves 7–10 Multi-Bay Architecture, Prior-Art Matrix & OS7-Q1..OS7-Q8 Ballot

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
"""
(CHG_DIR / "design.md").write_text(design_md, encoding="utf-8")

specs_payload = {
    "locomotion-multizone-softtissue-and-mp4-recorder": """# Spec: Locomotion Gaits, 5-Zone Adipose Soft-Tissue Physics & Zero-Server MP4 Recorder (Bay 7)

## Purpose

Defines the zero-foot-slide procedural and `.vrma` locomotion system, the 5-zone acceleration-driven adipose soft-tissue solver (CPU 60 FPS + optional WebGPU tetrahedral volume preservation), and deterministic frame-stepped WebCodecs MP4 recording for Hyper Barbies Studio.

### Requirement: Hybrid Zero-Foot-Slide Procedural and VRMA Locomotion

The studio runtime SHALL drive the `55`-bone humanoid rig through continuous procedural gaits (`Idle`, `Walk`, `Run`, `Toe-Touch Hinge`, `Hip-Sway`, `Turn`, `Crouch`) and commercial-safe `.vrma` clips (`CC0` / `CC BY 4.0`) dynamically scaled to each character's stature (`1580 mm` to `1880 mm`) without foot sliding.

#### Scenario: Running gait drives stature-scaled joint kinematics

- **GIVEN** an unlocked profile such as `01 Bunny` (`1854.2 mm`) or `14C Gellica` (`1625.6 mm`) is active in `/studio/`
- **WHEN** the user activates `Run` or loads a `.vrma` locomotion clip
- **THEN** the locomotion solver MUST update pelvis, spine, hip, knee, ankle, shoulder, and elbow transforms per frame scaled by `stature_m / 1.7526` while keeping stance-phase foot contact locked to `y = 0.000 m`.

### Requirement: Five-Zone Acceleration-Driven Adipose Soft-Tissue Dynamics

The physics controller SHALL compute world-space joint acceleration across five anatomically weighted adipose zones (`Breasts L/R`, `Glutes L/R`, `Inner/Posterior Thighs L/R`, `Lower Belly`, and `Triceps/Calves`), honoring `CLOTHING_GATED`, `INSPECT_ONLY`, and `ALWAYS_ON` damping policies.

#### Scenario: Multi-zone jiggle responds to gait and freezes for D1-D8 inspection

- **GIVEN** `5-Zone Jiggle` is enabled during `Run (2.5 Hz)` or `Toe-Touch Hinge`
- **WHEN** joint acceleration impulses occur and the user subsequently triggers a `0.1 mm` measurement or `Slot D0 -> D1..D8` plate export
- **THEN** all five adipose zones MUST exhibit damped counter-phase excursion during motion and MUST snap deterministically to `0.000 mm` static rest equilibrium before any `D4/D6A/D7` plate or millimeter tape value is sampled.

### Requirement: Deterministic Zero-Server WebCodecs MP4 Movie Capture

The studio SHALL record deterministic 60 FPS H.264/AV1 `.mp4` turntable and gait movies in-browser via stepped virtual-clock capture (`ccapture.js v2.0.0` + `mediabunny` with `hookDate: false`) without dropping frames or writing video blobs to Cloudflare R2.

#### Scenario: Frame-stepped 60 FPS MP4 export completes cleanly

- **GIVEN** a character gait and camera keyframe path are active
- **WHEN** the user exports a `5.0 s` `60 FPS` movie clip
- **THEN** the recorder MUST step simulation time at exact `1/60 s` increments, mux all `300` frames client-side into a standard `.mp4` download, and write `0` bytes to `fleet-cryo-r2-202612`.
""",
    "q14-facs-arkit52-and-362v-oral-head-weld": """# Spec: Q1.4 Neck-Socket Facial Welding, FACS/ARKit-52 Blendshapes & 362v Oral Sub-Mesh (Bay 8)

## Purpose

Specifies the modular `Q1.4` `neck_01` head/face welding contract that replaces the neutral studio ovoid head with per-sister FACS/ARKit-52 expressive facial geometry, `362`-vertex teeth/tongue anatomy, `120` eyelashes, and Clean `MK0` `A2/A3` yaw locks while keeping headless `D7` and `53/55`-bone game exports 100% compatible.

### Requirement: Zero-Seam Q1.4 Neck Boundary Loop Welding

The head-welding subsystem SHALL attach modular per-sister `Q1.4` head cartridges at the `neck_01` perimeter vertex ring with `0.000 mm` positional seam error and Hermite-blended boundary normals across all 36 body morphs and heights.

#### Scenario: Toggle between headless D7, studio ovoid, and welded Q1.4 FACS head

- **GIVEN** any unlocked character profile is loaded in `/studio/`
- **WHEN** the user switches Head Mode between `OVOID_GRAY`, `HEADLESS_D7`, and `WELDED_Q14_FACS`
- **THEN** the `neck_01` boundary vertices MUST remain `0.000 mm` coincident with the torso mesh in `WELDED_Q14_FACS`, hide cleanly above `neck_01` in `HEADLESS_D7`, and block mutations when `14A Angela` (`FROZEN`) is selected.

### Requirement: Dual ARKit-52 and Ekman FACS AU1-AU64 Expression & 362v Oral Rig

Each `Q1.4` head cartridge SHALL expose sparse `ARKit-52` and `FACS AU1–AU64` morph targets alongside the `362`-vertex oral sub-mesh (`136` upper/lower teeth + `226` tongue) and `120` eyelash vertices, collapsing internal facial bones into `head` on `53/55`-bone game `.glb` export.

#### Scenario: Viseme and FACS action units deform face and oral cavity cleanly

- **GIVEN** `WELDED_Q14_FACS` mode is active with the `362`-vertex oral sub-mesh attached
- **WHEN** `jawOpen` (`AU26`) and `smile` (`AU12`) weights are applied and exported to `VRM_55BONE`
- **THEN** the jaw, lips, tongue, and cheeks MUST deform without teeth-through-cheek penetration and the exported `.glb` MUST preserve exact `55`-bone game-engine hierarchy with sparse facial morph targets.
""",
    "permissive-rust-wasm-3d-kernels-and-sculta-firewall": """# Spec: Self-Hosted Permissive Rust/WASM 3D Kernels & Sculta GPL-3.0 Sidecar Firewall (Bay 9)

## Purpose

Governs SHA-pinned self-hosting of permissive (`MIT OR Apache-2.0`) Rust/WASM 3D crates (`wrong-nebula/bonedry`, `wrong-nebula/hullyeah`, `elalish/manifold`) on Cloudflare Pages alongside a strict copyleft-isolated export adapter for `wrong-nebula/sculta` (`GPL-3.0-or-later`) and `gumyr/build123d` (`Apache-2.0`).

### Requirement: Self-Hosted Permissive Rust/WASM Kernels on Cloudflare Pages

Hyper Barbies Studio SHALL pin by full 40-character Git SHA and self-host only permissive (`MIT`, `Apache-2.0`, `MPL-2.0`, `CC0`) WASM 3D modules (`bonedry-3d`, `hullyeah-3d`, `manifold-3d`) inside `/wasm/` for client-side `UsdSkel` `.usda` export, pure-quad retopology, and `KHR_mesh_quantization` `.glb` compression.

#### Scenario: In-browser hullyeah quantization and bonedry USDA export run offline-capable

- **GIVEN** a morphed character mesh and dual overlays in `/studio/`
- **WHEN** the user invokes `Quantized GLB (hullyeah)` or `UsdSkel .USDA (bonedry)` export
- **THEN** the self-hosted `/wasm/` module MUST compress or serialize the character client-side with `>= 1.8x` `.glb` byte reduction and valid `UsdSkel` joint/morph prims without external CDN calls.

### Requirement: Strict GPL-3.0 Copyleft Sidecar Firewall for Sculta DSL

The studio codebase MUST NOT link, bundle, or import `GPL-3.0` or `AGPL-3.0` binaries (`wrong-nebula/sculta`, `mcp-for-blender v2.4+`, `chili3d`) into its client JavaScript; interaction with `sculta` SHALL occur exclusively through plain-text `Sculta-Pipe` DSL / `.usda` / `.glb` file export and isolated CLI/Colab execution.

#### Scenario: Adapter exports clean Sculta-Pipe script without GPL bundle linkage

- **GIVEN** the Universal Transfer Bar is set to `SCULTA_PIPE_DSL`
- **WHEN** the user exports a character + accessory scene for AI-agent Boolean/SDF refinement
- **THEN** the adapter MUST emit a standalone plain-text `.sculta` / `.usda` payload while automated license auditing confirms `0` `GPL-3.0` or `AGPL-3.0` modules exist inside `site/`.
""",
    "python-usd-fabric-lighting-and-13ref-frustum-d8-bridge": """# Spec: Python/OpenUSD Fabric & Camera Shaders and 13-Reference Frustum D8 Hydration Bridge (Bay 10)

## Purpose

Connects `Slot D0` 3D character, pose, camera-lens, and cloth exports into Python/OpenUSD high-end fabric/BRDF/shadow visualization (`Sceneify S0–S4`, `RQ_VIS_05/06`) and the automated 13-Reference Camera-Frustum × Garment-Occlusion LOD Culler (`frustum_lod_culler.py` + `F-07 priority_ref_board_packer.py`) under strict `DEC-06` database non-merge isolation.

### Requirement: OpenUSD Fabric GSM, Rigid Logo UV Lock & Focal-Length Lighting Export

The `Slot D0` exporter SHALL emit OpenUSD `.usda` scene descriptors encoding `RQ_VIS_05` cloth GSM drape tiers (`40 / 120 / 280 / 620 GSM`), `RQ_VIS_06` `cos(theta)` rigid logo surface-normal locks (flagging `> 60°` curvature for OpenCV TPS escalation), 3-point shadow lighting, and calibrated lens focal lengths (`24mm`, `50mm`, `85mm`, `135mm`).

#### Scenario: Exporting an 85mm portrait OpenUSD stage with 120 GSM swimsuit parameters

- **GIVEN** `01 Bunny` or `02 Olivia` is posed in `G2_ORANGE_GIRL` with an `85mm` camera preset
- **WHEN** the user exports the `Sceneify / OpenUSD Stage` packet
- **THEN** the generated `.usda` file MUST contain exact `focalLength = 85.0`, `RQ_VIS_05` `120 GSM` stretch/shear stiffness attributes, and `RQ_VIS_06` Z-order (`D4=10, D5=20, D6=40`) metadata ready for Python/Blender offline rendering.

### Requirement: Automated 13-Reference Frustum Culling and F-07 Hero-2x Board Packing

Every `Slot D0 -> D1..D8` hydration export SHALL classify camera frustum zone, camera yaw, and garment occlusion tier (`frustum_lod_culler.py`), pack at most `13` prioritized visual references onto a `2048x1536` `#808080` Asymmetric `HERO_2X + SUPPORT_1X` board with `F-07` area ratio `>= 1.85`, and preserve strict `DEC-06` database isolation.

#### Scenario: Waist-up clothed shot culls occluded lower-body refs and passes F-07 >= 1.85

- **GIVEN** a character is framed in `WAIST_UP_3Q` at `THREE_QUARTER_LEFT` yaw wearing `FULL_GARMENT_OCCLUSION`
- **WHEN** the `13-Ref D8 Hydration Pack` builder runs
- **THEN** occluded lower-limb and Slot A/B bare-skin isolates MUST be pruned automatically, total packed references MUST NOT exceed `13`, `avg_hero_cell_area_px / avg_support_cell_area_px` MUST be `>= 1.85`, and `0` direct cross-writes SHALL occur between `v27_15`, `v27_14`, and Bay 23.
""",
}

for cap_name, spec_txt in specs_payload.items():
    cdir = CHG_DIR / "specs" / cap_name
    cdir.mkdir(parents=True, exist_ok=True)
    (cdir / "spec.md").write_text(spec_txt, encoding="utf-8")

tasks_md = """# Tasks: Extended Multi-Bay Roadmap (Wave 6.5 Completed -> Waves 7–10 Execution Plan)

## 1. Wave 6.5 / Edition 10 Immediate Foundation (Completed & Live)

- [x] 1.1 Reconcile all **22 human Coven profiles** (adding `21 Cheng Shi` from `SSOT_164B` Row 21 alongside `14C Gellica` unlocked clone, keeping `14A Angela` strictly `FROZEN` and non-human `17 Rook` excluded) + all **9 verified Dec 24 GP24 Run 15 profiles** (`#23..#31` = **31 distinct `0.1 mm` + Slot A + Slot B + `bay46.morphometry.cad.v3` baselines**).
- [x] 1.2 Deploy live zero-redeploy **Cloudflare KV Preset Vault (`hb-preset-vault` + `HB_PRESET_VAULT_KV`)** pre-seeded with all 31 profiles (`Cloud Load`, `Cloud Save`, `Reset`, `{ } Bay46 JSON`, `Email Preset`) without touching `96%`-full `fleet-cryo-r2-202612`.
- [x] 1.3 Ship first-pass procedural locomotion gaits (`Idle`, `Walk 1.2 Hz`, `Run 2.5 Hz`, `Toe-Touch Hinge`, `Hip-Sway`) + 5-zone adipose soft-tissue jiggle (`Breasts`, `Glutes`, `Thighs`, `Lower Belly`, `Triceps/Calves`) + Batch-1 `Slot D0 -> D1..D8` 6-character studio packs (`01 Bunny`, `02 Olivia`, `03 Vesper`, `04 Valerie`, `13 Olette`, `14C Gellica`) to Cloudflare Pages, GitHub, and Google Drive.

## 2. Bay / Wave 7 — Production Locomotion, WebGPU Tetrahedral Soft-Tissue & 60 FPS MP4 Recorder

- [ ] 2.1 Pin and Vendor `PabloMesquida/three-procedural-locomotion v0.12.0` (MIT) + `@pixiv/three-vrm-animation v3.6.1` (MIT) and convert 12 curated `100STYLE` (`CC BY 4.0`) BVH gaits into stature-adaptive `.vrma` clips (`0.00 m/s` foot slide).
- [ ] 2.2 Add Gear-2 WebGPU tetrahedral volume-preserving adipose cages (`holtsetio/softbodies` MIT TSL) alongside Gear-1 60 FPS CPU Verlet 5-zone jiggle, preserving auto-freeze (`0.000 mm`) on `INSPECT_ONLY` and `D1-D8` exports.
- [ ] 2.3 Wire client-side 60 FPS frame-stepped MP4 movie capture (`spite/ccapture.js v2.0.0` `TimeWarp` + `Vanilagy/mediabunny` H.264/AV1 MP4 muxer with `hookDate: false` + `@theatre/core` camera keyframes).

## 3. Bay / Wave 8 — Q1.4 Neck-Socket Facial Welding, FACS/ARKit-52 & 362v Oral Sub-Mesh

- [ ] 3.1 Build the `Q1.4` `neck_01` boundary-loop welder (`0.000 mm` seam error + Hermite normal blend) supporting `OVOID_GRAY`, `HEADLESS_D7`, and `WELDED_Q14_FACS` modes.
- [ ] 3.2 Attach the `362`-vertex MPFB2 oral sub-mesh (`136` teeth + `226` tongue) + `120` eyelashes and compile sparse `ARKit-52` + Ekman `FACS AU1–AU64` morph targets (`53/55`-bone compatible).
- [ ] 3.3 Project per-sister Clean `MK0` `A2/A3` single-yaw face locks (`000/045/090/180°`) and modular `D3` makeup tiers onto the welded `Q1.4` head cartridges (`14A Angela FROZEN` protected).

## 4. Bay / Wave 9 — Self-Hosted Permissive Rust/WASM 3D Kernels & Sculta GPL-3.0 Firewall

- [ ] 4.1 Pin by 40-char Git SHA, compile/vendor WASM binaries, and self-host `wrong-nebula/bonedry` (`d9e3474`, MIT/Apache-2.0, `693 KB` gz), `wrong-nebula/hullyeah` (`v0.4.0`, `8f1f97c`, MIT/Apache-2.0, `567 KB` gz), and `elalish/manifold v4.0.0` (Apache-2.0) under `/wasm/`.
- [ ] 4.2 Add Adapter #11 (`SCULTA_PIPE_DSL` + `UsdSkel .USDA` + `build123d v0.15.0` Python CAD) to `hb_adapters_all.js` while enforcing the automated CI check (`0` `GPL-3.0`/`AGPL-3.0` files in `site/`) to keep `wrong-nebula/sculta v0.4.7` strictly isolated as an external CLI/Colab sidecar.

## 5. Bay / Wave 10 — Python/OpenUSD Fabric/Lighting Visualization & 13-Ref Frustum D8 Bridge

- [ ] 5.1 Wire OpenUSD `.usda` stage export encoding `RQ_VIS_05` (`40/120/280/620 GSM` XPBD cloth surrogates), `RQ_VIS_06` (`3DSN-UVL-MPSD` surface-normal print & `cos(theta)` rigid logo lock), 3-point shadow lighting, and `24/50/85/135mm` camera lenses for Python/Colab/Blender (`EL4CTEO/rust-blender-mcp` Apache-2.0) rendering.
- [ ] 5.2 Integrate `frustum_lod_culler.py` + `priority_ref_board_packer.py` (`F-07 >= 1.85` hero-to-support area ratio, max `13` refs on `2048x1536` `#808080` canvas) directly into Batch-2 (`Remaining 25 Profiles`) `Slot D0 -> D8` photoreal hydration packs under strict `DEC-06` non-merge isolation.
"""
(CHG_DIR / "tasks.md").write_text(tasks_md, encoding="utf-8")

# Validate ENTIRE OpenSpec repo (both Wave 6 and Wave 7-10 changes!) with --strict
res = subprocess.run(
    ["python3", "-B", str(VALIDATOR), str(REPO), "--strict"],
    capture_output=True,
    text=True,
)
print("VALIDATOR STDOUT:\n", res.stdout)
if res.returncode != 0:
    print("VALIDATOR STDERR:\n", res.stderr)
    raise SystemExit(res.returncode)

# Commit inside wave6_openspec_repo git repo
subprocess.run(["git", "add", "-A"], cwd=str(REPO), check=True)
subprocess.run(
    ["git", "commit", "-m", "feat(openspec): Wave 7-10 Extended Multi-Bay Roadmap (Gaits, 5-Zone Soft-Tissue, MP4, Q1.4 FACS, Rust/WASM & 13-Ref Frustum D8 Bridge)"],
    cwd=str(REPO),
    check=False,
)

# Sync openspec_wave6_extracted so GitHub push backs up both Wave 6 and Wave 7-10 OpenSpecs!
if EXTRACT.exists():
    shutil.rmtree(EXTRACT)
shutil.copytree(REPO / "openspec", EXTRACT / "openspec")

# Write comprehensive standalone raw Markdown master spec & package < 8 MB .zip in output/
raw_md_out = OUT / "OPENSPEC_EXPLORE_WAVE7_TO_10_GAITS_FACS_RUSTWASM_AND_13REF_PIPELINE_2026-12-25.md"
combined_md = "\n\n".join([
    "# OpenSpec Explore & Multi-Bay Master Plan (Wave 6.5 Edition 10 Live + Waves 7–10 Architecture & OS7-Q1..OS7-Q8 Ballot)",
    proposal_md,
    design_md,
    *specs_payload.values(),
    tasks_md,
])
raw_md_out.write_text(combined_md, encoding="utf-8")

zip_out = OUT / "OPENSPEC_WAVE7_TO_10_EXTENDED_MULTIBAY_PACKAGE_2026-12-25.zip"
with zipfile.ZipFile(zip_out, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    for fp in sorted((REPO / "openspec").rglob("*")):
        if fp.is_file():
            zf.write(fp, fp.relative_to(REPO).as_posix())

print(f"Wrote {raw_md_out.name}: {raw_md_out.stat().st_size:,} B")
print(f"Wrote {zip_out.name}: {zip_out.stat().st_size:,} B")

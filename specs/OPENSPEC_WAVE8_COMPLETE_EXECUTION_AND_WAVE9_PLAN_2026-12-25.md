# Hyper Barbies 3D Studio — Wave 8 Complete Execution Report, Smuggler's Cove Pin Ledger & Wave 9 Plan

- **Date:** 2026-12-25
- **Edition / Wave:** Edition 11 / Wave 8 (`PRJ-HB-W8-A` .. `PRJ-HB-W8-E` Executed & Visually Verified)
- **Live Hub (Ed 10 Production):** [hyper-barbies.pages.dev](https://hyper-barbies.pages.dev/) (Deploy `7c0efdef-fed1-493e-9439-8868513eda3d`)
- **Preset Vault Worker:** [hb-preset-vault.james-wilson-otr.workers.dev/api/presets](https://hb-preset-vault.james-wilson-otr.workers.dev/api/presets)
- **GitHub Backup:** [jameswilsonotr-ship-it/hyper-barbie-studio@661dde4c](https://github.com/jameswilsonotr-ship-it/hyper-barbie-studio/commit/661dde4cf147eb79070d6e7a653999f682b3533f)
- **Canonical Drive Folder (`04_openspec`):** [`1-N06QOnSafTmma3PoGfD6CWjHmZIwKU-`](https://drive.google.com/drive/folders/1-N06QOnSafTmma3PoGfD6CWjHmZIwKU-)
- **Smuggler's Cove `repos/` Folder:** [`1t0VKWMDIhoHv1uTXZUc1fxEfSHx-n9Di`](https://drive.google.com/drive/folders/1t0VKWMDIhoHv1uTXZUc1fxEfSHx-n9Di)
- **Registry Anchor:** Sealed in Tip `W124` (`1Hy22k8yR7dcY2slZi6zKD93WxPkod_TM`) under `PRJ-OLIVIA-DEC24-01` + `PRJ-HB-*` (`status: ACTIVE`; human gates `LIVE_DEPLOY_OR_DNS:SLOT_CF_WORKERS_DEPLOY_TOKEN` respected; zero unapproved `FINISHED` transitions).
- **Non-Touch & Safety Locks Verified:** `14A Angela [FROZEN]` strictly read-only, `DEC-06` isolation intact, `0` Blogger posts, `0` `project_registry_v2` mutations from this thread, `0` Seat S11 Cavalry touches, `0` `061573.xyz` touches, `0` raw secrets.

---

## 1. Executive Summary Across All 5 Wave 8 Tracks (`W8-A` through `W8-E`)

| Track | Registry ID | What Was Built & Verified | Key Verification Proof |
| :---: | :--- | :--- | :--- |
| **W8-A** | `PRJ-HB-W8-A` | Dialed `keyLight` (`1.35` &rarr; `0.95`), `fillLight` (`0.62` &rarr; `0.46`), `HemisphereLight` (`0.78` &rarr; `0.58`), and `toneMappingExposure` (`1.06` &rarr; `0.92`) for rich clavicle/rib-cage/abdomen micro-shading; shifted physical yardstick wall (`x=-0.84, y=0.98, z=-0.40, maxH=2.12m`) cleanly below top toolbar; widened `/anny/app.html` side-by-side X-spacing (`-0.48/+0.48` &rarr; `-0.58/+0.58`, `+0.20 m` clearance). | Headless Chromium Panels 1, 3, 4, 6 (`WAVE8_COMPLETE_6PANEL_VERIFICATION_GRID_2026-12-25.png`); awaiting `SLOT_CF_WORKERS_DEPLOY_TOKEN` for live Cloudflare Pages push. |
| **W8-B** | `PRJ-HB-W8-B` | Built `assets/hb_wave8_graphics_and_video.js` (procedural 6-face softbox `RoomEnvironment` `CubeTexture` + WebGL2 `onBeforeCompile` separate dermal wrap + grazing translucency SSS with strict `#808080` Clay isolation guard) **AND** native **Three.js `r188` ES Module Lab** (`/studio/r188.html`) using `PMREMGenerator.fromScene(new RoomEnvironment(), 0.04)` (`256px` GGX) + dual-lobe `sheen`. | `THREE.REVISION: r188` live in Panel 5 (`meshes: 2`); Panel 2 verified `uSSSEnabled = 0` and `envMapIntensity = 0` in `CLAY_808080`. |
| **W8-C** | `PRJ-HB-W8-C` | Fetched, SHA-256 Merkle-pinned, split into **11 independent `<= 6.8 MB` `.zip` shards**, offline-hydration smoke-tested, and uploaded **6 Wave 8 packages** + stamped manifests + READMEs into `Smuggler's Cove/repos/`. Also audited existing `wheels/` & `models/` to reuse `trimesh-5.2.1`, `kornia-0.9.2`, `kornia_rs-0.2.0`, `lpips-0.1.4`, and `usd_core-26.11`. | Master Manifest [`1TkX5FjGTPtaySSXwuqyBZuaObAS49-_P`](https://drive.google.com/file/d/1TkX5FjGTPtaySSXwuqyBZuaObAS49-_P/view?usp=drivesdk) + Master Index [`1X3hbCgasreU4FKfGLR1kmCiB91T4UnJwSsOEvZLkJuA`](https://docs.google.com/document/d/1X3hbCgasreU4FKfGLR1kmCiB91T4UnJwSsOEvZLkJuA/edit?usp=drivesdk). |
| **W8-D** | `PRJ-HB-W8-D` | Built & self-tested `tools/hb_blender_anny_cycles_bridge.py` (`hb_universal_envelope` &rarr; `naver/anny` v0.6.2 `local_changes="all"`, `phenotypes="all"` + `ahujasid/mcp-for-blender` `localhost:9876` Cycles Principled BSDF v2 `RANDOM_WALK_SKIN` + `AgX`) and `tools/hb_trellis2_colab_a100_runner.py` (`TRELLIS.2-4B` `o_voxel.postprocess.to_glb` with T4 blocker, L4 `1024_cascade` vs A100 `1024`, and DINOv3 `HF_TOKEN` preflight). | `--selftest` PASSED on both scripts; generated `bpy` verified via Python `compile()`. |
| **W8-E** | `PRJ-HB-W8-E` | Self-hosted `Vanilagy/mediabunny` (`v1.66.8`, replacing deprecated `mp4-muxer`) and wired 1-click **`🎬 Export 360° MP4`** directly inside `hb_universal_dock.js` across all hosted apps (WebCodecs `VideoEncoder` H.264 + `Mp4OutputFormat` primary with zero COOP/COEP headers; frame-stepped `MediaRecorder` fallback). | Real H.264 MP4 encoded in headless Chromium (`01_BUNNY_WAVE8_360_TURNTABLE_30FPS.mp4`, `821,237 B`, `632x782`, `30 FPS`, `60` frames). |

---

## 2. Track W8-C — Complete Smuggler's Cove Pinned Repository Ledger (`<= 6.8 MB` Shards)

All 11 `.zip` shards, 6 stamped `_COVE_PIN_MANIFEST.json` files (zero `PENDING_STAMP`), and 6 `_COVE_PIN_README.md` files are live in [`Smuggler's Cove / repos`](https://drive.google.com/drive/folders/1t0VKWMDIhoHv1uTXZUc1fxEfSHx-n9Di):

| # | Package Slug & Upstream | Exact Commit / Version & License | Shards | Payload Bytes | Merkle Root (16) | Stamped Manifest JSON & Shard Drive Links |
| :-: | :--- | :--- | :-: | --: | :--- | :--- |
| **01** | `naver-anny` ([naver/anny](https://github.com/naver/anny)) | `v0.6.2` (`8f35dc2df1c4062fd2fae86734f9705de50c0c2b`) &bull; **Apache-2.0** (MPFB2 data CC0; SOMA Apache-2.0; optional `smplx` non-commercial excluded) | 4 | 22,407,132 | `d5375565cea929d2` | [Manifest](https://drive.google.com/file/d/1tMVnCGizJ8e52ptGJ0B158GwCuLCz2du/view?usp=drivesdk) &bull; [p001](https://drive.google.com/file/d/1yssb1pWdDdqIYFvEXChSg0lIgchb6KQC/view?usp=drivesdk), [p002](https://drive.google.com/file/d/1vVvqP7IMWIVC7JGmj13BtOmUxMb9WKUQ/view?usp=drivesdk), [p003](https://drive.google.com/file/d/1nN29_ciQfY7DCW3EIzIjWz94Hz4xqEQs/view?usp=drivesdk), [p004](https://drive.google.com/file/d/1hhRExK0BCnJr2-Mi2eGVa3OHg6XMhl9s/view?usp=drivesdk) |
| **02** | `ahujasid-mcp-for-blender` ([ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)) | `v2.7.0` (`ed60f22a78d1a30e57178622092dcb6bda0fa9e6`) &bull; **GPL-3.0-or-later** (`LICENSE` + `LICENSE-MIT`) | 1 | 1,817,504 | `1d59f75047e7dd62` | [Manifest](https://drive.google.com/file/d/1JM6tRuIqAf5H1tDA4aFX1G7g5CzqsGSR/view?usp=drivesdk) &bull; [p001](https://drive.google.com/file/d/1X1m2Zaz789fxnk_nWOi7VaEAn0ln_rfO/view?usp=drivesdk) |
| **03** | `microsoft-trellis2-code` ([microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2)) | `git-75fbf01830` (`75fbf0183001ed9876c8dbb35de6b68552ee08bd`) &bull; **MIT** (Note: HF `facebook/dinov3-vitl16-pretrain-lvd1689m` backbone is gated under Meta DINOv3 License) | 3 | 13,893,712 | `18934c23eb2bfdb2` | [Manifest](https://drive.google.com/file/d/1zLcLl7y_0FaSWw__zs1U8JzbK8PT-U_d/view?usp=drivesdk) &bull; [p001](https://drive.google.com/file/d/1kF_cdiEUpwcXBmpexxgQghDEVbOFIu27/view?usp=drivesdk), [p002](https://drive.google.com/file/d/1DElQQSvsGlp9IXsPcI62zISC4gA1FmVk/view?usp=drivesdk), [p003](https://drive.google.com/file/d/1aqYnhQibwludONBTsfixnBxUhVDskS7S/view?usp=drivesdk) |
| **04** | `flux159-mcp-game-asset-gen` ([Flux159/mcp-game-asset-gen](https://github.com/Flux159/mcp-game-asset-gen)) | `v0.1.0` (`7cca72503ec58125af0f303b0c83a976672dc20a`) &bull; **MIT** | 1 | 1,034,304 | `556ec9b8f2070053` | [Manifest](https://drive.google.com/file/d/1ttIAdzGFjOJ9FN47o3MCf4gLNrRzajYt/view?usp=drivesdk) &bull; [p001](https://drive.google.com/file/d/1q4pgOmF7PEeh_nwkVkHmgHKv3Bb6js-O/view?usp=drivesdk) |
| **05** | `nirholas-threews-mcp-spec` ([nirholas/three.ws](https://github.com/nirholas/three.ws)) | `v1.5.3` (`4181bf35312bd1bbea18020c5873801accd31580`) &bull; **Apache-2.0** (Sparse pin of `docs/mcp-3d-studio.md` + metadata; full monorepo is 3.62 GB; HTTP MCP is `https://three.ws/api/mcp-3d`) | 1 | 125,392 | `875d724856d9c444` | [Manifest](https://drive.google.com/file/d/1huRCwMxMGBPd_Y0SMW9pYrsP5sSpe5Ea/view?usp=drivesdk) &bull; [p001](https://drive.google.com/file/d/19lV6T9JglJe8qCS3OMUEZw0XCKMIRjOF/view?usp=drivesdk) |
| **06** | `three-r188-mediabunny-ccapture` (`mrdoob/three.js` + `Vanilagy/mediabunny` + `spite/ccapture.js`) | `three@0.188.0` (MIT) + `mediabunny@1.66.8` (`b9841632e8`, MPL-2.0) + `ccapture.js` v2.0.0 (`f4e25a7fca`, MIT) | 1 | 3,093,152 | `06c218d0` (re-sharded w/ `three.module.js` + `RoomEnvironment.js` + `SkeletonUtils.js`) | [Manifest](https://drive.google.com/file/d/11mQMZDHiB0528K_bsrnPFybSFZ0ciHGC/view?usp=drivesdk) &bull; [p001](https://drive.google.com/file/d/1si5aTEQabyuIlisqJ4-Lu85z84OBRCaZ/view?usp=drivesdk) |

### Reusable Existing Smuggler's Cove Assets Verified (No Duplication)
- **`wheels/` (`1NTMHnr_2nP72RC14et85bIN9aZ1VlBrw`):** `trimesh-5.2.1` (`1fEuGu9gPQqAsid445aMd3j99u00Aq1Uo`), `kornia-0.9.2` (`1ZAU2LN-vyrwdTLOjfcLclRxZexsz6vFQ`), `kornia_rs-0.2.0` (`1XtB5Z2JFLyCqbYqbnh7cQr2lMZG0wBCF`), `lpips-0.1.4` (`1mAo5t7LYb8HYR9JgP2IF6k4W2joVpjg4`), `usd_core-26.11-cp311` (4 parts: `1tWAENqwiFY8KuCyE3FErY4kD0QLb4Dv8`..`1_3Zi8_BJkXL-Jk9GMrkJTq6BZ4wQH_tx`), `usd_core-26.11-cp312` (`wheels/optional/` `1wOO8t0NigzdEoTY0hski9RUe1EKphWB-`), plus `imageio`, `scipy`, `numpy`, `Pillow`, `opencv-python-headless` (`POWER_STACK.md` `16Lpjdkk2KVj6o6L8auM9e6HsjGuiZntq`).
- **Important Cove Audit Caveats:**
  1. `torch-2.14.1+cpu` (25 parts) and `torchvision-0.29.1+cpu` in `wheels/` are **CPU-only** — unusable for CUDA `TRELLIS.2-4B`.
  2. `00_SMUGGLERS_COVE_NTTG_ONNX_MEDIA_PACK_SPEC.md` (`1YrM4XO40ndOogRVGl7LVUPNDwzlWFGvh2yuq8Bxmxv0`) previously claimed `blender` and `vips` wheels existed in `wheels/`; direct `parentId` query confirmed **neither is present**.

---

## 3. Deep Technical Verification & Practitioner Traps Across Every Stack

### A. Browser Graphics: Three.js `r188`, `RoomEnvironment` PMREM, SSS & WebGPU
- **Procedural Softbox IBL (Zero `.hdr` Network Fetch):** Official `RoomEnvironment.js` (`three@0.188.0`, Dec 22, 2026, MIT) constructs an internal `Scene` offset at `y = -3.5` with a `PointLight(0xffffff, 900, 28, 2)` and 6 instanced softbox reflectors, baked once at startup via `PMREMGenerator.fromScene(envScene, 0.04)` (`256px` cube faces, Heitz 2018 GGX mip filtering). Always dispose `envScene` and `pmremGenerator` immediately, and call `envRT.dispose()` on teardown.
- **Dermal SSS & `#808080` Clay Isolation Guard:** Mixing wrap diffuse and backlight into one Lambert term washes skin into flat plastic. Our `hb_wave8_graphics_and_video.js` keeps warm sub-epidermal terminator scatter and grazing rim scatter separate and clamped (`[0.0, 0.16]`), and automatically forces `uSSSEnabled = 0.0`, `scene.environment = null`, and `envMapIntensity = 0.0` whenever `CLAY_808080`, `TAILOR_2E2E2E`, `WIREFRAME`, or `hollowHoldoutD6A` runs.
- **Why WebGL2 Stays Primary Over `WebGPURenderer` in Wave 8:** Although `WebGPURenderer` (`three/webgpu` + `three/tsl` + `MeshSSSNodeMaterial`) reached ~84% browser support in late 2026 (Chrome 113+, Android 121+, Linux Chrome 144+, Firefox 141+ Win, Safari 26+), `WebGPURenderer` **drops `onBeforeCompile`, `ShaderMaterial`, and `RawShaderMaterial` on BOTH its WebGPU and WebGL2 fallback backends**. Keeping `WebGLRenderer` primary preserves 100% of our existing custom overlays while `/studio/r188.html` stages our `r188` ESM path.

### B. Browser Deterministic Video Export: WebCodecs + `Mediabunny` vs. `MediaRecorder` vs. `ffmpeg.wasm`
- **Critical Deprecation Caught:** `Vanilagy/mp4-muxer` (`5.2.2`, Sept 2025) is officially **deprecated** in favor of **[`Vanilagy/mediabunny`](https://github.com/Vanilagy/mediabunny)** (`v1.66.8`, Dec 16, 2026, MPL-2.0 weak copyleft, 0 dependencies, ~5.1 kB tree-shaken).
- **Why WebCodecs + `Mediabunny` Wins on Cloudflare Pages:**
  1. **Zero `SharedArrayBuffer` / COOP / COEP `_headers` trap:** `ffmpeg.wasm` multi-thread (`core-mt`) requires `Cross-Origin-Opener-Policy: same-origin` + `Cross-Origin-Embedder-Policy: require-corp`, which breaks cross-origin assets and risks Cloudflare Pages' hard **25 MiB per-file static asset limit** (`ffmpeg-core.wasm` is 20–30 MB raw; maintained fork `@project516/ffmpeg-wasm` `0.20.0` is also **AGPL-3.0-or-later**).
  2. **100% Deterministic Frame-Stepping:** `CanvasSource.add(i / fps, 1 / fps)` encodes exact virtual timestamps faster than realtime (`avc1.42001f` up to `1280x720`, `avc1.640028` for `1080p+`, rounding dimensions to even integers `dim & ~1`), with automatic fallback to `MediaRecorder` (`canvas.captureStream(0)` + `track.requestFrame()`).

### C. `naver/anny` v0.6.2 + Blender MCP (`ahujasid/mcp-for-blender` v2.7.0 vs. Blender Lab MCP)
- **Exact `naver/anny` v0.6.2 Contract (Inspected Directly from Cloned `8f35dc2df1` Source):**
  - Use `anny.Anny(rig="makehuman", topology="anny-full", local_changes="all", facial_actions="all", phenotypes="all", skinning_method="dqs")`:
    - `local_changes="default"` **strips nipple morphs** (`nipple-point-decr/incr`, `nipple-size-decr/incr`) — `local_changes="all"` is mandatory!
    - `phenotypes="default"` **excludes `cupsize`, `firmness`, and `race`** — `phenotypes="all"` is mandatory!
    - `rig="anny"` (104 bones) prunes `breast.L`/`breast.R`, `eye.L`/`eye.R`, and `tongue00..07` — use `rig="makehuman"` (163 bones) when breast bones or facial bones are needed.
    - Direct source audit of all **1,499** data/target files in `naver/anny` confirmed **66 breast/nipple/pelvis/waist targets**, and proved Anny couples nipple+areola cone scaling inside `nipple-size-*` (confirming why Hyper Barbies **Slot B** remains essential for independent `NB_05..07` areola diameter/dome control).
    - Coordinates are **meters, Z-up** (`(x, y, z)_ThreeJS_Yup -> (x, -z, y)_Anny_Blender_Zup`).
- **Blender MCP Comparison & Cycles Skin Thresholds:**
  - `ahujasid/mcp-for-blender` **v2.7.0** (Dec 21, 2026, Blender 3.0+, localhost TCP `9876`, 19 `@mcp.tool()` tools including `execute_blender_code`, `search_assets`, `import_asset` for Poly Haven CC0 studio HDRIs) is preferred over Official Blender Lab MCP (`v1.0.3`, requires **Blender 5.1+**, no Poly Haven asset loader, VM-only security warning).
  - **Blender Cycles Principled BSDF v2 Meter-Scale Trap:** In a real-metric `1 BU = 1.0 m` scene (`1.62–1.85 m` stature), `Subsurface Weight = 1.0` requires **`Subsurface Scale ≈ 0.010` m (10 mm)** with `RANDOM_WALK_SKIN`, `Subsurface Radius = (1.0, 0.22, 0.12)`, `IOR = 1.40`, `Coat Weight = 0.14`, and **`AgX` view transform** (leaving `Subsurface Scale = 1.0` causes severe red waxy blow-out!).

### D. `microsoft/TRELLIS.2-4B` on Colab vs. RunPod
- **Architecture & Dependencies Correction (Verified from `setup.sh` & `example.py` @ `75fbf01830`):**
  - `TRELLIS.2` replaces v1 SDF/FlexiCubes with **`o-voxel`** (`o_voxel.postprocess.to_glb(...)` outputting Base Color, Roughness, Metallic, Opacity), `CuMesh`, `FlexGEMM`, `nvdiffrast` (`v0.4.0`), `nvdiffrec`, and `flash-attn==2.7.3` (it does **not** install v1's `kaolin` or `diff_gaussian_rasterization`; if `FlexGEMM`/Triton hits MLIR crashes per Issue #99, set `SPARSE_CONV_BACKEND=spconv`).
  - **Gated Backbone Caveat:** Requires accepting Meta's DINOv3 license on Hugging Face (`facebook/dinov3-vitl16-pretrain-lvd1689m`) and passing `HF_TOKEN`.
  - **Colab Dec 2026 Drift Note:** Colab's default image drifted toward Python 3.13 / CUDA 13; isolate a Python 3.10–3.12 environment (`torch 2.6.0+cu124` or `2.8.0+cu128` with prebuilt `flash-attn` + cached ~370 MB compiled extensions to cut L4 startup from ~17 min to ~6.3 min).
  - **Hardware Verdict:** Block `T4` (16 GB Turing, no FlashAttention); use **Colab Pro+ `A100` (40/80 GB)** or **RunPod `L40S` / `A6000` (48 GB)** for full `1024³` (`4096px` textures), or **Colab `L4` / RunPod `RTX 4090` (24 GB)** with `1024_cascade` (`2048px` textures, ~55–177s/model, peak 3.1–9.7 GB active VRAM after load).

---

## 4. Recommended Wave 9 Next Steps (When Ready)

1. **One-Shot Live Deploy (`PRJ-HB-ED11-RESCUE` + `PRJ-HB-W8-A..E`):** Once `SLOT_CF_WORKERS_DEPLOY_TOKEN` / GitHub push credentials are active in the deploy runner, push `ed06_site/` (including `hb_wave8_graphics_and_video.js`, `/studio/r188.html`, vendored `three-r188` + `mediabunny`, and `tools/hb_*.py`) to `jameswilsonotr-ship-it/hyper-barbie-studio` and `hyper-barbies.pages.dev`.
2. **FACS Head Socket Weld Preview (Wave 9A):** Connect our existing FACS / `gsplat-flame` / `metahuman-to-glb` head landmarks onto the C7 neck seam with matching `SSS+IBL` material continuity.
3. **First Live Off-Box Cycles Hero Render (Wave 9B):** Run `tools/hb_blender_anny_cycles_bridge.py` against `01-bunny`, `02-olivia`, `14c-gellica`, and `21-cheng-shi` envelopes on a Blender 4.x/5.x host or Colab worker to produce 4K `AgX` `RANDOM_WALK_SKIN` reference plates alongside the WebGL2 studio.

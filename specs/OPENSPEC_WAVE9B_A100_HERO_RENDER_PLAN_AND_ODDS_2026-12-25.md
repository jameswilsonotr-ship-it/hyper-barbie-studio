# Wave 9B — Colab A100 "Big Boy Graphics Card" Hero Render Plan & Honest Odds

**Date:** 2026-12-25  
**Project:** Hyper Barbies 3D Studio (`hyper-barbies.pages.dev`)  
**Preceding Live State:** Edition 12 (Waves 8 + 9A deployed: CF `217e7f88`, GitHub `8bd1dbb3`)  
**Status:** **PLAN READY — A100 GPU NOT YET LAUNCHED** (awaiting your go-ahead after reviewing this doc)

---

## 1. What We Are Trying to Do With the A100

Right now, every live preview in `hyper-barbies.pages.dev` runs in **browser WebGL** (Three.js r188 / `hm08` / `Anny`). WebGL is great for clicking, rotating, and testing rigs, but it cannot give us true film-grade skin translucency (subsurface scattering), soft area-light bounce, or clean 4K portrait renders.

**Wave 9B uses a headless Google Colab A100 GPU to run two separate jobs—strictly one at a time, starting with the higher-odds job:**

1. **Primary Job (Cycles Hero Render Batch):** Spin up **Blender 4.5.17 LTS** headless on Colab A100, load our exported `.glb` meshes from **Naver Anny v0.6.2**, shade them with physically based **`RANDOM_WALK_SKIN`** subsurface scattering + `AgX` color management, and render **4K vertical portraits (`2160 × 3840`, 128 samples, adaptive sampling + denoising)**.
2. **Optional Secondary Job (`TRELLIS.2-4B` Test — DO NOT bundle into first run):** Test single-image-to-3D mesh generation on the A100. This has materially higher setup risk and should only run *after* the Cycles hero batch passes and saves its outputs to Drive.

---

## 2. What Is the "Hero" Thing?

The **Hero Batch** is our first set of **4 studio-lit, 4K (`2160 × 3840`) reference portraits** used as the ground-truth visual benchmark comparing our parametric 3D rigs against real path-traced lighting:

| Hero ID | Role | Resolution & Samples | Output Target |
| :--- | :--- | :--- | :--- |
| `01-bunny` | Primary flagship baseline | `2160 × 3840` @ 128 spp | Drive `04_openspec` + PNG proof |
| `02-olivia` | Secondary proportion contrast | `2160 × 3840` @ 128 spp | Drive `04_openspec` + PNG proof |
| `14c-gellica` | Extended morph / overlay stress test | `2160 × 3840` @ 128 spp | Drive `04_openspec` + PNG proof |
| `21-cheng-shi` | Styling & silhouette range check | `2160 × 3840` @ 128 spp | Drive `04_openspec` + PNG proof |

Plus **1 control frame** of a neutral `#808080` matte clay render (`CLAY_808080`, zero SSS) so we can verify silhouette, neck-ring integrity, and proportions with zero lighting tricks.

---

## 3. How Do We Know If It Is a Success or a Failure?

### Objective PASS Criteria (all required for Cycles Hero Batch)
1. **Zero silent crashes:** All 4 hero PNGs (`2160 × 3840`) + 1 clay control PNG exist on disk, are non-empty (`> 1 MB` each), and open cleanly.
2. **True GPU execution verified:** Blender logs confirm `CUDA` or `OPTIX` GPU device active (never silently falling back to slow CPU rendering).
3. **Timing within budget:** Per-frame render time `<= 120 s` (expected `~50 s/frame` on A100 40GB); total GPU wall-clock including cold-start `< 20 minutes` (`< 2.5 CU`).
4. **Visual & anatomical sanity:** No blown-out pink/wax SSS artifacts, no visible neck seam gap at C7, and `AgX - Medium High Contrast` tone mapping renders natural skin highlights without clipping.
5. **Clean teardown:** Outputs mirrored back to Google Drive `04_openspec`, and the Colab runtime terminated promptly with zero dangling CU burn.

### Objective FAIL Criteria (stop and diagnose immediately)
- Blender falls back to CPU or throws an OptiX/CUDA driver mismatch error.
- `naver/anny` fails to export valid `.glb` meshes in the host Python step.
- Render time exceeds `3 min/frame` (indicates misconfigured denoiser or CPU fallback).
- Output is solid black, pure white, missing skin shader nodes, or has floating/detached head geometry.

---

## 4. Realistic Odds & Confidence Level

| Track | Estimated First-Run Success Odds | Confidence Level | Why |
| :--- | :--- | :--- | :--- |
| **Wave 9B-1: Blender 4.5.17 LTS Cycles Hero Batch (4× 4K)** | **75%–85%** | **High** | Our orchestrator script (`hb_wave9b_colab_cycles_orchestrator.py`) already passed `--selftest` (`bpy_compile_ok: true`). Blender 4.5.17 LTS runs cleanly headless on Linux with standard `libegl1`/`libgl1` deps, and Cycles has a reliable `OPTIX -> CUDA` fallback. Main risk is cold-start download friction or minor shader/UV tweaks on the first visual inspect. |
| **Wave 9B-2: `TRELLIS.2-4B` Single-Image-to-3D** | **35%–50%** | **Medium-Low** | Heavy dependency risk: requires exact `torch==2.6.0+cu124`, `CUDA_HOME=/usr/local/cuda-12.4`, gated `HF_TOKEN` for `facebook/dinov3-vitl16-pretrain-lvd1689m`, and our Smuggler's Cove `wheels/` pack currently has **CPU-only PyTorch**. Easy to burn 15–20 minutes on environment compilation before rendering a single mesh. |

**Bottom-line recommendation:** Run **Wave 9B-1 (Cycles Hero Batch) FIRST** on A100 40GB (or even test a single smoke frame on L4 first if we want to save CU). Do **not** bundle `TRELLIS.2-4B` into the same cold start.

---

## 5. Assets We Have vs. Assets Missing

### Verified Assets Ready Right Now
- **Orchestrator script:** `hb_wave9b_colab_cycles_orchestrator.py` (Drive `1Rt-i17Oj9l8HnzpDh2a2Rz3BWh5TH1pW`, `--selftest` PASSED, `bpy_script_bytes: 5077`).
- **Base body meshes:** `mpfb2_hm08_female_baseline.glb` (13,524 v) & `naver_anny_soma_baseline.glb` (13,718 v) live on Cloudflare Pages and locally.
- **Wave 9A FACS + C7 neck-weld module:** `hb_wave9a_facs_neck_weld.mjs` (verified `arkitCount: 52`, `weldedCount: 5`, `maxBoundaryGapM: 0`).
- **Smuggler's Cove `repos/` (`1t0VKWMDIhoHv1uTXZUc1fxEfSHx-n9Di`):** `naver-anny` v0.6.2 (4 shards), `ahujasid-mcp-for-blender` v2.7.0 (1), `microsoft-trellis2-code` (3).
- **Reusable Python wheels in Smuggler's Cove:** `trimesh-5.2.1`, `kornia-0.9.2`, `kornia_rs-0.2.0`, `lpips-0.1.4`, `usd_core-26.11`.

### Missing / Must Fetch During Colab Boot
- **Blender 4.5.17 LTS tarball (`~359 MB`):** Not pre-cached as a wheel; downloaded to `/opt/blender` at runtime from `download.blender.org`.
- **Headless OS libs:** `libegl1 libgl1 libx11-6 libxxf86vm1 libxfixes3 libxi6 libxrender1`.
- **PyTorch CUDA wheel (only if running `TRELLIS.2-4B`):** Smuggler's Cove currently stores `torch-2.14.1+cpu` (CPU-only). `TRELLIS.2-4B` needs `torch==2.6.0+cu124`.
- **`HF_TOKEN` (only for `TRELLIS.2-4B`):** Needed for gated `facebook/dinov3-vitl16-pretrain-lvd1689m`.
- **`vips` wheel:** Absent (non-blocking for Cycles hero render).

---

## 6. Cost & Hardware Math (Dec 2026 Verified Rates)

| GPU Option | Rate | Notes for Wave 9B-1 |
| :--- | :--- | :--- |
| **Colab A100 40GB** | `5.30–7.00 CU/hr` (`~$0.53–$0.70/hr`) | **No RT cores**, but `OPTIX`/`CUDA` works. Measured anchor: `4096×4096` @ 1,000 spp = `778 s` (`6.3 GB` VRAM). Linear estimate for `2160×3840` @ 128 spp ≈ **`~50 s/frame`** (~4–5 min for 4 heroes = **`~0.44–0.58 CU`**, `$0.04–$0.06` marginal render cost). |
| **Colab L4 24GB** | `1.54–1.94 CU/hr` (`~$0.15–$0.19/hr`) | **Has native RT cores** and ~3.5× cheaper per hour. Very competitive option for Cycles ray-tracing smoke tests! |
| **Colab A100 80GB** | `6.77–8.88 CU/hr` (`~$0.68–$0.89/hr`) | Overkill for Cycles (peak VRAM is only `~6.3 GB`). Only worth it for large `TRELLIS.2` batches. |

*Cold-start overhead (downloading Blender + apt deps + exporting `.glb`s) will take ~3–6 minutes and dominates the total CU bill—far more than the 4–5 minutes of actual ray tracing.*

---

## 7. Why It Will Work — And What Could Go Wrong

### Why It Will Work
- **Two-process isolation:** Host Python (`>=3.10`) runs `naver/anny` v0.6.2 (`rig="makehuman"` 163 bones) to export clean `.glb`s first, and then **one persistent Blender subprocess** renders all 4 hero frames—zero repeated startup lag and zero Python dependency clashes between `torch` and Blender's embedded Python.
- **Battle-tested shader math:** `RANDOM_WALK_SKIN` (`Subsurface Weight=1.0`, `Scale=0.010 m`, `Radius=(1.0, 0.22, 0.12)`, `IOR=1.40`, `Coat Weight=0.14`, `Specular IOR Level=0.45`) with `AgX - Medium High Contrast` avoids blown-out plastic highlights.
- **Automatic fallback:** If `OPTIX` throws a warning on Colab's driver (A100 lacks RT cores), the script falls back cleanly to `CUDA` + `OPENIMAGEDENOISE` (`RGB_ALBEDO_NORMAL`).

### Top Failure Modes & Mitigations
1. **Slow CPU fallback:** Guard by printing `CYCLES_DEVICE_ACTIVE` and aborting immediately if zero GPU devices are enabled.
2. **Download stalls during Blender unpack:** Use a single retry with timeout + check extracted binary exists at `/opt/blender/blender --version` before launching Anny.
3. **Subsurface color look-dev mismatch:** Always render the `CLAY_808080` control frame first so we isolate geometry issues from shader issues before spending time tuning skin warmth.
4. **`HF_TOKEN` / CUDA 12.4 breakage (`TRELLIS.2` only):** Keep `TRELLIS.2-4B` strictly out of the Wave 9B-1 script until Cycles hero PNGs are safely back in Drive.

---

## 8. Step-by-Step Execution Approach (Once You Say GO)

1. **Boot Colab A100 40GB** (via off-box Cloudflare Colab MCP bridge; zero CU burn until ready).
2. **Stage dependencies (`~3–5 min`):** Install headless X/GL libs, unpack Blender `4.5.17` LTS to `/opt/blender`, verify `--version`, and hydrate `naver/anny` from Smuggler's Cove.
3. **Export 4 hero `.glb` meshes** in host Python (`01-bunny`, `02-olivia`, `14c-gellica`, `21-cheng-shi`).
4. **Smoke frame first:** Render **1 frame** (`01-bunny` `CLAY_808080` + 1 beauty check) and inspect GPU timing & output size before rendering the remaining 3.
5. **Render remaining 3 hero frames** inside the same persistent Blender process (`2160 × 3840`, 128 spp, `OPTIX -> CUDA`).
6. **Verify & flush to Drive:** Upload all PNGs + render log JSON to `04_openspec` (`1-N06QOnSafTmma3PoGfD6CWjHmZIwKU-`), inspect contact sheet visually, and **immediately shut down the Colab runtime**.

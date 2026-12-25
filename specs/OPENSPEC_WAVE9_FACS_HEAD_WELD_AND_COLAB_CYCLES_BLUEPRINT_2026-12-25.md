# Hyper Barbies 3D Studio — Wave 8 Live Deploy Receipt & Wave 9A/9B Complete Engineering Blueprint

- **Date:** 2026-12-25
- **Live Production Hub (Edition 11 / Wave 8 LIVE):** [https://hyper-barbies.pages.dev/](https://hyper-barbies.pages.dev/)
  - **Cloudflare Pages Deploy ID:** `1e58af00-daf0-46fa-99e8-b2fc9a18ea3f` ([Preview](https://1e58af00.hyper-barbies.pages.dev))
  - **Live Route Verification:** `16/16` routes `HTTP 200` (`1,500` total manifest routes)
  - **GitHub Backup:** [jameswilsonotr-ship-it/hyper-barbie-studio@a6786b57](https://github.com/jameswilsonotr-ship-it/hyper-barbie-studio/commit/a6786b57d04e8419deed4b8b2d0d443dae8e7dc6) (`355` files pushed, `440` total tracked files, `8/8` upstream 3D/pose forks untouched)
  - **Deploy Receipt on Drive (`04_openspec`):** [`1O7aYyAG4lCrialhJpzUGJz6W1matjY62`](https://drive.google.com/file/d/1O7aYyAG4lCrialhJpzUGJz6W1matjY62/view?usp=drivesdk)

---

## Wave 9A — FACS / FLAME 2023 / MetaHuman C7 Neck-Seam Head-Socket Weld (`hb_wave9a_facs_neck_weld.js`)

### 1. C7 / Neck-Seam Barycentric & Ring-Boundary Welding (`<= 0.1 mm` Gap)
- **Baseline Topology:** MPFB2 HM08 (`19,158` total verts; body skin `0–13,379` + helpers) paired with interchangeable FLAME 2023 (`5,023` verts, `9,976` tris, `4` joints, `betas[0:300]` shape + `betas[300:400]` exp) or MetaHuman GLB heads (`neck_01`, `neck_02`, `FACIAL_C_FacialRoot`).
- **Morph-Invariant Snap (`O(K_collar)` `< 0.05 ms`):**
  1. Extract open-boundary loops in the C7 band (`y_C7 - 0.03 .. y_C7 + 0.08` m), ordered CCW around `+Y` from posterior midline, parameterized by normalized arc length `s in [0, 1)`.
  2. Precompute `neckWeldMap` (`{ headIdx, bodyA, bodyB, baryU, falloff }[]`) projecting unequal head/body vertex counts (`M != N`) onto deformed body ring segments (`computeMorphedAttributes(bodyMesh)`), with smoothstep geodesic collar falloff over `d_collar = 0.03 m`.
  3. Transfer and average boundary vertex normals across the C7 loop **after** every collar snap (`n_shared = normalize(lerp(N_body[b0], N_body[b1], u) + N_head[v_h])`), preventing specular/SSS seam creases.
  4. Generate MikkTSpace tangents (`computeMikkTSpaceTangents(geom, MikkTSpace, true)`), feather albedo/roughness via `aCollarMask` + `uNeckBodyTint`, and bind the swapped head in `THREE.DetachedBindMode` to `bodyMesh.skeleton` with `bodyMesh.bindMatrix.clone()`.

### 2. Canonical ARKit-52 -> VRM 1.0 & `facs_v1` Adapter Bus
- Implements all **52 Apple ARKit blendshapes** (Eyes `14`, Brows `5`, Jaw `4`, Mouth `23`, Cheeks/Nose `5`, Tongue `1`, subject-relative handedness) and deterministic VRM 1.0 preset synthesis (`happy`, `angry`, `sad`, `relaxed`, `surprised`, `aa/ih/ou/ee/oh`, `blink/blinkLeft/blinkRight`, `lookUp/Down/Left/Right`).
- Ships `facs_v1` JSON envelope extension under `UNIVERSAL_V1` for clean round-trip transfer across WebGL2, `three@0.188.0`, Blender Cycles, and Veo/cinema rigs.

### 3. Atomic Dermal SSS + `#808080` Clay Guard & Practitioner Guardrails
- Both body and head skin materials share a single `RoomEnvironment` PMREM texture, a single `SHARED_DERMAL_UNIFORMS` object, and identical `customProgramCacheKey() === 'hb_dermal_sss_v1'`.
- `applyRenderModeAtomic(mode, sharedDermalUniforms, skinMaterials)` flips `uSSSEnabled = 0` and `envMapIntensity = 0` simultaneously across both meshes on the exact same frame in `CLAY_808080`, `TAILOR_2E2E2E`, and `D6A_HOLLOW`.
- **Top 5 Guardrails Enforced:** WebGL2 `DataArrayTexture` morph cap (`<= 24` concurrent non-zero morphs), split neck-yaw clamping (`40% neck_01 / 25% neck_02 / 35% head`, `+-45°`), explicit submesh `renderOrder` (`0` skin, `1` eyes/teeth/tongue, `2` lash cutout `alphaTest: 0.45`, `3` cornea gloss `depthWrite: false`), `DetachedBindMode` bind-matrix lock, and post-snap normal locking.

---

## Wave 9B — Headless Colab A100/L4 Blender 4.5 LTS Cycles + `naver/anny` + `TRELLIS.2-4B` (`hb_wave9b_colab_cycles_orchestrator.py`)

### 1. Two-Process Headless Architecture
- **Target Release:** **Blender `4.5.17` LTS** (`~359 MB` Linux x64 `.tar.xz`, supported through 2027, zero Blender 5.x compositor breaking changes). Install headless deps `libegl1 libgl1 libx11-6 libxxf86vm1 libxfixes3 libxi6 libxrender1` and unpack to local `/opt/blender` (never execute over Drive FUSE).
- **Process 1 (Host Python `>=3.10`, `torch==2.6.0+cu124`):** Hydrate `naver/anny` v0.6.2 (`rig="makehuman"`, `local_changes="all"`, `phenotypes="all"`, `ANNY_CACHE_DIR=/content/cache/anny`) and export `.glb` for `01-bunny`, `02-olivia`, `14c-gellica`, and `21-cheng-shi`.
- **Process 2 (Single Persistent Blender Subprocess):** `/opt/blender/blender --background --python-exit-code 1 --python hb_wave9b_headless_cycles_batch.py` loops over all 4 hero `.glb`s to amortize OptiX/CUDA kernel compilation, applies `OPTIX -> CUDA` fallback, `OPTIX` / `OPENIMAGEDENOISE` (`RGB_ALBEDO_NORMAL`), asserts `AgX` + `AgX - Medium High Contrast`, applies `RANDOM_WALK_SKIN` (`Subsurface Scale=0.010` m, `Subsurface Radius=(1.0, 0.22, 0.12)`, `IOR=1.40`, `Coat Weight=0.14`, `Specular IOR Level=0.45`), and links `Image Texture Alpha -> Principled BSDF Alpha` for `TRELLIS.2` `OPAQUE` GLBs.

### 2. Verified Dec 2026 Unit Economics & Cold-Start Caching
| Platform / GPU | VRAM | Rate / Price | Est. 4-Hero Batch (`2160x3840`, 128 spp) | TRELLIS.2 Mode |
| :--- | :--- | :--- | :--- | :--- |
| **Colab L4** | 24 GB | `1.54–1.94 CU/hr` (`~$0.15–$0.19/hr`) | Native RT cores (`OPTIX`) | `1024_cascade` |
| **Colab A100 40GB** | 40 GB | `5.30–7.00 CU/hr` (`~$0.53–$0.70/hr`) | `~5 min` total (`~0.44–0.58 CU`, `~$0.04–$0.06` render) | `1024` |
| **RunPod L4** | 24 GB | `$0.69/hr` | Fallback when Colab CU/pool constrained | `1024_cascade` |
| **RunPod A100 80GB** | 80 GB | `$2.09` PCIe / `$2.19` SXM `/hr` | Persistent network volumes (zero cold-start rebuilds) | `1024` / `1536` |

- **Mandatory Cold-Start Cache Pack (Drive + R2):** `blender-4.5.17-linux-x64.tar.xz`, `anny_cache_v062.tar.zst`, pre-compiled `trellis2_wheels_cu124_py311_sm80.tar.zst` / `sm89.tar.zst`, and `studio_small_09_4k.exr` (fetched from Poly Haven API with unique `HyperBarbies3D/1.0` User-Agent).
- **TRELLIS.2 Preflight:** Verify `HF_TOKEN` read access on gated `facebook/dinov3-vitl16-pretrain-lvd1689m` **before** spinning up GPU; set `PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True"`, `OPENCV_IO_ENABLE_OPENEXR=1`, and `mesh.simplify(16777216)` prior to `nvdiffrast`.

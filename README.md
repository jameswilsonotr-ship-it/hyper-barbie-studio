# Hyper Barbie Studio — Edition 08 (Wave 5.5 Complete Backup)

Live Production Deployment: **https://hyper-barbies.pages.dev/**  
Wave-5.5 21-Sister, Millimeter & OpenPose Studio: **https://hyper-barbies.pages.dev/wave-5/index.html**  
21 Dedicated Per-Sister Version Subpages: **https://hyper-barbies.pages.dev/sisters/index.html**  
14C Gellica (100% Unlocked Clone of 14A Angela): **https://hyper-barbies.pages.dev/sisters/14c-gellica/index.html**

## Repository Contents (Complete Solid Backup)

- **`site/`** — Complete live Edition 08 web application (`89` files), including:
  - `site/wave-5/index.html` — 36 native sparse body morphs (`M01`–`M34` + `M36` + `M37`), 21 human Coven profiles (`14A Angela [FROZEN]` + `14C Gellica [100% UNLOCKED]`), live `0.1 mm` anthropometry table, articulated 3D poses, `G2`/`G3` + `XPBD` drape solver, and non-destructive OpenPose JSON / ControlNet PNG / `.OBJ` bridge.
  - `site/sisters/` — Directory + **21 dedicated `/sisters/<slug>/index.html` versioned subpages** binding body math, millimeter measurements, poses, clothing, and declarative video/turntable camera tracks into FNV-1a fingerprinted version snapshots.
  - `site/assets/` — Binary glTF 2.0 `.glb` meshes (`mpfb2_hm08_36morph_53bone.glb`, `mpfb2_hm08_36morph_55bone_vrm.glb`, `hm08_intimate_overlay_def_m35.glb`, `mpfb2_hm08_female_baseline.glb`, `naver_anny_soma_baseline.glb`), `hm08_joint_anchors.json`, `hm08_piercing_tattoo_landmarks.json`, `coven_21_profiles_36morph_presets.json`, `hm08_human_pack.js`, `hm08_studio_runtime.js`, `hb_interop_bridge.js`, and `three_bundle.js`.
  - All 12 real-mesh upgraded studio laboratories (`mpfb2/`, `anny/`, `three-xpbd/`, `coven-switcher/`, `wave-3/`, `wave-4/`, `makehuman-js/`, `ccapture/`, `gsplat-flame/`, `hyperframes/`, `metahuman-to-glb/`, `development/`).
- **`tools/`** — All deterministic Python & Node compilers, `.glb` packers, millimeter cross-section calculators, handbook plate renderers, and headless Chromium WebGL verification scripts.
- **`specs/`** — 21-Sister 36-Morph & Millimeter Presets JSON, 21-Sister Millimeter & Redline Book MD, 70-Page 3D Vertex & Bone Kits Handbook MD, Non-Destructive Multi-Repo Interop Architecture MD, and Master Task Plan.
- **`pinned-repos/`** — 15 SHA-pinned upstream repositories (`fetch_pinned_repos.sh` + manifests). All upstream forks on `jameswilsonotr-ship-it` (`mpfb2`, `anny`, `CharacterCreator`, `three-vrm`, `makehuman-js-new`, `three-mesh-bvh`, `hyperframes`, `open-anatomy-3d`) remain **100% untouched** and interoperate non-destructively via `site/assets/hb_interop_bridge.js`.
- **`qa-screenshots/`** — Verified Chromium WebGL renders of Wave 5.5 (`14C Gellica` + live millimeters + 3D OpenPose skeleton) and the 21-Sister Version Subpages.

## Run Locally in 1 Command

```bash
python3 -m http.server 8080 --directory site
# Open http://localhost:8080/wave-5/index.html or http://localhost:8080/sisters/index.html
```

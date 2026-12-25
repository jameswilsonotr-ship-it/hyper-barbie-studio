# Hyper Barbie Studio — Edition 09 (Wave 6 Unified N=50+ Studio, Dual Modular Overlays & Slot D0 -> D1..D8 Bridge)

Live Production Hub: **https://hyper-barbies.pages.dev/**  
Unified N=50+ Studio (14C Gellica + Dual Overlays): **https://hyper-barbies.pages.dev/studio/index.html?char=14c-gellica&tab=overlay**  
Slot D0 -> D1..D8 Deterministic Exporter (01 Bunny): **https://hyper-barbies.pages.dev/studio/index.html?char=01-bunny&tab=d1d8**  
30+ Data-Driven Sisters & Cohort Directory: **https://hyper-barbies.pages.dev/sisters/index.html**

## Wave 6 (Edition 09) Locked OpenSpec Architecture (`OS6-Q1..OS6-Q8 = All Option A` + `Overlay Slot B`)

- **Single Unified `N=50+` Data-Driven Studio Shell (`site/studio/index.html` + `site/data/characters_registry.json`)**:
  - 5 clean preset-card-first tabs (`1. Scale/mm`, `2. Body 36`, `3. Snap A+B`, `4. Pose/Cloth`, `5. D1-D8/Bus`).
  - Ships with **30 built-in profiles** (`21` Coven human sisters + `9` Agentify Run 15 cohort `#22..#30`) and scales to `50 -> 200+` characters via pure JSON + `+ Clone Sister to Sandbox` + named Version Snapshots with zero HTML rewiring.
  - Enforces strict read-only `FROZEN` baseline lock on `14A Angela` while keeping `14C Gellica` 100% unlocked.
- **Dual Modular Barycentric Overlays (`0.000 mm` Seam Error Across Arbitrary Morphs, Heights & Poses)**:
  - **Overlay Slot A (`site/assets/hm08_intimate_overlay_def_m35.glb`)**: `2,237`-vertex pelvic sub-mesh with `24` sparse morphs (`D1..D6, E1..E6, F1..F6, M35_1..M35_6`), `13` 3D AWG piercing sockets, and `5` UV tattoo zones.
  - **Overlay Slot B (`site/assets/hm08_breast_nipple_areola_overlay.glb`)**: `5,714`-vertex subdivided anterior breast-cup plug-in with `12` sparse morphs (`NB_01..NB_12`: nipple projection `1.5-12.5 mm`, nipple diameter `7.0-16.0 mm`, `0.28` Nipple:Areola ratio lock, areola diameter `24-58 mm`, secondary mound puff, Montgomery micro-relief, skin-hex-harmonized pigment ring, upper/lower/lateral/medial poles, and 1-click `I-10 52.7mm/530cc` / `I-20 62.0mm/664cc` / `I-30 73.2mm/810cc` cards) + 3-mode `55`-bone `J_Sec_L/R_Bust1` SpringBone solver (`CLOTHING_GATED` default co-skinned 1:1 with `G2/G3` garments, `INSPECT_ONLY`, `ALWAYS_ON`).
- **Universal Cross-App Transfer Bar (`site/assets/adapters/hb_adapters_all.js` + `site/assets/hb_universal_dock.js`)**:
  - Mounted across `/studio/` and all 13 hosted laboratories (`Copy JSON`, `Paste JSON`, `Save File`, `Load File`, `#hb1=` URL hash permalink, and `Jump to App ->` via `localStorage` + `BroadcastChannel`).
  - Non-destructively bridges `UNIVERSAL_V1`, `MPFB2`, `ANNY`, `POSEFORGE`, `OPENPOSE`, `VRM_55BONE`, `XPBD_CLOTH`, `CINEMA_VEO`, and `D1D8_BRIDGE` (`9/9` automated round-trip `PASS` via `node tools/test_all_adapters.mjs`) while keeping all 8 upstream forks on `jameswilsonotr-ship-it` 100% untouched on `main`.
- **Deterministic `Slot D0 -> D1..D8` Studio Plate Exporter (`site/assets/hb_d1d8_plate_exporter.js`)**:
  - Freezes `55`-bone SpringBones to static rest equilibrium and renders `0/45/90/180°` `#808080` Plain & `#2E2E2E` Tailor `D4` turnarounds, 5-layer interlocking jigsaw crops, `0.00%`-skin depth-occluded hollow `D6A` garments, headless `D7` rigs, `Q15` true-scale height-datum lineups, `COCO-18` OpenPose PNGs, and `DEC-06` isolated `interop-bridge-envelope/v1` JSON.

## Run Locally & Verify Adapters

```bash
node tools/test_all_adapters.mjs
python3 -m http.server 8080 --directory site
# Open http://localhost:8080/studio/index.html?char=14c-gellica&tab=overlay
```

# Wave 6 Implementation Tasks (Locked All Option A + Overlay Slot B Breast/Nipple/Jiggle)

## Wave 6A — Unified N=50+ Studio Shell & Dual Modular Overlays (Slot A Pelvic 24 + Slot B Breast/Nipple/Jiggle 12)
- [ ] 1.1 Compile `hm08_breast_nipple_areola_overlay.glb` (~2,560v subdivided anterior breast-cup sub-mesh, `0.0` feathered perimeter, `+0.15 mm` normal bias, 55-bone `J_Sec_L/R_Bust1` weights, 12 sparse morphs `NB_01..NB_12`) plus `overlay_slot_a_barycentric.json` and `overlay_slot_b_barycentric.json`.
- [ ] 1.2 Create `site/data/characters_registry.json` scaling `21 -> 50 -> 100+` profiles (`14A Angela FROZEN`, `14C Gellica UNLOCKED`, Core-5 `I-10/I-20/I-30` & Top-1/Top-2 seeds, Agentify Run 15 slot schema) with in-browser `+ Clone Sister` and named Version Snapshots.
- [ ] 1.3 Build `/studio/index.html` + `hb_modular_overlay.js` + 3-mode 55-bone SpringBone & `DEC-07` co-skinned cloth controller (`CLOTHING_GATED` default, `INSPECT_ONLY`, `ALWAYS_ON`) and route legacy `/wave-5/` and `/sisters/<slug>/` cleanly into `/studio/`.

## Wave 6B — Universal Cross-App Transfer Bar & 8 Non-Destructive System Adapters
- [ ] 2.1 Implement `hb-universal-character-envelope/v1` schema and `site/assets/hb_universal_dock.js` (`Copy/Paste JSON`, `Save/Load File`, `1-Click Jump to Hosted App` via `localStorage`/`BroadcastChannel`, and `#hb1=` URL hash).
- [ ] 2.2 Wire `site/assets/adapters/adapter_{mpfb2,anny,poseforge,openpose,vrm,xpbd,cinema,d1d8_bridge}.js` across hosted labs with `0` commits to the 8 upstream GitHub forks, verified by `tools/test_all_adapters.mjs`.

## Wave 6C — Deterministic Slot D0 -> D1..D8 Exporter, Chromium WebGL QA, Deploy & Full Backup
- [ ] 3.1 Build Tab-5 `Slot D0 -> D1..D8` WebGL offscreen renderer (`0/45/90/180 deg` `#808080` Plain + `#2E2E2E` Tailor `D4`, 5-layer jigsaw auto-crops, `Q15` height-datum lineup, depth-occluded `0.00%`-skin hollow `D6A` & headless `D7`, `COCO-18` OpenPose PNGs, `interop-bridge-envelope/v1` zip under `DEC-06`).
- [ ] 3.2 Run headless Chromium WebGL visual QA across `01 Bunny`, `02 Olivia`, `14A Angela [FROZEN]`, `14C Gellica [UNLOCKED]`, and synthetic profile `#50` verifying Slot A + Slot B attachment, `CLOTHING_GATED` SpringBone damping, Hosted App Jump, and `D1-D8` plate outputs.
- [ ] 3.3 Deploy Edition 09 (Wave 6) to `https://hyper-barbies.pages.dev/`, push full backup to `jameswilsonotr-ship-it/hyper-barbie-studio@main`, and mirror all artifacts to `My Drive / Vesper / hyper Barbies / 04_openspec`.

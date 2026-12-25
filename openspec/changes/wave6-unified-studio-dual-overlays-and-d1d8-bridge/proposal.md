# Proposal: Wave 6 Unified N=50+ Studio Shell, Dual Modular Overlays (Slot A Pelvic 24 + Slot B Breast/Nipple/Areola/Jiggle 12), Universal Adapter Bar, and Slot D0 to D1-D8 Bridge

## Why
Edition 08 verified the 13,524-vertex 36-morph base mesh, 21 sister profiles (14A Angela FROZEN, 14C Gellica UNLOCKED), and OpenPose export, but spreads UI across 35+ static HTML pages, leaves the 24-morph pelvic overlay un-modularized, under-specifies fine nipple/areola/breast-pole geometry (only 436 coarse anterior chest vertices on base hm08) and 55-bone SpringBone jiggle/cloth interaction, and lacks one universal cross-app transfer bar and deterministic D1-D8 jigsaw/hollow-garment plate exporter.

## What Changes
1. **OS6-Q1=A & OS6-Q5=A (Single N=50+ Studio Shell & Registry)**: Collapse 35+ static pages into one data-driven `/studio/?char=<id>&tab=<1..5>` shell reading `site/data/characters_registry.json`, supporting 21 to 100+ profiles, in-browser `+ Clone Sister to Unlocked Sandbox`, and named Version Snapshots with zero HTML rewiring.
2. **OS6-Q2=A (Overlay Slot A — Modular 24-Morph Pelvic Snap-On)**: Runtime plug-in `hb_modular_overlay.js` attaching `hm08_intimate_overlay_def_m35.glb` (24 morphs: D1-D6, E1-E6, F1-F6, M35_1-M35_6) + 13 AWG piercings + 5 UV tattoo zones to any unlocked character via barycentric base tracking (`0.00 mm` seam gap).
3. **OS6-ADDENDUM (Overlay Slot B — Modular 12-Morph Breast, Nipple, Areola, Pole & Locked 3-Mode SpringBone Jiggle Plug-In)**: Parallel subdivided anterior breast-cup overlay `hm08_breast_nipple_areola_overlay.glb` (~2,560 vertices, feathered `0.0` perimeter, `+0.15 mm` normal bias, barycentric base tracking, 55-bone `J_Sec_L/R_Bust1` skinning) providing millimeter-locked Nipple (`NB_01..04`), Areola & Ratio/Pigment (`NB_05..08`), Upper/Lower/Lateral/Medial Breast Poles (`NB_09..12` + `I-10/I-20/I-30` presets), and an explicit 3-mode SpringBone policy (`CLOTHING_GATED` default, `INSPECT_ONLY`, `ALWAYS_ON`) synchronized 1:1 with `DEC-07` garment shells.
4. **OS6-Q3=A (5-Tab Preset-Card-First Drawer)**: Clean 5-tab right drawer presenting 1-click anatomical Preset Cards up front with collapsible `0.00-1.00` fine-tune sliders and `0.1 mm` live tape measurements below.
5. **OS6-Q4=A & OS6-Q7=A (Universal Transfer Bar & 8 Pristine Forks)**: Shared `hb_universal_dock.js` across `/studio/` and all hosted labs supporting Copy/Paste JSON Clipboard, File Save/Load, 1-Click `Jump to Hosted App` (`localStorage` + `BroadcastChannel`), and `#hb1=` URL hashes while keeping all 8 upstream GitHub forks untouched on `main`.
6. **OS6-Q6=A (Slot D0 -> D1..D8 Deterministic Exporter Under DEC-06)**: Tab-5 exporter rendering `0/45/90/180 deg` `#808080` Plain and `#2E2E2E` Tailor `D4` sheets, 5-layer jigsaw crops, `Q15` height-datum lineups, depth-occluded `0.00%`-skin hollow `D6A` garments and headless `D7` rigs, and `COCO-18` OpenPose PNGs in `interop-bridge-envelope/v1`.

## Capabilities
- `n50-unified-studio-shell`
- `modular-pelvic-overlay-slot-a`
- `modular-breast-nipple-jiggle-overlay-slot-b`
- `universal-cross-app-adapter-bar`
- `slot-d0-to-d1d8-plate-exporter`

## Impact
- **Live Site (`hyper-barbies.pages.dev`)**: Adds `/studio/` unified app + redirects/hydrates `/wave-5/` and `/sisters/<slug>/` without breaking links; injects `hb_universal_dock.js` across hosted labs.
- **GitHub (`jameswilsonotr-ship-it/hyper-barbie-studio`)**: Commits OpenSpec artifacts, dual overlay GLB builder, adapters, and automated headless round-trip tests; `0` commits to the 8 upstream forks.
- **Downstream Pipelines**: Preserves 100% `DEC-06` non-merge separation between `rockstar-d1-d8-studio-pipeline` (`GAID-*`) and `homegrown-character-assembler` (`IND-*` / `AGENTIFY-*`).

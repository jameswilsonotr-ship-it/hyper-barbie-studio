# Locked OpenSpec Change Package: `wave6-unified-studio-dual-overlays-and-d1d8-bridge`
- **Git Commit:** `82831a8`
- **Validator (`--strict`):** `PASS` (`9` files, `0` errors, `0` warnings)


## File: `openspec/config.yaml`

schema: spec-driven
project: hyper-barbies-3d-studio
edition_baseline: edition-08-commit-23a4ba72
canonical_drive_bay: "1-N06QOnSafTmma3PoGfD6CWjHmZIwKU-"
dec_locks:
  DEC-01: A
  DEC-02: A
  DEC-03: A
  DEC-04: A
  DEC-05: A
  DEC-06: A
  DEC-07: A
  DEC-08: A
  OS6-Q1..Q8: ALL_OPTION_A
  OS6-SLOT-B-BREAST-JIGGLE: LOCKED_IN_WAVE_6A


## File: `openspec/changes/wave6-unified-studio-dual-overlays-and-d1d8-bridge/.openspec.yaml`

change_id: wave6-unified-studio-dual-overlays-and-d1d8-bridge
schema: spec-driven
status: locked-ready-for-apply
date: "2026-12-25"
approved_by:
  - CinC Bunny
  - Pirate Captain Olivia (WAVE6_OPENSPEC_ANALYSIS_BREAST_JIGGLE_GAP_AND_OS6_RECS_2026-12-25.md)


## File: `openspec/changes/wave6-unified-studio-dual-overlays-and-d1d8-bridge/proposal.md`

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


## File: `openspec/changes/wave6-unified-studio-dual-overlays-and-d1d8-bridge/design.md`

# Technical Design: Wave 6 Dual-Overlay Unified N=50+ Studio & D1-D8 Slot D0 Bridge

## Context
Base `mpfb2_hm08` (`13,524` vertices) keeps clothed WebGL fast across 50+ characters, but has only `436` vertices across the entire anterior chest and `~310` vertices across the pelvic floor. Rather than bloating every clothed mesh or breaking `DEC-01=A` (`13,524`v lock), Wave 6 generalizes our proven subdivided snap-on overlay pattern into **two independent barycentric runtime overlay sockets**: **Slot A (Pelvic/Intimate, 24 morphs)** and **Slot B (Breast/Nipple/Areola/Pole, 12 morphs + shader + 3-mode SpringBone physics)**.

## Goals / Non-Goals
- **Goals**:
  - Scale from `21` to `50 -> 100+` character profiles via pure JSON (`characters_registry.json`) with zero HTML rewiring.
  - Provide `0.1 mm`-calibrated nipple, areola, nipple-to-areola ratio, upper/lower/lateral/medial pole morphs, and conflict-free 55-bone SpringBone jiggle on any unlocked character (`Slot B`), parallel to the 24-morph pelvic overlay (`Slot A`).
  - Enable 1-click JSON Copy/Paste, File Save/Load, and zero-file `Jump to Hosted App` across all hosted sub-labs without modifying the 8 upstream GitHub forks.
  - Export pixel-exact `#808080` / `#2E2E2E` `D4/D5/D6A/D7` plates + `COCO-18` OpenPose guides in `interop-bridge-envelope/v1` under strict `DEC-06` isolation.
- **Non-Goals**:
  - Mutating upstream `main` branches on the 8 forked GitHub repositories.
  - Merging `rockstar-d1-d8-studio-pipeline` with `homegrown-character-assembler`.
  - Unlocking `14A Angela` (she remains permanently `FROZEN`; `14C Gellica` and new clones carry full unlock permissions).

## Decisions
1. **Dual Barycentric Modular Overlays (`Slot A` + `Slot B`)**:
   - Each overlay vertex stores `(base_tri_idx, u, v, w)` + perimeter feather weight `alpha in [0, 1]`. Whenever base morphs `HB_M01..HB_M37` change, the runtime reconstructs the morphed base surface position and normal in `< 0.5 ms` per overlay, adds active local overlay morph deltas (`D/E/F/M35` on Slot A; `NB_01..NB_12` on Slot B), and offsets interior vertices by `+0.15 mm` along the interpolated vertex normal (`0.00 mm` at boundary loop `alpha=0`).
2. **Overlay Slot B Morph & Shader Specification (`hm08_breast_nipple_areola_overlay.glb`)**:
   - Carved from the `436`-vertex anterior chest region (`y_norm in [0.68, 0.81]`, `z > 0.035 m`) and Loop-subdivided around the dual mammary apices (`~2,560` vertices) so the circular areolar border (`24-58 mm`) and papilla cylinder (`7-16 mm` dia, `1.5-12.5 mm` proj) deform with clean radial rings instead of jagged triangles:
     - `NB_01_Nipple_Projection_mm` (`1.5 mm` to `12.5 mm`, default `5.0 mm`)
     - `NB_02_Nipple_Diameter_mm` (`7.0 mm` to `16.0 mm`, default `10.5 mm`)
     - `NB_03_Nipple_Tip_Profile` (`-1.0` inverted/retracted -> `0.0` domed -> `+1.0` cylindrical papilla)
     - `NB_04_Nipple_LR_Asymmetry_Splay` (`0.0` symmetric -> `1.0` natural `2.0 mm` vertical/splay delta)
     - `NB_05_Areola_Diameter_mm` (`24.0 mm` to `58.0 mm`, default `38.0 mm`)
     - `NB_06_Nipple_To_Areola_Ratio_Lock` (boolean lock maintaining `NB_02 / NB_05 in [0.22, 0.38]`, default `0.28`, or free decoupled mode)
     - `NB_07_Areola_Secondary_Mound_Puff_mm` (`0.0 mm` flush to `2.5 mm` secondary dome)
     - `NB_08_Montgomery_Tubercle_Relief` (`0.0` smooth to `1.0` micro-ring relief)
     - `NB_09_Upper_Pole_Fullness` (`-1.0` natural ski-slope to `+1.0` convex upper shelf)
     - `NB_10_Lower_Pole_Projection_Hang` (`0.0` high taut to `1.0` full lower-pole hang above `HB_M37` fold)
     - `NB_11_Lateral_Sweep_Sideboob` (`0.0` narrow forward to `1.0` wide lateral sweep framing `G2` cutouts)
     - `NB_12_Medial_Cleavage_IMD_mm` (`32 mm` wide natural sternum gap down to `8 mm` compressed cleavage)
   - Coupled with 1-click Region C Tier Cards: `I-10` (`52.7 mm / 530 cc`), `I-20` (`62.0 mm / 664 cc`), `I-30` (`73.2 mm / 810 cc`).
3. **Locked 3-Mode `55`-Bone SpringBone Jiggle & Cloth Co-Skinning Policy**:
   - Secondary motion runs on `J_Sec_L_Bust1` and `J_Sec_R_Bust1` (`mpfb2_hm08_36morph_55bone_vrm.glb`):
     - `CLOTHING_GATED` (Default): Unclothed uses full soft-tissue physics (`stiffness = 0.48 - 0.12 * volume_tier`, `dragForce = 0.28`, `gravityPower = 0.18`, max angular excursion `14 deg`). When `G2` or `G3` clothing is enabled, `NB_01/NB_07` nipple/areola relief auto-flattens (with optional `sheer_imprint: 0.00..0.35` override), SpringBone switches to damped garment-support parameters (`stiffness = 0.84`, `dragForce = 0.60`, max excursion `<= 4.0 mm`), and `DEC-07` analytical garment vertices inherit the exact `J_Sec_L/R_Bust1` skin weights so cloth and breast move as a single locked phase with zero intersection.
     - `INSPECT_ONLY`: Zero dynamic jiggle at rest; automatically enforced during `0.1 mm` cross-section measurement and `D1-D8` `0/45/90/180 deg` plate rendering so multi-view turnarounds are 100% deterministic; includes `[ Trigger Motion Impulse ]` button.
     - `ALWAYS_ON`: Continuous SpringBone updates during gizmo posing, orbit drag, and turntable capture.

## Data Model
- `hb-universal-character-envelope/v1`: JSON envelope holding `character`, `body_morphs_36` (`HB_M01..HB_M37`), `overlay_slot_a_pelvic_24`, `overlay_slot_b_breast_12`, `springbone_policy`, `rig_and_pose`, and `garment_state`.
- `interop-bridge-envelope/v1`: `DEC-06`-safe export bundle linking `D4` (`#808080` plain + `#2E2E2E` tailor + 5-layer jigsaw), `D5`, `D6A` (`0.00%`-skin depth-occluded hollow garment), `D7` (headless rig), and `COCO-18` OpenPose PNGs.

## Risks / Trade-offs
- **Risk**: High-relief `NB_01` nipple projection (`12.5 mm`) poking through analytical `G2/G3` swimsuit shells.
  - **Mitigation**: `CLOTHING_GATED` policy auto-attenuates `NB_01` and `NB_07` to `0.0` (or user-selected `sheer_imprint * 0.25`) prior to garment shell offset, preventing unintended poke-through while keeping `NB_09..NB_12` pole shapes active under fabric.
- **Risk**: SpringBone motion causing slight silhouette mismatch across `0/45/90/180 deg` `D4` turnarounds.
  - **Mitigation**: `Slot D0 -> D1..D8` exporter deterministically freezes SpringBones to rest-gravity equilibrium (`INSPECT_ONLY` snapshot state) across all 4 camera yaws.


## File: `openspec/changes/wave6-unified-studio-dual-overlays-and-d1d8-bridge/specs/n50-unified-studio-shell/spec.md`

## Purpose
Provide a single, simplified, data-driven 3D Studio WebGL shell (`/studio/`) that scales from 21 to 100+ character profiles via JSON registry files without HTML/JS rewiring while preserving backward-compatible `/wave-5/` and `/sisters/<slug>/` routes.

### Requirement: Data-Driven N=50+ Character Registry Without HTML Rewiring
The studio shell MUST load all character profiles, lock flags, heights, skin hexes, and version snapshots dynamically from `site/data/characters_registry.json` and local IndexedDB sandbox clones so adding profiles #22 through #100+ requires zero HTML or JavaScript code edits.

#### Scenario: Onboarding a new sister cohort via JSON entry
- **GIVEN** a new character profile entry `#22` through `#50` appended to `characters_registry.json`
- **WHEN** a user navigates to `/studio/?char=<new_id>`
- **THEN** the studio hydrates her height, skin hex, 36 body morphs, dual overlay policies, and 0.1 mm anthropometry table automatically with zero new HTML files.

#### Scenario: Legacy URL backward compatibility
- **GIVEN** an existing bookmark to `/sisters/14c-gellica/index.html` or `/wave-5/index.html`
- **WHEN** the browser loads that route
- **THEN** the page routes seamlessly into the unified studio shell pre-selecting the requested character and preserving all functionality.

### Requirement: Five-Tab Preset-Card-First Control Drawer and Frozen Baseline Guard
The studio UI SHALL organize all controls into 5 consistent right-rail tabs (`Identity & Scale`, `Body 36`, `Snap-Ons Slot A & Slot B`, `Pose & Cloth`, `Adapters & D1-D8`) showing 1-click anatomical preset cards above collapsible `0.00-1.00` fine-tune sliders, and MUST enforce read-only immutability on `14A Angela` while allowing 1-click cloning into unlocked sandboxes.

#### Scenario: Attempting to edit frozen 14A Angela baseline
- **GIVEN** `14A Angela` (`frozen: true`) is active in `/studio/?char=14a-angela`
- **WHEN** the user attempts to drag a morph slider or attach Overlay Slot A or Slot B
- **THEN** all mutation controls remain locked read-only and the UI offers a 1-click jump to `14C Gellica` or `+ Clone to Unlocked Sandbox`.


## File: `openspec/changes/wave6-unified-studio-dual-overlays-and-d1d8-bridge/specs/modular-pelvic-overlay-slot-a/spec.md`

## Purpose
Deliver Overlay Slot A (`hm08_intimate_overlay_def_m35.glb` + 13 AWG piercings + 5 UV tattoo zones) as a universal runtime plug-in attachable to any unlocked character with zero seam gap across arbitrary body morphs.

### Requirement: Barycentric Base-Tracking Pelvic Overlay Attachment
The modular overlay engine MUST bind all 2,237 vertices of `hm08_intimate_overlay_def_m35.glb` (`D1-D6`, `E1-E6`, `F1-F6`, `M35_1-M35_6`) to their parent `mpfb2_hm08` pelvis triangles via precomputed barycentric coordinates so perimeter seam error remains `0.00 mm` under any `HB_M01..HB_M37` combination.

#### Scenario: Attaching Overlay Slot A to any unlocked sister
- **GIVEN** any unlocked character (`01 Bunny`, `14C Gellica`, or Character `#50`) with non-zero pelvis/hip/glute morphs
- **WHEN** the user enables Overlay Slot A and blends `D1..D6`, `E1..E6`, `F1..F6`, or `M35_1..M35_6`
- **THEN** the overlay deforms with the morphed pelvis without gaps or z-fighting and respects character-specific defaults (Orange Bride Top 1/Top 2 on `01 Bunny`, `DEC-05`/`Q11` dual-context on `02 Olivia`, auto-hide under `G2/G3` garments).


## File: `openspec/changes/wave6-unified-studio-dual-overlays-and-d1d8-bridge/specs/modular-breast-nipple-jiggle-overlay-slot-b/spec.md`

## Purpose
Deliver Overlay Slot B (`hm08_breast_nipple_areola_overlay.glb`) and a locked 3-mode 55-bone SpringBone jiggle policy so millimeter-accurate nipple, areola, nipple-to-areola ratio, breast-pole contours, and garment-synchronized soft-tissue motion work modularly on any unlocked character.

### Requirement: Subdivided Nipple and Areola Millimeter Overlay
The studio SHALL provide a modular subdivided breast-cup overlay (`hm08_breast_nipple_areola_overlay.glb`, `0.0` feathered perimeter, `+0.15 mm` normal bias) exposing `NB_01` nipple projection (`1.5-12.5 mm`), `NB_02` nipple diameter (`7.0-16.0 mm`), `NB_03` tip profile, `NB_04` L/R asymmetry, `NB_05` areola diameter (`24.0-58.0 mm`), `NB_06` ratio lock (`0.22-0.38`), `NB_07..08` areola puff/relief, and skin-harmonized pigment shaders.

#### Scenario: Adjusting nipple-to-areola ratio on an unlocked sister
- **GIVEN** an unlocked sister (`14C Gellica` or `01 Bunny`) with Overlay Slot B attached
- **WHEN** the user sets `NB_05` areola diameter to `38.0 mm` with `NB_06` ratio lock at `0.28`
- **THEN** `NB_02` nipple diameter tracks to `10.6 mm`, the subdivided papilla/areola rings deform smoothly, and `#808080` clay mode overrides areola pigment to uniform `#808080` gray.

### Requirement: Upper, Lower, Lateral, and Medial Breast Pole Controls
Overlay Slot B MUST expose `NB_09` upper-pole fullness, `NB_10` lower-pole projection/hang, `NB_11` lateral sweep (`Tail of Spence` framing `G2` cutouts), and `NB_12` medial cleavage gap (`8-32 mm`) paired with 1-click Region C Tier Cards (`I-10` `52.7 mm/530 cc`, `I-20` `62.0 mm/664 cc`, `I-30` `73.2 mm/810 cc`).

#### Scenario: Applying I-20 card and lateral sweep for G2 cutout framing
- **GIVEN** `01 Bunny` or `14C Gellica` in `/studio/`
- **WHEN** the user selects `I-20` and adjusts `NB_09` upper-pole fullness and `NB_11` lateral sweep
- **THEN** the breast contour updates both unclothed and beneath `G2/G3` analytical garment shells while reporting updated `0.1 mm` Bust and Underbust tape measurements.

### Requirement: Locked Three-Mode 55-Bone SpringBone Jiggle and DEC-07 Cloth Synchronization
The 55-bone VRM `J_Sec_L_Bust1` and `J_Sec_R_Bust1` solver MUST enforce an explicit 3-mode policy (`CLOTHING_GATED` default, `INSPECT_ONLY`, `ALWAYS_ON`) and MUST co-skin `DEC-07` analytical `G2/G3` garment shells to the identical breast bone matrices so clothing never clips or fights SpringBone motion.

#### Scenario: Switching from unclothed to G2 Orange-Girl Cutout under CLOTHING_GATED default
- **GIVEN** `springbone_policy` is set to `CLOTHING_GATED` on a 55-bone character with Overlay Slot B active
- **WHEN** the user enables the `G2` Orange-Girl Cutout garment
- **THEN** `NB_01/NB_07` nipple/areola relief auto-flattens beneath opaque fabric, SpringBone stiffness increases from `0.42` to `0.84` (`<= 4.0 mm` damped excursion), and `G2` chest vertices follow `J_Sec_L/R_Bust1` with zero mesh penetration.

#### Scenario: Deterministic static equilibrium during D1-D8 plate capture
- **GIVEN** any SpringBone mode is active in the live viewport
- **WHEN** the user triggers `0.1 mm` anthropometry measurement or `Slot D0 -> D1..D8` `0/45/90/180 deg` turnaround capture
- **THEN** the exporter temporarily locks `J_Sec_L/R_Bust1` to deterministic rest equilibrium (`INSPECT_ONLY`) so all 4 camera angles align to `0.00 px` silhouette jitter.


## File: `openspec/changes/wave6-unified-studio-dual-overlays-and-d1d8-bridge/specs/universal-cross-app-adapter-bar/spec.md`

## Purpose
Connect the Unified Studio and all hosted 3D/pose/cloth/video sub-labs via one non-destructive Universal Transfer Bar (`hb_universal_dock.js`) while keeping all 8 upstream GitHub forks 100% untouched on `main`.

### Requirement: Four-Transport Universal Transfer Bar Across All Hosted Tools
Every hosted studio and sub-lab page MUST mount `hb_universal_dock.js` supporting `Copy/Paste JSON Clipboard`, `Download/Load File`, 1-click zero-file `Jump to Hosted App` (`localStorage` + `BroadcastChannel`), and `#hb1=` URL hash permalinks using `hb-universal-character-envelope/v1` with zero custom commits to the 8 upstream forks.

#### Scenario: One-click live character jump from Unified Studio to PoseForge or THREE-XPBD
- **GIVEN** a morphed and posed character in `/studio/?char=14c-gellica`
- **WHEN** the user selects `Jump to Hosted App -> PoseForge` (or `THREE-XPBD`)
- **THEN** the target hosted page opens and immediately hydrates the active character envelope from the shared browser bus without manual file saving or uploading.


## File: `openspec/changes/wave6-unified-studio-dual-overlays-and-d1d8-bridge/specs/slot-d0-to-d1d8-plate-exporter/spec.md`

## Purpose
Establish Hyper Barbies 3D as `Slot D0` (Deterministic 3D Geometric Truth) exporting pixel-registered `#808080` / `#2E2E2E` `D4`, `D5`, `0.00%`-skin hollow `D6A`, headless `D7`, `Q15` height lineup, and `COCO-18` OpenPose packs into `interop-bridge-envelope/v1` while strictly preserving `DEC-06` pipeline separation.

### Requirement: Deterministic 4-View Clay, 5-Layer Jigsaw, and Zero-Skin Depth-Occluded Hollow D6A Export
The Tab-5 exporter SHALL render `0/45/90/180 deg` `#808080` Plain and `#2E2E2E` Tailor `D4` sheets, auto-slice the 5 interlocking jigsaw crops, render `Q15` multi-sister metric height lineups, and use WebGL depth-buffer holdout (`colorWrite: false, depthWrite: true` on the body mesh) to export `0.00%`-skin hollow `#808080` `D6A` garments and headless `D7` plates packaged in `interop-bridge-envelope/v1` (`HB_M01..HB_M37` namespaced, `DEC-06` isolated).

#### Scenario: Exporting a complete D1-D8 ground-truth bundle for Antigravity agy and Spark image_gen
- **GIVEN** an unlocked or canonical sister posed in `O` (Orange-Girl Hip-Cocked Stance) wearing `G2`
- **WHEN** the user clicks `Export D1-D8 Studio Pack`
- **THEN** the studio generates a `.zip` containing native Plain + `#2E2E2E` Tailor 4-view `D4` PNGs, 5-layer jigsaw crops, `0.00%`-skin depth-occluded `D6A` garment PNGs, headless `D7` PNGs, matched `1024x1024` `COCO-18` OpenPose PNGs, and `interop-bridge-envelope/v1.json` with zero cross-engine merge violations.


## File: `openspec/changes/wave6-unified-studio-dual-overlays-and-d1d8-bridge/tasks.md`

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

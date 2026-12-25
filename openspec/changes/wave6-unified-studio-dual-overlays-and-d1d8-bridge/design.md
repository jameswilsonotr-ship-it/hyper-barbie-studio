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

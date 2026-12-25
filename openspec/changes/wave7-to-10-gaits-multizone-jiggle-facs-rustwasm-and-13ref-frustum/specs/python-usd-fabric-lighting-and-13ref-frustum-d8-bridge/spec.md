# Spec: Python/OpenUSD Fabric & Camera Shaders and 13-Reference Frustum D8 Hydration Bridge (Bay 10)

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

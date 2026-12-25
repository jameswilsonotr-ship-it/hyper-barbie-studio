# Hyper Barbies: The Complete 3D Vertex, 34-Region Tile Atlas, Dual Bone Kit & Decision Handbook

- **Edition:** Full-Glory Companion Markdown (mirrors the 70-page PDF 1-for-1)
- **Date:** 2026-12-24
- **Spec ID:** `HYPER_BARBIES_ADVANCED_SPEC_34_MORPHOLOGIES_AND_BASELINE_BIOMETRICS_v1` (`1.0.0`)
- **Status:** `PROPOSED_FOR_RESEARCH_AND_WAVE5_PLANNING`
- **PDF Counterpart:** `HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf` (70 pages, 22.10 MB, SHA-256 `29f48a2a76ea2e7953f6c15e9966091cab9c52730d3e75a188d4cdd07ff1b9a7`)
- **Shard Package:** `HB_3D_HANDBOOK_FULL_GLORY_SHARD_01_OF_04.zip` .. `04_OF_04.zip` (see `README_REASSEMBLE_FULL_GLORY_PDF_2026-12-24.md`)
- **Live Studio:** https://hyper-barbies.pages.dev/
- **GitHub Repo:** https://github.com/jameswilsonotr-ship-it/hyper-barbie-studio

> **Non-Destructive Guarantee:** Zero shrinking. The 15 Wave-2 modules and 540 Draft-3 presets are preserved in full and **expanded** into 34 dedicated anatomical morphology regions (`M01`–`M34`) across 7 clusters.

---

## Contents & PDF Page Directory

| Section | Title | PDF Page |
| :--- | :--- | :---: |
| Cover & TOC | Handbook Overview & Plate Directory | p. 1–2 |
| Part 1 | Zero-Jargon 3D Tutorial & Vertex Ground Truth (1.1–1.5) | p. 2–9 |
| Part 2 | Master 2D Atlas + 34 Dedicated Regional Tile Plates (`M01`–`M34`) | p. 10–45 |
| Part 3 | Dual Bone Kits (`163` vs `53` / `55`) + 8 Bone Plates & Collapse Ledger | p. 46–55 |
| Part 4 | Fleet Prior Art (20 Studios/Repos), 15 External Systems (2023–2026) & 6 Traps | p. 56–63 |
| Part 5 | Visual Decision Cards (`DEC-01`–`DEC-08`), Ballot & Wave-5 Build Sequence | p. 64–70 |

---

## Part 1: Zero-Jargon 3D Tutorial & Vertex Ground Truth

### 1.1 What Is a Vertex, a Mesh, and a Morph Target?

- **Vertex:** One single 3D dot `(X, Y, Z)` in space — measured in meters (`X` = left/right, `Y` = floor-to-head height, `Z` = front/back).
- **Mesh (Triangle Net):** Connecting three neighboring vertices makes one flat triangle (`face`). Connecting `27,036` triangles across `13,524` vertices produces the smooth human surface of `mpfb2_hm08_female_baseline.glb`.
- **Morph Target (Blendshape / Delta):** A saved recipe of tiny nudges `(dx, dy, dz)` applied to only the vertices in a region (for example, shifting waist dots inward or hip dots outward). The triangle count never changes, so the surface never tears.
- **Skeleton (Bone Kit):** Invisible interior hinges inside the mesh. Each vertex has skin weights (`0%–100%`) telling it which bone(s) to follow when an arm, hip, or knee rotates.
- **Physics Cloth (`THREE-XPBD`):** A separate mesh draped over the body that stretches, drapes, and collides against the body's capsule colliders in real time inside the browser.

### 1.2 Baseline Mesh & Current Vertex Inventory

| Asset / Source | Vertices | Details |
| :--- | :---: | :--- |
| `mpfb2_hm08_female_baseline.glb` (live web mesh) | **13,524** | `13,380` body + `144` eyes, `27,036` tris. Bounds: X `[-0.5351, 0.5351]`, Y `[0.0000, 1.7526]` m, Z `[-0.1005, 0.3193]`. |
| Raw MPFB2 `mpfb2_base.obj` | **19,158** | `13,380` body + `4,778` `HelperGeometry` (`144` eyes, `136` teeth, `226` tongue, `120` lashes, `2,674` tights, `720` skirt, `428` hair, `200` genital) + `1,000` `JointCubes`. |
| Staged MPFB2 `.target.gz` library | **1,258 files** | Full CC0 MPFB2 morph library staged in the workspace zip. |
| Extracted in `hm08_human_pack.js` | **46 keys** | Covers **17 / 34** regions natively (incl. all 4 new breakouts: `M12`, `M14`, `M17`, `M25`). |
| Custom analytical `(dx, dy, dz)` deltas to build | **17 / 34** | Pending sign-off on `DEC-01..DEC-08` so sliders match exact artistic intent without double-counting. |

### 1.3 Expansion Crosswalk: 15 Wave-2 Modules -> 34 Regions (Zero Shrinking)

| Wave-2 Module | Expanded Into | Notes |
| :--- | :--- | :--- |
| 1. morph-proportions | Expanded -> M01 (Allometric Frame & 4.0-HU Leg Share) | 1 -> 1 (Preserved 100% + paired with Layer-0 BIO-01..06) |
| 2. morph-dimples-spine | Split -> M02 (Lumbar Lordosis & Spinal Furrow) + M19 (Sacral Dimples) | 1 -> 2 (Separated spine posture from sacral dimples) |
| 3. morph-clavicle-neck | Expanded -> M03 (Clavicle/AC), M04 (SCM/Notch), M05 (Mohrenheim), M06 (Deltoid) | 1 -> 4 (Unpacked 4 distinct shoulder/neck landmarks) |
| 4. morph-axilla | Expanded -> M07 (Axillary Vault & Folds) + M08 (Axillary Mound & Chest Tail) | 1 -> 2 (Separated underarm vault from lateral chest tail) |
| 5. morph-region-c (Bay 46 Bust) | Expanded -> M09 (Footprint/Proj/IMD), M10 (Pole/Pitch/Ptosis), M11 (NAC/Asym) | 1 -> 3 (Unpacked all 9 Bay-46 v3 breast controls cleanly) |
| 6. morph-scapula-dorsal | Split -> M13 (Scapular Spine/Wing & C7) + dorsal half of M12* (Rib Cage) | 1 -> 2 (Gave rib cage its own dedicated slider M12*) |
| 7. morph-region-b (Waist/Midriff) | Split -> M12* (Rib Cage), M14* (Abdominal Wall), M15 (Lateral Waist Cinch) | 1 -> 3 (Fixed old lumping of ribs, belly wall, and side waist!) |
| 8. morph-region-a (Pelvis/Hips) | Split -> M16 (Iliac/ASIS), M17* (Pelvic Mound/Mons), M18 (Hip Flare/Violin Dip) | 1 -> 3 (Broke out M17* Pelvic Mound & separated upper/lower hip) |
| 9. morph-posterior-glutes | Preserved & Unified -> M19 (Apple Glute Shelf, Subgluteal Upsweep & Rhomboid) | 1 -> 1 (Full 5-parameter posterior glute shelf retained) |
| 10. morph-brachium-forearm | Expanded -> M20 (Brachium/Triceps), M21 (Carrying Angle/Elbow), M22 (Wrist/Ulna) | 1 -> 3 (Separated upper arm, elbow hinge, and wrist taper) |
| 11. morph-hands | Unified -> M23 (0.75-HU Hand Macro, Soft Knuckles, Dorsal Valleys & Webs) | 1 -> 1 (Full hand proportion & palm eminence suite) |
| 12. morph-hand-ungual (Q4.5) | Preserved -> M24 (3D Fingernail Plates, Transverse C-Curve & 6 Tip Presets) | 1 -> 1 (Mandatory Q4.5=A across all sisters) |
| 13. morph-thigh-adductor | Split -> M25* (Upper Thigh Root), M26 (IT Tract/Sartorius), M27 (VL/VMO Quads) | 1 -> 3 (Broke out M25* inner-thigh root from mid/lower quads) |
| 14. morph-knee-popliteal | Expanded -> M28 (Front Patella, Q-Angle & Hoffa) + M29 (Rear Popliteal & Hams) | 1 -> 2 (Separated front kneecap shield from back knee cords) |
| 15. morph-crural-ankle + foot-toes | Expanded -> M30 (Shin/Calf), M31 (Ankle/Achilles), M32 (Arch), M33 (Heel Pitch), M34 (Toes) | 2 -> 5 (Full lower-leg, ankle mortise, heel pitch & 10-toe split) |

### 1.4 Two-Tier Orthogonal Math (Preventing Double-Counting)

- **Layer 0 (Clinical Baseline):** Overall height, frame, and WHO-calibrated baseline proportions applied first.
- **Layer 1 (34 Regional Morphs `M01`–`M34`):** Pure local `(dx, dy, dz)` offsets layered on top of Layer 0. Keeping Layer 0 and Layer 1 orthogonal stops sliders from multiplying volume twice (ballooning hips/waist/bust).
- **Normative Step:** Recompute vertex normals and refit joint pivots whenever Layer 0 changes height or limb length.

### 1.5 Seeing 'The Forest': How the 4 Systems Work Together

1. **Body & Morph System (`mpfb2_hm08` + 34 regions):** Produces the exact shaped 3D human surface.
2. **Bone Kit / Rig (`163` Studio or `53` Game / `55` Breast):** Moves the body cleanly without breaking knees or shoulders.
3. **Garment / Cloth Layer (`G2` stretch knit vs `G3` structured corset + `THREE-XPBD`):** Skins or simulates outfits cleanly over the live morphed body.
4. **Browser Delivery (`hyper-barbies.pages.dev`):** Ships compact `.glb` meshes with sparse morph deltas and smooth WebGL/WebGPU rendering.

---

## Part 2: Complete 34-Region Tile Atlas Catalog (`M01`–`M34`)

Each region has a dedicated 4-up visual plate in the PDF (**Front 0°**, **Side 90°**, **Back 180°**, **From Above axial slice**). Full numeric vertex stats and MPFB2 readiness are listed below.

| ID | Region | Cluster | Active Verts | Mesh % | Y-Band (m) | BBox (cm W×H×D) | Status | MPFB2 Targets / Notes |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **M01** | Global Stature & Leg-to-Torso Ratio | Scales legs below the 4.0-HU hip joint while locking head and torso proportions so a 6'1" character never gets a stretched torso or bobble-head. | 13,447 | 99.4% | `0.000–1.753` | `107.0×175.3×42.0` | MPFB2-Ready | `clinical_proportions_ideal` |
| **M02** | Lower-Back S-Curve & Spinal Groove | Carves the center-back erector spinae furrow (6–14 mm deep) and sets lumbar lordosis curvature across upright, leaning, and lying poses. | 318 | 2.4% | `0.837–1.341` | `16.1×50.4×8.4` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M03** | Collarbone Definition & Shoulder-Tip Step | Sharpens or softens the S-shaped collarbone ridge and the small bony step where the collarbone meets the outer shoulder cap. | 4,490 | 33.2% | `0.937–1.472` | `107.0×53.5×38.5` | MPFB2-Ready | `c2_shoulder_width` |
| **M04** | Throat Hollow & Neck V-Tendons | Sculpts the jugular notch hollow at the base of the front throat and the 42° V-shaped neck tendons framing it. | 4,482 | 33.1% | `1.455–1.753` | `18.3×29.8×22.3` | MPFB2-Ready | `c1_neck_slender`, `c1_neck_tall` |
| **M05** | Sub-Collarbone Hollow (Mohrenheim's Fossa) | Creates the subtle natural indentation just under the outer collarbone between the chest muscle and front shoulder cap. | 118 | 0.9% | `1.342–1.449` | `35.9×10.6×10.4` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M06** | Outer Shoulder Cap Roundness (Deltoid) | Controls the rounded athletic sweep of the outer shoulder cap without widening the underlying rib cage. | 4,434 | 32.8% | `0.937–1.459` | `107.0×52.3×38.5` | MPFB2-Ready | `c2_shoulder_width` |
| **M07** | Armpit Vault & Front/Back Armpit Folds | Carves the real hollow of the underarm plus the front chest tendon and back lat fold as the arm lifts from 0° to 165°. | 444 | 3.3% | `1.257–1.405` | `45.7×14.8×22.8` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M08** | Upper-Outer Chest & Armpit Crease Tail | Separates the small soft-tissue pad between the upper outer breast and the front armpit crease (Tail of Spence). | 312 | 2.3% | `1.252–1.376` | `40.0×12.3×16.2` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M09** | Breast Footprint, Forward Projection & Cleavage Gap | Sets base width on the chest wall, forward projection (62–73 mm), cone vs. round taper, inner cleavage gap (IMD), and underbust crease height. | 336 | 2.5% | `1.148–1.348` | `29.0×20.0×9.4` | MPFB2-Ready | `c3_breast_maxcup`, `c3_breast_projection`, `c3_breast_cleavage_in` |
| **M10** | Upper-vs-Lower Breast Slope, Pitch & Gravity Sag | Controls upper-pole fullness vs. lower-pole bowl (45:55 Mallucci ratio), upward/downward nipple pitch, firmness, and natural gravity drop. | 467 | 3.5% | `1.127–1.392` | `33.6×26.6×13.9` | MPFB2-Ready | `c3_breast_firmness_max`, `c3_breast_lift_up`, `c3_upper_pole_fill` |
| **M11** | Areola / Nipple Geometry & Natural Left/Right Asymmetry | Sculpts subtle 3D areola dome diameter (40 mm), nipple projection, and optional 5–15% natural left/right volume difference. | 216 | 1.6% | `1.224–1.303` | `27.7×8.0×5.9` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M12** | Rib Cage Width, 75° Subcostal Arch & Floating Ribs | Explicitly separated from Waist & Breast! Controls underbust rib-cage taper, the inverted-V costal arch under the sternum, side rib hints when arms lift, and ribs 10–12. | 820 | 6.1% | `1.088–1.310` | `30.8×22.2×23.2` | MPFB2-Ready | `c2_ribcage_taper`, `c2_ribcage_expand`, `c2_chest_depth` |
| **M13** | Shoulder Blades (Scapulae) & Base-of-Neck C7 Bump | Sculpts the C7 vertebra bump at the back of the neck and the triangular shoulder-blade ridges (flush 0 mm to 10 mm athletic pop). | 318 | 2.4% | `1.190–1.452` | `36.7×26.2×8.0` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M14** | Front Abdominal Wall, 11-Lines & Navel Hood | Explicitly separated from lateral waist cinch! Controls flat vs. soft lower belly contour, vertical midline groove, athletic 11-lines (never blocky six-pack), and oval belly-button hood. | 241 | 1.8% | `0.913–1.213` | `26.9×30.0×15.0` | MPFB2-Ready | `c4_abs_tone`, `c4_abs_soft_wall` |
| **M15** | Side Waist Pinch & Rib-to-Hip S-Curve (Region B) | Controls pure side-profile waist narrowing between the 10th rib and top of the hip bone (tiers B1 athletic taut through B4 hyper-sculpted). | 665 | 4.9% | `0.942–1.259` | `32.8×31.6×25.8` | MPFB2-Ready | `c4_waist_cinch` |
| **M16** | Upper Hip Bone Rim & Front Hip Pearls (Region A) | Sculpts the upper iliac crest shelf (~3.55 HU) and the two subtle front pelvic bone points (ASIS pearls) where low-rise waistbands rest. | 727 | 5.4% | `0.752–1.259` | `39.4×50.7×25.8` | MPFB2-Ready | `c5_high_hip_shelf`, `c5_pelvis_tone` |
| **M17** | Inguinal V-Crease & Pelvic Mound / Mons | Explicitly separated out of Region A! Controls the 38° V-lines framing the lower pelvis and the subtle front contour of the mons pubis with a smooth midline seam guard. | 53 | 0.4% | `0.805–0.939` | `9.2×13.4×12.4` | MPFB2-Ready | `c5_pelvic_mound_mons` |
| **M18** | Outer Hip Width (4.0 HU) & Violin-Hip Dip | Sets maximum lower-hip width at the greater trochanter (4.00 HU) and toggles the natural side indentation ('hip dip') between upper and lower hip. | 258 | 1.9% | `0.782–1.026` | `40.2×24.4×23.7` | MPFB2-Ready | `c5_hips_flare` |
| **M19** | Lower-Back Venus Dimples & Rear Glute Shelf | Sculpts the twin sacral Dimples of Venus above the tailbone, the diamond lower-back plane, the upswept under-glute crease, and upper-vs-lower glute projection. | 1,000 | 7.4% | `0.630–1.216` | `40.0×58.6×25.8` | MPFB2-Ready | `c6_glute_volume_up`, `c6_pelvic_depth_ap` |
| **M20** | Upper Arm Fullness, Triceps & Inner Arm Groove | Controls upper-arm slimness vs. athletic tone, the 3-head back-of-arm triceps sweep, and the inner biceps groove. | 348 | 2.6% | `1.204–1.393` | `68.6×18.9×9.5` | MPFB2-Ready | `c7_arm_tone` |
| **M21** | Female Elbow Carrying Angle (13.5°) & Elbow Dimples | Sets the natural outward female forearm angle when arms hang straight (vanishing smoothly as the elbow bends) plus inner/outer elbow crease dimples. | 442 | 3.3% | `1.074–1.213` | `91.1×13.9×19.3` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M22** | Forearm Taper, Wrist Bone Pearl & Thumb Hollow | Tapers the forearm cleanly down to a delicate wrist, adds the outer wrist bone bump (ulnar styloid), and carves the thumb-side snuffbox hollow. | 1,210 | 8.9% | `0.970–1.124` | `98.0×15.3×25.4` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M23** | Hand Proportions, Soft Knuckles & Finger Webbing | Shapes slender elongated hands (0.75 HU), tapered fingers, soft knuckle valleys, palm pads, and curved skin webs between fingers. | 2,424 | 17.9% | `0.937–1.045` | `107.0×10.8×11.3` | MPFB2-Ready | `c7_ungual_finger_len` |
| **M24** | 3D Fingernail Beds, Arch Curvature & Tip Shapes (Q4.5) | Controls the curved 3D fingernail plates tucked 0.4 mm into the nail fold, width-to-length ratio, and tip length/shape presets (natural, almond, stiletto). | 0 | 0.0% | `0.000–1.750` | `20.0×20.0×15.0` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M25** | Upper Inner Thigh Root & Gap Contour | Explicitly separated from mid-thigh! Controls the top inner-thigh adductor contour, upper-thigh diamond aperture, and smooth back seam into the under-glute fold. | 690 | 5.1% | `0.464–0.911` | `40.2×44.8×23.5` | MPFB2-Ready | `c7_upper_thigh_full`, `c7_upper_thigh_sculpt` |
| **M26** | Outer Thigh IT-Band Groove & Front Diagonal Ribbon | Adds subtle athletic outer-thigh longitudinal definition (IT tract) and the diagonal sartorius muscle ribbon from front hip toward inner knee. | 414 | 3.1% | `0.496–0.844` | `40.2×34.8×19.5` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M27** | Front Quad Stagger (High Outer Peak vs. Low Inner Teardrop) | Places the outer quad sweep higher on the thigh (~5.1 HU) and the inner teardrop muscle 2.5–4 cm lower (~5.75 HU) with natural forward femur bow. | 410 | 3.0% | `0.455–0.785` | `42.4×33.0×12.7` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M28** | Kneecap Shield, Female Q-Angle & Front Knee Dimples | Shapes the heart-shaped patella shield, 15–17° female knee alignment, hollow above the kneecap, and twin lower-knee dimples that flatten past 60° bend. | 220 | 1.6% | `0.399–0.552` | `44.3×15.3×11.2` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M29** | Back-of-Knee Hollow & Hamstring Tendon Cords | Carves the diamond hollow behind the knee and raises the inner/outer hamstring cords smoothly when the knee bends between 15° and 75°. | 126 | 0.9% | `0.398–0.552` | `44.2×15.4×5.8` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M30** | Sharp Shin Crest & Asymmetric High-Set Calf Muscle | Sculpts the clean front tibial shin line and places the inner calf curve 1.5–2.5 cm lower than the outer calf curve with a 1.68 calf-to-ankle taper. | 702 | 5.2% | `0.027–0.515` | `45.2×48.8×16.5` | MPFB2-Ready | `c7_calf_sculpt`, `c7_swan_leg_taper` |
| **M31** | Oblique Ankle Bones, Achilles Cord & Heel Grooves | Places the outer ankle bone 1.2 cm lower and slightly further back than the inner ankle bone (16° tilt) and carves the vertical hollows beside the Achilles tendon. | 446 | 3.3% | `0.031–0.404` | `45.2×37.2×16.1` | MPFB2-Ready | `c7_swan_leg_taper` |
| **M32** | Foot Slimness, Inner Arch Vault & Heel Cup | Controls overall foot length (14.5–15% of height), slender midfoot arch lift on the inside edge, rounded heel cup, and subtle top-of-foot tendons. | 434 | 3.2% | `0.000–0.074` | `46.6×7.4×15.4` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M33** | High-Heel Arch Pitch & Toe Counter-Hinge (0° to 55°) | Couples downward ankle point (+0° flat, +35° demi-pointe, +55° stiletto heel) with an equal upward bend at the ball of the foot so toes lie flat on the shoe. | 2,126 | 15.7% | `0.000–0.093` | `46.6×9.3×22.6` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |
| **M34** | 10 Individual Toes (Egyptian/Greek/Roman) & 3D Toenails | Sets relative toe lengths (longest 1st vs. 2nd toe), natural toe spacing, and 10 real 3D toenail plates directly on the hm08 foot geometry. | 1,748 | 12.9% | `0.000–0.045` | `46.6×4.5×10.2` | Custom Delta Needed | *(custom analytical `(dx, dy, dz)`)* |

### Detailed Regional Notes (`M01`–`M34`)

- **M01 — Global Stature & Leg-to-Torso Ratio** (Scales legs below the 4.0-HU hip joint while locking head and torso proportions so a 6'1" character never gets a stretched torso or bobble-head., `13,447` verts / `99.4%`, MPFB2-Ready): Drives dynamic leg/arm bone rest-length scaling before posing.
- **M02 — Lower-Back S-Curve & Spinal Groove** (Carves the center-back erector spinae furrow (6–14 mm deep) and sets lumbar lordosis curvature across upright, leaning, and lying poses., `318` verts / `2.4%`, Custom Delta Needed): Coupled directly to spine01..05 (163) / spine_01..03 (53) pitch.
- **M03 — Collarbone Definition & Shoulder-Tip Step** (Sharpens or softens the S-shaped collarbone ridge and the small bony step where the collarbone meets the outer shoulder cap., `4,490` verts / `33.2%`, MPFB2-Ready): Follows clavicle.L/R rotation during arm shrugs and overhead reach.
- **M04 — Throat Hollow & Neck V-Tendons** (Sculpts the jugular notch hollow at the base of the front throat and the 42° V-shaped neck tendons framing it., `4,482` verts / `33.1%`, MPFB2-Ready): Anchored below neck01 / neck_01; sits cleanly below the Q1.4 head-swap seam.
- **M05 — Sub-Collarbone Hollow (Mohrenheim's Fossa)** (Creates the subtle natural indentation just under the outer collarbone between the chest muscle and front shoulder cap., `118` verts / `0.9%`, Custom Delta Needed): Prevents stiff plastic cylinder shoulders under grazing studio light.
- **M06 — Outer Shoulder Cap Roundness (Deltoid)** (Controls the rounded athletic sweep of the outer shoulder cap without widening the underlying rib cage., `4,434` verts / `32.8%`, MPFB2-Ready): Deforms with upperarm01.L/R (163) / upperarm_l/r (53); critical for sleeveless tops.
- **M07 — Armpit Vault & Front/Back Armpit Folds** (Carves the real hollow of the underarm plus the front chest tendon and back lat fold as the arm lifts from 0° to 165°., `444` verts / `3.3%`, Custom Delta Needed): Eliminates WebGL armpit pinching when raising arms into X or V poses.
- **M08 — Upper-Outer Chest & Armpit Crease Tail** (Separates the small soft-tissue pad between the upper outer breast and the front armpit crease (Tail of Spence)., `312` verts / `2.3%`, Custom Delta Needed): Critical for strapless G3 corsets and halter armholes so tissue doesn't clip.
- **M09 — Breast Footprint, Forward Projection & Cleavage Gap** (Sets base width on the chest wall, forward projection (62–73 mm), cone vs. round taper, inner cleavage gap (IMD), and underbust crease height., `336` verts / `2.5%`, MPFB2-Ready): Primary driver for G2 stretch-knit sternum bridging and G3 underwire cups.
- **M10 — Upper-vs-Lower Breast Slope, Pitch & Gravity Sag** (Controls upper-pole fullness vs. lower-pole bowl (45:55 Mallucci ratio), upward/downward nipple pitch, firmness, and natural gravity drop., `467` verts / `3.5%`, MPFB2-Ready): Pairs with breast.L/R jiggle bones (163 / 55-bone rig) or static spine_03 (53).
- **M11 — Areola / Nipple Geometry & Natural Left/Right Asymmetry** (Sculpts subtle 3D areola dome diameter (40 mm), nipple projection, and optional 5–15% natural left/right volume difference., `216` verts / `1.6%`, Custom Delta Needed): Zero effect on rigid bone pivots; smoothed over by G2/G3 garment shells.
- **M12 — Rib Cage Width, 75° Subcostal Arch & Floating Ribs** (Explicitly separated from Waist & Breast! Controls underbust rib-cage taper, the inverted-V costal arch under the sternum, side rib hints when arms lift, and ribs 10–12., `820` verts / `6.1%`, MPFB2-Ready): Defines the hard 3.5 mm Skeletal SDF bone guard that caps G3 corset compression.
- **M13 — Shoulder Blades (Scapulae) & Base-of-Neck C7 Bump** (Sculpts the C7 vertebra bump at the back of the neck and the triangular shoulder-blade ridges (flush 0 mm to 10 mm athletic pop)., `318` verts / `2.4%`, Custom Delta Needed): Slides 1:2 with shoulder01 / clavicle rotation during arm reach.
- **M14 — Front Abdominal Wall, 11-Lines & Navel Hood** (Explicitly separated from lateral waist cinch! Controls flat vs. soft lower belly contour, vertical midline groove, athletic 11-lines (never blocky six-pack), and oval belly-button hood., `241` verts / `1.8%`, MPFB2-Ready): Driven by spine03..04 / spine_01..02 during forward bends; sets front G2/G3 ease.
- **M15 — Side Waist Pinch & Rib-to-Hip S-Curve (Region B)** (Controls pure side-profile waist narrowing between the 10th rib and top of the hip bone (tiers B1 athletic taut through B4 hyper-sculpted)., `665` verts / `4.9%`, MPFB2-Ready): Directly tested in our G2/G3 Clothing Studio (Olivia B1/B2 vs. B4 decision).
- **M16 — Upper Hip Bone Rim & Front Hip Pearls (Region A)** (Sculpts the upper iliac crest shelf (~3.55 HU) and the two subtle front pelvic bone points (ASIS pearls) where low-rise waistbands rest., `727` verts / `5.4%`, MPFB2-Ready): Anchors beltlines and G3 corset lower hip flanges.
- **M17 — Inguinal V-Crease & Pelvic Mound / Mons** (Explicitly separated out of Region A! Controls the 38° V-lines framing the lower pelvis and the subtle front contour of the mons pubis with a smooth midline seam guard., `53` verts / `0.4%`, MPFB2-Ready): Needs your numeric profile choice in Decision DEC-04 (subtle clinical vs. slider).
- **M18 — Outer Hip Width (4.0 HU) & Violin-Hip Dip** (Sets maximum lower-hip width at the greater trochanter (4.00 HU) and toggles the natural side indentation ('hip dip') between upper and lower hip., `258` verts / `1.9%`, MPFB2-Ready): Coupled to thigh_l/r socket width so leg swings never pinch the outer hip.
- **M19 — Lower-Back Venus Dimples & Rear Glute Shelf** (Sculpts the twin sacral Dimples of Venus above the tailbone, the diamond lower-back plane, the upswept under-glute crease, and upper-vs-lower glute projection., `1,000` verts / `7.4%`, MPFB2-Ready): Shapes rear G2 stretch-knit bridging across the gluteal cleft.
- **M20 — Upper Arm Fullness, Triceps & Inner Arm Groove** (Controls upper-arm slimness vs. athletic tone, the 3-head back-of-arm triceps sweep, and the inner biceps groove., `348` verts / `2.6%`, MPFB2-Ready): Deforms along upperarm01/02.L/R (163) or upperarm_l/r (53).
- **M21 — Female Elbow Carrying Angle (13.5°) & Elbow Dimples** (Sets the natural outward female forearm angle when arms hang straight (vanishing smoothly as the elbow bends) plus inner/outer elbow crease dimples., `442` verts / `3.3%`, Custom Delta Needed): Adjusts lowerarm rest angle and prevents inner-elbow candy-wrapper collapse.
- **M22 — Forearm Taper, Wrist Bone Pearl & Thumb Hollow** (Tapers the forearm cleanly down to a delicate wrist, adds the outer wrist bone bump (ulnar styloid), and carves the thumb-side snuffbox hollow., `1,210` verts / `8.9%`, Custom Delta Needed): Requires split lowerarm02 twist or Dual-Quaternion shader when turning palm up/down.
- **M23 — Hand Proportions, Soft Knuckles & Finger Webbing** (Shapes slender elongated hands (0.75 HU), tapered fingers, soft knuckle valleys, palm pads, and curved skin webs between fingers., `2,424` verts / `17.9%`, MPFB2-Ready): Driven by 19 hand bones/side (163) or 16 hand bones/side (53).
- **M24 — 3D Fingernail Beds, Arch Curvature & Tip Shapes (Q4.5)** (Controls the curved 3D fingernail plates tucked 0.4 mm into the nail fold, width-to-length ratio, and tip length/shape presets (natural, almond, stiletto)., `0` verts / `0.0%`, Custom Delta Needed): Locked mandatory across all sisters by Keep Ballot Q4.5 = A.
- **M25 — Upper Inner Thigh Root & Gap Contour** (Explicitly separated from mid-thigh! Controls the top inner-thigh adductor contour, upper-thigh diamond aperture, and smooth back seam into the under-glute fold., `690` verts / `5.1%`, MPFB2-Ready): Critical thigh_l/r root weight zone to prevent groin pinching during walking.
- **M26 — Outer Thigh IT-Band Groove & Front Diagonal Ribbon** (Adds subtle athletic outer-thigh longitudinal definition (IT tract) and the diagonal sartorius muscle ribbon from front hip toward inner knee., `414` verts / `3.1%`, Custom Delta Needed): Follows thigh_l/r rotation; keeps long legs reading organic rather than cylindrical.
- **M27 — Front Quad Stagger (High Outer Peak vs. Low Inner Teardrop)** (Places the outer quad sweep higher on the thigh (~5.1 HU) and the inner teardrop muscle 2.5–4 cm lower (~5.75 HU) with natural forward femur bow., `410` verts / `3.0%`, Custom Delta Needed): Replaces tube-like legs with authentic anatomical silhouette from every angle.
- **M28 — Kneecap Shield, Female Q-Angle & Front Knee Dimples** (Shapes the heart-shaped patella shield, 15–17° female knee alignment, hollow above the kneecap, and twin lower-knee dimples that flatten past 60° bend., `220` verts / `1.6%`, Custom Delta Needed): Requires dynamic knee bone pivot re-centering when height changes 5'10" -> 6'1".
- **M29 — Back-of-Knee Hollow & Hamstring Tendon Cords** (Carves the diamond hollow behind the knee and raises the inner/outer hamstring cords smoothly when the knee bends between 15° and 75°., `126` verts / `0.9%`, Custom Delta Needed): Pose-coupled corrective zone behind calf_l/r hinge.
- **M30 — Sharp Shin Crest & Asymmetric High-Set Calf Muscle** (Sculpts the clean front tibial shin line and places the inner calf curve 1.5–2.5 cm lower than the outer calf curve with a 1.68 calf-to-ankle taper., `702` verts / `5.2%`, MPFB2-Ready): Gives unmistakable human lower-leg balance from both front and back.
- **M31 — Oblique Ankle Bones, Achilles Cord & Heel Grooves** (Places the outer ankle bone 1.2 cm lower and slightly further back than the inner ankle bone (16° tilt) and carves the vertical hollows beside the Achilles tendon., `446` verts / `3.3%`, MPFB2-Ready): Frames the foot_l/r ankle pivot cleanly in heels or barefoot poses.
- **M32 — Foot Slimness, Inner Arch Vault & Heel Cup** (Controls overall foot length (14.5–15% of height), slender midfoot arch lift on the inside edge, rounded heel cup, and subtle top-of-foot tendons., `434` verts / `3.2%`, Custom Delta Needed): Stays grounded on y = 0.0 m across both plantigrade and heeled poses.
- **M33 — High-Heel Arch Pitch & Toe Counter-Hinge (0° to 55°)** (Couples downward ankle point (+0° flat, +35° demi-pointe, +55° stiletto heel) with an equal upward bend at the ball of the foot so toes lie flat on the shoe., `2,126` verts / `15.7%`, Custom Delta Needed): Rotates foot_l/r (+theta) and ball_l/r (-theta) simultaneously.
- **M34 — 10 Individual Toes (Egyptian/Greek/Roman) & 3D Toenails** (Sets relative toe lengths (longest 1st vs. 2nd toe), natural toe spacing, and 10 real 3D toenail plates directly on the hm08 foot geometry., `1,748` verts / `12.9%`, Custom Delta Needed): Articulated individually by 26 toe bones in 163-kit, or hinged together by ball_l/r in 53-kit.

---

## Part 3: Dual Bone Kits (`163` vs `53` / `55`) & Collapse Ledger

### The 3 Rigs Inside the Staged MPFB2 Zip

| Rig File | Bone Count | Best Use |
| :--- | :---: | :--- |
| `rig.default.json` | **163** | High-detail studio master (individual spine/neck segments, toes, facial controls, twist helpers) |
| `rig.game_engine.json` | **53** | Fast WebGL/WebGPU real-time browser rig (clean humanoid hierarchy, lowest skinning cost) |
| `rig.game_engine_with_breast.json` | **55** | Same 53-bone real-time rig + `breast_l` and `breast_r` secondary-motion bones (VRM 1.0 compatible) |

### Complete 163-to-53 Bone Collapse Ledger (12 Groups)

| Group | 163-Bone Studio Set | Collapsed To (53-Bone Game) | Behavior / Notes |
| :--- | :--- | :--- | :--- |
| **Root & Pelvis** | root, pelvis.L, pelvis.R (3 bones) | Root, pelvis (2 bones) | pelvis.L + pelvis.R weights sum 100% into single `pelvis` bone. |
| **Spine Column** | spine01..spine05 (5 bones, top-down) | spine_01, spine_02, spine_03 (3 bones, bottom-up) | 5 authoring vertebrae merge pairwise into lower, mid, and upper torso (`spine_01..03`). |
| **Pectoral / Bust** | breast.L, breast.R (2 bones) | Collapsed into `spine_03` (53) OR kept in 55-Bone Rig / VRM SpringBone | In strict 53-bone export, `breast.L/R` weights add directly onto `spine_03` (chest) so sum = 1.000. |
| **Neck & Head** | neck01..neck03, head (4 bones) | neck_01, head (2 bones) | `neck01..03` blend into `neck_01` + lower `head`; Q1.4 neck socket sits at `neck_01`. |
| **Face, Eyes, Jaw & Tongue** | jaw, eye.L/R, tongue00..07, 55 facial muscle bones (68 bones) | Collapsed 100% into `head` (0 extra game bones) | All 68 facial/oral bone weights add onto `head`; facial expressions move to ARKit-52 morph targets. |
| **Clavicle & Scapula** | clavicle.L/R, shoulder01.L/R (4 bones) | clavicle_l, clavicle_r (2 bones) | `shoulder01.L/R` scapular helper weights merge into `clavicle_l/r` + `spine_03`. |
| **Upper & Lower Arms** | upperarm01/02.L/R, lowerarm01/02.L/R (8 split-twist bones) | upperarm_l/r, lowerarm_l/r (4 bones) | `01 + 02` twist pairs sum into single `upperarm` and `lowerarm` segments. |
| **Wrist & Palm Metacarpals** | wrist.L/R, metacarpal1..4.L/R (10 bones) | hand_l, hand_r (2 bones) | 4 palm-cupping `metacarpal` weights per hand merge into `hand_l / hand_r`. |
| **5 Fingers (Phalanges)** | finger1-1..finger5-3 L & R (30 bones) | thumb_01..03, index_01..03, middle_01..03, ring_01..03, pinky_01..03 L/R (30 bones) | Exact 1-to-1 preservation! Every single finger joint in 163 survives in 53. |
| **Thighs & Calves** | upperleg01/02.L/R, lowerleg01/02.L/R (8 split-twist bones) | thigh_l/r, calf_l/r (4 bones) | `01 + 02` thigh and shin twist pairs sum into `thigh_l/r` and `calf_l/r`. |
| **Ankle & Midfoot** | foot.L, foot.R (2 bones) | foot_l, foot_r (2 bones) | Exact 1-to-1 ankle hinge preservation. |
| **10 Multi-Joint Toes** | toe1-1..toe5-3 L & R (26 individual toe bones) + special01..06 (3) | ball_l, ball_r (2 forefoot MTP hinges) | All 13 toe bones per foot sum cleanly into `ball_l` / `ball_r` forefoot hinge. |

---

## Part 4: Fleet Prior Art, External Systems (2023–2026) & 6 Practitioner Traps

### 4.1–4.2 Prior Art Already Live in Our Fleet (20 Studios & Pinned Repos)

| # | Name / Repo | Type | Status / Role |
| :---: | :--- | :--- | :--- |
| 1 | Coven 3D Switcher v2 (Real 13,524v hm08 Mesh + 4 Spec Tracks) | custom |  |
| 2 | G2 / G3 Clothed Garment Fit Test v2 (Olivia 5'10" vs Bunny 6'1") | custom |  |
| 3 | Bay 46 CAD Studio v3 (High-Density Parametric Breast Morphometry) | custom |  |
| 4 | Wave 3 Pose & 163-to-53 Bone Collapse Studio v2 | custom |  |
| 5 | Wave 4 4-Quadrant Orthographic CAD & Turnaround Exporter v2 | custom |  |
| 6 | Humanoit Studio — Full Web Character, Hair & Garment Editor | repo |  |
| 7 | CharacterCreator — base_body.glb + Cloth & Breast Physics | repo |  |
| 8 | Open Anatomy 3D — Female & Male Muscle/Skeletal GLB Explorer | repo |  |
| 9 | MakeHuman-JS v2 — Real hm08 Mesh + EthnicSkinBlender & Factors | repo |  |
| 10 | Hyperframes v2 — Zero-Iframe 3D Choreography & Morph Timeline | repo |  |
| 11 | AniFace — 52-Channel ARKit Facial Blendshape Mixer | repo |  |
| 12 | CCapture.js v2 — Deterministic 3D Turnaround & 4-Angle Sheet | repo |  |
| 13 | Face-to-Blendshape 3D — MediaPipe Live Head GLB Driver | repo |  |
| 14 | GSplat-FLAME v2 — 26,000-Splat 3DGS Head Avatar & FLAME Stage | repo |  |
| 15 | MetaHuman-to-GLB v2 — Instant PBR Skin Shader Lab + UE 5.6/5.7 Gallery | repo |  |
| 16 | OSSOS — 18+ IK Solvers, BVH Retargeting & Dual-Quaternion Skinning | repo |  |
| 17 | PoseForge — Next.js 15 Interactive 3D Bone Gizmo & Keyframe Studio | repo |  |
| 18 | MPFB2 — Real 13,524-Vert hm08 Base Mesh & 7-Cluster .target Lab | repo |  |
| 19 | Naver Anny — SOMA (13,718v) Clinical Baseline & 163/53 Skeleton Lab | repo |  |
| 20 | THREE-XPBD — Live 60 FPS Cloth Drape & Strain Heatmap on Real hm08 | repo |  |

### 4.3 External Prior Art (2023–2026): Parametric 3D Human Body & Morph Systems

| System | License | Key Specs | Why It Matters for Hyper Barbies |
| :--- | :--- | :--- | :--- |
| [Anny (NAVER LABS Europe, Nov 2025 / v0.6.2 Oct 2026)](https://github.com/naver/anny) | `Apache-2.0 + CC0` | 13,718v SOMA / 13,380v MPFB2 mesh; 163/104 bones; continuous WHO-calibrated phenotype anchors + local changes. | Proves CC0 MPFB2 targets + WHO anthropometry ship legally under Apache-2.0; recomputes joint centers after morphing. |
| [MHR — Momentum Human Rig (Meta Reality Labs, Nov 2025 / 2026)](https://github.com/facebookresearch/MHR) | `Apache-2.0` | 7 LODs (~18k v default), 127 joints; decouples 68 skeletal length params from 45 body/head/hand identity coeffs + L1-sparse pose correctives. | Validates splitting bone-length scaling from soft-tissue morphs; our 34 semantic regions beat opaque PCA coeffs[0..44]. |
| [SOMA-X (NVIDIA Research, Mar 2026)](https://github.com/NVlabs/SOMA-X) | `Apache-2.0` | Unified body/hand rig across mid/low/extra-low LODs; swaps MHR, Anny, & GarmentMeasurements backends + procedural twist JSON. | Validates our dual-mesh (MPFB2 hm08 + Anny SOMA) support and sidecar procedural twist transforms. |
| [ATLAS (Meta Reality Labs, ICCV 2025)](https://arxiv.org/html/2508.15767v1) | `Academic / MHR Base` | 115,834v studio capture (CAESAR + SizeUSA), 77 joints; aligns all soft-tissue variation to a fixed skeleton and scales bones at LBS. | Theoretical proof for why decoupling skeleton frame (BIO-01/05) from soft tissue (BIO-02..04 + Layer 1) stops joint drift. |
| [SKEL v3 (Max Planck / Inria, Dec 2026)](https://github.com/MarilynKeller/SKEL) | `Non-Commercial MPG` | Re-rigs SMPL skin with a rigid internal biomechanical skeleton (ribcage, sternum, skull, 46 anatomical joint angles). | Gold-standard anatomical reference for our Rib-Cage SDF Guard (M12*), though non-commercial license blocks shipping SKEL. |
| [SMPL-X / STAR / SUPR (Max Planck / Meshcapade)](https://arxiv.org/abs/1904.05866) | `Non-Commercial Trap` | 10,475v global PCA betas (`R^10+`); changing waist entangles shoulders/height; commercial licensing gated via Epic/Meshcapade. | Exact licensing and PCA-entanglement trap we avoided by choosing CC0 MPFB2 hm08 + Apache-2.0 Anny. |
| [CharMorph & MB-Lab (Blender Community, 2024–2025)](https://github.com/Upliner/CharMorph) | `GPL-3.0 / AGPL-3.0` | Blender parametric character creators with regional sliders and combined vertex masks for real-time garment fitting. | Great UX & combined garment-mask inspiration, but GPL/AGPL copyleft is unsuitable for clean web GLB distribution. |
| [Daz Genesis 9 & HumGen3D (Commercial Benchmarks)](https://humgen3d.com/docs/faq/license-faq) | `Proprietary EULA` | ~25.1k base verts + separate eye/lash/mouth follower meshes, subdivision HD details, and FACS/pJCM pose drivers. | Proves creator demand for granular regional sliders, while EULAs forbid shipping web `.glb` generators—making our open studio unique. |

### 4.4 External Prior Art (2023–2026): Dual-LOD Rigging & Real-Time Browser Cloth

| System | License | Key Specs | Why It Matters for Hyper Barbies |
| :--- | :--- | :--- | :--- |
| [VRM 1.0 & @pixiv/three-vrm v3 (VRM Consortium, 2024–2026)](https://github.com/vrm-c/vrm-specification) | `MIT` | glTF 2.0 native standard: 55 humanoid bones + `VRMC_springBone` (capsule-collided jiggle/skirt chains) + `VRMC_node_constraint` twist roll. | Lets our 53-bone GLB add optional 2-bone bust/glute jiggle & forearm twist roll natively inside Three.js WebGL/WebGPU! |
| [UE5 MetaHuman DNA / RigLogic + RBF Solver (Epic Games)](https://dev.epicgames.com/documentation/metahuman/maya-pose-editor) | `Proprietary Ref` | Multi-LOD skeleton & RBF pose-space solvers; strips helper/twist bones at lower LODs and bakes differences into corrective morphs. | Blueprint for collapsing 163 -> 53 bones while baking armpit/knee/hip-crease RBF pose correctives. |
| [Godot 4 SkeletonProfileHumanoid & Unity/Mixamo Standards](https://docs.godotengine.org/en/stable/classes/class_skeletonprofilehumanoid.html) | `MIT / CC-BY-3.0` | 56-bone Godot profile (53 without Jaw/Eyes) & 55-bone Unity Humanoid (53 without Eyes); BoneMap normalizes A-pose vs. T-pose. | Confirms our 53-bone `rig.game_engine.json` is 1:1 plug-and-play with Unity, Unreal, Godot 4, and Mixamo animations. |
| [Three.js WebGPU / TSL Compute Cloth (Bandinopla / Cincotti, 2025–2026)](https://github.com/ccincotti3/webgpu_cloth_simulator) | `MIT (Three.js)` | GPU XPBD cloth on skinned GLBs; deduplicates split UV-seam vertices and blends skinned pose (`w=0`) with cloth physics (`w=1`). | Key upgrade path for G2/G3 garments: weld UV seams for physics, pin G3 boning (`w=0`), and recompute rest lengths on morph. |
| [GarmentCode / PyGarment (ETH Zurich, TOG 2023 / ECCV 2024–2026)](https://github.com/maria-korosteleva/GarmentCode) | `MIT` | Parametric 2D sewing panels (`Edge`, `Panel`) driven by `GarmentMeasurements` before 3D Warp draping. | Proves why G3 non-stretch corsets must resize panel rest lengths (Petite vs. Tall/Curvy) rather than stretching one 3D mesh. |
| [HOOD & SNUG Neural Dynamic Garments (CVPR 2022–2023)](https://github.com/dolorousrtur/hood) | `MIT` | Hierarchical GNN & physics-energy garment drape models handling arbitrary garment meshes over posed bodies. | Great offline ground-truth reference for baking lightweight pose-wrinkle blendshapes without heavy browser ML. |
| [UE5.8 Chaos Panel Cloth Dataflow (`Inpaint Weights` + `MaxDistance`)](https://dev.epicgames.com/community/learning/tutorials/Dl20/unreal-engine-panel-cloth-transfer-skin-weights-node) | `Proprietary Ref` | Transfers body skin weights to tight garments via closest-point, masks loose bridge zones, and clamps poke-through via `MaxDistance`. | Exact pattern behind our G2 cleavage/glute tension bridge + 53-bone arm-excluded torso collider! |

### 4.5 Six Real-World 3D Practitioner Traps (And How Our Architecture Avoids Them)

1. **Dense glTF Morph Buffer Bloat (14+ MB Files):** Shipping full dense morph arrays for every vertex explodes `.glb` size. *Fix:* Use sparse morph target accessors (only non-zero `(dx, dy, dz)` deltas).
2. **Clinical BMI + Regional Sliders Ballooning Volume:** Multiplying or naively summing overlapping body and regional morphs doubles hip/waist/bust volume. *Fix:* Two-tier orthogonal math (Layer 0 clinical baseline + Layer 1 isolated local deltas).
3. **Frozen Bone Pivots Breaking Tall (`6'1"`) Knees:** Morphing vertex positions without updating `inverseBindMatrices` leaves hip/knee/shoulder pivots at default height, causing bent joints to pinch or float. *Fix:* Recompute joint pivots from the morphed `JointCubes` after every Layer 0 height/proportion change.
4. **Crinkly Shading From Stale Base-Mesh Normals:** Shifting vertices steeply without recomputing vertex normals leaves lighting flat or crinkled. *Fix:* Recalculate smooth normals post-morph (and store normal deltas only where sharp silhouette bends need them).
5. **UV-Seam Tearing & Vacuum-Tucking in Browser Cloth:** Low-res cloth simulations tear at UV seams or shrink-wrap into torso concavities. *Fix:* Weld seam edges in physics topology, pair `G2` stretch knit with skin-weight transfer and `G3` structured garments with capsule/distance constraints in `THREE-XPBD`.
6. **Non-Commercial SMPL-X / Copyleft License Poisoning:** Mixing non-commercial research weights (SMPL-X, SKEL) or GPL-3.0 code (CharMorph) contaminates commercial releases. *Fix:* Stay strictly on CC0 MPFB2 + Apache-2.0 (Anny / MHR / SOMA-X) + MIT (VRM 1.0 / `THREE-XPBD` / GarmentCode).

---

## Part 5: Decision Cards (`DEC-01`–`DEC-08`) & Quick-Reply Ballot

### DEC-01: Base Mesh Topology & Helper Geometry (13,524 Verts vs. Oral/Eyelash Sub-Meshes)
- **Why we need your call:** Raw MPFB2 `base.obj` has 19,158 vertices, including 1,000 invisible rigging cubes and 3,400 proxy cloth cages. Right now we stripped it to a clean 13,524-vertex body+eyes mesh (`13,380` skin + `144` eyes). If we later add mouth-open talking (`ARKit-52`), we can either keep teeth/tongue out for now or bundle the 362 teeth+tongue vertices as an optional head sub-mesh.
  - **Option A (Recommended)** — Lock the clean 13,524-vertex seamless skin + eyes `hm08` mesh for body/clothing work now, and attach teeth/tongue/lashes later via the Q1.4 modular neck/head socket.
  - **Option B** — Include the 362 upper/lower teeth + tongue vertices inside the baseline `.glb` right now (13,886 vertices total) so jaw-open poses show interior mouth geometry immediately.
  - **Option C** — Ship both `mpfb2_hm08` (13,524v, CC0) and `naver_anny_soma` (13,718v, Apache-2.0) in parallel with identical 34-region morph sliders.

### DEC-02: 34-Region Scope & Baking Order (All 34 Now vs. Two-Stage 17 + 17)
- **Why we need your call:** None of your Wave-2 modules were shrunk—we expanded the 15 modules into 34 granular regions! 17 of those 34 regions already have real MPFB2 `.target.gz` vertex deltas ready today (including all 4 new breakouts: M12 Rib Cage, M14 Abdomen, M17 Pelvic Mound, M25 Upper Thigh Root). The other 17 are fine micro-sculpts (like Mohrenheim's fossa, Hoffa knee dimples, and transverse nail curvature) that we build via custom mathematical Gaussian/anatomical vertex deltas.
  - **Option A (Recommended)** — Build the 17 custom analytical vertex deltas right away and bake ALL 34 regions (`M01`–`M34`) into a single unified v1 `.glb` using sparse glTF accessors (keeps file size under ~2.5 MB!).
  - **Option B** — Two-stage release: bake the 17 MPFB2-ready macro/breakout regions into `v1.0.glb` first so you can test sliders immediately, then add the 17 micro-definition targets in `v1.1.glb`.
  - **Option C** — Merge or drop specific micro-regions from your review of Pages 12–45 before we build the custom vertex deltas.

### DEC-03: Game-Export Bone Kit Choice (Strict 53-Bone vs. 55-Bone +Breast vs. VRM SpringBone)
- **Why we need your call:** You already locked `Q1.2 = C` (author on 163 bones, export to 53 game bones). However, inspecting MPFB2's official rig folder revealed `rig.game_engine_with_breast.json` (**55 bones** = exact 53 UE5/Unity bones + `breast_l` and `breast_r`), and VRM 1.0 (`@pixiv/three-vrm`) supports `VRMC_springBone` secondary jiggle + `VRMC_node_constraint` forearm twist roll inside standard glTF 2.0.
  - **Option A (Recommended)** — Export BOTH `53-bone` (strict UE5/Unity/Godot standard) and `55-bone` (`53 + breast_l/r` with optional VRM SpringBone physics & forearm twist roll constraint).
  - **Option B** — Strict `53-bone` only on game export (collapse `breast.L/R` 100% into `spine_03` chest bone; zero soft-tissue bone physics in exported `.glb`).
  - **Option C** — Keep `163-bone` as the primary web `.glb` and only generate `53-bone` when clicking 'Export for Unity/Unreal'.

### DEC-04: M17* Pelvic Mound (Mons / Pubis) Breakout — Default Numeric Profile & Slider Policy
- **Why we need your call:** Breaking `M17` out of Region A gives clean control over the 38° inguinal V-crease and lower front pelvis so bodysuits (`G2`) and low-rise waistbands (`G3`) drape naturally without mesh creases. We never guess personal aesthetic defaults without your sign-off.
  - **Option A (Recommended)** — Subtle anatomical neutral default (smooth 8–10 mm soft anterior contour + 38° inguinal V-line + midline C1 smooth guard) PLUS an optional `[0.0 – 1.0]` per-character slider.
  - **Option B** — Locked clinical neutral default across all characters (no exposed UI slider; purely serves clean inguinal anatomy and smooth G2 bodysuit drape).
  - **Option C** — Per-sister preset values stored in the 4-track Coven JSON alongside Region A/B/C.

### DEC-05: Olivia (`5'10"`) Canonical Region A/B Default After Clothed G2/G3 Fit Test
- **Why we need your call:** Olivia's Draft 3 pack locked her `5'10"` height and `I-20` (`64 mm / 690 cc`) bust, while flagging Region A/B to verify in the G2/G3 clothing test: `A1-A2 / B1-B2` gives an athletic speed-skater waist (`0.59 WHR`) with full 15% G3 corset cinch headroom, whereas `A4 / B4` gives a hyper hourglass waist online naked where G3 corsets must cap at `<=10%` compression to respect the `M12*` rib-cage guard.
  - **Option A (Recommended)** — Dual Context Lock (matches Draft 3 Variant 1 vs. Variant 2): `A1-A2 / B1-B2` when Clothed/Athletic (`G2/G3`), and `B4` when in Hyper Sculpted / Unclothed studio mode.
  - **Option B** — Lock `A1-A2 / B1-B2` universally as Olivia's single baseline across all modes (leaving `A4 / B4` as Bunny's `6'1"` signature).
  - **Option C** — Lock `A4 / B4` universally for Olivia and let the G3 corset auto-cap waist compression at 10% via the Rib SDF Guard.

### DEC-06: Dynamic Bone Pivot Re-Centering When Stature / Proportions Morph (`5'10"` <-> `6'1"`)
- **Why we need your call:** As shown on Bone Plate 8, standard `.glb` files freeze bone pivots (`inverseBindMatrices`) at one height. If a slider elongates legs from `5'10"` to `6'1"` without moving the knee and ankle bone pivots, bending the knee shears the mesh by ~4 cm!
  - **Option A (Recommended)** — Embed the lightweight 12 KB `hm08_joint_anchors.json` (`CUBE`/`MEAN` vertex IDs) so Three.js automatically re-centers all 163/53 bone pivots in microseconds whenever height or limb sliders move, AND bakes updated `inverseBindMatrices` on `.glb` download.
  - **Option B** — Drive height/limb length purely by scaling bones (Meta ATLAS / MHR style) while restricting vertex morph targets strictly to soft tissue (fat, muscle, curves).

### DEC-07: Browser Garment Fit Engine (`G2` Knit & `G3` Corset) — Fast Analytical Shell vs. Live XPBD Physics
- **Why we need your call:** CPU JavaScript XPBD (`THREE-XPBD`) runs at 60 FPS up to ~1,500 cloth vertices, whereas dense 10k-vertex cloth needs either fast analytical SDF/bridging shells (instant on mobile phones) or WebGPU compute shaders.
  - **Option A (Recommended)** — Hybrid Dual-Gear: Instant 60 FPS analytical convex-bridge + Rib-SDF shell while dragging sliders on mobile/desktop, plus a 'Simulate Drape (XPBD)' button using welded low-poly proxy cloth cages.
  - **Option B** — Upgrade garment simulation directly to Three.js WebGPU / TSL compute-shader cloth (ultra-detailed real-time wrinkles on modern Chrome/Edge/Apple Silicon, with analytical fallback on older WebGL2 phones).

### DEC-08: Normal & Tangent Quality vs. `.GLB` File Size Budget
- **Why we need your call:** Storing `POSITION`-only sparse morph targets for 34 regions keeps the `.glb` super compact (~1.8–2.5 MB), whereas baking per-target `NORMAL` deltas fixes subtle grazing-light shading on extreme bust/glute sculpts at the cost of +1.5 MB (or we can recompute smooth normals once on slider release in JS).
  - **Option A (Recommended)** — Sparse `POSITION`-only morph targets in the `.glb` (fastest download, ~2 MB) + fast JavaScript smooth-normal recompute (`computeVertexNormals()`) on slider release (debounced 80 ms).
  - **Option B** — Bake sparse `POSITION` + `NORMAL` deltas into the `.glb` for the 10 high-curvature Override regions (`M09`, `M10`, `M14`, `M15`, `M18`, `M19`, etc.) using `EXT_meshopt_compression` (~3.5 MB).

### One-Page Quick-Reply Ballot

Reply with one line per decision (e.g., `DEC-01: A, DEC-02: B, ...`) plus any tweaks to `M01`–`M34`:

| Decision | Choice | Notes / Tweaks |
| :--- | :---: | :--- |
| **DEC-01** — Base Mesh Topology & Helper Geometry (13,524 Verts vs. Oral/Eyelash Sub-Meshes) | `[ ]` | |
| **DEC-02** — 34-Region Scope & Baking Order (All 34 Now vs. Two-Stage 17 + 17) | `[ ]` | |
| **DEC-03** — Game-Export Bone Kit Choice (Strict 53-Bone vs. 55-Bone +Breast vs. VRM SpringBone) | `[ ]` | |
| **DEC-04** — M17* Pelvic Mound (Mons / Pubis) Breakout — Default Numeric Profile & Slider Policy | `[ ]` | |
| **DEC-05** — Olivia (`5'10"`) Canonical Region A/B Default After Clothed G2/G3 Fit Test | `[ ]` | |
| **DEC-06** — Dynamic Bone Pivot Re-Centering When Stature / Proportions Morph (`5'10"` <-> `6'1"`) | `[ ]` | |
| **DEC-07** — Browser Garment Fit Engine (`G2` Knit & `G3` Corset) — Fast Analytical Shell vs. Live XPBD Physics | `[ ]` | |
| **DEC-08** — Normal & Tangent Quality vs. `.GLB` File Size Budget | `[ ]` | |

### Immediate 4-Step Wave-5 Build Sequence (After Sign-Off)

1. **Lock `DEC-01..DEC-08` & Bone Kit:** Freeze final bone tier (`53` vs `55` vs `163` master) and garment mode (`G2`/`G3`).
2. **Build 17 Custom Analytical Vertex Deltas:** Complete the remaining 17 regions (`M01`–`M34` at 34/34 coverage) using sparse orthogonal `(dx, dy, dz)` deltas.
3. **Bake Baseline `.glb`s & Recompute Joint Pivots:** Emit morphed `.glb` assets with refreshed `inverseBindMatrices` and normals.
4. **Deploy to `hyper-barbies.pages.dev`:** Wire the real Anny/MPFB2 `.glb` baselines into the 4 custom 3D full-body apps (replacing primitive tubes/spheres) and verify live in browser.

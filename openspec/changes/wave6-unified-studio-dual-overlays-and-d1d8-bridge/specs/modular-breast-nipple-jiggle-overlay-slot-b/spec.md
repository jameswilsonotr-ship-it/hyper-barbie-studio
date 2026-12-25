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

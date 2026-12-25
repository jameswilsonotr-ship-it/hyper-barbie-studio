## Purpose
Deliver Overlay Slot A (`hm08_intimate_overlay_def_m35.glb` + 13 AWG piercings + 5 UV tattoo zones) as a universal runtime plug-in attachable to any unlocked character with zero seam gap across arbitrary body morphs.

### Requirement: Barycentric Base-Tracking Pelvic Overlay Attachment
The modular overlay engine MUST bind all 2,237 vertices of `hm08_intimate_overlay_def_m35.glb` (`D1-D6`, `E1-E6`, `F1-F6`, `M35_1-M35_6`) to their parent `mpfb2_hm08` pelvis triangles via precomputed barycentric coordinates so perimeter seam error remains `0.00 mm` under any `HB_M01..HB_M37` combination.

#### Scenario: Attaching Overlay Slot A to any unlocked sister
- **GIVEN** any unlocked character (`01 Bunny`, `14C Gellica`, or Character `#50`) with non-zero pelvis/hip/glute morphs
- **WHEN** the user enables Overlay Slot A and blends `D1..D6`, `E1..E6`, `F1..F6`, or `M35_1..M35_6`
- **THEN** the overlay deforms with the morphed pelvis without gaps or z-fighting and respects character-specific defaults (Orange Bride Top 1/Top 2 on `01 Bunny`, `DEC-05`/`Q11` dual-context on `02 Olivia`, auto-hide under `G2/G3` garments).

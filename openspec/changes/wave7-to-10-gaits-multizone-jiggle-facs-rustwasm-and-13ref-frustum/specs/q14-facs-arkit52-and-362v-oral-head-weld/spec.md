# Spec: Q1.4 Neck-Socket Facial Welding, FACS/ARKit-52 Blendshapes & 362v Oral Sub-Mesh (Bay 8)

## Purpose

Specifies the modular `Q1.4` `neck_01` head/face welding contract that replaces the neutral studio ovoid head with per-sister FACS/ARKit-52 expressive facial geometry, `362`-vertex teeth/tongue anatomy, `120` eyelashes, and Clean `MK0` `A2/A3` yaw locks while keeping headless `D7` and `53/55`-bone game exports 100% compatible.

### Requirement: Zero-Seam Q1.4 Neck Boundary Loop Welding

The head-welding subsystem SHALL attach modular per-sister `Q1.4` head cartridges at the `neck_01` perimeter vertex ring with `0.000 mm` positional seam error and Hermite-blended boundary normals across all 36 body morphs and heights.

#### Scenario: Toggle between headless D7, studio ovoid, and welded Q1.4 FACS head

- **GIVEN** any unlocked character profile is loaded in `/studio/`
- **WHEN** the user switches Head Mode between `OVOID_GRAY`, `HEADLESS_D7`, and `WELDED_Q14_FACS`
- **THEN** the `neck_01` boundary vertices MUST remain `0.000 mm` coincident with the torso mesh in `WELDED_Q14_FACS`, hide cleanly above `neck_01` in `HEADLESS_D7`, and block mutations when `14A Angela` (`FROZEN`) is selected.

### Requirement: Dual ARKit-52 and Ekman FACS AU1-AU64 Expression & 362v Oral Rig

Each `Q1.4` head cartridge SHALL expose sparse `ARKit-52` and `FACS AU1–AU64` morph targets alongside the `362`-vertex oral sub-mesh (`136` upper/lower teeth + `226` tongue) and `120` eyelash vertices, collapsing internal facial bones into `head` on `53/55`-bone game `.glb` export.

#### Scenario: Viseme and FACS action units deform face and oral cavity cleanly

- **GIVEN** `WELDED_Q14_FACS` mode is active with the `362`-vertex oral sub-mesh attached
- **WHEN** `jawOpen` (`AU26`) and `smile` (`AU12`) weights are applied and exported to `VRM_55BONE`
- **THEN** the jaw, lips, tongue, and cheeks MUST deform without teeth-through-cheek penetration and the exported `.glb` MUST preserve exact `55`-bone game-engine hierarchy with sparse facial morph targets.

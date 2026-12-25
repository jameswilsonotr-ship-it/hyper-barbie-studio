# Spec: Locomotion Gaits, 5-Zone Adipose Soft-Tissue Physics & Zero-Server MP4 Recorder (Bay 7)

## Purpose

Defines the zero-foot-slide procedural and `.vrma` locomotion system, the 5-zone acceleration-driven adipose soft-tissue solver (CPU 60 FPS + optional WebGPU tetrahedral volume preservation), and deterministic frame-stepped WebCodecs MP4 recording for Hyper Barbies Studio.

### Requirement: Hybrid Zero-Foot-Slide Procedural and VRMA Locomotion

The studio runtime SHALL drive the `55`-bone humanoid rig through continuous procedural gaits (`Idle`, `Walk`, `Run`, `Toe-Touch Hinge`, `Hip-Sway`, `Turn`, `Crouch`) and commercial-safe `.vrma` clips (`CC0` / `CC BY 4.0`) dynamically scaled to each character's stature (`1580 mm` to `1880 mm`) without foot sliding.

#### Scenario: Running gait drives stature-scaled joint kinematics

- **GIVEN** an unlocked profile such as `01 Bunny` (`1854.2 mm`) or `14C Gellica` (`1625.6 mm`) is active in `/studio/`
- **WHEN** the user activates `Run` or loads a `.vrma` locomotion clip
- **THEN** the locomotion solver MUST update pelvis, spine, hip, knee, ankle, shoulder, and elbow transforms per frame scaled by `stature_m / 1.7526` while keeping stance-phase foot contact locked to `y = 0.000 m`.

### Requirement: Five-Zone Acceleration-Driven Adipose Soft-Tissue Dynamics

The physics controller SHALL compute world-space joint acceleration across five anatomically weighted adipose zones (`Breasts L/R`, `Glutes L/R`, `Inner/Posterior Thighs L/R`, `Lower Belly`, and `Triceps/Calves`), honoring `CLOTHING_GATED`, `INSPECT_ONLY`, and `ALWAYS_ON` damping policies.

#### Scenario: Multi-zone jiggle responds to gait and freezes for D1-D8 inspection

- **GIVEN** `5-Zone Jiggle` is enabled during `Run (2.5 Hz)` or `Toe-Touch Hinge`
- **WHEN** joint acceleration impulses occur and the user subsequently triggers a `0.1 mm` measurement or `Slot D0 -> D1..D8` plate export
- **THEN** all five adipose zones MUST exhibit damped counter-phase excursion during motion and MUST snap deterministically to `0.000 mm` static rest equilibrium before any `D4/D6A/D7` plate or millimeter tape value is sampled.

### Requirement: Deterministic Zero-Server WebCodecs MP4 Movie Capture

The studio SHALL record deterministic 60 FPS H.264/AV1 `.mp4` turntable and gait movies in-browser via stepped virtual-clock capture (`ccapture.js v2.0.0` + `mediabunny` with `hookDate: false`) without dropping frames or writing video blobs to Cloudflare R2.

#### Scenario: Frame-stepped 60 FPS MP4 export completes cleanly

- **GIVEN** a character gait and camera keyframe path are active
- **WHEN** the user exports a `5.0 s` `60 FPS` movie clip
- **THEN** the recorder MUST step simulation time at exact `1/60 s` increments, mux all `300` frames client-side into a standard `.mp4` download, and write `0` bytes to `fleet-cryo-r2-202612`.

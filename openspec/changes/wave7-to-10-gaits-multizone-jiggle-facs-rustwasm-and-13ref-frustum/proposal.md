# Proposal: Extended Multi-Bay Roadmap (Waves 7–10) — Production Locomotion & Multi-Zone Soft-Tissue, Q1.4 FACS/ARKit-52 Facial Weld, Permissive Rust/WASM 3D Kernels, and 13-Reference Frustum × Python/USD D8 Bridge

## Why

Wave 6.5 (`Edition 10`, shipped live on `https://hyper-barbies.pages.dev/`) closes the immediate baseline gap across all **31 human profiles** (`22` Coven human characters including `21 Cheng Shi` and unlocked `14C Gellica` + `9` verified Dec 24 Agentify Run 15 `GP24` cohort profiles; keeping `14A Angela` strictly `FROZEN` and non-human `17 Rook` excluded), stands up a zero-redeploy **Cloudflare KV Live Preset Vault (`hb-preset-vault`)** + Original Bay 46 Breast CAD v3 (`bay46.morphometry.cad.v3`) JSON/Email/Reset workflow, wires first-pass procedural locomotion gaits (`Walk 1.2 Hz`, `Run 2.5 Hz`, `Toe-Touch Hinge`, `Hip-Sway`) driving 5-zone adipose jiggle, and exports Batch 1 (`Core 5 + 14C Gellica`) `Slot D0 -> D1..D8` studio packs.

To transform Hyper Barbies from an interactive 3D anthropometric mesh studio into a complete character-to-cinema production pipeline without bloating or breaking the unified `N=50+` UI, we need a clean, bay-by-bay OpenSpec roadmap (`Wave 7 -> Wave 10`) grounded in 2025–2026 open-source prior art and our past 4 days of fleet frustum, FACS, and OpenUSD shader engineering.

## What Changes

- **Bay / Wave 7 (`locomotion-multizone-softtissue-and-mp4-recorder`)**: Upgrades first-pass harmonic gaits to zero-foot-slide procedural locomotion (`PabloMesquida/three-procedural-locomotion v0.12.0`, MIT) + commercial-safe `.vrma` motion clips (`@pixiv/three-vrm-animation v3.6.1` + `100STYLE` CC BY 4.0 BVH), scales 5-zone adipose dynamics (`Breasts`, `Glutes`, `Inner/Posterior Thighs`, `Lower Belly`, `Triceps/Calves`) to optional WebGPU tetrahedral volume-preserving cages (`holtsetio/softbodies`, MIT), and adds deterministic client-side 60 FPS MP4 movie recording (`spite/ccapture.js v2.0.0` + `Vanilagy/mediabunny` MPL-2.0 + `@theatre/core` Apache-2.0).
- **Bay / Wave 8 (`q14-facs-arkit52-and-362v-oral-head-weld`)**: Replaces the neutral `#808080` ovoid studio head cap via the `DEC-01` `Q1.4` `neck_01` socket, welding per-sister facial topology, the `362`-vertex oral sub-mesh (`136` teeth + `226` tongue) + `120` eyelashes, dual `ARKit-52` + Ekman `FACS AU1–AU64` blendshape drivers, and Clean `MK0` `A2/A3` single-yaw face locks (`000/045/090/180°`).
- **Bay / Wave 9 (`permissive-rust-wasm-3d-kernels-and-sculta-firewall`)**: Pins and self-hosts the permissive `~1.5 MB` Rust/WASM 3D kernels (`wrong-nebula/bonedry` `693 KB` gz WASM MIT/Apache-2.0 for stride-wheel walks & `UsdSkel` `.usda` export; `wrong-nebula/hullyeah` `567 KB` gz WASM MIT/Apache-2.0 for pure-quad retopo & `2.07x` `KHR_mesh_quantization` `.glb` compression; `elalish/manifold v4.0.0` Apache-2.0 WASM booleans) while isolating copyleft `wrong-nebula/sculta v0.4.7` (`1.7 MB` Rust AI-agent `Sculta-Pipe` SDF modeler, **GPL-3.0-or-later**) behind an external `.sculta`/`.usda` adapter & CLI/Colab sidecar firewall.
- **Bay / Wave 10 (`python-usd-fabric-lighting-and-13ref-frustum-d8-bridge`)**: Connects `Slot D0` 3D exports directly into Python/OpenUSD fabric, BRDF lighting, shadow, and focal-length (`24/50/85/135mm`) camera shaders (`Sceneify v1.1 S0–S4`, `G0–G6`, `RQ_VIS_05` `40/120/280/620 GSM` XPBD cloth, `RQ_VIS_06` `cos(theta)` rigid logo lock) and the **13-Reference Camera-Frustum × Garment-Occlusion LOD Culler (`frustum_lod_culler.py` + `F-07 priority_ref_board_packer.py` `>= 1.85` hero area ratio)** for zero-drift `D8` photoreal hydration.

## Capabilities

- `locomotion-multizone-softtissue-and-mp4-recorder`: Zero-foot-slide procedural & `.vrma` locomotion gaits, 5-zone adipose soft-tissue physics (CPU spring + WebGPU tetrahedral mode), and zero-server 60 FPS WebCodecs MP4 capture.
- `q14-facs-arkit52-and-362v-oral-head-weld`: Modular `Q1.4` `neck_01` head/face boundary weld, `362`-vertex teeth/tongue + `120` lash sub-mesh, and dual `ARKit-52` + `FACS AU1–AU64` facial rig preserving `53/55`-bone game export compatibility.
- `permissive-rust-wasm-3d-kernels-and-sculta-firewall`: Self-hosted permissive Rust/WASM 3D crates (`bonedry-3d`, `hullyeah-3d`, `manifold-3d`) on Cloudflare Pages + GPL-3.0 firewall adapter for `wrong-nebula/sculta` `Sculta-Pipe` DSL and `gumyr/build123d` Python CAD.
- `python-usd-fabric-lighting-and-13ref-frustum-d8-bridge`: OpenUSD/Python `RQ_VIS_05/06` fabric/lighting/camera visualization + automated `13`-reference `frustum_lod_culler.py` & `F-07` `2048x1536` `#808080` Hero-2x reference board generation under strict `DEC-06` isolation.

## Impact

- Zero disruption to the live Edition 10 `/studio/` 5-tab layout (`Wave 7–10` capabilities slot cleanly into Tab 4 `Pose/Motion/Cam` and Tab 5 `D1-D8/USD/13-Ref`).
- Preserves 100% `14A Angela FROZEN` immutability, 100% `8`-fork upstream GitHub cleanliness, `SPK-01` secret hygiene, and `DEC-06` database non-merge isolation (`v27_15` vs `v27_14` vs Bay 23).

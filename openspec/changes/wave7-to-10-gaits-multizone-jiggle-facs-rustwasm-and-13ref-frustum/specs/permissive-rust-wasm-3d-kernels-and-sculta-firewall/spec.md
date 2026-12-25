# Spec: Self-Hosted Permissive Rust/WASM 3D Kernels & Sculta GPL-3.0 Sidecar Firewall (Bay 9)

## Purpose

Governs SHA-pinned self-hosting of permissive (`MIT OR Apache-2.0`) Rust/WASM 3D crates (`wrong-nebula/bonedry`, `wrong-nebula/hullyeah`, `elalish/manifold`) on Cloudflare Pages alongside a strict copyleft-isolated export adapter for `wrong-nebula/sculta` (`GPL-3.0-or-later`) and `gumyr/build123d` (`Apache-2.0`).

### Requirement: Self-Hosted Permissive Rust/WASM Kernels on Cloudflare Pages

Hyper Barbies Studio SHALL pin by full 40-character Git SHA and self-host only permissive (`MIT`, `Apache-2.0`, `MPL-2.0`, `CC0`) WASM 3D modules (`bonedry-3d`, `hullyeah-3d`, `manifold-3d`) inside `/wasm/` for client-side `UsdSkel` `.usda` export, pure-quad retopology, and `KHR_mesh_quantization` `.glb` compression.

#### Scenario: In-browser hullyeah quantization and bonedry USDA export run offline-capable

- **GIVEN** a morphed character mesh and dual overlays in `/studio/`
- **WHEN** the user invokes `Quantized GLB (hullyeah)` or `UsdSkel .USDA (bonedry)` export
- **THEN** the self-hosted `/wasm/` module MUST compress or serialize the character client-side with `>= 1.8x` `.glb` byte reduction and valid `UsdSkel` joint/morph prims without external CDN calls.

### Requirement: Strict GPL-3.0 Copyleft Sidecar Firewall for Sculta DSL

The studio codebase MUST NOT link, bundle, or import `GPL-3.0` or `AGPL-3.0` binaries (`wrong-nebula/sculta`, `mcp-for-blender v2.4+`, `chili3d`) into its client JavaScript; interaction with `sculta` SHALL occur exclusively through plain-text `Sculta-Pipe` DSL / `.usda` / `.glb` file export and isolated CLI/Colab execution.

#### Scenario: Adapter exports clean Sculta-Pipe script without GPL bundle linkage

- **GIVEN** the Universal Transfer Bar is set to `SCULTA_PIPE_DSL`
- **WHEN** the user exports a character + accessory scene for AI-agent Boolean/SDF refinement
- **THEN** the adapter MUST emit a standalone plain-text `.sculta` / `.usda` payload while automated license auditing confirms `0` `GPL-3.0` or `AGPL-3.0` modules exist inside `site/`.

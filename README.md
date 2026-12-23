# Hyper Barbie Studio

Decoupled 3D parametric morphometry studio evolving from the **Bay 46 v3** procedural Three.js CAD tool (`https://bay46-cad.pages.dev/`) into a modular architecture supporting multiple Hyper Barbie variants, WebGPU/TSL rendering, and deterministic HyperFrames video export.

## Baseline Provenance (`baseline/`)

The `baseline/` directory preserves the exact working Bay 46 v3 files before modular extraction:

- `baseline/bay46-cad-v3.js` — Exact 1,946-line (~89 KB) procedural Three.js script running on `bay46-cad.pages.dev` (`evalTorsoBase`, `evalBreastSide`, `getSideParams`, `state` + `rigBlend`, clinical overlays, DOM controls, JSON import/export, and three-view SVG).
- `baseline/bay46_v3_threejs_cad_studio.html` — Complete standalone HTML studio shell (Three.js + Tailwind) from Drive baseline.

## Planned Architecture (Decouple by Concern First)

Rather than cutting UI/branding/view branches while math and DOM are coupled, extraction follows concern boundaries:

1. `packages/morphometry-core/` — Pure parametric geometry engine (`evalTorsoBase`, `evalBreastSide`, `getSideParams`, `state`, `rigBlend`, clinical telemetry math) with zero DOM dependency.
2. `packages/viewport-engine/` — Three.js / WebGPU viewport, matte-clay shaders, camera rigs, and clinical overlay renderers consuming `morphometry-core`.
3. `packages/studio-ui/` — Parameter sliders, terminology toggle, presets, JSON import/export, and themeable CSS tokens (branding/style isolated here).
4. `packages/hyperframes-adapter/` — Deterministic frame-stepping bridge for rendering turntable and morph-sweep videos via HyperFrames.

## Pinned Prior-Art Forks

All five reference codebases are forked under `jameswilsonotr-ship-it`:

- [humanoit](https://github.com/jameswilsonotr-ship-it/humanoit) (upstream: `azakhary/humanoit`, MIT) — Browser Three.js character editor, garment patterns, cloth sim, GLB/OBJ export, MCP server.
- [CharacterCreator](https://github.com/jameswilsonotr-ship-it/CharacterCreator) (upstream: `kblood/CharacterCreator`, GPL-3.0 code / CC0 outputs) — Headless Blender + MPFB2 quantized morph targets (`base_body.glb`), `joints.json` sidecar, damped-spring physics, XPBD cloth Web Worker.
- [hyperframes](https://github.com/jameswilsonotr-ship-it/hyperframes) (upstream: `heygen-com/hyperframes`, Apache-2.0) — Deterministic HTML/CSS/JS + Three.js to MP4 rendering engine.
- [open-anatomy-3d](https://github.com/jameswilsonotr-ship-it/open-anatomy-3d) (upstream: `MervinR07/open-anatomy-3d`, MIT code / CC-BY 4.0 models) — React/R3F viewer, meshopt-compressed glTF, `--oa3d-*` CSS theming pattern.
- [makehuman-js](https://github.com/jameswilsonotr-ship-it/makehuman-js) (upstream: `makehuman-js/makehuman-js`, AGPLv3) — Legacy MakeHuman browser port archived for reference.

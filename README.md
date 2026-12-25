# Hyper Barbie Studio — Edition 11 (Wave 8 Complete: IBL+SSS, Three.js r188 ESM Lab, WebCodecs+Mediabunny 360° MP4 & Multi-Lane Anny/Cycles/TRELLIS.2)

Live Production Hub: **https://hyper-barbies.pages.dev/**  
Unified Studio (WebGL2 + RoomEnvironment IBL + Dermal SSS + Clay Guard): **https://hyper-barbies.pages.dev/studio/index.html?char=01-bunny**  
Native Three.js `r188` ES Module Lab: **https://hyper-barbies.pages.dev/studio/r188.html**  
Anny Side-by-Side Morph Lab (`+0.20m` widened clearance): **https://hyper-barbies.pages.dev/anny/app.html**  
Preset Vault Worker: **https://hb-preset-vault.james-wilson-otr.workers.dev/api/presets**

## Wave 8 Highlights (`PRJ-HB-W8-A` .. `PRJ-HB-W8-E`)

- **W8-A (Lighting, Yardstick & Anny Spacing Polish):** Tuned studio lights (`key 0.95`, `fill 0.46`, `hemi 0.58`, exposure `0.92`), repositioned yardstick wall below top HUD, and widened `/anny/app.html` clearance (`-0.58/+0.58`).
- **W8-B (Procedural IBL, Dermal SSS & `r188` ESM Lab):** Procedural 6-face `RoomEnvironment` IBL + clamped dermal SSS (`hb_wave8_graphics_and_video.js`) with strict `#808080` Clay isolation guard (`uSSSEnabled = 0`, `envMapIntensity = 0`), plus standalone `three@0.188.0` ESM lab (`/studio/r188.html`).
- **W8-C (Smuggler's Cove Pinning):** 6 Wave 8 packages pinned into 11 `<= 6.8 MB` SHA-256 Merkle-verified `.zip` shards (`naver/anny` v0.6.2, `ahujasid/mcp-for-blender` v2.7.0, `microsoft/TRELLIS.2`, `Flux159/mcp-game-asset-gen`, `nirholas/three.ws` sparse spec, `three@0.188.0 + mediabunny@1.66.8 + ccapture.js`).
- **W8-D (Off-Browser Python Bridges):** `tools/hb_blender_anny_cycles_bridge.py` (`naver/anny` `local_changes="all"`, `phenotypes="all"` + Cycles `RANDOM_WALK_SKIN` + `AgX`) and `tools/hb_trellis2_colab_a100_runner.py` (`o_voxel.postprocess.to_glb`, T4 blocker, A100/L4/RunPod).
- **W8-E (Browser Deterministic 360° MP4):** Self-hosted `Vanilagy/mediabunny` v1.66.8 + WebCodecs H.264 wired into `hb_universal_dock.js` (`🎬 Export 360° MP4`) with zero COOP/COEP headers.

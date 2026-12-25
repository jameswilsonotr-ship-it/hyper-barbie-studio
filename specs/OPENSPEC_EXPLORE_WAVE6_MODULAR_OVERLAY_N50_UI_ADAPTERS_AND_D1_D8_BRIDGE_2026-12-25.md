# OpenSpec Explore Session: Hyper Barbies Wave 6 Architecture
## Modular 24-Morph Snap-On System, Unified N=50+ Studio UI, Universal Cross-App Adapters, and 3D-to-D1..D8 Pipeline Evolution

- **Date:** 2026-12-25
- **Mode:** `openspec-explore` v2.0.0 (`Zero-Mutation Thinking Partner Mode` — live Edition 08 production on `https://hyper-barbies.pages.dev/` and GitHub `jameswilsonotr-ship-it/hyper-barbie-studio@23a4ba72` held untouched while we align on Wave 6 architecture)
- **Canonical Drive Bay:** `My Drive / Vesper / hyper Barbies / 04_openspec` (`1-N06QOnSafTmma3PoGfD6CWjHmZIwKU-`)
- **Lane Boundary:** Owned 3D meshes, morphs, dual-LOD rigging, garment physics, Coven 3D presets, cross-tool JSON adapters, and `interop-bridge-envelope/v1` export payloads (`DEC-06` non-merge law strictly preserved; Project Cavalry isolated on Seat S11).

## 1. Honest Diagnosis: Why Edition 08 Needs an Architectural Consolidation Before We Add More Features

Edition 08 proved every hard math piece works in headless Chromium WebGL:
1. Real `13,524`-vertex `mpfb2_hm08` topology with `36` native sparse body morphs (`M01-M34`, `M36`, `M37`), `53`-bone standard + `55`-bone VRM breast-spring rigs, and `0.1 mm` arm-free 3D cross-section tape measurements across all `21` human Coven profiles.
2. `14A Angela` locked `[FROZEN]` read-only alongside her `100%` unlocked clone `14C Gellica` (`IND-14C-GELLICA`).
3. `hm08_intimate_overlay_def_m35.glb` (`242,360` B, `2,237` vertices, `4,256` triangles) already compiled with all **24 sparse overlay morphs** (`D1..D6`, `E1..E6`, `F1..F6`, `M35_1..M35_6`) and skinned to the exact same `55`-bone hierarchy, paired with `hm08_piercing_tattoo_landmarks.json` (`13` AWG piercing sockets + `5` UV tattoo zones).
4. Full `134`-file repository backup pushed to `https://github.com/jameswilsonotr-ship-it/hyper-barbie-studio` (`23a4ba727cce500cf5bd9db8290a9194a9e8eb9a`) while keeping all `8` upstream 3D/pose forks untouched.

**However, Bunny's instinct pinpointed three structural bottlenecks in Edition 08:**
- **Bottleneck A — Subpage Sprawl Won't Scale to 50+ People:** Edition 08 has `12` standalone lab pages (`/mpfb2/`, `/anny/`, `/poseforge/`, `/openpose/`, `/three-vrm/`, `/three-xpbd/`, etc.) + `/wave-5/` + `/sisters/` + `21` static `/sisters/<slug>/index.html` files (`35+` HTML files). Scaling from `21` sisters to `50+` characters (e.g., Agentify Run 15 `AGENTIFY-*` cohorts, Grokbot 124-desk characters, Scout expansions, and custom clones like `14C Gellica`) would create dozens of duplicate HTML shells that have to be rewired every time a button changes.
- **Bottleneck B — The 24-Morph Overlay Must Be a Universal Modular Layer, Not Stuck on One Page:** If the `24` overlay morphs (`D1-D6`, `E1-E6`, `F1-F6`, `M35_1-M35_6`) + piercings/tattoos are wired as page-specific scripts on `14C Gellica`, we break modularity. Every unlocked sister (`01 Bunny`, `02 Olivia`, `03 Vesper`, `14C Gellica`, or Character `#47`) shares the identical `hm08` pelvis boundary loop and `55`-bone rig, so the overlay should snap onto **any** unlocked character on demand while respecting per-character policy locks (`14A Angela = FROZEN`).
- **Bottleneck C — Disconnected Tool Islands & Manual 2D `D1-D8` Re-Drawing:** Right now each hosted sub-lab uses its own ad-hoc state, and downstream `D1-D8` visual pipelines (`wardrobe-layering-system` + `rockstar-d1-d8-studio-pipeline`) still spend AI image retries trying to lock `0/45/90/180 deg` `#808080` gray clay proportions, `#2E2E2E` tailor seams, 5-layer jigsaw crops, and height lineups that our 3D engine already knows to `0.1 mm`.

## 2. Proposed Wave 6 Unified Architecture (Four Interlocking Pillars)

```text
+===================================================================================+
|               PILLAR 1: PURE-DATA N=50+ CHARACTER REGISTRY (0 REWIRING)           |
|  data/characters_registry.json  +  data/profiles/<id>.json  +  IndexedDB Clones   |
|  [Core 5] [Coven 21] [14C Gellica] [Agentify Run 15] [Custom Clones #22 -> #100+] |
+=========================================+=========================================+
                                          | hydrates ?char=<id>&ver=<v>&tab=<t>
                                          v
+===================================================================================+
|               PILLAR 2: SINGLE UNIFIED STUDIO SHELL (/studio/index.html)          |
|  (Legacy /wave-5/ and /sisters/<slug>/ auto-route here with zero broken links)    |
|                                                                                   |
|  +-----------------------+  +-------------------------+  +---------------------+  |
|  | LEFT: ROSTER & VERS   |  | CENTER: 3D VIEWPORT     |  | RIGHT: 5 SIMPLE TABS|  |
|  | - Search / Filter 50+ |  | - Base 13,524v 36-Morph |  | 1. Identity & Scale |  |
|  | - [FROZEN] / [OPEN]   |  | - [+] Modular 2,237v    |  | 2. Body (36 Cards)  |  |
|  | - [+ Clone Sister]    |  |   24-Morph Snap-On GLB  |  | 3. Snap-On (24+13)  |  |
|  | - Version Snapshots   |  | - Piercing/Tattoo Nodes |  | 4. Pose & Cloth     |  |
|  |   (v1.0, v1.1, pose)  |  | - Skin | #808080 Clay   |  | 5. Export & D1-D8   |  |
|  +-----------------------+  +-------------------------+  +---------------------+  |
+===================+===========================================+===================+
                    |                                           |
                    | Pillar 3: Universal Envelope v1           | Pillar 4: Slot D0 Truth
                    v                                           v
+---------------------------------------+   +---------------------------------------+
|  UNIVERSAL ADAPTER BAR (ALL LABS)     |   |  DETERMINISTIC 3D -> D1..D8 EXPORTER  |
|  [Copy JSON] [Paste JSON] [Save/Load] |   |  - 0/45/90/180 #808080 D4 Clay Sheets |
|  [Jump to Hosted App ->] [URL #Hash]  |   |  - Native Plain + #2E2E2E Tailor Pass |
|  Adapters (8 Upstream Forks Untouched)|   |  - 5-Layer Interlocking Jigsaw Crops  |
|  <-> MPFB2   <-> Anny   <-> PoseForge |   |  - Q15 Multi-Sister Height Lineup     |
|  <-> OpenPose -> VRM    <-> THREE-XPBD|   |  - 0.00%-Skin Hollow D6A & Headless D7|
|   -> Hyperframes / CCapture / Veo 3.1 |   |  - interop-bridge-envelope/v1 (DEC-06)|
+---------------------------------------+   +---------------------------------------+
```

### Pillar 1 & 2: Single Unified Studio Shell + `N = 21 -> 50 -> 100+` Data-Driven Scaling
Instead of maintaining 21+ static HTML subpages and 12 inconsistent tool sidebars:
1. **One Canonical App Shell (`/studio/index.html`)**:
   - Every character URL (`/studio/?char=14c-gellica`, and legacy `/sisters/14c-gellica/` via a 10-line static redirect/loader) renders inside **one consistent, uncluttered UI**.
   - **Zero-Rewire `N=50+` Scaling**: Characters live purely as JSON entries in `site/data/characters_registry.json` + per-character version history files (`site/data/profiles/<char_id>.json`). Onboarding 30 new Agentify or Grokbot sisters requires **zero HTML edits and zero JS edits**—just appending JSON records or clicking `[ + Clone / New Character ]` in the UI.
2. **Consistent 5-Tab Right Drawer (Preset Cards First, Fine Sliders On Expand)**:
   - Rather than overwhelming the screen with `36 + 24 = 60` raw sliders at once:
     - **Tab 1 (`Character & Scale`)**: Roster search (`21 -> 50+`), lock badge (`FROZEN` vs `UNLOCKED`), `[ Clone to New Sandbox ]` button, version history selector (`v1.0 Baseline`, `v1.1 Pose O`, `+ Save Snapshot`), height slider (`5'0"–6'4"` with `DEC-06=A` sole-grounded joint pivot scaling), skin hex swatch, and live `0.1 mm` tape-measure table (`Bust`, `Underbust`, `Waist`, `High Hip`, `Max Hip/Glute`, `Thigh`, `Inseam`, `WHR`).
     - **Tab 2 (`Body — 36 Morphs`)**: Clean regional accordions (`Chest Region C`, `Waist/Torso Region B`, `Pelvis/Glute Region A + M17`, `Arms/Legs/Posture`). Clicking a visual preset chip (`A1 Athletic Taut`, `A2 High Firm`, `B4 Narrow S-Curve`, `I20`, `I30`) sets the regional vector in 1 tap; expanding `Fine-Tune` reveals individual `[0.00–1.00]` sliders.
     - **Tab 3 (`Snap-On — 24 Morphs + Piercings & Tattoos`)**: Universal modular plug-in drawer available on **any unlocked sister** (details below).
     - **Tab 4 (`Pose & Cloth`)**: Canonical poses (`N` A-Pose, `X` Wide-X, `V` Contrapposto, `O` Orange-Girl Hip-Cocked, `U` Narrow Overhead-Y, `Arm-Clear Measure`), interactive bone gizmo, `53`-bone vs `55`-bone VRM rig switch, and `G2 Orange-Girl Cutout` / `G3 Bandeau+Boyshorts` with `DEC-07=A` Analytical Shell + XPBD Solve button.
     - **Tab 5 (`Adapters & D1-D8 Export`)**: Copy/Paste JSON, Save/Load, 1-Click Jump to any hosted lab, and 1-Click `D1-D8` `#808080` / `#2E2E2E` Plate Pack export.

### Pillar 2B: How the 24-Morph Modular Snap-On Overlay Works on Any Character
We already built `hm08_intimate_overlay_def_m35.glb` (`2,237`v, `24` morph targets) and `hm08_piercing_tattoo_landmarks.json`. To make it truly universal across all `21 -> 50+` characters:
1. **Runtime Plug-In Module (`hb_modular_overlay.js`)**:
   - Any character profile carries an `overlay_policy` block:
     - `14A Angela`: `{"allowed": false, "mode": "FROZEN_READONLY"}` — Snap-On toggle is locked off with a 1-click `[ Open Unlocked Clone: 14C Gellica ]` shortcut.
     - `01 Bunny`: `{"allowed": true, "default_clothed": "detached", "presets": {"orange_bride_top1": {"D1": 1.0, "E1": 1.0, "F1": 1.0, "M35_1": 1.0}, "orange_bride_top2": {"D3": 1.0, "E4": 1.0, "F5": 1.0, "M35_3": 1.0}}}`.
     - `02 Olivia`: `{"allowed": true, "dual_context": "DEC-05_Q11", "bridal_clothed": {"tattoo_preset": "ZERO_TATTOOS"}, "cavalry_or_unclothed": {"tattoo_preset": "OLIVIA_VINE_CAVALRY"}}`.
     - `14C Gellica` & All Unlocked Sisters (`#03..#50+`): `{"allowed": true, "default_state": "neutral_opt_in"}` — attachable in 1 click, full access to all `24` morphs (`D1-D6`, `E1-E6`, `F1-F6`, `M35_1-M35_6`), `13` 3D AWG piercing sockets (VCH, Christina, triangle, fourchette, labia ladder, navel, septum, snakebites, nipple shields/bars), and `5` UV tattoo decal zones.
2. **Barycentric Base-Tracking Seam Welder (`0.00 mm` Gap Across Arbitrary Body Morphs)**:
   - Because `M01–M37` deform the base `13,524`v pelvis/glute/thighs differently on a `6'1"` `0.53 WHR` Bunny vs. a `5'4"` sister, simply parenting the overlay to the skeleton isn't enough when body morphs are extreme.
   - Precomputing a compact `overlay_barycentric_map.json` (`2,237` entries mapping each overlay vertex to its closest base `hm08` triangle + barycentric weights `(u, v, w)`) lets `hb_modular_overlay.js` deform the overlay base surface in `< 0.4 ms` whenever `M01–M37` change, and **then** add the active `D1-D6 / E1-E6 / F1-F6 / M35_1-M35_6` millimeter deltas + `+0.15 mm` normal bias. Result: zero seam tearing and zero z-fighting on any of 50+ characters!
   - When `G2` or `G3` clothing is turned on, the overlay automatically detaches/hides beneath opaque fabric while `M17` (`DEC-04=A` `8-10 mm` subtle mons contour) drives the smooth analytical cloth tenting.

### Pillar 3: Non-Destructive Universal Import / Export / Copy-Paste / Jump Adapters
To let all hosted tools work together **without mutating a single line in your 8 upstream GitHub forks**:
1. **Canonical Envelope (`hb-universal-character-envelope/v1`)**:
   - Single self-describing JSON (~`4–12 KB`, human-readable and clipboard-friendly) containing:
     - `character`: `id`, `display_name`, `lineage` (`IND-*` / `AGENTIFY-*` / `CLONE`), `version_tag`, `frozen`, `height_m`, `skin_hex`.
     - `body_morphs_36`: sparse or full `M01..M34, M36, M37` `[0..1]` weights + computed `measurements_mm`.
     - `modular_overlay_24`: `attached` boolean, `D1..D6`, `E1..E6`, `F1..F6`, `M35_1..M35_6` weights, `piercings_active[]`, `tattoo_zones[]`.
     - `rig_and_pose`: `rig_variant` (`53bone` | `55bone_vrm`), `pose_preset_id` (`N|X|V|O|U|custom`), `bone_quaternions`, and `coco18_keypoints_2d_3d`.
     - `garment_state`: `active_garment` (`none|G2|G3|custom`), `physics_mode` (`analytical_shell|xpbd`), `shader_mode` (`hydrated_skin|clay_808080|tailor_2e2e2e`).
2. **One Shared Universal Transfer Bar (`site/assets/hb_universal_dock.js`) Injected into Every Hosted Page**:
   - Every hosted page (`/studio/`, `/poseforge/`, `/mpfb2/`, `/anny/`, `/openpose/`, `/three-vrm/`, `/three-xpbd/`, `/hyperframes/`, `/ccapture/`) gets the exact same top/bottom dock:
     - **`[ Copy JSON ]` & `[ Paste JSON ]`**: Instant clipboard round-trip (paste straight from chat, Keep, email, or another browser).
     - **`[ Download .hb.json / .glb ]` & `[ Load File ]`**: Drag-and-drop or file picker supporting `.hb.json`, `.openpose.json`, `.poseforge.json`, `.mpfb2.json`, and `.vrm.glb`.
     - **`[ Jump to Hosted App -> ]`**: Dropdown (`Open in PoseForge`, `Simulate Cloth in THREE-XPBD`, `Frame Video in Hyperframes`, `Inspect VRM SpringBones`). Saves state to `localStorage['hb:handoff:v1']` + `BroadcastChannel('hb_bus_v1')` and navigates to `/<target-app>/?handoff=v1` so the sister's live morphed body and pose appear immediately in the target app with **zero file download/re-upload required**!
     - **`[ Copy Permalink #Hash ]`**: Compact URL hash (`#hb1=...`) for bookmarking or sharing a pose/body tweak in one link.

| Adapter Module (`site/assets/adapters/`) | Target Hosted Tool / Ecosystem | Direction | What Crosses the Bridge |
| :--- | :--- | :--- | :--- |
| `adapter_mpfb2.js` | MPFB2 / MakeHuman (`mpfb2`) | `<->` Bi-dir | `36` `hm08` morph weights + height `<->` MPFB2 phenotype macro/target JSON |
| `adapter_anny.js` | Anny Parametric Mesh (`anny`) | `<->` Bi-dir | `0.1 mm` Bust/Waist/Hip/Height solver `<->` Anny phenotype parameters |
| `adapter_poseforge.js` | PoseForge (`CharacterCreator`) | `<->` Bi-dir | `53/55`-bone humanoid quaternions + `DEC-06` joint pivots `<->` PoseForge JSON |
| `adapter_openpose.js` | OpenPose / ControlNet | `<->` Bi-dir | `1024x1024` COCO-18 / BODY-25 PNG + 2D/3D JSON; analytic 3D-keypoint limb IK import |
| `adapter_vrm.js` | `three-vrm` / SillyTavern | `->` Export | Morphed `55`-bone `.vrm.glb` with `J_Sec_L/R_Bust1` spring-bone physics |
| `adapter_xpbd.js` | `THREE-XPBD` Cloth Solver | `<->` Bi-dir | Morphed body collider + `G2/G3` garment mesh `->` draped XPBD garment `.glb` back |
| `adapter_cinema.js` | `hyperframes` / `ccapture` / Veo | `->` Export | 4-view sheets, orbit WebM/PNG frames, + `infinite-lib-video-cinema` camera-move JSON |
| `adapter_d1d8_bridge.js` | `wardrobe-layering` & `rockstar-d1-d8` | `->` Export | `interop-bridge-envelope/v1` + `#808080` `D4/D6A/D7` plates (`DEC-06` compliant) |

### Pillar 4: How 3D Morphing Evolves Into and Powers the `D1-D8` System
Here is the big-picture evolutionary payoff Bunny spotted:
- In the 2D-only era, `D4` (`#808080` bare mannequin + `#2E2E2E` tailor tape + 5-layer jigsaw crops) and `D6A/D7` (`0.00%`-skin hollow garments and headless rigs) had to be coaxed out of 2D AI generators—causing Folder 03 jigsaw retry churn (`FAIL_v1/v2`), subtle yaw/height drift across `0/45/90/180 deg`, and OpenCV Telea tape-removal artifacts.
- **With Wave 6, Hyper Barbies 3D becomes `Slot D0` (Deterministic 3D Geometric Truth) feeding both `homegrown-character-assembler` and `rockstar-d1-d8-studio-pipeline` (while keeping both downstream pipelines 100% separate per `DEC-06` and Keep `Q17=A`):**
  1. **`D0 -> D4` (`#808080` Clay + `#2E2E2E` Tailor + 5-Layer Jigsaw at `$0.00` Spend)**:
     - Studio switches to true orthographic/calibrated-85mm camera rig and renders all `4` canonical angles (`000_FRONT`, `045_3Q`, `090_SIDE`, `180_BACK`) across any canonical pose (`N, X, V, O, U`).
     - Renders **both** `#808080` Plain Clay AND `#808080 + #2E2E2E` 3D UV Tailor-Tape passes directly from WebGL—zero OpenCV Telea inpainting needed, 100% pixel-identical silhouettes!
     - Auto-slices the **5 interlocking jigsaw regions** (`Head/Neck`, `Zone U Chest`, `Region B Waist`, `Zone L Pelvis/Glute`, `Full Legs/Plantigrade Feet`) using exact 3D bone-plane bounding boxes + `15%` jigsaw overlap margins.
     - Renders the **`Q15` Multi-Character True-Scale Height-Datum Lineup Plate** (`6'1"` Bunny, `5'10"` Olivia, `5'9"` Olette, `5'9"` Valerie, `5'8"` Vesper, `14C Gellica`, etc.) on one shared metric ruler grid.
  2. **`D0 -> D5` (Tattoo & Piercing Registration Pass)**:
     - Renders isolated alpha-channel UV tattoo & 3D piercing overlay passes registered pixel-for-pixel to the `D4` camera.
  3. **`D0 -> D6A / D6B / D7` (Mathematically Guaranteed `0.00%`-Skin Hollow Garments & Headless Rigs)**:
     - By setting the 3D body mesh material to `colorWrite = false, depthWrite = true` (depth-buffer holdout mask), WebGL renders `G2 Orange-Girl Cutout`, `G3 Bandeau+Boyshorts`, or XPBD-draped garments with the back-facing interior occluded where the body blocks it, yielding a **`0.00%`-skin hollow `#808080` `D6A` plate** and **headless `#808080` `D7` plate** automatically!
  4. **`D0 -> D8` (`Antigravity agy 1.5.27` + `Spark image_gen` Photoreal Hydration)**:
     - Studio bundles those PNG plates + `COCO-18` OpenPose guides + `0.1 mm` anthropometry + skin hex (`#F6E2D8`, `#CCA68F`, `#E8D8D0`, `#E5C7B5`, `#8D5534`) into `interop-bridge-envelope/v1` JSON (`.zip` pack).
     - `rockstar-d1-d8-interop-bridge` (`GAID-*`) or `homegrown-character-assembler-bridge` (`IND-*` / `AGENTIFY-*`) consumes that pack so 2D AI spends **100% of its capacity on photoreal face (`D1-D3`), hair, skin pores, and textile sheen (`D8`)** instead of guessing body proportions!

*(Terminology Hygiene Note: In older Nov 26 `wardrobe-layering-system` docs, "`M17`" referred to a purged legacy character-slot ID, whereas in Hyper Barbies 3D `DEC-04=A`, `M17` is morph target #17 `Pelvic Mound / Mons` locked at `8-10 mm` subtle neutral default. Wave 6 namespaces all 3D morph IDs explicitly as `HB_M01..HB_M37` inside `interop-bridge-envelope/v1` so morph `HB_M17` never collides with character slot IDs!)*

## 3. Formal OpenSpec Wave 6 Alignment Questions (`OS6-Q1` through `OS6-Q8`)

Reply with shorthand (for example: `All Option A`, or `Q1=A, Q3=C, ...`), or edit the pinned Google Keep note `[OPENSPEC-EXPLORE] Hyper Barbies Wave 6` directly:

### `OS6-Q1` — Single Unified Studio Shell vs. Multi-Page Sprawl (`21 -> 50+` Scaling)
- **[Option A — Recommended]**: Collapse into **one clean, data-driven Unified Studio Shell** (`/studio/index.html?char=<id>&tab=<tab>`) backed by `data/characters_registry.json`. Adding characters `#22` through `#100+` requires **zero HTML or JS rewiring** (only JSON data). Keep `/wave-5/` and `/sisters/<slug>/` working as lightweight auto-redirects/views into `/studio/?char=<slug>` so zero links break.
- **[Option B]**: Keep generating separate static `/sisters/<slug>/index.html` HTML folders per character via build script.
- **[Option C]**: Custom page hierarchy preference.

### `OS6-Q2` — Universal Modular 24-Morph Snap-On Overlay Architecture
- **[Option A — Recommended]**: Wire `hm08_intimate_overlay_def_m35.glb` (`24` morphs: `D1-D6`, `E1-E6`, `F1-F6`, `M35_1-M35_6`) + `13` 3D AWG piercing sockets + `5` UV tattoo zones as a **universal runtime plug-in (`hb_modular_overlay.js`)** attachable to **any unlocked character** with barycentric seam tracking (`0.00 mm` gap across `M01-M37`), hard-blocked on `14A Angela [FROZEN]`, pre-seeded with Orange Bride Top 1 (`D1+E1+F1`) & Top 2 (`D3+E4+F5`) presets on `01 Bunny`, dual-context on `02 Olivia` (`DEC-05` + `Q11`), and auto-hidden when `G2/G3` garments are worn unless `Inspect Overlay` is toggled.
- **[Option B]**: Permanently weld and bake all 24 overlay morphs into every character's single base `.glb` (raises base vertex count from `13,524` to `15,761` on all clothed views).
- **[Option C]**: Restrict the modular overlay to a specific subset of characters.

### `OS6-Q3` — UI Control Simplicity (Avoiding a 60-Slider Wall)
- **[Option A — Recommended]**: Use a clean **5-Tab Right Drawer** (`1. Character & Scale`, `2. Body 36`, `3. Snap-On 24 + Piercings`, `4. Pose & Cloth`, `5. Adapters & D1-D8`) where **1-Click Anatomical Preset Cards** (`A1..A6`, `B1..B6`, `I10..I30`, `D1..D6`, `E1..E6`, `F1..F6`, `M35_1..M35_6`) sit up front and individual `[0.00–1.00]` fine-tune blend sliders + live `0.1 mm` tape measurements sit in collapsible accordions right underneath.
- **[Option B]**: Flat all-sliders Pro view (`60` sliders visible simultaneously).
- **[Option C]**: Header toggle switching between `Simple Card Mode` and `Pro 60-Slider Matrix Mode` (`A + B` combined).

### `OS6-Q4` — Universal Import / Export / Copy-Paste & Hosted App-to-App Jump Bar
- **[Option A — Recommended]**: Mount one identical **Universal Transfer Bar (`hb_universal_dock.js`)** on `/studio/` AND all hosted sub-labs (`mpfb2`, `anny`, `poseforge`, `openpose`, `three-vrm`, `THREE-XPBD`, `hyperframes`, `ccapture`) supporting **all 4 transports**:
  1. `Copy JSON` / `Paste JSON` (Clipboard),
  2. `Download File` / `Load File` (`.hb.json`, `.openpose.json`, `.poseforge.json`, `.mpfb2.json`, `.glb`),
  3. `Jump to Hosted App ->` (1-click zero-file `localStorage` + `BroadcastChannel` live state handoff between hosted pages), and
  4. `Copy URL #Hash` (compact delta permalink).
- **[Option B]**: File Download/Load + Clipboard Copy/Paste JSON only (skip cross-page `Jump to Hosted App` bus).
- **[Option C]**: Custom adapter priority order.

### `OS6-Q5` — Character Versioning, In-Browser Cloning & `21 -> 50+` Roster Governance
- **[Option A — Recommended]**: Back the roster with `characters_registry.json` (ready for Core 5, Coven 21, `14C Gellica`, Agentify Run 15 `AGENTIFY-*` onboarding cohorts, and Grokbot desks past `50+`), plus an in-UI **`[ + Clone Character to Unlocked Sandbox ]`** button and **named Version Snapshots** (`v1.0`, `v1.1`, pose/wardrobe checkpoints saved locally in IndexedDB and one-click exportable as `.hb.json` for GitHub commit).
- **[Option B]**: Repo-only character additions (no in-browser Clone/Snapshot creation).

### `OS6-Q6` — 3D Evolution Into the `D1-D8` Pipeline (`Slot D0` Under `DEC-06`)
- **[Option A — Recommended]**: Build the full **Deterministic 3D-to-`D1..D8` Plate & Envelope Exporter** in Tab 5:
  - `D4`: Exact `0 / 45 / 90 / 180 deg` `#808080` matte clay sheets (both `Plain` and `#2E2E2E Tailor-Tape` rendered natively) + auto-sliced **5-layer interlocking jigsaw crops** + **`Q15` multi-character height-datum lineup plate**;
  - `D5`: Registered alpha tattoo/piercing pass;
  - `D6A / D7`: Depth-occluded **`0.00%`-skin hollow `#808080` garments** (`G2/G3`/XPBD) and headless posed `#808080` `D7` rig;
  - `D8 Handoff`: Matched `COCO-18` OpenPose PNGs + `interop-bridge-envelope/v1` JSON zip ready for `Antigravity agy 1.5.27` & `Spark image_gen` across Rockstar (`GAID-*`) and Homegrown (`IND-*` / `AGENTIFY-*`) with `100%` `DEC-06` non-merge isolation and `HB_M01..HB_M37` morph namespacing.
- **[Option B]**: Start with full-body `#808080` 4-view + OpenPose PNG export only; defer 5-layer jigsaw auto-slicer and `0.00%`-skin depth holdout `D6A` plates to Wave 7.

### `OS6-Q7` — GitHub Repository & 8-Fork Non-Destructive Sync Strategy
- **[Option A — Recommended]**: Keep all **8 upstream forks on `jameswilsonotr-ship-it` 100% pristine** (`0` custom commits on `main` so upstream `git pull` never conflicts); house all adapters (`site/assets/adapters/*.js`), schemas (`schemas/hb-universal-envelope-v1.schema.json`), unified studio, and an automated headless round-trip test (`tools/test_all_adapters.mjs`) inside `jameswilsonotr-ship-it/hyper-barbie-studio` and push full backups on every sub-wave.
- **[Option B]**: Also commit lightweight `window.postMessage` listener branches (`hb-interop`) onto each of the 8 GitHub forks while leaving their `main` branches untouched.

### `OS6-Q8` — OpenSpec Crystallization & Execution Cadence Once Locked
- **[Option A — Recommended]**: As soon as you lock `OS6-Q1..Q7`, scaffold and validate formal OpenSpec specs (`openspec/changes/wave6-unified-modular-studio-and-d1d8-bridge/`, passing `openspec_spark_validator.py --strict`), then execute & verify in Chromium WebGL in three clean passes:
  - **Wave 6A**: Unified `N=50+` Studio Shell + Universal 24-Morph Barycentric Snap-On Overlay (`D/E/F/M35` + 13 Piercings + 5 Tattoos).
  - **Wave 6B**: Universal Transfer Bar (`Copy/Paste JSON`, `File Save/Load`, `1-Click Hosted Jump`, `#Hash`) + 8 System Adapters.
  - **Wave 6C**: Deterministic `3D -> D1..D8` (`#808080` / `#2E2E2E` 4-View, 5-Layer Jigsaw, `0.00%`-Skin Hollow `D6A/D7`, `Q15` Lineup, `interop-bridge-envelope/v1`) + Cloudflare Pages deploy + GitHub & Drive full backup.
- **[Option B]**: Execute Wave 6A + 6B first, pause for your live browser check, and then run Wave 6C.

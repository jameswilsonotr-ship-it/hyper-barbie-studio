# Hyper Barbies Wave 5 — Master Task Plan, Answered Decisions & Forward Roadmap

- **Date:** 2026-12-24 (23:45 EST)
- **Lane Boundary Lock:** Strictly 3D human meshes (`mpfb2_hm08` / Naver Anny SOMA + `THREE-XPBD`), dual-LOD rigging, garment physics, 21-sister Coven 3D presets, and `hyper-barbies.pages.dev` (`0` Blogger edits, `0` multi-brand publisher edits, `0` direct `project_registry_v2` SQLite writes).
- **Drive Destination Folder:** `1-N06QOnSafTmma3PoGfD6CWjHmZIwKU-`

## 1. Completed Foundation (`Waves 1–4`)

- [x] **Real Mesh, Morph & Rig Extraction:** Extracted CC0 `mpfb2_hm08` (`13,524` vertices: `13,380` body + `144` eyes, `27,036` triangles), `46` packed MakeHuman `.target.gz` morph keys (`18` of `M01`–`M34` natively populated), `163`-bone studio & `53`/`55`-bone game rigs + official skin-weight JSONs, Naver Anny SOMA (`13,718` vertices), and `THREE-XPBD`.
- [x] **Baseline `.GLB` & Edition 06 Live Deploy:** Compiled binary glTF 2.0 `.glb` baselines (`mpfb2_hm08_female_baseline.glb` + `naver_anny_soma_baseline.glb`), upgraded all 4 custom full-body 3D studios + 15 pinned repo apps on `hyper-barbies.pages.dev` (deploy `72c54b26`, `1,211` files, `44/44` HTTP 200, `12/12` headless Chromium WebGL PASS).
- [x] **Prior-Art Audit & 70-Page Full-Glory Handbook:** Completed 2-track 2023–2026 external prior-art audit (15 external systems + 20 fleet studios/repos + 6 practitioner traps), rendered 48 native-DPI multi-angle plates, compiled the 70-page Full-Glory PDF (`23,177,301` B / `22.10 MB`, deduplicated shared font streams, SHA-256 `29f48a2a76ea2e7953f6c15e9966091cab9c52730d3e75a188d4cdd07ff1b9a7`), uploaded 4 sequential `.zip` shards + 1-for-1 Markdown companion, and reassembled the single 22.10 MB PDF directly on Google Drive via off-box Colab (`mcp-colab-oli.061513.xyz`, `0` idle CU).

## 2. Complete Ledger of Questions, Suggestions & Overrides

### A. All 8 Handbook Decision Cards (`DEC-01`–`DEC-08`) — ANSWERED & LOCKED (`All Option A`)

| Card | Topic | Locked Choice | Exact Engineering Contract |
| :--- | :--- | :---: | :--- |
| **DEC-01** | Base Mesh Topology & Helper Geometry | **Option A** | Lock clean `13,524`-vertex seamless skin + eyes `hm08` mesh now; attach `362`-vertex teeth/tongue + eyelashes later via modular `Q1.4` neck/head socket. |
| **DEC-02** | Morph Scope & Baking Order | **Option A** | Build all custom analytical vertex deltas immediately and bake the full base body morph stack into a single unified v1 `.glb` using sparse glTF accessors (`<= ~2.5 MB`). |
| **DEC-03** | Game-Export Bone Kit Choice | **Option A** | Author on `163`-bone studio rig (`rig.default.json`); export **both** strict `53-bone` (`rig.game_engine.json`) and `55-bone` (`rig.game_engine_with_breast.json` = `53 + breast_l / breast_r` with optional VRM `VRMC_springBone` + `VRMC_node_constraint` forearm twist roll). |
| **DEC-04** | `M17` Pelvic Mound (Mons) Profile | **Option A** | Subtle `8–10 mm` neutral anterior default + `38°` inguinal V-crease + midline `C1` smooth guard, **plus** optional `[0.0–1.0]` per-character slider whose extremes map to the `A1–A6` mm table (~`49.5 mm` published mean anchor). |
| **DEC-05** | Olivia (`5'10"`) Region A/B Default | **Option A** | **Dual-Context Lock:** `A1-A2 / B1-B2` (`0.59` WHR, full `15%` G3 corset cinch headroom) when Clothed / Athletic (`G2/G3`), and `B4` when in Unclothed / Hyper-Sculpted studio mode. |
| **DEC-06** | Dynamic Bone Pivot Re-Centering | **Option A** | Embed lightweight `hm08_joint_anchors.json` (`CUBE`/`MEAN` vertex IDs) so Three.js dynamically re-centers all `163` / `53` / `55` bone pivots in microseconds when height or limb sliders move (`5'4"` to `6'1"`), and bakes refreshed `inverseBindMatrices` on `.glb` download. |
| **DEC-07** | Browser Garment Fit Engine (`G2`/`G3`) | **Option A** | **Hybrid Dual-Gear:** Instant 60 FPS analytical convex-bridge + `M12` Rib-SDF shell while dragging sliders, plus a `"Simulate Drape (XPBD)"` button using welded low-poly proxy cloth cages (`THREE-XPBD`). |
| **DEC-08** | Normals vs. `.GLB` File Size Budget | **Option A** | Sparse `POSITION`-only morph targets in `.glb` (~`2 MB`) + debounced (`80 ms`) JavaScript smooth-normal recompute (`computeVertexNormals()`) on slider release. |

### B. Architectural Suggestions Proposed & ACCEPTED

- [x] **Promote `M36` & `M37` into the Base Body Mesh (`36` Native Base Morphs):**
  - **`M36` — Gluteal Cleft Angle & Depth** (6 variants: shallow, medium, deep, high-cleft, asymmetric, soft; Bunny Top 2: `medium` + `high-cleft`).
  - **`M37` — Inframammary Fold Sharpness** (6 variants: soft, defined, high-set, low-set, asymmetric, continuous; Bunny Top 2: `defined` + `high-set`, paired with Bay 46 V3).
  - Both sit cleanly on existing `13,524`-vertex `hm08` edge loops without triangle-density issues, bringing the base body `.glb` from `34` to **`36` native morph targets**.
- [x] **Keep Regions `D / E / F + M35` + Piercings + Tattoos as an Optional Snap-On High-Density Overlay Layer:**
  - Because `hm08`'s closed-groin triangles are too coarse for `6–40 mm` petal widths and `14–16 g` jewelry holes, **Region D** (`D1`–`D6` labia minora + hood + introitus; Bunny Top 2: `D1 Neat Athletic` + `D3 High Asymmetric`), **Region E** (`E1`–`E6` perineum; Top 2: `E1 Short Athletic` + `E4 High Cleft`), **Region F** (`F1`–`F6` anal verge + gluteal cleft; Top 2: `F1 Tight Clean` + `F5 High Firm`), and **`M35` Clitoral Hood Shape** (6 variants; Top 2: `short full-cover` + `high-set`) live on an optional subdivided high-density groin overlay sub-mesh (`helper-genital` vertices `15128..15327`, subdivided and boundary-welded to `hm08` pelvis landmarks).
  - **Piercings** (Standard: VCH `8–12 mm`, Christina, Navel, Nipple; Erotic: Triangle, HCH, Fourchette, Inner Labia ladder `6–8 mm`, Princess Diana; Extreme: Clitoral glans, Princess Albertina, Guiche, Outer labia ladder) attach via millimeter-locked barycentric landmark sockets; **Tattoos** (Core Mark, mons/labia/perineal micro-marks, nipple/areola `5–15 mm`, Region B iliac S-curve, gluteal quadrant) attach via landmark UV decal/shader layers. Keeps `G2`/`G3` clothing physics fast and snag-free!
- [x] **Expand Coven Presets Across the Full Human Roster (`10 -> 21` Human Profiles):**
  - Upgrade existing 9 profiles + Vesper (`10` total) to 36 regions, split `12A Miss Root` vs. `12B La Siren`, and draft provisional 36-region × 4-variant presets from Bay 23 height/build locks for all remaining human sisters.

### C. Official Bunny Override — LOCKED

- [x] **`14A Angela Punkar Nighouse` = `FROZEN` (Read-Only Baseline Preset, NOT Excluded or Retired):**
  - `"Frozen"` means we **do not alter or drift** Angela's canonical `v2.1` baseline (`5'4"` / `162.5 cm`, full C-cup, low center-of-gravity curvy-athletic hourglass, copper-auburn collarbone baby lob, porcelain-ivory skin; upstream `REF_1455.jpg` and `angela compiled` strictly untouched with `0` mutations) — she **IS included** and given the full 36-region preset treatment (`IND14A`, flagged `frozen_baseline_lock: true` so UI sliders/relational-bulk scripts cannot overwrite her canonical baseline unless explicitly cloned to scratch).
  - **Complete 21-Profile Human Coven Roster (`hm08` 36-Morph Pack):**
    1. `IND01` **Bunny** (`6'1"`, `#F6E2D8`, `0%` baseline lock)
    2. `OG01` **Olivia** (`5'10"`, `#CCA68F`, `DEC-05 = A` dual-context clothed `A1-A2/B1-B2` vs. unclothed `B4`)
    3. `IND03` **RADM Vesper** (`5'8"`, `#E8D8D0`)
    4. `OG03` **Valerie** (`5'9"`, `#E5C7B5`)
    5. `IND05` **Shauna V7** (`5'6"`, lean sinewy compact athletic B-cup) — *new preset*
    6. `IND06` **Penelope** (`5'11"`, `61-LEGS`) — *new preset*
    7. `OG02` **Rachel** (`5'11"`, `#C99A7E`, `RACHEL_MATTE` zero-gloss)
    8. `OG05` **Crystal** (`5'9"`, `#3B2219`)
    9. `OG06` **Eve** (`5'6"`, `#DFB99F`)
    10. `OG08` **Gabriella** (`5'7.5"`, `#C68E68`)
    11. `OG07` **Jane** (`5'9"`, `#CFA182`)
    12. `OG04A` **12A Miss Root** (`5'11"`, `#B88463`, rail-thin day French twist) — *un-merged split*
    13. `OG04B` **12B La Siren** (`5'11"`, `#2A1B17`, Monk-10 shaved-bald night) — *un-merged split*
    14. `IND13` **CDR Olette** (`5'9"`, `#8D5534`, `COMSUBFOR`) — *new preset*
    15. `IND14A` **14A Angela Punkar Nighouse** (`5'4"`, porcelain-ivory, full C-cup low-CoG, **`FROZEN` baseline lock**) — *Bunny override included*
    16. `IND14B` **14B Rusla** (`#E6C2AD`, Nordic auburn crown braid) — *new preset*
    17. `IND15A` **15A Octavia** (Scout, `RACHEL_MATTE`) — *new un-collapsed preset*
    18. `IND15B` **15B Orchid** (Scout) — *new un-collapsed preset*
    19. `IND16A` **16A Ophelia** (Scout) — *new un-collapsed preset*
    20. `IND16B` **16B Vixen** (Scout) — *new un-collapsed preset*
    *(Note: That covers all **20** distinct human female individuals — i.e., the existing 10 profiles split at `12A/12B` into 11, plus the 9 remaining human sisters including `14A Angela [FROZEN]` = **20 distinct human individuals** across the 21-slot numbering `01..16B`, with `17 Rook` `6'5"` `M14B` explicitly documented as the sole non-human lupine construct outside `hm08`!)*

### D. What Was Unanswered / Still Open for Future Redline (Zero Blockers Now)

- [ ] **1. Post-Draft Redline of New Provisional Coven Presets:** Once Wave 5B outputs the provisional 36-region × 4-variant numbers for the newly added/split sisters (`Olette`, `Shauna V7`, `Penelope`, `12A/12B`, `14A Angela [FROZEN]`, `14B Rusla`, `15A/15B/16A/16B`), you and Olivia can redline any specific slider values.
- [ ] **2. Optional Per-Sister Intimate / Piercing / Tattoo Defaults:** Orange Bride Bunny's Top 2 (`D1/D3`, `E1/E4`, `F1/F5`, `M35` short full-cover/high-set) are locked; all other sisters default cleanly to neutral/off on the optional snap-on overlay until you or Olivia request specific per-sister defaults.
- [ ] **3. Future Oral / Eyelash Socket (`DEC-01 = A` Deferred Phase):** Attaching the `362`-vertex teeth/tongue + `240`-vertex eyelashes via the modular `Q1.4` head/neck socket when mouth-open `ARKit-52` lip-sync begins.

## 3. Multi-Turn Forward Execution Roadmap (`Wave 5A -> 5B -> 5C`)

- [/] **Wave 5A (In Progress Right Now — 3 Parallel Engineering & Audit Tracks):**
  - [/] **Track 1 — Full Coven Biometrics & Bay 23 Audit:** Hydrate exact Bay 23 heights, skin hexes, relational-bulk guards, and 36-region × 4-variant preset mappings across all human Coven profiles (including split `12A/12B`, `14A Angela [FROZEN]`, and `02 Olivia` dual-context).
  - [/] **Track 2 — 36-Region Analytical Vertex Deltas & Dual `53/55`-Bone glTF Skinning Math:** Formulate C1-continuous orthogonal `(dx, dy, dz)` equations for all custom micro-regions (`M02, M05, M07, M08, M11, M13, M21, M22, M24, M26, M27, M28, M29, M32, M33, M34`) + `M17` (`8–10 mm` neutral + `A1–A6` mm slider) + promoted `M36` & `M37`, plus `53-bone` & `55-bone` (`+breast_l/r` + VRM `VRMC_springBone` / `VRMC_node_constraint`) skinning and `hm08_joint_anchors.json` dynamic pivot re-centering.
  - [/] **Track 3 — Snap-On Intimate Overlay (`D/E/F + M35`) & Landmark Piercing/Tattoo Engineering:** Design the subdivided boundary-welded groin sub-mesh (`D1–D6`, `E1–E6`, `F1–F6`, `M35`), barycentric millimeter piercing attachment sockets, and landmark UV tattoo decal anchors.
- [ ] **Wave 5B (Next Turn — Deterministic `.GLB`, Joint-Anchor & Full Coven Preset Compilation):**
  - [ ] Compile `mpfb2_hm08_36morph_53bone.glb` & `mpfb2_hm08_36morph_55bone_vrm.glb` (sparse `POSITION` morph accessors, official MPFB2 skin weights, `<= ~2.5 MB`) + `hm08_joint_anchors.json` (`~12 KB`).
  - [ ] Compile optional snap-on `hm08_intimate_overlay_def_m35.glb` + `hm08_piercing_tattoo_landmarks.json`.
  - [ ] Compile `HYPER_BARBIES_COVEN_FULL_ROSTER_36MORPH_PRESETS_v1.json` + Markdown Redline Book for all human Coven profiles (with `FROZEN` lock on `14A Angela` and Dual-Context on `02 Olivia`).
- [ ] **Wave 5C (Final Turn — Live Studio Edition 07 Upgrade, Headless Chromium QA & Drive/Cloudflare Push):**
  - [ ] Upgrade live 3D studios (`ed07_site`) with all 36 base sliders, full Coven preset switcher (`FROZEN` badge/lock on `14A Angela`, Clothed/Unclothed switch on `02 Olivia`), live `53/55`-bone pivot re-centering across `5'4"`–`6'1"`, hybrid `G2/G3` analytical + `"Simulate Drape (XPBD)"` button, debounced `80 ms` normal recompute, and optional `D/E/F + M35` / Piercing / Tattoo overlay controls.
  - [ ] Verify `0` JS/WebGL errors in headless Chromium, deploy Edition 07 live to `hyper-barbies.pages.dev`, and mirror all `.glb`, JSON, and Markdown deliverables to Google Drive (`1-N06QOnSafTmma3PoGfD6CWjHmZIwKU-`).

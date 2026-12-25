# Hyper Barbies Edition 08 (Wave 5.5) — Non-Destructive Multi-Repo Interop, Per-Sister Versioning & Live Testing Guide

- **Date:** 2026-12-25
- **Live Production Root:** `https://hyper-barbies.pages.dev/`
- **Live Wave-5.5 21-Sister & OpenPose Studio:** `https://hyper-barbies.pages.dev/wave-5/index.html`
- **Live 21-Sister Versioned Subpages Vault:** `https://hyper-barbies.pages.dev/sisters/index.html`
- **Live `14C Gellica` (100% Unlocked Clone of `14A Angela`):** `https://hyper-barbies.pages.dev/sisters/14c-gellica/index.html` and `https://hyper-barbies.pages.dev/wave-5/index.html?sister=14c-gellica`
- **Canonical GitHub Repository Backup:** `https://github.com/jameswilsonotr-ship-it/hyper-barbie-studio`
- **Canonical Google Drive Folder (`04_openspec`):** `https://drive.google.com/drive/folders/1-N06QOnSafTmma3PoGfD6CWjHmZIwKU-`

## 1. Eyes-On Walkthrough: What to Click & Expect Right Now

1. **Test `14A Angela [FROZEN]` vs. `14C Gellica [100% UNLOCKED]` (`https://hyper-barbies.pages.dev/wave-5/index.html`)**:
   - In the left **21 Human Coven Profiles** grid, click **`14A Angela [F]`**. Notice the amber **`14A FROZEN BASELINE (Read-Only)`** badge lights up, all 36 morph sliders and the Live Stature slider lock to read-only (`1625.6 mm`, Bust `921.3 mm`, Waist `666.5 mm`, Hip `1100.3 mm`, WHR `0.606`), and a green button appears: **`Switch to 14C Gellica (Unlocked Clone) →`**.
   - Click **`14C Gellica ★`** (or that green button). She loads with the **exact same `1625.6 mm` `#CFA58E` porcelain-ivory starting body**, the green **`14C GELLICA — 100% UNLOCKED`** badge appears, and **every single control unlocks**: drag `M09` (Bust), `M15` (Waist), `M18` (Hips), `M36*` (Gluteal Cleft), `M37*` (IMF Sharpness), switch between `V1..V4`, or slide **Live Stature Override** anywhere from `1500 mm` to `1950 mm` and watch the **Live Millimeter Anthropometry** card on the top-right update in `0.1 mm` steps in real time.
2. **Test Poses, Clothing Physics & OpenPose Interop (Left Sidebar)**:
   - Under **Pose & Non-Destructive OpenPose Bridge**, pick **`Contrapposto S-Curve`** or **`Haute Couture Runway Stride`**, and check **`Show Live 3D OpenPose COCO-18 RGB Skeleton`**. The multi-color ControlNet stick-figure locks onto her 3D joints and moves live as you drag the Arm, Elbow, Twist, or Heel sliders.
   - Click **`G2 Stretch Shell`** or **`G3 Corset (Rib-SDF)`**, then click **`Simulate Drape (XPBD)`** to run 14 iterations of distance + rib-cage SDF collision relaxation (`>= 2.0–3.5 mm` skin clearance, `0` interpenetrations).
   - Click **`Save Preset JSON`** (downloads a full `sister_version_envelope/v1` snapshot), **`OpenPose JSON`** (downloads COCO-18 2D pixel + 3D metric keypoints), **`ControlNet PNG`** (downloads a pure black-background `1024×1024` RGB OpenPose skeleton image matched to your exact 3D camera angle), or **`Load Preset / OpenPose JSON`** to load any saved preset or external OpenPose JSON back onto the 3D figure.
3. **Test the 21 Dedicated Per-Sister Version Subpages (`https://hyper-barbies.pages.dev/sisters/index.html`)**:
   - Open any sister's card (for example, `/sisters/01-bunny/`, `/sisters/02-olivia/`, `/sisters/14a-angela/`, or `/sisters/14c-gellica/`).
   - On her subpage, switch her **Body Variant**, **Articulated 3D Pose**, **Wardrobe (`G0 / G2 / G3 + XPBD`)**, and **Video & Camera Motion Preview (`360° Turntable`, `Hero Dolly Push`, `Runway Low Orbit`)**, type a version note (e.g., `v1.1.0 Runway G3`), and click **`+ Save Version Snapshot`**. Each version gets a deterministic FNV-1a fingerprint (`#d4fa9e83`) and can be switched in 1 click or downloaded as a standalone `.json` version envelope or `Veo / Hyperframes Shot JSON`.

## 2. Non-Destructive Multi-Repository Architecture (How Upstream Projects Work Together Without Touching Forks)

Instead of modifying or merging conflicting code inside your GitHub forks (`jameswilsonotr-ship-it/mpfb2`, `anny`, `CharacterCreator`, `three-vrm`, `makehuman-js-new`, `three-mesh-bvh`, `hyperframes`, `open-anatomy-3d`) or the 15 SHA-pinned upstream repos, Hyper Barbies uses a **3-Layer Non-Destructive Adapter Pattern**:

1. **Layer 1 — Pristine Upstream Forks & 40-Char Commit Pins (`pinned-repos/`)**:
   - Every upstream repository and fork on `jameswilsonotr-ship-it` stays **100% unmodified** on its upstream git history so you can pull upstream updates at any time with zero merge conflicts.
   - `pinned-repos/PINNED_REPOS_MANIFEST*.json` + `fetch_pinned_repos.sh` pin all 15 upstream repositories by exact 40-character commit SHA and SHA-256 archive digest.
2. **Layer 2 — Deterministic Offline Asset Compilers (`tools/*.py`)**:
   - Clean Python compilers read raw CC0 data from the pinned archives (`mpfb2` `hm08` base mesh, `.target.gz` deltas, `rig.default.json` 163 bones, `rig.game_engine.json` 53/55 bones; `naver/anny` clinical anthropometry) and emit standard glTF 2.0 binary `.glb` assets (`mpfb2_hm08_36morph_53bone.glb`, `mpfb2_hm08_36morph_55bone_vrm.glb`, `hm08_intimate_overlay_def_m35.glb`) plus `hm08_joint_anchors.json`.
3. **Layer 3 — Runtime Import/Export Interop Bridge (`site/assets/hb_interop_bridge.js`)**:
   - Connects tools at the **Import / Export JSON, PNG & Geometry Envelope level**:
     - **OpenPose Editors (`poseforge`, `openpose-editor`, ComfyUI ControlNet)** <-> `exportOpenPoseControlNetJSON()` (`people[0].pose_keypoints_2d` + `pose_keypoints_3d`), `renderOpenPoseControlNetPNGDataURL()` (`1024×1024` RGB stick-figure PNG), and `parseIncomingInteropJSON()` (reads external OpenPose/PoseForge JSONs onto the 3D rig).
     - **MPFB2 / MakeHuman / CharacterCreator** <-> `morph_weights_36` JSON & `.OBJ` / sparse-morph `.GLB` exports.
     - **VRM 1.0 (`three-vrm`) & Game Engines (UE5 / Unity / Godot)** <-> `mpfb2_hm08_36morph_55bone_vrm.glb` (`VRMC_springBone` + `VRMC_node_constraint`) and `mpfb2_hm08_36morph_53bone.glb`.
     - **Cloth Physics (`THREE-XPBD`)** <-> `G2` / `G3` torso shells with Rib-SDF collision floor.
     - **Declarative Video (`heygen-com/hyperframes`, `spite/ccapture.js`, Veo 3.1)** <-> `exportHyperframesShotJSON()` camera/turntable timeline bound to each sister's version snapshot.

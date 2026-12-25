# Hyper Barbies Advanced Specification v1.0 — Layer-0 Clinical Biometrics & 34-Morphology Regional Clusters

**Date:** 2026-12-24 | **Status:** Proposed for Research & Wave 5 Planning | **Non-Destructive:** Extends Edition 04 (`15` Wave-2 modules / `540` Draft-3 blocks) without modifying existing pages or presets.

## 1. Why a Two-Tier Body Stack Fixes Both Detail & Cleanliness

In Edition 04, the full-body Coven Switcher stretched a lightweight procedural lathe/tube rig across the entire body, whereas the original Bay 46 breast instance devoted its entire mesh density to the torso and bust. Moving to a **Two-Tier Stack** solves this cleanly:

1. **Layer 0 — Clinical Biometric Neutral Baseline:** A dense, game-ready neutral human base mesh (`MPFB2 / NAVER Anny hm08`: `19,158` total verts / `13,380` body verts, CC0 / Apache-2.0) driven strictly by real clinical metrics (`Height`, `BMI`, `Body Fat %`, `FFMI / Lean Muscle Ratio`, `Skeletal Frame Index`, `Cooper's Ligament Elasticity`).
2. **Layer 1+ — 34 Granular Morphologies in 7 Regional Clusters (`M01`–`M34`):** Breaks out every anatomical region that was previously lumped into Regions A/B/C — explicitly separating **M12 Rib Cage & Costal Arch**, **M14 Abdomen / Abdominal Wall**, **M17 Inguinal V & Pelvic Mound (Mons / Pubis)**, and **M25 Upper Thigh Root & Adductor/Gracilis Aperture** — and pins them to Layer 0 via **Orthogonal Residual Displacement** (`Delta_{k,perp}`) so clinical sliders and stylized regional morphs never double-count volume.

### Orthogonal Residual Equation
```text
V_final(i) = V_neutral(i)
           + Delta_0(i; Height, BMI, BF%, FFMI, Frame, E_Cooper)
           + sum_{k=M01..M34} w_k(i) * smoothstep(d_k(i)) * Delta_{k,perp}(i)
```

## 2. Layer-0 Clinical Biometric Inputs & Safety Guards

| ID | Clinical Metric | Formula / Reference | Layer-0 Role |
| :--- | :--- | :--- | :--- |
| `BIO-01` | **Height (Stature)** | `H (cm)` (Olivia 177.8 cm (5'10"); Bunny 185.42 cm (6'1"); Fixed 4.0-HU Pelvis Elongation Law (8.30-8.50 HU, 52.9-53.9% leg share)) | Global axial scale + sub-pelvic lower-extremity elongation below greater trochanter (never bobble-head scaling). |
| `BIO-02` | **Body Mass Index (BMI)** | `BMI = M_kg / H_m^2` (Decomposed into FFMI + FMI so muscle and adipose never conflate.) | Sets total soft-tissue volume envelope prior to fat/muscle partitioning. |
| `BIO-03` | **Body Fat Percentage** | `BF% = (FM / M_kg) * 100` (Drives FMI = FM / H_m^2; athletic/dancer targets sit well below general-population mean.) | Controls subcutaneous adipose thickness along gynoid, mammary, and gluteofemoral pads and softens bony landmark contrast. |
| `BIO-04` | **Fat-Free Mass Index / Lean Muscle Ratio** | `FFMI = FFM / H_m^2` (NHANES III female 1st-4th centile ref 13.54-14.03; FFMI + FMI === BMI.) | Drives skeletal muscle cross-section (deltoid, quad, gastrocnemius, gluteus maximus, erector spinae) independently of fat drape. |
| `BIO-05` | **Skeletal Frame Index** | `R_SH = Biacromial/Biiliac; r = H / Wrist_cm` (Female wrist frame: Small r > 11.0, Medium 10.1-11.0, Large r < 10.1.) | Locks osteological joint-cube width (clavicles, ribcage base, iliac crest, wrist/ankle radii) without inflating muscle or fat. |
| `BIO-06` | **Soft-Tissue Elasticity & Cooper's Compliance** | `E (kPa-MPa), nu ~ 0.49` (Adipose 0.43-3.6 kPa, Glandular 2.45-10 kPa, Skin 195-500 kPa, Cooper's ligaments 100 kPa FE / 5.8 +/- 4.2 MPa ex-vivo.) | Governs gravity sag (ptosis), jiggle damping, upper-pole slope, and cloth-indentation depth. |

### Mathematical Guards Against Extreme Morph Artifacts
- **Skeletal SDF Clamp (Rib-Cage Clipping):** phi_bone(V_final(i)) >= t_min_soft (3-5 mm at bony landmarks; scales with BF%) across ribs 5-12, sternum, iliac crest, sacrum.
- **Signed Triangle Jacobian Check (Waist-to-Hip Pinch):** (e1' x e2') . n0 > 0.15 * ||e1 x e2||; violations trigger localized 2-ring cotangent Laplacian smoothing.
- **Soft-Capped Saturation (Double-Inflation Guard):** ||Delta_total(i)|| <= D_max(i) * tanh(||sum Delta_k|| / D_max(i)) after orthogonal residual projection.
- **UV Stretch & Anisotropy Sentinel:** Flag QA when isotropic stretch S > 1.35 or anisotropy A = sigma1/sigma2 > 1.50; trigger UV relaxation or tri-planar micro-detail.

## 3. Complete 34-Morphology Taxonomy Across 7 Regional Clusters (`M01`–`M34`)

| ID | Cluster | Anatomical Morphology | Prior Origin | Key Measurable Parameters | Layer-0 Mode |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `M01` | C1: Global Proportions & Posture Frame | **Full-Body Allometric Proportions & Elongation** | `morph-proportions (Wave 1, Fixed-Pelvis 4.0-HU)` | 8.40-8.45 HU (Bunny 6'1"), leg share 52.5-53.9%, Cormic <=48%, WHR 0.53 stylized / 0.67-0.72 natural | Override |
| `M02` | C1: Global Proportions & Posture Frame | **Lumbar Lordosis & Sagittal Posture Coupling** | `morph-dimples-spine + Bay 46 posture vector` | Lumbar lordosis 45.5 deg S-curve, spinal furrow 6-14 mm, upright / forward45 / supine | Pin |
| `M03` | C2: Neck, Clavicle, Shoulder & Axilla | **Clavicular Ridge & Acromioclavicular (AC) Step** | `morph-clavicle-neck (Vol. 1 #01)` | 2-finger clavicular depth, AC step offset, ridge salience | Pin |
| `M04` | C2: Neck, Clavicle, Shoulder & Axilla | **Suprasternal Notch & SCM V-Fossa** | `morph-clavicle-neck (Vol. 1 #02)` | 42 deg sternocleidomastoid V-fossa angle, jugular notch depth | Pin |
| `M05` | C2: Neck, Clavicle, Shoulder & Axilla | **Infraclavicular Fossa (Mohrenheim's)** | `morph-clavicle-neck (Vol. 1 #03)` | Deltopectoral hollow depth inferior to lateral clavicle | Pin |
| `M06` | C2: Neck, Clavicle, Shoulder & Axilla | **Rolled Deltoid Cap** | `morph-clavicle-neck (Vol. 1 #04)` | Anterior/lateral swimmer deltoid radius & roll contour | Override |
| `M07` | C2: Neck, Clavicle, Shoulder & Axilla | **Axillary Fossa & Anterior/Posterior Folds** | `morph-axilla (Wave 2)` | Pec major anterior fold (1+0.35a, 0-165 deg), lat/teres posterior fold (2:1 scapulohumeral rhythm), vault concavity smoothstep(0.05,0.90,a) | Pin |
| `M08` | C2: Neck, Clavicle, Shoulder & Axilla | **Axillary Mound & Lateral Chest-Wall Tail** | `morph-axilla (Wave 2; PMC8830835)` | Decoupled 2-lobe Gaussian (axillary mound + lateral chest tail) with shoulder-protraction pinch crease | Pin |
| `M09` | C3: Upper Torso, Chest & Rib Cage | **Breast Footprint, Projection & Conus Taper** | `morph-region-c (Bay 46 V3 #1,#3,#5)` | P=62-73.2 mm, gamma=1.96-2.12, RW=115 mm vs BW=138 mm, IMD=18 mm, splay 18 deg, high_set_anchor 0.72-0.78, imf_y=-221.7 mm | Override |
| `M10` | C3: Upper Torso, Chest & Rib Cage | **Breast Pole Convexity, Pitch & Ptosis** | `morph-region-c (Bay 46 V3 #2,#4,#6)` | Pitch 22-26 deg, Mallucci 2D 45:55 (3D 35:65-41:59), firmness 0.84, ptosis drop 4.0 mm, Regnault Grade 0-III | Pin |
| `M11` | C3: Upper Torso, Chest & Rib Cage | **Nipple-Areola Complex (NAC) & L/R Asymmetry** | `morph-region-c (Bay 46 V3 #7,#8,#9)` | nacAD=40 mm, nacND=13 mm, nacNP=9 mm, AD/BW=0.290, I-10 530cc / I-20 664cc / I-30 810cc, dV 5-15% | Pin |
| `M12` | C3: Upper Torso, Chest & Rib Cage | **Rib Cage & Costal Arch** **[NEW BREAKOUT]** | `Split from morph-region-b + morph-scapula-dorsal` | 75 deg Gothic subcostal arch angle, ribs 5-9 serratus/oblique digitations (0.5+0.5a at 165 deg), 10th-12th floating-rib flank sink | Pin |
| `M13` | C3: Upper Torso, Chest & Rib Cage | **Scapular Spine, Medial Wing & C7 Prominence** | `morph-scapula-dorsal (Wave 2; Vol. 1 #16)` | C7 spinous mound, scapular spine 15-22 deg, plate slides 1:2 with theta_ST, winging 0 mm flush to 4-10 mm pop | Pin |
| `M14` | C4: Abdomen, Waist, Pelvis & Posterior Glutes | **Abdomen / Abdominal Wall** **[NEW BREAKOUT]** | `Split from morph-region-b (Vol. 1 #07,#08,#10)` | Supra-umbilical linea alba furrow, linea semilunaris 11-line (zero_six_pack_abs), 1.6:1 vertical oval umbilical hood | Override |
| `M15` | C4: Abdomen, Waist, Pelvis & Posterior Glutes | **External Oblique Waist Pinch & Region-B S-Curve** | `morph-region-b (B1-B6, default B4)` | Lateral waist cinch (10th rib to iliac crest), rib-to-iliac S-curve overlap blend, B1-B6 tier scalar | Override |
| `M16` | C4: Abdomen, Waist, Pelvis & Posterior Glutes | **Iliac Crest & ASIS Pearls** | `morph-region-a (A1-A6, default A4)` | Iliac crest rim ~3.55 HU, ASIS bony pearls & hip-flexor dip, A1-A6 overlap blend | Pin |
| `M17` | C4: Abdomen, Waist, Pelvis & Posterior Glutes | **Inguinal V & Pelvic Mound (Mons / Pubis)** **[NEW BREAKOUT]** | `Split from morph-region-a (Vol. 1 #12 + new mons breakout)` | 38 deg inguinal supra-pelvic V-angle; mons pubis anterior projection (mm), height/width ratio, softness, C1 midline guard (numeric defaults pending DQ-04) | Pin |
| `M18` | C4: Abdomen, Waist, Pelvis & Posterior Glutes | **Bitrochanteric Hip Flare & Trochanteric Depression** | `morph-region-a (Vol. 1 #13) + morph-thigh-adductor` | Max hip flare locked at 4.00 HU greater trochanter; toggleable lateral violin-hip Gaussian dip between 3.55 HU and 4.00 HU | Override |
| `M19` | C4: Abdomen, Waist, Pelvis & Posterior Glutes | **Sacral Dimples, Rhomboid & Posterior Glutes** | `morph-dimples-spine + morph-posterior-glutes` | S2 PSIS Dimples of Venus, 10x12 cm Rhomboid of Michaelis, 4.0 HU subgluteal crease (+8 to +15 deg upsweep), Pass-1 higher-cleft apple glute shelf | Override |
| `M20` | C5: Upper Limbs & Hands | **Brachial Envelope, Triceps & Medial Bicipital Sulcus** | `morph-brachium-forearm (Wave 2)` | Ant/post skinfold 1.09 / 2.14 cm, 3 triceps head Gaussians, medial bicipital sulcus [0.15, 0.85] humerus | Pin |
| `M21` | C5: Upper Limbs & Hands | **Carrying Angle (Cubitus Valgus) & Elbow Fossa** | `morph-brachium-forearm (PMC12831827)` | Female carrying angle 13.0-13.99 deg, gamma_eff = gamma_0 * max(0, cos phi_flex), cubital crease, olecranon + epicondylar dimples | Pin |
| `M22` | C5: Upper Limbs & Hands | **Forearm Radiocarpal Taper, Ulnar Pearl & Snuffbox** | `morph-brachium-forearm (Vol. 1 #22 micro)` | 38% radiocarpal wrist taper, ulnar styloid pearl, thumb-extension-gated foveola radialis hollow | Pin |
| `M23` | C5: Upper Limbs & Hands | **Hand Macro, Knuckle Valleys & Palm Eminences** | `morph-hands + morph-hand-ungual` | 0.75 HU elongated hand, long tapered fingers, soft knuckles, MCP dorsal valleys, parabolic web arches | Override |
| `M24` | C5: Upper Limbs & Hands | **Fingernail Plates & Transverse C-Curve** | `morph-hand-ungual (Q4.5 mandatory; PMC4659990)` | W/L=0.91+/-0.06, R_T 9.6/7.4/7.3/6.8/5.2 mm, 0.4 mm proximal fold tuck, 6 tip presets | Pin |
| `M25` | C6: Thigh, Knee & Lower Leg | **Upper Thigh Root & Adductor/Gracilis Aperture** **[NEW BREAKOUT]** | `Split from morph-thigh-adductor (Vol. 1 #18)` | Proximal medial gracilis/adductor lobe, 28-33% medial thigh taper, upper-inner-thigh diamond aperture, subgluteal transition seam | Pin |
| `M26` | C6: Thigh, Knee & Lower Leg | **Mid/Lateral Thigh IT Tract & Sartorius Ribbon** | `morph-thigh-adductor (Wave 2)` | Lateral IT-band longitudinal furrow, oblique ASIS-to-pes-anserinus sartorius ridge | Pin |
| `M27` | C6: Thigh, Knee & Lower Leg | **Quadriceps Staggered Peaks (VL vs VMO)** | `morph-thigh-adductor (Vol. 1 #19; PMC6301851)` | High lateral VL (~5.1 HU) vs low anteromedial VMO teardrop (~5.75 HU, 2.5-4.0 cm lower), sagittal femoral bow | Pin |
| `M28` | C6: Thigh, Knee & Lower Leg | **Patellar Shield, Q-Angle & Hoffa Dimples** | `morph-knee-popliteal (NBK459195)` | Female Q-angle 15-17 deg, heart-shaped patella (6.0-6.2 HU), suprapatellar hollow, twin Hoffa dimples (flatten >60 deg) | Pin |
| `M29` | C6: Thigh, Knee & Lower Leg | **Popliteal Fossa & Hamstring Tendon Cords** | `morph-knee-popliteal (Vol. 1 #20)` | Diamond posterior basin, medial & lateral hamstring tendon cords emerging 15-75 deg flexion | Pin |
| `M30` | C6: Thigh, Knee & Lower Leg | **Crural Shin Blade & Asymmetric Gastrocnemius Calf** | `morph-crural-ankle (PMC12179483)` | Crural Index 84-88%, peak girth upper 32-38% tibia, medial head 1.5-2.5 cm lower than lateral, calf-to-ankle 1.65-1.72 | Pin |
| `M31` | C7: Ankle, Foot, Arch & Pedal Digits | **Bimalleolar Ankle Mortise & Achilles / Kager's Grooves** | `morph-crural-ankle (Vol. 1 #21; PMC12665644)` | 16 deg oblique axis, lateral malleolus 1.0-1.4 cm lower & posterior (-12 mm Y, -9 mm Z), 12-15 mm Achilles cord, Kager's hollows | Pin |
| `M32` | C7: Ankle, Foot, Arch & Pedal Digits | **Foot Proportions, Medial Arch Vault & Heel Cup** | `morph-foot-toes-ungual (Wave 2)` | Foot-to-stature 14.5-15.0%, W/L ~38.8%, medial longitudinal arch vault, calcaneal heel taper, dorsal extensor tendons | Pin |
| `M33` | C7: Ankle, Foot, Arch & Pedal Digits | **High-Heel Plantarflexion / MTP Pose Coupling** | `morph-foot-toes-ungual (Wave 2)` | Coupled ankle +theta_heel & MTP -theta_heel: 0 deg Plantigrade -> 35 deg Demi-Pointe -> 55 deg Couture Heel Pitch | Override |
| `M34` | C7: Ankle, Foot, Arch & Pedal Digits | **Toe Digital Formula, Splay & Socketed Toenails** | `morph-foot-toes-ungual (Wave 2)` | Axial length vector (Egyptian / Greek / Roman), interdigital splay, 10 socketed toenail sub-meshes on hm08 | Pin |

## 4. Clothed G2/G3 Garment Fit Test Specification (Olivia `5'10"` vs Bunny `6'1"`)

- **G2 (Fitted Knit / Sculpting Bodysuit, 15–25% elastane):** Convex-hull tension membrane bridging across cleavage/sternum (`alpha = 0.65–0.92`) and gluteal cleft (`r_min >= 8 mm`) instead of unrealistic vacuum-tucking. Strain heatmap: Green `<12%`, Yellow `12–25%`, Red `>25%`.
- **G3 (Structured Corset / Couturier Dress, 0–2% elastane):** Rigid boned bodice (`10–15%` waist compression on Olivia `B1/B2`, capped at `<= 5–10%` on Bunny `B4` so waist cinch never collides with the rib-cage SDF), `0.5–1.5 mm` IMF wire standoff, and vertical hip-shelf drape overhang (`0–8 deg` fitted / `>12 deg` flared).

## 5. Pinned Repositories Mirror & Identified Gaps

- **12 Pinned Repositories** (`5` Wave 1 + `7` Wave 2) cataloged and mirrored with deterministic checkout scripts to `https://github.com/jameswilsonotr-ship-it/hyper-barbie-studio` under `pinned-repos/`.
- **Gap for Next Research Wave:** No cloth/G2/G3 simulation repo is pinned in 03_pinned_repos yet.
- **Gap for Next Research Wave:** Neither makehumancommunity/mpfb2 nor naver/anny (CC0 / Apache-2.0 neutral hm08 base mesh) is pinned in 03_pinned_repos yet.
- **Gap for Next Research Wave:** M17 Pelvic Mound (mons/pubis) clinical numeric defaults (projection mm, width/height ratio) need explicit sign-off in DQ-04.

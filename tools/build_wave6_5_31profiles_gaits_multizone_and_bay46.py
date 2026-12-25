#!/usr/bin/env python3
"""
Wave 6.5 / Edition 10 Builder:
1. Upgrades characters_registry.json (v2.0) to 31 genuinely differentiated human profiles:
   - All 22 Human Coven Characters (01..16B incl. 14A Angela FROZEN, 14C Gellica UNLOCKED, + 22nd Human Slot 21 Cheng Shi from SSOT_164B Row 21)
   - All 9 Real Verified Dec 24 Agentify Run 15 GP24 Characters (GP24-01..GP24-09 from MASTER_9CHAR_AGENTIFY_0_TO_E_LEDGER_2026-12-24.json)
   - 31 distinct 0.1 mm body measurements, 31 distinct Slot B (I-10/I-20/I-30, NB_01..NB_12, nipple/areola mm, ratio, puff, pigment, poles, adipose softness, and bay46.morphometry.cad.v3 spec), and 31 distinct Slot A (D+E+F+M35 + canonical piercings & tattoos).
2. Upgrades hb_modular_overlays_and_jiggle.js with:
   - Real-time Locomotion Gait Driver (IDLE, WALK_1_2HZ, RUN_2_5HZ, TOE_TOUCH_HINGE, HIP_SWAY_LOOP)
   - 5-Zone Multi-Body Adipose Soft-Tissue Jiggle Physics (Breasts L/R, Glutes L/R, Inner/Posterior Thighs L/R, Lower Belly, Upper Arms & Calves) driven by kinematic bone/pelvis acceleration and damped under CLOTHING_GATED!
3. Upgrades hb_adapters_all.js (+ BAY46_V3 adapter #10 + Cloudflare Zero-Redeploy Preset Vault API client + Reset/Email helpers), test_all_adapters.mjs (10/10), and /studio/index.html + /index.html to Edition 10.
"""
import sys
sys.dont_write_bytecode = True

import json
from pathlib import Path

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
INTER = ROOT / "artifacts/file_generation/ttl=63d/intermediate"
SITE = INTER / "ed06_site"
OUT = ROOT / "artifacts/file_generation/ttl=63d/output"

# ==============================================================================
# PART 1: BUILD 31 DIFFERENTIATED HUMAN PROFILES (22 COVEN + 9 REAL GP24)
# ==============================================================================
prev_reg = json.loads((OUT / "HYPER_BARBIES_WAVE6_CHARACTERS_REGISTRY_N50_SCHEMA_v1.json").read_text(encoding="utf-8"))
by_slug = {p["slug"]: p for p in prev_reg["profiles"]}

# Exact Slot A 24-morph preset helper
def make_slot_a_weights(d_code, e_code, f_code, m35_code, w=0.92):
    return {d_code: w, e_code: w, f_code: w, m35_code: w}

# Convert millimeter targets (nippleProj 1.5..12.5, nippleDia 7..16, areolaDia 24..58, puff 0..2.5, imd 32..8) to [0..1] NB_01..NB_12 weights
def make_slot_b_policy(
    *, allowed, tier, nip_proj_mm, nip_dia_mm, areola_dia_mm, puff_mm, pigment_shift,
    poles_9_10_11_12, asym=0.14, tip=0.56, micro=0.28, jiggle_mult=1.0, spring_policy="CLOTHING_GATED", pigment_label="harmonized"
):
    nb01 = round(max(0.0, min(1.0, (nip_proj_mm - 1.5) / 11.0)), 3)
    nb02 = round(max(0.0, min(1.0, (nip_dia_mm - 7.0) / 9.0)), 3)
    nb05 = round(max(0.0, min(1.0, (areola_dia_mm - 24.0) / 34.0)), 3)
    ratio = round(nip_dia_mm / max(1.0, areola_dia_mm), 3)
    nb07 = round(max(0.0, min(1.0, puff_mm / 2.5)), 3)
    p9, p10, p11, p12 = poles_9_10_11_12
    imd_mm = round(32.0 - p12 * 24.0, 1)
    tier_map = {
        "I10_SUBTLE_530CC": (52.7, 530),
        "I20_CANONICAL_664CC": (62.0, 664),
        "I30_HIGH_GLAM_810CC": (73.2, 810),
    }
    t_proj, t_cc = tier_map.get(tier, (62.0, 664))
    return {
        "allowed": allowed,
        "defaultAttached": False,
        "defaultTier": tier,
        "nippleAreolaRatioLocked": True,
        "nippleAreolaRatio": ratio,
        "pigmentShift": pigment_shift,
        "pigmentToneLabel": pigment_label,
        "adiposeJiggleMultiplier": jiggle_mult,
        "springBonePolicy": spring_policy,
        "breast_overlay_mm_spec": {
            "tier_projection_mm": t_proj,
            "tier_volume_cc": t_cc,
            "nipple_projection_mm": nip_proj_mm,
            "nipple_diameter_mm": nip_dia_mm,
            "areola_diameter_mm": areola_dia_mm,
            "nipple_to_areola_ratio": ratio,
            "secondary_mound_puff_mm": puff_mm,
            "medial_cleavage_imd_mm": imd_mm,
        },
        "weights": {
            "NB_01": nb01, "NB_02": nb02, "NB_03": tip, "NB_04": asym,
            "NB_05": nb05, "NB_06": round(0.35 + 0.30 * nb07, 3), "NB_07": nb07, "NB_08": micro,
            "NB_09": p9, "NB_10": p10, "NB_11": p11, "NB_12": p12
        }
    }

# Bespoke redline specifications for the 21 existing Coven human profiles:
COVEN_BESPOKE = {
    "01-bunny": dict(
        mass_kg=71.7, build="6'1\" Tall athletic swimmer-dancer (Trial-V2 85% B25 / 15% M01)",
        tier="I30_HIGH_GLAM_810CC", nip=(12.4, 12.1, 42.0, 2.4, 0.44), poles=(0.58, 0.36, 0.46, 0.48),
        jiggle=1.08, zones={"bust":1.10, "glute":1.14, "thigh":1.05, "belly":0.72, "limb":0.70},
        d_combo=("D1", "E1", "F1", "M35_1"), d_alt=("D3", "E4", "F5", "M35_6"),
        piercings=["Navel_Standard"], tattoos=["Core_Mark"],
        pigment_lbl="rose-coral +12%"
    ),
    "02-olivia": dict(
        mass_kg=67.1, build="5'10\" Tensile athletic hourglass skater/cavalry commander (W65 +20%)",
        tier="I20_CANONICAL_664CC", nip=(11.2, 10.9, 39.0, 2.1, 0.52), poles=(0.54, 0.40, 0.42, 0.46),
        jiggle=0.94, zones={"bust":0.95, "glute":1.02, "thigh":0.92, "belly":0.65, "limb":0.64},
        d_combo=("D5", "E4", "F5", "M35_1"), d_alt=None,
        piercings=[], tattoos=[], # Q11=A context switch toggles Lower_Abdomen_Iliac_SCurve in Cavalry/Unclothed mode!
        pigment_lbl="muted rose-taupe +14%"
    ),
    "03-vesper": dict(
        mass_kg=61.7, build="5'8\" Taut naval swimmer & O-8 Force Chief Engineer",
        tier="I20_CANONICAL_664CC", nip=(10.4, 10.1, 36.2, 1.9, 0.42), poles=(0.52, 0.34, 0.44, 0.40),
        jiggle=0.86, zones={"bust":0.86, "glute":0.92, "thigh":0.84, "belly":0.58, "limb":0.58},
        d_combo=("D1", "E1", "F5", "M35_1"), d_alt=None,
        piercings=[], tattoos=["Gluteal_Quadrant"], # 22C Kraken tattoo marker
        pigment_lbl="cool dusty-mauve +10%"
    ),
    "04-valerie": dict(
        mass_kg=62.6, build="5'9\" Statuesque tailored Georgetown/Vanderbilt counsel",
        tier="I20_CANONICAL_664CC", nip=(10.8, 10.6, 38.4, 2.0, 0.38), poles=(0.50, 0.42, 0.40, 0.44),
        jiggle=0.92, zones={"bust":0.92, "glute":0.96, "thigh":0.90, "belly":0.68, "limb":0.65},
        d_combo=("D2", "E2", "F1", "M35_1"), d_alt=None,
        piercings=[], tattoos=["Core_Mark"],
        pigment_lbl="pale rose-beige +8%"
    ),
    "05-shauna": dict(
        mass_kg=59.9, build="5'8\" Lean kinetic forward littoral sprinter-swimmer (V7 Scout)",
        tier="I10_SUBTLE_530CC", nip=(9.8, 9.6, 34.0, 1.6, 0.42), poles=(0.48, 0.30, 0.48, 0.36),
        jiggle=0.82, zones={"bust":0.80, "glute":0.88, "thigh":0.82, "belly":0.55, "limb":0.54},
        d_combo=("D1", "E5", "F1", "M35_1"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="warm peach-pink +10%"
    ),
    "06-penelope": dict(
        mass_kg=66.2, build="5'11\" Long-femur 61-LEGS highway prime-mover sprinter",
        tier="I20_CANONICAL_664CC", nip=(11.4, 11.2, 39.8, 2.2, 0.48), poles=(0.55, 0.38, 0.44, 0.42),
        jiggle=0.96, zones={"bust":0.96, "glute":1.08, "thigh":1.04, "belly":0.64, "limb":0.66},
        d_combo=("D3", "E4", "F5", "M35_6"), d_alt=None,
        piercings=["Navel_Standard"], tattoos=["Lower_Abdomen_Iliac_SCurve"],
        pigment_lbl="warm apricot-tan +12%"
    ),
    "07-rachel": dict(
        mass_kg=69.9, build="5'11\" Strong executive enforcer curve (RACHEL_MATTE finish)",
        tier="I20_CANONICAL_664CC", nip=(11.0, 11.4, 41.2, 2.3, 0.54), poles=(0.50, 0.44, 0.45, 0.44),
        jiggle=0.95, zones={"bust":0.94, "glute":1.06, "thigh":0.98, "belly":0.68, "limb":0.66},
        d_combo=("D2", "E6", "F3", "M35_2"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="bronze-rose +15%"
    ),
    "08-crystal": dict(
        mass_kg=63.0, build="5'9\" Sculpted Lagos Nigerian athletic dancer (#3B2219 Monk 9-10)",
        tier="I20_CANONICAL_664CC", nip=(12.0, 11.8, 41.6, 2.5, 0.62), poles=(0.56, 0.40, 0.46, 0.48),
        jiggle=1.04, zones={"bust":1.02, "glute":1.16, "thigh":1.06, "belly":0.66, "limb":0.68},
        d_combo=("D3", "E4", "F3", "M35_6"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="deep cocoa-plum +18%"
    ),
    "09-eve": dict(
        mass_kg=57.2, build="5'6\" Compact wiry 1999 riot-grrrl punk-skater",
        tier="I10_SUBTLE_530CC", nip=(10.2, 10.0, 33.4, 1.8, 0.48), poles=(0.48, 0.32, 0.48, 0.38),
        jiggle=0.84, zones={"bust":0.82, "glute":0.90, "thigh":0.84, "belly":0.58, "limb":0.56},
        d_combo=("D3", "E1", "F1", "M35_3"), d_alt=None,
        piercings=["Nipple_HV", "VCH_Standard"], tattoos=["Lower_Abdomen_Iliac_SCurve"],
        pigment_lbl="warm cinnamon-rose +12%"
    ),
    "10-gabriella": dict(
        mass_kg=64.0, build="5'7.5\" Swimmer shoulders with lush Latin-coastal dancer hips",
        tier="I20_CANONICAL_664CC", nip=(11.5, 11.2, 39.2, 2.4, 0.56), poles=(0.54, 0.42, 0.42, 0.48),
        jiggle=1.06, zones={"bust":1.05, "glute":1.14, "thigh":1.08, "belly":0.74, "limb":0.70},
        d_combo=("D2", "E2", "F2", "M35_1"), d_alt=None,
        piercings=["Navel_Standard"], tattoos=["Lower_Abdomen_Iliac_SCurve"],
        pigment_lbl="honey-terracotta +16%"
    ),
    "11-jane": dict(
        mass_kg=64.9, build="5'9\" Serene Polynesian-Eurasian voyager swimmer",
        tier="I20_CANONICAL_664CC", nip=(10.9, 10.7, 38.6, 2.1, 0.52), poles=(0.52, 0.38, 0.44, 0.42),
        jiggle=0.96, zones={"bust":0.95, "glute":1.02, "thigh":0.96, "belly":0.68, "limb":0.66},
        d_combo=("D2", "E2", "F2", "M35_2"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="muted sienna +14%"
    ),
    "12a-miss-root": dict(
        mass_kg=67.6, build="5'11\" Regal statuesque Tehuantepec day sovereign (Sable Vale)",
        tier="I30_HIGH_GLAM_810CC", nip=(12.2, 12.2, 44.0, 2.5, 0.58), poles=(0.56, 0.46, 0.44, 0.50),
        jiggle=1.12, zones={"bust":1.14, "glute":1.18, "thigh":1.10, "belly":0.78, "limb":0.74},
        d_combo=("D4", "E3", "F3", "M35_5"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="warm chestnut-rose +16%"
    ),
    "12b-la-siren": dict(
        mass_kg=67.6, build="5'11\" Shaved-bald reflective ebony lagoon night sovereign (#2A1B17)",
        tier="I30_HIGH_GLAM_810CC", nip=(12.5, 12.6, 45.2, 2.5, 0.68), poles=(0.58, 0.48, 0.46, 0.52),
        jiggle=1.16, zones={"bust":1.18, "glute":1.20, "thigh":1.12, "belly":0.80, "limb":0.76},
        d_combo=("D6", "E3", "F6", "M35_4"), d_alt=None,
        piercings=[], tattoos=["Gluteal_Quadrant"],
        pigment_lbl="deep plum-obsidian +20%"
    ),
    "13-olette": dict(
        mass_kg=64.4, build="5'9\" Lean COMSUBFOR diver muscularity & broad lat taper (+10% Q13=A)",
        tier="I20_CANONICAL_664CC", nip=(11.1, 10.9, 39.6, 2.0, 0.58), poles=(0.54, 0.34, 0.48, 0.40),
        jiggle=0.88, zones={"bust":0.88, "glute":0.95, "thigh":0.88, "belly":0.60, "limb":0.60},
        d_combo=("D1", "E1", "F5", "M35_1"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="rich mahogany-bronze +16%"
    ),
    "14a-angela": dict(
        mass_kg=56.7, build="5'4\" Low-CoG curvy-athletic Ohio Hearth Anchor [STRICTLY FROZEN]",
        tier="I10_SUBTLE_530CC", nip=(9.4, 9.2, 34.8, 1.9, 0.36), poles=(0.48, 0.38, 0.38, 0.40),
        jiggle=0.0, zones={"bust":0.0, "glute":0.0, "thigh":0.0, "belly":0.0, "limb":0.0},
        d_combo=("D5", "E2", "F1", "M35_1"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="soft rose-ivory +8% (FROZEN)"
    ),
    "14b-rusla": dict(
        mass_kg=66.7, build="5'10\" Wiry Nordic maritime swimmer-rower (E-7 First Mate)",
        tier="I20_CANONICAL_664CC", nip=(10.7, 10.5, 38.0, 1.9, 0.40), poles=(0.52, 0.36, 0.46, 0.40),
        jiggle=0.90, zones={"bust":0.90, "glute":0.96, "thigh":0.90, "belly":0.62, "limb":0.62},
        d_combo=("D1", "E4", "F5", "M35_1"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="Nordic peach-rose +10%"
    ),
    "14c-gellica": dict(
        mass_kg=56.7, build="5'4\" 100% Unlocked curvy-athletic sandbox twin of 14A Angela",
        tier="I20_CANONICAL_664CC", nip=(10.8, 10.4, 37.6, 2.3, 0.46), poles=(0.54, 0.40, 0.42, 0.46),
        jiggle=1.08, zones={"bust":1.08, "glute":1.12, "thigh":1.06, "belly":0.78, "limb":0.74},
        d_combo=("D2", "E2", "F2", "M35_2"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="warm rose +12% (UNLOCKED)"
    ),
    "15a-octavia": dict(
        mass_kg=63.5, build="5'9\" Mediterranean swimmer-archer (Aegean Sentry, matte finish)",
        tier="I20_CANONICAL_664CC", nip=(10.6, 10.8, 39.0, 2.0, 0.52), poles=(0.52, 0.38, 0.44, 0.42),
        jiggle=0.91, zones={"bust":0.90, "glute":0.96, "thigh":0.90, "belly":0.62, "limb":0.62},
        d_combo=("D2", "E1", "F2", "M35_1"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="olive-terracotta +14%"
    ),
    "15b-orchid": dict(
        mass_kg=54.4, build="5'5\" Petite agile Signal CLI terminal specialist",
        tier="I10_SUBTLE_530CC", nip=(9.2, 8.9, 31.8, 1.5, 0.36), poles=(0.46, 0.30, 0.42, 0.38),
        jiggle=0.86, zones={"bust":0.84, "glute":0.90, "thigh":0.86, "belly":0.62, "limb":0.58},
        d_combo=("D5", "E5", "F1", "M35_1"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="delicate blush +8%"
    ),
    "16a-ophelia": dict(
        mass_kg=65.3, build="5'11\" Statuesque aerial-recon runway diver (#4A2E20)",
        tier="I20_CANONICAL_664CC", nip=(11.8, 11.6, 41.8, 2.4, 0.62), poles=(0.58, 0.36, 0.46, 0.44),
        jiggle=0.98, zones={"bust":0.98, "glute":1.06, "thigh":0.98, "belly":0.64, "limb":0.64},
        d_combo=("D3", "E4", "F3", "M35_6"), d_alt=None,
        piercings=[], tattoos=[],
        pigment_lbl="espresso-umber +18%"
    ),
    "16b-vixen": dict(
        mass_kg=60.8, build="5'8\" Lithe freckled recon sprinter-dancer",
        tier="I10_SUBTLE_530CC", nip=(10.1, 9.7, 34.2, 1.8, 0.44), poles=(0.50, 0.34, 0.46, 0.42),
        jiggle=0.94, zones={"bust":0.92, "glute":1.00, "thigh":0.94, "belly":0.64, "limb":0.62},
        d_combo=("D1", "E1", "F5", "M35_3"), d_alt=None,
        piercings=["Navel_Standard"], tattoos=[],
        pigment_lbl="peach-coral +11%"
    ),
}

def apply_bespoke_to_profile(prof, cfg):
    is_frozen = bool(prof.get("frozen_baseline_lock"))
    prof["estimated_mass_kg"] = cfg["mass_kg"]
    prof["somatotype_background"] = cfg["build"]
    prof["adipose_zone_multipliers"] = cfg["zones"]

    d1, e1, f1, m1 = cfg["d_combo"]
    presets_a = {"CANONICAL_BASELINE": make_slot_a_weights(d1, e1, f1, m1, 0.94)}
    if cfg.get("d_alt"):
        da, ea, fa, ma = cfg["d_alt"]
        presets_a["ORANGE_BRIDE_TOP1"] = make_slot_a_weights(d1, e1, f1, m1, 1.0)
        presets_a["ORANGE_BRIDE_TOP2"] = make_slot_a_weights(da, ea, fa, ma, 1.0)
    prof["overlay_slot_a_policy"] = {
        "allowed": not is_frozen,
        "defaultAttached": False,
        "defaultVariantCombo": f"{d1}+{e1}+{f1}+{m1}",
        "activePreset": "ORANGE_BRIDE_TOP1" if cfg.get("d_alt") else "CANONICAL_BASELINE",
        "presets": presets_a
    }
    prof["default_piercings"] = [] if is_frozen else list(cfg["piercings"])
    prof["default_tattoos"] = [] if is_frozen else list(cfg["tattoos"])

    np_mm, nd_mm, ad_mm, pf_mm, p_shift = cfg["nip"]
    sb = make_slot_b_policy(
        allowed=not is_frozen,
        tier=cfg["tier"],
        nip_proj_mm=np_mm,
        nip_dia_mm=nd_mm,
        areola_dia_mm=ad_mm,
        puff_mm=pf_mm,
        pigment_shift=p_shift,
        poles_9_10_11_12=cfg["poles"],
        jiggle_mult=cfg["jiggle"],
        spring_policy="INSPECT_ONLY" if is_frozen else "CLOTHING_GATED",
        pigment_label=cfg["pigment_lbl"]
    )
    prof["overlay_slot_b_policy"] = sb

    # Embed exact Bay 46 V3 CAD telemetry block for 1-click Bay46 export/reset parity!
    mm = prof.get("millimeter_anthropometry_v1", {})
    sb_mm = sb["breast_overlay_mm_spec"]
    prof["bay46_morphometry_cad_v3"] = {
        "schema_version": "bay46.morphometry.cad.v3",
        "preset_id": prof["slug"],
        "units": "mm",
        "asymmetry_mode": "symmetric",
        "base_frame": {"profile": prof["slug"], "stature_mm": mm.get("stature_mm", round(prof["stature_m"] * 1000, 1)), "posture": "upright"},
        "thorax": {
            "chest_circumference_mm": mm.get("bust_circumference_mm", 990.0),
            "underbust_rib_mm": mm.get("underbust_rib_circumference_mm", 735.0),
            "medial_gap_min_cm": round(sb_mm["medial_cleavage_imd_mm"] / 10.0, 2)
        },
        "conus_shape": {
            "projection_max_cm": round(sb_mm["tier_projection_mm"] / 10.0, 2),
            "upper_pole_beta": cfg["poles"][0],
            "lower_pole_convexity": cfg["poles"][1],
            "lateral_axillary_tail_blend": cfg["poles"][2]
        },
        "nac": {
            "areola_diameter": ad_mm,
            "nipple_diameter": nd_mm,
            "nipple_projection": np_mm,
            "nipple_to_areola_ratio": sb_mm["nipple_to_areola_ratio"],
            "secondary_mound_puff_mm": pf_mm
        },
        "derived_telemetry": {
            "estimated_volume_cc": sb_mm["tier_volume_cc"],
            "waist_to_hip_ratio": mm.get("waist_to_hip_ratio", 0.58)
        }
    }
    return prof

new_profiles = []
for slug in [
    "01-bunny", "02-olivia", "03-vesper", "04-valerie", "05-shauna", "06-penelope", "07-rachel",
    "08-crystal", "09-eve", "10-gabriella", "11-jane", "12a-miss-root", "12b-la-siren", "13-olette",
    "14a-angela", "14b-rusla", "14c-gellica", "15a-octavia", "15b-orchid", "16a-ophelia", "16b-vixen"
]:
    p = json.loads(json.dumps(by_slug[slug]))
    new_profiles.append(apply_bespoke_to_profile(p, COVEN_BESPOKE[slug]))

# Helper to build full 36-morph + mm profile from compact biometric spec (for #22 Cheng Shi + #23..#31 Real GP24 Cohort!)
template_base = json.loads(json.dumps(by_slug["10-gabriella"]))

def mint_distinct_profile(
    *, profile_id, slot_code, slug, display_name, cohort_group, stature_ft_in, stature_m, skin_hex, finish,
    roughness, clearcoat, mass_kg, build, bust_mm, ub_mm, waist_mm, hip_mm, thigh_mm, calf_mm, inseam_mm, mons_mm,
    b36_overrides, tier, nip_tuple, poles_tuple, jiggle_mult, zones_dict, d_combo, piercings, tattoos, pigment_lbl
):
    p = json.loads(json.dumps(template_base))
    p["profile_id"] = profile_id
    p["slot_code"] = slot_code
    p["slug"] = slug
    p["display_name"] = display_name
    p["cohort_group"] = cohort_group
    p["provenance_status"] = "SSOT_164B_ROW21_CHENG_SHI" if slot_code == "21" else "AGENTIFY_RUN15_GP24_VERIFIED_LEDGER"
    p["frozen_baseline_lock"] = False
    p["cloned_from_profile_id"] = None
    p["stature_ft_in"] = stature_ft_in
    p["stature_m"] = stature_m
    p["skin_hex"] = skin_hex
    p["finish"] = finish
    p["roughness"] = roughness
    p["clearcoat"] = clearcoat

    v1 = dict(p["variants_36morph"]["V1_Athletic_Continuous"])
    v1.update(b36_overrides)
    p["variants_36morph"] = {
        "V1_Athletic_Continuous": {k: round(v, 3) for k, v in v1.items()},
        "V2_Soft_Foldable": {k: round(v * 0.90, 3) for k, v in v1.items()},
        "V3_Extreme_Hyper": {k: round(min(1.0, v * 1.12), 3) for k, v in v1.items()},
        "V4_Grounded_Everyday": {k: round(v * 0.82, 3) for k, v in v1.items()},
    }
    whr = round(waist_mm / max(1.0, hip_mm), 3)
    p["millimeter_anthropometry_v1"] = {
        "stature_mm": round(stature_m * 1000.0, 1),
        "inseam_crotch_height_mm": inseam_mm,
        "biacromial_shoulder_width_mm": round(stature_m * 228.0, 1),
        "neck_circumference_mm": round(stature_m * 186.0, 1),
        "bust_circumference_mm": bust_mm,
        "underbust_rib_circumference_mm": ub_mm,
        "bust_over_underbust_delta_mm": round(bust_mm - ub_mm, 1),
        "bust_anterior_projection_mm": nip_tuple[0] + (52.7 if "I10" in tier else (73.2 if "I30" in tier else 62.0)),
        "intermammary_distance_imd_mm": round(32.0 - poles_tuple[3] * 24.0 + 195.0, 1),
        "inframammary_fold_crease_radius_mm": 4.8,
        "waist_circumference_mm": waist_mm,
        "iliac_high_hip_width_mm": round(hip_mm * 0.326, 1),
        "hip_gluteal_circumference_mm": hip_mm,
        "waist_to_hip_ratio": whr,
        "mons_local_relief_mm_dec04": mons_mm,
        "mons_clinical_projection_mm": round(40.5 + mons_mm, 1),
        "gluteal_cleft_depth_mm": 24.5,
        "thigh_root_circumference_mm": thigh_mm,
        "calf_circumference_mm": calf_mm,
        "ankle_circumference_mm": round(calf_mm * 0.435, 1),
    }
    return apply_bespoke_to_profile(p, dict(
        mass_kg=mass_kg, build=build, tier=tier, nip=nip_tuple, poles=poles_tuple,
        jiggle=jiggle_mult, zones=zones_dict, d_combo=d_combo, d_alt=None,
        piercings=piercings, tattoos=tattoos, pigment_lbl=pigment_lbl
    ))

# #22: The 22nd Human Coven Character — Slot 21 Cheng Shi (1801 Red Flag Fleet Admiral, SSOT_164B Row 21)
new_profiles.append(mint_distinct_profile(
    profile_id="SLOT-21-CHENG-SHI", slot_code="21", slug="21-cheng-shi",
    display_name="21 Cheng Shi (1801 Red Flag Fleet Admiral)", cohort_group="COVEN_21",
    stature_ft_in="5'6\"", stature_m=1.6764, skin_hex="#C9A489", finish="satin", roughness=0.40, clearcoat=0.22,
    mass_kg=60.0, build="5'6\" Compact martial maritime commander (Era-05B 1801-1810 Qing Magua / Red Flag Fleet)",
    bust_mm=968.0, ub_mm=716.0, waist_mm=690.0, hip_mm=1164.0, thigh_mm=668.0, calf_mm=374.0, inseam_mm=768.0, mons_mm=8.9,
    b36_overrides={"M03":0.76, "M09":0.68, "M12":0.70, "M14":0.68, "M15":0.78, "M18":0.84, "M19":0.76, "M30":0.68},
    tier="I20_CANONICAL_664CC", nip_tuple=(10.4, 10.2, 37.0, 2.0, 0.48), poles_tuple=(0.52, 0.36, 0.44, 0.42),
    jiggle_mult=0.88, zones_dict={"bust":0.88, "glute":0.94, "thigh":0.88, "belly":0.60, "limb":0.60},
    d_combo=("D1", "E1", "F5", "M35_1"), piercings=[], tattoos=[], pigment_lbl="warm tea-rose +12%"
))

# #23..#31: All 9 Real Verified Dec 24 Agentify Run 15 GP24 Cohort Characters (MASTER_9CHAR_AGENTIFY_0_TO_E_LEDGER_2026-12-24.json)
GP24_SPECS = [
    dict(
        profile_id="AGENTIFY-GP24-01-ALEXANDRA-ROSE", slot_code="23", slug="23-alexandra-rose",
        display_name="23 Alexandra Rose (GP24-01 Editorial)", cohort_group="AGENTIFY_COHORT",
        stature_ft_in="5'10\"", stature_m=1.7780, skin_hex="#F2D6C9", finish="satin", roughness=0.41, clearcoat=0.23,
        mass_kg=61.5, build="5'10\" Tall slender fashion-editorial silhouette (Age 26)",
        bust_mm=996.0, ub_mm=734.0, waist_mm=688.0, hip_mm=1202.0, thigh_mm=682.0, calf_mm=381.0, inseam_mm=836.0, mons_mm=8.9,
        b36_overrides={"M01":0.86, "M09":0.70, "M15":0.84, "M18":0.88, "M25":0.64},
        tier="I20_CANONICAL_664CC", nip_tuple=(10.6, 10.4, 37.8, 2.0, 0.40), poles_tuple=(0.54, 0.38, 0.44, 0.44),
        jiggle_mult=0.95, zones_dict={"bust":0.95, "glute":1.00, "thigh":0.92, "belly":0.64, "limb":0.62},
        d_combo=("D2", "E2", "F1", "M35_1"), piercings=[], tattoos=[], pigment_lbl="soft rose +9%"
    ),
    dict(
        profile_id="AGENTIFY-GP24-02-MARLOWE-VANCE", slot_code="24", slug="24-marlowe-vance",
        display_name="24 Marlowe Vance (GP24-02 Auburn Boho)", cohort_group="AGENTIFY_COHORT",
        stature_ft_in="5'7\"", stature_m=1.7018, skin_hex="#F0CEBE", finish="satin", roughness=0.43, clearcoat=0.20,
        mass_kg=59.0, build="5'7\" Natural boho-curvy auburn build (Age 25)",
        bust_mm=978.0, ub_mm=718.0, waist_mm=692.0, hip_mm=1178.0, thigh_mm=670.0, calf_mm=374.0, inseam_mm=786.0, mons_mm=9.0,
        b36_overrides={"M09":0.72, "M15":0.78, "M16":0.68, "M18":0.86, "M19":0.78},
        tier="I20_CANONICAL_664CC", nip_tuple=(11.0, 10.6, 38.2, 2.2, 0.45), poles_tuple=(0.50, 0.44, 0.44, 0.42),
        jiggle_mult=1.04, zones_dict={"bust":1.04, "glute":1.08, "thigh":1.02, "belly":0.74, "limb":0.70},
        d_combo=("D2", "E3", "F2", "M35_2"), piercings=[], tattoos=[], pigment_lbl="warm apricot +11%"
    ),
    dict(
        profile_id="AGENTIFY-GP24-03-SERAPHINA-VALE", slot_code="25", slug="25-seraphina-vale",
        display_name="25 Seraphina Vale (GP24-03 Gothic Chanteuse)", cohort_group="AGENTIFY_COHORT",
        stature_ft_in="5'8\"", stature_m=1.7272, skin_hex="#F5E6E0", finish="satin", roughness=0.39, clearcoat=0.25,
        mass_kg=62.5, build="5'8\" Lush hourglass gothic ringlet chanteuse (Age 28)",
        bust_mm=1038.0, ub_mm=728.0, waist_mm=686.0, hip_mm=1228.0, thigh_mm=696.0, calf_mm=382.0, inseam_mm=798.0, mons_mm=9.1,
        b36_overrides={"M01":0.90, "M09":0.86, "M10":0.84, "M15":0.92, "M18":0.94, "M19":0.84},
        tier="I30_HIGH_GLAM_810CC", nip_tuple=(12.4, 12.0, 43.2, 2.5, 0.50), poles_tuple=(0.60, 0.44, 0.44, 0.52),
        jiggle_mult=1.14, zones_dict={"bust":1.16, "glute":1.18, "thigh":1.10, "belly":0.78, "limb":0.74},
        d_combo=("D4", "E2", "F3", "M35_5"), piercings=[], tattoos=[], pigment_lbl="dusty rose-crimson +14%"
    ),
    dict(
        profile_id="AGENTIFY-GP24-04-CELESTE-MOREAU", slot_code="26", slug="26-celeste-moreau",
        display_name="26 Celeste Moreau (GP24-04 Ribbon Archivist)", cohort_group="AGENTIFY_COHORT",
        stature_ft_in="5'9\"", stature_m=1.7526, skin_hex="#6E432B", finish="satin", roughness=0.41, clearcoat=0.23,
        mass_kg=62.0, build="5'9\" Poised deep-espresso olive-ribbon archivist (Age 27)",
        bust_mm=986.0, ub_mm=730.0, waist_mm=694.0, hip_mm=1196.0, thigh_mm=684.0, calf_mm=382.0, inseam_mm=814.0, mons_mm=9.0,
        b36_overrides={"M09":0.71, "M15":0.80, "M18":0.87, "M19":0.79},
        tier="I20_CANONICAL_664CC", nip_tuple=(11.2, 11.0, 40.2, 2.3, 0.58), poles_tuple=(0.52, 0.40, 0.42, 0.44),
        jiggle_mult=0.98, zones_dict={"bust":0.98, "glute":1.04, "thigh":0.98, "belly":0.68, "limb":0.66},
        d_combo=("D2", "E2", "F2", "M35_1"), piercings=[], tattoos=[], pigment_lbl="deep espresso-rose +16%"
    ),
    dict(
        profile_id="AGENTIFY-GP24-05-TESSA-KERR", slot_code="27", slug="27-tessa-kerr",
        display_name="27 Tessa Kerr (GP24-05 Orange Utility)", cohort_group="AGENTIFY_COHORT",
        stature_ft_in="5'6\"", stature_m=1.6764, skin_hex="#DFB499", finish="satin", roughness=0.44, clearcoat=0.18,
        mass_kg=59.5, build="5'6\" Taut athletic blonde shop-mechanic build (Age 25)",
        bust_mm=964.0, ub_mm=722.0, waist_mm=688.0, hip_mm=1166.0, thigh_mm=672.0, calf_mm=378.0, inseam_mm=768.0, mons_mm=8.8,
        b36_overrides={"M03":0.78, "M04":0.80, "M09":0.60, "M14":0.74, "M15":0.76, "M18":0.82},
        tier="I10_SUBTLE_530CC", nip_tuple=(9.9, 9.6, 34.4, 1.7, 0.44), poles_tuple=(0.50, 0.32, 0.46, 0.38),
        jiggle_mult=0.85, zones_dict={"bust":0.84, "glute":0.92, "thigh":0.86, "belly":0.58, "limb":0.58},
        d_combo=("D1", "E1", "F1", "M35_1"), piercings=[], tattoos=[], pigment_lbl="warm honey-peach +10%"
    ),
    dict(
        profile_id="AGENTIFY-GP24-06-CLAIRE-SOLIS", slot_code="28", slug="28-claire-solis",
        display_name="28 Claire Solis (GP24-06 Sunlit Brunette)", cohort_group="AGENTIFY_COHORT",
        stature_ft_in="5'7\"", stature_m=1.7018, skin_hex="#D9A78A", finish="satin", roughness=0.42, clearcoat=0.22,
        mass_kg=58.0, build="5'7\" Balanced sunlit olive-tan minimalist (Age 26)",
        bust_mm=968.0, ub_mm=714.0, waist_mm=684.0, hip_mm=1168.0, thigh_mm=666.0, calf_mm=374.0, inseam_mm=788.0, mons_mm=8.9,
        b36_overrides={"M09":0.68, "M15":0.80, "M18":0.84, "M19":0.74},
        tier="I20_CANONICAL_664CC", nip_tuple=(10.5, 10.2, 36.8, 2.0, 0.48), poles_tuple=(0.50, 0.38, 0.42, 0.42),
        jiggle_mult=0.94, zones_dict={"bust":0.94, "glute":0.98, "thigh":0.92, "belly":0.66, "limb":0.64},
        d_combo=("D5", "E2", "F1", "M35_1"), piercings=[], tattoos=[], pigment_lbl="warm amber-rose +12%"
    ),
    dict(
        profile_id="AGENTIFY-GP24-07-MORGANA-THORNE", slot_code="29", slug="29-morgana-thorne",
        display_name="29 Morgana Thorne (GP24-07 Raven Castle Rider)", cohort_group="AGENTIFY_COHORT",
        stature_ft_in="5'10\"", stature_m=1.7780, skin_hex="#D4A992", finish="satin", roughness=0.41, clearcoat=0.22,
        mass_kg=65.0, build="5'10\" Tall equestrian gothic outrider thighs & glutes (Age 29)",
        bust_mm=1014.0, ub_mm=748.0, waist_mm=706.0, hip_mm=1228.0, thigh_mm=704.0, calf_mm=394.0, inseam_mm=832.0, mons_mm=9.0,
        b36_overrides={"M03":0.80, "M09":0.74, "M15":0.84, "M18":0.90, "M19":0.82, "M25":0.74, "M27":0.76},
        tier="I20_CANONICAL_664CC", nip_tuple=(11.4, 11.1, 40.0, 2.3, 0.50), poles_tuple=(0.56, 0.38, 0.46, 0.44),
        jiggle_mult=0.93, zones_dict={"bust":0.94, "glute":1.04, "thigh":0.96, "belly":0.62, "limb":0.62},
        d_combo=("D3", "E4", "F5", "M35_6"), piercings=[], tattoos=[], pigment_lbl="cool berry-taupe +13%"
    ),
    dict(
        profile_id="AGENTIFY-GP24-08-NYX-CALDER", slot_code="30", slug="30-nyx-calder",
        display_name="30 Nyx Calder (GP24-08 Shark-Mesh Neon Biker)", cohort_group="AGENTIFY_COHORT",
        stature_ft_in="5'8\"", stature_m=1.7272, skin_hex="#C9997E", finish="satin", roughness=0.42, clearcoat=0.22,
        mass_kg=62.5, build="5'8\" Toned athletic cyber-biker core & shoulders (Age 27)",
        bust_mm=986.0, ub_mm=738.0, waist_mm=696.0, hip_mm=1192.0, thigh_mm=688.0, calf_mm=386.0, inseam_mm=798.0, mons_mm=8.9,
        b36_overrides={"M03":0.82, "M09":0.62, "M14":0.78, "M15":0.82, "M18":0.86, "M27":0.74},
        tier="I10_SUBTLE_530CC", nip_tuple=(10.0, 9.9, 34.8, 1.7, 0.48), poles_tuple=(0.50, 0.32, 0.48, 0.38),
        jiggle_mult=0.86, zones_dict={"bust":0.85, "glute":0.94, "thigh":0.88, "belly":0.58, "limb":0.58},
        d_combo=("D1", "E1", "F5", "M35_1"), piercings=[], tattoos=[], pigment_lbl="muted bronze-rose +12%"
    ),
    dict(
        profile_id="AGENTIFY-GP24-09-SIENNA-BELLAMY", slot_code="31", slug="31-sienna-bellamy",
        display_name="31 Sienna Bellamy (GP24-09 Honey Coastal)", cohort_group="AGENTIFY_COHORT",
        stature_ft_in="5'6.5\"", stature_m=1.6891, skin_hex="#F3D8C8", finish="satin", roughness=0.40, clearcoat=0.24,
        mass_kg=57.5, build="5'6.5\" Lithe honey-understreak coastal dancer-muse (Age 25)",
        bust_mm=962.0, ub_mm=706.0, waist_mm=678.0, hip_mm=1164.0, thigh_mm=662.0, calf_mm=372.0, inseam_mm=782.0, mons_mm=8.9,
        b36_overrides={"M09":0.69, "M15":0.84, "M18":0.86, "M19":0.78, "M31":0.80},
        tier="I20_CANONICAL_664CC", nip_tuple=(10.4, 10.1, 36.2, 2.0, 0.40), poles_tuple=(0.52, 0.40, 0.44, 0.44),
        jiggle_mult=1.02, zones_dict={"bust":1.02, "glute":1.06, "thigh":1.00, "belly":0.70, "limb":0.66},
        d_combo=("D2", "E2", "F2", "M35_1"), piercings=[], tattoos=[], pigment_lbl="soft peach-pink +10%"
    ),
]
for gs in GP24_SPECS:
    new_profiles.append(mint_distinct_profile(**gs))

reg_v2 = {
    "schema": "hb-characters-registry-n50/v2",
    "edition": "Edition 10 (Wave 6.5 — 31 Bespoke Human Baselines: 22 Coven Human + 9 Verified Run-15 GP24 + Cloudflare Zero-Redeploy Vault)",
    "updated_at": "2026-12-25T07:10:00Z",
    "dec06_non_merge_isolated": True,
    "total_builtin_profiles": len(new_profiles),
    "coven_human_count": 22,
    "agentify_gp24_count": 9,
    "supports_unlimited_json_profiles": True,
    "profiles": new_profiles,
}

reg_json_str = json.dumps(reg_v2, indent=2)
(SITE / "data/characters_registry.json").write_text(reg_json_str, encoding="utf-8")
(OUT / "HYPER_BARBIES_WAVE6_5_CHARACTERS_REGISTRY_31_BESPOKE_v2.json").write_text(reg_json_str, encoding="utf-8")
(SITE / "assets/hb_characters_registry.js").write_text(
    "// Wave 6.5 / Edition 10 — 31 Differentiated Built-In Human Profiles (22 Coven + 9 GP24)\nwindow.HB_CHARACTERS_REGISTRY = " + reg_json_str + ";\n",
    encoding="utf-8"
)

# Verify uniqueness across all 31 profiles!
unique_sb_tuples = len({
    (
        p["overlay_slot_b_policy"]["defaultTier"],
        p["overlay_slot_b_policy"]["breast_overlay_mm_spec"]["nipple_projection_mm"],
        p["overlay_slot_b_policy"]["breast_overlay_mm_spec"]["areola_diameter_mm"],
        p["overlay_slot_b_policy"]["adiposeJiggleMultiplier"],
    )
    for p in new_profiles
})
print(f"Compiled {len(new_profiles)} built-in profiles (22 Coven Human + 9 Real GP24); unique Slot B millimeter tuples: {unique_sb_tuples}/31!")


# ==============================================================================
# PART 2: UPGRADE hb_modular_overlays_and_jiggle.js WITH LOCOMOTION GAITS & 5-ZONE MULTI-BODY JIGGLE
# ==============================================================================
js_eng_path = INTER / "build_wave6_js_engines.py"
js_eng = js_eng_path.read_text(encoding="utf-8")

# Inject Gait Synthesizer + 5-Zone Multi-Body Adipose Soft-Tissue Solver (Breasts, Glutes, Thighs, Lower Belly, Upper Arms/Calves)
old_spring_state = """      springBonePolicy: "CLOTHING_GATED", // CLOTHING_GATED | INSPECT_ONLY | ALWAYS_ON
      forceStaticEquilibrium: false,
      piercingsActive: [],
      tattoosActive: []
    };

    // SpringBone harmonic state (meters) for Left & Right breast secondary bones
    const spring = {
      posL: [0, 0, 0], velL: [0, 0, 0],
      posR: [0, 0, 0], velR: [0, 0, 0],
      prevRoot: [0, 0, 0],
      initialized: false
    };"""

new_spring_state = """      springBonePolicy: "CLOTHING_GATED", // CLOTHING_GATED | INSPECT_ONLY | ALWAYS_ON
      gaitMode: "IDLE", // IDLE | WALK_1_2HZ | RUN_2_5HZ | TOE_TOUCH_HINGE | HIP_SWAY_LOOP
      gaitPhase: 0.0,
      adiposeMultiplier: 1.0,
      zoneMultipliers: { bust: 1.0, glute: 1.05, thigh: 0.95, belly: 0.68, limb: 0.65 },
      multiZoneJiggleEnabled: true,
      forceStaticEquilibrium: false,
      piercingsActive: [],
      tattoosActive: []
    };

    // Multi-Zone Adipose Soft-Tissue Harmonic State (meters):
    // 1. Breasts (L/R), 2. Glutes (L/R), 3. Medial/Posterior Thighs (L/R), 4. Lower Belly, 5. Triceps/Calves
    const spring = {
      posL: [0, 0, 0], velL: [0, 0, 0],
      posR: [0, 0, 0], velR: [0, 0, 0],
      gluteL: [0, 0, 0], gluteVelL: [0, 0, 0],
      gluteR: [0, 0, 0], gluteVelR: [0, 0, 0],
      thighL: [0, 0, 0], thighVelL: [0, 0, 0],
      thighR: [0, 0, 0], thighVelR: [0, 0, 0],
      belly: [0, 0, 0], bellyVel: [0, 0, 0],
      limb: [0, 0, 0], limbVel: [0, 0, 0],
      rootBobY: 0,
      prevRootVelY: 0
    };"""

old_trigger_and_step = """    function triggerJiggleImpulse(ampMm) {
      if (state.frozenLock) return;
      const a = ((ampMm || 9.0) / 1000.0);
      spring.velL[1] += a * 5.2;
      spring.velL[2] += a * 3.0;
      spring.velR[1] += a * 4.8;
      spring.velR[2] += a * 2.8;
    }

    function stepSpringBones(dt) {
      const clothed = state.garmentId !== "NONE";
      const polMap = sB.springBonePolicies || {};
      const polObj = polMap[state.springBonePolicy] || polMap.CLOTHING_GATED;
      const cfg = clothed ? polObj.clothed : polObj.bare;

      if (state.forceStaticEquilibrium || state.frozenLock || cfg.maxExcursionMm <= 0.001) {
        spring.posL[0] = spring.posL[1] = spring.posL[2] = 0;
        spring.velL[0] = spring.velL[1] = spring.velL[2] = 0;
        spring.posR[0] = spring.posR[1] = spring.posR[2] = 0;
        spring.velR[0] = spring.velR[1] = spring.velR[2] = 0;
        return 0;
      }

      const cdt = Math.min(0.033, Math.max(0.004, dt || 0.016));
      const k = 38.0 + cfg.stiffness * 135.0; // spring constant
      const damp = 4.5 + cfg.dragForce * 16.0;
      const maxM = (cfg.maxExcursionMm || 12.0) / 1000.0;

      for (const [pos, vel] of [[spring.posL, spring.velL], [spring.posR, spring.velR]]) {
        for (let ax = 0; ax < 3; ax++) {
          const acc = -k * pos[ax] - damp * vel[ax];
          vel[ax] += acc * cdt;
          pos[ax] += vel[ax] * cdt;
        }
        const mag = Math.hypot(pos[0], pos[1], pos[2]);
        if (mag > maxM) {
          const sc = maxM / mag;
          pos[0] *= sc; pos[1] *= sc; pos[2] *= sc;
        }
      }
      return Math.hypot(spring.posL[0], spring.posL[1], spring.posL[2]) * 1000.0;
    }

    function applySpringBoneToWorkPos() {
      human.workPos.set(posedBaseBuf);
      const magL = Math.hypot(spring.posL[0], spring.posL[1], spring.posL[2]);
      const magR = Math.hypot(spring.posR[0], spring.posR[1], spring.posR[2]);
      if (magL < 1e-5 && magR < 1e-5) return;

      const H = human.getStats().statureM || 1.7526;
      const sc = H / 1.7526;
      const apLx = 0.1128 * sc, apLy = 1.2743 * sc, apLz = 0.1741 * sc;
      const apRx = -0.1128 * sc, apRy = 1.2743 * sc, apRz = 0.1741 * sc;
      const rad = 0.098 * sc;

      for (let i = 0; i < 13380; i++) {
        const p3 = i * 3;
        const x = posedBaseBuf[p3], y = posedBaseBuf[p3 + 1], z = posedBaseBuf[p3 + 2];
        if (z < 0.04 * sc || y < 1.12 * sc || y > 1.42 * sc) continue;
        if (x >= 0) {
          const d = Math.hypot(x - apLx, y - apLy, (z - apLz) * 0.7) / rad;
          if (d < 1.0) {
            const u = 1.0 - d;
            const w = (u * u * u * u) * (4.0 * d + 1.0);
            human.workPos[p3] += spring.posL[0] * w;
            human.workPos[p3 + 1] += spring.posL[1] * w;
            human.workPos[p3 + 2] += spring.posL[2] * w;
          }
        } else {
          const d = Math.hypot(x - apRx, y - apRy, (z - apRz) * 0.7) / rad;
          if (d < 1.0) {
            const u = 1.0 - d;
            const w = (u * u * u * u) * (4.0 * d + 1.0);
            human.workPos[p3] += spring.posR[0] * w;
            human.workPos[p3 + 1] += spring.posR[1] * w;
            human.workPos[p3 + 2] += spring.posR[2] * w;
          }
        }
      }
      human.posAttr.needsUpdate = true;
    }"""

new_trigger_and_step = """    function triggerJiggleImpulse(ampMm) {
      if (state.frozenLock) return;
      const a = ((ampMm || 9.0) / 1000.0) * (state.adiposeMultiplier || 1.0);
      const zm = state.zoneMultipliers || { bust: 1, glute: 1, thigh: 0.9, belly: 0.7, limb: 0.6 };
      spring.velL[1] += a * 5.2 * (zm.bust || 1);
      spring.velL[2] += a * 3.0 * (zm.bust || 1);
      spring.velR[1] += a * 4.8 * (zm.bust || 1);
      spring.velR[2] += a * 2.8 * (zm.bust || 1);
      if (state.multiZoneJiggleEnabled) {
        spring.gluteVelL[1] += a * 4.4 * (zm.glute || 1);
        spring.gluteVelL[2] -= a * 2.6 * (zm.glute || 1);
        spring.gluteVelR[1] += a * 4.2 * (zm.glute || 1);
        spring.gluteVelR[2] -= a * 2.5 * (zm.glute || 1);
        spring.thighVelL[0] += a * 2.5 * (zm.thigh || 0.9);
        spring.thighVelL[1] += a * 2.8 * (zm.thigh || 0.9);
        spring.thighVelR[0] -= a * 2.5 * (zm.thigh || 0.9);
        spring.thighVelR[1] += a * 2.8 * (zm.thigh || 0.9);
        spring.bellyVel[1] += a * 2.2 * (zm.belly || 0.7);
        spring.bellyVel[2] += a * 1.9 * (zm.belly || 0.7);
        spring.limbVel[1] += a * 2.0 * (zm.limb || 0.6);
      }
    }

    // Evaluate kinematic gait pose + inertial forcing vector [ax, ay, az] (m/s^2)
    function evaluateLocomotionGait(dt) {
      if (state.gaitMode === "IDLE" || state.forceStaticEquilibrium || state.frozenLock) {
        spring.rootBobY = 0;
        return null;
      }
      const cdt = Math.min(0.04, Math.max(0.004, dt || 0.016));
      let freqHz = 1.25;
      if (state.gaitMode === "RUN_2_5HZ") freqHz = 2.45;
      else if (state.gaitMode === "TOE_TOUCH_HINGE") freqHz = 0.55;
      else if (state.gaitMode === "HIP_SWAY_LOOP") freqHz = 0.95;

      state.gaitPhase = (state.gaitPhase + cdt * freqHz * Math.PI * 2.0) % (Math.PI * 2.0);
      const ph = state.gaitPhase;
      const s1 = Math.sin(ph), c1 = Math.cos(ph), s2 = Math.sin(ph * 2.0), c2 = Math.cos(ph * 2.0);

      if (state.gaitMode === "WALK_1_2HZ") {
        spring.rootBobY = 0.016 * s2;
        return {
          pose: { id: "GAIT_WALK", armL: -18 + 16 * s1, armR: -18 - 16 * s1, elbowL: 16 + 10 * Math.max(0, s1), elbowR: 16 + 10 * Math.max(0, -s1), twist: 9 * s1, headYaw: -3 * s1, hipStride: 22 * s1, hipSpread: 4, kneeL: Math.max(0, -28 * s1), kneeR: Math.max(0, 28 * s1), heel: 12 },
          accelL: [0.6 * c1, -3.6 * s2, 1.4 * c1],
          accelR: [-0.6 * c1, -3.6 * s2, -1.4 * c1],
          heelShockL: Math.max(0, c1) * 3.8,
          heelShockR: Math.max(0, -c1) * 3.8
        };
      }
      if (state.gaitMode === "RUN_2_5HZ") {
        spring.rootBobY = 0.036 * s2;
        return {
          pose: { id: "GAIT_RUN", armL: -10 + 34 * s1, armR: -10 - 34 * s1, elbowL: 68, elbowR: 68, twist: 14 * s1, headYaw: -4 * s1, hipStride: 34 * s1, hipSpread: 5, kneeL: 14 + Math.max(0, -48 * s1), kneeR: 14 + Math.max(0, 48 * s1), heel: 22 },
          accelL: [1.5 * c1, -9.8 * s2, 3.4 * c1],
          accelR: [-1.5 * c1, -9.8 * s2, -3.4 * c1],
          heelShockL: Math.max(0, c1) * 8.5,
          heelShockR: Math.max(0, -c1) * 8.5
        };
      }
      if (state.gaitMode === "TOE_TOUCH_HINGE") {
        const bend = 0.5 - 0.5 * c1; // 0 -> 1 -> 0 smooth toe-touch hinge!
        spring.rootBobY = -0.025 * bend;
        return {
          pose: { id: "GAIT_TOE_TOUCH", armL: -20 + 75 * bend, armR: -20 + 75 * bend, elbowL: 8, elbowR: 8, twist: 4 * s1, headYaw: 0, hipStride: -18 * bend, hipSpread: 10, kneeL: 8 * bend, kneeR: 8 * bend, heel: 0 },
          torsoPitchDeg: 68.0 * bend,
          accelL: [0.2 * s1, -4.2 * c1, 4.8 * bend],
          accelR: [-0.2 * s1, -4.2 * c1, 4.8 * bend],
          heelShockL: Math.abs(s1) * 2.6,
          heelShockR: Math.abs(s1) * 2.6
        };
      }
      // HIP_SWAY_LOOP
      spring.rootBobY = 0.008 * s2;
      return {
        pose: { id: "GAIT_HIP_SWAY", armL: -16 + 6 * s1, armR: -16 - 6 * s1, elbowL: 24, elbowR: 24, twist: 16 * s1, headYaw: -7 * s1, hipStride: 5 * c1, hipSpread: 11 + 5 * Math.abs(s1), kneeL: Math.max(0, 12 * s1), kneeR: Math.max(0, -12 * s1), heel: 18 },
        accelL: [2.8 * s1, -2.4 * s2, 1.1 * c1],
        accelR: [2.8 * s1, -2.4 * s2, -1.1 * c1],
        heelShockL: Math.max(0, s1) * 3.2,
        heelShockR: Math.max(0, -s1) * 3.2
      };
    }

    function zeroAllSprings() {
      for (const k of ["posL","velL","posR","velR","gluteL","gluteVelL","gluteR","gluteVelR","thighL","thighVelL","thighR","thighVelR","belly","bellyVel","limb","limbVel"]) {
        spring[k][0] = spring[k][1] = spring[k][2] = 0;
      }
      spring.rootBobY = 0;
    }

    function stepZoneOscillator(pos, vel, extAcc, k, damp, maxM, cdt) {
      for (let ax = 0; ax < 3; ax++) {
        const acc = (extAcc ? extAcc[ax] : 0) - k * pos[ax] - damp * vel[ax];
        vel[ax] += acc * cdt;
        pos[ax] += vel[ax] * cdt;
      }
      const mag = Math.hypot(pos[0], pos[1], pos[2]);
      if (mag > maxM) {
        const sc = maxM / mag;
        pos[0] *= sc; pos[1] *= sc; pos[2] *= sc;
      }
      return mag * 1000.0;
    }

    function stepSpringBones(dt, gaitDrive) {
      const clothed = state.garmentId !== "NONE";
      const polMap = sB.springBonePolicies || {};
      const polObj = polMap[state.springBonePolicy] || polMap.CLOTHING_GATED;
      const cfg = clothed ? polObj.clothed : polObj.bare;

      if (state.forceStaticEquilibrium || state.frozenLock || cfg.maxExcursionMm <= 0.001) {
        zeroAllSprings();
        return { bustMm: 0, gluteMm: 0, thighMm: 0, bellyMm: 0 };
      }

      const cdt = Math.min(0.033, Math.max(0.004, dt || 0.016));
      const mult = Math.max(0.2, state.adiposeMultiplier || 1.0);
      const zm = state.zoneMultipliers || { bust: 1, glute: 1, thigh: 0.9, belly: 0.7, limb: 0.6 };

      const kBust = 38.0 + cfg.stiffness * 135.0;
      const dBust = 4.5 + cfg.dragForce * 16.0;
      const maxBustM = ((cfg.maxExcursionMm || 12.0) / 1000.0);

      const fBustL = gaitDrive ? gaitDrive.accelL.map((v) => v * 0.16 * mult * (zm.bust || 1)) : [0, 0, 0];
      const fBustR = gaitDrive ? gaitDrive.accelR.map((v) => v * 0.16 * mult * (zm.bust || 1)) : [0, 0, 0];
      const bustMm = Math.max(
        stepZoneOscillator(spring.posL, spring.velL, fBustL, kBust, dBust, maxBustM, cdt),
        stepZoneOscillator(spring.posR, spring.velR, fBustR, kBust, dBust, maxBustM, cdt)
      );

      let gluteMm = 0, thighMm = 0, bellyMm = 0;
      if (state.multiZoneJiggleEnabled) {
        // Glutes have slightly higher tissue density/frequency than breasts and respond strongly to heel-strike shockwaves!
        const clothGluteDamp = (state.garmentId === "G3_BANDEAU_BOYSHORTS") ? 0.55 : 0.88;
        const maxGluteM = (clothed ? 0.0055 : 0.0105) * clothGluteDamp;
        const shockL = gaitDrive ? gaitDrive.heelShockL * 0.14 * mult * (zm.glute || 1) : 0;
        const shockR = gaitDrive ? gaitDrive.heelShockR * 0.14 * mult * (zm.glute || 1) : 0;
        gluteMm = Math.max(
          stepZoneOscillator(spring.gluteL, spring.gluteVelL, [0.15 * shockL, -shockL, -0.55 * shockL], kBust * 1.18, dBust * 1.05, maxGluteM, cdt),
          stepZoneOscillator(spring.gluteR, spring.gluteVelR, [-0.15 * shockR, -shockR, -0.55 * shockR], kBust * 1.18, dBust * 1.05, maxGluteM, cdt)
        );

        // Medial & posterior thighs remain exposed under G2/G3 high-leg/boyshort hems!
        const maxThighM = 0.0075;
        const fThL = gaitDrive ? [0.22 * shockL, -0.45 * shockL, -0.35 * shockL] : [0, 0, 0];
        const fThR = gaitDrive ? [-0.22 * shockR, -0.45 * shockR, -0.35 * shockR] : [0, 0, 0];
        thighMm = Math.max(
          stepZoneOscillator(spring.thighL, spring.thighVelL, fThL, kBust * 1.35, dBust * 1.15, maxThighM, cdt),
          stepZoneOscillator(spring.thighR, spring.thighVelR, fThR, kBust * 1.35, dBust * 1.15, maxThighM, cdt)
        );

        // Lower belly & limb subtle adipose compliance
        const fBelly = gaitDrive ? [0, fBustL[1] * 0.45, Math.abs(fBustL[2]) * 0.38] : [0, 0, 0];
        bellyMm = stepZoneOscillator(spring.belly, spring.bellyVel, fBelly, kBust * 1.45, dBust * 1.25, clothed ? 0.003 : 0.0055, cdt);
        stepZoneOscillator(spring.limb, spring.limbVel, [0, fBustL[1] * 0.35, 0], kBust * 1.55, dBust * 1.30, 0.004, cdt);
      } else {
        for (const k of ["gluteL","gluteVelL","gluteR","gluteVelR","thighL","thighVelL","thighR","thighVelR","belly","bellyVel","limb","limbVel"]) {
          spring[k][0] = spring[k][1] = spring[k][2] = 0;
        }
      }
      return { bustMm, gluteMm, thighMm, bellyMm };
    }

    function applySpringBoneToWorkPos(torsoPitchDeg) {
      human.workPos.set(posedBaseBuf);
      const H = human.getStats().statureM || 1.7526;
      const sc = H / 1.7526;
      const rp = human.morphedRestPos;

      // Optional forward hip-hinge torso pitch for TOE_TOUCH_HINGE gait!
      if (torsoPitchDeg && Math.abs(torsoPitchDeg) > 0.1) {
        const radP = (torsoPitchDeg * Math.PI) / 180.0;
        const cp = Math.cos(radP), sp = Math.sin(radP);
        const hipY = 0.53 * H;
        for (let i = 0; i < human.workPos.length / 3; i++) {
          const ry = rp[i * 3 + 1];
          if (ry > 0.49 * H) {
            const blend = smoothstep(0.49 * H, 0.58 * H, ry);
            const p3 = i * 3;
            const dy = human.workPos[p3 + 1] - hipY;
            const dz = human.workPos[p3 + 2];
            const ny = hipY + (dy * cp - dz * sp);
            const nz = dy * sp + dz * cp;
            human.workPos[p3 + 1] = human.workPos[p3 + 1] * (1 - blend) + ny * blend;
            human.workPos[p3 + 2] = human.workPos[p3 + 2] * (1 - blend) + nz * blend;
          }
        }
      }

      const magBust = Math.max(Math.hypot(...spring.posL), Math.hypot(...spring.posR));
      const magGlute = Math.max(Math.hypot(...spring.gluteL), Math.hypot(...spring.gluteR));
      const magThigh = Math.max(Math.hypot(...spring.thighL), Math.hypot(...spring.thighR));
      const magBelly = Math.hypot(...spring.belly);
      const magLimb = Math.hypot(...spring.limb);
      const bobY = spring.rootBobY || 0;

      if (magBust < 1e-5 && magGlute < 1e-5 && magThigh < 1e-5 && magBelly < 1e-5 && Math.abs(bobY) < 1e-5 && !torsoPitchDeg) return;

      const apLx = 0.1128 * sc, apLy = 1.2743 * sc, apLz = 0.1741 * sc;
      const apRx = -0.1128 * sc, apRy = 1.2743 * sc, apRz = 0.1741 * sc;
      const radBust = 0.102 * sc;

      const glLx = 0.095 * sc, glLy = 0.895 * sc, glLz = -0.118 * sc;
      const glRx = -0.095 * sc, glRy = 0.895 * sc, glRz = -0.118 * sc;
      const radGlute = 0.135 * sc;

      const thLx = 0.088 * sc, thLy = 0.720 * sc, thLz = -0.030 * sc;
      const thRx = -0.088 * sc, thRy = 0.720 * sc, thRz = -0.030 * sc;
      const radThigh = 0.145 * sc;

      const belY = 1.015 * sc, belZ = 0.125 * sc, radBelly = 0.115 * sc;

      const wendland = (d) => { const u = 1.0 - d; return (u * u * u * u) * (4.0 * d + 1.0); };

      for (let i = 0; i < human.workPos.length / 3; i++) {
        const p3 = i * 3;
        if (Math.abs(bobY) > 1e-5) {
          // Keep stance feet planted near ground while pelvis/torso bobs naturally
          const footPin = smoothstep(0.04 * H, 0.25 * H, rp[p3 + 1]);
          human.workPos[p3 + 1] += bobY * footPin;
        }
        if (i >= 13380) continue;
        // Evaluate zone weights in REST coordinates (rp) so jiggle follows posed limbs cleanly!
        const rx = rp[p3], ry = rp[p3 + 1], rz = rp[p3 + 2];

        // Zone 1: Bilateral Breasts
        if (magBust > 1e-5 && rz > 0.03 * sc && ry > 1.11 * sc && ry < 1.43 * sc && Math.abs(rx) < 0.22 * sc) {
          const d = (rx >= 0)
            ? Math.hypot(rx - apLx, ry - apLy, (rz - apLz) * 0.7) / radBust
            : Math.hypot(rx - apRx, ry - apRy, (rz - apRz) * 0.7) / radBust;
          if (d < 1.0) {
            const w = wendland(d);
            const spv = rx >= 0 ? spring.posL : spring.posR;
            human.workPos[p3] += spv[0] * w;
            human.workPos[p3 + 1] += spv[1] * w;
            human.workPos[p3 + 2] += spv[2] * w;
          }
        }

        // Zone 2: Bilateral Glutes (posterior pelvic mass)
        if (magGlute > 1e-5 && rz < 0.01 * sc && ry > 0.77 * sc && ry < 1.04 * sc && Math.abs(rx) < 0.22 * sc) {
          const d = (rx >= 0)
            ? Math.hypot(rx - glLx, ry - glLy, (rz - glLz) * 0.75) / radGlute
            : Math.hypot(rx - glRx, ry - glRy, (rz - glRz) * 0.75) / radGlute;
          if (d < 1.0) {
            const w = wendland(d);
            const spv = rx >= 0 ? spring.gluteL : spring.gluteR;
            human.workPos[p3] += spv[0] * w;
            human.workPos[p3 + 1] += spv[1] * w;
            human.workPos[p3 + 2] += spv[2] * w;
          }
        }

        // Zone 3: Medial & Posterior Thighs
        if (magThigh > 1e-5 && ry > 0.54 * sc && ry < 0.84 * sc && Math.abs(rx) < 0.21 * sc) {
          const d = (rx >= 0)
            ? Math.hypot((rx - thLx) * 1.1, (ry - thLy) * 0.75, rz - thLz) / radThigh
            : Math.hypot((rx - thRx) * 1.1, (ry - thRy) * 0.75, rz - thRz) / radThigh;
          if (d < 1.0) {
            const w = wendland(d);
            const spv = rx >= 0 ? spring.thighL : spring.thighR;
            human.workPos[p3] += spv[0] * w;
            human.workPos[p3 + 1] += spv[1] * w;
            human.workPos[p3 + 2] += spv[2] * w;
          }
        }

        // Zone 4: Lower Abdomen / Iliac Soft Cushion
        if (magBelly > 1e-5 && rz > 0.04 * sc && ry > 0.90 * sc && ry < 1.13 * sc && Math.abs(rx) < 0.13 * sc) {
          const d = Math.hypot(rx * 0.9, ry - belY, (rz - belZ) * 0.8) / radBelly;
          if (d < 1.0) {
            const w = wendland(d);
            human.workPos[p3 + 1] += spring.belly[1] * w;
            human.workPos[p3 + 2] += spring.belly[2] * w;
          }
        }

        // Zone 5: Upper Arm Triceps & Gastrocnemius Calves
        if (magLimb > 1e-5) {
          if (ry > 1.26 * sc && ry < 1.44 * sc && Math.abs(rx) > 0.19 * sc && Math.abs(rx) < 0.36 * sc) {
            human.workPos[p3 + 1] += spring.limb[1] * 0.55;
          } else if (ry > 0.24 * sc && ry < 0.44 * sc && rz < -0.02 * sc) {
            human.workPos[p3 + 1] += spring.limb[1] * 0.45;
            human.workPos[p3 + 2] -= Math.abs(spring.limb[1]) * 0.35;
          }
        }
      }
      human.posAttr.needsUpdate = true;
    }"""

old_update_call = """      // 1. Step 55-bone SpringBone physics & layer onto human.workPos
      const jiggleMm = stepSpringBones(dt || 0.016);
      applySpringBoneToWorkPos();"""

new_update_call = """      // 1. Optional Locomotion Gait Driver + 5-Zone Multi-Body Adipose Soft-Tissue Physics!
      const gaitDrive = evaluateLocomotionGait(dt || 0.016);
      if (gaitDrive && gaitDrive.pose && window.HBInterop) {
        window.HBInterop.applyArticulatedPose(human, gaitDrive.pose);
        posedBaseBuf.set(human.workPos);
      }
      const jig = stepSpringBones(dt || 0.016, gaitDrive);
      applySpringBoneToWorkPos(gaitDrive ? gaitDrive.torsoPitchDeg : 0);"""

old_update_ret = """return { jiggleExcursionMm: +jiggleMm.toFixed(2), slotBMm: getSlotBMillimeters() };"""
new_update_ret = """return {
        jiggleExcursionMm: +jig.bustMm.toFixed(2),
        multiZoneExcursionMm: {
          bust: +jig.bustMm.toFixed(2),
          glute: +jig.gluteMm.toFixed(2),
          thigh: +jig.thighMm.toFixed(2),
          belly: +jig.bellyMm.toFixed(2)
        },
        gaitMode: state.gaitMode,
        slotBMm: getSlotBMillimeters()
      };"""

assert old_spring_state in js_eng, "old_spring_state missing"
assert old_trigger_and_step in js_eng, "old_trigger_and_step missing"
assert old_update_call in js_eng, "old_update_call missing"
assert old_update_ret in js_eng, "old_update_ret missing"

js_eng = (
    js_eng
    .replace(old_spring_state, new_spring_state, 1)
    .replace(old_trigger_and_step, new_trigger_and_step, 1)
    .replace(old_update_call, new_update_call, 1)
    .replace(old_update_ret, new_update_ret, 1)
)

# ==============================================================================
# PART 3: ADD ADAPTER #10 BAY46_V3 + CLOUDFLARE ZERO-REDEPLOY PRESET VAULT CLIENT + EMAIL/RESET HELPERS
# ==============================================================================
old_d1d8_adapter_end = """      importFn: (obj) => ({
        schema: "hb-universal-character-envelope/v1",
        character: obj.character_identity || {},
        body_morphs_36: obj.namespaced_3d_morphs || {},
        overlay_slot_a_pelvic_24: obj.slot_a_pelvic_24 || {},
        overlay_slot_b_breast_12: obj.slot_b_breast_12 || {},
        rig_and_pose: obj.pose_and_coco18 || {}
      })
    }
  };"""

new_bay46_and_d1d8_end = """      importFn: (obj) => ({
        schema: "hb-universal-character-envelope/v1",
        character: obj.character_identity || {},
        body_morphs_36: obj.namespaced_3d_morphs || {},
        overlay_slot_a_pelvic_24: obj.slot_a_pelvic_24 || {},
        overlay_slot_b_breast_12: obj.slot_b_breast_12 || {},
        rig_and_pose: obj.pose_and_coco18 || {}
      })
    },
    BAY46_V3: {
      id: "BAY46_V3",
      label: "Original Bay 46 Breast CAD Spec (bay46.morphometry.cad.v3.json)",
      ext: ".bay46.json",
      exportFn: (env) => {
        const sb = env.overlay_slot_b_breast_12 || {};
        const w = sb.weights || {};
        const mm = env.millimeter_anthropometry || {};
        const sbMm = sb.millimeters || {};
        const areDia = sbMm.areolaDiaMm || +(24.0 + (w.NB_05 || 0.41) * 34.0).toFixed(1);
        const nipDia = sbMm.nippleDiaMm || +(7.0 + (w.NB_02 || 0.39) * 9.0).toFixed(1);
        const nipProj = sbMm.nippleProjMm || +(1.5 + (w.NB_01 || 0.36) * 11.0).toFixed(1);
        return {
          schema_version: "bay46.morphometry.cad.v3",
          preset_id: (env.character && env.character.slug) || "custom-sister",
          units: "mm",
          asymmetry_mode: (w.NB_04 || 0) > 0.05 ? "independent_LR" : "symmetric",
          terminology_mode: "clinical_mm",
          base_frame: {
            profile: (env.character && env.character.slug) || "01-bunny",
            display_name: env.character && env.character.display_name,
            stature_m: env.character && env.character.stature_m,
            skin_hex: env.character && env.character.skin_hex,
            posture: "upright"
          },
          thorax: {
            chest_circumference_mm: mm.bust_circumference_mm || 1000.0,
            underbust_rib_mm: mm.underbust_rib_circumference_mm || 740.0,
            medial_gap_min: +(((sbMm.cleavageImdMm || 18.0) / 10.0)).toFixed(2)
          },
          attachment_footprint: {
            medial_cleavage_tightness: +(w.NB_12 !== undefined ? w.NB_12 : 0.46).toFixed(3),
            lateral_axillary_tail_blend: +(w.NB_11 !== undefined ? w.NB_11 : 0.46).toFixed(3)
          },
          conus_shape: {
            tier_preset: sb.tier_preset || "I20_CANONICAL_664CC",
            projection_max: +(((sbMm.tierProjectionMm || 62.0) / 10.0)).toFixed(2),
            upper_pole_beta: +(w.NB_09 !== undefined ? w.NB_09 : 0.54).toFixed(3),
            lower_pole_convexity: +(w.NB_10 !== undefined ? w.NB_10 : 0.38).toFixed(3)
          },
          nac: {
            areola_diameter: areDia,
            nipple_diameter: nipDia,
            nipple_projection: nipProj,
            nipple_to_areola_ratio: +(nipDia / Math.max(1, areDia)).toFixed(3),
            secondary_mound_puff_mm: sbMm.areolaPuffMm !== undefined ? sbMm.areolaPuffMm : 2.0
          },
          bilateral_asymmetry_delta: {
            enabled: (w.NB_04 || 0) > 0.05,
            splay_weight: +(w.NB_04 || 0.16).toFixed(3)
          },
          derived_telemetry: {
            estimated_volume_cc: sbMm.tierVolumeCc || 664,
            springbone_policy: sb.springbone_policy || "CLOTHING_GATED"
          },
          hb_envelope_backref: env
        };
      },
      importFn: (obj) => {
        if (obj.hb_envelope_backref) return obj.hb_envelope_backref;
        const nac = obj.nac || {};
        const con = obj.conus_shape || {};
        const att = obj.attachment_footprint || {};
        const areDia = nac.areola_diameter || 38.0;
        const nipDia = nac.nipple_diameter || 10.8;
        const nipProj = nac.nipple_projection || 10.5;
        return {
          schema: "hb-universal-character-envelope/v1",
          character: {
            slug: obj.preset_id || (obj.base_frame && obj.base_frame.profile) || "01-bunny",
            display_name: (obj.base_frame && obj.base_frame.display_name) || obj.preset_id || "Bay 46 Imported Preset",
            stature_m: (obj.base_frame && obj.base_frame.stature_m) || 1.7526,
            skin_hex: (obj.base_frame && obj.base_frame.skin_hex) || "#F6E2D8"
          },
          overlay_slot_b_breast_12: {
            attached: true,
            tier_preset: con.tier_preset || "I20_CANONICAL_664CC",
            nipple_areola_ratio_locked: true,
            nipple_areola_ratio: +(nipDia / Math.max(1, areDia)).toFixed(3),
            springbone_policy: (obj.derived_telemetry && obj.derived_telemetry.springbone_policy) || "CLOTHING_GATED",
            weights: {
              NB_01: +Math.max(0, Math.min(1, (nipProj - 1.5) / 11.0)).toFixed(3),
              NB_02: +Math.max(0, Math.min(1, (nipDia - 7.0) / 9.0)).toFixed(3),
              NB_03: 0.58,
              NB_04: (obj.bilateral_asymmetry_delta && obj.bilateral_asymmetry_delta.splay_weight) || 0.16,
              NB_05: +Math.max(0, Math.min(1, (areDia - 24.0) / 34.0)).toFixed(3),
              NB_06: 0.45,
              NB_07: +Math.max(0, Math.min(1, ((nac.secondary_mound_puff_mm || 2.0) / 2.5))).toFixed(3),
              NB_08: 0.28,
              NB_09: con.upper_pole_beta !== undefined ? con.upper_pole_beta : 0.54,
              NB_10: con.lower_pole_convexity !== undefined ? con.lower_pole_convexity : 0.38,
              NB_11: att.lateral_axillary_tail_blend !== undefined ? att.lateral_axillary_tail_blend : 0.46,
              NB_12: att.medial_cleavage_tightness !== undefined ? att.medial_cleavage_tightness : 0.46
            }
          }
        };
      }
    }
  };"""

old_autoparse = """    else if (obj.format === "hyperframes-veo31-shot-spec/v1") env = ADAPTERS.CINEMA_VEO.importFn(obj);"""
new_autoparse = """    else if (obj.format === "hyperframes-veo31-shot-spec/v1") env = ADAPTERS.CINEMA_VEO.importFn(obj);
    else if (obj.schema_version === "bay46.morphometry.cad.v3" || obj.nac) env = ADAPTERS.BAY46_V3.importFn(obj);"""

old_adapters_export = """  window.HB_ADAPTERS = {
    BUS_KEY,
    HOSTED_APPS,
    ADAPTERS,"""

new_adapters_export = """  // Cloudflare Zero-Redeploy Edge Preset Vault Client (Cloudflare Worker / KV alternate loading route!)
  const DEFAULT_CLOUD_VAULT_ENDPOINT = "https://hb-preset-vault.061513.xyz/api/presets";

  function getCloudVaultEndpoint() {
    try { return localStorage.getItem("hb:cloud_vault_url") || window.HB_CLOUD_VAULT_URL || DEFAULT_CLOUD_VAULT_ENDPOINT; }
    catch (_e) { return DEFAULT_CLOUD_VAULT_ENDPOINT; }
  }

  async function cloudSavePreset(slug, env, label) {
    const cleanSlug = (slug || (env && env.character && env.character.slug) || "custom").toLowerCase();
    // Always mirror locally first so offline / file:// works instantaneously!
    const localSnap = saveVersionSnapshot(cleanSlug, label || "cloud-sync", env);
    const url = getCloudVaultEndpoint().replace(/\\/$/, "") + "/" + encodeURIComponent(cleanSlug);
    try {
      const resp = await fetch(url, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ slug: cleanSlug, label: label || localSnap.version_label, updated_at: new Date().toISOString(), envelope: env })
      });
      if (resp.ok) {
        const j = await resp.json();
        return { ok: true, mode: "CLOUDFLARE_EDGE_KV", url, receipt: j, localSnap };
      }
    } catch (_e) {}
    return { ok: true, mode: "LOCAL_CACHE_FALLBACK", url, localSnap };
  }

  async function cloudLoadPreset(slug) {
    const cleanSlug = (slug || "01-bunny").toLowerCase();
    const url = getCloudVaultEndpoint().replace(/\\/$/, "") + "/" + encodeURIComponent(cleanSlug);
    try {
      const resp = await fetch(url + "?cb=" + Date.now(), { headers: { "Accept": "application/json" } });
      if (resp.ok) {
        const j = await resp.json();
        if (j && (j.envelope || j.schema)) {
          return { ok: true, mode: "CLOUDFLARE_EDGE_KV", envelope: autoParseAnyJson(j.envelope || j), meta: j };
        }
      }
    } catch (_e) {}
    const snaps = loadVersionSnapshots(cleanSlug);
    if (snaps && snaps.length && snaps[0].envelope) {
      return { ok: true, mode: "LOCAL_SNAPSHOT_CACHE", envelope: autoParseAnyJson(snaps[0].envelope), meta: snaps[0] };
    }
    return { ok: false, mode: "NO_SAVED_OVERRIDE" };
  }

  function buildEmailPresetMailto(env) {
    const ch = (env && env.character) || {};
    const sb = (env && env.overlay_slot_b_breast_12 && env.overlay_slot_b_breast_12.millimeters) || {};
    const mm = (env && env.millimeter_anthropometry) || {};
    const hash = encodeCompactHash(env);
    const liveLink = "https://hyper-barbies.pages.dev/studio/index.html?char=" + encodeURIComponent(ch.slug || "01-bunny") + hash;
    const subj = "[Hyper Barbies Preset] " + (ch.display_name || ch.slug || "Character") + " (" + (ch.version_tag || "Edition 10") + ")";
    const body = [
      "Hyper Barbies 3D Studio — Character & Dual-Overlay Preset Packet",
      "Character: " + (ch.display_name || ch.slug),
      "Stature: " + (((ch.stature_m || 1.7526) * 1000).toFixed(1)) + " mm | Skin Hex: " + (ch.skin_hex || "#F6E2D8"),
      "Bust / Waist / Hip: " + (mm.bust_circumference_mm || "-") + " / " + (mm.waist_circumference_mm || "-") + " / " + (mm.hip_gluteal_circumference_mm || "-") + " mm (WHR " + (mm.waist_to_hip_ratio || "-") + ")",
      "Slot B Breast/NAC: Nipple " + (sb.nippleProjMm || "-") + "x" + (sb.nippleDiaMm || "-") + " mm | Areola " + (sb.areolaDiaMm || "-") + " mm (Ratio " + (sb.actualRatio || "-") + ")",
      "",
      "1-Click Live Studio Link:",
      liveLink,
      "",
      "Compact Bay 46 CAD JSON:",
      JSON.stringify(ADAPTERS.BAY46_V3.exportFn(env))
    ].join("\\n");
    return { subject: subj, body, liveLink, mailtoUrl: "mailto:?subject=" + encodeURIComponent(subj) + "&body=" + encodeURIComponent(body) };
  }

  window.HB_ADAPTERS = {
    BUS_KEY,
    DEFAULT_CLOUD_VAULT_ENDPOINT,
    HOSTED_APPS,
    ADAPTERS,
    cloudSavePreset,
    cloudLoadPreset,
    buildEmailPresetMailto,"""

assert old_d1d8_adapter_end in js_eng, "old_d1d8_adapter_end missing"
assert old_autoparse in js_eng, "old_autoparse missing"
assert old_adapters_export in js_eng, "old_adapters_export missing"

js_eng = (
    js_eng
    .replace(old_d1d8_adapter_end, new_bay46_and_d1d8_end, 1)
    .replace(old_autoparse, new_autoparse, 1)
    .replace(old_adapters_export, new_adapters_export, 1)
)
js_eng_path.write_text(js_eng, encoding="utf-8")


# ==============================================================================
# PART 4: UPGRADE /studio/index.html & /index.html TO EDITION 10 (CLOUD VAULT BAR + GAITS + 5-ZONE JIGGLE)
# ==============================================================================
sh_path = INTER / "build_wave6_studio_shell_and_routes.py"
sh_txt = sh_path.read_text(encoding="utf-8")

sh_txt = sh_txt.replace("Edition 09", "Edition 10").replace("30 PROFILES", "31 PROFILES").replace("30 -> 50+", "31 -> 50+")

# Add Cloud Vault Bar (Cloud Load, Cloud Save, Reset Baseline, { } Bay46 JSON, Email Preset) into Left Rail Footer!
old_left_footer = """      <div class="left-footer">
        <div style="display:flex;gap:5px;">
          <button class="btn btn-primary" id="btn-clone-sister" style="flex:1;">+ Clone Sister to Sandbox</button>
          <a href="../sisters/index.html" class="btn" style="text-decoration:none;text-align:center;">Directory</a>
        </div>
        <div style="display:flex;gap:5px;">
          <select id="snapshot-select" style="flex:1;"><option value="">Version: v1.0 Baseline</option></select>
          <button class="btn" id="btn-save-snapshot">+ Snap</button>
        </div>
      </div>"""

new_left_footer = """      <div class="left-footer">
        <div style="display:flex;gap:4px;">
          <button class="btn btn-primary" id="btn-cloud-load" style="flex:1;" title="Alternate Cloudflare Edge KV Load (zero Pages redeploy)">Cloud Load</button>
          <button class="btn" id="btn-cloud-save" style="flex:1;" title="Save tweaked preset live to Cloudflare Edge KV">Cloud Save</button>
          <button class="btn btn-warn" id="btn-reset-baseline" title="Reset character to canonical redlined baseline">Reset</button>
        </div>
        <div style="display:flex;gap:4px;">
          <button class="btn" id="btn-bay46-json" style="flex:1;" title="Original Bay 46 Breast CAD JSON Spec Modal">{ } Bay46 JSON</button>
          <button class="btn" id="btn-email-preset" style="flex:1;" title="Email or share preset packet + permalink">Email Preset</button>
        </div>
        <div style="display:flex;gap:5px;">
          <button class="btn btn-primary" id="btn-clone-sister" style="flex:1;">+ Clone Sister</button>
          <a href="../sisters/index.html" class="btn" style="text-decoration:none;text-align:center;">31 Directory</a>
        </div>
        <div style="display:flex;gap:5px;">
          <select id="snapshot-select" style="flex:1;"><option value="">Version: v1.0 Baseline</option></select>
          <button class="btn" id="btn-save-snapshot">+ Snap</button>
        </div>
        <div id="cloud-vault-status" style="font-size:10.5px;color:#5eead4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">Vault: 31 Bespoke Baselines Ready</div>
      </div>"""

# Add Locomotion Gait Bar & 5-Zone Multi-Body Adipose Jiggle Toggle into Tab 4 & Top HUD!
old_hud_jiggle = """        <div class="hud-pill">
          <button class="btn" id="btn-toggle-openpose">3D OpenPose</button>
          <button class="btn btn-warn" id="btn-jiggle-test">Jiggle Impulse</button>
          <a href="../index.html" class="btn" style="text-decoration:none;">Hub</a>
        </div>"""

new_hud_jiggle = """        <div class="hud-pill">
          <span style="color:var(--muted);">Gait:</span>
          <button class="btn active" data-gait="IDLE">Idle</button>
          <button class="btn" data-gait="WALK_1_2HZ">Walk</button>
          <button class="btn" data-gait="RUN_2_5HZ">Run</button>
          <button class="btn" data-gait="TOE_TOUCH_HINGE">Toe-Touch</button>
          <button class="btn" data-gait="HIP_SWAY_LOOP">Sway</button>
        </div>
        <div class="hud-pill">
          <button class="btn" id="btn-toggle-openpose">3D OpenPose</button>
          <button class="btn btn-warn" id="btn-jiggle-test">5-Zone Jiggle</button>
          <a href="../index.html" class="btn" style="text-decoration:none;">Hub</a>
        </div>"""

# Hydrate adiposeMultiplier & zoneMultipliers inside selectCharacter() and wire Cloud Vault + Gait buttons!
old_select_sb = """      dualCtrl.state.springBonePolicy = polB.springBonePolicy || (isFrozen ? "INSPECT_ONLY" : "CLOTHING_GATED");
      if (polB.weights) Object.assign(dualCtrl.state.slotBWeights, polB.weights);"""

new_select_sb = """      dualCtrl.state.springBonePolicy = polB.springBonePolicy || (isFrozen ? "INSPECT_ONLY" : "CLOTHING_GATED");
      dualCtrl.state.adiposeMultiplier = polB.adiposeJiggleMultiplier !== undefined ? polB.adiposeJiggleMultiplier : (isFrozen ? 0 : 1.0);
      dualCtrl.state.zoneMultipliers = Object.assign({ bust: 1, glute: 1.05, thigh: 0.95, belly: 0.68, limb: 0.65 }, found.adipose_zone_multipliers || {});
      if (polB.weights) Object.assign(dualCtrl.state.slotBWeights, polB.weights);"""

old_studio_api = """    // Expose public Studio API for headless QA & Universal Transfer Bar!
    window.HB_STUDIO_APP = {"""

new_cloud_and_gait_listeners = """    // Locomotion Gait Buttons (Idle / Walk / Run / Toe-Touch / Sway)
    function setGaitMode(gMode) {
      if (dualCtrl.state.frozenLock && gMode !== "IDLE") return;
      dualCtrl.state.gaitMode = gMode;
      dualCtrl.state.gaitPhase = 0;
      document.querySelectorAll("[data-gait]").forEach((b) => b.classList.toggle("active", b.dataset.gait === gMode));
      if (gMode !== "IDLE") {
        if (!dualCtrl.state.slotBAttached && !dualCtrl.state.frozenLock) {
          dualCtrl.state.slotBAttached = true;
          document.getElementById("chk-slot-b").checked = true;
        }
      } else {
        recomputeMeshAndOverlays();
      }
    }
    document.querySelectorAll("[data-gait]").forEach((btn) => {
      btn.addEventListener("click", () => setGaitMode(btn.dataset.gait));
    });

    // Cloudflare Zero-Redeploy Preset Vault + Reset + Bay46 JSON + Email Preset Controls
    const setVaultMsg = (m) => { const el = document.getElementById("cloud-vault-status"); if (el) el.textContent = m; };

    document.getElementById("btn-reset-baseline").addEventListener("click", () => {
      dualCtrl.state.gaitMode = "IDLE";
      document.querySelectorAll("[data-gait]").forEach((b) => b.classList.toggle("active", b.dataset.gait === "IDLE"));
      activePose = Object.assign({}, STUDIO_POSES.POSE_N_APOSE);
      syncPoseSliders();
      selectCharacter(activeProfile.slug, false);
      setVaultMsg("Reset to canonical baseline: " + activeProfile.slug);
    });

    document.getElementById("btn-cloud-save").addEventListener("click", async () => {
      setVaultMsg("Saving " + activeProfile.slug + " to Cloudflare Vault...");
      const res = await window.HB_ADAPTERS.cloudSavePreset(activeProfile.slug, buildCurrentEnvelope(), "v1-cloud");
      refreshSnapshotDropdown();
      setVaultMsg("Saved (" + res.mode + "): " + activeProfile.slug);
    });

    document.getElementById("btn-cloud-load").addEventListener("click", async () => {
      setVaultMsg("Loading " + activeProfile.slug + " from Cloudflare Vault...");
      const res = await window.HB_ADAPTERS.cloudLoadPreset(activeProfile.slug);
      if (res.ok && res.envelope) {
        applyIncomingEnvelope(res.envelope);
        setVaultMsg("Loaded (" + res.mode + "): " + activeProfile.slug);
      } else {
        setVaultMsg("Using built-in redline baseline (" + activeProfile.slug + ")");
      }
    });

    document.getElementById("btn-bay46-json").addEventListener("click", () => {
      const fmtSel = document.getElementById("hb-dock-format");
      if (fmtSel) fmtSel.value = "BAY46_V3";
      const bayObj = window.HB_ADAPTERS.ADAPTERS.BAY46_V3.exportFn(buildCurrentEnvelope());
      const modal = document.getElementById("hb-dock-modal");
      const ta = document.getElementById("hb-modal-ta");
      const ti = document.getElementById("hb-modal-title");
      if (modal && ta) {
        if (ti) ti.textContent = "Original Bay 46 Breast & Body CAD JSON (bay46.morphometry.cad.v3)";
        ta.value = JSON.stringify(bayObj, null, 2);
        modal.style.display = "flex";
      }
      setVaultMsg("Opened Bay 46 CAD v3 JSON (" + activeProfile.slug + ")");
    });

    document.getElementById("btn-email-preset").addEventListener("click", async () => {
      const pkt = window.HB_ADAPTERS.buildEmailPresetMailto(buildCurrentEnvelope());
      try { await navigator.clipboard.writeText(pkt.body); } catch (_e) {}
      setVaultMsg("Preset email packet copied & ready!");
      window.HB_LAST_EMAIL_PACKET = pkt;
      if (window.location.protocol !== "file:") {
        window.open(pkt.mailtoUrl, "_self");
      }
    });

    // Expose public Studio API for headless QA & Universal Transfer Bar!
    window.HB_STUDIO_APP = {
      setGaitMode,"""

for old_s, new_s in [
    (old_left_footer, new_left_footer),
    (old_hud_jiggle, new_hud_jiggle),
    (old_select_sb, new_select_sb),
    (old_studio_api, new_cloud_and_gait_listeners),
]:
    assert old_s in sh_txt, f"Missing studio shell block: {old_s[:60]}"
    sh_txt = sh_txt.replace(old_s, new_s, 1)

sh_path.write_text(sh_txt, encoding="utf-8")

# Update test_all_adapters.mjs to assert 10/10 adapters (including BAY46_V3)!
test_mjs_path = INTER / "test_all_adapters.mjs"
test_mjs = test_mjs_path.read_text(encoding="utf-8")
test_mjs = test_mjs.replace("passed !== 9", "passed < 10")
test_mjs_path.write_text(test_mjs, encoding="utf-8")
print("Updated JS engine builder, Studio Shell builder, and 10-adapter test suite for Wave 6.5 / Edition 10!")

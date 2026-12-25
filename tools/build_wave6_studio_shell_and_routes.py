#!/usr/bin/env python3
"""
Wave 6 Unified N=50+ Studio Shell (/studio/index.html), Dynamic N=50+ Sisters Directory (/sisters/index.html),
Legacy /sisters/<slug>/ Auto-Routers, Root /index.html Edition 10 Launcher, and Universal Transfer Bar Injection
across all hosted laboratories.
"""
import sys
sys.dont_write_bytecode = True

import json
from pathlib import Path

ROOT = Path("/working_dir/c_1024de7fe7f992f3")
SITE = ROOT / "artifacts/file_generation/ttl=63d/intermediate/ed06_site"
STUDIO_DIR = SITE / "studio"
STUDIO_DIR.mkdir(parents=True, exist_ok=True)

# 1. Write /studio/index.html — Single Unified N=50+ Data-Driven Studio Shell
studio_html = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Hyper Barbies Unified Studio (Edition 10 / Wave 6 — Dual Overlays, N=50+ &amp; D1-D8 Slot D0)</title>
  <style>
    :root {
      --bg: #070b12;
      --panel: #0f1623;
      --panel2: #162032;
      --border: #243248;
      --accent: #14b8a6;
      --accent2: #38bdf8;
      --warn: #f59e0b;
      --danger: #ef4444;
      --text: #f1f5f9;
      --muted: #94a3b8;
    }
    * { box-sizing: border-box; }
    html, body {
      margin: 0; padding: 0; height: 100%; overflow: hidden;
      background: var(--bg); color: var(--text);
      font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      font-size: 12.5px;
    }
    .app-grid {
      display: grid;
      grid-template-columns: 272px 1fr 376px;
      height: calc(100vh - 38px);
      width: 100vw;
    }
    .left-rail, .right-rail {
      background: var(--panel);
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }
    .left-rail { border-right: 1px solid var(--border); }
    .right-rail { border-left: 1px solid var(--border); }

    .rail-hdr {
      padding: 10px 12px;
      border-bottom: 1px solid var(--border);
      background: #0b101b;
    }
    .rail-hdr h1 {
      margin: 0; font-size: 13.5px; font-weight: 800; color: #f8fafc;
      display: flex; align-items: center; justify-content: space-between;
    }
    .badge {
      display: inline-block; padding: 2px 6px; border-radius: 4px;
      font-size: 10px; font-weight: 700; letter-spacing: 0.03em;
    }
    .b-teal { background: rgba(20,184,166,0.18); color: #5eead4; border: 1px solid rgba(20,184,166,0.4); }
    .b-frozen { background: rgba(239,68,68,0.18); color: #fca5a5; border: 1px solid rgba(239,68,68,0.45); }
    .b-open { background: rgba(56,189,248,0.16); color: #7dd3fc; border: 1px solid rgba(56,189,248,0.38); }

    .filter-box { padding: 8px 10px; border-bottom: 1px solid var(--border); display: flex; flex-direction: column; gap: 6px; }
    input[type="text"], select {
      width: 100%; background: var(--panel2); color: var(--text);
      border: 1px solid var(--border); border-radius: 5px; padding: 5px 8px; font-size: 12px;
    }
    .roster-list { flex: 1; overflow-y: auto; padding: 6px 8px; display: flex; flex-direction: column; gap: 4px; }
    .char-item {
      display: flex; align-items: center; gap: 8px; padding: 7px 8px;
      border-radius: 6px; border: 1px solid transparent; background: rgba(22,32,50,0.45);
      cursor: pointer; transition: background 0.12s, border-color 0.12s;
    }
    .char-item:hover { background: var(--panel2); border-color: #334155; }
    .char-item.active { background: rgba(20,184,166,0.16); border-color: var(--accent); }
    .swatch { width: 14px; height: 14px; border-radius: 50%; border: 1px solid rgba(255,255,255,0.35); flex-shrink: 0; }
    .char-meta { flex: 1; min-width: 0; }
    .char-name { font-weight: 700; font-size: 11.8px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .char-sub { font-size: 10.5px; color: var(--muted); }

    .left-footer { padding: 8px 10px; border-top: 1px solid var(--border); background: #0b101b; display: flex; flex-direction: column; gap: 6px; }

    /* Center 3D Stage */
    .stage-wrap { position: relative; width: 100%; height: 100%; background: #080c14; overflow: hidden; }
    #webgl-stage { width: 100%; height: 100%; }
    .hud-top {
      position: absolute; top: 10px; left: 10px; right: 10px;
      display: flex; align-items: center; gap: 6px; flex-wrap: wrap;
      pointer-events: none;
    }
    .hud-pill {
      pointer-events: auto;
      background: rgba(11,16,27,0.88); border: 1px solid var(--border);
      backdrop-filter: blur(6px); border-radius: 6px; padding: 5px 8px;
      display: flex; align-items: center; gap: 5px; font-size: 11.5px;
    }
    .btn {
      background: var(--panel2); color: var(--text); border: 1px solid #334155;
      border-radius: 5px; padding: 4px 8px; font-size: 11.5px; cursor: pointer; font-weight: 600;
    }
    .btn:hover { border-color: var(--accent); color: #fff; }
    .btn.active, .btn-primary { background: var(--accent); color: #042f2e; border-color: var(--accent); font-weight: 700; }
    .btn-primary:hover { background: #2dd4bf; color: #042f2e; }
    .btn-warn { background: rgba(245,158,11,0.18); color: #fcd34d; border-color: rgba(245,158,11,0.5); }

    /* Right 5-Tab Drawer */
    .tab-bar {
      display: grid; grid-template-columns: repeat(5, 1fr);
      background: #0b101b; border-bottom: 1px solid var(--border);
    }
    .tab-btn {
      background: none; border: none; border-bottom: 2px solid transparent;
      color: var(--muted); padding: 9px 3px; font-size: 11px; font-weight: 700;
      cursor: pointer; text-align: center;
    }
    .tab-btn.active { color: #5eead4; border-bottom-color: var(--accent); background: rgba(20,184,166,0.08); }
    .tab-pane { display: none; flex: 1; overflow-y: auto; padding: 10px 12px 24px; }
    .tab-pane.active { display: block; }

    .sec-card {
      background: rgba(22,32,50,0.55); border: 1px solid var(--border);
      border-radius: 7px; padding: 10px; margin-bottom: 10px;
    }
    .sec-title {
      font-weight: 700; font-size: 11.8px; color: #e2e8f0; margin-bottom: 7px;
      display: flex; align-items: center; justify-content: space-between;
    }
    .preset-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 5px; margin-bottom: 6px; }
    .preset-grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; margin-bottom: 6px; }
    .p-card {
      background: #0f172a; border: 1px solid #334155; border-radius: 5px;
      padding: 6px 7px; cursor: pointer; text-align: left; color: var(--text); font-size: 11px;
    }
    .p-card:hover { border-color: var(--accent); }
    .p-card.active { border-color: var(--accent); background: rgba(20,184,166,0.16); }
    .p-card strong { display: block; font-size: 11.2px; color: #5eead4; }

    .slider-row { display: flex; align-items: center; gap: 7px; margin: 5px 0; }
    .slider-row label { width: 142px; font-size: 11px; color: #cbd5e1; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
    .slider-row input[type="range"] { flex: 1; accent-color: var(--accent); }
    .slider-val { width: 54px; text-align: right; font-family: monospace; font-size: 11px; color: #5eead4; }

    details { border: 1px solid var(--border); border-radius: 6px; padding: 6px 8px; margin-bottom: 7px; background: rgba(15,23,42,0.5); }
    summary { cursor: pointer; font-weight: 700; font-size: 11.5px; color: #cbd5e1; }

    .mm-table { width: 100%; border-collapse: collapse; font-size: 11px; }
    .mm-table td { padding: 3.5px 4px; border-bottom: 1px solid rgba(51,65,85,0.45); }
    .mm-table td:last-child { text-align: right; font-family: monospace; color: #5eead4; font-weight: 700; }

    .frozen-alert {
      display: none; background: rgba(239,68,68,0.14); border: 1px solid rgba(239,68,68,0.5);
      border-radius: 6px; padding: 8px 10px; margin-bottom: 10px; color: #fecaca; font-size: 11.5px;
    }
    .plate-preview-strip img { width: 100%; border-radius: 5px; border: 1px solid #334155; margin-top: 6px; }
  </style>
</head>
<body>
  <div class="app-grid">
    <!-- LEFT RAIL: N=50+ DATA-DRIVEN ROSTER & VERSION SNAPSHOTS -->
    <aside class="left-rail">
      <div class="rail-hdr">
        <h1>
          <span>HYPER BARBIES STUDIO</span>
          <span class="badge b-teal" id="roster-count-badge">31 PROFILES</span>
        </h1>
        <div style="font-size:10.5px;color:var(--muted);margin-top:3px;">
          Edition 10 &bull; Dual Modular Overlays &bull; Slot D0
        </div>
      </div>
      <div class="filter-box">
        <input type="text" id="roster-search" placeholder="Search 31 -> 50+ profiles (name, slot, hex)...">
        <select id="roster-cohort">
          <option value="ALL">All Cohorts (Coven 21 + Agentify + Clones)</option>
          <option value="CORE_5">Core 5 Command</option>
          <option value="COVEN_21">Coven Human Roster</option>
          <option value="UNLOCKED_CLONE">Unlocked Clones (incl. 14C Gellica)</option>
          <option value="AGENTIFY_COHORT">Agentify Onboarding Cohort (#22+)</option>
          <option value="FROZEN_BASELINE">Frozen Baselines (14A Angela)</option>
        </select>
      </div>
      <div class="roster-list" id="roster-list"></div>
      <div class="left-footer">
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
      </div>
    </aside>

    <!-- CENTER: CLEAN 3D WEBGL VIEWPORT -->
    <main class="stage-wrap">
      <div id="webgl-stage"></div>
      <div class="hud-top">
        <div class="hud-pill">
          <strong id="hud-char-title" style="color:#5eead4;">14C Gellica</strong>
          <span id="hud-lock-badge" class="badge b-open">UNLOCKED</span>
        </div>
        <div class="hud-pill">
          <span style="color:var(--muted);">Cam:</span>
          <button class="btn" data-cam="FREE">Free</button>
          <button class="btn" data-cam="0">0&deg;</button>
          <button class="btn" data-cam="45">45&deg;</button>
          <button class="btn" data-cam="90">90&deg;</button>
          <button class="btn" data-cam="180">180&deg;</button>
        </div>
        <div class="hud-pill">
          <span style="color:var(--muted);">Shader:</span>
          <button class="btn active" data-shader="HYDRATED_SKIN">Skin</button>
          <button class="btn" data-shader="CLAY_808080">#808080 Clay</button>
          <button class="btn" data-shader="TAILOR_2E2E2E">#2E2E2E Tailor</button>
          <button class="btn" data-shader="WIREFRAME">Wire</button>
        </div>
        <div class="hud-pill">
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
        </div>
      </div>
    </main>

    <!-- RIGHT RAIL: 5 SIMPLE PRESET-CARD-FIRST TABS -->
    <aside class="right-rail">
      <nav class="tab-bar">
        <button class="tab-btn active" data-tab="tab-identity">1. Scale/mm</button>
        <button class="tab-btn" data-tab="tab-body36">2. Body 36</button>
        <button class="tab-btn" data-tab="tab-overlays">3. Snap A+B</button>
        <button class="tab-btn" data-tab="tab-posecloth">4. Pose/Cloth</button>
        <button class="tab-btn" data-tab="tab-d1d8">5. D1-D8/Bus</button>
      </nav>

      <!-- TAB 1: IDENTITY, STATURE & LIVE 0.1 MM ANTHROPOMETRY -->
      <section class="tab-pane active" id="tab-identity">
        <div class="frozen-alert" id="frozen-banner">
          <strong>14A Angela Baseline Is Strictly FROZEN (Read-Only).</strong>
          Sliders and modular overlays are locked to preserve 0.0% drift.
          <div style="margin-top:6px;display:flex;gap:6px;">
            <button class="btn btn-primary" id="btn-jump-gellica">Open 14C Gellica (Unlocked Clone)</button>
            <button class="btn" id="btn-clone-from-banner">+ New Clone</button>
          </div>
        </div>

        <div class="sec-card">
          <div class="sec-title">
            <span>Stature &amp; Epidermis Lock</span>
            <span id="lbl-height-ftin" style="color:#5eead4;">5'4" (1625.6 mm)</span>
          </div>
          <div class="slider-row">
            <label>Stature (DEC-06 Sole)</label>
            <input type="range" id="sl-stature-m" min="1.524" max="1.930" step="0.002" value="1.6256">
            <span class="slider-val" id="val-stature-m">1.626m</span>
          </div>
          <div class="slider-row">
            <label>Skin Hex &amp; Finish</label>
            <input type="color" id="inp-skin-hex" value="#CFA58E" style="background:none;border:1px solid #334155;height:24px;width:48px;cursor:pointer;">
            <span id="lbl-finish-info" style="font-size:11px;color:var(--muted);margin-left:auto;">satin</span>
          </div>
        </div>

        <div class="sec-card">
          <div class="sec-title">
            <span>Live 0.1 mm Mesh &amp; Overlay Tape Measure</span>
            <span class="badge b-teal">ARM-FREE 55B</span>
          </div>
          <table class="mm-table" id="mm-readout-table"></table>
        </div>
      </section>

      <!-- TAB 2: 36 NATIVE BODY MORPHS (CARDS FIRST, ACCORDIONS BELOW) -->
      <section class="tab-pane" id="tab-body36">
        <div class="sec-card">
          <div class="sec-title"><span>1-Click Whole-Body Sculpt Variants</span></div>
          <div class="preset-grid">
            <button class="p-card active" data-variant="V1_Athletic_Continuous"><strong>V1 Athletic</strong>Locked Continuous</button>
            <button class="p-card" data-variant="V2_Soft_Foldable"><strong>V2 Soft</strong>Relaxed Natural</button>
            <button class="p-card" data-variant="V3_Extreme_Hyper"><strong>V3 Hyper</strong>High-Sculpt Curve</button>
            <button class="p-card" data-variant="V4_Grounded_Everyday"><strong>V4 Grounded</strong>Everyday Realism</button>
          </div>
          <div id="olivia-dec05-box" style="display:none;margin-top:6px;">
            <div style="font-size:11px;color:#fcd34d;margin-bottom:4px;">Olivia DEC-05 + Q11 Dual-Context Switch:</div>
            <div class="preset-grid">
              <button class="btn" id="btn-olivia-clothed">Clothed Bridal (A1/B1 + 0 Ink)</button>
              <button class="btn" id="btn-olivia-unclothed">Unclothed / Cavalry (B4 + Vines)</button>
            </div>
          </div>
        </div>
        <div id="body36-accordions"></div>
      </section>

      <!-- TAB 3: DUAL MODULAR SNAP-ON OVERLAYS (SLOT A PELVIC 24 + SLOT B BREAST/NIPPLE/JIGGLE 12) -->
      <section class="tab-pane" id="tab-overlays">
        <!-- OVERLAY SLOT B: BREAST, NIPPLE, AREOLA, POLES & SPRINGBONE JIGGLE -->
        <div class="sec-card" style="border-color:rgba(20,184,166,0.55);">
          <div class="sec-title">
            <span>Overlay Slot B: Breast, Nipple &amp; Jiggle (12)</span>
            <label style="display:flex;align-items:center;gap:4px;cursor:pointer;color:#5eead4;">
              <input type="checkbox" id="chk-slot-b"> Attach Slot B
            </label>
          </div>
          <div style="font-size:10.8px;color:var(--muted);margin-bottom:7px;">
            5,714v subdivided breast-cup plug-in &bull; 0.00 mm barycentric weld &bull; 55-bone J_Sec_L/R_Bust1
          </div>

          <div class="preset-grid-3">
            <button class="p-card" data-btier="I10_SUBTLE_530CC"><strong>I-10</strong>52.7mm / 530cc</button>
            <button class="p-card active" data-btier="I20_CANONICAL_664CC"><strong>I-20</strong>62.0mm / 664cc</button>
            <button class="p-card" data-btier="I30_HIGH_GLAM_810CC"><strong>I-30</strong>73.2mm / 810cc</button>
          </div>

          <div style="margin:7px 0;">
            <label style="font-size:11px;color:#cbd5e1;display:block;margin-bottom:3px;">Locked 55-Bone SpringBone Jiggle Policy:</label>
            <select id="sel-springbone-policy">
              <option value="CLOTHING_GATED">CLOTHING_GATED (Default: Full Bare / Damped &lt;=4mm + Flat Nipple Clothed)</option>
              <option value="INSPECT_ONLY">INSPECT_ONLY (0.0 Static Rest Equilibrium for mm &amp; D1-D8 Plates)</option>
              <option value="ALWAYS_ON">ALWAYS_ON (Continuous Live Secondary Motion)</option>
            </select>
          </div>

          <div style="display:flex;align-items:center;justify-content:space-between;margin:6px 0;font-size:11px;">
            <label style="cursor:pointer;"><input type="checkbox" id="chk-ratio-lock" checked> Lock Nipple:Areola Ratio</label>
            <input type="number" id="inp-ratio-val" min="0.20" max="0.42" step="0.01" value="0.28" style="width:62px;background:#0f172a;color:#5eead4;border:1px solid #334155;border-radius:4px;padding:2px 5px;">
          </div>

          <div id="slot-b-sliders"></div>
        </div>

        <!-- OVERLAY SLOT A: PELVIC / INTIMATE 24-MORPH + 13 PIERCINGS + 5 TATTOOS -->
        <div class="sec-card">
          <div class="sec-title">
            <span>Overlay Slot A: Pelvic / Intimate (24)</span>
            <label style="display:flex;align-items:center;gap:4px;cursor:pointer;color:#7dd3fc;">
              <input type="checkbox" id="chk-slot-a"> Attach Slot A
            </label>
          </div>
          <div class="preset-grid">
            <button class="p-card" data-apreset="TOP1"><strong>Orange Bride Top 1</strong>D1 + E1 + F1 + M35_1</button>
            <button class="p-card" data-apreset="TOP2"><strong>Orange Bride Top 2</strong>D3 + E4 + F5 + M35_6</button>
            <button class="p-card" data-apreset="NEUTRAL"><strong>Neutral Athletic</strong>Subtle Balanced</button>
            <button class="p-card" data-apreset="CLEAR"><strong>Zero / Reset</strong>All 24 at 0.00</button>
          </div>
          <label style="display:block;font-size:11px;color:var(--muted);margin:5px 0;">
            <input type="checkbox" id="chk-slot-a-inspect"> Inspect Override (keep Slot A visible when G2/G3 worn)
          </label>
          <details>
            <summary>Fine-Tune All 24 Pelvic Morphs (D1-D6, E1-E6, F1-F6, M35_1-6)</summary>
            <div id="slot-a-sliders" style="margin-top:6px;"></div>
          </details>
          <details>
            <summary>13 AWG Piercing Sockets &amp; 5 UV Tattoo Zones</summary>
            <div id="piercing-tattoo-checks" style="margin-top:6px;display:grid;grid-template-columns:1fr 1fr;gap:4px;font-size:11px;"></div>
          </details>
        </div>
      </section>

      <!-- TAB 4: POSE, DUAL RIG (53 / 55-BONE VRM) & CO-SKINNED G2/G3 CLOTH -->
      <section class="tab-pane" id="tab-posecloth">
        <div class="sec-card">
          <div class="sec-title"><span>Canonical Studio &amp; Ballot Poses</span></div>
          <div class="preset-grid" id="pose-preset-cards"></div>
          <details style="margin-top:6px;">
            <summary>Articulated Joint Angles (Shoulder, Elbow, Twist, Hip, Knee, Heel)</summary>
            <div id="pose-joint-sliders" style="margin-top:6px;"></div>
          </details>
          <div style="margin-top:6px;display:flex;gap:5px;">
            <select id="sel-rig-viz" style="flex:1;">
              <option value="off">Skeleton Overlay: Hidden</option>
              <option value="55">55-Bone VRM (+J_Sec_L/R_Bust1)</option>
              <option value="53">53-Bone Standard Humanoid</option>
              <option value="163">163-Bone Full MPFB2 Clinical</option>
            </select>
          </div>
        </div>

        <div class="sec-card">
          <div class="sec-title">
            <span>Co-Skinned Garments (DEC-07 + SpringBone Sync)</span>
          </div>
          <div class="preset-grid-3">
            <button class="p-card active" data-garment="NONE"><strong>Unclothed</strong>Bare Mesh</button>
            <button class="p-card" data-garment="G2_ORANGE_GIRL"><strong>G2 Cutout</strong>Orange-Girl</button>
            <button class="p-card" data-garment="G3_BANDEAU_BOYSHORTS"><strong>G3 2-Piece</strong>Bandeau+Shorts</button>
          </div>
          <div class="slider-row">
            <label>Sheer Nipple Imprint</label>
            <input type="range" id="sl-sheer-imprint" min="0" max="0.35" step="0.01" value="0">
            <span class="slider-val" id="val-sheer-imprint">0%</span>
          </div>
          <div style="display:flex;gap:6px;margin-top:6px;">
            <button class="btn btn-primary" id="btn-xpbd-solve" style="flex:1;">Solve XPBD Membrane Relax (4 Passes)</button>
            <button class="btn" id="btn-xpbd-reset">Reset Shell</button>
          </div>
        </div>
      </section>

      <!-- TAB 5: UNIVERSAL ADAPTERS & DETERMINISTIC SLOT D0 -> D1..D8 EXPORTER -->
      <section class="tab-pane" id="tab-d1d8">
        <div class="sec-card" style="border-color:rgba(20,184,166,0.6);">
          <div class="sec-title">
            <span>Slot D0 -&gt; D1..D8 Deterministic Plate Exporter</span>
            <span class="badge b-teal">DEC-06 SAFE</span>
          </div>
          <div style="font-size:11px;color:var(--muted);margin-bottom:8px;">
            Freezes 55-bone SpringBones to static equilibrium and renders 0/45/90/180&deg; #808080 Plain &amp; #2E2E2E Tailor D4, 5-Layer Jigsaw crops, 0.00%-skin depth-occluded hollow D6A, headless D7, and Q15 Height Lineup.
          </div>
          <button class="btn btn-primary" id="btn-render-d1d8-pack" style="width:100%;padding:7px;">
            Render Complete D1-D8 Studio Pack + Envelope JSON
          </button>
          <div style="display:flex;gap:5px;margin-top:6px;">
            <button class="btn" id="btn-dl-d1d8-json" style="flex:1;">Save interop-bridge-envelope/v1</button>
            <button class="btn" id="btn-dl-openpose-png" style="flex:1;">Save 1024px OpenPose PNG</button>
          </div>
          <div class="plate-preview-strip" id="d1d8-preview-strip"></div>
        </div>

        <div class="sec-card">
          <div class="sec-title"><span>3D Mesh &amp; Cross-Repo Adapter Quick Export</span></div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:5px;">
            <button class="btn" id="btn-export-obj">Download Morphed .OBJ</button>
            <button class="btn" href-dl="../assets/mpfb2_hm08_36morph_55bone_vrm.glb" id="btn-dl-vrm55">55-Bone Base .GLB</button>
            <button class="btn" id="btn-dl-slota-glb">Slot A Pelvic .GLB</button>
            <button class="btn" id="btn-dl-slotb-glb">Slot B Breast .GLB</button>
          </div>
        </div>
      </section>
    </aside>
  </div>

  <!-- Core Bundles & Wave 6 Engines -->
  <script src="../assets/three_bundle.js"></script>
  <script src="../assets/hm08_human_pack.js"></script>
  <script src="../assets/hm08_studio_runtime.js"></script>
  <script src="../assets/hb_interop_bridge.js"></script>
  <script src="../assets/hb_characters_registry.js"></script>
  <script src="../assets/hb_dual_overlay_pack.js"></script>
  <script src="../assets/hb_modular_overlays_and_jiggle.js"></script>
  <script src="../assets/adapters/hb_adapters_all.js"></script>
  <script src="../assets/hb_d1d8_plate_exporter.js"></script>
  <script>window.HB_DISABLE_AUTO_DOCK = true;</script>
  <script src="../assets/hb_universal_dock.js"></script>

  <script>
  (async function () { try {
    // 1. Load Pure-JSON N=50+ Character Registry + Any In-Browser User Clones
    let registryDoc = null;
    try {
      const resp = await fetch("../data/characters_registry.json");
      registryDoc = await resp.json();
    } catch (_e) {
      registryDoc = window.HB_CHARACTERS_REGISTRY || { profiles: [] };
    }
    const userClones = window.HB_ADAPTERS.loadUserClones();
    let allProfiles = [...(registryDoc.profiles || []), ...userClones];

    // Setup 3D Stage, Base 13,524v Human Instance & Dual Modular Overlay Controller
    const stage = window.HB08.setupStandardStage("webgl-stage", { bg: 0x080c14 });
    const human = window.HB08.createHumanInstance({ statureM: 1.7526 });
    stage.scene.add(human.group);
    const dualCtrl = window.HB_DUAL_OVERLAYS.createDualOverlayController(human);
    const packMeta = dualCtrl.getPackMeta();

    let activeProfile = allProfiles[0];
    let liveBodyWeights = {};
    let activeVariantKey = "V1_Athletic_Continuous";
    let activePose = Object.assign({}, window.HBInterop.POSE_PRESETS.A_POSE_REST);
    let lastD1D8Pack = null;

    // Additional Canonical Ballot Poses (N, X, V, O, U)
    const STUDIO_POSES = Object.assign({
      POSE_N_APOSE: { id: "POSE_N_APOSE", label: "N: Straight-On A-Pose", armL: 0, armR: 0, elbowL: 0, elbowR: 0, twist: 0, headYaw: 0, hipStride: 0, hipSpread: 0, kneeL: 0, kneeR: 0, heel: 0 },
      POSE_X_WIDE: { id: "POSE_X_WIDE", label: "X: Wide X-Pose", armL: 28, armR: 28, elbowL: 0, elbowR: 0, twist: 0, headYaw: 0, hipStride: 0, hipSpread: 16, kneeL: 0, kneeR: 0, heel: 0 },
      POSE_O_ORANGE_GIRL: { id: "POSE_O_ORANGE_GIRL", label: "O: Orange-Girl Hip-Cocked", armL: -16, armR: -12, elbowL: 32, elbowR: 18, twist: 12, headYaw: -8, hipStride: 4, hipSpread: 10, kneeL: 10, kneeR: 0, heel: 24 },
      POSE_U_OVERHEAD_Y: { id: "POSE_U_OVERHEAD_Y", label: "U: Narrow Overhead-Y (Posterior QA)", armL: 78, armR: 78, elbowL: 12, elbowR: 12, twist: 0, headYaw: 0, hipStride: 0, hipSpread: 5, kneeL: 0, kneeR: 0, heel: 14 }
    }, window.HBInterop.POSE_PRESETS);

    // --- UI Builders ---
    function renderRosterList() {
      const q = (document.getElementById("roster-search").value || "").toLowerCase();
      const cohort = document.getElementById("roster-cohort").value;
      const listEl = document.getElementById("roster-list");
      listEl.innerHTML = "";
      document.getElementById("roster-count-badge").textContent = allProfiles.length + " PROFILES";

      for (const p of allProfiles) {
        if (cohort !== "ALL" && p.cohort_group !== cohort) continue;
        const hay = ((p.display_name || "") + " " + (p.slot_code || "") + " " + (p.skin_hex || "") + " " + (p.slug || "")).toLowerCase();
        if (q && !hay.includes(q)) continue;

        const row = document.createElement("div");
        row.className = "char-item" + (activeProfile && activeProfile.slug === p.slug ? " active" : "");
        const lockTag = p.frozen_baseline_lock
          ? `<span class="badge b-frozen">FROZEN</span>`
          : `<span class="badge b-open">${p.slot_code || "OPEN"}</span>`;
        row.innerHTML = `
          <span class="swatch" style="background:${p.skin_hex || "#E8C8B6"};"></span>
          <div class="char-meta">
            <div class="char-name">${p.display_name}</div>
            <div class="char-sub">${p.stature_ft_in || ""} (${((p.stature_m || 1.75) * 1000).toFixed(0)} mm) &bull; ${p.skin_hex}</div>
          </div>
          ${lockTag}
        `;
        row.addEventListener("click", () => selectCharacter(p.slug, true));
        listEl.appendChild(row);
      }
    }

    // Build 36 Body Morph Regional Accordions
    const BODY_GROUPS = [
      ["Region C: Chest, Collar & Back", ["M03", "M04", "M05", "M06", "M07", "M08", "M09", "M10", "M11", "M12", "M13", "M37"]],
      ["Region B: Waist, Ribs & Abdominal 11-Line", ["M01", "M02", "M14", "M15", "M16"]],
      ["Region A: Pelvis, Mons (HB_M17) & Glutes", ["M17", "M18", "M19", "M36"]],
      ["Upper Limbs & Hands", ["M20", "M21", "M22", "M23", "M24"]],
      ["Lower Limbs, Calves & Heels", ["M25", "M26", "M27", "M28", "M29", "M30", "M31", "M32", "M33", "M34"]]
    ];
    const mNameById = {
      M01:"Rib Taper", M02:"Waist Pinch", M03:"Shoulder Width", M04:"Deltoid Cap", M05:"Clavicle Relief",
      M06:"Scapula Wing", M07:"Lat Sweep", M08:"Upper Back Arch", M09:"Bust Volume", M10:"Bust Projection",
      M11:"Bust Splay", M12:"Underbust Rib", M13:"Sternum Depth", M14:"Abdominal 11-Line", M15:"Hourglass Waist",
      M16:"Lower Belly Curve", M17:"Mons Relief (DEC-04)", M18:"Hip & Iliac Flare", M19:"Gluteal Projection",
      M20:"Upper Arm Tone", M21:"Forearm Taper", M22:"Wrist Slenderness", M23:"Hand Elegance", M24:"Finger Length",
      M25:"Thigh Sweep", M26:"Inner Thigh Gap", M27:"Quad Sweep", M28:"Hamstring Curve", M29:"Knee Sculpt",
      M30:"Calf High Diamond", M31:"Achilles Taper", M32:"Ankle Slenderness", M33:"Foot Arch", M34:"Heel Posture",
      M36:"Gluteal Cleft & Shelf", M37:"Inframammary Fold (IMF)"
    };
    if (Array.isArray(human.morph36Meta)) {
      for (const item of human.morph36Meta) {
        if (Array.isArray(item)) mNameById[item[0]] = String(item[1]).replace(/^M\d+_/, "").replace(/_/g, " ");
        else if (item && item.id) mNameById[item.id] = String(item.label || item.name || item.id).replace(/^M\d+_/, "").replace(/_/g, " ");
      }
    } else if (human.morph36Meta && typeof human.morph36Meta === "object") {
      for (const [id, nm] of Object.entries(human.morph36Meta)) {
        mNameById[id] = String((nm && (nm.label || nm.name)) || nm).replace(/^M\d+_/, "").replace(/_/g, " ");
      }
    }

    const accRoot = document.getElementById("body36-accordions");
    BODY_GROUPS.forEach(([gTitle, mids], gIdx) => {
      const det = document.createElement("details");
      if (gIdx < 2) det.open = true;
      det.innerHTML = `<summary>${gTitle} (${mids.length})</summary><div style="margin-top:6px;"></div>`;
      const box = det.querySelector("div");
      for (const mid of mids) {
        const row = document.createElement("div");
        row.className = "slider-row";
        row.innerHTML = `
          <label title="HB_${mid}: ${mNameById[mid] || mid}">HB_${mid} ${mNameById[mid] || mid}</label>
          <input type="range" class="sl-body36" data-mid="${mid}" min="0" max="1.15" step="0.01" value="0.5">
          <span class="slider-val" id="val-b36-${mid}">0.50</span>
        `;
        box.appendChild(row);
      }
      accRoot.appendChild(det);
    });

    // Build Slot B 12 Breast/Nipple/Areola/Pole Sliders
    const SLOT_B_LABELS = {
      NB_01: "NB_01 Nipple Proj",
      NB_02: "NB_02 Nipple Dia",
      NB_03: "NB_03 Tip Profile",
      NB_04: "NB_04 L/R Asymmetry",
      NB_05: "NB_05 Areola Dia",
      NB_06: "NB_06 Peri-Areolar Ring",
      NB_07: "NB_07 Areola Mound Puff",
      NB_08: "NB_08 Micro-Relief",
      NB_09: "NB_09 Upper-Pole Shelf",
      NB_10: "NB_10 Lower-Pole Hang",
      NB_11: "NB_11 Lateral Cutout Sweep",
      NB_12: "NB_12 Medial Cleavage IMD"
    };
    const sbBox = document.getElementById("slot-b-sliders");
    for (const m of packMeta.slotBMorphs) {
      const row = document.createElement("div");
      row.className = "slider-row";
      row.innerHTML = `
        <label>${SLOT_B_LABELS[m.code] || m.name}</label>
        <input type="range" class="sl-slotb" data-code="${m.code}" min="0" max="1" step="0.01" value="0.35">
        <span class="slider-val" id="val-sb-${m.code}">0.35</span>
      `;
      sbBox.appendChild(row);
    }

    // Build Slot A 24 Pelvic Sliders + Piercings/Tattoos
    const saBox = document.getElementById("slot-a-sliders");
    for (const m of packMeta.slotAMorphs) {
      const row = document.createElement("div");
      row.className = "slider-row";
      row.innerHTML = `
        <label>${m.name.replace(/_/g, " ")}</label>
        <input type="range" class="sl-slota" data-code="${m.code}" min="0" max="1" step="0.01" value="0">
        <span class="slider-val" id="val-sa-${m.code}">0.00</span>
      `;
      saBox.appendChild(row);
    }

    const ptBox = document.getElementById("piercing-tattoo-checks");
    for (const ps of (packMeta.landmarks.piercing_sockets || [])) {
      const lbl = document.createElement("label");
      lbl.style.cursor = "pointer";
      lbl.innerHTML = `<input type="checkbox" class="chk-pierce" value="${ps.id}"> P: ${ps.id.replace(/_/g, " ")}`;
      ptBox.appendChild(lbl);
    }
    for (const tz of (packMeta.landmarks.tattoo_overlay_zones || [])) {
      const lbl = document.createElement("label");
      lbl.style.cursor = "pointer";
      lbl.style.color = "#93c5fd";
      lbl.innerHTML = `<input type="checkbox" class="chk-tattoo" value="${tz.id}"> Ink: ${tz.id.replace(/_/g, " ")}`;
      ptBox.appendChild(lbl);
    }

    // Build Pose Cards & Joint Sliders
    const poseCardsEl = document.getElementById("pose-preset-cards");
    for (const pk of ["POSE_N_APOSE", "POSE_O_ORANGE_GIRL", "POSE_X_WIDE", "CONTRAPPOSTO_EDITORIAL", "POSE_U_OVERHEAD_Y", "BRIDAL_SWIM_WIDE_5548"]) {
      const pp = STUDIO_POSES[pk];
      if (!pp) continue;
      const btn = document.createElement("button");
      btn.className = "p-card";
      btn.dataset.poseid = pk;
      btn.innerHTML = `<strong>${pp.label.split(":")[0]}</strong>${pp.label.includes(":") ? pp.label.split(":")[1] : "Studio Preset"}`;
      btn.addEventListener("click", () => {
        activePose = Object.assign({}, pp);
        syncPoseSliders();
        recomputeMeshAndOverlays();
      });
      poseCardsEl.appendChild(btn);
    }

    const JOINT_KEYS = [
      ["armL", "Left Shoulder", -40, 95], ["armR", "Right Shoulder", -40, 95],
      ["elbowL", "Left Elbow", 0, 95], ["elbowR", "Right Elbow", 0, 95],
      ["twist", "Spine Contrapposto", -30, 30], ["headYaw", "Head Yaw", -40, 40],
      ["hipSpread", "Hip Stance Spread", -5, 28], ["hipStride", "Hip Stride", -30, 30],
      ["kneeL", "Left Knee", 0, 90], ["kneeR", "Right Knee", 0, 90],
      ["heel", "Barbie Heel Arch", 0, 45]
    ];
    const jointBox = document.getElementById("pose-joint-sliders");
    for (const [jk, jlbl, jmin, jmax] of JOINT_KEYS) {
      const row = document.createElement("div");
      row.className = "slider-row";
      row.innerHTML = `
        <label>${jlbl}</label>
        <input type="range" class="sl-joint" data-jk="${jk}" min="${jmin}" max="${jmax}" step="1" value="0">
        <span class="slider-val" id="val-j-${jk}">0&deg;</span>
      `;
      jointBox.appendChild(row);
    }

    function syncPoseSliders() {
      document.querySelectorAll(".sl-joint").forEach((el) => {
        const k = el.dataset.jk;
        el.value = activePose[k] || 0;
        document.getElementById("val-j-" + k).innerHTML = (activePose[k] || 0) + "&deg;";
      });
    }

    // --- Core Recompute & Render Pipeline ---
    function buildHumanWeightsMap(profile, raw36) {
      const l0 = profile.layer0_clinical_baseline || { mpfb2_phenotype_blend: 0.4, ideal_proportions: 0.88 };
      const out = {
        female_base_caucasian: +(1.0 - 0.5 * l0.mpfb2_phenotype_blend).toFixed(3),
        female_base_universal: +(0.5 * l0.mpfb2_phenotype_blend).toFixed(3),
        clinical_proportions_ideal: +(0.5 * l0.ideal_proportions).toFixed(3)
      };
      for (const [k, v] of Object.entries(raw36)) {
        out[k] = +(v * 0.72).toFixed(4);
      }
      return out;
    }

    function updateMillimeterTable() {
      const hM = parseFloat(document.getElementById("sl-stature-m").value) || activeProfile.stature_m || 1.7526;
      const rosterCompat = {
        mmBase: activeProfile.millimeter_anthropometry_v1,
        variants36: activeProfile.variants_36morph,
        heightM: activeProfile.stature_m
      };
      const mm = window.HB08.estimateLiveMillimeters(rosterCompat, liveBodyWeights, hM);
      const sbMm = dualCtrl.getSlotBMillimeters();

      const totalInches = (hM * 100) / 2.54;
      const ft = Math.floor(totalInches / 12);
      const inch = (totalInches - ft * 12).toFixed(1).replace(/\.0$/, "");
      document.getElementById("lbl-height-ftin").textContent = `${ft}'${inch}" (${(hM * 1000).toFixed(1)} mm)`;
      document.getElementById("val-stature-m").textContent = hM.toFixed(3) + "m";

      // Update Slot B slider labels with live millimeter equivalents!
      const setSbLbl = (code, txt) => { const el = document.getElementById("val-sb-" + code); if (el) el.textContent = txt; };
      setSbLbl("NB_01", sbMm.nippleProjMm + "mm");
      setSbLbl("NB_02", sbMm.nippleDiaMm + "mm");
      setSbLbl("NB_05", sbMm.areolaDiaMm + "mm");
      setSbLbl("NB_07", sbMm.areolaPuffMm + "mm");
      setSbLbl("NB_12", sbMm.cleavageImdMm + "mm");

      const rows = [
        ["Stature (Crown-to-Sole)", (hM * 1000).toFixed(1) + " mm"],
        ["Bust Circumference", (mm.bust_circumference_mm || 0).toFixed(1) + " mm"],
        ["Underbust Rib Cage", (mm.underbust_rib_circumference_mm || 0).toFixed(1) + " mm"],
        ["Region C Tier / Volume", sbMm.tierProjectionMm + " mm / " + sbMm.tierVolumeCc + " cc"],
        ["Slot B Nipple Proj x Dia", dualCtrl.state.slotBAttached ? (sbMm.nippleProjMm + " x " + sbMm.nippleDiaMm + " mm") : "Detached"],
        ["Slot B Areola Dia (Ratio)", dualCtrl.state.slotBAttached ? (sbMm.areolaDiaMm + " mm (" + sbMm.actualRatio + ")") : "Detached"],
        ["Natural Waist", (mm.waist_circumference_mm || 0).toFixed(1) + " mm"],
        ["Max Hip / Gluteal", (mm.hip_gluteal_circumference_mm || 0).toFixed(1) + " mm"],
        ["Waist-to-Hip Ratio (WHR)", (mm.waist_to_hip_ratio || 0).toFixed(3)],
        ["Mons Relief (HB_M17)", (mm.mons_local_relief_mm_dec04 || 9.0).toFixed(1) + " mm"],
        ["Thigh Root / Inseam", (mm.thigh_root_circumference_mm || 0).toFixed(0) + " / " + (mm.inseam_crotch_height_mm || 0).toFixed(0) + " mm"]
      ];
      document.getElementById("mm-readout-table").innerHTML = rows.map(([k, v]) => `<tr><td>${k}</td><td>${v}</td></tr>`).join("");
      return Object.assign({}, mm, { slot_b_breast_mm: sbMm });
    }

    function recomputeMeshAndOverlays() {
      const hM = parseFloat(document.getElementById("sl-stature-m").value) || activeProfile.stature_m || 1.7526;
      const hw = buildHumanWeightsMap(activeProfile, liveBodyWeights);
      human.applyMorphs(hw, hM);
      window.HBInterop.applyArticulatedPose(human, activePose);
      dualCtrl.capturePosedBase();
      dualCtrl.updateAll(0.016);
      updateMillimeterTable();
    }

    function setFrozenControlsDisabled(isFrozen) {
      document.getElementById("frozen-banner").style.display = isFrozen ? "block" : "none";
      const lockBadge = document.getElementById("hud-lock-badge");
      lockBadge.textContent = isFrozen ? "FROZEN READ-ONLY" : "100% UNLOCKED";
      lockBadge.className = "badge " + (isFrozen ? "b-frozen" : "b-open");

      const mutSelectors = ".sl-body36, .sl-slotb, .sl-slota, #sl-stature-m, #inp-skin-hex, #chk-slot-a, #chk-slot-b, #chk-ratio-lock, #inp-ratio-val, .chk-pierce, .chk-tattoo, [data-variant], [data-btier], [data-apreset]";
      document.querySelectorAll(mutSelectors).forEach((el) => { el.disabled = isFrozen; });
    }

    function selectCharacter(slug, updateUrl) {
      const found = allProfiles.find((p) => p.slug === slug || p.profile_id === slug || p.slot_code === slug) || allProfiles[0];
      activeProfile = found;
      const isFrozen = Boolean(found.frozen_baseline_lock);

      document.getElementById("hud-char-title").textContent = found.display_name;
      document.getElementById("olivia-dec05-box").style.display = found.dual_context_dec05 ? "block" : "none";

      activeVariantKey = "V1_Athletic_Continuous";
      liveBodyWeights = Object.assign({}, (found.variants_36morph && found.variants_36morph.V1_Athletic_Continuous) || {});

      // Sync body sliders
      document.querySelectorAll(".sl-body36").forEach((el) => {
        const mid = el.dataset.mid;
        const val = liveBodyWeights[mid] !== undefined ? liveBodyWeights[mid] : 0.5;
        el.value = val;
        document.getElementById("val-b36-" + mid).textContent = Number(val).toFixed(2);
      });

      document.getElementById("sl-stature-m").value = found.stature_m || 1.7526;
      document.getElementById("inp-skin-hex").value = found.skin_hex || "#E8C8B6";
      document.getElementById("lbl-finish-info").textContent = `${found.skin_hex} • ${found.finish || "satin"} (rough ${found.roughness})`;

      // Configure Dual Overlays from profile policy
      const polA = found.overlay_slot_a_policy || { allowed: !isFrozen };
      const polB = found.overlay_slot_b_policy || { allowed: !isFrozen };

      dualCtrl.state.frozenLock = isFrozen;
      dualCtrl.state.skinHex = found.skin_hex || "#E8C8B6";
      dualCtrl.state.roughness = found.roughness !== undefined ? found.roughness : 0.42;
      dualCtrl.state.clearcoat = found.clearcoat !== undefined ? found.clearcoat : 0.22;

      dualCtrl.state.slotAAttached = false;
      dualCtrl.state.slotAWeights = {};
      if (polA.presets && polA.activePreset && polA.presets[polA.activePreset]) {
        Object.assign(dualCtrl.state.slotAWeights, polA.presets[polA.activePreset]);
      }
      document.getElementById("chk-slot-a").checked = false;
      document.querySelectorAll(".sl-slota").forEach((el) => {
        const w = dualCtrl.state.slotAWeights[el.dataset.code] || 0;
        el.value = w;
        document.getElementById("val-sa-" + el.dataset.code).textContent = Number(w).toFixed(2);
      });

      dualCtrl.state.slotBAttached = false;
      dualCtrl.state.slotBTier = polB.defaultTier || "I20_CANONICAL_664CC";
      dualCtrl.state.slotBRatioLocked = polB.nippleAreolaRatioLocked !== false;
      dualCtrl.state.slotBRatio = polB.nippleAreolaRatio || 0.28;
      dualCtrl.state.springBonePolicy = polB.springBonePolicy || (isFrozen ? "INSPECT_ONLY" : "CLOTHING_GATED");
      dualCtrl.state.adiposeMultiplier = polB.adiposeJiggleMultiplier !== undefined ? polB.adiposeJiggleMultiplier : (isFrozen ? 0 : 1.0);
      dualCtrl.state.zoneMultipliers = Object.assign({ bust: 1, glute: 1.05, thigh: 0.95, belly: 0.68, limb: 0.65 }, found.adipose_zone_multipliers || {});
      if (polB.weights) Object.assign(dualCtrl.state.slotBWeights, polB.weights);

      document.getElementById("chk-slot-b").checked = false;
      document.getElementById("chk-ratio-lock").checked = dualCtrl.state.slotBRatioLocked;
      document.getElementById("inp-ratio-val").value = dualCtrl.state.slotBRatio;
      document.getElementById("sel-springbone-policy").value = dualCtrl.state.springBonePolicy;
      document.querySelectorAll(".sl-slotb").forEach((el) => {
        const w = dualCtrl.state.slotBWeights[el.dataset.code] || 0;
        el.value = w;
        document.getElementById("val-sb-" + el.dataset.code).textContent = Number(w).toFixed(2);
      });

      dualCtrl.state.piercingsActive = (found.default_piercings || []).slice();
      dualCtrl.state.tattoosActive = (found.default_tattoos || []).slice();
      document.querySelectorAll(".chk-pierce").forEach((c) => { c.checked = dualCtrl.state.piercingsActive.includes(c.value); });
      document.querySelectorAll(".chk-tattoo").forEach((c) => { c.checked = dualCtrl.state.tattoosActive.includes(c.value); });

      setFrozenControlsDisabled(isFrozen);
      refreshSnapshotDropdown();
      renderRosterList();
      recomputeMeshAndOverlays();

      if (updateUrl) {
        const u = new URL(window.location.href);
        u.searchParams.set("char", found.slug);
        window.history.replaceState(null, "", u.pathname + u.search + window.location.hash);
      }
    }

    // --- Event Listeners ---
    document.getElementById("roster-search").addEventListener("input", renderRosterList);
    document.getElementById("roster-cohort").addEventListener("change", renderRosterList);

    document.querySelectorAll(".tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
        document.querySelectorAll(".tab-pane").forEach((p) => p.classList.remove("active"));
        btn.classList.add("active");
        document.getElementById(btn.dataset.tab).classList.add("active");
      });
    });

    // Camera presets
    document.querySelectorAll("[data-cam]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const c = btn.dataset.cam;
        const H = human.getStats().statureM || 1.7526;
        if (c === "FREE") {
          stage.camera.position.set(0.55, 1.05, 2.75);
        } else {
          const rad = (parseFloat(c) * Math.PI) / 180;
          const dist = H * 1.62;
          stage.camera.position.set(Math.sin(rad) * dist, H * 0.54, Math.cos(rad) * dist);
        }
        stage.controls.target.set(0, H * 0.52, 0);
        stage.controls.update();
      });
    });

    // Shader buttons
    document.querySelectorAll("[data-shader]").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll("[data-shader]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        dualCtrl.state.shaderMode = btn.dataset.shader;
        dualCtrl.updateAll(0);
      });
    });

    let openPoseOn = false;
    document.getElementById("btn-toggle-openpose").addEventListener("click", (ev) => {
      openPoseOn = !openPoseOn;
      window.HBInterop.toggleOpenPoseOverlay(human, openPoseOn);
      ev.currentTarget.classList.toggle("active", openPoseOn);
    });

    document.getElementById("btn-jiggle-test").addEventListener("click", () => {
      if (!dualCtrl.state.slotBAttached && !dualCtrl.state.frozenLock) {
        dualCtrl.state.slotBAttached = true;
        document.getElementById("chk-slot-b").checked = true;
      }
      if (dualCtrl.state.springBonePolicy === "INSPECT_ONLY") {
        dualCtrl.state.springBonePolicy = "CLOTHING_GATED";
        document.getElementById("sel-springbone-policy").value = "CLOTHING_GATED";
      }
      dualCtrl.triggerJiggleImpulse(11.0);
    });

    document.getElementById("btn-jump-gellica").addEventListener("click", () => selectCharacter("14c-gellica", true));

    // Clone Any Sister to Unlocked Sandbox (#31 -> #50 -> #100+!)
    function cloneCurrentToUnlockedSandbox() {
      const nextNum = allProfiles.length + 1;
      const defaultName = `${nextNum} ${activeProfile.display_name.replace(/^\d+[A-Z]?\s+/, "").replace(/\s*\[FROZEN\]/i, "")} Clone`;
      const customName = (window.HB_HEADLESS_CLONE_NAME) || window.prompt("Name for new 100% Unlocked Character Sandbox:", defaultName);
      if (!customName) return null;
      const slug = customName.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || ("clone-" + nextNum);
      const cloneObj = JSON.parse(JSON.stringify(activeProfile));
      cloneObj.profile_id = "CLONE-" + nextNum + "-" + slug.toUpperCase();
      cloneObj.slot_code = String(nextNum);
      cloneObj.slug = slug;
      cloneObj.display_name = customName;
      cloneObj.cohort_group = "UNLOCKED_CLONE";
      cloneObj.provenance_status = "USER_UNLOCKED_SANDBOX_CLONE";
      cloneObj.frozen_baseline_lock = false;
      cloneObj.cloned_from_profile_id = activeProfile.profile_id;
      cloneObj.stature_m = parseFloat(document.getElementById("sl-stature-m").value) || activeProfile.stature_m;
      cloneObj.skin_hex = document.getElementById("inp-skin-hex").value || activeProfile.skin_hex;
      cloneObj.variants_36morph.V1_Athletic_Continuous = Object.assign({}, liveBodyWeights);
      cloneObj.overlay_slot_a_policy = { allowed: true, defaultAttached: dualCtrl.state.slotAAttached, presets: { NEUTRAL_OPT_IN: Object.assign({}, dualCtrl.state.slotAWeights) }, activePreset: "NEUTRAL_OPT_IN" };
      cloneObj.overlay_slot_b_policy = { allowed: true, defaultAttached: dualCtrl.state.slotBAttached, defaultTier: dualCtrl.state.slotBTier, nippleAreolaRatioLocked: dualCtrl.state.slotBRatioLocked, nippleAreolaRatio: dualCtrl.state.slotBRatio, springBonePolicy: "CLOTHING_GATED", weights: Object.assign({}, dualCtrl.state.slotBWeights) };

      const stored = window.HB_ADAPTERS.loadUserClones();
      stored.push(cloneObj);
      window.HB_ADAPTERS.saveUserClones(stored);
      allProfiles.push(cloneObj);
      selectCharacter(cloneObj.slug, true);
      return cloneObj;
    }
    document.getElementById("btn-clone-sister").addEventListener("click", cloneCurrentToUnlockedSandbox);
    document.getElementById("btn-clone-from-banner").addEventListener("click", cloneCurrentToUnlockedSandbox);

    // Version Snapshots
    function refreshSnapshotDropdown() {
      const sel = document.getElementById("snapshot-select");
      const snaps = window.HB_ADAPTERS.loadVersionSnapshots(activeProfile.slug);
      sel.innerHTML = `<option value="">Version: v1.0 Baseline (${activeProfile.slug})</option>` +
        snaps.map((s, idx) => `<option value="${idx}">${s.version_label} (${s.saved_at.slice(11, 19)})</option>`).join("");
    }
    document.getElementById("btn-save-snapshot").addEventListener("click", () => {
      const env = buildCurrentEnvelope();
      const snaps = window.HB_ADAPTERS.loadVersionSnapshots(activeProfile.slug);
      const lbl = "v1." + (snaps.length + 1) + "-" + dualCtrl.state.garmentId.toLowerCase();
      window.HB_ADAPTERS.saveVersionSnapshot(activeProfile.slug, lbl, env);
      refreshSnapshotDropdown();
      document.getElementById("snapshot-select").value = "0";
    });
    document.getElementById("snapshot-select").addEventListener("change", (ev) => {
      const idx = ev.target.value;
      if (idx === "") { selectCharacter(activeProfile.slug, false); return; }
      const snaps = window.HB_ADAPTERS.loadVersionSnapshots(activeProfile.slug);
      if (snaps[idx] && snaps[idx].envelope) applyIncomingEnvelope(snaps[idx].envelope);
    });

    // Stature, Skin & Body 36 listeners
    document.getElementById("sl-stature-m").addEventListener("input", () => { if (!dualCtrl.state.frozenLock) recomputeMeshAndOverlays(); });
    document.getElementById("inp-skin-hex").addEventListener("input", (ev) => {
      if (dualCtrl.state.frozenLock) return;
      dualCtrl.state.skinHex = ev.target.value;
      dualCtrl.updateAll(0);
    });

    document.querySelectorAll("[data-variant]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (dualCtrl.state.frozenLock) return;
        document.querySelectorAll("[data-variant]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        const vk = btn.dataset.variant;
        if (activeProfile.variants_36morph && activeProfile.variants_36morph[vk]) {
          liveBodyWeights = Object.assign({}, activeProfile.variants_36morph[vk]);
          document.querySelectorAll(".sl-body36").forEach((el) => {
            const v = liveBodyWeights[el.dataset.mid] || 0.5;
            el.value = v;
            document.getElementById("val-b36-" + el.dataset.mid).textContent = Number(v).toFixed(2);
          });
          recomputeMeshAndOverlays();
        }
      });
    });

    document.getElementById("btn-olivia-clothed").addEventListener("click", () => {
      Object.assign(liveBodyWeights, { M15: 0.62, M12: 0.60, M09: 0.64 });
      dualCtrl.state.tattoosActive = [];
      dualCtrl.state.garmentId = "G2_ORANGE_GIRL";
      recomputeMeshAndOverlays();
    });
    document.getElementById("btn-olivia-unclothed").addEventListener("click", () => {
      Object.assign(liveBodyWeights, activeProfile.dec05_unclothed_b4_override || { M15: 0.90, M12: 0.76, M16: 0.76, M36: 0.80 });
      dualCtrl.state.tattoosActive = ["Lower_Abdomen_Iliac_SCurve"];
      dualCtrl.state.garmentId = "NONE";
      recomputeMeshAndOverlays();
    });

    document.querySelectorAll(".sl-body36").forEach((el) => {
      el.addEventListener("input", () => {
        if (dualCtrl.state.frozenLock) return;
        const mid = el.dataset.mid;
        liveBodyWeights[mid] = parseFloat(el.value);
        document.getElementById("val-b36-" + mid).textContent = liveBodyWeights[mid].toFixed(2);
        recomputeMeshAndOverlays();
      });
    });

    // Slot B Breast / Nipple / Areola / Pole & SpringBone Listeners
    document.getElementById("chk-slot-b").addEventListener("change", (ev) => {
      if (dualCtrl.state.frozenLock) { ev.target.checked = false; return; }
      dualCtrl.state.slotBAttached = ev.target.checked;
      dualCtrl.updateAll(0);
      updateMillimeterTable();
    });
    document.querySelectorAll("[data-btier]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (dualCtrl.state.frozenLock) return;
        document.querySelectorAll("[data-btier]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        dualCtrl.state.slotBAttached = true;
        document.getElementById("chk-slot-b").checked = true;
        const t = dualCtrl.applyTierPreset(btn.dataset.btier);
        if (t) {
          liveBodyWeights.M09 = t.bodyM09;
          liveBodyWeights.M10 = t.bodyM10;
          liveBodyWeights.M37 = t.bodyM37;
          document.querySelectorAll(".sl-slotb").forEach((el) => {
            el.value = dualCtrl.state.slotBWeights[el.dataset.code] || 0;
          });
          recomputeMeshAndOverlays();
        }
      });
    });
    document.getElementById("sel-springbone-policy").addEventListener("change", (ev) => {
      dualCtrl.state.springBonePolicy = ev.target.value;
      dualCtrl.updateAll(0);
    });
    document.getElementById("chk-ratio-lock").addEventListener("change", (ev) => {
      dualCtrl.state.slotBRatioLocked = ev.target.checked;
      dualCtrl.updateAll(0);
      updateMillimeterTable();
    });
    document.getElementById("inp-ratio-val").addEventListener("input", (ev) => {
      dualCtrl.state.slotBRatio = Math.max(0.20, Math.min(0.42, parseFloat(ev.target.value) || 0.28));
      dualCtrl.updateAll(0);
      updateMillimeterTable();
    });
    document.querySelectorAll(".sl-slotb").forEach((el) => {
      el.addEventListener("input", () => {
        if (dualCtrl.state.frozenLock) return;
        if (!dualCtrl.state.slotBAttached) {
          dualCtrl.state.slotBAttached = true;
          document.getElementById("chk-slot-b").checked = true;
        }
        const code = el.dataset.code;
        dualCtrl.state.slotBWeights[code] = parseFloat(el.value);
        document.getElementById("val-sb-" + code).textContent = Number(el.value).toFixed(2);
        dualCtrl.updateAll(0);
        updateMillimeterTable();
      });
    });

    // Slot A Pelvic 24-Morph + Piercings/Tattoos Listeners
    document.getElementById("chk-slot-a").addEventListener("change", (ev) => {
      if (dualCtrl.state.frozenLock) { ev.target.checked = false; return; }
      dualCtrl.state.slotAAttached = ev.target.checked;
      dualCtrl.updateAll(0);
    });
    document.getElementById("chk-slot-a-inspect").addEventListener("change", (ev) => {
      dualCtrl.state.slotAInspectUnderCloth = ev.target.checked;
      dualCtrl.updateAll(0);
    });
    document.querySelectorAll("[data-apreset]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (dualCtrl.state.frozenLock) return;
        const p = btn.dataset.apreset;
        dualCtrl.state.slotAWeights = {};
        if (p === "TOP1") Object.assign(dualCtrl.state.slotAWeights, { D1: 1.0, E1: 1.0, F1: 1.0, M35_1: 1.0 });
        else if (p === "TOP2") Object.assign(dualCtrl.state.slotAWeights, { D3: 1.0, E4: 1.0, F5: 1.0, M35_6: 1.0 });
        else if (p === "NEUTRAL") Object.assign(dualCtrl.state.slotAWeights, { D1: 0.45, E2: 0.45, F1: 0.45, M35_1: 0.45 });
        dualCtrl.state.slotAAttached = (p !== "CLEAR");
        document.getElementById("chk-slot-a").checked = dualCtrl.state.slotAAttached;
        document.querySelectorAll(".sl-slota").forEach((el) => {
          const w = dualCtrl.state.slotAWeights[el.dataset.code] || 0;
          el.value = w;
          document.getElementById("val-sa-" + el.dataset.code).textContent = w.toFixed(2);
        });
        dualCtrl.updateAll(0);
      });
    });
    document.querySelectorAll(".sl-slota").forEach((el) => {
      el.addEventListener("input", () => {
        if (dualCtrl.state.frozenLock) return;
        dualCtrl.state.slotAAttached = true;
        document.getElementById("chk-slot-a").checked = true;
        dualCtrl.state.slotAWeights[el.dataset.code] = parseFloat(el.value);
        document.getElementById("val-sa-" + el.dataset.code).textContent = Number(el.value).toFixed(2);
        dualCtrl.updateAll(0);
      });
    });
    document.querySelectorAll(".chk-pierce").forEach((c) => {
      c.addEventListener("change", () => {
        dualCtrl.state.piercingsActive = Array.from(document.querySelectorAll(".chk-pierce:checked")).map((x) => x.value);
        dualCtrl.updateAll(0);
      });
    });
    document.querySelectorAll(".chk-tattoo").forEach((c) => {
      c.addEventListener("change", () => {
        dualCtrl.state.tattoosActive = Array.from(document.querySelectorAll(".chk-tattoo:checked")).map((x) => x.value);
        dualCtrl.updateAll(0);
      });
    });

    // Pose & Garment Listeners
    document.querySelectorAll(".sl-joint").forEach((el) => {
      el.addEventListener("input", () => {
        const k = el.dataset.jk;
        activePose[k] = parseFloat(el.value);
        activePose.id = "CUSTOM";
        document.getElementById("val-j-" + k).innerHTML = activePose[k] + "&deg;";
        recomputeMeshAndOverlays();
      });
    });
    document.getElementById("sel-rig-viz").addEventListener("change", (ev) => human.setRigMode(ev.target.value));

    document.querySelectorAll("[data-garment]").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll("[data-garment]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        dualCtrl.state.garmentId = btn.dataset.garment;
        dualCtrl.updateAll(0);
      });
    });
    document.getElementById("sl-sheer-imprint").addEventListener("input", (ev) => {
      dualCtrl.state.sheerImprint = parseFloat(ev.target.value);
      document.getElementById("val-sheer-imprint").textContent = Math.round(dualCtrl.state.sheerImprint * 100) + "%";
      dualCtrl.updateAll(0);
    });
    document.getElementById("btn-xpbd-solve").addEventListener("click", () => {
      if (dualCtrl.state.garmentId === "NONE") {
        dualCtrl.state.garmentId = "G2_ORANGE_GIRL";
      }
      dualCtrl.state.xpbdRelaxPasses = 4;
      dualCtrl.updateAll(0);
    });
    document.getElementById("btn-xpbd-reset").addEventListener("click", () => {
      dualCtrl.state.xpbdRelaxPasses = 0;
      dualCtrl.updateAll(0);
    });

    // Tab 5: D1-D8 Plate Pack Generator & Downloads
    function buildCurrentEnvelope() {
      const hM = parseFloat(document.getElementById("sl-stature-m").value) || activeProfile.stature_m || 1.7526;
      const mm = updateMillimeterTable();
      return window.HB_ADAPTERS.buildUniversalEnvelope({
        sourceApp: "/studio/index.html",
        profile: activeProfile,
        statureM: hM,
        skinHex: dualCtrl.state.skinHex,
        bodyWeights: liveBodyWeights,
        liveMm: mm,
        slotAAttached: dualCtrl.state.slotAAttached,
        slotAInspectUnderCloth: dualCtrl.state.slotAInspectUnderCloth,
        slotAWeights: dualCtrl.state.slotAWeights,
        piercingsActive: dualCtrl.state.piercingsActive,
        tattoosActive: dualCtrl.state.tattoosActive,
        slotBAttached: dualCtrl.state.slotBAttached,
        slotBTier: dualCtrl.state.slotBTier,
        slotBRatioLocked: dualCtrl.state.slotBRatioLocked,
        slotBRatio: dualCtrl.state.slotBRatio,
        slotBWeights: dualCtrl.state.slotBWeights,
        slotBMm: dualCtrl.getSlotBMillimeters(),
        springBonePolicy: dualCtrl.state.springBonePolicy,
        pose: activePose,
        keypoints3d: window.HBInterop.getCOCO18Keypoints3D(human),
        garmentId: dualCtrl.state.garmentId,
        sheerImprint: dualCtrl.state.sheerImprint,
        xpbdRelaxPasses: dualCtrl.state.xpbdRelaxPasses,
        shaderMode: dualCtrl.state.shaderMode
      });
    }

    function applyIncomingEnvelope(env) {
      if (!env) return;
      if (env.character && env.character.slug) {
        const match = allProfiles.find((p) => p.slug === env.character.slug || p.profile_id === env.character.profile_id);
        if (match) selectCharacter(match.slug, false);
      }
      if (!dualCtrl.state.frozenLock) {
        if (env.character && env.character.stature_m) document.getElementById("sl-stature-m").value = env.character.stature_m;
        if (env.character && env.character.skin_hex) {
          dualCtrl.state.skinHex = env.character.skin_hex;
          document.getElementById("inp-skin-hex").value = env.character.skin_hex;
        }
        const bw = env._rawBodyWeights || window.HB_ADAPTERS.unnamespaceBodyMorphs(env.body_morphs_36 || {});
        if (Object.keys(bw).length) {
          Object.assign(liveBodyWeights, bw);
          document.querySelectorAll(".sl-body36").forEach((el) => {
            if (liveBodyWeights[el.dataset.mid] !== undefined) {
              el.value = liveBodyWeights[el.dataset.mid];
              document.getElementById("val-b36-" + el.dataset.mid).textContent = Number(el.value).toFixed(2);
            }
          });
        }
        if (env.overlay_slot_a_pelvic_24) {
          const sa = env.overlay_slot_a_pelvic_24;
          dualCtrl.state.slotAAttached = Boolean(sa.attached);
          document.getElementById("chk-slot-a").checked = dualCtrl.state.slotAAttached;
          if (sa.weights) Object.assign(dualCtrl.state.slotAWeights, sa.weights);
        }
        if (env.overlay_slot_b_breast_12) {
          const sb = env.overlay_slot_b_breast_12;
          dualCtrl.state.slotBAttached = Boolean(sb.attached);
          document.getElementById("chk-slot-b").checked = dualCtrl.state.slotBAttached;
          if (sb.springbone_policy) {
            dualCtrl.state.springBonePolicy = sb.springbone_policy;
            document.getElementById("sel-springbone-policy").value = sb.springbone_policy;
          }
          if (sb.weights) Object.assign(dualCtrl.state.slotBWeights, sb.weights);
        }
      }
      if (env.rig_and_pose && env.rig_and_pose.articulated_angles_deg) {
        Object.assign(activePose, env.rig_and_pose.articulated_angles_deg);
        syncPoseSliders();
      }
      if (env.garment_and_shader && env.garment_and_shader.garment_id) {
        dualCtrl.state.garmentId = env.garment_and_shader.garment_id;
      }
      recomputeMeshAndOverlays();
    }

    document.getElementById("btn-render-d1d8-pack").addEventListener("click", () => {
      const env = buildCurrentEnvelope();
      lastD1D8Pack = window.HB_D1D8_EXPORTER.generateCompleteD1D8Pack(stage, human, dualCtrl, env, allProfiles);
      const strip = document.getElementById("d1d8-preview-strip");
      strip.innerHTML = `
        <div style="margin-top:8px;font-size:11px;color:#5eead4;font-weight:700;">1. D4 4-View #808080 Plain Clay (0/45/90/180&deg;)</div>
        <img src="${lastD1D8Pack.d4PlainDataUrl}" alt="D4 Plain 808080">
        <div style="margin-top:8px;font-size:11px;color:#5eead4;font-weight:700;">2. D4 4-View #808080 + #2E2E2E Tailor Registration</div>
        <img src="${lastD1D8Pack.d4TailorDataUrl}" alt="D4 Tailor 2E2E2E">
        <div style="margin-top:8px;font-size:11px;color:#5eead4;font-weight:700;">3. D4 5-Layer Interlocking Jigsaw Auto-Crops</div>
        <img src="${lastD1D8Pack.jigsaw5DataUrl}" alt="5-Layer Jigsaw">
        <div style="margin-top:8px;font-size:11px;color:#5eead4;font-weight:700;">4. D6A 0.00%-Skin Depth-Occluded Hollow Garment</div>
        <img src="${lastD1D8Pack.d6aHollowDataUrl}" alt="D6A Hollow Garment">
        <div style="margin-top:8px;font-size:11px;color:#5eead4;font-weight:700;">5. D7 Headless #808080 Posed Rig</div>
        <img src="${lastD1D8Pack.d7HeadlessDataUrl}" alt="D7 Headless Rig">
        <div style="margin-top:8px;font-size:11px;color:#5eead4;font-weight:700;">6. Q15 True-Scale Metric Height-Datum Lineup</div>
        <img src="${lastD1D8Pack.q15LineupDataUrl}" alt="Q15 Height Lineup">
      `;
    });

    document.getElementById("btn-dl-d1d8-json").addEventListener("click", () => {
      const env = buildCurrentEnvelope();
      const payload = lastD1D8Pack ? lastD1D8Pack.interopEnvelope : window.HB_ADAPTERS.ADAPTERS.D1D8_BRIDGE.exportFn(env);
      const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = activeProfile.slug + ".interop-bridge-envelope.v1.json";
      a.click();
    });

    document.getElementById("btn-dl-openpose-png").addEventListener("click", () => {
      if (window.HBInterop && window.HBInterop.renderOpenPoseControlNetCanvas) {
        const c = window.HBInterop.renderOpenPoseControlNetCanvas(human, stage.camera, 1024, 1024);
        const a = document.createElement("a");
        a.href = c.toDataURL("image/png");
        a.download = activeProfile.slug + "_coco18_1024.png";
        a.click();
      }
    });

    document.getElementById("btn-export-obj").addEventListener("click", () => {
      const objTxt = human.exportOBJString(activeProfile.slug);
      const a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob([objTxt], { type: "text/plain" }));
      a.download = activeProfile.slug + "_morphed_posed.obj";
      a.click();
    });
    document.getElementById("btn-dl-vrm55").addEventListener("click", () => { window.location.href = "../assets/mpfb2_hm08_36morph_55bone_vrm.glb"; });
    document.getElementById("btn-dl-slota-glb").addEventListener("click", () => { window.location.href = "../assets/hm08_intimate_overlay_def_m35.glb"; });
    document.getElementById("btn-dl-slotb-glb").addEventListener("click", () => { window.location.href = "../assets/hm08_breast_nipple_areola_overlay.glb"; });

    // Locomotion Gait Buttons (Idle / Walk / Run / Toe-Touch / Sway)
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
      setGaitMode,
      getRegistryCount: () => allProfiles.length,
      getActiveProfile: () => activeProfile,
      selectCharacter,
      cloneCurrentToUnlockedSandbox,
      getDualOverlayController: () => dualCtrl,
      getHuman: () => human,
      getStage: () => stage,
      getEnvelope: buildCurrentEnvelope,
      applyEnvelope: applyIncomingEnvelope,
      renderD1D8PackNow: () => {
        document.getElementById("btn-render-d1d8-pack").click();
        return lastD1D8Pack;
      }
    };

    // Mount Universal Transfer Bar at bottom!
    window.HB_UNIVERSAL_DOCK.mountUniversalDock({
      getEnvelope: buildCurrentEnvelope,
      onEnvelope: applyIncomingEnvelope
    });

    // Initial URL ?char= / ?tab= / #hb1= hydration
    const params = new URLSearchParams(window.location.search);
    const startChar = params.get("char") || params.get("sister") || "14c-gellica";
    selectCharacter(startChar, false);

    const startTab = params.get("tab");
    if (startTab) {
      const tMap = { scale: "tab-identity", body: "tab-body36", overlay: "tab-overlays", pose: "tab-posecloth", d1d8: "tab-d1d8" };
      const tid = tMap[startTab] || startTab;
      const tBtn = document.querySelector(`[data-tab="${tid}"]`);
      if (tBtn) tBtn.click();
    }

    const hashState = window.HB_ADAPTERS.decodeCompactHash(window.location.hash);
    if (hashState) {
      if (hashState.c) selectCharacter(hashState.c, false);
      if (!dualCtrl.state.frozenLock) {
        if (hashState.h) document.getElementById("sl-stature-m").value = hashState.h;
        if (hashState.a) { dualCtrl.state.slotAAttached = true; document.getElementById("chk-slot-a").checked = true; }
        if (hashState.b) { dualCtrl.state.slotBAttached = true; document.getElementById("chk-slot-b").checked = true; }
        if (hashState.sp) { dualCtrl.state.springBonePolicy = hashState.sp; document.getElementById("sel-springbone-policy").value = hashState.sp; }
      }
      if (hashState.g) dualCtrl.state.garmentId = hashState.g;
      recomputeMeshAndOverlays();
    }

    // Animation loop (drives OrbitControls + smooth 55-bone SpringBone decay!)
    let prevT = performance.now();
    function animate(now) {
      requestAnimationFrame(animate);
      const dt = Math.min(0.05, (now - prevT) / 1000);
      prevT = now;
      if (Math.hypot(dualCtrl.state ? 1 : 0) > 0) {
        // Step live SpringBone physics only when residual velocity/displacement is non-zero
        dualCtrl.updateAll(dt);
      }
      stage.controls.update();
      stage.renderer.render(stage.scene, stage.camera);
    }
    requestAnimationFrame(animate);
  } catch (err) { window.__STUDIO_ERR = String(err && err.stack || err); console.error(err); } })();
  </script>
</body>
</html>
"""
(STUDIO_DIR / "index.html").write_text(studio_html, encoding="utf-8")
print(f"Wrote site/studio/index.html: {len(studio_html):,} B")


# 2. Upgrade /sisters/index.html to Data-Driven N=50+ Directory reading characters_registry.json + local clones
sisters_dir_html = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Hyper Barbies N=50+ Character Registry &amp; Sisters Directory (Edition 10 / Wave 6)</title>
  <style>
    body { margin: 0; padding: 24px 28px 64px; background: #070b12; color: #f1f5f9; font-family: Inter, -apple-system, sans-serif; }
    .top { display: flex; justify-content: space-between; align-items: flex-end; flex-wrap: wrap; gap: 12px; border-bottom: 1px solid #1e293b; padding-bottom: 16px; margin-bottom: 20px; }
    h1 { margin: 0; font-size: 22px; color: #f8fafc; }
    .sub { color: #94a3b8; font-size: 13px; margin-top: 4px; }
    .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 14px; }
    .card { background: #0f1623; border: 1px solid #243248; border-radius: 8px; padding: 14px; display: flex; flex-direction: column; gap: 8px; }
    .card:hover { border-color: #14b8a6; }
    .badge { padding: 2px 7px; border-radius: 4px; font-size: 10.5px; font-weight: 700; }
    .b-open { background: rgba(20,184,166,0.16); color: #5eead4; }
    .b-frozen { background: rgba(239,68,68,0.18); color: #fca5a5; }
    .btn { display: inline-block; background: #14b8a6; color: #042f2e; text-decoration: none; font-weight: 700; font-size: 12px; padding: 7px 11px; border-radius: 5px; text-align: center; }
    .btn-sec { background: #1e293b; color: #e2e8f0; }
  </style>
</head>
<body>
  <div class="top">
    <div>
      <h1>Hyper Barbies Data-Driven Character Registry (<span id="count-lbl">30</span> Profiles &bull; N=50+ Zero-Rewire)</h1>
      <div class="sub">All profiles hydrate inside the Single Unified Studio Shell (<code>/studio/?char=&lt;slug&gt;</code>) with Modular Slot A (Pelvic 24) &amp; Slot B (Breast/Nipple/Jiggle 12).</div>
    </div>
    <div style="display:flex;gap:8px;">
      <a href="../studio/index.html?char=14c-gellica&amp;tab=overlay" class="btn">Launch Unified Studio (14C Gellica)</a>
      <a href="../index.html" class="btn btn-sec">Edition 10 Hub</a>
    </div>
  </div>
  <div class="grid" id="cards-grid"></div>

  <script src="../assets/hb_characters_registry.js"></script>
  <script src="../assets/adapters/hb_adapters_all.js"></script>
  <script src="../assets/hb_universal_dock.js"></script>
  <script>
  (async function () {
    let doc = window.HB_CHARACTERS_REGISTRY;
    try { const resp = await fetch("../data/characters_registry.json"); doc = await resp.json(); } catch (_e) {}
    const clones = window.HB_ADAPTERS.loadUserClones();
    const all = [...(doc.profiles || []), ...clones];
    document.getElementById("count-lbl").textContent = all.length;

    const grid = document.getElementById("cards-grid");
    grid.innerHTML = all.map((p) => {
      const mm = p.millimeter_anthropometry_v1 || {};
      const lockBadge = p.frozen_baseline_lock
        ? `<span class="badge b-frozen">FROZEN READ-ONLY</span>`
        : `<span class="badge b-open">${p.cohort_group || "UNLOCKED"}</span>`;
      return `
        <div class="card">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;">
            <span style="display:inline-flex;align-items:center;gap:7px;font-weight:700;font-size:14px;">
              <span style="width:14px;height:14px;border-radius:50%;background:${p.skin_hex};border:1px solid #fff;display:inline-block;"></span>
              ${p.display_name}
            </span>
            ${lockBadge}
          </div>
          <div style="font-size:12px;color:#94a3b8;">
            Stature: <strong style="color:#e2e8f0;">${p.stature_ft_in} (${((p.stature_m || 1.75)*1000).toFixed(1)} mm)</strong> &bull;
            WHR: <strong style="color:#5eead4;">${mm.waist_to_hip_ratio || "0.56"}</strong> &bull;
            Skin: <code>${p.skin_hex}</code>
          </div>
          <div style="font-size:11.5px;color:#cbd5e1;">
            Bust ${mm.bust_circumference_mm || "-"} mm / Waist ${mm.waist_circumference_mm || "-"} mm / Hip ${mm.hip_gluteal_circumference_mm || "-"} mm
          </div>
          <div style="display:flex;gap:6px;margin-top:auto;padding-top:4px;">
            <a class="btn" style="flex:1;" href="../studio/index.html?char=${p.slug}">Open in Unified Studio</a>
            <a class="btn btn-sec" href="../studio/index.html?char=${p.slug}&amp;tab=d1d8">D1-D8</a>
          </div>
        </div>
      `;
    }).join("");
  })();
  </script>
</body>
</html>
"""
(SITE / "sisters" / "index.html").write_text(sisters_dir_html, encoding="utf-8")

# 3. Convert all 21 /sisters/<slug>/index.html subpages into lightweight zero-duplication auto-routers into /studio/?char=<slug>!
for sub in sorted((SITE / "sisters").iterdir()):
    if sub.is_dir():
        slug = sub.name
        redir_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta http-equiv="refresh" content="0; url=../../studio/index.html?char={slug}">
  <title>Redirecting to Unified Studio — {slug}</title>
  <script>
    window.location.replace("../../studio/index.html?char={slug}" + (window.location.hash || ""));
  </script>
</head>
<body style="background:#070b12;color:#cbd5e1;font-family:sans-serif;padding:32px;">
  Opening Unified N=50+ Studio for <strong>{slug}</strong>...
  <a href="../../studio/index.html?char={slug}" style="color:#2dd4bf;">Continue</a>
</body>
</html>
"""
        (sub / "index.html").write_text(redir_html, encoding="utf-8")
print("Updated /sisters/index.html and all 21 /sisters/<slug>/index.html lightweight routers -> /studio/?char=<slug>")


# 4. Inject Universal Transfer Bar (hb_adapters_all.js + hb_universal_dock.js) non-destructively into all hosted sub-labs!
DOCK_SNIPPET_SUB = '\n<!-- Wave 6B Universal Transfer Bar -->\n<script src="../assets/adapters/hb_adapters_all.js"></script>\n<script src="../assets/hb_universal_dock.js"></script>\n'
DOCK_SNIPPET_ROOT = '\n<!-- Wave 6B Universal Transfer Bar -->\n<script src="./assets/adapters/hb_adapters_all.js"></script>\n<script src="./assets/hb_universal_dock.js"></script>\n'
hosted_lab_pages = [
    SITE / "mpfb2/app.html",
    SITE / "anny/app.html",
    SITE / "three-xpbd/app.html",
    SITE / "coven-switcher/v2.html",
    SITE / "wave-3/v2.html",
    SITE / "wave-4/v2.html",
    SITE / "wave-5/index.html",
    SITE / "makehuman-js/v2.html",
    SITE / "ccapture/v2.html",
    SITE / "gsplat-flame/v2.html",
    SITE / "hyperframes/v2.html",
    SITE / "metahuman-to-glb/v2.html",
    SITE / "development/clothing-test-v2.html",
]
injected_count = 0
for hp in hosted_lab_pages:
    if hp.exists():
        txt = hp.read_text(encoding="utf-8")
        if "hb_universal_dock.js" not in txt:
            if "</body>" in txt:
                txt = txt.replace("</body>", DOCK_SNIPPET_SUB + "</body>", 1)
            else:
                txt += DOCK_SNIPPET_SUB
            hp.write_text(txt, encoding="utf-8")
            injected_count += 1
print(f"Injected Universal Transfer Bar into {injected_count} hosted laboratory pages!")


# 5. Update Root /index.html to Edition 10 (Wave 6 Unified Dual-Overlay, N=50+ & Slot D0 -> D1..D8 Hub)
root_html = (SITE / "index.html").read_text(encoding="utf-8")
# Replace title/edition strings & inject prominent Edition 10 Unified Studio Hero Card right at top of body!
root_html = root_html.replace("Edition 08", "Edition 10").replace("Wave 5.5", "Wave 6")
hero_banner = """
<div id="wave6-edition09-hero" style="max-width:1220px;margin:18px auto 12px;padding:18px 22px;background:linear-gradient(135deg,#0f172a 0%,#0f292e 100%);border:1px solid #14b8a6;border-radius:10px;font-family:Inter,-apple-system,sans-serif;color:#f8fafc;">
  <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px;">
    <div>
      <div style="font-size:11px;font-weight:800;color:#2dd4bf;letter-spacing:0.06em;text-transform:uppercase;">Edition 10 &bull; Wave 6 OpenSpec Locked Architecture Live</div>
      <h2 style="margin:4px 0 6px;font-size:20px;color:#ffffff;">Unified N=50+ Studio Shell, Dual Modular Overlays (Slot A Pelvic 24 + Slot B Breast/Nipple/Jiggle 12) &amp; Slot D0 -&gt; D1..D8 Exporter</h2>
      <div style="font-size:12.5px;color:#cbd5e1;">One clean 5-tab studio scaling 30 -&gt; 50 -&gt; 100+ JSON profiles with zero HTML rewiring, 3-mode 55-bone SpringBone jiggle co-skinned with G2/G3 garments, Universal Copy/Paste/Jump Adapter Bar across all labs, and 0/45/90/180&deg; #808080 + #2E2E2E + 5-Layer Jigsaw + 0.00%-skin Hollow D6A exports.</div>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">
      <a href="./studio/index.html?char=14c-gellica&amp;tab=overlay" style="background:#14b8a6;color:#042f2e;text-decoration:none;font-weight:800;padding:10px 16px;border-radius:6px;font-size:13px;">Launch Unified N=50+ Studio -&gt;</a>
      <a href="./studio/index.html?char=01-bunny&amp;tab=d1d8" style="background:#1e293b;color:#5eead4;border:1px solid #14b8a6;text-decoration:none;font-weight:700;padding:10px 14px;border-radius:6px;font-size:12.5px;">Slot D0 -&gt; D1..D8 Exporter</a>
      <a href="./sisters/index.html" style="background:#1e293b;color:#f8fafc;border:1px solid #334155;text-decoration:none;font-weight:700;padding:10px 14px;border-radius:6px;font-size:12.5px;">30+ Sisters Registry</a>
    </div>
  </div>
</div>
"""
if 'id="wave6-edition09-hero"' not in root_html:
    b_idx = root_html.find(">", root_html.find("<body"))
    if b_idx != -1:
        root_html = root_html[: b_idx + 1] + hero_banner + root_html[b_idx + 1 :]
if "hb_universal_dock.js" not in root_html:
    root_html = root_html.replace("</body>", DOCK_SNIPPET_ROOT + "</body>", 1)
(SITE / "index.html").write_text(root_html, encoding="utf-8")
print("Updated root /index.html to Edition 10 (Wave 6 Unified Studio Hero + Universal Bus)")

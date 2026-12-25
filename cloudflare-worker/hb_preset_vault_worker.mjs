// Hyper Barbies Edition 10 — Zero-Redeploy Cloudflare Edge SQLite-DO Preset Vault (0 ms Read-After-Write, Zero R2 Bloat)
import { DurableObject } from "cloudflare:workers";
import { BASELINES_BY_SLUG, INDEX_SUMMARY } from "./baselines.mjs";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, PUT, POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type, Accept",
  "Cache-Control": "no-store"
};

function jsonResp(obj, status = 200) {
  return new Response(JSON.stringify(obj), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", ...CORS }
  });
}

export class PresetVaultDO extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.sql = ctx.storage.sql;
    this.sql.exec(`
      CREATE TABLE IF NOT EXISTS preset_overrides (
        slug TEXT PRIMARY KEY,
        label TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        record_json TEXT NOT NULL
      );
      CREATE TABLE IF NOT EXISTS preset_snapshots (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        slug TEXT NOT NULL,
        label TEXT NOT NULL,
        saved_at TEXT NOT NULL,
        record_json TEXT NOT NULL
      );
    `);
  }

  async fetch(request) {
    const url = new URL(request.url);
    const p = url.pathname.replace(/\/+$/, "") || "/";

    if (p === "/" || p === "/health" || p === "/api/presets") {
      const rows = this.sql.exec("SELECT slug, label, updated_at FROM preset_overrides").toArray();
      const overridesMap = {};
      for (const r of rows) overridesMap[r.slug] = { label: r.label, updated_at: r.updated_at };
      const profiles = INDEX_SUMMARY.map((item) => ({
        ...item,
        has_live_override: Boolean(overridesMap[item.slug]),
        active_label: overridesMap[item.slug] ? overridesMap[item.slug].label : "v1.0-canonical-baseline",
        updated_at: overridesMap[item.slug] ? overridesMap[item.slug].updated_at : "2026-12-25T07:20:00Z"
      }));
      return jsonResp({
        ok: true,
        service: "hb-preset-vault",
        edition: "Edition 10 (Wave 6.5 Zero-Redeploy Edge SQLite Preset Vault)",
        storage: "CLOUDFLARE_SQLITE_DURABLE_OBJECT",
        count: profiles.length,
        live_overrides_count: rows.length,
        profiles
      });
    }

    const m = p.match(/^\/api\/presets\/([a-z0-9_-]+)(?:\/(reset|baseline|history))?$/i);
    if (!m) return jsonResp({ ok: false, error: "NOT_FOUND", path: p }, 404);
    const slug = m[1].toLowerCase();
    const subAction = (m[2] || "").toLowerCase();

    if (request.method === "GET") {
      if (subAction === "history") {
        const snaps = this.sql.exec(
          "SELECT id, slug, label, saved_at FROM preset_snapshots WHERE slug = ? ORDER BY id DESC LIMIT 25",
          slug
        ).toArray();
        return jsonResp({ ok: true, slug, snapshots: snaps });
      }
      const wantBase = subAction === "baseline" || url.searchParams.get("baseline") === "1";
      if (!wantBase) {
        const ov = this.sql.exec("SELECT record_json FROM preset_overrides WHERE slug = ?", slug).toArray();
        if (ov.length > 0) {
          const parsed = JSON.parse(ov[0].record_json);
          return jsonResp({ ok: true, mode: "CLOUDFLARE_EDGE_KV", source: "LIVE_OVERRIDE", slug, ...parsed });
        }
      }
      const base = BASELINES_BY_SLUG[slug];
      if (!base) return jsonResp({ ok: false, error: "PRESET_NOT_FOUND", slug }, 404);
      return jsonResp({ ok: true, mode: "CLOUDFLARE_EDGE_KV", source: "CANONICAL_BASELINE", slug, ...base });
    }

    if (request.method === "PUT" || request.method === "POST") {
      if (slug === "14a-angela") {
        return jsonResp({
          ok: false,
          error: "FROZEN_BASELINE_LOCK",
          message: "14A Angela Punkar Nighouse is strictly FROZEN (read-only). Clone or edit 14c-gellica instead."
        }, 423);
      }

      if (subAction === "reset") {
        this.sql.exec("DELETE FROM preset_overrides WHERE slug = ?", slug);
        const base = BASELINES_BY_SLUG[slug] || null;
        return jsonResp({
          ok: true,
          mode: "CLOUDFLARE_EDGE_KV_RESET",
          slug,
          restored_baseline: true,
          ...(base || {})
        });
      }

      const bodyTxt = await request.text();
      if (bodyTxt.length > 163840) return jsonResp({ ok: false, error: "PAYLOAD_TOO_LARGE_MAX_160KB" }, 413);
      let payload;
      try { payload = JSON.parse(bodyTxt); }
      catch (_e) { return jsonResp({ ok: false, error: "INVALID_JSON" }, 400); }

      const envObj = payload.envelope || payload;
      const nowIso = new Date().toISOString();
      const label = String(payload.label || "cloud-live-save").slice(0, 120);
      const rec = { slug, label, updated_at: nowIso, envelope: envObj };
      const recStr = JSON.stringify(rec);

      this.sql.exec(
        "INSERT OR REPLACE INTO preset_overrides (slug, label, updated_at, record_json) VALUES (?, ?, ?, ?)",
        slug, label, nowIso, recStr
      );
      this.sql.exec(
        "INSERT INTO preset_snapshots (slug, label, saved_at, record_json) VALUES (?, ?, ?, ?)",
        slug, label, nowIso, recStr
      );
      // Trim per-character snapshot ring buffer to 30 versions
      this.sql.exec(
        "DELETE FROM preset_snapshots WHERE slug = ? AND id NOT IN (SELECT id FROM preset_snapshots WHERE slug = ? ORDER BY id DESC LIMIT 30)",
        slug, slug
      );
      return jsonResp({ ok: true, mode: "CLOUDFLARE_EDGE_KV", slug, label, updated_at: nowIso });
    }

    return jsonResp({ ok: false, error: "METHOD_NOT_ALLOWED" }, 405);
  }
}

export default {
  async fetch(request, env) {
    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: CORS });
    }
    const id = env.PRESET_DO.idFromName("hb-global-preset-vault-v1");
    const stub = env.PRESET_DO.get(id);
    return stub.fetch(request);
  }
};

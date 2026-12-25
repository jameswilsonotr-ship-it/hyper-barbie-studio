#!/usr/bin/env node
/**
 * tools/test_all_adapters.mjs
 * Deterministic Node.js Round-Trip Smoke Test across all 8 Wave 6B Cross-Repo Adapters,
 * Compact #hb1= URL Hash Codec, and DEC-06 Non-Merge Isolation Contract (OS6-Q7=A).
 */
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';

const ROOT = '/working_dir/c_1024de7fe7f992f3';
const ADAPTER_JS = `${ROOT}/artifacts/file_generation/ttl=63d/intermediate/ed06_site/assets/adapters/hb_adapters_all.js`;

const store = new Map();
const sandbox = {
  window: { location: { pathname: '/studio/index.html', origin: 'https://hyper-barbies.pages.dev', hash: '', search: '' } },
  localStorage: {
    getItem: (k) => store.get(k) || null,
    setItem: (k, v) => store.set(k, String(v)),
  },
  btoa: (s) => Buffer.from(s, 'binary').toString('base64'),
  atob: (s) => Buffer.from(s, 'base64').toString('binary'),
  encodeURIComponent,
  decodeURIComponent,
  escape,
  unescape,
  Date,
  Math,
  JSON,
  Array,
  Object,
  Number,
  Boolean,
  String,
};
sandbox.window.HB_ADAPTERS = null;
vm.createContext(sandbox);
vm.runInContext(fs.readFileSync(ADAPTER_JS, 'utf8'), sandbox);

const api = sandbox.window.HB_ADAPTERS;
assert.ok(api, 'HB_ADAPTERS failed to attach');

const sampleEnv = api.buildUniversalEnvelope({
  sourceApp: '/studio/index.html',
  profile: {
    profile_id: 'IND-14C-GELLICA',
    slug: '14c-gellica',
    display_name: '14C Gellica (Unlocked Clone)',
    cohort_group: 'UNLOCKED_CLONE',
    frozen_baseline_lock: false,
    stature_m: 1.7526,
    skin_hex: '#CFA58E',
  },
  bodyWeights: { M01: 0.82, M09: 0.74, M15: 0.88, M17: 0.52, M18: 0.91, M37: 0.80 },
  liveMm: { stature_mm: 1752.6, bust_circumference_mm: 965.4, waist_circumference_mm: 612.0, hip_gluteal_circumference_mm: 1038.2, waist_to_hip_ratio: 0.589 },
  slotAAttached: true,
  slotAWeights: { D1: 1.0, E1: 1.0, F1: 1.0, M35_1: 1.0 },
  piercingsActive: ['Navel', 'Nipple_HV'],
  tattoosActive: ['Core_Mark'],
  slotBAttached: true,
  slotBTier: 'I20_CANONICAL_664CC',
  slotBRatioLocked: true,
  slotBRatio: 0.28,
  slotBWeights: { NB_01: 0.48, NB_02: 0.39, NB_05: 0.41, NB_09: 0.65, NB_11: 0.52 },
  slotBMm: { nippleProjMm: 6.8, nippleDiaMm: 10.6, areolaDiaMm: 37.9, actualRatio: 0.28 },
  springBonePolicy: 'CLOTHING_GATED',
  pose: { id: 'POSE_O_ORANGE_GIRL', armL: -16, armR: -12, twist: 12, hipSpread: 10, heel: 24 },
  keypoints3d: Array.from({ length: 18 }, (_, i) => [0.05 * (i % 3), 1.6 - i * 0.08, 0.02]),
  garmentId: 'G2_ORANGE_GIRL',
  shaderMode: 'HYDRATED_SKIN',
});

assert.equal(sampleEnv.body_morphs_36.HB_M17, 0.52, 'HB_M17 namespacing failed');
assert.equal(sampleEnv.dec06_non_merge_isolated, true, 'DEC-06 flag missing');

const adapterIds = Object.keys(api.ADAPTERS);
assert.equal(adapterIds.length, 10, `Expected 10 adapter entries (Universal + 9 targets incl. BAY46_V3), got ${adapterIds.length}`);

const results = [];
for (const id of adapterIds) {
  const ad = api.ADAPTERS[id];
  const exported = ad.exportFn(sampleEnv);
  const jsonStr = JSON.stringify(exported);
  const reimported = api.autoParseAnyJson(jsonStr);
  assert.ok(reimported && reimported.schema === 'hb-universal-character-envelope/v1', `Round-trip failed for ${id}`);
  if (id === 'D1D8_BRIDGE') {
    assert.equal(exported.schema, 'interop-bridge-envelope/v1');
    assert.ok(exported.dec06_non_merge_compliance.includes('STRICT_SEPARATION_PRESERVED'));
  }
  results.push({ adapter: id, bytes: jsonStr.length, status: 'PASS' });
}

// Test browser localStorage handoff & #hb1= compact hash round-trip
api.pushLiveHandoff(sampleEnv);
const fromBus = api.readLiveHandoff();
assert.equal(fromBus.character.slug, '14c-gellica');
assert.equal(fromBus._rawBodyWeights.M15, 0.88);

const hash = api.encodeCompactHash(sampleEnv);
const decodedHash = api.decodeCompactHash(hash);
assert.equal(decodedHash.c, '14c-gellica');
assert.equal(decodedHash.sp, 'CLOTHING_GATED');
assert.equal(decodedHash.g, 'G2_ORANGE_GIRL');

console.log(JSON.stringify({ suite: 'WAVE6B_ALL_ADAPTERS_SMOKE_TEST', passed: results.length, hashChars: hash.length, results }, null, 2));

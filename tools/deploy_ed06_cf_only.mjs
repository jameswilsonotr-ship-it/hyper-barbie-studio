import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { createRequire } from 'node:module';

// Pure Hyper Barbies 3D Lane Deployer — Cloudflare Pages ONLY.
// Strictly obeys 2026-12-24 22:32 EST Lane Boundary Lock:
// - ZERO Blogger API / MCP calls
// - ZERO couture-press-vesper / modular-brand-publisher calls
// - ZERO project_registry_v2 SQLite writes

let blake3, bytesToHex;
try {
  const req = createRequire('/tmp/w3/package.json');
  blake3 = req('@noble/hashes/blake3').blake3;
  bytesToHex = req('@noble/hashes/utils').bytesToHex;
} catch {
  const { execSync } = await import('node:child_process');
  fs.mkdirSync('/tmp/w3', { recursive: true });
  if (!fs.existsSync('/tmp/w3/package.json')) {
    fs.writeFileSync('/tmp/w3/package.json', '{"name":"w3","private":true}');
  }
  execSync('npm install --silent @noble/hashes@1.4.0', { cwd: '/tmp/w3', stdio: 'inherit' });
  const req = createRequire('/tmp/w3/package.json');
  blake3 = req('@noble/hashes/blake3').blake3;
  bytesToHex = req('@noble/hashes/utils').bytesToHex;
}

const ROOT = '/working_dir/c_1024de7fe7f992f3';
const SITE = `${ROOT}/artifacts/file_generation/ttl=63d/intermediate/ed06_site`;
const OUT = `${ROOT}/artifacts/file_generation/ttl=63d/output`;
const VAULT_PATH = `${ROOT}/downloads/.vault_ed06.bin`;
const PROJECT = 'hyper-barbies';
const PREV_DEPLOY_ID = 'e68b0d42-0cfe-4ead-a139-f42800cb3f40';
const UA = 'Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)';

const sha256 = (buf) => crypto.createHash('sha256').update(buf).digest('hex');
const sha8 = (s) => s ? sha256(Buffer.from(s, 'utf8')).slice(0, 8) : 'missing';

function cfPagesHash(buf, routePath) {
  const b64 = buf.toString('base64');
  const ext = path.extname(routePath).replace(/^\./, '');
  return bytesToHex(blake3(Buffer.from(b64 + ext, 'utf8'))).slice(0, 32);
}

function guessMime(routePath) {
  if (routePath.endsWith('.html')) return 'text/html';
  if (routePath.endsWith('.js') || routePath.endsWith('.mjs')) return 'application/javascript';
  if (routePath.endsWith('.css')) return 'text/css';
  if (routePath.endsWith('.json')) return 'application/json';
  if (routePath.endsWith('.md')) return 'text/markdown';
  if (routePath.endsWith('.glb')) return 'model/gltf-binary';
  if (routePath.endsWith('.png')) return 'image/png';
  return 'application/octet-stream';
}

function extractSlotValue(rawText, slotNames, valueValidator) {
  const lines = rawText.split('\n');
  for (const sName of slotNames) {
    for (let i = 0; i < lines.length; i++) {
      if (lines[i].includes(sName)) {
        const windowTxt = lines.slice(i, Math.min(lines.length, i + 5)).join('\n');
        const backticks = [...windowTxt.matchAll(/`([^`\s]{14,300})`/g)].map(m => m[1]);
        for (const cand of backticks) {
          if (cand !== sName && !cand.startsWith('SLOT_') && (!valueValidator || valueValidator(cand))) {
            return cand;
          }
        }
        const rawTokens = windowTxt.split(/[\s|`"'=,:]+/).filter(t => t.length >= 16 && t !== sName && !t.startsWith('SLOT_'));
        for (const cand of rawTokens) {
          if (!valueValidator || valueValidator(cand)) return cand;
        }
      }
    }
  }
  return null;
}

function walkFiles(dir, baseDir = dir, acc = []) {
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, ent.name);
    if (ent.isDirectory()) walkFiles(full, baseDir, acc);
    else acc.push(['/' + path.relative(baseDir, full).replace(/\\/g, '/'), full]);
  }
  return acc;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function main() {
  let cfToken = null;
  let cfAcct = '4ff35912cf3667e3f0e62bad7097c468';

  try {
    const raw = fs.readFileSync(VAULT_PATH, 'utf8');
    cfToken = extractSlotValue(raw, ['SLOT_CF_PAGES_DEPLOY_TOKEN'], (v) => /^[A-Za-z0-9_-]{35,60}$/.test(v));
    const acctCand = extractSlotValue(raw, ['CLOUDFLARE_ACCOUNT_ID', 'SLOT_CF_ACCOUNT_ID'], (v) => /^[0-9a-f]{32}$/.test(v));
    if (acctCand) cfAcct = acctCand;
  } finally {
    if (fs.existsSync(VAULT_PATH)) {
      fs.unlinkSync(VAULT_PATH);
      console.log('[SPK-01] Unlinked .vault_ed06.bin immediately');
    }
  }

  console.log('Resolved Cloudflare Pages slot sha8 (zero secret exposure, Blogger untouched):', {
    cfToken_sha8: sha8(cfToken),
    cfAcct
  });
  if (!cfToken) throw new Error('Missing SLOT_CF_PAGES_DEPLOY_TOKEN');

  for (const d of ['mpfb2', 'anny', 'three-xpbd']) {
    const idxP = `${SITE}/${d}/index.html`;
    if (!fs.existsSync(idxP)) {
      fs.writeFileSync(idxP, `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=./app.html"><title>Redirecting to /${d}/app.html</title></head><body style="background:#0b0e14;color:#f1f5f9;font-family:sans-serif;padding:24px;"><a href="./app.html" style="color:#38bdf8;">Open /${d}/app.html &rarr;</a><script>location.replace('./app.html');</script></body></html>`);
    }
  }

  const cfHeaders = { 'Authorization': `Bearer ${cfToken}`, 'User-Agent': UA };

  // 1. Fetch Edition 05 base manifest (1,153 files preserved untouched)
  console.log('1. Fetching Edition 05 base manifest...');
  const prevResp = await fetch(
    `https://api.cloudflare.com/client/v4/accounts/${cfAcct}/pages/projects/${PROJECT}/deployments/${PREV_DEPLOY_ID}`,
    { headers: cfHeaders }
  );
  const prevJson = await prevResp.json();
  if (!prevJson.success || !prevJson.result?.files) {
    throw new Error('Failed to fetch Edition 05 manifest: ' + JSON.stringify(prevJson.errors || prevJson));
  }
  const baseFiles = Object.assign({}, prevJson.result.files);
  console.log(`   Loaded ${Object.keys(baseFiles).length} existing Edition 05 manifest entries.`);

  // 2. Stage preserved /edition05.html + all ed06_site files (including .glb baselines, 15 repos, v2 real-mesh upgrades, and static /tags/ + /tests/)
  const overlaySpec = [
    ['/edition05.html', `${OUT}/index_edition05.html`],
    ...walkFiles(SITE)
  ];

  const assetByHash = new Map();
  const expectedShaByRoute = new Map();

  for (const [routePath, diskPath] of overlaySpec) {
    const buf = fs.readFileSync(diskPath);
    const h = cfPagesHash(buf, routePath);
    baseFiles[routePath] = h;
    const s256 = sha256(buf);
    expectedShaByRoute.set(routePath, { sha256: s256, bytes: buf.length });
    if (routePath === '/index.html') {
      expectedShaByRoute.set('/', { sha256: s256, bytes: buf.length });
    } else if (routePath.endsWith('/index.html')) {
      expectedShaByRoute.set(routePath.slice(0, -'index.html'.length), { sha256: s256, bytes: buf.length });
    }
    assetByHash.set(h, {
      key: h,
      value: buf.toString('base64'),
      metadata: { contentType: guessMime(routePath) },
      base64: true
    });
  }

  console.log(`2. Total Edition 06 manifest files: ${Object.keys(baseFiles).length} (${assetByHash.size} new/updated hashes across ${overlaySpec.length} staged files)`);

  const jwtResp = await fetch(
    `https://api.cloudflare.com/client/v4/accounts/${cfAcct}/pages/projects/${PROJECT}/upload-token`,
    { headers: cfHeaders }
  );
  const uploadJwt = (await jwtResp.json()).result.jwt;

  const allNewHashes = Array.from(assetByHash.keys());
  const missResp = await fetch('https://api.cloudflare.com/client/v4/pages/assets/check-missing', {
    method: 'POST',
    headers: { 'Authorization': `Bearer ${uploadJwt}`, 'Content-Type': 'application/json', 'User-Agent': UA },
    body: JSON.stringify({ hashes: allNewHashes })
  });
  const missingHashes = (await missResp.json()).result || [];
  console.log(`3. Missing hashes to upload: ${missingHashes.length}/${allNewHashes.length}`);

  for (let i = 0; i < missingHashes.length; i += 4) {
    const batch = missingHashes.slice(i, i + 4).map(h => assetByHash.get(h));
    const upResp = await fetch('https://api.cloudflare.com/client/v4/pages/assets/upload', {
      method: 'POST',
      headers: { 'Authorization': `Bearer ${uploadJwt}`, 'Content-Type': 'application/json', 'User-Agent': UA },
      body: JSON.stringify(batch)
    });
    const upJson = await upResp.json();
    if (!upJson.success) throw new Error('Asset upload failed: ' + JSON.stringify(upJson.errors));
  }

  await fetch('https://api.cloudflare.com/client/v4/pages/assets/upsert-hashes', {
    method: 'POST',
    headers: { 'Authorization': `Bearer ${uploadJwt}`, 'Content-Type': 'application/json', 'User-Agent': UA },
    body: JSON.stringify({ hashes: allNewHashes })
  });

  const form = new FormData();
  form.append('manifest', JSON.stringify(baseFiles));
  form.append('branch', 'main');
  form.append('commit_message', 'Edition 06 (3D Lane): Real MPFB2 hm08 + Naver Anny .GLB Baselines, THREE-XPBD Cloth, All 15 Live Repos, Real-Mesh v2 Upgrades');
  form.append('commit_dirty', 'true');

  const depResp = await fetch(
    `https://api.cloudflare.com/client/v4/accounts/${cfAcct}/pages/projects/${PROJECT}/deployments`,
    { method: 'POST', headers: cfHeaders, body: form }
  );
  const depJson = await depResp.json();
  if (!depJson.success || !depJson.result) {
    throw new Error('Deployment failed: ' + JSON.stringify(depJson.errors || depJson));
  }
  const deployId = depJson.result.id;
  const deployPreviewUrl = depJson.result.url;
  console.log(`4. Created Edition 06 Deployment: ${deployId} (${deployPreviewUrl})`);

  const BASE = 'https://hyper-barbies.pages.dev';
  for (let attempt = 1; attempt <= 12; attempt++) {
    await sleep(2500);
    const r = await fetch(`${BASE}/?cb=${Date.now()}`, { headers: { 'User-Agent': UA } });
    const txt = await r.text();
    if (r.status === 200 && txt.includes('EDITION 06')) {
      console.log(`5. Production alias flipped to Edition 06 on poll #${attempt}!`);
      break;
    }
  }

  const verifyRoutes = [
    '/', '/edition05.html', '/edition04.html', '/edition03.html',
    '/assets/mpfb2_hm08_female_baseline.glb', '/assets/naver_anny_soma_baseline.glb',
    '/mpfb2/app.html', '/anny/app.html', '/three-xpbd/app.html', '/three-xpbd/upstream/bodyChainPBD.html',
    '/coven-switcher/v2.html', '/coven-switcher/app.html',
    '/development/clothing-test-v2.html', '/development/clothing-test.html',
    '/wave-3/v2.html', '/wave-3/app.html',
    '/wave-4/v2.html', '/wave-4/app.html',
    '/makehuman-js/v2.html', '/makehuman-js/app.html',
    '/ccapture/v2.html', '/ccapture/app/demo/index.html',
    '/gsplat-flame/v2.html', '/gsplat-flame/app/',
    '/hyperframes/v2.html', '/hyperframes/app.html',
    '/metahuman-to-glb/v2.html', '/metahuman-to-glb/app/index.html',
    '/humanoit/app/', '/character-creator/app/web/index.html?lang=en',
    '/open-anatomy-3d/app/', '/aniface/app/', '/face-to-blendshape-3d/app/',
    '/ossos/app/examples/threejs/005_ikrig.html', '/poseforge/app/', '/bay46/app.html',
    '/tags/', '/tags/edition-06-test/', '/tags/upgraded-v2/', '/tags/wave-3/',
    '/tests/coven-switcher-v2.html', '/tests/mpfb2.html', '/tests/anny.html', '/tests/three-xpbd.html'
  ];

  const routeResults = [];
  let shaMatches = 0, shaChecked = 0;
  for (const rt of verifyRoutes) {
    const sep = rt.includes('?') ? '&' : '?';
    const r = await fetch(`${BASE}${rt}${sep}cb=${Date.now()}`, { headers: { 'User-Agent': UA } });
    const buf = Buffer.from(await r.arrayBuffer());
    const gotSha = sha256(buf);
    const cleanRt = rt.split('?')[0];
    const exp = expectedShaByRoute.get(cleanRt);
    let shaMatch = null;
    if (exp) {
      shaChecked++;
      shaMatch = (gotSha === exp.sha256);
      if (shaMatch) shaMatches++;
    }
    routeResults.push({ route: rt, status: r.status, bytes: buf.length, shaMatch });
  }
  const okCount = routeResults.filter(x => x.status === 200).length;
  console.log(`6. Cloudflare Live Verification: ${okCount}/${routeResults.length} HTTP 200 | SHA-256 exact matches: ${shaMatches}/${shaChecked}`);

  fs.writeFileSync(`${OUT}/deploy_verification_edition06_2026-12-24.json`, JSON.stringify({
    edition: 'Edition 06 (Pure 3D Lane — Zero Blogger / Zero Multi-Brand Overlap)',
    deploy_id: deployId,
    deploy_preview_url: deployPreviewUrl,
    previous_deploy_id: PREV_DEPLOY_ID,
    total_manifest_files: Object.keys(baseFiles).length,
    http_200_count: okCount,
    total_checked: routeResults.length,
    sha256_exact_matches: shaMatches,
    sha256_checked: shaChecked,
    routes: routeResults
  }, null, 2) + '\n');
}

main().catch((e) => {
  console.error('FATAL:', e);
  process.exit(1);
});

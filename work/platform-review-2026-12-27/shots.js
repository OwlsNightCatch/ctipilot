#!/usr/bin/env node
/* Photographs one page of every kind of the built site.

   node work/platform-review-2026-12-27/shots.js <site-dir> <out-dir> [options]

     --only <kind>[,<kind>]   only these kinds (names of the table below)
     --cap <n>                cut a shot after n screens (default: the full page, up to MAX_PX)
     --quality <n>            JPEG quality (default 60)
     --list                   print the table and which addresses the build holds, start no browser

   Serves <site-dir> itself on a free port of 127.0.0.1. No test view reaches
   the analytics, by two independent locks:
     1. every request to another host is aborted and counted (context.route);
     2. the browser's proxy is this script's own server, which refuses every
        other host. A request that got past lock 1 is counted as `leaked`, and
        any leak makes the script exit 1.
   The served HTML loses `upgrade-insecure-requests`, because WebKit would
   otherwise ask this http server for https. The files on disk are not touched.

   Writes <out-dir>/<kind>-<width>-<scheme>[-webkit].jpg and <out-dir>/index.json.
   Exit 0: all shots taken. 1: a shot failed or a request leaked. 2: usage. 77: no Playwright. */
'use strict';

// ── the table: one representative address per kind (inventory.md) ─────────
// path    address below the site root
// find    folder whose first page stands in when `path` is gone after a rebuild
// state   something done on the page before the photo, see STATES
// widths  only these widths (default: both)
// webkit  also photographed once in WebKit, phone, dark
const KINDS = [
  { kind: 'home', path: '', webkit: true },
  { kind: 'home-returning', path: '', state: 'returning' },
  { kind: 'home-filter', path: '', state: 'filter' },
  { kind: 'menu', path: '', state: 'menu', widths: [390], webkit: true },
  { kind: 'search', path: '', state: 'search' },
  { kind: 'day', path: 'daily/2026-12-26/', find: 'daily' },
  { kind: 'daily-index', path: 'daily/' },
  { kind: 'changes', path: 'changes/' },
  { kind: 'entry-short', path: 'entries/2026-12-25/oberentfelden-utility-customer-data-copied-at-software/', find: 'entries' },
  { kind: 'entry-tall-side', path: 'entries/2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins/', find: 'entries', webkit: true },
  { kind: 'entry-changelog', path: 'entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net/', find: 'entries' },
  { kind: 'vulnerabilities', path: 'vulnerabilities/', webkit: true },
  { kind: 'cve-published', path: 'entities/CVE-2026-103052/', find: 'entities' },
  { kind: 'cve-dropped', path: 'entities/CVE-2026-158983/', find: 'entities' },
  { kind: 'entities-index', path: 'entities/' },
  { kind: 'entity-actor', path: 'entities/actor:thegentlemen/', find: 'entities' },
  { kind: 'entity-campaign', path: 'entities/campaign:contagious-interview/', find: 'entities' },
  { kind: 'entity-malware', path: 'entities/malware:etherrat/', find: 'entities' },
  { kind: 'entity-tool', path: 'entities/tool:dysphoria-botnet/', find: 'entities' },
  { kind: 'entity-incident', path: 'entities/incident:connectwise-cloud-backup-skykick-app-credential-abuse-2026-10/', find: 'entities' },
  { kind: 'entity-product', path: 'entities/product:exim/', find: 'entities' },
  { kind: 'entity-report', path: 'entities/report:bacs-halbjahresbericht-2026-1/', find: 'entities' },
  { kind: 'entity-trend', path: 'entities/trend:dirty-frag-linux-kernel-page-cache-lpe/', find: 'entities' },
  { kind: 'entity-policy', path: 'entities/policy:eu-cyber-resilience-act/', find: 'entities' },
  { kind: 'entity-empty', path: 'entities/policy:enisa-eumss-certification-scheme-2026/', find: 'entities' },
  { kind: 'entity-merged', path: 'entities/product:macos/', find: 'entities' },
  { kind: 'graph', path: 'graph/' },
  { kind: 'attack', path: 'attack/' },
  { kind: 'threat-model', path: 'threat-model/', webkit: true },
  { kind: 'hunt', path: 'hunt/' },
  { kind: 'trends', path: 'trends/' },
  { kind: 'tags-index', path: 'tags/' },
  { kind: 'tag', path: 'tags/ransomware/', find: 'tags' },
  { kind: 'region', path: 'regions/switzerland/', find: 'regions' },
  { kind: 'sector', path: 'sectors/public-sector/', find: 'sectors' },
  { kind: 'sources-index', path: 'sources/' },
  { kind: 'source', path: 'sources/push-security/', find: 'sources' },
  { kind: 'ops', path: 'ops/' },
  { kind: 'run', path: 'runs/2026-12-22T0355Z-intel/', find: 'runs' },
  { kind: 'feeds', path: 'feeds/' },
  { kind: 'about', path: 'about/' },
  { kind: 'doc', path: 'about/docs/vulnerability-layer/', find: 'about/docs' },
  { kind: 'adr-index', path: 'about/docs/adr/' },
  { kind: 'adr', path: 'about/docs/adr/0061-the-site-serves-the-analytics-script-itself-with-a-hash/', find: 'about/docs/adr' },
  { kind: 'measurement', path: 'about/docs/measurements/2026-12-06-cost-review/', find: 'about/docs/measurements' },
  { kind: 'prompt', path: 'about/prompts/verification/', find: 'about/prompts' },
  { kind: 'prompt-changelog', path: 'about/prompts/changelog/' },
  { kind: 'not-found', path: '404.html' },
  { kind: 'not-found-cve', path: 'entities/CVE-2026-0000/', expect: 404 },
];

// What is done before the photo. A state whose control is gone is reported,
// not skipped: after the redesign its selector has to be named here again.
const STATES = {
  menu: { click: '.i-menu' },
  filter: { click: 'details.filter > summary' },
  search: { click: '[data-search-open]' },
  // A reader who has seen all but the newest findings of the page.
  returning: { seen: true },
};

const VIEWS = [{ width: 390, height: 844, phone: true }, { width: 1440, height: 900, phone: false }];
const SCHEMES = ['dark', 'light'];
const MAX_PX = 16000; // Chromium repeats or blanks what lies below 16,384 px in one picture.
const BUDGET = 5 * 1024 * 1024;

const fs = require('fs');
const http = require('http');
const path = require('path');
const { execFileSync } = require('child_process');

// ── arguments ─────────────────────────────────────────────────────────────
const opt = { only: null, cap: 0, quality: 60, list: false }, dirs = [];
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i];
  if (a === '--only') opt.only = new Set(String(process.argv[++i] || '').split(',').filter(Boolean));
  else if (a === '--cap') opt.cap = Number(process.argv[++i]);
  else if (a === '--quality') opt.quality = Number(process.argv[++i]);
  else if (a === '--list') opt.list = true;
  else if (a.startsWith('--')) usage(`unknown option ${a}`);
  else dirs.push(a);
}
function usage(why) {
  console.error(`${why}\nusage: node shots.js <site-dir> <out-dir> [--only <kind>[,<kind>]] [--cap <screens>] [--quality <1-100>] [--list]`);
  process.exit(2);
}
if (!(opt.cap >= 0) || !(opt.quality >= 1 && opt.quality <= 100)) usage('--cap and --quality take a number');
if (!dirs[0] || (!dirs[1] && !opt.list)) usage('a directory is missing');
const root = path.resolve(dirs[0]);
if (!fs.existsSync(path.join(root, 'index.html'))) usage(`no built site in ${root}`);
const unknown = [...(opt.only || [])].filter((k) => !KINDS.some((r) => r.kind === k));
if (unknown.length) usage(`unknown kind: ${unknown.join(', ')}. Known: ${KINDS.map((r) => r.kind).join(', ')}`);
const rows = KINDS.filter((r) => !opt.only || opt.only.has(r.kind));

// ── which address stands for the kind in this build ───────────────────────
const inBuild = (p) => fs.existsSync(path.join(root, p.endsWith('.html') ? p : path.join(p, 'index.html')));
function firstBelow(dir) {
  const at = path.join(root, dir);
  if (!fs.existsSync(at)) return null;
  for (const f of fs.readdirSync(at, { withFileTypes: true }).filter((x) => x.isDirectory()).sort((a, b) => (a.name < b.name ? 1 : -1))) {
    const p = `${dir}/${f.name}/`;
    if (inBuild(p)) return p;
    const deeper = firstBelow(`${dir}/${f.name}`);
    if (deeper) return deeper;
  }
  return null;
}
function resolve(row) {
  if (row.expect === 404 || inBuild(row.path)) return { at: row.path, standin: false };
  const other = row.find && firstBelow(row.find);
  return other ? { at: other, standin: true } : { at: null, standin: false };
}
if (opt.list) {
  for (const r of rows) {
    const { at, standin } = resolve(r);
    console.log(`${r.kind.padEnd(20)} ${at === null ? `MISSING /${r.path}` : '/' + at}${standin ? '  (stands in for /' + r.path + ')' : ''}`);
  }
  process.exit(0);
}

// ── the server, which is also the browser's proxy ─────────────────────────
const TYPES = { html: 'text/html; charset=utf-8', css: 'text/css', js: 'text/javascript', json: 'application/json', svg: 'image/svg+xml',
  xml: 'text/xml', csv: 'text/csv', txt: 'text/plain; charset=utf-8', md: 'text/markdown; charset=utf-8', png: 'image/png', ico: 'image/x-icon', woff2: 'font/woff2' };
let leaked = 0;
const LOCAL = new Set(['localhost', '127.0.0.1']);
const server = http.createServer((req, res) => {
  let url;
  try { url = new URL(req.url, 'http://127.0.0.1'); } catch (_) { res.writeHead(400).end(); return; }
  if (!LOCAL.has(url.hostname)) { leaked++; res.writeHead(403).end(); return; } // a request sent through the proxy
  let name;
  try { name = decodeURIComponent(url.pathname); } catch (_) { res.writeHead(400).end(); return; }
  let file = path.join(root, name), status = 200;
  if (file !== root && !file.startsWith(root + path.sep)) { res.writeHead(403).end(); return; }
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  if (!fs.existsSync(file)) { status = 404; file = path.join(root, '404.html'); } // as GitHub Pages answers
  if (!fs.existsSync(file)) { res.writeHead(404).end(); return; }
  const ext = path.extname(file).slice(1);
  let body = fs.readFileSync(file);
  if (ext === 'html') body = Buffer.from(body.toString('utf8').replace(/;?\s*upgrade-insecure-requests/g, ''), 'utf8');
  res.writeHead(status, { 'content-type': TYPES[ext] || 'application/octet-stream', 'cache-control': 'no-store' });
  res.end(body);
});
server.on('connect', (req, socket) => { leaked++; socket.on('error', () => {}); socket.end('HTTP/1.1 403 Forbidden\r\n\r\n'); });

function playwright() {
  const tries = [() => require('playwright'), () => require('playwright-core'), () => require(path.join(
    execFileSync('npm', ['root', '-g'], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim(), 'playwright'))];
  for (const t of tries) { try { return t(); } catch (_) { /* next place */ } }
  return null;
}

// ── one shot ──────────────────────────────────────────────────────────────
async function shoot(browser, base, out, row, view, scheme, engine) {
  const { at, standin } = resolve(row);
  const file = `${row.kind}-${view.width}-${scheme}${engine === 'webkit' ? '-webkit' : ''}.jpg`;
  const rec = { kind: row.kind, file, engine, address: at === null ? null : '/' + at, viewport: `${view.width}x${view.height}`, scheme };
  if (standin) rec.stands_in_for = '/' + row.path;
  if (at === null) return { ...rec, error: `the build holds no /${row.path}` };

  const port = new URL(base).port;
  const ctx = await browser.newContext({
    viewport: { width: view.width, height: view.height }, colorScheme: scheme, reducedMotion: 'reduce',
    isMobile: view.phone, hasTouch: view.phone, deviceScaleFactor: 1, serviceWorkers: 'block',
    proxy: { server: `http://127.0.0.1:${port}`, bypass: 'localhost,127.0.0.1' },
  });
  let aborted = 0;
  const hosts = new Set(), errors = [];
  const outside = (u) => { try { const x = new URL(u); return /^(https?|wss?):$/.test(x.protocol) && !LOCAL.has(x.hostname); } catch (_) { return false; } };
  await ctx.route('**/*', (r) => {
    if (!outside(r.request().url())) return r.continue();
    aborted++; hosts.add(new URL(r.request().url()).hostname);
    return r.abort();
  });
  try {
    const page = await ctx.newPage();
    page.setDefaultTimeout(20000);
    page.on('pageerror', (e) => errors.push(String(e).slice(0, 300)));
    page.on('console', (m) => {
      if (m.type() !== 'error' || outside(m.location().url || '')) return; // the noise of an aborted request
      if (row.expect === 404 && /404/.test(m.text())) return;
      if ([...hosts].some((h) => m.text().includes(h))) return;
      // Playwright puts a <style> into the page before a photo, and the policy of the site refuses it in WebKit.
      if (engine === 'webkit' && /Refused to apply a stylesheet/i.test(m.text())) return;
      errors.push(m.text().slice(0, 300));
    });
    const state = STATES[row.state] || {};
    if (state.seen) {
      const list = fs.readFileSync(path.join(root, 'index.html'), 'utf8').split('id="brief-timeline"')[1] || '';
      const times = [...new Set([...list.matchAll(/class="when">.*?<time datetime="([^"]+)"/g)].map((m) => m[1]))].sort().reverse();
      if (times.length < 2) rec.state_error = 'the findings of the home page have one time, so no line can stand between them';
      else {
        const seen = times[1];
        await page.addInitScript((v) => { try { if (!localStorage.getItem('cti-brief-seen-ref')) localStorage.setItem('cti-brief-seen-ref', v); } catch (_) { /* blocked */ } }, seen);
      }
    }
    const answer = await page.goto(base + encodeURI(at), { waitUntil: 'load' });
    if (answer && answer.status() !== (row.expect || 200)) rec.status = answer.status();
    await page.waitForLoadState('networkidle', { timeout: 5000 }).catch(() => {});
    await page.waitForTimeout(400);
    // Rows with `content-visibility` get their real height only once seen.
    if (!state.click) {
      await page.evaluate(async () => {
        const step = window.innerHeight * 2, wait = () => new Promise((r) => setTimeout(r, 25));
        for (let y = 0, n = 0; y < document.documentElement.scrollHeight && n < 120; y += step, n++) { window.scrollTo(0, y); await wait(); }
        window.scrollTo(0, 0); await wait();
      });
      await page.waitForTimeout(200);
    } else {
      const button = page.locator(state.click).filter({ visible: true }).first();
      if (await button.count()) { await button.click(); await page.waitForTimeout(400); }
      else rec.state_error = `nothing visible matches ${state.click}`;
    }
    const size = await page.evaluate(() => {
      const d = document.documentElement;
      return { height: Math.max(d.scrollHeight, document.body.scrollHeight), width: d.scrollWidth, title: document.title, at: location.pathname };
    });
    if (decodeURIComponent(size.at) !== decodeURIComponent('/' + at)) rec.landed_on = size.at; // a redirect stub
    rec.title = size.title;
    rec.height_px = size.height;
    rec.screens = Math.round((size.height / view.height) * 10) / 10;
    if (size.width > view.width) rec.scrolls_sideways_px = size.width - view.width;

    const limit = Math.min(MAX_PX, opt.cap ? Math.round(opt.cap * view.height) : MAX_PX);
    const shot = { path: path.join(out, file), type: 'jpeg', quality: opt.quality, animations: 'disabled', timeout: 60000 };
    if (state.click) await page.screenshot(shot); // an open panel is one screen
    else if (size.height > limit) {
      rec.cut_at_px = limit;
      await page.screenshot({ ...shot, fullPage: true, clip: { x: 0, y: 0, width: view.width, height: limit } });
    } else await page.screenshot({ ...shot, fullPage: true });
    rec.bytes = fs.statSync(path.join(out, file)).size;
  } catch (e) {
    rec.error = String(e).split('\n')[0].slice(0, 300);
  } finally {
    await ctx.close().catch(() => {});
  }
  return { ...rec, aborted_outside_requests: aborted, aborted_hosts: [...hosts].sort(), console_errors: errors };
}

// ── the round ─────────────────────────────────────────────────────────────
async function main() {
  const pw = playwright();
  if (!pw) { console.error('Playwright is not installed (npm install -g playwright)'); return 77; }
  const out = path.resolve(dirs[1]);
  fs.mkdirSync(out, { recursive: true });
  await new Promise((ok, no) => { server.once('error', no); server.listen(0, '127.0.0.1', ok); });
  const base = `http://127.0.0.1:${server.address().port}/`;
  const shots = [];
  const jobs = { chromium: [], webkit: [] };
  for (const row of rows) {
    for (const view of VIEWS) {
      if (row.widths && !row.widths.includes(view.width)) continue;
      for (const scheme of SCHEMES) jobs.chromium.push([row, view, scheme]);
    }
    if (row.webkit) jobs.webkit.push([row, VIEWS[0], 'dark']);
  }
  for (const engine of ['chromium', 'webkit']) {
    if (!jobs[engine].length) continue;
    let browser;
    try { browser = await pw[engine].launch({ timeout: 60000 }); }
    catch (e) {
      console.error(`${engine} does not start: ${String(e).split('\n')[0]}`);
      shots.push({ engine, error: `${engine} does not start` });
      continue;
    }
    for (const [row, view, scheme] of jobs[engine]) {
      const rec = await shoot(browser, base, out, row, view, scheme, engine);
      shots.push(rec);
      console.log(`${rec.error ? 'FAIL' : 'ok  '} ${rec.file}  ${rec.screens || '-'} screens  ${Math.round((rec.bytes || 0) / 1024)} KB  aborted ${rec.aborted_outside_requests || 0}`
        + `${rec.cut_at_px ? '  cut at ' + rec.cut_at_px + ' px' : ''}${rec.landed_on ? '  landed on ' + rec.landed_on : ''}`
        + `${rec.scrolls_sideways_px ? '  SIDEWAYS ' + rec.scrolls_sideways_px + ' px' : ''}${(rec.console_errors || []).length ? '  errors ' + rec.console_errors.length : ''}`
        + `${rec.state_error ? '  STATE: ' + rec.state_error : ''}${rec.error ? '  ' + rec.error : ''}`);
    }
    await browser.close();
  }
  server.close();
  if (server.closeAllConnections) server.closeAllConnections();

  const total = shots.reduce((n, s) => n + (s.bytes || 0), 0);
  const failed = shots.filter((s) => s.error || s.state_error);
  const perPage = {};
  for (const s of shots) if (s.address) perPage[s.address] = (perPage[s.address] || 0) + (s.aborted_outside_requests || 0);
  fs.writeFileSync(path.join(out, 'index.json'), JSON.stringify({
    site: root, taken_at: new Date().toISOString(), quality: opt.quality, cap_screens: opt.cap || null, total_bytes: total,
    leaked_requests: leaked, failed: failed.length, shots }, null, 1) + '\n');
  console.log('\noutside requests aborted, per page (all its shots together):');
  for (const [at, n] of Object.entries(perPage)) console.log(`  ${String(n).padStart(4)}  ${at}`);
  console.log(`\n${shots.filter((s) => s.bytes).length} shots, ${(total / 1048576).toFixed(1)} MB${total > BUDGET ? ' (over the 5 MB of the brief: use --cap 2 or a lower --quality for a set to commit)' : ''}, `
    + `${failed.length} failed, ${leaked} outside requests past the first lock (refused by the second)`);
  return failed.length || leaked ? 1 : 0;
}

main().then((code) => process.exit(code), (e) => { console.error(e); process.exit(1); });

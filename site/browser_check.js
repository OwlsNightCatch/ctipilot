#!/usr/bin/env node
/* Layout and behavior checks of a built site in a real browser.

   node site/browser_check.js <built site directory>

   Serves the directory on a free port of 127.0.0.1 and blocks every other
   host, so it needs no network and sends no page view. Exit 0: all pass. Exit 1: a failure, named.
   Exit 77: no Playwright or no browser here, nothing was checked.
   site/test_build.py runs it on its small repository.

   The checks do not depend on how much a build holds: a panel is filled with
   more chips and a table cell with a long word before they are measured. */
'use strict';
const fs = require('fs');
const http = require('http');
const path = require('path');
const { execFileSync } = require('child_process');

const SKIP = 77;
const root = path.resolve(process.argv[2] || '');
if (!process.argv[2] || !fs.existsSync(path.join(root, 'index.html'))) {
  console.error('usage: node site/browser_check.js <built site directory>');
  process.exit(2);
}

function playwright() {
  const tries = [() => require('playwright'), () => require('playwright-core'), () => require(path.join(
    execFileSync('npm', ['root', '-g'], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim(), 'playwright'))];
  for (const t of tries) { try { return t(); } catch (_) { /* next place */ } }
  return null;
}

const TYPES = { html: 'text/html', css: 'text/css', js: 'text/javascript', json: 'application/json', svg: 'image/svg+xml', xml: 'text/xml' };
const server = http.createServer((req, res) => {
  let file = path.join(root, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (file !== root && !file.startsWith(root + path.sep)) { res.writeHead(403).end(); return; }
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  if (!fs.existsSync(file)) { res.writeHead(404).end(); return; }
  res.writeHead(200, { 'content-type': TYPES[path.extname(file).slice(1)] || 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
});

let failures = 0, passed = 0;
function check(name, bad) {
  if (bad && bad.length) { failures++; console.log(`  FAIL ${name}: ${JSON.stringify(bad).slice(0, 600)}`); }
  else passed++;
}

const has = (p) => fs.existsSync(path.join(root, p, 'index.html'));
/** The first page of a kind that holds `mark`. */
function pageWith(dir, mark, max = 400) {
  const out = [];
  (function walk(d) {
    if (out.length || max < 0) return;
    for (const f of fs.readdirSync(d, { withFileTypes: true })) {
      if (out.length) return;
      if (f.isDirectory()) walk(path.join(d, f.name));
      else if (f.name === 'index.html' && max-- > 0 && fs.readFileSync(path.join(d, f.name), 'utf8').includes(mark)) {
        out.push(path.relative(root, d) + '/');
      }
    }
  })(path.join(root, dir));
  return out[0];
}

async function main() {
  const pw = playwright();
  if (!pw) { console.log('browser check skipped: Playwright is not installed'); return SKIP; }
  let browser;
  try { browser = await pw.chromium.launch(); }
  catch (e) {
    const chrome = ['/usr/bin/google-chrome', '/usr/bin/chromium'].find((p) => fs.existsSync(p));
    try { if (!chrome) throw e; browser = await pw.chromium.launch({ executablePath: chrome }); }
    catch (_) { console.log('browser check skipped: no browser starts here'); return SKIP; }
  }
  await new Promise((r) => server.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${server.address().port}/`;

  async function open(at, width, touch) {
    const ctx = await browser.newContext({ viewport: { width, height: width < 700 ? 800 : 900 }, hasTouch: !!touch, isMobile: !!touch, serviceWorkers: 'block' });
    await ctx.route((u) => u.hostname !== '127.0.0.1', (r) => r.abort());
    const page = await ctx.newPage();
    page.on('pageerror', (e) => check(`script error on /${at}`, [String(e)]));
    await page.goto(base + at, { waitUntil: 'load' });
    await page.waitForTimeout(120);
    return page;
  }
  const done = (page) => page.context().close();

  // ── the filter panel shows all it holds ──
  const day = pageWith('daily', 'data-filterbar');
  for (const at of ['', day].filter((p) => p !== undefined)) {
    for (const width of [360, 390, 640, 1440]) {
      const page = await open(at, width, width < 700);
      if (!await page.$('[data-filter-toggle]')) { check(`filter panel of /${at}`, ['no filter button']); await done(page); continue; }
      await page.click('[data-filter-toggle]');
      await page.evaluate(() => {
        const d = document.querySelector('.ftopics') || document.querySelector('[data-filterbar] .fgroup');
        if (d.tagName === 'DETAILS') d.open = true;
        const chip = document.querySelector('[data-filterbar] .fchip');
        for (let i = 0; i < 60; i++) { const c = chip.cloneNode(true); c.firstChild.textContent = 'Some topic ' + i; d.appendChild(c); }
      });
      await page.waitForTimeout(350);
      check(`filter panel cut on /${at} at ${width}`, await page.evaluate(() => {
        const b = document.querySelector('[data-filterbar]');
        return b.scrollHeight > b.clientHeight + 1 ? [`shows ${b.clientHeight} of ${b.scrollHeight} px`] : [];
      }));
      await done(page);
    }
  }

  // ── no column of a table is out of reach ──
  const tables = ['vulnerabilities/', 'sources/', 'threat-model/', 'trends/', 'feeds/', 'ops/'].filter(has);
  for (const at of tables) {
    for (const width of [360, 680, 1024, 1366, 1440]) {
      const page = await open(at, width, width < 700);
      check(`table column out of reach on /${at} at ${width}`, await page.evaluate(() => {
        const bad = [], edge = document.documentElement.clientWidth;
        document.querySelectorAll('details').forEach((d) => { d.open = true; });
        document.querySelectorAll('.data-wrap').forEach((w) => {
          const last = w.querySelector('tbody tr:last-child td:last-child');
          if (last) last.appendChild(document.createTextNode(' ' + 'w'.repeat(24)));
        });
        window.dispatchEvent(new Event('resize'));
        return new Promise((ok) => requestAnimationFrame(() => {
          document.querySelectorAll('.data-wrap').forEach((w, i) => {
            const t = w.querySelector('table');
            if (!t || !t.offsetWidth) return;
            const rows = [...t.rows].filter((r) => r.offsetWidth);
            const scrolls = /auto|scroll/.test(getComputedStyle(w).overflowX);
            const right = Math.max(t.getBoundingClientRect().right, ...rows.map((r) => Math.max(...[...r.cells].filter((c) => c.offsetWidth).map((c) => c.getBoundingClientRect().right))));
            if (right > Math.min(edge, w.getBoundingClientRect().right + 1) + 1 && !scrolls) bad.push(`table ${i + 1} ends at ${Math.round(right)} of ${edge} px and does not scroll`);
            // A head that sticks inside a box that scrolls moves onto the first rows.
            const th = t.tHead && t.tHead.rows[0] && t.tHead.rows[0].cells[0];
            const first = t.tBodies[0] && [...t.tBodies[0].rows].find((r) => r.offsetWidth);
            if (th && th.offsetWidth && first && window.scrollY === 0
                && th.getBoundingClientRect().bottom > first.getBoundingClientRect().top + 2) bad.push(`the head of table ${i + 1} covers its first row`);
          });
          if (document.scrollingElement.scrollWidth > edge + 1) bad.push(`the page is ${document.scrollingElement.scrollWidth} px wide`);
          ok(bad);
        }));
      }));
      await done(page);
    }
  }

  // ── type and name of an entity chip stand apart ──
  const chips = pageWith('entries', 'echip-k');
  if (chips) for (const width of [390, 1440]) {
    const page = await open(chips, width, width < 700);
    check(`chip type glued to its name on /${chips} at ${width}`, await page.evaluate(() => [...document.querySelectorAll('.echip-k')]
      .filter((k) => k.offsetWidth && k.nextElementSibling)
      .filter((k) => { const a = k.getBoundingClientRect(), b = k.nextElementSibling.getClientRects()[0]; return b.top < a.bottom && b.left - a.right < 4; })
      .map((k) => k.parentNode.textContent).slice(0, 3)));
    await done(page);
  }

  // ── on a phone the tasks of a finding stand above its facts ──
  const tasked = pageWith('entries', 'class="edo"');
  if (tasked) for (const [width, first] of [[390, 'tasks'], [1440, 'facts']]) {
    const page = await open(tasked, width, width < 700);
    check(`the ${first} do not come first on /${tasked} at ${width}`, await page.evaluate((want) => {
      const y = (q) => document.querySelector(q).getBoundingClientRect().top;
      return (y('.edo') < y('.fstrip') ? 'tasks' : 'facts') === want ? [] : [y('.edo'), y('.fstrip')];
    }, first));
    await done(page);
  }

  // ── a self-hosted analytics script passes its integrity check and calls its collector alone ──
  // The call is aborted here, so no test ever counts as a view.
  const tag = (fs.readFileSync(path.join(root, 'index.html'), 'utf8').match(/<script[^>]*\bdata-website-id=[^>]*>/) || [''])[0];
  const attr = (name) => (tag.match(new RegExp(`\\b${name}="([^"]*)"`)) || [])[1];
  if (attr('integrity')) for (const changed of [false, true]) {
    const ctx = await browser.newContext({ serviceWorkers: 'block' });
    const calls = [], refused = [];
    await ctx.route((u) => u.hostname !== '127.0.0.1', (r) => {
      calls.push(`${r.request().method()} ${r.request().url()}`);
      return r.abort();
    });
    if (changed) await ctx.route((u) => u.pathname.slice(1) === attr('src').split('?')[0], async (r) => {
      const got = await r.fetch();
      await r.fulfill({ response: got, body: await got.text() + '\n//' });
    });
    const page = await ctx.newPage();
    page.on('console', (m) => { if (/integrity|Content Security Policy/i.test(m.text())) refused.push(m.text().slice(0, 200)); });
    await page.goto(base, { waitUntil: 'load' });
    await page.waitForTimeout(500);
    const runs = await page.evaluate(() => typeof window.umami === 'object');
    const beacons = calls.filter((c) => !c.includes('api.github.com'));
    if (changed) check('a changed analytics script still runs', !runs && !beacons.length ? [] : [runs, beacons]);
    else {
      check('the analytics script does not load', runs && !refused.length ? [] : [runs, refused]);
      check('the analytics script does not call its collector, and only that',
        beacons.length && beacons.every((c) => c === `POST ${attr('data-host-url')}/api/send`) ? [] : [attr('data-host-url'), beacons]);
    }
    await ctx.close();
  }

  // ── a list keeps its filter: in the address, after a reload, after "back" ──
  const shown = (page) => page.evaluate(() => {
    const box = document.querySelector('[data-filter-table], [data-filter-list]');
    const rows = box ? [...(box.tBodies ? box.tBodies[0].rows : box.children)] : [...document.querySelectorAll('.hunt-item')];
    return { rows: rows.filter((r) => !r.hidden && r.style.display !== 'none').map((r) => r.textContent.slice(0, 80)),
      on: [...document.querySelectorAll('[data-filter-chip].active:not([data-value="all"])')].map((c) => c.dataset.value),
      q: (document.querySelector('[data-filter-input], [data-hunt-q]') || {}).value, at: location.search };
  });
  for (const at of ['entities/', 'sources/', 'daily/', 'hunt/'].filter(has)) {
    const page = await open(at, 1440);
    if (!await page.$('[data-filter-input], [data-hunt-q]')) { await done(page); continue; }
    const word = await page.evaluate(() => {
      const chip = document.querySelector('[data-filter-chip]:not(.active):not([data-value="all"])');
      if (chip) chip.click();
      const own = [...document.querySelectorAll('[data-filter-table] tbody tr, [data-filter-list] > *, .hunt-item')].find((x) => x.style.display !== 'none');
      return own ? (own.querySelector('a') || own).textContent.trim().split(/\s+/)[0].toLowerCase() : '';
    });
    if (!word) { check(`/${at} has no row to filter`, [at]); await done(page); continue; }
    await page.fill('[data-filter-input], [data-hunt-q]', word);
    await page.waitForTimeout(400);
    const want = await shown(page);
    check(`filter of /${at} is not in the address`, want.at ? [] : [want]);
    await page.reload({ waitUntil: 'load' });
    await page.waitForTimeout(150);
    const same = async () => JSON.stringify(await shown(page)) === JSON.stringify(want) ? [] : [want, await shown(page)];
    check(`filter of /${at} lost on reload`, await same());
    await page.goto(base + 'about/', { waitUntil: 'load' });
    await page.goBack({ waitUntil: 'load' });
    await page.waitForTimeout(150);
    check(`filter of /${at} lost on back`, await same());
    const copy = await open(at + want.at, 1440);
    const there = await shown(copy);
    check(`shared address of /${at} shows another list`, JSON.stringify(there) === JSON.stringify(want) ? [] : [want, there]);
    await done(copy);
    await page.evaluate(() => {
      document.querySelectorAll('[data-filter-chip][data-value="all"]').forEach((c) => c.click());
      document.querySelectorAll('[data-filter-chip].active:not([data-value="all"])').forEach((c) => c.click());
    });
    await page.fill('[data-filter-input], [data-hunt-q]', '');
    await page.waitForTimeout(400);
    const bare = await shown(page);
    check(`address of /${at} without a filter`, bare.at === '' ? [] : [bare.at]);
    await done(page);
  }

  // ── /vulnerabilities/: rows, filters from the address, the two old addresses ──
  if (has('vulnerabilities/')) {
    const at = 'vulnerabilities/';
    const ready = (page) => page.waitForFunction(() => !document.querySelector('[data-vn-rows][aria-busy]') && !/^Loading/.test(document.querySelector('[data-vn-count]').textContent));
    const ids = (page) => page.evaluate(() => [...document.querySelectorAll('.vn-row')].map((r) => r.dataset.id));
    const goto = async (query, width = 1440) => { const page = await open(at + query, width, width < 700); await ready(page); return page; };
    const data = (name) => JSON.parse(fs.readFileSync(path.join(root, 'data', 'vulns', name), 'utf8'));
    const index = data('index.json');
    const all = Object.values(Object.fromEntries(index.parts.flatMap((p) => data(p.file).rows).map((x) => [x.id, x])));

    // The first row stands on the first screen of a phone, and nothing is asked for before a filter is.
    for (const width of [360, 390]) {
      const page = await open(at, width, true);
      const got = await page.evaluate(() => {
        const row = document.querySelector('.vn-row'), rect = row && row.getBoundingClientRect();
        return { top: rect && Math.round(rect.top + 40), screen: innerHeight, wide: document.scrollingElement.scrollWidth - document.documentElement.clientWidth,
          loaded: performance.getEntriesByType('resource').filter((e) => e.name.includes('data/vulns/')).length };
      });
      check(`the first row of /${at} is below the first screen at ${width}`, got.top && got.top > got.screen ? [got] : []);
      check(`/${at} is wider than the screen at ${width}`, got.wide > 1 ? [got] : []);
      check(`/${at} loads data before a filter asks for it`, got.loaded ? [got] : []);
      await done(page);
    }

    // The script builds the same row as the page came with.
    const first = await open(at, 1440);
    const html = await first.evaluate(() => Object.fromEntries([...document.querySelectorAll('.vn-row')].map((r) => [r.dataset.id, r.innerHTML.replace(/ (target|rel)="[^"]*"/g, '')])));
    await done(first);
    const script = await goto('?days=30');
    check(`the script writes another row than the build on /${at}`, await script.evaluate((was) => [...document.querySelectorAll('.vn-row')]
      .filter((r) => was[r.dataset.id]).map((r) => [was[r.dataset.id], r.innerHTML.replace(/ (target|rel)="[^"]*"/g, '')]).filter(([a, b]) => a !== b).slice(0, 2), html));
    await done(script);

    // Each filter works from the address, and keeps only what it names.
    const from = (days) => { const d = new Date(index.today + 'T00:00:00Z'); d.setUTCDate(d.getUTCDate() - days + 1); return d.toISOString().slice(0, 10); };
    const family = (all.find((x) => x.known) || {}).known;
    for (const [query, keep] of [
      ['?status=dropped&days=all', (x) => x.status === 'dropped'],
      ['?status=due&days=all', (x) => x.status === 'due'],
      ['?status=tracked&days=all', (x) => x.status === 'tracked'],
      ['?status=all&days=30', (x) => x.day >= from(30)],
      ['?exploited=any&days=all', (x) => x.status !== 'tracked' && x.exploited],
      ['?exploited=kev&days=all&status=all', (x) => x.exploited && x.exploited.by.includes('kev')],
      ['?score=9&days=all&status=all', (x) => x.score && x.score[0] >= 9],
      ['?score=none&days=all&status=all', (x) => !x.score],
      ...(family ? [[`?family=${family}&days=all&status=all`, (x) => x.known === family]] : []),
    ]) {
      const page = await goto(query);
      const want = all.filter(keep).length, got = await ids(page);
      const count = await page.evaluate(() => parseInt(document.querySelector('[data-vn-count]').textContent.replace(/,/g, ''), 10));
      const wrong = got.filter((id) => !keep(all.find((x) => x.id === id)));
      check(`/${at}${query} shows another list`, count === want && !wrong.length && got.length === Math.min(want, 50) ? [] : [{ count, want, wrong: wrong.slice(0, 3), rows: got.length }]);
      check(`/${at}${query} loses its address`, new URL(page.url()).search === query ? [] : [page.url()]);
      await done(page);
    }

    // A search finds a row of any status, "back" and a second reader see the same.
    const one = all.find((x) => x.status === 'dropped') || all[0];
    if (one) {
      const page = await goto('');
      await page.fill('[data-vn-form] [name=q]', one.id);
      await page.waitForFunction(() => /[?&]q=/.test(location.search));
      await ready(page);
      check(`a search on /${at} does not find ${one.id}`, (await ids(page)).includes(one.id) ? [] : [await ids(page)]);
      const copy = await goto(new URL(page.url()).search);
      check(`a shared search of /${at} shows another list`, JSON.stringify(await ids(copy)) === JSON.stringify(await ids(page)) ? [] : [await ids(copy)]);
      await done(copy);
      await done(page);
    }
    const miss = await goto('?q=CVE-1999-99999999');
    check(`an unknown CVE on /${at} reads as an all-clear`, await miss.evaluate(() => /not an all-clear/.test(document.querySelector('[data-vn-empty]').textContent)
      && document.querySelector('[data-vn-note] a[href*="cve.org"]') ? [] : [document.querySelector('[data-vn-empty]').textContent]));
    await done(miss);

    // Without the data the rows of the page stay, and the page says why.
    const off = await open(at, 1440);
    await off.route('**/data/vulns/**', (r) => r.abort());
    const before = await ids(off);
    await off.click('[data-vn-status=dropped]');
    await off.waitForFunction(() => /could not be loaded/.test(document.querySelector('[data-vn-count]').textContent));
    check(`/${at} loses its rows when the data does not load`, JSON.stringify(await ids(off)) === JSON.stringify(before) ? [] : [before.length]);
    await done(off);

    // The old addresses keep query and fragment, and a fragment opens its closed block.
    for (const [old, want] of [['cves/?q=gateway', '?q=gateway'], ['cves/?state=dropped&exploited=1', '?status=dropped&exploited=any&days=all'], ['stream/#rules', '#rules']]) {
      if (!has(old.split(/[?#]/)[0])) continue;
      const page = await open(old, 1440);
      await page.waitForURL('**/vulnerabilities/**');
      const u = new URL(page.url());
      check(`/${old} does not lead to /${at}${want}`, u.search + u.hash === want ? [] : [page.url()]);
      if (want === '#rules') {
        await page.waitForSelector('#rules');
        check('a link to the rules leaves them closed', await page.evaluate(() => document.getElementById('rules').closest('details').open ? [] : ['closed']));
      }
      await done(page);
    }
    check(`/${at} stores something in the browser`, /localStorage|sessionStorage|document\.cookie|indexedDB/.test(fs.readFileSync(path.join(root, 'assets/js/vulns.js'), 'utf8')) ? ['vulns.js'] : []);
  }

  // ── a brief keeps its finding filters the same way ──
  for (const at of ['', day, 'changes/'].filter((p) => p !== undefined && (p === '' || has(p)))) {
    const page = await open(at, 1440);
    const on = () => page.evaluate(() => [...document.querySelectorAll('.fchip.on[data-fk]')].map((c) => c.dataset.fk + ':' + c.dataset.fv).join());
    const picked = await page.evaluate(() => {
      const c = [...document.querySelectorAll('.fchip[data-fk]:not([data-fk=watch])')].slice(0, 2);
      c.forEach((x) => x.click());
      return c.map((x) => x.dataset.fk + ':' + x.dataset.fv).join();
    });
    if (!picked) { await done(page); continue; }
    await page.reload({ waitUntil: 'load' });
    check(`finding filters of /${at} lost on reload`, await on() === picked ? [] : [picked, await on()]);
    await page.goto(base + 'about/', { waitUntil: 'load' });
    await page.goBack({ waitUntil: 'load' });
    check(`finding filters of /${at} lost on back`, await on() === picked ? [] : [picked, await on()]);
    check(`finding filters of /${at} are not in the address`, new URL(page.url()).search ? [] : [page.url()]);
    await done(page);
  }

  await browser.close();
  console.log(`browser check: ${passed} passed, ${failures} failed`);
  return failures ? 1 : 0;
}

main().then((code) => { server.close(); process.exit(code); },
  (e) => { console.error(e); process.exit(1); });

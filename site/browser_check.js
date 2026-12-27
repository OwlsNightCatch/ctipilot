#!/usr/bin/env node
/* Layout and behavior checks of a built site in a real browser.

   node site/browser_check.js <built site directory>

   With --tracker after the directory: only the tracker, and it prints what each
   kind of visit tried to send. With --hostile: only what the scripts do with
   text that is markup, on a build whose every text field holds some.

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
const trackerOnly = process.argv[3] === '--tracker', hostileOnly = process.argv[3] === '--hostile';
if (!process.argv[2] || !fs.existsSync(path.join(root, 'index.html'))) {
  console.error('usage: node site/browser_check.js <built site directory> [--tracker | --hostile]');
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

// ── the tracker: who is counted, and what a page tries to send ──
/* Every page here comes from the disk under the name of any host, the
   production one too, and every other request is written down and aborted. So
   nothing is counted, and what a reader's browser would send is seen. */
async function trackerChecks(browser) {
  const tag = (fs.readFileSync(path.join(root, 'index.html'), 'utf8').match(/<script[^>]*\bdata-website-id=[^>]*>/) || [''])[0];
  const attr = (name) => (tag.match(new RegExp(`\\b${name}="([^"]*)"`)) || [])[1];
  if (!attr('integrity')) { if (trackerOnly) console.log('no self-hosted tracker in this build'); return; }
  const host = attr('data-domains'), collector = `${attr('data-host-url')}/api/send`, script = attr('src').split('?')[0];
  const link = 'https://vendor.example/advisory/1';

  async function visit(name, { at = `https://${host}/`, person = false, click = false, webdriver = false, marks = '', changed = false, act = null }, want) {
    const ctx = await browser.newContext({ serviceWorkers: 'block', viewport: { width: 1000, height: 700 } });
    const mine = new URL(at).hostname, sent = [], other = [], refused = [];
    // Playwright's browser reports automation, as it should. Only the first case keeps that.
    if (!webdriver) await ctx.addInitScript(() => Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }));
    await ctx.route(() => true, (r) => {
      const req = r.request(), u = new URL(req.url());
      if (u.hostname === mine) {
        let file = path.join(root, decodeURIComponent(u.pathname));
        if (file.endsWith(path.sep)) file = path.join(file, 'index.html');
        if ((file !== root && !file.startsWith(root + path.sep)) || !fs.existsSync(file)) return r.fulfill({ status: 404, body: '' });
        let body = fs.readFileSync(file);
        if (marks && file.endsWith('.html')) body = Buffer.from(body.toString('utf8').replace('data-website-id=', `${marks} data-website-id=`));
        if (changed && u.pathname.slice(1) === script) body = Buffer.concat([body, Buffer.from('\n//')]);
        return r.fulfill({ status: 200, contentType: TYPES[path.extname(file).slice(1)] || 'application/octet-stream', body });
      }
      if (req.method() === 'POST' && req.url() === collector) {
        let load = null;
        try { load = JSON.parse(req.postData()); } catch (_) { /* named below */ }
        sent.push(!load ? 'a call nobody can read' : load.payload.name ? [load.payload.name, load.payload.data] : `${load.type === 'event' ? 'view' : load.type} ${load.payload.url}`);
      } else other.push(`${req.method()} ${req.url()}`);
      return r.abort();
    });
    const page = await ctx.newPage();
    page.on('console', (m) => { if (/integrity|Content Security Policy/i.test(m.text())) refused.push(m.text().slice(0, 200)); });
    await page.goto(at, { waitUntil: 'load' });
    await page.evaluate((href) => {
      window.scrollTo(0, 400);
      const box = document.createElement('p');
      box.dataset.region = 'sources';
      box.innerHTML = '<a id="track-probe" target="_blank" rel="noopener">outside</a>';
      box.firstChild.href = href;
      // Property by property: the policy of a page refuses a style attribute, from this check too.
      Object.assign(box.firstChild.style, { position: 'fixed', top: '0', left: '0', zIndex: '99999', padding: '20px' });
      document.body.appendChild(box);
    }, `${link}?token=abc&q=typed+words#part`);
    if (person) await page.mouse.move(300, 300);
    if (person) await page.mouse.move(320, 340);
    if (click) await page.click('#track-probe');
    if (act) {
      // The link of a download stays where it is, so the page stays open.
      await page.evaluate(() => document.addEventListener('click', (ev) => { if (ev.target.closest('a[href]')) ev.preventDefault(); }));
      await act(page);
    }
    await page.waitForTimeout(500);
    const runs = await page.evaluate(() => typeof window.umami === 'object');
    await ctx.close();
    if (trackerOnly) console.log(`${name}\n  tried to send: ${sent.length ? sent.map((s) => JSON.stringify(s)).join('\n                 ') : 'nothing'}`);
    check(`tracker, ${name}`, JSON.stringify(sent) === JSON.stringify(want) ? [] : [{ sent, want }]);
    check(`tracker, ${name}: the script ${changed ? 'runs although it was changed' : 'does not run'}`, runs === !changed && (changed || !refused.length) ? [] : [runs, refused]);
    const strange = other.filter((c) => !c.includes(link));
    check(`tracker, ${name}: the page calls another host`, strange);
  }

  const view = `view https://${host}/`, event = ['open-external', { link, place: 'sources' }];
  const all = { person: true, click: true };
  await visit('an automated browser', { ...all, webdriver: true }, []);
  await visit('before a person shows, scrolled by a script', {}, []);
  await visit('after a pointer moved', { person: true }, [view]);
  await visit('after a click on a link that leaves the site', all, [view, event]);
  await visit('on localhost', { ...all, at: 'http://localhost/' }, []);
  await visit('on another host', { ...all, at: 'https://preview.example/' }, []);
  // What a reader typed stands in the address.
  if (has('vulnerabilities/')) await visit('words in the address stay here', { ...all, at: `https://${host}/vulnerabilities/?q=typed+words` }, [`view https://${host}/vulnerabilities/`, event]);
  await visit('events off', { ...all, marks: 'data-events="off"' }, [view]);
  await visit('the human signal off', { marks: 'data-human-signal="off"' }, [view]);
  await visit('a changed script file', { ...all, changed: true }, []);

  // Each of the other six events once, from the control a reader uses.
  const html = (at) => fs.readFileSync(path.join(root, at, 'index.html'), 'utf8');
  const at = (p) => `https://${host}/${p}`, seen = (p) => `view ${at(p)}`;
  const finding = pageWith('entries', 'data-copy-ticket');
  if (finding) for (const name of ['copy-ticket', 'copy-link']) {
    const button = html(finding).match(new RegExp(`<button[^>]*data-${name}[ >][^>]*`))[0], of = (k) => button.match(new RegExp(`data-${k}="([^"]*)"`))[1];
    await visit(name, { at: at(finding), person: true, act: (page) => page.click(`[data-${name}]`) }, [seen(finding), [name, { priority: of('priority'), kind: of('kind') }]]);
  }
  if (has('feeds/')) await visit('download', { at: at('feeds/'), person: true, act: (page) => page.click('main a[href$="data/actions.json"]') }, [seen('feeds/'), ['download', { file: 'json' }]]);
  if (has('entities/') && html('entities/').includes('data-filter-chip')) await visit('filter, a choice and then words', { at: at('entities/'), person: true, act: async (page) => {
    // The panel of the choices is closed until a reader opens it.
    const closed = page.locator('details.filter:not([open]) > summary').first();
    if (await closed.count()) await closed.click();
    await page.click('[data-filter-chip][aria-pressed="false"]');
    await page.fill('[data-filter-input]', 'words nobody may see');
    await page.waitForTimeout(600);
    await page.fill('[data-filter-input]', 'and more of them');
    await page.waitForTimeout(600);
  } }, [seen('entities/'), ['filter', { filter: 'list' }], ['filter', { filter: 'text' }]]);
  await visit('window', { person: true, act: (page) => page.selectOption('[data-window-select]', '72') }, [view, ['window', { window: '72' }]]);
  const week = path.join(root, 'data', 'timeline.json'), doc = fs.existsSync(week) ? JSON.parse(fs.readFileSync(week, 'utf8')) : { entries: [] };
  const hasTasks = doc.entries.some((e) => (e.actions || []).length && Date.parse(e.last_changed_at) > Date.parse(doc.generated_at) - 6 * 864e5);
  if (hasTasks) await visit('copy-tasks', { at: at('?w=168'), person: true, act: async (page) => {
    await page.click('[data-tab=tasks]');
    await page.click('[data-copy-actions]');
  } }, [view, ['copy-tasks', {}]]);
}

// ── text that is markup stays text ──
/* The build under test holds `evil()` markup in every text field, so its data
   files do too. Here the scripts read them. The addresses are ones that
   somebody could send to a reader. */
async function hostileChecks(open, done) {
  const evil = '"><img src=x onerror=evil()>', q = encodeURIComponent(evil);
  const names = JSON.parse(fs.readFileSync(path.join(root, 'data', 'attack.json'), 'utf8')).entities.map((e) => encodeURIComponent(e.key));
  const markup = () => ({
    made: [...document.querySelectorAll('img, iframe, object, embed, base, style, script:not([src]):not([type*=json])')].map((e) => e.outerHTML.slice(0, 120)),
    marks: [...document.querySelectorAll('*')].flatMap((e) => [...e.attributes].filter((a) => /^on|^style$/.test(a.name) && a.value.includes('evil')).map((a) => `${e.tagName} ${a.name}`)),
    links: [...document.querySelectorAll('a[href]')].filter((a) => !/^(https?|mailto):$/.test(a.protocol)).map((a) => a.outerHTML.slice(0, 120)),
  });
  const clean = async (page, name) => {
    const got = await page.evaluate(markup);
    for (const [k, v] of Object.entries(got)) check(`${name}: text became markup (${k})`, v);
  };
  // An address in the graph's data, which the build writes itself: the script must not trust it either.
  const badGraph = (ctx) => ctx.route('**/data/graph.json', async (r) => {
    const res = await r.fetch(), graph = await res.json();
    graph.nodes.forEach((n) => { n.at = `entities/x${evil}`; });
    return r.fulfill({ response: res, json: graph });
  });
  const cases = ['', `?q=${q}`, 'daily/', 'changes/', 'entities/', 'sources/', 'hunt/', 'threat-model/', 'trends/', 'attack/', 'graph/', 'vulnerabilities/?days=all&status=all',
    `vulnerabilities/?q=${q}`, `404.html?${q}`, `404.html#${q}`, pageWith('entries', 'data-copy-ticket'),
    `graph/?focus=${names.slice(0, 2).join()}`, `attack/?sel=${names.slice(0, 3).join()}`];
  for (const at of cases.filter((x) => x !== undefined)) {
    const page = await open(at, 1200, false, badGraph);
    await page.waitForTimeout(600);
    await clean(page, `/${at}`);
    // The dialog of a technique, then the results of a search.
    await page.evaluate(() => { const t = document.querySelector('.tech:not([hidden])'); if (t) t.click(); });
    await clean(page, `/${at}, with a technique open`);
    await page.evaluate(() => { const s = document.querySelector('[data-search-open]'); if (s) s.click(); });
    if (await page.evaluate(() => { const i = document.querySelector('#q'); if (i) { i.value = 'evil'; i.dispatchEvent(new Event('input')); } return !!i; })) await page.waitForTimeout(500);
    await clean(page, `/${at}, with the search open`);
    await done(page);
  }
  // Names that every object of the language has are no names of the data.
  for (const [at, ok] of [
    ['graph/?focus=constructor,__proto__&to=toString', () => /not in the graph/.test((document.querySelector('[data-graph-note]') || {}).textContent || '')],
    ['attack/?sel=constructor,__proto__', () => !/could not be loaded/.test((document.querySelector('[data-atk-status]') || {}).textContent || '')],
    ['404.html#%', () => true]]) {
    const page = await open(at, 1200);
    await page.waitForTimeout(600);
    check(`/${at} breaks the page`, await page.evaluate(ok) ? [] : [await page.evaluate(() => document.querySelector('main').innerText.slice(0, 200))]);
    await done(page);
  }
}

async function main() {
  const pw = playwright();
  if (!pw) { console.log('browser check skipped: Playwright is not installed'); return SKIP; }
  let browser;
  // A second lock beside the blocked requests: no name of another host resolves.
  const args = ['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'];
  try { browser = await pw.chromium.launch({ args }); }
  catch (e) {
    const chrome = ['/usr/bin/google-chrome', '/usr/bin/chromium'].find((p) => fs.existsSync(p));
    try { if (!chrome) throw e; browser = await pw.chromium.launch({ executablePath: chrome, args }); }
    catch (_) { console.log('browser check skipped: no browser starts here'); return SKIP; }
  }
  await new Promise((r) => server.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${server.address().port}/`;

  async function open(at, width, touch, before) {
    const ctx = await browser.newContext({ viewport: { width, height: width < 700 ? 800 : 900 }, hasTouch: !!touch, isMobile: !!touch, serviceWorkers: 'block' });
    await ctx.route((u) => u.hostname !== '127.0.0.1', (r) => r.abort());
    if (before) await before(ctx);
    const page = await ctx.newPage();
    // Nothing of the site needs what its policy refuses.
    page.on('console', (m) => { if (/Content Security Policy/i.test(m.text())) check(`the policy of /${at} refuses something`, [m.text().slice(0, 300)]); });
    page.on('pageerror', (e) => check(`script error on /${at}`, [String(e)]));
    await page.goto(base + at, { waitUntil: 'load' });
    await page.waitForTimeout(120);
    return page;
  }
  const done = (page) => page.context().close();

  if (hostileOnly) { await hostileChecks(open, done); return finish(browser); }
  await trackerChecks(browser);
  if (trackerOnly) return finish(browser);

  // ── every kind of page, by the rules of the design ──
  const audit = fs.readFileSync(path.join(__dirname, 'page_audit.js'), 'utf8');
  const changedAt = pageWith('entries', '<h2>Changed ');
  const tasked = pageWith('entries', '<ul class="tasks"');
  /** The page of a name of this type, the largest one: most rows, longest words. */
  const nameOf = (type) => {
    const dir = path.join(root, 'entities'), size = (d) => fs.statSync(path.join(dir, d, 'index.html')).size;
    const all = fs.existsSync(dir) ? fs.readdirSync(dir).filter((d) => d.startsWith(`${type}:`)) : [];
    return all.length ? `entities/${encodeURIComponent(all.reduce((a, b) => (size(b) > size(a) ? b : a)))}/` : undefined;
  };
  // One address of each kind of page. A new kind gets its line here.
  const kinds = [...new Set(['', tasked, pageWith('entries', 'id="cves"'), pageWith('entries', 'id="revision-history"'), pageWith('entries', '<div class="scroll"'),
    pageWith('daily', 'data-rows'), 'daily/', 'changes/', 'tags/', pageWith('tags', 'data-card'), pageWith('regions', 'data-card'), pageWith('sectors', 'data-card'),
    'vulnerabilities/', 'entities/', 'sources/',
    pageWith('sources', 'content="noindex, follow"'), pageWith('entities', '<a href="#triage-history">Published</a>', 9000),
    pageWith('entities', '<div class="name meta"><p>Dropped</p>', 9000), pageWith('entities', 'id="connections"', 9000), pageWith('entities', 'id="guidance"', 9000),
    ...['actor', 'campaign', 'malware', 'tool', 'incident', 'report', 'trend', 'policy', 'product'].map((t) => nameOf(t)),
    ...['about/', 'feeds/', 'ops/', 'about/docs/pipeline/', 'about/docs/vulnerability-layer/', 'about/docs/adr/', 'about/prompts/cti-run/', 'about/prompts/changelog/'].filter(has),
    pageWith('about/docs/adr', 'Decision record'), pageWith('about/docs/measurements', 'Measurement'), pageWith('runs', 'id="telemetry"'),
    pageWith('runs', 'id="changed"', 9000), '404.html'])].filter((p) => p !== undefined);
  const dataOf = (name) => { const f = path.join(root, 'data', name); return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null; };
  // The two names with the most connections, and the three with the most techniques: the opened states of /graph/ and /attack/.
  const graphNames = ((graph) => {
    const n = {};
    (graph ? graph.edges : []).forEach((e) => { for (const x of [e.source, e.target]) n[x] = (n[x] || 0) + 1; });
    return (graph ? graph.nodes : []).filter((x) => x.kind === 'entity' && n[x.id]).sort((a, b) => n[b.id] - n[a.id]).slice(0, 2);
  })(dataOf('graph.json'));
  const attackNames = ((dataOf('attack.json') || {}).entities || []).filter((x) => x.type !== 'cve')
    .sort((a, b) => Object.keys(b.techniques).length - Object.keys(a.techniques).length).slice(0, 3);
  const graphAt = graphNames.length && `graph/?focus=${encodeURIComponent(graphNames[0].id)}`;
  const attackAt = attackNames.length > 1 && `attack/?sel=${encodeURIComponent(attackNames.map((x) => x.key).join())}`;
  kinds.push(...['hunt/', 'attack/', 'graph/', 'threat-model/', 'trends/'].filter(has));
  if (has('graph/') && graphAt) kinds.push(graphAt);
  if (has('attack/') && attackAt) kinds.push(attackAt);
  const RULES = { wide: 'is wider than the screen', type: 'has a size or weight of type that is not one of the design', tap: 'has a target under 44 px',
    over: 'has text on text', broken: 'breaks a word inside itself', watch: 'has a Watch button' };
  for (const at of kinds) for (const width of [320, 360, 390, 720, 1040, 1440]) for (const scheme of width === 390 ? ['light', 'dark'] : ['light']) {
    const page = await open(at, width, width < 720);
    await page.emulateMedia({ colorScheme: scheme });
    await page.evaluate(audit);
    // Once as it opens, once with every closed block open and the longest words in place.
    for (const state of ['as it opens', 'with all blocks open']) {
      const got = await page.evaluate(() => window.pageAudit());
      for (const [rule, words] of Object.entries(RULES)) check(`/${at} ${words} at ${width}, ${scheme}, ${state}`, got[rule]);
      await page.evaluate(() => document.querySelectorAll('details').forEach((d) => { d.open = true; }));
    }
    await done(page);
  }

  // ── the header names the site on every phone, and paper does too ──
  for (const width of [320, 360, 390]) {
    const page = await open('', width, true);
    check(`the header does not name the site at ${width}`, await page.evaluate(() => {
      const brand = document.querySelector('.brand'), end = document.querySelector('.i-menu').getBoundingClientRect().right;
      const range = document.createRange();
      range.selectNodeContents(brand);
      const drawn = [...range.getClientRects()].some((r) => r.width > 20 && r.top >= 0 && r.bottom <= document.querySelector('.bar').getBoundingClientRect().bottom + 1);
      return drawn && end <= innerWidth ? [] : [{ drawn, end }];
    }));
    await done(page);
  }
  {
    const page = await open(tasked || '', 1000);
    await page.emulateMedia({ media: 'print' });
    check('a printed page does not say that an AI wrote it, or whose page it is', await page.evaluate(() => {
      const seen = [...document.querySelectorAll('.notice, .paper')].filter((e) => e.checkVisibility()).map((e) => e.textContent).join(' ');
      return /\bAI\b/.test(seen) && /https?:\/\//.test(seen) ? [] : [seen.slice(0, 200)];
    }));
    await done(page);
  }

  // ── fields look alike in every engine, code that goes on says so, two rules never lie on each other ──
  {
    const page = await open(has('vulnerabilities/') ? 'vulnerabilities/' : '', 1440);
    check('a select keeps the look of the browser', await page.evaluate(() => [...document.querySelectorAll('select')].filter((s) => {
      const css = getComputedStyle(s);
      return css.appearance !== 'none' || css.backgroundImage === 'none' || parseFloat(css.paddingRight) < 20;
    }).map((s) => s.name || s.id)));
    await page.evaluate(() => document.querySelector('[data-search-open]').click());
    check('the field of the search is bold', await page.evaluate(() => { const w = getComputedStyle(document.querySelector('#q')).fontWeight; return w === '400' ? [] : [w]; }));
    await done(page);
  }
  if (tasked) {
    const page = await open(tasked, 1440);
    check('two rules lie on each other above the reference part', await page.evaluate(() => {
      const ref = document.querySelector('.ref'), first = ref && ref.querySelector('.sec');
      return ref && first && parseFloat(getComputedStyle(ref).borderTopWidth) && parseFloat(getComputedStyle(first).borderTopWidth) ? ['.ref'] : [];
    }));
    await done(page);
  }

  // ── running text ends where all other text ends, a link looks like one, code that goes on shows a shade ──
  for (const at of [nameOf('actor'), changedAt, 'ops/', 'threat-model/'].filter((p) => p && has(p))) {
    const page = await open(at, 1440);
    check(`a paragraph of /${at} runs wider than the other text`, await page.evaluate(() => {
      const most = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--measure')) * 16 + 1;
      return [...document.querySelectorAll('.body > p:not(.lead), .more-text > p')].filter((p) => p.checkVisibility() && p.getBoundingClientRect().width > most).map((p) => p.textContent.slice(0, 60));
    }));
    check(`the page list of /${at} does not look like links`, await page.evaluate(() => [...document.querySelectorAll('.toc a')].filter((a) => a.checkVisibility() && getComputedStyle(a).textDecorationLine !== 'underline').slice(0, 2).map((a) => a.textContent)));
    await done(page);
  }
  if (has('about/docs/vulnerability-layer/')) {
    const page = await open('about/docs/vulnerability-layer/', 390, true);
    check('a block of code that goes on does not show it', await page.evaluate(() => [...document.querySelectorAll('.doc pre')].filter((p) => p.scrollWidth > p.clientWidth + 1 && getComputedStyle(p).backgroundImage === 'none').slice(0, 2).map((p) => p.textContent.slice(0, 40))));
    await done(page);
  }
  if (has('vulnerabilities/')) {
    const page = await open('vulnerabilities/', 390, true);
    check('the facts of a CVE row stand at uneven distances on the phone', await page.evaluate(() => [...document.querySelectorAll('.cve-rows tbody tr')].flatMap((tr) => {
      const cells = [...tr.cells].slice(1, -1).filter((c) => c.offsetWidth), at = (c) => { const r = document.createRange(); r.selectNodeContents(c); return r.getBoundingClientRect(); };
      return cells.slice(1).filter((c, i) => !c.dataset.l && at(c).top === at(cells[i]).top && at(c).left - at(cells[i]).right > 24).map((c) => c.textContent);
    }).slice(0, 3)));
    await done(page);
  }

  // ── what to do comes before the facts, at every width ──
  if (tasked) for (const width of [390, 1440]) {
    const page = await open(tasked, width, width < 700);
    check(`the tasks do not come first on /${tasked} at ${width}`, await page.evaluate(() => {
      const y = (q) => document.querySelector(q).getBoundingClientRect().top;
      return y('h1') < y('.tasks') && y('.tasks') < y('.strip') ? [] : [y('h1'), y('.tasks'), y('.strip')];
    }));
    await done(page);
  }

  // ── the reference part of a finding: open on the desktop, one line on the phone, and a link into it opens it ──
  const changed = pageWith('entries', 'id="revision-history"');
  if (changed) for (const [at, width, want] of [[changed, 1440, true], [changed, 390, false], [`${changed}#revision-history`, 390, true]]) {
    const page = await open(at, width, width < 700);
    const is = await page.evaluate(() => document.querySelector('.ref').open);
    check(`the reference part of /${at} at ${width}`, is === want ? [] : [{ open: is }]);
    await done(page);
  }

  // ── every column of the run log is on the screen, and a run id stays in one piece ──
  if (has('ops/')) {
    const page = await open('ops/', 1440);
    check('/ops/ cuts off a column of the run log', await page.evaluate(() => [...document.querySelectorAll('#runs th')].filter((t) => t.offsetWidth && t.getBoundingClientRect().right > innerWidth).map((t) => t.textContent)));
    check('/ops/ breaks a run id', await page.evaluate(() => [...document.querySelectorAll('a.id')].filter((a) => a.offsetWidth && a.getClientRects().length > 1).map((a) => a.textContent)));
    await done(page);
  }

  // ── menu and More open and close, with and without a script ──
  for (const javaScriptEnabled of [true, false]) for (const [width, button, box] of [[390, '.i-menu', '#menu'], [1440, '.menu > button', '#more']]) {
    const ctx = await browser.newContext({ viewport: { width, height: 800 }, javaScriptEnabled, serviceWorkers: 'block' });
    await ctx.route((u) => u.hostname !== '127.0.0.1', (r) => r.abort());
    const page = await ctx.newPage(), seen = [];
    await page.goto(base, { waitUntil: 'load' });
    seen.push(await page.isVisible(`${box} a`));
    await page.click(button);
    seen.push(await page.isVisible(`${box} a`));
    await page.keyboard.press('Escape');
    seen.push(await page.isVisible(`${box} a`));
    check(`the menu ${box} at ${width} ${javaScriptEnabled ? 'with' : 'without'} a script`, seen.join() === 'false,true,false' ? [] : seen);
    if (!javaScriptEnabled) {
      const dead = await page.evaluate(() => [...document.querySelectorAll('.js')].filter((e) => e.offsetWidth).map((e) => e.className)).catch(() => []);
      check(`controls that need a script show without one at ${width}`, dead);
    }
    await ctx.close();
  }

  // ── the line of the last visit: once, between what is new and what was seen ──
  {
    const page = await open('?w=168', 1440);
    const times = await page.evaluate(() => [...document.querySelectorAll('#brief-timeline .row .when time')].map((t) => t.getAttribute('datetime')).sort());
    const lines = () => page.evaluate(() => {
      const line = document.querySelectorAll('[data-visit]'), at = (r) => r.querySelector('.when time').getAttribute('datetime');
      const rows = [...document.querySelectorAll('#brief-timeline .row')], y = line[0] && line[0].getBoundingClientRect().top;
      return { lines: line.length, above: rows.filter((r) => r.getBoundingClientRect().top < y).map(at), below: rows.filter((r) => r.getBoundingClientRect().top > y).map(at) };
    });
    check('a first visit has a line of the last visit', (await lines()).lines ? ['line'] : []);
    const visit = async (at) => {
      await page.evaluate((t) => { sessionStorage.clear(); localStorage.clear(); localStorage.setItem('cti-brief-seen-ref', t); localStorage.setItem('cti-brief-seen-at', t); localStorage.setItem('cti-watch', '["x"]'); }, at);
      await page.goto(base + '?w=168', { waitUntil: 'load' });
      await page.waitForTimeout(200);
      return lines();
    };
    if (times.length > 1 && times[0] !== times[times.length - 1]) {
      const cut = times[0], got = await visit(cut);
      check('the line of the last visit stands at the wrong place', got.lines === 1 && got.above.length && got.below.length
        && got.above.every((t) => t > cut) && got.below.every((t) => t <= cut) ? [] : [cut, got]);
    }
    check('a visit with nothing new has a line', (await visit('2999-01-01T00:00:00Z')).lines ? ['line'] : []);
    check('the list "cti-watch" of an earlier version stays in the browser', await page.evaluate(() => localStorage.getItem('cti-watch')) === null ? [] : ['cti-watch']);
    await done(page);
  }
  // ── the tabs, a tick and the copy button of the live page ──
  {
    const page = await open('?w=168', 390, true);
    const n = () => page.evaluate(() => +document.querySelector('[data-count=tasks]').textContent);
    await page.click('[data-tab=tasks]');
    check('the Tasks tab does not show the tasks', await page.isVisible('#action-items') && !await page.isVisible('#brief-timeline') ? [] : ['tasks']);
    if (await page.$('.tick input')) {
      const before = await n();
      await page.click('.tick');
      check('a ticked task still counts', await n() === before - 1 ? [] : [before, await n()]);
      await page.reload({ waitUntil: 'load' });
      await page.waitForTimeout(200);
      check('a tick is lost on reload', await page.evaluate(() => !!document.querySelector('.tick input:checked')) ? [] : ['tick']);
    }
    await done(page);
  }

  // ── a list keeps its filter: in the address, after a reload, after "back" ──
  const shown = (page) => page.evaluate(() => {
    const box = document.querySelector('[data-filter-table]');
    const rows = box ? [...box.tBodies[0].rows] : [...document.querySelectorAll('.hunt-item')];
    return { rows: rows.filter((r) => !r.hidden && r.style.display !== 'none').map((r) => r.textContent.slice(0, 80)),
      on: [...document.querySelectorAll('[data-filter-chip][aria-pressed="true"]:not([data-value="all"])')].map((c) => c.dataset.value),
      q: (document.querySelector('[data-filter-input], [data-hunt-q]') || {}).value, at: location.search };
  });
  for (const at of ['entities/', 'sources/', 'hunt/'].filter(has)) {
    const page = await open(at, 1440);
    if (!await page.$('[data-filter-input], [data-hunt-q]')) { await done(page); continue; }
    const word = await page.evaluate(() => {
      const chip = document.querySelector('[data-filter-chip][aria-pressed="false"]:not([data-value="all"])');
      if (chip) chip.click();
      const own = [...document.querySelectorAll('[data-filter-table] tbody tr, .hunt-item')].find((x) => x.style.display !== 'none');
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
      document.querySelectorAll('[data-filter-chip][aria-pressed="true"]:not([data-value="all"])').forEach((c) => c.click());
    });
    await page.fill('[data-filter-input], [data-hunt-q]', '');
    await page.waitForTimeout(400);
    const bare = await shown(page);
    check(`address of /${at} without a filter`, bare.at === '' ? [] : [bare.at]);
    await done(page);
  }

  // ── the lists of a day, of /changes/ and of the archive ──
  // A chip narrows the rows, its number and what holds them follow, the tasks go with their finding, and the address keeps it.
  for (const at of [pageWith('daily', '<li data-card'), pageWith('daily', '<article class="row"'), 'changes/'].filter((p) => p !== undefined && has(p))) {
    const page = await open(at, 390, true);
    const state = () => page.evaluate(() => {
      const left = (box, q) => [...box.querySelectorAll(q)].filter((r) => !r.hidden).length, doc = document;
      const bad = [];
      doc.querySelectorAll('[data-rows]').forEach((b) => {
        const n = left(b, '[data-card]'), name = b.querySelector(b.tagName === 'DETAILS' ? 'summary' : 'h2').textContent;
        if (b.hidden !== (n === 0)) bad.push(`"${name}" ${b.hidden ? 'is hidden with' : 'stands without'} rows`);
        const said = name.match(/(\d+) of (\d+)/);
        if (said && (+said[1] !== n || +said[2] !== b.querySelectorAll('[data-card]').length)) bad.push(`"${name}" holds ${n} rows`);
      });
      const shown = new Set([...doc.querySelectorAll('[data-card]')].filter((r) => !r.hidden).map((r) => r.dataset.entryId));
      doc.querySelectorAll('.group').forEach((g) => { if (g.hidden === shown.has(g.dataset.entryId)) bad.push('a task without its finding'); });
      const tab = (k) => { const e = doc.querySelector(`[data-count=${k}]`); return e && +e.textContent; };
      if (tab('findings') !== null && tab('findings') !== left(doc.getElementById('findings'), '.row')) bad.push('the tab Findings has another number');
      if (doc.querySelector('[data-rows-empty]').hidden !== shown.size > 0) bad.push('the line for no match');
      return { bad, n: left(doc, '[data-card]'), at: location.search };
    });
    const first = await state();
    check(`/${at} before a filter`, first.bad);
    await page.click('.filter > summary');
    await page.click('.filter [data-fk="priority"]');
    const got = await state();
    check(`the filter of /${at}`, got.bad.concat(got.at ? [] : ['it is not in the address']));
    await page.reload({ waitUntil: 'load' });
    const again = await state();
    check(`the filter of /${at} after a reload`, again.n === got.n ? again.bad : [got, again]);
    await page.evaluate(() => document.querySelector('[data-filter-clear]').click());
    const last = await state();
    check(`/${at} after "Clear filters"`, last.n === first.n && !last.at ? [] : [first, last]);
    await done(page);
  }
  if (has('daily/')) {
    const page = await open('daily/', 390, true);
    const day = await page.evaluate(() => { const a = [...document.querySelectorAll('[data-day] a')].pop(); return { href: a.getAttribute('href'), words: a.textContent.replace(/^\w+ /, ''), all: document.querySelectorAll('[data-day]').length }; });
    const left = () => page.evaluate(() => ({ days: [...document.querySelectorAll('[data-day]')].filter((r) => r.checkVisibility()).map((r) => r.querySelector('a').getAttribute('href')), said: document.querySelector('[data-day-count]').textContent, none: !document.querySelector('[data-day-empty]').hidden }));
    for (const words of [day.words, day.href.match(/\d{4}-\d\d-\d\d/)[0]]) {
      await page.fill('[data-day-q]', words);
      const got = await left();
      check(`the archive does not find its day by "${words}"`, got.days.includes(day.href) && got.said.startsWith(`${got.days.length} of ${day.all} `) ? [] : [got]);
    }
    await page.fill('[data-day-q]', 'zzzz qqqq');
    check('the archive says nothing about no match', (await left()).none ? [] : ['no line']);
    await page.waitForTimeout(400);
    await page.reload({ waitUntil: 'load' });
    check('the words of the archive are lost on reload', (await left()).none ? [] : ['no words']);
    await page.fill('[data-day-q]', '');
    check('the archive does not come back whole', await page.evaluate(() => [...document.querySelectorAll('[data-day]')].filter((r) => !r.hidden).length) === day.all ? [] : ['days are gone']);
    await done(page);
  }
  // An unknown CVE leads to its row on the vulnerabilities page and to the public record.
  if (fs.existsSync(path.join(root, '404.html'))) {
    const page = await open('404.html', 390, true);
    await page.route('**/entities/CVE-2026-0000/', (r) => r.fulfill({ status: 404, contentType: 'text/html', body: fs.readFileSync(path.join(root, '404.html')) }));
    await page.goto(base + 'entities/CVE-2026-0000/', { waitUntil: 'load' });
    check('the page of an unknown CVE does not say where to look', await page.evaluate(() => {
      const p = document.querySelector('main .lead'), to = [...p.querySelectorAll('a')].map((a) => a.getAttribute('href'));
      return /No finding here names CVE-2026-0000/.test(p.textContent) && /\/vulnerabilities\/\?q=CVE-2026-0000$/.test(to[0]) && /cve\.org/.test(to[1]) ? [] : [p.textContent, to];
    }));
    await done(page);
  }

  // ── /vulnerabilities/: rows, and filters from the address ──
  if (has('vulnerabilities/')) {
    const at = 'vulnerabilities/';
    const ready = (page) => page.waitForFunction(() => !document.querySelector('[data-vn-rows][aria-busy]') && !/^Loading/.test(document.querySelector('[data-vn-count]').textContent));
    const ids = (page) => page.evaluate(() => [...document.querySelectorAll('[data-vn-rows] tbody tr[data-id]')].map((r) => r.dataset.id));
    const goto = async (query, width = 1440) => { const page = await open(at + query, width, width < 700); await ready(page); return page; };
    const data = (name) => JSON.parse(fs.readFileSync(path.join(root, 'data', 'vulns', name), 'utf8'));
    const index = data('index.json');
    const all = Object.values(Object.fromEntries(index.parts.flatMap((p) => data(p.file).rows).map((x) => [x.id, x])));

    // The first row stands on the first screen of a phone, and nothing is asked for before a filter is.
    for (const width of [360, 390]) {
      const page = await open(at, width, true);
      const got = await page.evaluate(() => {
        const row = document.querySelector('[data-vn-rows] tbody tr[data-id]'), rect = row && row.getBoundingClientRect();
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
    const html = await first.evaluate(() => Object.fromEntries([...document.querySelectorAll('[data-vn-rows] tbody tr[data-id]')].map((r) => [r.dataset.id, r.innerHTML.replace(/ (target|rel)="[^"]*"/g, '')])));
    await done(first);
    const script = await goto('?days=30');
    check(`the script writes another row than the build on /${at}`, await script.evaluate((was) => [...document.querySelectorAll('[data-vn-rows] tbody tr[data-id]')]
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
    check(`a search on /${at} does not say what it searched`, await miss.evaluate(() => { const t = document.querySelector('[data-vn-count]').textContent; return /^0 CVEs\. Searched: .+ days\.$/.test(t) ? [] : [t]; }));
    await done(miss);

    // Without the data the rows of the page stay, and the page says why.
    const off = await open(at, 1440);
    await off.route('**/data/vulns/**', (r) => r.abort());
    const before = await ids(off);
    await off.click('[data-vn-status=dropped]');
    await off.waitForFunction(() => /could not be loaded/.test(document.querySelector('[data-vn-count]').textContent));
    check(`/${at} loses its rows when the data does not load`, JSON.stringify(await ids(off)) === JSON.stringify(before) ? [] : [before.length]);
    await done(off);

    // A fragment opens the closed block it names.
    const rules = await open(`${at}#rules`, 1440);
    check('a link to the rules leaves them closed', await rules.evaluate(() => document.getElementById('rules').closest('details').open ? [] : ['closed']));
    await done(rules);
    check(`/${at} stores something in the browser`, /localStorage|sessionStorage|document\.cookie|indexedDB/.test(fs.readFileSync(path.join(root, 'assets/js/vulns.js'), 'utf8')) ? ['vulns.js'] : []);
  }

  // ── vulnerabilities, entities, sources: keyboard, and without a script ──
  // The filter of the vulnerabilities works by keyboard, and a CVE id, a product and a vendor find their row.
  if (has('vulnerabilities/')) {
    const at = 'vulnerabilities/', page = await open(at, 1440);
    const settled = () => page.waitForFunction(() => !document.querySelector('[data-vn-rows][aria-busy]') && !/^Loading/.test(document.querySelector('[data-vn-count]').textContent));
    const row = await page.evaluate(() => [...document.querySelectorAll('[data-vn-rows] tbody tr[data-id]')].map((r) => ({ id: r.dataset.id,
      name: r.cells[0].firstChild.nextSibling ? r.cells[0].firstChild.nextSibling.textContent.trim() : '' })).find((r) => r.name.includes(' ')));
    if (row) for (const q of [row.id, row.name, row.name.split(' ')[0]]) {
      await page.focus('[data-vn-form] [name=q]');
      await page.keyboard.press('ControlOrMeta+a');
      await page.keyboard.type(q);
      await page.keyboard.press('Enter');
      await settled();
      // A vendor can have more rows than one portion.
      while (!await page.$(`tr[data-id="${row.id}"]`) && await page.isVisible('[data-vn-more]')) await page.click('[data-vn-more]');
      check(`a search for "${q}" on /${at} does not find ${row.id}`, await page.$(`tr[data-id="${row.id}"]`) ? [] : [q]);
    }
    await page.fill('[data-vn-form] [name=q]', '');
    await page.focus('[data-vn-status=dropped]');
    await page.keyboard.press('Enter');
    await settled();
    check(`a status on /${at} does not work by keyboard`, await page.evaluate(() => {
      const on = [...document.querySelectorAll('[data-vn-status][aria-pressed=true]')].map((c) => c.dataset.vnStatus);
      const said = [...document.querySelectorAll('[data-vn-rows] tbody .said b')].map((b) => b.textContent);
      return on.join() === 'dropped' && said.every((t) => t === 'Dropped') ? [] : [on, said.slice(0, 3)];
    }));
    // Every row says its status in words.
    check(`a row of /${at} without a status in words`, await page.evaluate(() => [...document.querySelectorAll('[data-vn-rows] tbody tr')].filter((r) => !(r.querySelector('.said b') || {}).textContent).map((r) => r.dataset.id)));
    await done(page);
  }
  // Without a script the lists still hold their rows, and no control shows that does nothing.
  for (const at of ['vulnerabilities/', 'entities/', 'sources/'].filter(has)) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 800 }, javaScriptEnabled: false, serviceWorkers: 'block' });
    await ctx.route((u) => u.hostname !== '127.0.0.1', (r) => r.abort());
    const page = await ctx.newPage();
    await page.goto(base + at, { waitUntil: 'load' });
    check(`/${at} without a script shows a control that needs one`, await page.locator('main .js:visible').count() ? ['.js'] : []);
    check(`/${at} without a script has no rows`, await page.locator('main tbody tr:visible').count() ? [] : ['rows']);
    await ctx.close();
  }
  // The address of a name without a page opens the closed block with its line.
  if (has('entities/')) {
    const ids = await (async () => { const page = await open('entities/', 390, true); const got = await page.evaluate(() => [...document.querySelectorAll('main details [id*=":"]')].map((e) => e.id)); await done(page); return got; })();
    if (ids.length) {
      const page = await open(`entities/#${encodeURIComponent(ids[ids.length - 1])}`, 390, true);
      check('a name without a page is not in view at its address', await page.evaluate(() => {
        const e = document.getElementById(decodeURIComponent(location.hash.slice(1))), r = e && e.getBoundingClientRect();
        return e && e.offsetWidth && r.top < innerHeight && r.bottom > 0 ? [] : [location.hash];
      }));
      await done(page);
    }
  }
  // ── ATT&CK, graph, hunt, threat model, trends ──
  const texts = (page, q) => page.evaluate((sel) => [...document.querySelectorAll(sel)].filter((e) => e.offsetWidth).map((e) => e.textContent.trim()), q);
  const pressed = (page, q) => page.evaluate((sel) => document.querySelector(sel).getAttribute('aria-pressed'), q);
  if (has('graph/') && graphAt) for (const width of [390, 1440]) {
    const [first, second] = graphNames, page = await open('graph/', width, width < 700);
    check(`/graph/ opens on an empty frame at ${width}`, await page.isVisible('.stage') ? ['frame'] : []);
    // By keyboard alone: type, walk, Enter.
    await page.focus('#graph-q');
    await page.keyboard.type(first.label.slice(0, 40));
    await page.waitForSelector('[role=option]:not([aria-disabled])');
    await page.keyboard.press('ArrowDown');
    const marked = await page.evaluate(() => (document.querySelector('[role=option][aria-selected=true]') || {}).id);
    check(`the arrow keys mark no name on /graph/ at ${width}`, marked && await page.getAttribute('#graph-q', 'aria-activedescendant') === marked ? [] : [marked]);
    await page.keyboard.press('Enter');
    await page.waitForSelector('.stage');
    check(`a picked name is not in the address of /graph/ at ${width}`, /[?&]focus=/.test(page.url()) ? [] : [page.url()]);
    check(`the facts of /graph/ do not take the focus at ${width}`, await page.evaluate(() => document.activeElement.tagName === 'H2' ? [] : [document.activeElement.tagName]));
    check(`/graph/ has no list of connections at ${width}`, (await texts(page, '[data-graph-list] li')).length ? [] : ['list']);
    // A line of the list is a button: the graph is not needed to walk on.
    await page.click('[data-jump]');
    check(`a connection of /graph/ opens nothing at ${width}`, (await texts(page, '[data-graph-panel] h2')).length === 1 ? [] : ['facts']);
    check(`the line of a stated and of a same finding is not on at ${width}`, [await pressed(page, '[data-graph-edges=derived]'), await pressed(page, '[data-graph-edges=relation]')].filter((x) => x !== 'true'));
    await page.click('[data-graph-layer=technique]');
    check(`a chip of /graph/ is not in the address at ${width}`, /[?&]show=/.test(page.url()) && await pressed(page, '[data-graph-layer=technique]') === 'true' ? [] : [page.url()]);
    await page.click('[data-graph-reset]');
    check(`"Start over" leaves the frame on /graph/ at ${width}`, await page.isVisible('.stage') || /focus=/.test(page.url()) ? [page.url()] : []);
    await done(page);
    if (second) {
      const way = await open(`${graphAt}&to=${encodeURIComponent(second.id)}&hops=all`, width, width < 700);
      await way.waitForFunction(() => document.querySelector('[data-graph-status]').textContent);
      check(`a path in the address of /graph/ shows none at ${width}`, /^(From|Nothing)/.test((await texts(way, '[data-graph-status]'))[0]) ? [] : await texts(way, '[data-graph-status]'));
      await done(way);
    }
  }
  if (has('attack/')) for (const width of [390, 1440]) {
    const page = await open('attack/', width, width < 700);
    const cell = await page.evaluate(() => {
      const wide = [...document.querySelectorAll('.matrix')].filter((m) => m.scrollWidth > m.clientWidth + 1).length;
      const c = [...document.querySelectorAll('.tech')].find((x) => x.offsetWidth);
      return { wide, tid: c && c.dataset.tid, said: c && c.querySelector('[data-hits]').textContent, n: c && c.dataset.n, all: c && c.dataset.all };
    });
    check(`the matrix scrolls in itself at ${width}`, cell.wide ? [cell.wide] : []);
    if (cell.tid) {
      check(`a cell does not say its count at ${width}`, cell.said === cell.n ? [] : [cell]);
      await page.click('[data-span=all]');
      check(`"All" does not change the cells or the address at ${width}`, /span=all/.test(page.url())
        && await page.evaluate((t) => document.querySelector(`.tech[data-tid="${t}"] [data-hits]`).textContent, cell.tid) === cell.all ? [] : [page.url()]);
      await page.click(`.tech[data-tid="${cell.tid}"]`);
      check(`a cell opens no dialog at ${width}`, (await texts(page, 'dialog[open] .dlg-h h2'))[0].startsWith(cell.tid) ? [] : await texts(page, 'dialog[open] .dlg-h h2'));
      // One way to count: the dialog names as many findings as the cell.
      const counted = await page.evaluate(() => [...document.querySelectorAll('dialog[open] h3')].map((h) => h.textContent).filter((t) => /findings?$/.test(t)).pop() || '');
      check(`the dialog of a technique counts other findings than its cell at ${width}`, +(counted.match(/([\d,]+) findings?$/) || [])[1].replace(/,/g, '') === +cell.all ? [] : [counted, cell.all]);
      await page.keyboard.press('Escape');
      check(`the focus does not return to the cell at ${width}`, await page.evaluate((t) => document.activeElement.dataset.tid === t ? [] : [document.activeElement.tagName], cell.tid));
      await done(page);
      // The address of a technique opens its block.
      const one = await open(`attack/#${cell.tid}`, width, width < 700);
      await one.waitForTimeout(200);
      check(`the address of a technique opens nothing at ${width}`, await one.evaluate((t) => document.getElementById(t).open ? [] : [t], cell.tid));
      await done(one);
    } else await done(page);
    if (attackAt) {
      // The field counts the techniques of a name as the result does.
      const pick = await open('attack/', width, width < 700);
      await pick.waitForSelector('#atk-q', { state: 'visible' });
      await pick.fill('#atk-q', attackNames[0].title);
      await pick.waitForSelector('[role=option]:not([aria-disabled])');
      const offered = (await texts(pick, '[role=option]'))[0];
      await pick.click('[role=option]');
      const result = (await texts(pick, '[data-atk-status]'))[0];
      check(`the field of /attack/ counts other techniques than the result at ${width}`, (offered.match(/(\d+) main technique/) || [])[1] === String(parseInt(result, 10)) ? [] : [offered, result]);
      await done(pick);
      const both = await open(`${attackAt}&mode=all`, width, width < 700);
      await both.waitForSelector('.pick');
      const got = await both.evaluate(() => ({ picks: document.querySelectorAll('.pick').length, said: document.querySelector('[data-atk-status]').textContent,
        cells: new Set([...document.querySelectorAll('.tech')].filter((c) => c.offsetWidth).map((c) => c.dataset.tid)).size }));
      check(`a comparison of /attack/ says another number than it shows at ${width}`, got.picks === attackNames.length && parseInt(got.said, 10) === got.cells ? [] : [got]);
      await both.click('[data-atk-clear]');
      check(`"Clear" leaves a comparison at ${width}`, /sel=/.test(both.url()) || await both.$('.pick') ? [both.url()] : []);
      await done(both);
    }
  }
  if (has('hunt/')) for (const width of [390, 1440]) {
    const page = await open('hunt/', width, width < 700);
    if (await page.$('.hunt-item')) {
      await page.fill('[data-hunt-q]', 'no such word anywhere zq');
      await page.waitForFunction(() => /q=/.test(location.search));
      check(`an empty result of /hunt/ says nothing at ${width}`, await page.isVisible('[data-hunt-empty] button') && !(await texts(page, '.hunt-item')).length ? [] : ['empty']);
      check(`the search field of /hunt/ is not as wide as its column at ${width}`, await page.evaluate(() => {
        const f = document.querySelector('[data-hunt-q]'), box = f.closest('.field').parentElement;
        return Math.abs(f.getBoundingClientRect().width - box.getBoundingClientRect().width) > 1 ? [f.offsetWidth, box.offsetWidth] : [];
      }));
    }
    await done(page);
  }
  if (has('threat-model/')) {
    const page = await open('threat-model/', 1440);
    // The columns of all rankings stand under each other.
    const lefts = await page.evaluate(() => [...document.querySelectorAll('.ranking')].map((r) => [...r.querySelectorAll('tbody tr:first-child td')]
      .map((d) => Math.round(d.getBoundingClientRect().left)).join()).filter((x) => !/^0(,0)*$/.test(x)));
    check('the columns of the rankings start at other places', new Set(lefts).size > 1 ? lefts : []);
    await done(page);
    for (const width of [720, 1040]) {
      const narrow = await open('threat-model/', width);
      check(`a head of a ranking breaks inside a word at ${width}`, await narrow.evaluate(() => [...document.querySelectorAll('.ranking th')].filter((h) => {
        const r = document.createRange();
        r.selectNodeContents(h);
        return h.offsetWidth && !/\s/.test(h.textContent.trim()) && new Set([...r.getClientRects()].map((x) => Math.round(x.top))).size > 1;
      }).slice(0, 3).map((h) => h.textContent)));
      await done(narrow);
    }
    const phone = await open('threat-model/', 390, true);
    check('a finding under a name is a small target on the phone', await phone.evaluate(() => [...document.querySelectorAll('.ev')]
      .filter((a) => a.offsetWidth && a.offsetHeight < 44).slice(0, 3).map((a) => a.offsetHeight)));
    await done(phone);
  }
  if (has('trends/')) {
    const page = await open('trends/', 390, true);
    check('the numbers of the cards start at other places', await page.evaluate(() => {
      const at = [...document.querySelectorAll('.card')].map((c) => [...c.querySelectorAll('dd')].map((d) => Math.round(d.getBoundingClientRect().left)).join());
      return new Set(at).size > 1 ? at : [];
    }));
    await done(page);
  }

  // ── a filter from the address, a reload or "back" narrows the list, not only its chip ──
  {
    const page = await open('?w=168', 1440);
    const kinds = await page.evaluate(() => [...document.querySelectorAll('.chip[data-fk="kind"]')].map((c) => c.dataset.fv));
    const kindOf = Object.fromEntries((dataOf('timeline.json') || { entries: [] }).entries.map((e) => [e.id, e.kind]));
    const rows = async () => [...new Set((await page.evaluate(() => [...document.querySelectorAll('#brief-timeline [data-entry-id]')].filter((r) => r.checkVisibility()).map((r) => r.dataset.entryId)))
      .map((id) => kindOf[id]))].join();
    for (const kind of kinds.slice(0, 2)) {
      await page.goto(`${base}?w=168&k=${kind}`, { waitUntil: 'load' });
      await page.waitForTimeout(200);
      const seen = [await rows()];
      await page.reload({ waitUntil: 'load' });
      await page.waitForTimeout(200);
      seen.push(await rows());
      await page.goto(base + 'about/', { waitUntil: 'load' });
      await page.goBack({ waitUntil: 'load' });
      await page.waitForTimeout(200);
      seen.push(await rows());
      check(`/?k=${kind} shows other findings (opened, reloaded, back)`, seen.every((x) => x === kind) ? [] : [seen]);
    }
    await done(page);
  }

  // ── the way back to a brief writes its day like the page does ──
  {
    const day = pageWith('daily', '<article class="row"'), page = day && await open(day, 1440);
    if (page) {
      const said = await page.evaluate(() => document.querySelector('h1').textContent.trim());
      await page.click('.row .row-a');
      await page.waitForLoadState('load');
      await page.waitForTimeout(150);
      const back = await page.evaluate(() => (document.querySelector('[data-back-link]') || {}).textContent);
      const [d, m, y] = said.split(' ');
      check('the way back to a brief writes its day another way', back === `Back to the brief of ${d} ${m.slice(0, 3)} ${y}` ? [] : [back, said]);
      await done(page);
    }
  }

  // ── a brief keeps its finding filters the same way ──
  for (const at of ['', pageWith('daily', 'data-rows'), 'changes/'].filter((p) => p !== undefined && (p === '' || has(p)))) {
    const page = await open(at, 1440);
    const on = () => page.evaluate(() => [...document.querySelectorAll('.chip[data-fk][aria-pressed=true]')].map((c) => c.dataset.fk + ':' + c.dataset.fv).join());
    const picked = await page.evaluate(() => {
      const c = [...document.querySelectorAll('.chip[data-fk]')].slice(0, 2);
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

  return finish(browser);
}

async function finish(browser) {
  await browser.close();
  console.log(`browser check: ${passed} passed, ${failures} failed`);
  return failures ? 1 : 0;
}

main().then((code) => { server.close(); process.exit(code); },
  (e) => { console.error(e); process.exit(1); });

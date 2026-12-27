#!/usr/bin/env node
/* Tests of assets/js/track.js with the real tracker, without a browser.

   node site/test_track.js

   Runs assets/vendor/umami.js and then track.js on a stand-in for a page, with
   the tags site/build.py writes for a config, and looks at what they try to
   send. Nothing is sent: `fetch` is a list. site/test_build.py runs it.
   What needs a page is in site/browser_check.js. */
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const vm = require('vm');
const { execFileSync } = require('child_process');

const HOST = 'intel.example.org';
const read = (p) => fs.readFileSync(path.join(__dirname, 'assets', p), 'utf8');
const tracker = read('vendor/umami.js'), track = read('js/track.js');

/** The attributes of the tracker's tag for these lines under `analytics:`. */
function tagOf(lines) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ctipilot-track-')), file = path.join(dir, 'branding.yaml');
  fs.writeFileSync(file, `site:\n  url: "https://${HOST}/"\nanalytics:\n${lines}  umami:\n    script_file: "umami.js"\n`);
  try {
    const html = execFileSync('python3', ['-c', 'import build; print(build.umami_snippet(pfx="", cachebust="x"))'],
      { cwd: __dirname, encoding: 'utf8', env: { ...process.env, BRANDING_YAML: file } });
    return Object.fromEntries([...html.split('</script>')[0].matchAll(/([\w-]+)="([^"]*)"/g)].map((m) => [m[1], m[2]]));
  } finally { fs.rmSync(dir, { recursive: true }); }
}

/** A page with both scripts run. `sent` holds the body of every call. */
function open(attrs, { host = HOST, webdriver = false, at = '/entries/x/', noTracker = false, from = '' } = {}) {
  const heard = [], sent = [];
  const listen = (where) => (type, fn) => heard.push({ where, type, fn });
  const tag = { getAttribute: (n) => (n in attrs ? attrs[n] : null) };
  const url = `https://${host}${at}`;
  const w = {
    fetch: (to, o) => { sent.push({ to, ...JSON.parse(o.body) }); return Promise.resolve({ json: async () => ({}) }); },
    addEventListener: listen('window'),
    removeEventListener: (type, fn) => { const i = heard.findIndex((h) => h.where === 'window' && h.type === type && h.fn === fn); if (i >= 0) heard.splice(i, 1); },
    navigator: { webdriver, language: 'en' }, screen: { width: 1, height: 1 }, location: Object.assign(new URL(url), {}),
    history: { pushState() {}, replaceState() {} }, localStorage: { getItem: () => null }, setTimeout, clearTimeout, URL, console,
    document: { currentScript: tag, readyState: 'complete', title: 'T', referrer: from, baseURI: url,
      querySelector: (q) => (q === 'script[data-website-id]' ? tag : null), addEventListener: listen('document') },
  };
  w.window = w.top = w;
  vm.createContext(w);
  if (!noTracker) vm.runInContext(tracker, w);
  w.document.currentScript = null;
  vm.runInContext(track, w);
  const fire = (type, ev = {}) => ['window', 'document'].forEach((where) => heard.filter((h) => h.where === where && h.type === type)
    .forEach((h) => h.fn({ type, isTrusted: true, button: 0, target: null, ...ev })));
  return { w, sent, fire, names: () => sent.map((s) => (s.payload.name || 'view')) };
}

/** A link in a region, as `closest` and `getAttribute` show it. */
const link = (href, region) => {
  const mark = { getAttribute: () => region };
  const a = { getAttribute: () => href, closest: (q) => (q === 'a[href]' ? a : region ? mark : null) };
  return { target: a };
};

let bad = 0;
function same(what, got, want) {
  if (JSON.stringify(got) === JSON.stringify(want)) return;
  bad++;
  console.log(`  FAIL ${what}\n    got  ${JSON.stringify(got)}\n    want ${JSON.stringify(want)}`);
}
// The tracker sends after a turn of the event loop.
const settle = () => new Promise((r) => setTimeout(r, 5));

(async () => {
  const on = tagOf(''), eventsOff = tagOf('  events: "off"\n'), signalOff = tagOf('  human_signal: "off"\n');
  let p;
  const run = async (attrs, opts, steps) => { p = open(attrs, opts); steps(p); await settle(); return p.names(); };
  const use = (x) => { x.w.siteEvent('download', { file: 'stix' }); x.fire('click', link('https://vendor.example/a')); };

  same('nothing leaves before a person shows', await run(on, {}, (x) => x.w.siteEvent('download', { file: 'stix' })), []);
  for (const s of ['pointermove', 'pointerdown', 'touchstart', 'wheel', 'keydown', 'click']) {
    same(`one page view after ${s}, and no second`, await run(on, {}, (x) => { x.fire(s); x.fire(s); x.fire('keydown'); }), ['view']);
  }
  same('the view goes to the collector, for this host', [p.sent[0].to, p.sent[0].type, p.sent[0].payload.hostname],
    [`${on['data-host-url']}/api/send`, 'event', HOST]);
  same('a scroll by itself is no person', await run(on, {}, (x) => x.fire('scroll')), []);
  same('nor is an event a script made', await run(on, {}, (x) => x.fire('keydown', { isTrusted: false })), []);
  same('a query never leaves with the view', (await run(on, { at: '/?q=typed' }, (x) => x.fire('wheel')), p.sent[0].payload.url), `https://${HOST}/`);
  for (const from of [`https://${HOST}/vulnerabilities/?q=typed`, 'https://search.example/find?q=typed']) {
    await run(on, { at: '/vulnerabilities/?q=typed', from }, (x) => { x.fire('wheel'); use(x); });
    same(`no word of a query is in a call of a reader who comes from ${from}`, [p.sent.length, JSON.stringify(p.sent).includes('typed')], [3, false]);
  }
  for (const attrs of [on, signalOff]) {
    for (const host of ['localhost', '127.0.0.1', `www.${HOST}`, `${HOST}.evil.example`]) {
      same(`nothing on the host "${host}"`, await run(attrs, { host }, (x) => { x.fire('keydown'); use(x); }), []);
    }
    same('nothing under automation', await run(attrs, { webdriver: true }, (x) => { x.fire('keydown'); use(x); }), []);
  }
  same('without the tracker (hash refused, blocked) nothing breaks', await run(on, { noTracker: true }, (x) => { x.fire('keydown'); use(x); }), []);
  same('the signal off: the view at once', await run(signalOff, {}, () => {}), ['view']);
  same('the signal off: events too', await run(signalOff, {}, use), ['view', 'download', 'open-external']);
  same('events off: page views stay', await run(eventsOff, {}, (x) => { x.fire('keydown'); use(x); }), ['view']);

  // ── events ──
  const event = async (name, props) => { await run(on, {}, (x) => { x.fire('keydown'); x.w.siteEvent(name, props); }); return p.sent.slice(1).map((s) => [s.payload.name, s.payload.data]); };
  same('an event with its properties', await event('copy-ticket', { priority: 'high', kind: 'threat' }), [['copy-ticket', { priority: 'high', kind: 'threat' }]]);
  same('a value that is not in the list stays here', await event('filter', { filter: 'my typed words' }), [['filter', {}]]);
  same('so does a property that is not', await event('filter', { filter: 'text', text: 'typed' }), [['filter', { filter: 'text' }]]);
  same('so does the choice of a list', await event('filter', { filter: 'list', value: 'actor' }), [['filter', { filter: 'list' }]]);
  same('a number is read as its text', await event('window', { window: 24 }), [['window', { window: '24' }]]);
  same('no properties, no error', await event('copy-tasks'), [['copy-tasks', {}]]);
  for (const name of ['search', 'constructor', '', undefined]) same(`the name ${name} is refused`, await event(name, {}), []);
  same('an address of this site is no outside link', await event('open-external', { link: '/daily/', place: 'body' }), []);

  // ── clicks on links that leave the site ──
  const click = async (href, region, type = 'click', ev = {}) => {
    await run(on, {}, (x) => { if (type !== 'click') x.fire('pointerdown'); x.fire(type, { ...link(href, region), ...ev }); });
    return p.sent.filter((s) => s.payload.name).map((s) => s.payload.data);
  };
  same('the address and the place', await click('https://vendor.example/adv/1', 'sources'), [{ link: 'https://vendor.example/adv/1', place: 'sources' }]);
  same('the first click sends the view first', p.names(), ['view', 'open-external']);
  same('without a mark the place is body', await click('https://vendor.example/a', null), [{ link: 'https://vendor.example/a', place: 'body' }]);
  same('an unknown mark is body', await click('https://vendor.example/a', 'zebra'), [{ link: 'https://vendor.example/a', place: 'body' }]);
  same('no query, no fragment, no login', await click('https://u:p@vendor.example/a?token=1&q=words#frag', 'body'), [{ link: 'https://vendor.example/a', place: 'body' }]);
  for (const href of ['/daily/', '#top', `https://${HOST}/x`, `//${HOST}/x`, 'mailto:a@b.example', 'javascript:1', 'http://[']) {
    same(`${href} does not leave the site`, await click(href, 'body'), []);
  }
  same('the middle button opens a link too', (await click('https://vendor.example/a', 'menu', 'auxclick', { button: 1 })).length, 1);
  same('the right button does not', await click('https://vendor.example/a', 'menu', 'auxclick', { button: 2 }), []);
  same('nor does a click a script made', await click('https://vendor.example/a', 'menu', 'click', { isTrusted: false }), []);

  console.log(bad ? `${bad} failed` : 'track.js: all checks pass');
  process.exit(bad ? 1 : 0);
})();

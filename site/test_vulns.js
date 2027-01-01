#!/usr/bin/env node
/* Runs assets/js/vulns.js without a browser, on the files of a build.

   node site/test_vulns.js <folder with index.json and the parts> '<JSON list of {q, days, lose}>'

   The page is a stand-in: just enough of a document for the script to read the
   address, load the parts with `fetch` (here: the files of the folder) and
   build its rows. For each search it prints what a reader would get: the count,
   the ids of the rows, the block with the facts of a CVE as text and as markup,
   every link in it, and the files that were loaded. `days` is the time span of
   the address (7 without it, "all" for every day), `lose` a part of a file
   name that cannot be loaded. site/test_cve_pages.py runs it and compares.
   Without both arguments it prints how to call it and ends with code 2.
   What needs a real page (widths, taps, the policy) is in site/browser_check.js. */
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const [folder, asked] = process.argv.slice(2);
const USAGE = "usage: node site/test_vulns.js <folder with index.json and the parts> '<JSON list of {q, days, lose}>'";
let searches = null;
try { searches = JSON.parse(asked); } catch (e) { searches = null; }
if (!folder || !Array.isArray(searches) || !fs.existsSync(path.join(folder, 'index.json'))) {
  console.error(USAGE);
  process.exit(2);
}
const script = fs.readFileSync(path.join(__dirname, 'assets', 'js', 'vulns.js'), 'utf8');
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

/** An element. Only what vulns.js uses, and it fails loudly on anything that is no node. */
class El {
  constructor(tag) { this.tag = tag; this.kids = []; this.attrs = {}; this.className = ''; this.hidden = false; this.heard = {}; }
  appendChild(k) {
    if (k instanceof Piece) { k.kids.splice(0).forEach((c) => this.kids.push(c)); return k; }
    if (!(k instanceof El) && !(k instanceof Text)) throw new TypeError(`appendChild got ${JSON.stringify(k)} in <${this.tag}>`);
    this.kids.push(k);
    return k;
  }
  get childNodes() { return this.kids; }
  get children() { return this.kids.filter((k) => k instanceof El); }
  get firstChild() { return this.kids[0] || null; }
  get textContent() { return this.kids.map((k) => k.textContent).join(''); }
  set textContent(v) { this.kids = v === '' ? [] : [new Text(v)]; }
  set innerHTML(_v) { throw new Error('the script wrote markup'); }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return k in this.attrs ? this.attrs[k] : null; }
  removeAttribute(k) { delete this.attrs[k]; }
  addEventListener(type, fn) { (this.heard[type] = this.heard[type] || []).push(fn); }
  focus() {}
  all(test, out = []) { this.children.forEach((k) => { if (test(k)) out.push(k); k.all(test, out); }); return out; }
  querySelector(sel) { return this.all((k) => k.tag === sel)[0] || null; }
  querySelectorAll() { return []; }
  get html() {
    const a = [this.className && ` class="${esc(this.className)}"`, ...['href', 'target', 'rel', 'type'].map((k) => this[k] && ` ${k}="${esc(this[k])}"`),
      ...Object.entries(this.attrs).map(([k, v]) => ` ${k}="${esc(v)}"`)].filter(Boolean).join('');
    return `<${this.tag}${a}>${this.kids.map((k) => k.html).join('')}</${this.tag}>`;
  }
}
class Text { constructor(v) { this.textContent = String(v); } get html() { return esc(this.textContent); } }
class Piece extends El {}

async function search({ q, lose, days }) {
  const named = {}, fetched = [];
  const make = (key, attrs = {}) => { const n = new El('div'); Object.assign(n.attrs, attrs); named[key] = n; return n; };
  const box = make('[data-vn-rows]', { 'data-vn-base': 'data/vulns/', 'data-vn-size': '50', 'data-vn-all': '0' });
  box.appendChild(new El('tbody'));
  const form = make('[data-vn-form]');
  const field = (value) => Object.assign(new El('select'), { value, selectedIndex: 0 });
  form.elements = { q: field(''), days: field('7'), exploited: field(''), score: field(''), family: field('') };
  ['[data-vn-count]', '[data-vn-empty]', '[data-vn-note]', '[data-vn-more]', '[data-vn-facts]'].forEach((k) => make(k));
  let open = 0;
  const page = {
    document: {
      readyState: 'complete', querySelector: (sel) => named[sel] || null, createElement: (tag) => new El(tag), createTextNode: (v) => new Text(v),
      createDocumentFragment: () => new Piece('#piece'),
    },
    location: { search: '?q=' + encodeURIComponent(q) + (days ? '&days=' + encodeURIComponent(days) : ''), pathname: '/vulnerabilities/', hash: '' },
    history: { state: null, replaceState() {} },
    window: { addEventListener() {} },
    URLSearchParams, Promise, setTimeout, clearTimeout,
    fetch(url) {
      const name = url.replace(/^data\/vulns\//, ''), file = path.join(folder, name);
      fetched.push(name);
      open += 1;
      const answer = lose && name.includes(lose) || !fs.existsSync(file) ? { ok: false, status: 404 } : { ok: true, json: async () => JSON.parse(fs.readFileSync(file, 'utf8')) };
      return Promise.resolve(answer).finally(() => setTimeout(() => { open -= 1; }, 0));
    },
  };
  vm.runInNewContext(script, page);
  for (let quiet = 0; quiet < 3;) {  // until nothing is being loaded any more
    await new Promise((done) => setTimeout(done, 5));
    quiet = open ? 0 : quiet + 1;
  }
  const facts = named['[data-vn-facts]'], inside = facts.all(() => true);
  return {
    q, count: named['[data-vn-count]'].textContent, rows: box.all((k) => k.tag === 'tr').map((k) => k.attrs['data-id']),
    empty: named['[data-vn-empty]'].hidden ? '' : named['[data-vn-empty]'].textContent, fetched,
    facts: facts.hidden ? null : {
      text: facts.kids.map((k) => k.textContent).join('\n'), html: facts.kids.map((k) => k.html).join(''),
      tags: [...new Set(inside.map((k) => k.tag))].sort(), links: inside.filter((k) => k.tag === 'a').map((k) => [k.href, k.textContent, k.target, k.rel]),
      buttons: inside.filter((k) => k.tag === 'button').map((k) => k.textContent),
    },
  };
}

(async () => {
  const out = [];
  for (const one of searches) out.push(await search(one));
  console.log(JSON.stringify(out));
})().catch((e) => { console.error(e.stack || String(e)); process.exit(1); });

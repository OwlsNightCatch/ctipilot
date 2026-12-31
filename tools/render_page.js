// tools/render_page.js: a page's DOM after its own scripts ran, on stdout.
//
// Called by tools/fetch_source.py (_browser_render) for one case only: a page
// that answered the plain GET with a client-rendered shell and no text. It is
// never used on a page that refused the request or asked for a challenge.
//
//   node tools/render_page.js <https-url>
//
// Exit 0: JSON {status, url, html, text}. Exit 1: the reason on stderr.
// Every request the page makes must be https to a host with a public address.
'use strict';
const dns = require('dns').promises;
const net = require('net');
const BLOCKED_TYPES = new Set(['image', 'media', 'font']);
const SETTLE_MS = 1500, WAIT_MS = 20000, NAV_MS = 25000;

function privateAddress(ip) {
  const v4 = ip.startsWith('::ffff:') ? ip.slice(7) : ip;
  if (net.isIPv4(v4)) {
    const [a, b] = v4.split('.').map(Number);
    return a === 0 || a === 10 || a === 127 || a >= 224 || (a === 100 && b >= 64 && b <= 127) ||
      (a === 169 && b === 254) || (a === 172 && b >= 16 && b <= 31) || (a === 192 && b === 168) ||
      (a === 198 && (b === 18 || b === 19));
  }
  const low = ip.toLowerCase();
  return low === '::' || low === '::1' || /^f[cd]/.test(low) || /^fe[89a-f]/.test(low) || low.startsWith('ff');
}

const verdicts = new Map();
async function allowed(raw) {
  let u;
  try { u = new URL(raw); } catch { return false; }
  if (u.protocol === 'data:' || u.protocol === 'blob:') return true;
  if (u.protocol !== 'https:') return false;
  const host = u.hostname.replace(/^\[|\]$/g, '');
  if (!verdicts.has(host)) {
    verdicts.set(host, (async () => {
      if (net.isIP(host)) return !privateAddress(host);
      try {
        const found = await dns.lookup(host, { all: true });
        return found.length > 0 && found.every((r) => !privateAddress(r.address));
      } catch { return false; }
    })());
  }
  return verdicts.get(host);
}

async function main() {
  const url = process.argv[2] || '';
  if (!(await allowed(url)) || !url.startsWith('https://')) throw new Error('refused: not https or not a public address');
  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  try {
    const context = await browser.newContext({ serviceWorkers: 'block', acceptDownloads: false });
    const page = await context.newPage();
    await page.route('**/*', async (route) => {
      const req = route.request();
      if (BLOCKED_TYPES.has(req.resourceType()) || !(await allowed(req.url()))) return route.abort();
      return route.continue();
    });
    const res = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: NAV_MS });
    // done when the visible text stopped growing, never later than WAIT_MS
    let size = -1, since = Date.now();
    const end = Date.now() + WAIT_MS;
    while (Date.now() < end) {
      const now = await page.evaluate(() => (document.body ? document.body.innerText.length : 0)).catch(() => size);
      if (now !== size) { size = now; since = Date.now(); }
      if (size > 600 && Date.now() - since >= SETTLE_MS) break;
      await page.waitForTimeout(250);
    }
    const out = {
      status: res ? res.status() : 0, url: page.url(), html: await page.content(),
      text: await page.evaluate(() => (document.querySelector('main,article,[role=main]') || document.body).innerText),
    };
    process.stdout.write(JSON.stringify(out));
  } finally { await browser.close(); }
}

if (require.main === module) main().catch((e) => { process.stderr.write(String(e.message || e).split('\n')[0] + '\n'); process.exitCode = 1; });
module.exports = { privateAddress, allowed };

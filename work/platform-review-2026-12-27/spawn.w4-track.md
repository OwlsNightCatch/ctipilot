# Lane w4-track: the tracker counts humans on the production host, and one function sends events

Read `spawn.common.md`, then `spawn.w4-common.md`. Then `decisions.md` D11, D12 and D18, `brief.md` § 6 (the items "Reader actions", "The tracker's hygiene" and "Proof"), `docs/analytics.md`, `docs/customization.md` (the analytics part), `site/README.md` ("The analytics script"), the `analytics` section of `config/branding.yaml`, `site/branding_config.py`, and how `site/build.py` writes the tracker's tag and the pages' security policy (search `umami`, `analytics`, `_CSP`).

**Skills:** `engineering:system-design` before you code, `engineering:testing-strategy`, `engineering:code-review` on your own diff before you return.

**You are the only lane in `site/` now.** A redesign of every template follows you, so build this so that it does not depend on today's markup.

## Build

1. **The gate (D18).** A page view is sent only (a) on the production host, taken from `site_url` of the branding config, (b) never when the browser reports automation (`navigator.webdriver`), and (c) only after the first sign of a person: a scroll, a pointer move, a key press or a touch. Until then nothing leaves the browser, not a page view and not an event. One value under `analytics` in `config/branding.yaml` switches (c) off (shipped: on). (a) and (b) have no switch. Look at how the vendored tracker can be held back without changing its file (its hash is pinned: `site/assets/vendor/`, `HASHES`): its own attributes for automatic tracking, allowed hosts and a before-send hook, or a small loader of the site's own that inserts the tag. Choose the way that keeps the integrity hash and the security policy as they are, and say why. No inline script.
2. **One function for events (D12).** A small script of the site (in `site/assets/js/`, loaded like the others) offers one function that sends a named event with properties through the tracker, behind the same gate. It refuses a name that is not in the fixed list of seven event names of D12, and it never sends typed or copied text. One value under `analytics` switches all events off and leaves the page views. `provider: "none"` switches everything off and then no tracker tag and no event script reach a page.
3. **Clicks on links that leave the site (D12), built now because it needs no template:** one click handler on the document. It sends the link's address and the place on the page, read from a `data-region` mark on the nearest ancestor that has one, else `body`. The redesign sets the marks (`body`, `sources`, `quote`, `facts`, `record`, `menu`, `footer`). An address is sent without its query string and fragment when it carries one that looks like a token or a search (say what rule you chose), and never an address of this site.
4. **The other six events are wired by a later lane** when the templates stand. Give them a stable way to do it: document the function, the names, the properties of each event from D12's table, and one example call in the lane report.
5. **The build's check** holds the fixed list of event names and fails the build when a script sends another name. `site/test_build.py` tests: with `provider: "none"` no tag and no script. With events off, the function sends nothing. With the gate, nothing before a human signal, nothing on another host, nothing under automation. Write these as tests that run without a browser where you can (the script's logic in a form a Node or Python test can drive), and add browser checks to `site/browser_check.js` for what needs a page.
6. **Docs:** `docs/analytics.md` and `docs/customization.md` say what is counted, the two switches, and the general reason for the gate. The footer line of the pages says in one plain sentence what is counted and links to the page that explains it. Nothing from any analytics report, no number of visitors, no word about who reads the site.

## Proof

The commander runs it, because it needs a browser: write a script (or extend `shots.js` or `site/browser_check.js`) that opens a page with every outside request blocked and recorded, pretends the production host, and prints which requests the page tried to send: none before a human signal, one page view after it, the external-link event with its name and properties after a click, and none of them with events off or on `localhost`. Name the command in your return.

## Not yours

Templates, styles, the menu, the pages. `tools/`. The prompts (no banner and no CHANGELOG entry: give the commander two lines for entry 4.167).

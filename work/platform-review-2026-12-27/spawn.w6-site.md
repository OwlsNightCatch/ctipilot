# Lane w6-site: security review, part 4, the site

Read `work/platform-review-2026-12-27/spawn.common.md` first, then D27 and D29 in `decisions.md`, then `docs/security.md` (parts 1 to 3 of this review, already written) so that you add to it in its own voice.

You work in the main checkout `/Users/galdor/Local/ctipilot` on the branch that is checked out: the finished redesign. Nobody else edits the site while you work. Do not commit, do not push.

**The operator's words (D27).** "Ensure the page has no vulnerabilities and adheres to the highest security standards." And D29: "All vulnerabilities findings you identify, you are allowed to fix if you can. If they require GitHub access, then tell me what to do and I will do them."

**What the site is.** Static files built by `python3 site/build.py` into `site/_site`, served by GitHub Pages under a custom domain. No server code, no account, no form that sends anything. The text on the pages comes from entries that agents wrote from public web pages, from public CVE records and from the registry: all of it is untrusted text on its way into HTML, JSON, XML, CSV, STIX and MISP files.

## What to review

1. **Every place where text becomes HTML.** Each render function and component: is every value escaped at the place it is written, attributes included? Markdown to HTML: which tags and attributes survive, can a link carry `javascript:`, `data:` or `vbscript:`, can an entry's body close a tag or open a script? Prove with hostile fixtures run through the real functions (a title with `"><script>`, a URL with a quote, a product name with `</title>`, a CVE title from a record), not by reading alone.
2. **Every place where a script writes into the page.** `site/assets/js/*.js`: each `innerHTML`, `insertAdjacentHTML`, `outerHTML`, `document.write`, `eval`, `new Function`, `setTimeout` with a string, each use of `location`, `document.referrer`, `URLSearchParams`, `localStorage`. The search on the vulnerabilities page takes `?q=` from the address: follow that value to every sink. The not-found page reads the address: the same. A value from a data file is as untrusted as the address.
3. **The policy of the page.** The `Content-Security-Policy` is a `meta` tag (GitHub Pages sets no headers): read what it allows and what a `meta` policy cannot do (`frame-ancestors`, reporting). Is there any inline script or style, any `unsafe-inline`, `unsafe-eval`, a wildcard, a host that is not needed? Is the tag the first thing in `head`, before anything it should govern? Referrer policy, `base-uri`, `form-action`, `object-src`. Say plainly what stays impossible on GitHub Pages (clickjacking protection by header, HSTS preload is the host's) and whether a small frame-busting measure is worth its cost.
4. **Outside resources.** Every tag that loads from another host, with its integrity hash, `crossorigin` and what happens when the file changes. Every outside link: `rel="noopener"` where a new tab opens, `noreferrer` by the site's own rule. The tracker tag and `site/assets/js/track.js`: what it can send, that it sends nothing a reader typed and no address query (the `?q=` of a search must never leave the browser: prove it). Nothing from the analytics itself is read or written by you.
5. **The data files and feeds.** JSON, RSS or Atom, CSV, STIX, MISP, `llms.txt`, the sitemap: escaping per format (CDATA ends, CSV cells that start with `=`, `+`, `-`, `@`, JSON in a `script` tag with `</script>`), and whether any file gives away something that should not be public (a path of the operator's machine, an environment value, a key, a note meant for agents only, an e-mail address).
6. **The build itself.** Can text from an entry, a registry key or a CVE id choose a file path (`..`, an absolute path, a name that collides with another page or with `CNAME`)? Does the build read anything it then runs?
7. **Tests.** For each class above there must be a test that would fail if the protection broke. Name the gaps and close them: build tests with hostile fixtures in `site/test_build.py` or `site/test_components.py`, and checks in `site/browser_check.js` where only a browser can prove it (the commander runs that file, you cannot start a browser: keep it passing `node --check`).

## What to do with a finding

Fix it in the repository with a test (D29). A change to `.github/` goes into a patch file `work/platform-review-2026-12-27/w6-site-workflows.patch`. A step that needs GitHub or the registrar is written as an operator step with the exact place or command. Never weaken a protection to make a test pass. Never probe the live site or any outside host: everything is proved on the local build.

## Deliverables

- Fixes with tests.
- A section "The site" in `docs/security.md`: what protects a reader, what cannot be done on this kind of hosting, what a fork must keep. Plain sentences, no em dash, no semicolon, nothing about the operator's person, nothing from analytics.
- `work/platform-review-2026-12-27/lanes/w6-site.md`: each finding with `path:line`, how proved, the fix and its test, by class (blocks, fixed, operator's step, note), what you did not look at, confidence.

**Checks before you return.** `python3 site/build.py` without a warning, `python3 site/test_build.py`, `site/test_components.py`, `site/test_cve_pages.py`, `site/test_exports_guidance.py`, `node --check` on every script you touched.

**Skills.** `engineering:code-review`, `engineering:testing-strategy`, and `claude-security:claude-security` if your tools offer it. Say which you used.

**Return** at most 30 lines.

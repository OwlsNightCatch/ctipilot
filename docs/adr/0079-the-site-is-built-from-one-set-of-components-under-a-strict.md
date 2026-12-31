# 0079. The site is built from one set of components under a strict page policy

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (the redesign), platform review session of 2026-12-27 (the build)

## Context

Each kind of page wrote its own markup and had its own rules in a stylesheet of several thousand lines. The operator called the result "unpolished with a lot of bugs" and ordered the look and the experience "massively improved", with "everything can change". A sweep of every kind of page at 390 px and 1,440 px, dark and light, listed 277 defects. Most of them were the same few faults on many pages: a word broken inside itself, a table wider than the phone, text over a neighbouring column, a tap target under 44 px, a component that looked different from page to page. Part of the pages still needed inline styles, so they ran under a looser page policy than the rest.

## Decision

Every page is built from the components of `site/components.py` (row, facts line, table, label, chart, document, section) with the icons of `site/icons.py` and the one stylesheet `site/assets/css/site.css`. One scale for type, one for spacing, one content width. Colour carries meaning only: the priority, exploitation and the state of a fix. Every page has the same policy, which starts from `default-src 'none'` and allows no inline style, no inline handler and no frame. The build stops when a page breaks that. `site/browser_check.js` tests each class of defect on every kind of page: overlap, a word broken inside itself, sideways scroll from 320 px, tap size, contrast, and anything the policy refuses. `.claude/memory/design-system.md` holds the rules for whoever changes a page next.

## Consequences

A fault in a component is fixed once for every page. A new page costs little and cannot look different by accident. The site shrank from 20,267 files and 402.3 MiB to 15,073 files and 283.6 MiB (the build's own size line, same content store). A page can no longer do something of its own without a new component, and a script cannot set a style. Removed from the pages, one level down or gone: the side column of a finding, the heat map, ring and pager on Operations, registry notes on entity pages, fetch notes on source pages. A second sweep by an agent that built nothing found 51 more defects, all fixed before the ship.

## Alternatives rejected

- Repair the 277 defects page by page: the same fault stood in many page writers, so each repair would have been made many times and the next page would have brought it back.
- A front-end framework or a build step for scripts: the page stays static and readable without a script, and the customization contract takes every identity value from `config/branding.yaml`.
- Keep the looser policy for the pages that used inline styles: text from public sources ends on these pages, and one policy for all can be tested by the build.

## Reopen when

A page needs something no component can express and a new component would be used once only, or `site/browser_check.js` passes while a reader reports a broken page of a class it tests.

## Links

`site/components.py`, `site/icons.py`, `site/assets/css/site.css`, `site/browser_check.js`, `site/page_audit.js` · `.claude/memory/design-system.md` · [security.md](../security.md#the-site) · the report `docs/audits/2026-12-27-platform-review.md` · [0061](0061-the-site-serves-the-analytics-script-itself-with-a-hash.md), [0076](0076-the-tracker-waits-for-a-person-and-one-function-sends-the.md), [0080](0080-an-address-that-left-the-site-answers-not-found-and-no-page.md), [0081](0081-the-site-keeps-no-list-of-the-reader-s-own-and-the-page-only.md)

---
name: site-look-and-analytics
description: Open before changing how the site looks or reads, adding a page, or writing anything that draws on the site's visitor analytics
type: feedback
---

# How the site should look, and what stays private from its analytics

## Order

The operator, 2026-12-27:

- "Do not publish any details from the analytics report. They are only to be discussed with me."
- "The mobile view looks a little cluttered. Try to keep both views simple and elegant with all relevant information. Ensure all details are perfect. [...]"
- "[...] Try to keep it simple with all relevant information for triage. It must look structured and clean. The setup should be simple but very professional and clean and structured."
- "The UX and UI should be masisveley improved and everything can change, there are some sub pages that are not visible in the UI, [...]"

## How to apply

- No number, place, referrer or page count from the site's analytics goes into the repository, a report or the site. A task that follows from them is written without them.
- Keep the site simple, structured, clean and professional, with one text family and no page that no menu or link reaches. The design may change freely.
- Identity values still come from `config/branding.yaml`.

## Recorded elsewhere

- [0079](../../docs/adr/0079-the-site-is-built-from-one-set-of-components-under-a-strict.md): one set of components and one stylesheet, colour carries meaning only.
- [0076](../../docs/adr/0076-the-tracker-waits-for-a-person-and-one-function-sends-the.md) and [analytics.md](../../docs/analytics.md): what is counted, when, and how it is switched off.
- [0081](../../docs/adr/0081-the-site-keeps-no-list-of-the-reader-s-own-and-the-page-only.md): no watch list of the reader's own, "since your last visit" stays.

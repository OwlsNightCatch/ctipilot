---
name: site-landing-live-brief
description: Open before changing the layout of the landing page, adding a block above its findings, or bringing back a part the page once had
type: project
area: site
---

# Landing page

## Rules

- **Keep `/` as the live brief, with no page in front of it.** Why: operator order of 2026-08-29: the fewest clicks to the content, readable for AI agents, good on a phone. The older home page cost every reader a click and gave the most linked address the thinnest content.
- **Let the findings lead: no marketing block above them, and nothing between the head of the page and the findings.** Why: operator order (the part about the head of the page is of 2026-09-29): a reader skims and triages in seconds on a laptop or a phone.
- **Do not bring back what was removed:** the "Do now" section above the findings, the ACT NOW card, the window pulse panel, the run timeline, the critical alarm, the pivot band, the hero at the top. The tasks have their own tab.
- **Link to the brief with the page prefix alone** (`prefix or "./"`).

## Recorded elsewhere

- [site/README.md](../site/README.md): what the page shows, `/changes/`, the raw Markdown twins, `llms.txt`, the data files.
- [0006](../docs/adr/0006-the-brief-is-rendered.md): the brief is rendered, not written.
- [0080](../docs/adr/0080-an-address-that-left-the-site-answers-not-found-and-no-page.md): an address that left the site gets no redirect.

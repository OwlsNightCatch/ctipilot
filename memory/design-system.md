---
name: design-system
description: Open before changing a page, a component, a script or the stylesheet of the site
type: reference
area: site
---

# Design system

## Rules

- **Treat the site as a quiet document in one column, with a margin that names each part.** Keep colour, weight and boxes for what a responder must see first.
- **Never remove what a responder needs: move it one level down.**
- **Draw a width that comes from data as SVG geometry or a class.**
- **Give a list that a drawing shows as text too.**
- **Give a number its name, and count one thing one way:** `day_window` for a day (its brief and the archive), `run_words` for the time of a run, a sub-technique into its main technique.
- **Say what a rule or a drop means in the words of the site.** Words of an agent stand one level down and say whose they are.
- **Use no card around a row or a finding.**
- **Print no code of the data** (`patch-available`, `rce`) and no pipeline words outside the pages about runs.
- **Never lower contrast with `opacity`.** Use `--text-muted`.
- **Never give `html` or `body` `overflow-x: hidden`.** Why: the bar is sticky.
- **Build a page from the functions of `site/components.py`.** When one is missing, add it there with a docstring, a test and one class in `site/assets/css/site.css`.
- **When a rule breaks once, add a check** to `site/page_audit.js` or `site/test_components.py`.

## Facts

- `site/assets/js/brief.js` repeats part of the markup of `site/components.py` (the priority word, mark and section) and patches the rows the server wrote by their class names. A change of that markup is checked in both. The test in `site/test_build.py` compares only the visit divider and the priority section.
- A CVE id inside a row is wrapped in `<span class="nb">`. A test that looks for a whole sentence takes the span out first (`_whole` in `site/test_build.py`).

## Recorded elsewhere

- [0079](../docs/adr/0079-the-site-is-built-from-one-set-of-components-under-a-strict.md): one set of components, one stylesheet, a strict page policy, and why.
- [site/README.md](../site/README.md): how a page is put together and which checks to run.
- [site/components.py](../site/components.py): each component, what it is for and who escapes its text.
- [0080](../docs/adr/0080-an-address-that-left-the-site-answers-not-found-and-no-page.md) (no redirect) and [0081](../docs/adr/0081-the-site-keeps-no-list-of-the-reader-s-own-and-the-page-only.md) (no reader account or list).
- [docs/analytics.md](../docs/analytics.md): the events that are counted.

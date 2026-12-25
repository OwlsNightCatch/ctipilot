# Fix set D: the site

Read `work/platform-review-2026-12-25/common-impl.md` first. It carries the rules, working style and output contract that bind you. Your report file is `impl/D.md`.

**Goal.** Two reader-facing fixes now, from `lanes/L6.md` (read its F2 and F3 sections). A second wave will add a threat map page once another implementer's model exists. The commander will message you for it, so end your first report with what you learned about the build that the second wave needs.

**Your files.** `site/build.py`, the site's JavaScript and templates under `site/` (`brief.js` and the like), `site/test_build.py`, the `llms.txt` source. Not `site/taxonomy.yaml`, not `site/product_classes.yaml`, not `site/threat_map_model.py`.

**Fixes.**
1. Live page order (L6 F3). Rows inside one fire sort by stamp minute (`site/build.py:4163`), so on 12-25 the two critical entries were rows 13 and 14 of 14. Action items sort region before priority (`site/build.py:2669`, `brief.js:273`). Make priority the first key in both, with a separate key for Action items, keeping latest activity as the order between fires. Tests first.
2. JSON fields (L6 F2). `briefbook.json` carries the labelled lines (Exposure, Detection, Triage, Defender takeaway) only inside `html`. Add them as fields the way `alerts.json` does (`_alert_guidance(e)` near `site/build.py:5642`), keep them out of `timeline.json` (`:5500`), and describe the fields in `llms.txt`. Report the size of `briefbook.json` before and after.

**Verify.** `python3 site/test_build.py` and a full `python3 site/build.py` with zero warnings. Report the build time.

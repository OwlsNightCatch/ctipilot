# Owner S: the site (phase B)

Read `work/platform-review-2026-12-25/wave2/common.md`. Your exclusive files: `site/build.py`, `site/assets/**`, `site/test_build.py`, `site/README.md`, `site/taxonomy.yaml`. Report to `wave2/S.md`. The earlier site work of this review is in `impl/D.md`.

Apply the requests addressed to S in the "Requests" sections of `wave2/T.md`, `F.md`, `C2.md`, `A2.md` and `N.md`. The commander's rulings in `wave2/rulings.md` override any request. Read that file first.

The main piece is the `/threat-model/` page (the renamed `/threat-map/`, which stays as a redirect): the organization part, intelligence requirements, events as a dated list, scenarios, and the landscape. It must read well with no records at all, which is the state of the public example: say plainly what each empty part is for and how a record gets there. `publish: false` records and a private attack surface never reach the built site or any JSON under `data/`. Write a test that proves it. Look at the page in the pre-installed Chromium at desktop and phone width (screenshots under your scratch directory, deleted before you finish) with the fixture records of `wave2/T.md`, and fix what looks broken.

Also: an entry page shows the requirements it answers. The build works on an empty store (see `wave2/F.md`). The deployment settings of `wave2/F.md` are honoured. No site-identity literal enters `site/build.py`.

Run `python3 site/test_build.py` and one full `python3 site/build.py` (zero warnings). Return at most 20 lines.

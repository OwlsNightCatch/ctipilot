# Lane G: dissemination and action

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. Your report file is `work/architecture-challenge-2026-12-26/lanes/G.md`.

## Standard

STIX 2.1 and TAXII 2.1 (OASIS specifications), the MISP core format and the OpenCTI data model, MITRE ATT&CK and D3FEND, and the five properties of actionable information that ENISA names in "Actionable Information for Security Incident Response": relevant, timely, accurate, complete and ingestible. Read the source texts.

## Questions

1. For each consumer (a responder on a phone, a hunter, a detection engineer, a SOC agent, a machine that polls a feed): the first thing it needs, the number of steps to get it, and what stands in the way.
2. Does the STIX export validate, and would MISP or OpenCTI ingest it without loss? Would a TAXII collection serve the machine consumers better than the data files?
3. Are the detection and triage lines written so that a detection engineer can build from them without a second source? Sample 20 and try.
4. Does an action say who does what, on which systems, by when? How many actions on file would the team really start today?
5. How long does a new reader need to understand the first screen, on a phone and on a desktop? Judge from screenshots at both sizes.
6. What is pushed and what must be pulled? Does a critical finding reach the people who must act without a visit to the site?

## Where to look

- The site: `site/build.py` (long, read by grep), `site/stix_model.py`, `site/misp_model.py`, `site/reader_view.py`, `site/content_model.py`, `site/data_keys.json`, `site/README.md`, `site/browser_check.js`. Decision records 0006, 0008, 0014, 0040, 0042, 0043. The live site is https://ctipilot.ch/ (public, you may read it).
- Build locally: `python3 site/build.py` (find the output directory in the script, check `git status --short` afterwards and restore anything tracked that changed).
- Entries: the labelled closing lines `**Exposure:**`, `**Detection:**`, `**Triage:**`, `**Defender takeaway:**` and `actions[]` in the frontmatter.

## Method hints

- Question 2: validate the built STIX bundle with the OASIS `stix2-validator`. If it is not installed, install it into a virtual environment under `/tmp/ac-G/venv` only, never into the system or the repo. Count errors and warnings by class. For MISP and OpenCTI, read their import documentation and list each object or field of the export that they would drop or change. Name what a TAXII 2.1 server would need (it needs a live server, the site is static) against what the data files already give a poller.
- Question 3: sample 20 non-legacy entries since 2026-11-15 with a `**Detection:**` line, fixed seed. For each, try to write down the log source, the event and the condition a rule would need, from the entry alone. Count: buildable, buildable with a guess, not buildable. Name what was missing most often.
- Question 4: count all `actions[]` on non-legacy entries. For each of up to 40, mark who, what, which systems, by when. Count the ones a team could start today.
- Question 5: Chromium and Playwright are installed (`require('playwright')` works, do not install it again). Serve the local build on localhost, take a phone screenshot (emulate a current iPhone) and a desktop screenshot (1440x900), keep them under `/tmp/ac-G/`, read them, and describe what a new reader sees first, second and third. Say what the first screen answers and what it does not.
- Question 6: list every push channel that exists (feeds, notifications, webhooks, mail) with its `path:line`.

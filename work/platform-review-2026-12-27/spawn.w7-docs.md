# Lane w7-docs: the README and the documentation in two layers

Read `work/platform-review-2026-12-27/spawn.common.md` first, then `decisions.md` D20 (and D11, D21, D25, D28, D30, D31 for what the platform no longer has).

## The operator's words (D20)

> "Improve the README, documentation and the page explanation. Keep it simple and natural sounding, it should give a fast overview of what this is and how it works. Add that this is the demo setup and can be customized for any organisation. Later add deep dives technichal documentation on how everything works and runs together. The first part should be lightweight and let the people understand what is going on, the second part should be in depth technical if someone wants to understand what is going on where and how. The page should be simple and self explanatory on what it is and how it works."

The page's own explanation is built (the site wave). You build the README and the documents.

## What to build

**Layer one: `README.md`.** A person who has never seen the project reads it in two minutes and knows:
1. What this is, in two or three sentences, and who it is for.
2. That an AI writes everything and no human reviews it before it is published, and how it is checked instead.
3. How it works, as five to seven plain steps from "a routine starts" to "the page shows the finding". No tool names in this part.
4. That ctipilot.ch is the demo setup with a generic example profile, and that any organization can run its own copy with its own profile, sources and rules. One paragraph, with the link to the guide.
5. Where to read (the site, the feeds, the exports) and where to go next (the index of the documents).
6. License and how to report a security problem (`SECURITY.md`).

Today's README has 199 lines and 17 headings and mixes both layers. Everything technical in it moves to the document it belongs to (and is checked there), or goes if it is no longer true. Aim for about 80 lines. No badge wall, no table of every tool.

**The index: `docs/README.md`.** Two parts. "Start here" names the three or four documents of an overview (goals, how it works end to end, customization, operating). "Deep dives" lists every other document with one line on what question it answers, grouped by what a reader wants to do (understand the data model, run it, fit it to an organization, check its security, read why a rule exists). Every file under `docs/` that is not a dated report stands in it, and the folders `adr/`, `audits/`, `measurements/` and `deploy-examples/` with one line each.

**Layer two: the deep dives.** `docs/architecture.md` is the document that says how everything runs together. Make it complete and true for the platform as it stands on `origin/main` today: one fire from the clock to the published page (what starts it, each phase, each sub-agent, each tool, each file read and written, each gate), the audit, the vulnerability stream beside the fires, the publish chain (branch, merge workflow, site build, deploy), the site build and what it reads, state files and who merges them, an organization's own instance. A reader should be able to find for any file in the repository who writes it and who reads it. Where another document holds the detail (`pipeline.md` for the data model, `vulnerability-layer.md`, `vulnerability-rules.md`, `security.md`, `operating.md`, `private-deployment.md`, `customization.md`, `routines.md`, `analytics.md`), link it and do not repeat it.

Then read every document of the list above against the code and correct what is no longer true. Removed lately, so look for leftovers: the weekly routine, the watch list of the profile and the reader's own watch list, `JINA_API_KEY`, the re-verification queue, every redirect and old address of the site, `styles.css`, index pages for regions, sectors, documents and prompts, `data/cve-stream.json`, the heat map and pager on Operations. A document that describes something as planned which is built, or as open which is closed, is corrected.

## Rules

- **Check every statement against the code or a command's output.** A README that is pleasant and wrong is worse than the old one. Every command a document quotes must run: `python3 tools/test_prompt_commands.py -v` covers the prompts, so for the documents run each quoted command with `--help` or in a harmless form yourself and say how many you ran.
- Plain words, short sentences, no em dash and no semicolon in anything you write, no jargon in layer one. It must not sound like a machine wrote it for a machine. Write "you" where it helps.
- The second layer is for someone who wants to change the platform: exact, complete, with file names.
- Nothing from the site's analytics in any file (D11): no number of visitors, crawlers or clicks, and not how they were measured. `docs/analytics.md` describes the mechanism only.
- Nothing about the operator or a real organization. The shipped profile is a generic example.
- The entry rule of the vulnerability stream is the fast path, never called a safety net (D28).
- Do not edit `CLAUDE.md`, `prompts/`, `.claude/`, `.github/`, `config/`, `tools/` or `site/`. If a sentence of `CLAUDE.md` or a prompt is no longer true, list it for the commander. If the site renders `docs/README.md` in an odd way under `/about/docs/`, say so and change nothing in `site/`.
- Never rewrite an accepted decision record. `docs/adr/README.md` is made by `python3 tools/adr.py index`.
- Keep every link alive: check each relative link of every document you touch with a small script, and build the site (`python3 site/build.py`, no warning, its dead-link check reads the rendered documents).

## Skills

`engineering:documentation`, `design:ux-copy`. Say which you used.

## Checks before you return (keys blanked)

`python3 site/build.py` without a warning, `python3 site/test_build.py`, `python3 tools/test_prompt_commands.py -v`, `python3 tools/fork_sync.py check`, `python3 tools/adr.py check`, your link check, and a search of your diff for an em dash and a semicolon outside code.

## Return

`work/platform-review-2026-12-27/lanes/w7-docs.md` and at most 25 lines: line counts before and after per file, what moved where, what you corrected as untrue (the five most important), how many commands and links you checked, what the commander must edit in `CLAUDE.md`, what you did not check, confidence. Do not commit.

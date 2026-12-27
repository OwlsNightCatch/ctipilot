# Lane w4-system: the design system of the redesigned site, on one page

Read `spawn.common.md` first (rules, sandbox, return format). Then `brief.md` § 6 (the site wave, all of it: what the operator wants, the principles, the work list), `decisions.md` D10, D12, D13, D15, D16, D18, D20 and D21, `review/site.md`, `.claude/memory/design-system.md` (the starting point, may be rewritten), `.claude/memory/ui-writing-style.md` (binds), `docs/customization.md` (every identity value comes from `config/branding.yaml`) and `site/README.md`.

**You change nothing in the repository outside this folder.** Wave 3 is still being finished in `site/`. You write `design-system.md` and a static proof page `mock/` in this folder, and your lane report `lanes/w4-system.md`. Another lane (w4-inventory) lists every kind of page at the same time: read `inventory.md` when it appears, do not wait for it.

**Skills you must invoke and name in your return:** `frontend-design:frontend-design` (the direction), `design:design-system` (tokens and components), `design:accessibility-review` (contrast, focus, tap size), `design:ux-copy` (labels and the explaining lines). Repository rules win over a skill's template.

The operator's words: the experience and the look "massively improved", "everything can change". Simple, structured, clean and professional on phone and desktop, coherent from page to page, with everything a responder needs for triage and nothing else on the first screen. A redesign with a design system first, not a round of polish. The readers are incident responders, threat hunters and detection engineers.

## 1. `design-system.md`: one page of rules, before any template changes

1. **Direction** in five sentences: what the site should feel like and what it must not look like. Not a generic dashboard, not decoration. Say what makes it recognisable.
2. **Type.** One family for text and one fixed-width family used only for identifiers and code. System font stacks or fonts the site already ships: no request may leave the site's origin and the security policy of the pages is not loosened. One scale (name each step and where it is used). Line length and line height. No spaced capitals as a third kind of type unless you justify one use.
3. **Space and layout.** One spacing scale, one content width, one grid, the breakpoints. How a page is built on the phone (390 px) and on the desktop (1440 px). No table wider than the phone: say what a wide table becomes.
4. **Colour.** Tokens for dark and light with their contrast ratios (WCAG AA at least, checked by calculation). Colour carries meaning and nothing else: the priority, exploitation, the state of a fix. A label is never decoration. Identity colours come from `config/branding.yaml`: name which tokens derive from it and which are fixed.
5. **Components**, a short list, each with its anatomy, states and the rule when to use it: row (the feed row of principle 2 in the brief: title, one line of summary or change, one facts line of at most four facts in fixed order CVE, exploitation, fix, tasks, one date), card, table, facts line, label, chart (a baseline at zero, a label on the first and last week, the running week apart), the divider "since your last visit" (D13), the task box, the closed block for explanation, the button and the copy button, the filter panel, the header with one row of navigation and the phone menu that fits one screen, the footer.
6. **Navigation.** The proposal of the brief (Live, Daily, Changes, then Vulnerabilities, Entities, ATT&CK, Threat model, then one menu for the rest): accept or improve it, with the phone menu.
7. **The page's explanation** (D20): the pattern by which a page says its job in one line, where longer explanation lives (behind a link or a closed block, never above the content), and the texts themselves for: the line under the title of the live page, the "what is this" block of the home page (what this is, how it works, that it is a demo setup that can be fitted to any organization), and the about page's first screen. Plain, natural words. No em dash and no semicolon anywhere a reader sees it.
8. **Entry page layout**: the side column is taller than the text on 41 of 125 December pages, and widening the text column alone makes it 90. Say what the side column holds after the redesign and what moves into the facts strip or below the text, so that nothing is said twice.
9. **Search results** (D21): the pattern for titles and descriptions per page kind (length, what comes first), and the icon set the build must write as files.
10. **What stays fixed**: static pages, identity from config, no outside request, the content security policy, the size line of the build (395 MiB today: say what your system adds or saves per page, in bytes, because 11,500 pages carry it).

## 2. `mock/`: a proof that the system holds

Static HTML and one CSS file, no build step, no outside request, real content copied from three built pages of `site/_site/` (build it first if missing): the live page with six rows and the divider, one entry page with a tall side column today, the vulnerabilities table with twelve rows on the phone. Dark and light by `prefers-color-scheme`. This is the proof that the tokens and components work together at 390 px and 1440 px, not the implementation. The commander looks at it in a browser and photographs it.

## Return

At most 25 lines: the direction in two sentences, the decisions you made with their reasons, what you ask the commander to decide (at most five points, each with your recommendation), the bytes per page. Confidence. Skills used.

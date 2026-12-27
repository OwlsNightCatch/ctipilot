# Lane w4-system: the design system of the redesigned site

**Files:** `design-system.md`, `mock/live.html`, `mock/entry.html`, `mock/vulnerabilities.html`, `mock/components.html` (chart, colours, buttons, empty list, about page), `mock/site.css`. Nothing outside this folder was changed.

## Decisions and reasons

1. **The margin.** The name of every part stands in a left margin of 224 px, the matter beside it. One grid for every page, and it solves the entry page: without a side column nothing can be taller than the text.
2. **One box.** The task box is the only filled surface. No cards, badges or shadows.
3. **Three colours, three meanings.** Red act, amber look closely, green solved by an update, for priority, exploitation and fix. Links are text colour with an underline.
4. **Five sizes, two weights, two breakpoints.** Mono only for identifiers and code.
5. **Tables become rows of the list on the phone**, in the same shape as the feed.
6. **Bars, not lines, on one scale.** The running week is a number and never drawn. With it in the picture (32 against 14) all other bars were flat.
7. **Tasks before facts at both widths.** `site/browser_check.js:160` wants facts first on the desktop and must change.
8. **Last visit:** one divider. Critical findings stay above it.
9. **Menu with the `popover` attribute**, one list of links for both sizes, no script needed.
10. **The AI notice cannot be closed** and stands once a page, not twice on entries.

## Measured

Read in the app's own browser pane from the mock files, one engine only. The pane renders local files light, so the dark theme was switched on with `data-theme="dark"`.

| | Result |
|---|---|
| Sideways scroll | none. Live at 360, 390, 1,040, 1,440. Entry at 360, 390, 720, 1,440. Vulnerabilities at 360, 390, 720, 1,040, 1,440 |
| Text sizes | 14, 16, 18, 22, 28 px |
| Targets under 44 px on the entry and the vulnerabilities page at 390 px | none, apart from links in sentences, in the notice, in the record and citation numbers. Buttons are 40 px high from 720 px |
| Contrast | all text tokens at least 4.8 on both surfaces, calculated |
| Menu on the phone | ends at 514 of 844 px |
| Vulnerability rows on the phone | 97 to 165 px, most 119 (167 on average today) |
| First CVE on the phone | at 478 px (680 today) |
| First finding on the phone | at 357 px, **54 px lower than today** (303), because of the line under the title and the priority heading |
| Entry, worst side column | desktop 3,216 px (2,848 today), phone 3,330 px (2,683 today). Tasks at 311 px on the phone (327 today) |

Sticky names and focus were not tested by keyboard.

## Bytes

Head, bar and footer: 15,038 bytes on average today, about 7,500 after. 6,905 pages carry them, the other 4,645 HTML files are redirects. That is about 49 MiB of 395. The new figure is an estimate: the mock's bar has 1,606 bytes with short links, and I added real paths and script hooks.

## What the mock is not

- The time of the last visit is made up. The six rows are real, picked from the live page and from 26 December, so the counts beside "Findings" and "Tasks" are not those of a real window.
- Search, copy, tabs, filters and "Display" do nothing.
- It has no Content-Security-Policy line: with one, the browser pane did not load the CSS from a file. It uses no inline style, no script and no outside file.
- Folding on the phone uses `::details-content`. The real page keeps `open` and `app.js`.

## Found on the way

1. **Wrong product on `/vulnerabilities/`.** CVE-2026-0740 (Ninja Forms), CVE-2026-13001 (Podlove) and CVE-2026-116625 (LocateAndFilter) all show "Drag and Drop Multiple File Upload for Contact Form 7". It looks as if the row takes the first product of the entry. I did not look for the line. The mock names the right ones.
2. **Invalid HTML in 741 entry pages:** a repeated citation has two `class` and two `title` attributes (`class="cite" class="cite-rep"`), so the second is lost.
3. **Every page allows `api.github.com`** in its policy, for the count of stars in the bar.
4. The about page starts with two lists of file names.

## Skills

`frontend-design:frontend-design`, `design:design-system`, `design:accessibility-review`, `design:ux-copy`. Also `anthropic-skills:built-in-browser` to look at the mock.

`inventory.md` did not exist when this was finished, so its pages are not checked against § 5.2.

# The design system of the site

Written 2026-12-27 by lane w4-system. Proof: `mock/live.html`, `mock/entry.html`, `mock/vulnerabilities.html`, `mock/components.html`, all on `mock/site.css`. Where this page and the mock differ, this page wins. When the site is built, the lasting part of this page replaces `.claude/memory/design-system.md`.

## 1. Direction

The site reads like a duty log that a careful colleague keeps: a name in the left margin, the matter beside it, a thin line, the next one. It is calm, because most of the page is plain text on one background, and a responder finds the few things that matter by their place and their words. It is recognisable by two things: **the margin**, which holds the name of every part at the same place on every page, and **the one box**, because the only filled surface on a page is the work to do now. It does not look like a dashboard: no tiles, no badges, no shadows, no spaced capitals, no icon beside a heading. When something can be said by position or by a word, it gets no colour, no frame and no second type.

## 2. Type

One family for text, `--sans`, the system stack that ships today. One fixed-width family, `--mono`, for **identifiers and code only**: CVE ids, technique ids, run ids, commands, paths and file names inside text. Dates, numbers, labels, versions, navigation and the footer are text. The key `theme.fonts.serif` stays accepted and unused.

| Step | Size | Used for |
|---|---|---|
| `--t-small` | 14 px | facts line, field and column names, dates, notes in the margin, footer, all mono |
| `--t-text` | 16 px | running text, table cells of the first column, navigation, fields |
| `--t-lead` | 18 px | title of a row, name of a section, the line under a page title |
| `--t-title` | 22 px | title of a finding on the phone, the numbers of a trend card |
| `--t-page` | 28 px | title of a page, title of a finding from 720 px |

- Two weights: 400 and 600. 600 is for titles, section names, the lead words of a change, and the label.
- Line height 1.55 in text, 1.3 in titles. Running text is at most 40 rem wide (about 80 characters), titles and rows 44 rem.
- Sentence case everywhere. **No spaced capitals, no use justified.**
- A word never breaks inside itself. Only `code` may break anywhere. An identifier never breaks, and a path of up to 24 characters in a title is kept whole with `.nb`.
- Numbers in columns use `tabular-nums`. The words inside a chart scale with the drawing and stay at 13 px or more on the phone.
- A date is written one way, "26 Dec 2026", with a time "26 Dec 04:30". The year is left out on Live, Daily and Changes. Times are UTC, said once at the top of the page. `<time datetime>` carries the exact form.

## 3. Space and layout

- **Spacing:** 4, 8, 12, 16, 24, 32, 48. Nothing in between.
- **One width:** 1,120 px for the bar, every page and the footer. Entry, threat model, trends and lists share it.
- **One grid** from 1,040 px: margin 224 px, gap 32 px, content 864 px. A section is `.sec` with `.name` and `.body`. Below 1,040 px the name stands above its content. That is the whole grid.
- **What stands in the margin:** the page title on list pages, the name of a section, the priority of a group with its count, the kind and date of a finding, the filters of a list page. Never a fact that stands nowhere else on the phone. The name of a long group stays in view while the reader scrolls it.
- **Breakpoints:** 720 px (tables become tables, cards stand in pairs) and 1,040 px (the margin opens, the menu stands in the bar). No third one. Today the CSS has more than fifteen.
- **Phone, 390 px:** edge 16 px, one column, every target at least 44 px. A link inside a sentence, the citation numbers and the links in the record are the exception that WCAG makes. Buttons are 40 px high from 720 px.
- **No table is wider than the phone.** Under 720 px a row of a table becomes a row of the list: first cell as title with its one line, the other cells as one facts line. A cell whose value does not explain itself carries its column name (`data-l="Fixed in"`). An empty cell disappears. A table that cannot be read that way (a matrix, a week by week grid) shows its three newest columns on the phone and links to the data file.
- Tables that turn into rows carry `role="table"`, `row` and `cell`, because Safari drops the meaning of a table when its display changes. The mock does not have the roles.
- No `content-visibility` with a guessed row height. It made the scroll bar jump (B4).

## 4. Colour

Three colours, three meanings, the same everywhere:

| Colour | Token | Priority | Exploitation | Fix |
|---|---|---|---|---|
| Red, act | `--crit` | Critical, as the one filled label | Exploited | No fix |
| Amber, look closely | `--warn` | High | (none) | Fix for some |
| Green, solved by an update | `--ok` | (none) | (none) | Fix available |

Notable and Routine have no colour. A single source, a rating, a kind, a region, a tag, a chart and a task have no colour. **Links are text colour with an underline**, so blue leaves the page and colour is free for meaning. The accent of the brand stands in the mark and the word mark and nowhere else. No colour ever stands alone: the word is always there.

Contrast, calculated with the WCAG formula. Text needs 4.5, the frame of a field needs 3.

| Token | Dark | on `bg` | on `bg-elev` | Light | on `bg` | on `bg-elev` | Source |
|---|---|---|---|---|---|---|---|
| `--bg` | `#13171d` | | | `#ffffff` | | | config |
| `--bg-elev` | `#1c222b` | | | `#f1f4f7` | | | config |
| `--text` | `#e6eaf0` | 14.9 | 13.3 | `#171b21` | 17.3 | 15.7 | config |
| `--text-muted` | `#9aa5b3` | 7.2 | 6.4 | `#56606d` | 6.4 | 5.8 | config |
| `--crit` | `#ff7b72` | 7.1 | 6.3 | `#b42318` | 6.6 | 6.0 | config |
| `--warn` | `#e5b454` | 9.4 | 8.4 | `#855600` | 6.3 | 5.7 | config |
| `--ok` | `#69c08a` | 8.1 | 7.2 | `#1b6e42` | 6.3 | 5.7 | config |
| `--accent` | `#e85d75` | 5.4 | 4.8 | `#b62b46` | 6.1 | 5.6 | config |
| `--link` | `--text` | 14.9 | 13.3 | `--text` | 17.3 | 15.7 | config |
| `--border` | `#313a46` | 1.6 | 1.4 | `#d3d9e0` | 1.4 | 1.3 | config, lines only |

- The label is `--bg` on `--crit`: 7.1 dark, 6.6 light. The frame of an input or a select is `--text-muted`. The frame of a button is `--border`, because its words name it.
- **Token names stay those of `config/branding.yaml`**, so a fork's values keep working. `bg_elev_2`, `border_soft`, `text_soft`, `accent_soft`, `accent_fg`, `info`, `kbd_bg`, `topbar_bg`, `shadow` and `radius_lg` stay accepted, do nothing, and `docs/customization.md` says so. The comments with the default values in `branding.yaml` change with the CSS.
- **Fixed, not in the config:** the type scale, the spacing, the widths and the breakpoints. A fork that needs them uses `custom.css`.
- No `opacity` to make text quieter. The build test calculates this table from the CSS and fails under 4.5.
- Chart palettes in the config stay for Operations only. Where one colour with a name beside it does the job, use that.

## 5. Components

Every page is built from these. A new one needs a line here first.

| Component | Anatomy | States and rules |
|---|---|---|
| **Section** `.sec` | name, body, line above | Every part of every page. The name is an `h2` (the page title an `h1`). |
| **Row** `.row` | title (18 px, 600), one line of summary **or** the change, one facts line | For every list of findings. The whole row opens the finding. The change starts with its kind in 600: "**Now exploited.** …". On hover the title is underlined. |
| **Facts line** `.facts` | at most four facts, fixed order: CVE, exploitation, fix, tasks. Then the origin | Gaps of 16 px and **no dots**, so a wrapped line cannot start with one (B8). Without a CVE the first place holds the kind ("Incident"), with several "4 CVEs". A fact that is unknown is left out. Origin: "One source, 27 Dec 04:31", at the right edge on the desktop, last on the phone. "One source" is the only caution on a row and only when true (76 of 125 December entries), so the date alone means more than one source. "Watched" comes before it when the reader watches the finding. |
| **Date** | one per row | The moment that brought the row into the list: published or changed. |
| **Label** `.label` | filled, `--crit` | One use: Critical. Everything else is a word. |
| **Divider** `.visit` | line in text colour, 2 px. Margin: "Your last visit". Body: "26 Dec 06:12. You have seen everything below this line." | See § 5.1. |
| **Task box** `.tasks` | filled surface, one item per task, a thin line between them | The only box. On an entry after the title, on the Tasks tab one box per finding. No tasks, no box and no sentence about it. |
| **Table** | column names 14 px muted, first column title and one line, thin lines | For comparing values across rows. Rows of equal height: the fix is the first version and "more versions", or "No fix", or "Fix for some". The full text stands on the CVE's page. The reason of a drop stands there too, and the row says "Dropped 24 Dec". |
| **Pairs** `.pairs` | name and value in two columns | The record of a finding, a source or a run. |
| **Name list** `.names` | id or link, name, one muted word | Techniques, sources, related findings, actors. |
| **Card** `.card` | line above, title, numbers with their names, chart | Only for charts side by side. No fill, no frame, no shadow. |
| **Chart** | bars on a line at zero, the first and the last week named below, the last bar in text colour | Weekly counts are bars, not lines: they are counts, and the jagged look goes. All charts of a page share one scale, so two cards can be compared. **The running week is never drawn.** It stands as a number: "This week so far 32". The `aria-label` names every value. |
| **Closed block** `details` | one arrow at the left, a noun and a count: "11 sources, 1 primary" | One look for all folds (today there are three). For explanation, sources, quotes. Never for a task, exploitation or a fix. |
| **Button** `.btn` | frame, 14 px, 44 px high on the phone | One kind, no main button. The words say what happens. After copying the same button says "Copied" for two seconds and a `role="status"` says it too. When copying fails: "Copying failed. Select the text and copy it." with the text shown. |
| **Chip** `.chip` | as the button | A filter that is on or off, filled with text colour when on (`aria-pressed`). |
| **Filter panel** `.filter` | groups with a name, chips or selects | Closed on Live and Daily. On list pages with a table it stands open in the margin from 1,040 px and closed on the phone, with the search field always in view. The button says how many are on: "Filter 2". Order and Summaries or Headlines stay in the panel. |
| **Tabs** | words with a count, line under the active one | Only Findings and Tasks. |
| **Header** `.bar` | mark, three briefs, five references, More, search | § 6. |
| **Notice** `.notice` | one line under the bar on every page | "AI-generated, no human review. Check critical claims against the source. How it works". On the phone without the second sentence. It cannot be closed, so it says it once on every page and the second notice at the foot of an entry goes. |
| **Footer** `.foot` | four links, one line of text | About, Feeds and data, Give feedback, GitHub. |
| **Empty list** | what is empty, what to do | "No finding in the last 24 hours. The last one is from 26 Dec." and the button "Show 7 days". |

Focus is a 2 px line in text colour, 2 px outside the element, on everything. The arrow of a closed block turns, nothing else moves, and not even that with reduced motion.

### 5.1 Your last visit

- **Order of the list:** critical findings, then what is new by priority, then the divider, then what the reader has seen by priority. A critical finding stays on top until it leaves the window, seen or not.
- The line shows only when there is something above and something below it. When nothing is new, the page says at the top "Nothing new since your last visit, 26 Dec 06:12." On a first visit there is nothing.
- The time must be the reader's visit. Today it is the time of the newest finding shown. Keep both: the newest finding decides what is new, the clock of the visit is what the line prints.
- The window control has the same words: "Since your last visit". It stands last, not first, and is there only when a visit is remembered.
- One sentence under "How it works": "Your browser remembers when you were last here, so that the brief can draw this line. Nothing is sent."

### 5.2 The pages the operator named, built from these

| Page | Built as |
|---|---|
| Threat model | Sections in the grid: Coming up, What is moving, Exposures, Techniques, Actors and tools, Access, Product classes, Organization. Each ranking is one table with ten rows and "Show all 135", and the four short lists that repeat them go. An evidence link is the title of the finding, not a bare date, two of them and "12 more". The gaps of the organization and "How it is made" are closed blocks. |
| Trends | Cards with charts, then Names and Techniques as tables. The table "Week by week" goes, because the bars and the data file say the same. One period for names and techniques, 30 days. |
| Operations | Facts (last run, next expected, open problems), then the run log as a table that stacks, then cost and duration as charts. The run id is mono in one piece. |
| Entity and CVE page | Title, Facts, Findings as rows, Techniques, Related, Record. A CVE adds "What was decided" as one line with its history in a closed block. The title of a finding stands once. |
| Hunt | Groups by priority with the name in the margin, one row per finding, the detection lines below it. |
| Day, Changes | The row of the live page. The margin holds the priority or the day. |

## 6. Navigation

**Live, Daily, Changes** | **Vulnerabilities, Hunt, Entities, ATT&CK, Threat model** | **More:** Trends, Graph, Sources, Operations, Feeds and data, Display, About, GitHub | search.

- Against the proposal of the brief one link moves up: **Hunt**. It is the page of two of the three groups of readers, and the row holds it at 1,040 px.
- One list of links in the HTML for both sizes. On the phone the bar shows the mark, the three briefs, search and menu. The menu shows five lines of 48 px and eight in two columns. It ends at 514 of 844 px, so it also fits a phone of 568 px.
- Menu and More use the `popover` attribute: they open, close with Escape and with a click beside them, and work without a script. A browser without it shows the links in the page.
- No hints beside the links ("curated", "2.1"). "Vulnerabilities" explains itself.
- The page the reader is on is underlined in the bar. A page under More marks More. A finding marks nothing.
- "Display" opens the same panel with theme, letter shape and line spacing.
- STIX and MISP are reached from Feeds and data. The count of GitHub stars goes, and with it the only call to `api.github.com`: that host leaves the security policy of every page.

## 7. How a page explains itself

One line under or beside the title says the job of the page. Anything longer is a closed block below the content, reached by one link in the head. A page never starts with a paragraph. No sentence names a file, a rule number or a config key.

| Page | Line |
|---|---|
| Live | What matters now, most urgent first. |
| Daily | What was new on this day. |
| Changes | What we updated or corrected, newest first. |
| Vulnerabilities | Every CVE we looked at, and what we decided. |
| Hunt | What to look for, from the findings of the last 30 days. |
| Entities | Actors, malware, products and incidents, with every finding about them. |
| ATT&CK | The techniques our findings show, and how often. |
| Threat model | What threatens the organization, and how sure we are. |
| Trends | Findings per week, by theme. |
| Graph | Pick a name and see what it is connected to. |
| Sources | Where the findings come from. |
| Operations | How the last runs went. |
| Feeds and data | Follow the findings in your own tools. |

**Second line of the live page:** the time window as a control ("Last 24 hours") and "Last run 27 Dec 05:33 UTC".

**Home page, block "What this is"**, after the list, open:

> **What this is.** CTIPilot reads public security sources at regular times and writes down what defenders need to know. It is made for people who respond to incidents, hunt for threats and build detections.
>
> **How it works.** An AI agent collects reports and writes one page for each finding. A second agent then checks every claim against its source. When something changes, the page is updated and the change gets a date. No human reviews the findings, so check the linked source before you act on a critical one.
>
> **This is a demo setup.** It is set up for public bodies in Switzerland as an example. Region, sector, products and look are settings, so any organization can run its own copy.

**About page, first screen:** the line "What defenders need to know, checked against its source and kept up to date.", then the same three paragraphs, then three links: "How it works in detail", "Set up your own copy", "Give feedback". The README and the documents follow below, not above. Today that page opens with two lists of file names.

**Where the words come from:** the name is `site.name`. The third paragraph is one new key, `site.demo_note`, and holds the text above in this repository's `config/branding.yaml`. Empty or missing means no paragraph, so an organization's own copy never calls itself a demo. The name of the constituency stands in that value and in no template. `live_title`, `ai_bar_html` and `ai_bar_link_label` keep working. The closing pitch (`hero_title`, `hero_subtitle`) is replaced by the block and shows only when a fork fills the keys.

## 8. Entry page

**There is no side column any more.** That is the answer to 41 of 125 pages: nothing can be taller than the text when nothing stands beside it. The margin names the parts. Order, the same on phone and desktop:

1. Margin: priority, kind, date. "Changed 27 Dec" instead of the date when it was changed. Content: the title, one only.
2. **Do now** (when there are tasks).
3. **Facts**, six at most, in this order: product, exploited, fix, attacker needs, CVE with score, rating. One size and one weight, colour on exploited and fix only. A product of more than 24 characters takes the full width on the phone. For an incident: who, exploited, since when, data affected, attacker needs, rating, as far as known.
4. **Changed 27 Dec**, the newest change with its text, when there is one.
5. **What happened**, **Affected**, **CVEs** (a table, only when there is more than one), **Detect**, **Triage**, **Decide**.
6. **Hand over:** Copy for ticket, Copy link, Report a problem.
7. **Sources:** the sources and the quotes, as closed blocks.
8. **Reference**, open on the desktop, one closed block on the phone ("Techniques, rating, record"): Techniques, Rating, Related, History, Record.

| Today in the side column | Now |
|---|---|
| CVE cards | One CVE: in Facts. Several: the table, one line each. Type and login stand in its margin when they are the same for all, else in the line of the CVE. |
| Affected products, Entities | One list "Products" and one "Names" in Record. A product is never named twice. |
| Assessment | Code and "one source" in Facts, the words and the note under Rating. No badge, no colour. |
| ATT&CK techniques | Techniques, one line each: id, name, tactic. |
| Builds on | Related, with the title of the finding, not its file name. |
| Regions, sectors, tags | "Applies to" and "Topics" in Record. |
| Record, downloads | Record. The long stored title stands here too, as "Full title". |

**Measured on the page with the worst side column** (`one-operator-mass-exploits…`): desktop 3,216 px (2,848 today, with 740 px of empty space beside the column), "What happened" at 590 px. Phone 3,330 px (2,683 today), tasks at 311 px (327 today), facts at 526, "What happened" at 807 (771 today). On the phone the CVE table and "Affected" are now in the open. Text and tables on the page have four sizes and one weight besides regular.

`site/browser_check.js:160` wants the facts first on the desktop. With this order that check changes to tasks first at both widths.

## 9. Search results

| Page | Title | Description, at most 155 characters, cut at the end of a sentence |
|---|---|---|
| Home | `CTIPilot: Swiss public-sector cyber threat intelligence` (name, tagline) | "What defenders of Swiss public bodies need to know now: exploited flaws, incidents and fixes, each checked against its source." |
| Entry with one CVE | CVE id, product, then the headline when it does not name them. The first 60 characters must make sense alone. | State first, then the summary: "Exploited. No fix yet. …" |
| Other entry | the headline | as above |
| Entity | `Akira: findings, techniques and links · CTIPilot` | Kind, one line about it, number of findings |
| CVE page | `CVE-2026-94182 PaperCut NG/MF: exploitation and fix · CTIPilot` | Exploited or not, fix, score, what was decided |
| Day | `Threat brief of 26 December 2026 · CTIPilot` | Number of findings and the top one |
| List page | what it lists: `ATT&CK techniques in current findings · CTIPilot` | the page's own line and one more fact |

- The name of the site is left out when the title is longer than 60 characters without it. Entry headlines have 104 characters on average, so entries go without.
- `twitter:title` and `twitter:description` go, because the `og:` lines serve both (307 bytes a page).
- Descriptions with internal words go ("per-finding entries", "IOC-free", "weekly trend dashboard").
- **Icon files the build writes:** `/favicon.ico` (16, 32 and 48 px), `/icon.svg`, `/apple-touch-icon.png` (180), `/icon-192.png`, `/icon-512.png` (also `og:image`), `/site.webmanifest`. In the head: three `link` lines, the long `data:` address goes.
- **Which picture:** the arcs and the dot of the header, in `favicon_bg` and `favicon_fg`. The three letters "CTI" cannot be read at 16 px and need a font to draw. Arcs and a dot can be drawn as PNG with the standard library. A file in `logo.favicon` wins, and `favicon_text` keeps making the SVG for a fork that sets it.

## 10. What stays fixed, and what it weighs

Static pages. Every identity value from `config/branding.yaml`. No request leaves the origin except the analytics that the config switches on. The security policy is not loosened, it loses one host. No font file. No inline style in a template: the mock has none.

Measured on the build of 2026-12-27 13:27. **6,905 pages carry the frame, not 11,500:** the other 4,645 are short redirect pages.

| Bytes per page | Today, average | New | How sure |
|---|---|---|---|
| Head | 5,190 | about 4,750 | calculated: icon and twitter lines out, three links in |
| Bar and menu | 9,069 | about 2,300 | the mock has 1,606 with short links. Real paths and hooks for the scripts added |
| Footer | 779 | about 450 | the mock has 329 |
| **Frame together** | **15,038** | **about 7,500** | **saves about 7,500 a page, 49 MiB of 395** |

- An entry with a long side column: the column has 11,712 bytes today. Table, techniques, rating, related and record have 4,343 in the mock and about 6,000 with real paths. That is not in the sum above.
- The CSS has 215,140 bytes today (48,094 packed), the mock 18,467 (4,617). With the pages that the mock does not show, plan for 45,000. Icons are masks in the CSS, not SVG in each page.
- Nothing here adds a file per page. The size line of the build is the proof after the change.

## 11. Rules for whoever builds it

1. Write the new CSS as a new file from this page and delete the old one in the same wave. Do not add to 215 KB of rules that override each other. B2 and B3 came from that.
2. One class, one component. No selector deeper than two levels, no `!important`, no size, colour or gap that is not a token. A test greps for hex values and pixel sizes outside `:root`.
3. The build writes `open` on the filter panel and the reference block, and `app.js` folds them on the phone, as it does today. The mock uses `::details-content`, which is too new to rely on.
4. The place names for the click events (D12) follow the components: `body`, `sources`, `quote`, `facts`, `record`, `menu`, `footer`. "Side column" no longer exists.
5. `browser_check.js` gets one check per rule that broke: no text over text, no word broken inside itself, targets of 44 px at 390, the five sizes of § 2 and no other, nothing wider than the page at 360, 390, 720, 1,040 and 1,440.

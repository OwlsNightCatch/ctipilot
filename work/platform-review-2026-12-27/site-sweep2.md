# Second sweep of the redesigned site

Read on 27 Dec 2026 by an agent that built none of it, at 390 and 1440 px, in both themes.
The pictures and most states come from the build before 21:29. Another lane rebuilt the site at 21:29. S-001 was tested again on the new build, and the line numbers of `site/build.py` were read after it. That file was being edited, so a line can have moved.
Skills used: `design:design-critique`, `design:accessibility-review`, `design:ux-copy`.

**What is good.**
Every kind of page shares one layout, one type scale and one set of colours, and tasks and facts stand first.
In 6,370 pages there is no redirect, no dead internal link, no broken anchor, no skipped heading level and no double title.
Search, tasks, copy, comparison, technique dialog, graph, time window and the line of the last visit all worked when tested.

## The list

Severity: **ship** is fix before ship, **fix** is polish, **note** is for a decision.
"pane" in the picture column means that it was seen or measured in the browser and has no picture.

| Id | Page and address | Where | What is wrong | Cause | Picture | Class | Severity | State |
|---|---|---|---|---|---|---|---|---|
| S-001 | Live `/?k=vulnerability` | all widths and themes, filter kept from an address, a reload, "back" or an earlier visit in the tab | The filter shows as on ("Filter 1", chip pressed), but the list still holds all 6 findings and 7 tasks, incidents included. | `site/assets/js/brief.js:568` reads `.chip.on[data-fk]`, but a pressed chip has `aria-pressed="true"` and no class `on` (`app.js` sends its event before `brief.js` listens) | pane | control that does nothing | ship | closed, `site/browser_check.js` "/?k=… shows other findings" |
| S-002 | CVE page `/entities/CVE-2026-103052/` and 1,356 more | all | The Record says "KEV catalogue: CISA KEV" for a CVE whose Facts do not say that it is in KEV, so it reads as listed. The link is only a search. | `site/build.py:10290` prints the search link of every CVE | `cve-published-390-light.jpg` | wrong data | ship | closed, `site/test_build.py` (S-002) |
| S-003 | Entity pages, e.g. `/entities/incident:connectwise-cloud-backup-skykick-app-credential-abuse-2026-10/` | all | "Do now" shows a task about Okta from a finding on ARTEX, while the tasks of the ConnectWise finding stand closed under "4 older tasks". | `site/build.py:10026` takes the finding that changed last, and only product pages check that the finding is about the name. Guidance does the same at 10049 | `entity-incident-1440-light.jpg` | misleading text | ship | closed, `site/test_build.py` (S-003) |
| S-004 | Entity pages, e.g. `/entities/actor:thegentlemen/`, `/entities/product:exim/` | all | "Newest first" puts findings of May above those of September and October, because an audit corrected them on 21 October. The product head says "Changed 21 Oct 2026" for a correction too. | `site/build.py:10075` ff. and 10275 sort by the last change of any type, a `correction` included. The old page sorted by news | `entity-actor-1440-light.jpg` | wrong order | ship | closed, `site/test_build.py` (S-004), also on topic, region and sector pages |
| S-005 | Live `/` | phone and desktop, first screen | Nothing on the first screen says what the site is, for whom, or that it is a demo setup. "What this is" stands under the findings and the leads. On the phone the header shows only the logo, not the name. | `site/build.py:3896` (`what_this_is`) is placed last, `site.css:126` hides the name | `home-390-light.jpg`, `home-1440-light.jpg` | first-time reader | ship | closed, `site/test_build.py` (S-005) and `site/browser_check.js` "the header does not name the site" |
| S-006 | Every page, printed, e.g. a finding | print | A printed page or PDF carries neither "AI-generated, no human review" nor the name or address of the site. | `site/assets/css/site.css:150` hides `.bar`, `.foot` and `.notice` | pane | missing text | ship | closed, `site/test_build.py` and `site/test_components.py` (S-006), `site/browser_check.js` "a printed page" |
| S-007 | ATT&CK `/attack/`, technique dialog | all | The dialog of T1595 says "The newest 5 of 10 findings", but its cell counts 40 of all findings and its sub-technique T1595.002 alone has 28. The help says that sub-techniques count. | the dialog counts only findings that name the main technique. `data-all="40"` stands on the cell. Line not found | pane | wrong data | ship | closed, `site/test_build.py` (S-007) and `site/browser_check.js` "the dialog of a technique counts" |
| S-008 | Archive `/daily/`, 26 and 24 December | all | "Most urgent finding" names a high finding, although the brief of that day opens with a critical one (SEPPmail, NemesIIS), and the column Critical is empty. | `site/build.py:4221` picks from new findings only, not from those that came back | `daily-index-1440-light.jpg` | wrong data | ship | closed, `site/test_build.py` (the archive and the day read one window) |
| S-009 | CVE page `/entities/CVE-2026-103052/`, "What was decided" | all | "Run of 26 Dec 2026 04:24 UTC" links the run that every other page calls 03:55. 04:24 is the time of the finding. | `site/cve_history.py:348` prints the time of the event | `cve-published-390-light.jpg` | wrong data | ship | closed, `site/test_cve_pages.py` (S-009) |
| S-010 | Operations `/ops/` | all | "Next one expected about 28 Dec 04:00" states a schedule. It is the median gap of the last runs, and no cadence is assumed. If the operator changes it, the page is wrong. | `site/build.py:7895` (`_next_expected`) and 8066 | `ops-1440-light.jpg` | wrong text | ship | closed, `site/test_build.py` (S-010) |
| S-011 | Operations `/ops/` | all | "Published so far 1,942 findings", but the site holds 1,319. 420 of the sum come from the retired weekly runs. I did not trace the other 203, and folded findings are the likely reason. | `site/build.py:8068` adds up the run records | `ops-1440-light.jpg` | wrong data | ship | closed, `site/test_build.py` ("Published so far") |
| S-012 | Live `/`, Leads | all | Two rows print the name of a setting: "Rule: severe-over-the-network-without-a-login." | `site/cve_stream.py:606`, `rule_words` leaves the name of a rule as written (545) | `home-1440-light.jpg` | code shown to a reader | ship | closed, `site/test_cve_pages.py` (S-012). No rule has a text of its own, so the words come from its query |
| S-013 | Vulnerabilities and `/entities/CVE-2024-36401/` | all | Notes of the agent to itself are printed: "Borderline: out of nexus. Reopen on a CIRT report or European targeting." The product is named "Bangladesh GeoServer", which does not exist. | `site/cve_history.py:379` prints the note as it is. The name comes from `state/cve_history.jsonl:10` | `vulnerabilities-1440-light.jpg` | wrong text | ship | closed, `site/test_cve_pages.py` (S-013), cause of the wrong product in `tools/vuln_history.py` with a test in `tools/test_vuln.py` |
| S-014 | Finding, opened from the brief of a day | all | The link says "Back to the brief of 2026-12-26". Without the script it says "26 Dec 2026". | `site/assets/js/app.js:51` | pane | inconsistent text | fix | closed, `site/browser_check.js` "the way back to a brief" |
| S-015 | Search dialog, every page | all | Results print "2026-12-25". Every other list prints "25 Dec 2026". | `site/build.py:10674` and the rows of findings in `data/search.json` | pane | inconsistent text | fix | closed, `site/test_build.py` (S-015) |
| S-016 | Every page | phone, 320 px | The page scrolls sideways by 13 px, because the menu button ends at 333 px. | the header row, `site/assets/css/site.css:65` ff. | pane | sideways scroll | fix | closed, `site/browser_check.js`: the audit now also runs at 320 px, which it never did |
| S-017 | Run `/runs/2026-12-22T0355Z-intel/` | phone, 320 px | The run id ends at 343 px and widens the page. | `site/assets/css/site.css:169` (`.id` never wraps) | pane | sideways scroll | fix | closed, `site/test_build.py` (S-017), `site/browser_check.js` at 320 px |
| S-018 | Every finding, above "Techniques" | desktop | Two lines lie on each other, so the rule looks twice as thick as the others. | `site/assets/css/site.css:287` (`.ref`) and the border of its first section. The summary between them is hidden at 364 | `entry-tall-side-1440-light.jpg` | spacing | fix | closed, `site/browser_check.js` "two rules lie on each other" |
| S-019 | Vulnerabilities filter, window control of Live | desktop, and Live in WebKit | The arrows of the selects touch the right border. In WebKit "Last 24 hours" has the double arrow, is set in by 4 px and is 22 px lower in height. | `site/assets/css/site.css:265` and 269 set no `appearance: none` | `vulnerabilities-1440-light.jpg`, `home-390-dark-webkit.jpg` | inconsistent component | fix | closed, `site/browser_check.js` "a select keeps the look of the browser". WebKit itself not seen here |
| S-020 | Finding `/entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net/`, CVEs | all | The column "Fixed in" holds the word "Available". | `site/build.py:4522` and 4548 | `entry-changelog-1440-light.jpg` | wrong text | fix | closed, `site/test_build.py` (column "Fix") |
| S-021 | The same finding ("2026-" and "12-23") and `/entities/actor:thegentlemen/` ("CVE-" and "2024-55591") | phone | A date and a CVE id break inside themselves. | `keep_whole` (`site/components.py:107`) is not applied to the change line and the description of a name | `entry-changelog-390-light.jpg`, `entity-actor-390-light.jpg` | a word broken inside itself | fix | closed, `site/test_build.py` (S-021) |
| S-022 | Findings (Changed), entities (Facts), Threat model and Operations (introductions) | desktop | These texts run over the full 864 px, while all other prose stops near 640 px. | the measure of `.prose` is missing on these blocks. Line not found | `entity-actor-1440-light.jpg` | alignment | fix | closed, `site/browser_check.js` "runs wider than the other text" |
| S-023 | Techniques on findings and entities | phone, and long rows on desktop | A wrapped list of tactics starts under the id, not under the name. A long name drops to the left edge. | the row wraps as one line of boxes. Line not found | `entity-actor-390-light.jpg` | alignment | fix | closed, `site/test_components.py` (S-023) |
| S-024 | Facts of a finding | phone | A value stays half as wide as its cell: "No login, no user" and "action" on two lines beside free space. | not found | `entry-short-390-light.jpg` | spacing | fix | closed, `site/test_components.py` (S-024) |
| S-025 | 237 entity pages, e.g. `/entities/product:zammad/` | all | "Connections" holds no connection, only the button "Open in the graph" with a gap above it. | `site/build.py:10124` always writes the section | `entity-product-390-light.jpg` | unfinished look | fix | closed, `site/test_build.py` (S-025) |
| S-026 | Rows of findings on entity, tag, region, sector and hunt pages | all | The date of a change reads "changed 21 Oct" at the start of a line, "Changed" on Hunt, and has no word at all on tag and region pages. | `site/build.py:4084` and the callers of the row | `tag-1440-light.jpg`, `entity-actor-390-light.jpg` | inconsistent component | fix | closed, `site/test_build.py` (a corrected finding on the hunt page) |
| S-027 | Entities `/entities/` | all | The chips say "All 2004" and "Products 1092", the line under them "2,004". | the chips print the bare number. Line not found | `entities-index-1440-light.jpg` | inconsistent text | fix | closed, `site/test_build.py` (S-027) |
| S-028 | ATT&CK `/attack/`, "Used by" | all | Products and CVEs stand under "Used by", such as Apache Tomcat and PHP. They are attacked with the technique, they do not use it. | one heading for all types of names. Line not found | pane | wrong text | fix | closed, `site/test_build.py` (an actor uses a technique) |
| S-029 | ATT&CK, comparison | all | The field says "The Gentlemen, 53 techniques", and the result with Akira added says 53 again. The first counts 53 with sub-techniques, the second 53 main ones of a union of 75. | the field and the result count in two ways, `site/assets/js/attack.js:122` ff. | pane | a number without its name | fix | closed, `site/browser_check.js` "the field of /attack/ counts", `site/test_build.py` for the page of a name |
| S-030 | Threat model `/threat-model/`, "On this page" | desktop and phone | The links of the page list have no underline and do not look like links. In the tables two titles under a name follow each other with 5 px between them and read as one text. | the list of the page takes no underline. `site/assets/css/site.css` sets the gap of `.sub .ev` at 513 for the phone only | `threat-model-1440-light.jpg` | inconsistent component | fix | closed, `site/browser_check.js` "the page list … does not look like links" |
| S-031 | Threat model, all tables | all | "98 findings" leads nowhere. Two are named, and no link opens the others. | `site/build.py`, the tables of the landscape. Line not found | `threat-model-1440-light.jpg` | missing link | fix | closed, `site/test_build.py` (one level down: findings 3 to 5 of a row) |
| S-032 | Search dialog | all | The text and the placeholder of the field are bold, unlike those of every other field. | `site/assets/css/site.css:97` (weight 600) and 100 (`font: inherit`) | `search-390-light.jpg` | inconsistent component | fix | closed, `site/browser_check.js` "the field of the search is bold" |
| S-033 | Tag, region and sector pages | desktop | The button "All topics, regions and sectors" wraps over two lines in the margin. | `site/build.py:6058` | `region-1440-light.jpg` | unfinished look | fix | closed, `site/test_build.py` (S-033) |
| S-034 | `/about/prompts/changelog/` | all | Three summary lines print raw backticks, such as "`work/`". The title is larger than that of the other documents on the phone. | the summary line is not rendered. Line not found | `prompt-changelog-390-light.jpg` | unfinished look | fix | closed, `site/test_build.py` (S-034) |
| S-035 | Day `/daily/2026-12-26/` | all | The button "25 December" does not say that it is the day before. It stands there twice. | `site/build.py:4158` and the head of the page | `day-1440-light.jpg` | wrong or missing text | fix | closed, `site/test_build.py` (D-134, the words "Day before" and "Day after") |
| S-036 | Documents with code, e.g. `/about/docs/vulnerability-layer/` | phone and desktop | Long lines of code are cut at the right edge without a sign that the block scrolls. | `site/assets/css/site.css:167` | `doc-390-light.jpg` | missing sign | fix | closed, `site/browser_check.js` "a block of code that goes on" |
| S-037 | Trends `/trends/` | all | The bars have no value for their height. The page says "one scale" but not which. | the chart writes only its first and last week. Operations names the top value. Line not found | `trends-1440-light.jpg` | a number without its name | fix | closed, `site/test_components.py` (S-037) |
| S-038 | Vulnerabilities, a row with "Exploited" and "Public exploit" | phone | The gap before "No fix" is wider than between the other facts. | not found | `vulnerabilities-390-light.jpg` | spacing | fix | closed, `site/browser_check.js` "stand at uneven distances" |
| S-039 | Graph with a name, `/graph/?focus=actor%3Aqilin` | phone | The buttons +, − and Fit cover the label of a name at the top right. Several points have no label. | the first view leaves no room for the buttons, `site/assets/js/graph.js`. Line not found | pane | overlap | fix | closed, seen in the browser pane at 390 px. A canvas has no text a check can read |
| S-040 | Operations | all | "The longest 198 h 12 min on 11 Oct" is no length of a run, and it stands without an explanation. "Took" is set smaller than the other columns. | the record of that run. Line not found | `ops-1440-light.jpg` | wrong data | fix | closed, `site/test_build.py` (S-040) |
| S-041 | About `/about/` | all | "257 public sources" opens a list that says 392. 257 are the active ones, and the text does not say so. | `site/build.py`, text of About. Line not found | `about-1440-light.jpg` | a number without its name | fix | closed, `site/test_build.py` (S-041) |
| S-042 | Operations | all | "21 weekly summaries" names a kind of run that was retired in August, without saying so. | `site/build.py:8072` | `ops-1440-light.jpg` | left from before | note | closed, `site/test_build.py` (the leading sentence) |
| S-043 | Finding `/entries/2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins/` | all | "One source" stands beside "11 sources, 1 primary". Both are true, but a reader cannot tell what "one source" means here. | two counts, reports and origins | `entry-tall-side-1440-light.jpg` | a number without its name | note | closed, `site/test_build.py` (S-043) |
| S-044 | Live and About | all | "at regular times" also leans on a schedule. On Live the heading "What this is" is repeated by the bold start of its text. | `site/branding_config.py:81` | `home-1440-light.jpg` | wrong text | note | closed, `site/test_build.py` (S-010) and `config/branding.yaml` |
| S-045 | Day `/daily/2026-12-26/` | all | The day counts 7 changes, its run "changed 8". Nothing explains the difference. | two ways of counting, a change without a reader's text is left out | `day-1440-light.jpg` | a number without its name | note | closed, `site/test_build.py` (S-045) |
| S-046 | Technique and CVE ids in lists | phone | The links are 41 px high (techniques) and 43 px (CVE ids in rows), where the rule is 44. | not found | pane | tap target under 44 px | note | closed, `site/page_audit.js`: links of lists, tables and facts are targets |
| S-047 | ATT&CK, last 30 days | all | "6 of 12 techniques shown" and "2 techniques never seen" leave 4 without a word. They were seen earlier. | `site/build.py:10788` | `attack-1440-light.jpg` | wrong or missing text | note | closed, `site/test_build.py` (S-047) |
| S-048 | Vulnerabilities, a search | all | "0 CVEs, decided at any time or tracked in the last 7 days" is hard to read at once. | `site/assets/js/vulns.js`. Line not found | pane | wrong text | note | closed, `site/browser_check.js` "does not say what it searched" |
| S-049 | Decision records `/about/docs/adr/…` | all | Dates are "2026-12-26" and the state is "accepted" in lower case, unlike other pages. | not found | `adr-1440-light.jpg` | inconsistent text | note | closed, `site/test_build.py` (S-049) |
| S-050 | Small days in the archive | search engines | Four days share one description, and three share another. | the description holds only counts | none | search engines | note | closed, `site/test_build.py` (S-050) |
| S-051 | Hunt, Sources, runs | all | Titles of rows are underlined on Hunt only. "Not read lately" is the one chip of its group without a number. "Update:" is plain on a run and bold elsewhere. | not found | `hunt-1440-light.jpg`, `sources-index-1440-light.jpg`, `run-1440-light.jpg` | inconsistent component | note | closed, `site/test_build.py` and `site/test_components.py` (S-051). The link of a hunt row seen in the pane |

## What was removed, and whether it should come back

| What | Judgement |
|---|---|
| Entity pages: order of findings by news | Restore. It is S-004. |
| Entity pages: other names under the title | Bring back into Facts. An analyst checks "Storm-2697" first, and it now stands at the end of the page in Record. Names of actors matter most. |
| Threat model: findings 3 to 5 of a row | Restore behind a closed line, or link the number to all of them (S-031). They were evidence and are nowhere now. |
| Threat model: the four short lists | Rightly gone. They were the first rows of the tables below. |
| Entity pages: registry notes and statistics | Rightly gone. The findings per week stay in Record, and no fact for a defender was in the rest that I compared. |
| Entity pages: Navigator layer | Fine. It is one step further, behind "Compare on the matrix". |
| Entity pages: numbers of the sources in Guidance | Fine. The finding behind "From" has them. |
| Source pages: fetch notes | Rightly gone. They are instructions to the agents. |
| Operations: heat map, ring, pager | Rightly gone. The numbers stand in tables, and older runs are closed by month. |
| Finding: side column | Rightly gone. Facts, rating, techniques and record hold its content. |

## No redirect, no legacy, search engines, first-time reader

- Nothing links the six removed index pages (`regions-index`, `sectors-index`, `stix`, `docs-index`, `measurements-index`, `prompts-index`).
- The not-found page names the CVE of an old address, says that a gap is no all-clear, and offers search, vulnerabilities, names and daily briefs.
- `sitemap.xml` has 5,294 addresses. All exist, all have a date, none is closed to search engines. `robots.txt` and `llms.txt` carry the sentence about cloning.
- Title, description, canonical address, robots and structured data are right on the kinds checked: live, finding, actor, CVE, vulnerabilities, about. See S-050 for descriptions.
- `/about/` says within one screen what the site is, that an AI writes it, that it is a demo setup and where to go. Live does not (S-005).
- No em dash and no semicolon written by the site on the main pages. Those found stand in findings, names or quoted text.

## WebKit

Finding, vulnerabilities and threat model look the same as in Chromium, apart from the mono font and one pixel here and there. The style sheet is applied. Live and the menu differ only in the window control (S-019) and in where titles wrap. I did not look into the message about the policy.

## Rows of the first list, tested again

| Row | Result |
|---|---|
| D-023 | closed, one line in the pictures at 390 px |
| D-038 | closed, the badge is gone |
| D-054, D-056, D-100 | closed, seen at 390 and 1440 px |
| D-103 | closed for the gaps. The footer is still 194 px high on the phone, it was 210 |
| D-105, D-108 | closed, footer, logo and title all start at 160 px |
| D-113, D-162 | closed, sections follow each other without a gap, the task box ends with them at 1,280 px |
| D-124, D-125 | closed, each group has its own label and rows |
| D-135 | closed for December, one table with fixed columns. The closed months were not opened |
| D-160 | closed |
| **D-163** | **closed on the CVE page, but open on every finding** (S-018) |
| D-175, D-177, D-180 | closed. The place of D-177 now stands empty on 237 pages (S-025) |
| D-189, D-193, D-196 | closed, "128 and more" is one piece |
| D-206, D-207 | closed, no shadow and no sideways scroll with the table open |
| D-225, D-244, D-256 | closed, lists start 20 px in, buttons have a gap of 8 px, the row of the source is 149 px high |

## What I looked at

Every kind was seen in pictures at both widths, in at least one theme at each. A script measured the kinds marked "m" at 390 px in dark for sideways scroll, tap size and contrast, with closed blocks shut and open, and at 320 px shut. All of these are clean at 390 px apart from S-046. Text contrast is 4.5 or more there, and the ATT&CK cells have 5.0 or more in both themes.

| Kind | What I looked at | Rows |
|---|---|---|
| Live | m, filter, window, tasks, copy, "Show one more day", last visit, no script | S-001, S-005, S-012, S-019, S-044 |
| Day | m, filter from the address | S-035, S-045 |
| Archive | m | S-008 |
| Changes | m | clean: rows, dates, filter line, closed blocks |
| Finding, three kinds | m, copy buttons, print, keyboard focus | S-006, S-014, S-018, S-020 to S-024, S-043 |
| Vulnerabilities | m, search by id, product, vendor and nonsense, `?q=` | S-013, S-019, S-038, S-048 |
| CVE published, CVE dropped | m | S-002, S-009, S-013 |
| Entities list | m | S-027 |
| Actor, campaign, malware, tool, incident, product, report, trend, policy, empty, merged | actor, incident, product and policy m, the others in pictures | S-003, S-004, S-021 to S-023, S-025, S-026 |
| Graph | m, a name picked, a name without stated connections | S-039 |
| ATT&CK | m, comparison of two, dialog | S-007, S-028, S-029, S-047 |
| Threat model | m | S-030, S-031 |
| Hunt | m, filtered to nothing | S-026, S-051 |
| Trends | m, table open | S-037 |
| Topics list, tag, region, sector | m, sector in pictures | S-026, S-033 |
| Sources list, source | m | S-051, source clean: facts, link, cited findings |
| Operations | m | S-010, S-011, S-040, S-042 |
| Run | m | S-017, S-051 |
| Feeds | m | clean: addresses, tables, help |
| About | m | S-041, S-044 |
| Document, list of decisions, decision, measurement, prompt, prompt changes | m | S-034, S-036, S-049. Measurement and prompt clean: tables, headings, width |
| Not found, with and without a CVE | m, in pictures | clean: text, buttons, links |
| Search dialog, display settings, phone menu | with result, without result, closed with Escape | S-015, S-032, display and menu clean |
| Every page | | S-006, S-016 |

**Not looked at:** the choice "Since your last visit" itself and the state "Nothing new" (the dividing line was seen at 3 days), a failed load, a real print dialog (only its style rules, applied on the screen), the Copy button with a refused clipboard, a screen reader, a real phone, and every kind in both themes at both widths side by side.
The pictures `home-filter-*`, `menu-*` and `home-returning-*` do not show their state, because the selectors of `shots.js` are old. I tested these states in the browser instead.

# Lane G: dissemination and action

**Verdict: holds with changes.** The site, the data files and the MISP feed serve their readers. Three handovers fail. A critical finding reaches nobody but the operator, and no record shows that it reached the operator. The STIX export hides its guidance where OpenCTI and the MISP converter do not read it, and it has been invalid since 22 December. The tasks carry no time.

"Measured" means a count or a tool run. "Judged" means one rater (me).
Build: a clone of `0e4c1b6a` under `/tmp/ac-G/`, `python3 site/build.py`, 1,315 entries. No tracked file in the repository changed.

## Standards read

| Standard | Text | What it asks |
|---|---|---|
| ENISA, Actionable Information for Security Incident Response, 2014, § 1.3 | https://www.enisa.europa.eu/sites/default/files/publications/Actionable%20Information%20for%20Security%20Incident%20Response.pdf | Relevant, timely, accurate, complete ("should stand on its own"), ingestible ("a form that allows the straightforward import of the data") |
| STIX 2.1 | https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html | A consumer that does not understand an extension "MAY refuse to process the content or MAY ignore that extension". `url` is an RFC 3986 reference |
| TAXII 2.1, § 3, § 5, § 8 | https://docs.oasis-open.org/cti/taxii/v2.1/os/taxii-v2.1-os.html | Media type in each answer, discovery at `/taxii2/`, `added_after`, paging, a 400 on malformed parameters |
| OpenCTI ingestion | https://filigran.io/docs/opencti/use/ingest/ and its `taxii-feed/` page | Built in: TAXII feed, TAXII push, RSS, CSV, JSON. None polls a STIX bundle by URL |
| OpenCTI client | `pycti` 7.261224.0, source read | Which fields an import reads |
| MISP converter | `misp-stix` 2026.12.10, run on the export | What MISP keeps of STIX |

Not read: the MISP core format text, D3FEND, the OpenCTI data model page. Statements on MISP rest on the converter and the galaxy file, not on the format text.

## 1. Each consumer: first need, steps, obstacle

| Consumer | First need | Steps today | Obstacle |
|---|---|---|---|
| Responder on a phone | Is something critical, and what do I do | Open the site: 0 taps. The critical card shows the finding, what changed and "Do now" | Nobody tells them to open it (question 6). On the finding page "Do now" starts at 0.95 to 1.05 screens, below a grid of facts (measured on 3 entries) |
| Hunter | What to look for this week | `/hunt/`, then filter by product or technique: 2 steps | 165 findings and 14,358 words in 30 days. 35 of 165 say how to rule out a false hit (measured) |
| Detection engineer | Log source, event, condition | Finding page: "Detect" at 2.4 to 2.9 phone screens or 1.5 to 1.8 desktop screens. `/hunt/` is shorter | Event names are often missing (question 3) |
| SOC agent with one alert | The two or three matching findings | With a clone: `tools/lookup.py`, one call. Over HTTP: a CVE page or a data file, then `index.md` | Over HTTP a query by technique or product needs a whole file: `alerts.json` about 93,000 tokens, `cves.json` about 297,000 (bytes divided by 4). A script filters this easily. An agent that reads the file whole cannot |
| Machine that polls | A new critical id | `data/alerts.json`, compare `last_changed_at` | None found. ETag, open CORS and a 600 s cache are live (measured with `curl -I`) |

No repository evidence shows that any machine consumer exists. That limits the value of more machine surfaces. ADR 0040 rejects a server until a consumer asks. **That holds.**

## 2. STIX, MISP, OpenCTI, TAXII

### Does it validate? No, since 2026-12-22

Measured with the OASIS `stix2-validator` 3.3.2:

| Bundle | Objects | Valid | Errors | Warnings |
|---|---|---|---|---|
| `bundle.json` | 5,284 | no | 2 | 9,775 |
| `recent.json` | 1,586 | no | 2 | 2,808 |
| `sector-public-sector.json` | 3,347 | no | 1 | 6,067 |
| `entities.json` | 1,332 | yes | 0 | 2,717 |

Both errors are one class: `external_references[1].url` holds an entry id, not a URL. The CVEs are CVE-2026-149358 and CVE-2026-145459. The live `bundle.json` has both (measured with `curl`).

Cause: a fire gave an entry id as `--source`. `tools/state_edit.py:128` and `:156` store it unchecked. `site/stix_model.py:474` exports it. Commit `f40e7543` (2026-12-22T0355Z-intel) brought in both. No test validates the bundles.

Effect: a strict consumer may refuse the file. The Python `stix2` library and the MISP converter accepted it.

The warnings are three classes and harmless: UUIDv5 ids (a SHOULD, traded for stable ids on purpose), URLs without a hash, and `incident` as a relationship source.

### What gets lost

| Content | OpenCTI from STIX (client source read) | MISP from STIX (converter run) | MISP's own feed `/misp/` |
|---|---|---|---|
| Title, summary, sources, labels, priority | kept | kept | kept |
| Exposure, Detection, Triage, takeaway | **lost** | **lost** | kept |
| `actions[]`, `immediate_action` | **never exported** | **never exported** | **never exported** |
| `affected_products[]` | never exported | never exported | never exported |
| CVSS, fixed version | text only, no score field | text in a galaxy cluster | lost, only the CVE id |
| Admiralty reliability | lost (OpenCTI reads `x_opencti_reliability`) | lost | kept as a tag |
| Incidents (73 in `recent.json`) | kept | **lost** ("Unable to load STIX object type: incident") | tag |
| Correction notes (92 in `recent.json`) | kept | **lost** ("Unknown STIX object type: note") | not carried as text, the timestamp moves |
| Typed relations | kept | not tested | lost |

Why the guidance is lost: it stands in a property extension under our own definition id. `pycti` reads extensions under three ids, all its own (measured with grep over the package). In `recent.json` this hides 234 Detection, 89 Triage, 249 Exposure and 286 takeaway lines on 306 finding reports. A single report run through the MISP converter kept its description and lost its three guidance lines (measured).

So the two lines that make a finding actionable do not arrive in OpenCTI. ENISA's "complete" and "ingestible" both fail there.

The MISP feed holds: 1,315 events, and all 458 ATT&CK galaxy tags match a cluster value in MISP's current galaxy file (measured, 0 missing). It lacks the tasks.

### Would TAXII serve machines better?

No for a script. The data files already give stable ids, `last_changed_at`, ETag and small windows.

Yes for one consumer class: a platform with a built-in TAXII poller, such as OpenCTI. It cannot poll our bundle URL without a connector. `site/build.py:11170` says so honestly.

A TAXII server needs a live host, its own media type, filtering by `added_after` and paging. GitHub Pages offers none of these. The operator decided against TAXII on 2026-08-29 (`site/build.py:10929`). **That decision holds** on today's evidence. It should reopen when a real OpenCTI user asks.

## 3. Can a detection engineer build from the lines?

Sample: 20 of the 175 findings since 2026-11-15 with a Detection line, seed 20261226. Test: the finding alone gives at least one rule with log source, event and condition. Ratings are judged by one rater.

| Result | Count | Findings |
|---|---|---|
| Buildable | 11 | BabidigHost, ShadowWraith, PXecute, anacron, nginx2root, Okta sign-ups, vCenter, Java4Shell, Vite, Gentlemen, httpd http2 |
| Buildable with a guess | 6 | SonicWall SMA, FortiGate stitches, PAN-OS SAML, IBM Verify, Forgejo, AI Hulud |
| Not buildable | 3 | CleverReach, Mitel OpenScape, "God mode" authorisation flaws |

What was missing in the 9:

- **The event or log record name on a vendor appliance: 5** (SonicWall, FortiGate, PAN-OS, IBM, Mitel). The line says "configuration changes" and does not say which log or message records them.
- A source that is a record or an API, not a log stream: 2 (Forgejo, AI Hulud).
- No telemetry exists for the reader: 2 (CleverReach, "God mode"). A Detection line there is filler.

The Mitel line says itself that "the advisory gives no detection guidance". The PAN-OS line honestly says there is "nothing more specific to hunt".

**Telling a true hit from a false one is the weakest part.** 40 of 195 findings since 2026-11-15 carry a Triage line (21%, measured), 6 of 20 in the sample. The one fire that ran on a version after v4.157 (12-26, v4.160) wrote none on 8 new findings. One fire proves nothing yet. The rule against invented discriminators is right. The effect is that the third promise of "actionable" is kept for one finding in five.

## 4. Do the actions say who, what, where, when?

Measured on the 1,009 findings without a pending legacy label: 859 actions on 551 findings, median 45 words.

Sample: 40 of the 161 actions since 2026-11-15, seed 20261226, judged:

| Property | Count of 40 |
|---|---|
| What: a concrete task | 40 |
| Which systems: product, and version or condition | 40 |
| By when: "now" or "at once" without a condition | 3 |
| By when: a day or a date | 0 |
| Who: a role or team | 0 |
| A team that runs the product could start today from the text alone | 37 |

The three that need another page: Redis (key steps missing), SonicWall (its check stands only in the vendor's advisory), Grafana (no version number).

The limit of "37": the profile names no product. So nobody can say which of these tasks concern the organization. A real count for "our team, today" is not possible (see lane A).

"Who" cannot be known by a public site for many teams. I do not count it as a defect.

"By when" is a defect. The rule says "this shift or this week" (`prompts/cti-run.md`, `actions[]`, test 3), and the text rarely tells the reader which of the two. Of the 32 critical findings since 2026-09-01, 14 name a day or an hour in `immediate_action` (measured by pattern).

"Empty is normal" does not describe the store. Since 2026-11-15, 126 of 195 findings (65%) carry a task: 13 of 13 critical, 49 of 49 high, 63 of 113 notable, 1 of 20 routine. The Tasks tab showed 24 tasks for one day. `actions.json` holds 146 for 14 days.

Length: the median was 57 words from 15 November to 24 December (138 actions) and 27 in the one fire on v4.160 (15 actions). The 12-24 fire on v4.152 already had 28, so the new word bound is not proved as the cause.

## 5. The first screen

Screenshots: `/tmp/ac-G/phone-home.png` (iPhone emulation, 659 px high) and `desktop-home.png` (1440 x 900). Reading times are judged from the word counts.

| | Phone | Desktop |
|---|---|---|
| Words on the first screen (measured) | 105 | 247 |
| First | The red "Critical 1" card | The red card |
| Second | "Do now: Install SEPPmail hotfix 15.1.2.2 now" | "8 new, 5 changed in the last 24 hours" |
| Third | "8 new, 5 changed", tabs "Findings 13" and "Tasks 24" | Three high findings with their fix |
| Time to the main message | about 10 seconds | about 10 to 15 seconds |

It answers: what is worst now, what to do, what changed, how fresh it is, that AI wrote it.

It does not answer: whom this is for. No line on either screen names the audience or the scope. The phone shows a symbol and no site name. "A2 single-source" is not explained there.

This page is good. **ADR 0006 holds, and ADR 0042 shows its value**: the change line is what makes the critical card readable in seconds.

The finding page is weaker on a phone. Eight fact cells stand between the title and "Do now". On the Adminer page two of them say "No id on file" and "Global".

## 6. Push and pull

| Channel | Kind | Where | Who gets it |
|---|---|---|---|
| `PushNotification` of the routine | push | `CLAUDE.md` § Operator notification policy, ADR 0014 | The operator only |
| Four RSS feeds | pull | `site/build.py:7667`, `:15392` | Whoever polls |
| `data/alerts.json`, "notification hooks" | pull | `site/build.py:65` | Whoever built a hook. None is in the repository |
| MISP feed, STIX, other data files | pull | `site/misp_model.py`, `site/build.py:10928` | Whoever polls |
| Web push, mail, webhook | none | no match in `site/`, `config/`, `.github/` | nobody |

**A critical finding does not reach the people who must act without a visit or a poller they built.**

Three facts:

1. `docs/pipeline.md:385` says "notification hooks fire" on critical, and `prompts/cti-run.md:607` says the text "is what the notification hooks page on-call with". No such hook exists in the repository.
2. The one real push is not a step of the fire. `prompts/cti-run.md` never tells the agent to send it. Only `CLAUDE.md` holds the policy. I found no run record or retrospective that names a sent or withheld message, for 32 critical findings since 2026-09-01. Whether the pushes were sent is **unknown**, not disproved.
3. The best feed for on-call cannot be filtered to critical. `feed-signal.xml` had 12 items on 26 December and 11 on the 24th. Its items carry no priority, neither in the title nor in a category (`site/build.py:10722`, `:10782`).

Time matters here. The critical findings appeared 1 to 4 days after their event date, 22 of 32 after one day (measured, whole days). The 12-25 fire's site rebuild was not confirmed (`publish_status: main-only`), and that fire published two critical findings.

## Findings, ranked by effect on a reader

1. **No push reaches a responder, and the operator's push leaves no trace.** Confidence high on the missing step and record, none on whether pushes were sent.
2. **Guidance and tasks do not reach OpenCTI, and tasks reach no platform.** Confidence high for MISP (run), medium for OpenCTI (client source read, no live import).
3. **One finding in five says how to tell a true hit from a false one.** Confidence high.
4. **Tasks do not say by when, and there are many.** Confidence high on the count, medium on the effect.
5. **The STIX export is invalid and nothing checks it.** Confidence high. Low effect today, because no strict consumer is known.
6. **On a phone "Do now" starts below the first screen of a finding.** Confidence high.
7. **Five of 20 Detection lines lack the event name on an appliance.** Confidence medium, one rater.

## Proposals

| # | Change | Replaces | Cost | What it could break | The one test |
|---|---|---|---|---|---|
| P1 | `tools/publish_run.py live` prints the notification text for each new critical finding, and the run record stores the id with `sent`, `withheld` or `failed` | The rule that the agent has to remember from `CLAUDE.md`, and the two sentences about hooks that do not exist | One tool change, one record key, about 1 call on a fire with a critical finding | A push before the site is live. So it runs after the poll, also on `main-only` | Next fire with a critical finding: the record names the id and the operator confirms the message |
| P2 | Priority as the first word of each feed title and as a category | The bare "Update:" prefix | A few lines in `site/build.py` | Readers that match on titles. The guid stays | Filter `feed-signal.xml` on the category: it returns exactly the critical findings |
| P3 | Write tasks and the four guidance lines into the STIX report's `description`. Add the tasks as one text attribute to the MISP event | The five guidance keys in the extension | About 30 lines, larger bundles (not measured) | A consumer that reads the extension keys. None is known | Run `misp-stix` on one report again: Detection survives. Import one `stix.json` into a test OpenCTI |
| P4 | `state_edit.py cve --source` refuses a value that is not http or https, and the build drops such a reference | The unchecked field. Two state values need a fix | About 10 lines, no tokens | Nothing found | `stix2-validator` reports 0 errors on all four bundles |
| P5 | The Tasks tab groups into "Today" (critical) and "This week" (all others) | The priority word on each task group | Site only, no new field and no prompt text | A high finding that is due today would stand under "This week". The headline still says so | Show both versions to one responder and ask what is due today |
| P6 | On a phone "Do now" stands above the fact grid | The present order | CSS or template order | Little. The desktop stays | `site/browser_check.js`: "Do now" starts above 0.8 screens on three findings |
| P7 | The Detection rule asks for the log or message name on an appliance, or no line when the reader has no telemetry | The clause that keeps a line "when nobody has published a sign" (`prompts/cti-run.md` § The actionability contract, item 2) | One sentence swapped in the prompt | Fewer Detection lines | The next 20 lines rated the same way: at least 15 buildable, none without telemetry |

I propose nothing for the Triage share. More Triage lines would need sources that give a discriminator. A quota would bring back invented ones. The audit should watch the share for four weeks (0 of 8 in the first fire under the new rule).

## Question to the operator

ADR 0014 limits pushes to the operator and to critical findings. I do not reopen that. The open question is who else must act: **should an organization's own instance send a critical finding to its on-call channel through a webhook in its own configuration?**

- Yes: responders learn of it without a visit. Cost: one optional config key, one secret per instance, and one more thing that can fail. At the present rate it means about two messages a week (13 critical findings from 15 November to 26 December).
- No: the operator stays the only relay. A critical finding waits until the operator forwards it.

The public site needs no change either way.

## Not tested

- No live OpenCTI or MISP. The OpenCTI column comes from its client source, not from an import.
- No human reader. The times in question 5 are judged.
- Whether any push was sent. The repository cannot show it.
- Questions 3 and 4 have one rater and samples of 20 and 40. The 40 come from the 161 actions since 15 November, not from all 859.
- The effect of v4.157 to v4.162. Only one fire (12-26, v4.160) ran on any of them.

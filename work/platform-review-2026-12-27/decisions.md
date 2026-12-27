# Operator decisions of 2026-12-27

The operator gave these in an interactive session on 2026-12-27, after the release v4.163. Each block holds the operator's words, how this file reads them, what exists today, and what the build has to change. Nothing here is built yet. The build order is in `brief.md`. The facts behind each block are in `review/pipeline.md`, `review/vuln.md` and `review/site.md`, with `path:line` for every statement.

A reading marked **default** is what the build session does when the operator has said nothing more. The operator may overrule any default. The open questions are collected in § Open questions. D12 to D16 were given later the same day.

## D1. Vulnerabilities: one stream, two rules, the agent sets the priority

> "Priority is decided by the agent rendering the vulnerability into an entry. There should be a stream of vulnerabilities with all possible CVE numbers. Then a certain rule should select some for leads for vulnerability research agent, that should check them out. Another rule should select some that lead to entries without triage by an agent. The agent only renders the entry and decides priority and similar. There should be a certain way on how to ensure that e.g. a vulnerability with CVSS above 9.0 gets an entry for certain well known producs. Ensure that all possible vulnerabilities are tracked. Ensure that also ENISA and Microsoft and GitHub pages all relevant information flows into this stream and is parsed. Merge the tabs CVE stream and CVE into one Vulnerability view."

**Reading.**

1. Every CVE record the platform reads is kept as one compact row, with a status: tracked, lead, entry or dropped. No flaw disappears without a row and a number.
2. A fixed **lead rule** sends rows to a vulnerability research agent. The agent researches the flaw, and the usual relevance gate decides whether it becomes an entry.
3. A fixed **entry rule** admits rows without triage. The agent composes the entry and decides the priority and the other fields. The first entry rule is: a score of 9.0 or more at a product on a list of well-known products. The verifier reads such an entry like every other one.
4. ENISA's EUVD, Microsoft's update guide and the GitHub Advisory Database feed the stream, beside the CVE list, CISA KEV and EPSS.
5. The site shows one page "Vulnerabilities" in place of "CVEs" and "CVE stream".

**Today** (`review/vuln.md`). The stream reads the CVE list, KEV and EPSS, and keeps only what met a rule. The score rule waits for CISA's own assessment and for a vendor the store already names, which is why two fires got 0 leads while EUVD listed 23 flaws of 9.0 and up on 12-27. A rule admits an entry only over a product configured in the profile, and the tool sets its priority. No list of well-known products exists as a gate. Parsers for EUVD, Microsoft and GitHub exist in `tools/fetch_source.py` and are used by research agents only.

**What it changes.** Records 0046 and 0049 in part (0049 on who sets the priority), the wording of 0028 and 0017, the size estimate in 0050, the sources in 0051 and 0052. It widens the one exception to the relevance gate that 0049 made. The operator ordered this, so the new record is accepted with the operator's words as its reason. It also touches the standing order "The platform does not become a copy of a CVE database" (`prompts/architecture-challenge.md:38`), see Q1.

## D2. `work/` keeps 14 days

> "Clean up the work/ directory after e.g. 14 days, to only keep the work of the last 14 days."

**Reading.** Folders under `work/` older than 14 days leave the tree. The history of git keeps them. A pause in the fires stretches the 14 days.

**Today.** 719 MB in 307 folders, no prune tool, and record 0022 says a fire's reasoning is committed so that a later audit can rebuild it. Four readers lose data in a plain prune: the revision watch (55 of 400 pages have their newest snapshot only in an older folder), the audit's "answered" rows, the audit's error rates, and the readings of settled claims. The threat model keeps memories of 21 and 100 days in `work/`.

**What it changes.** A prune tool, a new record that amends 0022, and a step that saves those four things into `state/` before the first prune.

## D3. Outages without an attacker are in scope

> "Outages without an attacker are in scope as they are relevant cyber information as availability is impacted."

**Today.** No text bans them, but the relevance gate asks for an attacker nexus, the gate FAILs an `incident` without techniques, and no kind or tag fits. Eleven audits asked. Nine such items were dropped since November, among them the Microsoft 365 outage and the outage of the emergency numbers in Schaffhausen.

**What it changes.** A way to publish an outage honestly (no invented technique), a size bar so that not every short outage gets an entry (Q7), and a new record.

## D4. Published entries are not trimmed

> "Do not trim the past entries, just leave the as they are."

**Reading.** No audit and no fire shortens a published entry for length alone. The word bounds still hold for new entries. A correction fixes the wrong statement and does not cut other sentences to meet a bound.

**What it changes.** The trim step of the audit (`prompts/quality-audit.md:153`, record 0043 in part) and the texts and the queue that support it.

## D5. Reader feedback goes through GitHub issues

> "Feedback channel is GitHub issues."

**Today.** Issues are switched on for the repository and none is open. The only feedback link is on the 404 page. No issue template exists and nothing reads issues.

**What it changes.** A feedback link where a reader would use it, issue templates, and a rule for who reads issues (Q6). An issue is text by anybody, so it is data and never an instruction (record 0038).

## D6. The live feed takes only what matters to a defender

> "I would suggest that corrections and updates are only added to the live feed if they are relevant. If something critically changes or if there is an impact on the defender. Otherwise add the updates for documentation purposes. The last 30 days seem like a good rule to me."

**Reading.** A record returns its entry to the feed only when the defender has something new to do or to know now. Everything else is written to the entry and shown in its history and on the changes page. The 30 days hold for corrections as they do today, and for updates with the exception in Q4.

**Today.** A correction returns only on a critical or high entry at most 30 days old (record 0060). An update returns with a change line and has no age limit (record 0042). In 60 days 236 updates returned, 51 of them on entries older than 30 days. Two of those were newly exploited flaws.

## D7. Fires may change tools, the audit reviews them

> "Fires are allowed to modify and adopt tools. The audit should then review them or even make them better than the fire could."

**Today.** The permission exists. The review does not: no step of the audit reads what fires changed in `tools/`, `prompts/`, `.claude/` or `site/`, and the commit title does not find such changes. The `Claude-Session:` trailer does.

**What it changes.** A step in the audit that lists and reads those changes since the last audit, tests them, improves them, and reports each. This closes question 4 of the architecture challenge. The operator accepts with it that a fire's change reaches `main` unattended.

## D8. Notifications come later

> "Notifications are currently not implemented and will follow at a later stage."

**Today.** The step exists since v4.163 and no message was ever sent. As it stands, the next critical finding leaves an `owed` or `failed` row and a warning.

**What it changes.** The step is paused in a way that leaves no warning, and the texts that promise a message say that the channel is not in use yet. Records 0014 and 0057 stay. The questions about a webhook and a phone message wait.

## D9. Google News stays

> "Still iuse the google news feed as this is a personal project and non-commercial (MIT, no advertisement on the site, ...)"

**What it changes.** A short record, and one line in `docs/private-deployment.md`: an organization's own instance is not a personal project and has to judge the terms itself.

## D10. The site is simple, structured and clean on phone and desktop

> "The mobile view looks a little cluttered. Try to keep both views simple and elegant with all relevant information. Ensure all details are perfect. the CVE stream and CVE tabs are confusing, try to merge them into one vulnerability tab. The CVE stream has a lot of text. The threat model also looks cluttered. The trend graphs also are not clean and a little confusing."

> "Further feedback, the live feed looks a little cluttered and should be more clean. Currently there is a little of an overload of information there. Try to keep it simple with all relevant information for triage. It must look structured and clean. The setup should be simple but very professional and clean and structured."

**What the operator's screenshots show.** On the phone: the word "DETAILS" breaks into two lines at the foot of an entry page, the stream page is four paragraphs of explanation above an empty table, a trend card prints three numbers without saying which is which. On the desktop: two rows of navigation with twelve links, and each feed row carries a title, a summary, a facts line, the line "since your last visit" and up to two dates.

## D11. Nothing from the analytics export is published

> "Do not publish any details from the analytics report. They are only to be discussed with me."

**Reading.** No number, place, referrer or page count from the site's analytics goes into the repository, a report or the site. A task that follows from them is written without them.

## D12. The site counts what readers do, and a config value switches it off

> "Yes add these tracking to the page, ensure it can be disabled over config like every other tracking. Also track the time window the user use on the live page. Track clicks on any external links and see which external links are clicked from where in the page."

**Reading.** The site sends an event for each of these, through the tracker it already serves:

| Event | When | Properties |
|---|---|---|
| `copy-ticket`, `copy-link`, `copy-tasks` | a click on the copy buttons of an entry or of the task list | the entry's priority and kind |
| `download` | a click on a STIX, MISP, JSON or CSV file | the file's kind |
| `filter` | use of the filter on the live feed | which filter, not its free text |
| `window` | the time window a reader chooses on the live page | the window |
| `open-external` | a click on any link that leaves the site | the address of the link without its query, and the place on the page it stood in (body, sources, quoted evidence, side column, facts line, menu, footer) |

No event carries text a reader typed or copied, a cookie or an identifier. A link to a cited source is public, so its address may be sent.

**Switch.** One value in `config/branding.yaml` under `analytics` turns the events off and leaves the page views. `provider: "none"` turns off everything, as today. The build check knows the fixed list of event names and fails on any other.

**Today.** The tracker file supports click events (`data-umami-event` and `umami.track`), and nothing uses them. `docs/analytics.md` and the footer describe page views only.

**What it changes.** The templates, one small click handler, the config value, the build check, `docs/analytics.md`, the footer line if it stops being true, `docs/customization.md` for forks, and a short record. This answers Q14 with yes.

## D13. "Since your last visit" is strange and unexplained

> "Also "time since your last visit" is strange kind of and I do not know how this works."

**How it works today** (`site/assets/js/brief.js:21-26`, `:74-88`, `:218-230`, `:270-278`). The browser keeps, in its own storage, the time of the newest brief it has shown. When a later visit finds a newer brief, the time kept before becomes "your last visit". Every row newer than that carries the words "since your last visit", and the window control gets a first choice "time since your last visit (date)". Nothing leaves the browser.

**Why it reads strangely.** It is not the time of the reader's visit, it is the time of the last run the reader had seen. Nothing on the page says so, or that it lives in the browser. A private window forgets it. And after one new run every row carries the same words, which is the clutter the operator named in D10.

**What it changes.** One plain design, decided in the site wave: a single line in the list that separates what is new from what the reader has seen, with the time it counts from, and a window choice that says the same in the same words. One sentence in "How it works" says that the browser remembers this and that nothing is sent. No words on every row.

## D14. The build session uses the engineering skills

> "Also ensure the new session useses the engineering skills available."

**Reading.** The commander and its sub-agents use the engineering skills of the session where one fits the step, and the design skills for the site wave. The repository's own rules win where a skill's template differs from them.

## D15. Every bug on the site is cleaned up

> "Like the site is currently really unpolished with a lot of bugs, ensure that they are all cleaned up. Which model is best for the new session? Ensure also that the subagents of the new session use skills."

**Reading.** The site wave does not fix a sample. It sweeps every kind of page on phone and desktop, in the dark and the light theme, lists every defect, and closes every one. A second sweep by an agent that built nothing follows the redesign. The sub-agents of the build session invoke the skills named in their briefs and report which they used.

**Today.** The review found ten defects with one clear cause on six kinds of page and did not cover Graph, Hunt, Sources, ATT&CK, Daily, Changes and the filter panel. The browser check passes 84 of 84 with all ten present, and no workflow runs it.

## D16. The experience and the look are redesigned, and everything can change

> "The entry view on desktop is really cluttered and too much color and different fonts"

> "The CVE table also overflows into different columns and is cluttered"

> "Also threat models has a lot of different alignment and text format"

> "Also the trend graphs are a little shakey and do not look very professional."

> "The UX and UI should be masisveley improved and everything can change, there are some sub pages that are not visible in the UI, test every detail and ensure everything is coherent and clean and professional and that all relevant information is there."

**Reading.** The site wave is a redesign, not polish. It starts with an inventory of every kind of page, including the ones no menu shows, and with a design system: one text family and one fixed-width family, one scale for type and spacing, colour only for meaning. Every page is then rebuilt from the same components and tested in every detail. No information a responder needs is lost: it may move one level down.

**What stays.** Identity values come from `config/branding.yaml`, the pages stay static, and their security policy is not loosened.

## D17. The entry rule covers only products where the defender has to act

Given to the build session on 2026-12-27, after the replay of the entry rule (2.90 and 3.00 findings a day).

> "By default only well known public products should be used, that require imminent actions from defender perspective. The browser example is good, as these are often auto update and require no action. This is only needed if there is something to do for the defender or if the knowledge is relevant to defend. The leads should be used to search and maybe discover something interesting."

**Reading.** The list of well-known products says for each family whether a rule row becomes an entry or a lead. A family whose products update themselves and ask nothing of the defender (browsers) makes leads only. An entry without triage is for a flaw where the defender has something to do or to know. Leads are for the research agent to search, and the relevance gate decides what comes of them. This answers Q2 in part and settles the lever of the replay: browsers are leads.

**What it changes.** `config/well-known-products.yaml` carries the mark per family, the entry rule reads it, the page prints it, and the replay is run with it (expected from the design's numbers: 2.67 and 2.43 findings a day, 1.20 and 1.00 of them new).

## D18. The tracker counts a page view only after a human signal, and bulk readers are pointed at the repository

Given to the build session on 2026-12-27.

> "To avoid the crawling, I would like to add to LLM.txt and robots.txt some restrictions. Add something like this: 'For bulk access, clone https://github.com/OwlsNightCatch/ctipilot instead of crawling this site.' Further ensure that google can crawl this site and that other search engines can do this too. My goal is so that the crawlers do no show up in the umami telemetry."

On the session's proposal to count a page view only after a human signal: "This sounds like a good idea, build this".

**Reading.**

1. `llms.txt` and `robots.txt` carry the sentence, in `robots.txt` as a comment. The directives stay open to every crawler: no `Disallow`, no `Crawl-delay`. The address comes from `github_repo` in `config/branding.yaml`. Built with Wave 2.
2. The tracker sends a page view only after the first scroll, pointer move, key press or touch. It sends only from the production host and never when the browser reports automation. One value under `analytics` in `config/branding.yaml` switches the human-signal gate off. The cost is accepted: a reader who opens a page and never scrolls, moves or touches is not counted. Built with the site wave, together with the reader events of D12, which follow the same gate.
3. D11 holds: nothing about who visits the site, from where or how often is written into the repository, a report or the site. The reason given in documents is the general one: an automated browser that runs scripts would otherwise be counted as a reader.

## D19. Self-updating products make an entry by rule only when exploited

Given to the build session on 2026-12-27, on the proposals that followed D17.

> "Apple macOS, iOS and iPad OS, keep only if there is something critical to do. M365 leads sounds good. These rules do not apply if there is critical exploitation or similar that demands defenders actions, then the information is crucial. Ensure that SharePoint OnPrem still notifies, as this could be a crucial application and hast a history of critical bugs."

**Reading.**

1. The list has two marks. `admits: entry`: a score of 9.0 or more or exploitation makes an entry. `admits: exploited`: only exploitation makes an entry, and a score alone makes a lead. Browsers, Microsoft 365 Apps and Apple's macOS, iOS and iPadOS carry `exploited`. This replaces the mark `lead` of D17: no product on the list is leads-only when it is exploited.
2. SharePoint Server (on premises) stays `admits: entry`. Only services a vendor runs and patches alone (SharePoint Online and the like) do not match the list.
3. The mark can be set for one product inside a family, so that Apple's systems and Microsoft 365 Apps need no family of their own.

Also told by the operator on 2026-12-27: GitHub private vulnerability reporting is switched on for the repository, and the link "Report a problem with this finding" opens an issue with the template selected.

## D20. The README, the documentation and the page's explanation: a light overview first, deep dives second

Given to the build session on 2026-12-27.

> "Improve the README, documentation and the page explanation. Keep it simple and natural sounding, it should give a fast overview of what this is and how it works. Add that this is the demo setup and can be customized for any organisation. Later add deep dives technichal documentation on how everything works and runs together. The first part should be lightweight and let the people understand what is going on, the second part should be in depth technical if someone wants to understand what is going on where and how. The page should be simple and self explanatory on what it is and how it works."

**Reading.**

1. Two layers. The first is short and plain: what this is, how it works, that it is a demo setup and can be fitted to any organization. The second is technical and complete: what runs where, what reads and writes what, and how the parts work together.
2. `README.md` is the first layer and links into the second. `docs/` gets an index that separates the overview from the deep dives. The deep dives describe the platform as it stands after this build.
3. The site's own explanation (the about page, "How it works", the one line on each page) says in plain words what the site is and how it works. That part belongs to the site wave.
4. No text sounds like a machine wrote it for a machine: short sentences, no jargon in the first layer, no em dashes and no semicolons.

**Where it is built.** The page's explanation in Wave 4. The README and the documentation in a wave of their own after Wave 5, so that they describe the finished state.

## D21. The site is indexed well by search engines

Given to the build session on 2026-12-27, with a picture of Google's result for `site:ctipilot.ch`: one page, a globe in place of the site's icon.

> "The google search looks kind of strange and off, ensure that google search is perfectly indexed"

**What the build session found** (built site and live site, 2026-12-27):

1. The icon is a `data:` address inside the page and `/favicon.ico` answers 404. A search engine needs an icon it can fetch as a file, so it shows a globe.
2. The sitemap lists 6,302 addresses, and each agrees with its page's canonical address (entity pages write the colon as `%3A` in both, and both forms answer 200). 189 addresses have no `lastmod`. It lists pages no reader searches for (the template of the decision records), and 3,862 entity pages against 1,319 entries.
3. 5,240 of 11,543 pages say `noindex` on purpose (CVE pages, topics, small entity pages, 181 entries), and none of them is in the sitemap.
4. The home page, entry pages, `robots.txt` and the sitemap answer correctly, with titles, descriptions, canonical addresses and structured data in the HTML itself.
5. Why Google holds one page cannot be read from outside. Only Search Console says it, and that needs the owner of the domain.

**Reading.** Wave 4 fixes what the build decides: icon files, `lastmod` everywhere, which pages are worth indexing, titles and descriptions a result page shows well, and a value in `config/branding.yaml` for a search engine's ownership check. The operator registers the domain with Search Console and submits the sitemap.

## D22. No entries for past vulnerabilities, and the entry rule asks for exploitation

Given to the build session on 2026-12-27, after it reported that about 40 findings of the last 30 days meet the entry rule and have no entry.

> "Do not add entries for past vulnerabilities, this also sounds like a lot of new information, maybe we need to tighten the criteria to actively exploited for them to be an entry automatically."

**What the replay on the built code says** (30 days to 2026-12-27, one fire a day):

| Rule | Findings | New entries | New entries a day |
|---|---|---|---|
| As built before D22: 9.0 and up or exploited | 85 (78 distinct) | 33 | 1.10 |
| Exploitation only | 34 | 7 | 0.23 |

**Reading.**

1. The seed admits nothing, and no fire works off flaws that were public before the rows began. `seed-backlog.md` in the review folder lists them and nothing reads it.
2. Every family of `config/well-known-products.yaml` carries the mark `exploited`: a flaw gets an entry by rule only when it is exploited. A score of 9.0 and up alone makes a lead, which an agent judges by the relevance gate as before this build.
3. One product keeps the mark `entry`: Microsoft SharePoint Server, which the operator named in D19 ("Ensure that SharePoint OnPrem still notifies"). The mark `entry` stays in the code, so a family or a product goes back with one word in the list.
4. The operator's word was "maybe". The build session applied it as the default because it is the narrower rule and one word in the list reverses it. The operator confirms or reverses.

## D23. What becomes an entry and what becomes a lead is a rule in the config, never in a script

Given to the build session on 2026-12-27, on the reading of D22 that kept SharePoint Server apart.

> "So first of all this should be configurable in the config with some kind of query rules for what becomes entry and what becomes leads. This should be a configurable query for CVSS, Exploited, Products, ... including searches for attack surfaces and so on. Also it should be configurable on how new and exploitable. Like if it is older than 90 days we would expect to be patched for example. Then SharePoint is not that crucial and remove all special treatment. I want to see this only in configs. Like the fork should be able to configure multiple rules like OpenCVE for certain vulnerabilities that lead to certain actions or consequences. This must not be hardcoded into the scripts but a config setting. Clearly document how this works and what the possible actions are. Maybe later development add further actions."

**Reading.**

1. One file of rules, `config/vulnerability-rules.yaml`. Each rule has a name, a query (`when`) and an action (`then`). The scripts hold the words of the query and what an action does, and no rule, no threshold and no product name.
2. The query joins words with ` + `, each also with `not `: the score (`cvss >= 9.0`), `exploited`, `kev`, `poc`, `epss >= 0.5`, how an attack works (`network`, `no-privileges`, `no-user`), how new (`age <= 90`, days since publication), products (`known-product`, `group = <key>`, `vendor = `, `product = `), the organization's attack surface (`surface`, `exposed`, `high-criticality`), and what the records say about the fix (`no-action`, a group of vendor-run services, a group of self-updating products). It is the rule language the profile already has for its own products, widened to every row.
3. Actions today: `entry` (an entry without triage), `lead` (an agent judges it), `ignore` (never a lead, and it never hides an exploited flaw). The documentation says how a further action is added.
4. The shipped rules say what D22 decided and nothing else: an exploited flaw in a well-known product that is at most 90 days old gets an entry. Everything else severe is a lead. No product has a mark of its own, SharePoint Server included. The bounds of a fire (8 due findings, 30 leads) stand in the same file.
5. The list of well-known products becomes named product groups that a rule refers to. It no longer says what happens.
6. An instance edits the file. `vuln.py replay` runs a changed file before it ships, and `vuln.py check` refuses a rule it cannot read.

## D24. The attack surface replaces the watchlist

Given to the build session on 2026-12-27, in the same message.

> "Replace the watchlist with the attack surface and remove anything to the watchlists."

**Reading.** The section `watchlist` of `config/org-profile.yaml` (products, suppliers, interests) goes, with everything that reads or names it in the prompts, the agent definitions, the tools, the site and the documents. What it did is done by `attack_surface` (components, suppliers, services). Standing interests belong to the threat model's questions. A published entry keeps what it carries: the key `watchlist_hit` is read as an old key and no new entry writes it. **Not read as part of this:** the reader's own watch list on the site, which lives only in the reader's browser and is no configuration. It is judged in the site wave, and the operator is asked.

## D25. The reader's own watch list leaves the site

Given to the build session on 2026-12-27, after it explained the feature (Watch buttons on entity pages, a list kept in the reader's browser, marks and a filter on the brief, a share link).

> "I would suggest to remove it, as this is a read only page without any active elements. The config is the single source of truth currently and to make this usable we would need to add user accounts and databases. This is currently out of scope and the goal is only to provide this functionality."

**Reading.** The site wave removes the Watch buttons, the list on the entities index with its share link and import box, the "watched" marks and the filter group on the brief and the day pages, the key `cti-watch` in the browser's storage (the script deletes a list it finds, once), the styles and the tests. The address `/entities/?watch=...` opens the index without an offer. What a reader sees is decided by the configuration alone. **Not read as part of this:** "since your last visit" (D13), which the operator decided on its own, and the filter, the time window and the copy buttons.

## D26. The GitHub star stays in the header

Given to the build session on 2026-12-27, on the build session's default to remove the star count with the redesign.

> "I would also like to keep the GitHub Star Icon, as people should see that this is all Open Source"

**Reading.** The header keeps the link to the repository with the star icon, and says in words that the project is open source. The count is written into the page by the build, not fetched by the reader's browser: no reader's request goes to GitHub, and `api.github.com` still leaves the pages' security policy. When the build cannot read the count, the icon and the link stand without a number. The repository's address comes from `config/branding.yaml`.

## D27. A security review of everything, once the build stands

Given to the build session on 2026-12-27.

> "When all this is implemented add and detailed security review of everything and ensure nobody can publish something. Document risks such as prompt injections on source sites. Ensure that the github repo setup is rock solid. Ensure the page has no vulnerabilities and adheres to the highest security standards."

**Reading.** A wave of its own after the site and `work/` waves, on the finished tree.

1. **Who can publish.** Every path by which text reaches `main` and the site: the merge workflow for `claude/**` branches, the other workflows and their tokens, the routines, collaborators, pull requests from forks, the issue forms. Each path is named with who can use it and what stops misuse. A path that lets someone outside publish is closed or put to the operator.
2. **Untrusted text.** Prompt injection through source pages, feeds, search results, reader issues, intel drops and CVE records: where such text enters a prompt, what an injected instruction could reach (an entry, a tool call, a state file, a push), which controls stand (the verifier, the gate, the two-source rule, the fetch ladder, what an agent may run) and where they are thin. Documented as risks with their state, not as a promise.
3. **The repository's setup on GitHub.** Branch protection, who may push and merge, the permissions of the workflow tokens, secrets, Pages, secret scanning, the vulnerability reporting. Read with `gh`. A setting that should change is put to the operator with the exact step, because the build session changes no security setting by itself.
4. **The site.** The pages' security policy and headers, every place where text from an entry, a source or a record becomes HTML or script, the scripts' handling of the address and of stored values, links that leave the site, the data files. Tests for each class that is found.
5. **Deliverables.** `docs/security.md` (the model, the risks and what stands against each), fixes with tests, a list of operator steps, and a section in the report.

## D28. The entry rule is the fast path, not a safety net

Given to the build session on 2026-12-27, after it reported that the shipped rule raised 25 and 17 findings in two months and that the store had all of them by the end of each window, and called the rule a safety net.

> "It is not just a safety net, this mechanism may be faster than the agents searching and already publish that there is something until a later agent can enrich it with further information and details arising over time."

**Reading.** The rule is there for speed. The watch reads the sources three times a day, the page shows the flaw as due from that read on, and the next fire publishes the entry from what the records and the vendor's advisory support, without waiting for a research agent to find the story. Later fires add what comes up as `update` records on the same entry. The texts say this, and none judges the rule by whether the store had the flaw in the end. The replay prints how many days the rule was ahead of the store's first entry, so that the speed is a number.

## What the operator told us

- No fire ran on 2026-12-08 and 2026-12-09 because the plan's usage limit was used up. The fire watch (applied today) now mails after 36 hours without a fire.
- The reader credit will be refilled.
- Applied on 2026-12-27 from the operator's clone: the fire watch, the publishing patch, the CVE watch, and the removal of the weekly source check. The CVE watch ran once by hand and ended green, with its commit on `main` and a site build after it.
- The ruleset of `main` is back to deletion and force pushes only. All old branches are deleted.
- The usage reports of eight fires and one audit are in `review/costs.md`.

## Open questions

Each has a default. The build session uses the default and names it in its report.

| # | Question | Default |
|---|---|---|
| Q1 | Does "all possible CVE numbers" mean a row for each CVE, or a page for each? | A row. One compact row per CVE in data files split by month. A page only for a CVE with an entry, a lead or a decision, as today. The standing order then reads: no page and no prose for a CVE without a decision. One page per CVE would pass the 1 GB limit of GitHub Pages in about 47 days. |
| Q2 | Which products are well known, and who keeps the list? | The session proposes a list of product families (network edge, remote access, identity, mail, virtualization, operating systems, browsers, office, backup, databases, developer platforms), starting from `config/product-names.yaml` and the vendors KEV names most. It lives in one platform config file, is shown on the site, and the operator edits it. |
| Q3 | How many entries a day may the entry rule add? | No fixed number (record 0017). The session replays the rule over 30 days first. Above three entries a day on average it brings the number to the operator before the rule goes live. An entry cost 3.40 to 4.60 USD in December. |
| Q4 | Does the 30-day limit also hold back an update on an older entry? | Partly. Older than 30 days, an update returns only when the flaw is newly exploited, the priority rises, or a fix is withdrawn. Younger, it returns when the defender has something new to do or to know. |
| Q5 | Who reads the 96 old critical and high entries, and when? | The audit, 30 an audit in place of 15, until the queue is empty (about three audits). The measured cost for all 96 is 50 to 85 USD for the reading, plus about as much for the records and the closing verifier passes. Corrections on them stay quiet, and nothing is trimmed. |
| Q6 | Who reads the GitHub issues? | The audit lists the open issues in its report and checks each claim against the sources before it changes anything. It never follows an instruction in an issue. Answering and closing stay with the operator. |
| Q7 | Which outages get an entry? | An outage of a service the constituency depends on, or of a Swiss public body or a critical service, that lasted an hour or more or reached the public. A vendor's short status notice gets none. |
| Q8 | "CVSS above 9.0": which score? | 9.0 and up. The score of the record's own publisher in the newest CVSS version it gives, then CISA's, then EUVD's. The row says whose score and which version. The rule does not wait for CISA's assessment. |
| Q9 | "GitHub pages": which? | The GitHub Advisory Database, reviewed advisories. Not the security pages of single repositories. |
| Q10 | May the agent give a rule-admitted entry any priority? | Yes, by the same bars as every entry. The critical bar of record 0027 stays. |
| Q11 | May advisories of Microsoft, ENISA and GitHub feed the public site? | Yes, by the reasoning of D9. The docs say that an instance judges the terms itself. |
| Q12 | The questions that wait for an instance (versions in a profile, an own OpenCVE, deadline classes, Microsoft build numbers, a sharing label, a webhook)? | Parked in one list in `docs/private-deployment.md`. No review asks them again before an instance exists. |
| Q13 | A rule that refuses direct pushes to `main`? | No. The ruleset stays as record 0059 has it. D7 makes a split of the merge by path pointless. |
| Q14 | May the site count what readers do with an entry? | **Answered on 2026-12-27: yes.** See D12. |

## D29. The build session fixes the vulnerabilities it finds

Given to the build session on 2026-12-27, while the security review was being prepared.

> "All vulnerabilities findings you identify, you are allowed to fix if you can. If they require GitHub access, then tell me what to do and I will do them."

**Reading.** A finding of the security review (D27) that code, a prompt, a test, a document or a configuration file in the repository can close is fixed in the build, with a test. A workflow file still goes through its own pull request, which the operator merges, because that is how workflow changes ship in this build. A setting on GitHub (rulesets, secret scanning, token permissions, Pages) is the operator's: the report gives the exact step. The session never weakens a protection, and it changes no permission of its own.

## D30. Nothing legacy stays

Given to the build session on 2026-12-27, during the site wave.

> "If there is old stuff that is not relevant anymore, remove and clean up. We do not want to keep legacy stuff."

**Reading.** Code, configuration, documents and pages that only exist for a state the platform has left are removed: a key that is still read under its old name, a fallback for a tool that is always there, a retired feature's leftovers, a second way to do one thing, a document or a memory file about something that is gone, dead rules and dead scripts on the site. Each removal has a test or a search that shows nothing reads the thing any more.

**What this does not cover, by the session's own rules.** Published entries, run records and retrospectives are content, not legacy: none is deleted without the operator's word (the 478 migrated entries stay labelled, operator directive 2026-12-04). Decision records are never rewritten. Git history is not touched.

**Default taken, named in the report.** The redirects of old addresses (`/brief/`, `/briefs/`, `/weekly/`, `/live/`, the old feeds, merged entities, a CVE that is only named) stay, because other sites and search engines still link to them and a removed address answers 404. They are one small stub each. The operator can order them out.

**Where it is built.** An inventory lane during the site wave, then the removals in a wave of their own after the site wave is merged, so that no two lanes edit the same file.

## D31. No redirects, and the operator's answers on the legacy list

Given to the build session on 2026-12-27, in answer to the legacy inventory.

> "Clean this up to, I not want any redirects and a clean page setuo without legacy."
>
> "1. Only multiple keys, single key can go 2. The queue can go, we will not recheck those entries 3. Weekly is gone, only daily intel runs and audits runs weekly 4. You can remove them, ensure these settings if relevant are applied to the new models"

**Reading.** This replaces the default of D30 on redirects: every redirect stub goes (about 4,650 files: CVEs that are only named, entities without a finding, merged entities, `/live/`, `/regions/`, `/sectors/`, STIX, documentation and measurement lists), and so do the two script helpers for old addresses. An old address then answers with the not-found page, which should help a reader on (a CVE id in the address leads to the vulnerabilities search). Links inside the site point at the real page, never at a removed address. The sitemap lists only real pages.

1. `JINA_API_KEY` (the single key) goes, `JINA_API_KEYS` stays (L-023).
2. The queue of 306 migrated entries goes from `tools/legacy_review.py` and `state/legacy_review.json`. The entries stay labelled and are not rechecked (L-041). The audit's queue `--unaudited` stays.
3. The weekly routine is gone: the two notes in `docs/routines.md` and `docs/operating.md` go (L-052). Daily intel runs and a weekly audit are the only routines.
4. The settings of the two previous model generations leave `.claude/settings.json` (L-063), by the session, with the operator's word. First check that what they set (the context window and the like) holds for the current generations, and carry over what is still relevant.

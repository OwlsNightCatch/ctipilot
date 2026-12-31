# Gap analysis: the gate, the entry schema and the registry (step 1b)

Read only, at HEAD `1d1d9d042` on `claude/steady-heron-r7m2`, 2026-12-28. Nothing in
the repo changed except this file. Every number below was measured in this session.
Scratch scripts stayed in `$TMPDIR`.

Short names: `cm` is `site/content_model.py`, `cr` is `tools/check_run.py`, `wb` is
`tools/word_budget.py`, `er` is `tools/entry_record.py`.

## 0. What changes the plan

1. **Today's fire already writes product summaries, and the verifier already reads
   them.** Five of the six product summaries were written by `2026-12-28T0355Z-intel`
   (commit `eaaf4cb20`), one for every product that fire named. The claim ledger put
   them in front of the verifier, which found two unsupported clauses. Part 3 is a
   rule and a check for a practice that exists, not a new mechanism. See § 5.
2. **`sync_products.py` drops every key it does not know.** It keeps `name`,
   `aliases`, `summary`, `first_seen`, `merged_into` and `relations`. A new key for
   the source of a summary is lost at the next sync unless the tool learns it.
3. **The gate has no check for rule code at all.** No regex for a fence, Sigma, YARA
   or query syntax. The ban is prose in the prompts and the verifier's check 18. So
   the gate needs no loosening for decision 7, only new checks.
4. **A code block in the frontmatter would lose lines.** The repo's YAML subset
   parser drops blank lines and lines that start with `#` inside a `|` block scalar,
   and PyYAML keeps them. Code belongs in the body, in a fence.
5. **A fence that is its own paragraph falls out of the Detection part.** Five
   splitters cut the body on blank lines. Only a fence that hangs on its list item,
   with no empty line before it or inside it, stays in the Detection part for the
   word budget, the site and the citation checks. The site renders that form today.
6. **Code counts as words today.** A 14 line rule costs 28 words against the
   Detection bound. `wb.plain_prose` needs one line that drops fenced blocks.
7. **Nested ranges in `cves[]` parse today**, in the subset parser and in PyYAML, and
   round trip. The registry's `relations` use the same shape in 332 records. The
   trap is an unquoted version: `42.10` becomes the number `42.1`.
8. **The clean cut is the prompt version of the fire that first published the
   entry**, the pattern of `SHORT_ENTRY_FROM` and twelve other constants. A date cut
   would judge a fire that started on the old prompt and published after the push.
   Shape checks need no cut at all, because no entry carries the new keys or a fence.
9. **Keeping the new data inside `cves[]` and the body means no new top level key.**
   `ENTRY_DEFAULTS`, the `fields` vocabulary of changelog records and
   `entry_record.py` stay as they are.

## 1. The schema of `cves[]`

### Keys today

The normative block is `docs/pipeline.md:167-181`, the field text `:280-285`.

| Key | Required by the gate | Check |
|---|---|---|
| `id` | yes | `cm.validate_entry` `cm:1500-1502`, regex `CVE_ID_RE` `cm:292`. FAIL |
| `type` | no, but in `cve_types` when not null | `cm:1503-1504`. FAIL |
| `vector` | yes, in `cve_vectors` | `cm:1505-1506`. FAIL (null fails too) |
| `auth` | yes, in `cve_auth` | `cm:1507-1508`. FAIL |
| `status` | yes, a non-empty list from `cve_status` | `cm:1509-1515`. FAIL |
| `cvss` | no. Quoted base score or null | `cr.check_cvss_format` `cr:2357-2380`, defect text `cr:2296-2313`. WARN, new entries, and store wide for entries discovered since `2026-12-03` (`cr:2292`) |
| `cvss_version` | no. One of "4.0", "3.1", "3.0", "2.0" beside a score | `cr.check_cvss_version` `cr:2337-2354`. WARN, new entries of a fire from v4.163 (`ARCH_REVIEW_FROM`, `cr:4140`, call `cr:8006`) |
| `affected`, `fixed` | no. Free text or null | no shape check. `field-tokens` reads their versions on the cited pages, below |
| `epss` | no. Old entries only | `cr.check_cve_epss` `cr:6076`. Range check where present |

Other checks that read a row: evidence is required when a `status` holds `exploited`
(`cm:1549-1554`). `field-tokens` (`cr:3720-3784`, texts from `cr:3678-3703`) WARNs
when a version of `fixed` or `affected`, or the score, stands on none of the entry's
cited pages. It already accepts a list under `fixed` or `affected` (`cr:3687`). Its
tokenizer only sees versions of three or more parts (`_TOK_VERSION_RE`, `cr:3407`),
so "41.3" is not checked today. `kev-tag-cited` `cr:5926`, `check_campaign_cves`
`cr:6013`, `check_exploitation_consistency` `cr:6656`, the fix checks of
`check_entry_shape_v417` `cr:6936-6955`, dedup `cr:1646`, `cve-sync` `cr:4435`. The
IOC scan exempts four part versions that `affected` or `fixed` name (`cr:2143-2147`).

### Unknown keys

They neither fail nor warn. `validate_entry` looks only at the keys above. The store
proves it: of 1,707 rows, 38 carry `note`, one `cvss_note`, one `status_note`. Top
level keys nobody reads also pass: `watchlist_hit` on 1,319 entries, `nexus` on 4.
The only unknown key checks in the model are on `updates[]` records (`cm:1589-1592`),
registry relations (`cm:1764`), `rule_advisory` (`cm:1348`) and `rule_admission`
(`cm:1395`). `check_retired_keys` (`cr:1951-1960`) FAILs `horizon` and
`weekly_section` on a new entry and nothing else.

So a typo in a new key (`affected_range`) would pass in silence. The new keys need
an explicit shape check, and it is worth failing a near miss of their names.

Store wide key counts per row: `id`, `cvss`, `type`, `vector`, `auth`, `status` 1,707
each, `epss` 1,702, `affected` and `fixed` 1,535 each (172 rows without `affected`,
177 without `fixed`), `cvss_version` 6. In December all 218 rows carry `affected` and
`fixed`.

### `affected` and `fixed` in three recent entries

`entries/2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side.md`:

```yaml
affected_products: ["pirobase imperia CMS"]
    affected: "before 11.8.0, CGI operation with cgi-bin/site_active.pl enabled"
    fixed: "11.8.0"
```

`entries/2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws.md`
(three rows, two branches each):

```yaml
affected_products: ["Pexip Infinity"]
    affected: "All before 41.3, plus 42.0 and 42.1"
    fixed: "42.2 and 41.3"
    affected: "All before 41.2, plus 42.0"
    fixed: "42.1 and 41.2"
```

`entries/2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication.md` (one CVE,
two products, three branches, a condition, a branch without a fix):

```yaml
affected_products: ["PaperCut NG", "PaperCut MF"]
    affected: "earlier than 26.0.7 (25.0.14 on the 25.x branch), with auth.release-station.allowed-addresses at its default; 24.x and earlier"
    fixed: "26.0.7; 25.0.14; no 24.x fix planned"
```

What the three show: a range needs its product, one row needs several ranges, a
condition and "no fix planned" have no place in a range and must stay in the text,
and two part versions are normal.

### `schema`, and telling a new entry from an old one

`schema` is `1` on all 1,326 entries. `cm:70` sets `ENTRY_SCHEMA_VERSION = 1` and
`cm:1421-1422` FAILs any other value. Nothing else reads it. It cannot tell old from
new today.

The gate has three working ways:

- **The prompt version of the fire that first published the entry.**
  `cr._short_entry_ids` (`cr:7585-7592`) reads the entry's `run_id`, finds the run
  record and compares `prompt_version` with a tuple. Thirteen constants follow this
  pattern (`cr:4133-4144`, `:4521`, `:4537`, `:5061`, `:5207`, `:6756-6762`). The
  site has the same lookup: `reader_view.set_run_versions` (`site/reader_view.py:70`,
  called at `site/build.py:11865`). An entry whose run record is missing or
  unreadable counts as old.
- **The prompt version of the running fire, for its own new entries.**
  `cr:7978-7983` and `cr:8006` pass `pv >= X_FROM` into checks that take
  `new_entries`.
- **The day of `discovered_at`.** `RECORD_API_SINCE` (`cr:2252`, `:2264-2266`) and
  `CVSS_FORMAT_SINCE` (`cr:2292`, `:2364-2366`) compare `discovered_at[:10]` with a
  date in the script.

`run_id` holds the day and minute (`2026-12-28T0355Z-intel`) and is never changed.

### The cut I propose

1. **Shape checks have no cut.** They fire when a key or a fence is present. No
   entry has `affected_ranges`, `fixed_versions`, `ranges_complete` or a fence
   (searched: 0 files), so the 1,326 entries pass unchanged, in `--all` too.
2. **The two "must" rules use the prompt version**, one constant
   `MATCHABLE_FROM = (4, N)` with N the version that lands the prompt change, read
   through `_short_entry_ids`. The rules: every `cves[]` row of such an entry says
   `ranges_complete`, and its Detection part is a list in the fixed form.
3. Not a date: a fire runs for hours on the prompt it read at its start. A fire that
   started before the push and publishes after it would fail rules it never saw.
4. Not `schema: 2`: it touches `validate_entry`, the template, every fixture and
   test, and buys nothing the run record does not already say. For a consumer the
   marker in the file is the key itself: a row with `ranges_complete` speaks, a row
   without it says nothing.

## 2. The Detection line

### Checks today

| What | Where | Level |
|---|---|---|
| Presence, only for a new entry with an exploited or KEV listed CVE | `cr.check_labelled_lines` `cr:4191-4201` | WARN |
| Order Exposure, Detection, Triage, Defender takeaway, each once | `cr:4223-4228` | WARN |
| Opens with what no source gives (`_NEGATIVE_OPENING_RE` `cr:4147-4150`), new entries from v4.157 | `cr:4215-4222` | WARN |
| At most three sentences, only for fires from v4.122 to v4.158 | `cr:4206-4214` | WARN |
| At most 110 words, 190 with four or more items on a `threat` or `incident` | `wb:35`, `wb:44`, `wb:117-123`, `wb:155-158` | note to 1.25 times, then WARN |
| Above 40 words it is a list of at least two items (`detection-list`) | `wb:40`, `wb:189-194` | note to 50, then WARN |
| A sentence or list item of at most 40 words | `wb:36`, `wb:210-215` | note to 50, then WARN |
| A labelled line below `## Depth` | `wb:195-198` | WARN |

`check_word_budget` (`cr:7706-7750`) applies the `wb` rows to entries first published
from v4.159 (`SHORT_ENTRY_FROM`, `cr:4144`), and on an older entry only to what the
fire made longer. There is **no check of the form of an item and none of the
telemetry class**. None of these checks runs in `--all` (`cr:7483-7564`).

The label is matched in three ways: `^\*\*(Exposure|Detection|Triage|Defender
takeaway):\*\*` at the start of a line in the gate (`cr:4135`), the same at the start
of a paragraph in `wb:52`, and a lenient form in the site (`site/reader_view.py:372`)
that also takes "Hunt" and words after the name.

### How words are counted

`wb.reader_words` (`wb:65-67`) counts the tokens of `wb.plain_prose` (`wb:56-62`) that
hold a letter or digit. `plain_prose` drops citation links (a label that ends on a
year or date), keeps the label of other links, removes `**` and backticks and joins
the lines. **Fenced code is not removed, so it counts.** Measured: a 14 line Sigma
rule under an item adds 29 words to Detection (24 to 53) and 28 to the main analysis.
`wb.sentences` skips a paragraph only when it starts with a fence (`wb:87`). A fence
that hangs on a list item is part of that item, so a real rule would trip `sentence`
and `Detection`.

The Detection part is the labelled paragraph plus the list paragraphs directly below
it (`wb.labelled`, `wb:96-108`). The site uses the same rule
(`reader_view.labelled_runs`, `site/reader_view.py:388-420`), and so do the citation
checks (`cr._prose_blocks`, `cr:3144-3154`).

### What fires today on a fence or a Sigma rule in the body

No check looks for code. `grep -i 'yara|sigma|suricata|rule code|fence'` over
`tools/check_run.py` finds only `_CODE_RE` (`cr:589`), which hides code from the
check of links into `work/`. The ban stands in `CLAUDE.md:73-74`,
`prompts/cti-run.md:59`, `:648`, `:976`, `.claude/agents/cti-research.md:309`, `:409`,
`.claude/agents/cti-verification.md:191`, `docs/goals.md:30`, `docs/pipeline.md:251`
and `tools/compose_prompts.py:1077` (a composed block text). The verifier enforces it.

Probe with a synthetic entry (a Sigma rule under the second Detection item):

| Placement | Detection words (`wb`) | Site's Detection part | Gate |
|---|---|---|---|
| A. Fence on its item, indented, no empty line | 53 (24 prose) | holds the whole fence | no finding |
| B. Fence as its own paragraph | 24 | **loses the fence, it lands in the narrative** | no finding |
| C. As A, with one empty line inside the fence | 34 | **holds half, the rest lands in the narrative** | no finding |

In all three, `cr._uncited_sentences` (`cr:3186-3210`) returns code lines as sentences
without a citation, so the page checks and the claim ledger would treat YAML lines as
prose claims. `ioc-scan`, `labelled-lines`, `word-budget` and
`check_reader_text_internals` reported nothing on the clean rule.

`site/build.py` `render_markdown` already renders placement A as
`<pre><code>` inside the `<li>` (fence handling at `site/build.py:1350-1357`). The
info string after the fence is dropped.

### Counts over `entries/2026-12-*`

132 entries. 112 have a Detection line. 106 are one paragraph, 6 carry a list, and in
3 of the 6 every item has the form "Class: sign". These match the task's numbers.

Other facts: the median Detection line has 66 words, 84 of 112 are above 40, 13 above
110. Of the 19 entries published under v4.159 or later, 15 have a Detection line: 6
lists, 8 paragraphs of at most 40 words, 1 longer paragraph. So the new form mostly
changes the short single paragraph, which becomes a list of one item.

All six lists stand as a paragraph of their own below the label. Four of the six have
a lead-in after the label ("look back to at least 20 October 2026:"). The form has to
allow one.

### Telemetry classes in use

The 24 list items: 15 have the form "Class: sign", 9 have no class. The 15 classes:

| Class as written | Items |
|---|---|
| Process creation | 2 |
| IIS logs | 2 |
| Web server logs, File system, Endpoint memory, Credential access, Active Directory and scheduling, Management platforms, Lateral movement and egress, Entra ID, Exchange, IT Glue and Hudu, HaloPSA, PSA server | 1 each |

Nine of the 15 name a product or an attack stage where the class should stand. So
"the form" alone is not enough: the class has to come from a list, and the platform
goes into the sign.

Classes named anywhere in the 112 lines, by keyword, case folded, a line may name
several:

| Class | Lines | Folded into it |
|---|---|---|
| Web server logs | 41 | access, reverse proxy and error logs, request paths |
| Network telemetry | 23 | flows, protocol sessions, firewall, DNS (3 lines), egress |
| Process creation | 21 | process lineage, child of a server process |
| Audit logs | 20 | application, SaaS and cloud control plane audit (11 lines), repository and pipeline records (6) |
| Application logs | 17 | the product's own log, appliance and device system logs |
| Authentication logs | 15 | sign-in, session, second factor, directory logon |
| Crashes and restarts | 15 | availability monitoring, aborts, reboots |
| Configuration state | 14 | accounts, settings, modules, jobs as they stand now |
| File system | 13 | files added or changed, integrity |
| Mail flow | 5 | mail logs, rules, calendar items |
| Database logs | 3 | query and audit logs |
| Memory | 3 | injected or reflectively loaded code |
| Registry | 1 | |
| None of these | 10 | 6 say that no source gives a sign, 4 name a business process (fraud, phishing that follows a leak) |

The prompts name seven of them already: `prompts/cti-run.md:648` and
`.claude/agents/cti-research.md:409`.

## 3. Indicator checks

`cr._scan_iocs` (`cr:2023-2124`) looks for three things:

```
SHA-256   \b[a-fA-F0-9]{64}\b
SHA-1     (?<![a-fA-F0-9])[a-fA-F0-9]{40}(?![a-fA-F0-9])
MD5       (?<![a-fA-F0-9])[a-fA-F0-9]{32}(?![a-fA-F0-9])
IPv4      \b(?:(?:25[0-5]|2[0-4][0-9]|1?[0-9]?[0-9])\.){3}(?:25[0-5]|2[0-4][0-9]|1?[0-9]?[0-9])\b
defanged  \b[\w-]+(?:\[\.\]|\(\.\)|\{\.\}|\[dot\])[\w.\[\]-]+     and     \bhxxps?://\S+
```

An address is skipped when it is private, loopback, link local or a documentation
range (`cr:2055-2069`), when the entry's `affected` or `fixed` names it
(`cr:2082-2083`), when it is part of a longer dotted number (`cr:2090-2093`), when a
version word stands within 80 characters (`cr:2071-2075`, `:2094-2099`, words such as version,
fixed, fix, build, release, before, patch, upgrade, update, hotfix and more), or when
another dotted number stands near (`cr:2100-2111`).

`cr.check_no_iocs` (`cr:2127-2155`) scans title, headline, summary, sourcing note,
**the whole body as raw text**, the actions, the immediate action and the record
summaries and change lines. Every finding is a FAIL. It runs in run scope only
(`cr:8000`), on new and updated entries.

**There is no check for a plain domain, a URL or a name the attacker chose.** In
prose those are the verifier's (check 18).

Inside a fence today (probed):

| In the code | Result |
|---|---|
| an MD5 and a routable address | FAIL, both found |
| a routable address with "update", "fixed" or "build" within 80 characters | **not found** |
| a plain domain and a dropped file name | **not found**, as in prose |

What code needs to be checked at least as strictly as prose:

1. Scan the text of every fence a second time in a strict mode: no version word
   exemption and no neighbour exemption. Only private and documentation ranges pass.
   That is one parameter on `_scan_iocs` and a few lines in `check_no_iocs`.
2. FAIL a URL in code (`https?://` or `hxxp`), except in the `references` list of a
   Sigma rule, where each must be one of the entry's `sources[].url`.
3. FAIL a fence outside the Detection part, and a fence mark in the summary, the
   actions, the immediate action and the changelog sections. That is the mechanical
   half of "only in the detection part".
4. A domain or a file, service or task name cannot be told from a legitimate one by
   a regex (`cmd.exe`, a vendor's sign-in host, a `.pl` script). Give the verifier
   each code block as one claim of its own, and print the quoted literals of the block
   as a `note` (`cr:157`, no warning) so the composer sees them before the verifier.
5. Add the four part versions of the new range keys to the exemption at
   `cr:2143-2147`, or a fixed build like `12.6.1.1` in the body starts to fail.

## 4. A structural check for detection code

**Parser.** PyYAML. `tools/check_run.py:64` imports it without a guard, and so do
`claim_ledger.py:80` and `findings_digest.py:31`. The pin is `PyYAML==6.0.1` in
`tools/requirements.txt:12`, installed by the SessionStart hook
`.claude/hooks/setup-deps.sh` (an image that brings a newer one keeps it: 6.0.3 here).

**The site build has no YAML parser but its own.** `deploy-site.yml:84` runs
`python3 site/build.py` and installs nothing, and `run_record.py:178` and
`plan_sweep.py:435` import PyYAML lazily for that reason. The subset parser
(`cm:509-595`) reads only full line comments, refuses a list at the indent of its
key, and drops blank and `#` lines inside a block scalar (`cm:465-466`). So the
structural check belongs in the gate, and the build treats code as text.

**What the check can verify with `yaml.safe_load`** (tried on a sample rule):

- the block parses, and is one mapping
- `title` is a text, `logsource` is a mapping with at least one of `category`,
  `product`, `service`, `detection` is a mapping with `condition` and at least one
  other key
- every name in `condition` is a key of `detection`. Split the condition on words,
  drop `and`, `or`, `not`, `of`, `them`, `all` and numbers, and match a name with
  `*` against the keys. An aggregation after `|` is refused (deprecated form)
- `status` is `experimental`, since nobody ran the rule, and `level` is one of the
  five words of the standard
- no top level key outside the standard's list
- an `id`, when present, is a UUID
- every `attack.t…` tag is one of the entry's `techniques[]`
- every `references` URL is one of the entry's `sources[].url`
- the strict indicator scan of § 3 over every value under `detection`

A YARA or Suricata rule has no parser in the repo. A query or a list of commands has
no structure to check. Those formats get the indicator scan and the label "not
checked".

**Tooling.** None. No Sigma library in `tools/requirements.txt`, no rule tool under
`tools/`. `git grep -il sigma` outside the content finds only the texts that forbid
it and one note in `sources/sources.json`.

## 5. Products

### How a `product:` record is made

`tools/sync_products.py` (409 lines, test `tools/test_sync_products.py`, 8 cases).
A fire runs it in Phase 5, after its own edits of the registry
(`prompts/cti-run.md:695-697`).

- **From what:** every `affected_products[]` string of every entry
  (`build_records`, `sync_products.py:202-282`). A string resolves through the name
  and aliases of the product records, then the seed table (`:66-126`), then the
  mechanical rule `cm.product_key` (`cm:1163-1181`: drop a trailing year, version or
  edition, slugify). A vendor only string ("Microsoft", "Linux",
  `PRODUCT_NON_ENTITIES` `cm:1122-1126`) never becomes a record.
- **What it writes:** one marked block at the end of `entities/registry.yaml`
  (lines 6974 to 12602 today), re-rendered whole (`render_block`, `:284-312`). A
  product record that a fire wrote outside the block is moved into it (`_strip_stray_products`, `:318-338`).
- **What it preserves:** `name`, `aliases`, `summary`, `first_seen`, `merged_into`,
  `relations`, and nothing else. `build_records` copies exactly these keys
  (`:211-220`) and `render_block` writes exactly these. **Any other key on a product
  record is dropped at the next sync.**
- **A side effect:** a record with a summary is never folded onto its vendor
  qualified twin by the tool (`fold_vendor_pairs`, `:179-199`, "a person's call").
  Once most new products carry a summary, such pairs wait for the audit.

`python3 tools/sync_products.py --check` today: `ok · 1120 product entities (0 new)
from 1171 affected_products[] spellings across 727 entries`.

### The six records with a summary

1,120 product records, 15 of them tombstones. Their keys: `key`, `type`, `name`,
`aliases`, `first_seen` on all, `merged_into` on 15, `summary` on 6. No other key.

| Record | Summary, as it stands | Words without the citation |
|---|---|---|
| `product:blackboard-lms` | Learning management system offered by Blackboard, used by institutions for teaching and learning (Blackboard, 2026-12-27). | 13 |
| `product:halopsa` | Ticketing and professional services automation platform of Halo Service Solutions, used by managed service providers and internal IT teams (Huntress, 2026-12-28). | 19 |
| `product:imperia-cms` | Content management system of pirobase imperia (RCE Security, 2026-10-20). | 6 |
| `product:mspbots` | Automation and reporting software for managed service providers, connected to PSA, RMM, documentation and Microsoft 365 environments (SMTPedia, 2026-12-26). | 17 |
| `product:pexip-infinity` | Video conferencing platform of Pexip that connects different communication systems (BSI CERT-Bund, 2026-12-22). | 10 |
| `product:kiteworks` | Two sentences on the product and on an event of 2026-09-25, cited "(Heise Online / BleepingComputer / TechCrunch / The Record, 2026-09-25)" | 53 |

**How they cite:** a parenthesis at the end, `(Publisher, YYYY-MM-DD)`, where the
publisher and the date are those of a `sources[]` record of the entry that named the
product. No link, no key for the source. The 1,106 other entity records cite the
same way inside their summaries.

**Who wrote them:** the Kiteworks one is from the fire of 2026-09-26. The other five
are from today's fire, `2026-12-28T0355Z-intel` on v4.169, one for every product it
named. That fire also keyed each product in `entities:` of its entry, so
`claim_ledger.registry_claims` (`tools/claim_ledger.py:825-864`) bound each summary
to the entry, and the verifier read them: its first pass found that the imperia
summary said "German" without support and that the Pexip summary named parts the
cited page does not (`work/2026-12-28T0355Z-intel/verification.iter1.s3.md`, `.s4.md`).

Three things follow. The source of a summary today is a page the entry cites anyway,
and not the vendor's product page that Part 3 names. The verifier check exists, but
only when the product stands in `entities:`: the ledger takes its keys from there
alone (`claim_ledger.py:977`). And `docs/pipeline.md:901` and the comment at
`cm:1707-1711` still say that a product record has a summary only when an operator
writes one.

### How the gate checks a registry record

`cr.check_registry` (`cr:776-870`) calls `cm.validate_registry` (`cm:1689-1846`):
key form, type equals prefix, name present, `summary` required **for every type but
product** (`cm:1712-1713`), aliases a list of text, tombstone rules, relation rules,
no name shared by two live records. A duplicate key FAILs (`cr:802-805`). No unknown
key check on a record and no length check on a summary. `cr.check_product_sync`
(`cr:6215-6248`, called in both modes: `cr:7541`, `cr:7920`) WARNs when a string
resolves to no record. Today 1,837 of 1,840 strings resolve, and the other 3 are
vendor only by design.

### How `affected_products[]` is written and resolved

Plain strings in the entry, the official name (`docs/pipeline.md:310-314`,
`cm:1491-1493`: a non-empty text, nothing more). The entry never stores a key
(ADR 0011, 0048). `cm.product_alias_index` (`cm:1147-1160`) folds case and
punctuation and follows tombstones. `cm.entry_product_keys` (`cm:1196-1204`) gives
an entry's keys. The site puts them in its data files as `product_keys[]`
(`site/build.py:5171`, `:5428`, `:5535`).

### Who may edit a product record during a fire

The main agent, in Phase 5 § `entities/registry.yaml` (`prompts/cti-run.md:695-697`):
it appends new entities with an `Edit`, then runs `sync_products.py`. No tool writes
a summary. The research agents and the verifier read the registry and do not write
it. Under `Self-evolution` in `CLAUDE.md` a fire may edit the file.

### Where a 35 word bound and a required source can be checked

- **Shape, store wide:** in the gate beside `check_product_sync` (`cr:6215`), because
  `cm` cannot import `wb` (`wb` imports `cm`). A product record that carries the
  source key gets: summary present, at most 35 reader words and two sentences
  without the closing citation, the closing citation in the form above, the source
  an `https` address that the blocked pattern list does not refuse. The six records
  of today have no such key, so they pass unchanged, Kiteworks with its 53 words too.
- **"New summaries need the source":** in run scope, by the diff of the registry
  against `HEAD`, the way `changelog-fields` reads entries (`cr:6442-6461`) and
  `check_backlog_ids` reads the backlog (`cr:7959`). A product summary that this
  fire added or changed without the source key FAILs. No date and no version is
  needed for this cut.
- **The verifier:** `registry_claims` leaves `urls` empty (`claim_ledger.py:846-847`).
  Put the source address there, and take the fire's keys from
  `cm.entry_product_keys` as well as from `entities:` (`claim_ledger.py:977`).

## 6. Entries without a CVE

| | All entries | December 2026 |
|---|---|---|
| Entries | 1,326 | 132 |
| Without `cves[]` | 761 | 61 |
| of those, with `affected_products[]` | 263 | 37 |
| of those, with neither | 498 | 24 (21 incidents, 3 threats) |

Of the 263 with products, 262 resolve every string to a live `product:` record
(554 of 555 strings). The one other string is "Linux" in
`2026-09-21/tradertraitor-terraform-lockfile-nostr-dead-drop`, vendor only by
design, beside three that resolve. No string resolves to a key that is missing in
the registry.

So an entry without a CVE is matchable by product key wherever it names a product,
and the entry id (`YYYY-MM-DD/slug`, from the path, never changed) is the stable id.
The 498 with neither name no software at all: an incident at an organization, a
report, a policy. No product match exists for them, and none should be invented.
By kind, the 761: threat 289, incident 250, research 158, vulnerability 28,
annual-report 21, policy 15.

## 7. Changes after publication

The rule is no backfill. A later fire that updates a new entry must still be able to
add ranges or code.

- **The fire's own new entry** needs no record: `er.add` refuses with "this fire
  created the entry: edit it directly" (`er:339-340`).
- **Ranges on an entry an earlier fire published:** `fields` names top level keys
  only, and both the tool (`er._fields_between`, `er:921-941`) and the gate
  (`changelog-fields`, `cr:6471-6488`) compare top level keys. A change inside a row
  is `fields: [cves]`. Any of the three types works. With nothing to tell the reader
  it is `improvement --internal --summary …`, without a section. No change line is
  asked for or allowed: `er.change_moves` (`er:643-709`) compares `status`, the
  `fixed` and `affected` texts, tags, priority and actions, and does not look at new
  keys.
- **Code added to the Detection part of a published entry:** `fields: [body]`, and
  the record must be reader facing with its `## <Type> — <at>` section. An internal
  record that moves more than 12 words of the analysis FAILs (`cr:6499-6559`, the
  word list is built from the changed paragraphs, so code words count). The section
  has a bound of 80 words (`wb:36`). The code itself stays in the Detection part of
  the main analysis, and the section says what was added and from which source.
- **The word budget on such an update:** `cr._longer_than_published`
  (`cr:7641-7703`) WARNs when a part grew by more than 12 words. Until
  `plain_prose` drops fences, added code is growth of Detection and of the main
  analysis.
- **The change kind `check`** becomes available on a critical or high entry when
  five words of the Detection line moved (`er:703`). Added code moves more than
  five, so a fire may give a change line. It is not required.
- **`known_fields`** (`cr:1751`) is `ENTRY_DEFAULTS` plus `ENTRY_REQUIRED` plus
  `body`. A new top level key would have to enter `ENTRY_DEFAULTS` (`cm:834-863`)
  before a record may name it. Keys inside `cves[]` need nothing.
- **`kev-tag`** edits the frontmatter as text. `er._tag_status` (`er:452-488`) looks
  for `status:` at exactly four spaces under the CVE's `- id:` line. A nested range
  item sits at eight spaces and does not disturb it. Do not name a key of a range
  `status`, to keep it so.

## 8. The gate baseline

```
$ python3 tools/check_run.py --all
check_run.py — scope: --all (whole content store)
summary: 35 pass · 0 warn · 0 fail · 16 acknowledged
```

Exit 0, 112 seconds of wall time here (the site tests and all tool suites included).
`python3 tools/check_run.py --all --no-build-tests` takes 11 seconds and reports the
two skipped suites as WARN, so it is for loops only. The harness reported that the
sandbox blocked one network host during the full run. The result did not depend on
it.

The gate's own tests are one file, `tools/test_check_run.py` (2,957 lines, 116
cases, 6.5 s): `python3 tools/test_check_run.py`. It loads `check_run.py` as a
module, and `_judge(fn, *args)` (`:1989`) returns the FAILs and WARNs of one check.
Beside it: `tools/test_word_budget.py` (11 cases), `tools/test_entry_record.py` (43),
`tools/test_sync_products.py` (8). All four pass today. The full gate runs every
`tools/test_*.py` and `site/test_build.py` by itself (`cr:5430-5466`, `cr:5381`), so
a new test file under `tools/` is picked up without wiring.

## 9. `docs/pipeline.md`: the sections the three changes edit

| Line | Heading | What changes |
|---|---|---|
| 120 | `### Frontmatter — strict YAML subset` | the `cves:` block `:167-181` (new keys). The body contract `:239-252`, "no rule code" at `:251`. The subset text `:122-128` says "single-level mapping", which is narrower than the parser |
| 255 | `### Field semantics and hard rules` | `cves[]` `:280-285`, `affected_products[]` `:310-314` |
| 454 | `### The changelog record` | the table of types `:503-505`, if it should name the new keys |
| 550 | `#### The change line` | rows `affected` `:567` and `check` `:568` |
| 622 | `### The word budget` | the Detection row `:637`, the staged rule `:645-646`, code outside the bound |
| 760 | `## Entity registry — entities/registry.yaml` | the example record `:767-790`, the list of types `:792-794` |
| 855 | `## Products — affected software as entities` | preserved fields `:877-881`, "no summary unless an operator writes one" `:901-906` |
| 1632 | `## Rendering: the brief is a query` | `data/cves.json` `:1694-1699`, `data/hunts.json` `:1700-1707` (the site brief owns these) |
| 1795 | `## The mechanical gate` | the list of checks `:1797-1830`, the IOC exemption `:1881-1882`, `field-tokens` `:1892-1899`, `labelled-lines` `:1901-1905`, `word-budget` `:1907` |

## 10. The task context against the repo

Right as written: HEAD `1d1d9d0`; 112 December entries with a Detection line, 6
lists, 3 in the form; 6 of 1,120 product records with a summary; `schema: 1` on
every entry; the line counts of `check_run.py` (8,411) and `pipeline.md` (1,958);
rule code forbidden by prime directive 3, ADR 0001 and the non-goal at
`docs/goals.md:30`.

To correct or sharpen:

1. "Products have no description … 6 of 1,120 have one" is true and hides that five
   are from today's fire and passed the verifier. The practice exists (§ 5).
2. "Cited the way the existing summaries cite" means `(Publisher, date)` without an
   address, with a page of the entry as the source. Part 3 asks for the vendor's
   product page. No existing summary cites one.
3. "`sync_products.py` already preserves" the summary: yes, and only the six keys
   it knows.
4. "Rule code is forbidden in entries": by text only. The gate would pass a rule
   today.
5. The brief asks about `tools/test_check_run*.py`: it is one file.
6. `docs/pipeline.md:125` describes list items as scalar or single level mapping.
   The parser is recursive and the registry relies on it.
7. The texts that forbid rule code are more than Part 5 lists: add
   `prompts/cti-run.md:648` and `:976`, `.claude/agents/cti-verification.md:191`,
   `docs/pipeline.md:251` and the composed text at `tools/compose_prompts.py:1077`.
   The site also carries the old label words "no IOCs, rule code" as plain label
   vocabulary at `site/reader_view.py:376-378` (harmless, it only strips them).

## The smallest design I would choose (schema and gate side)

### Part 2: ranges in `cves[]`

```yaml
cves:
  - id: CVE-2026-0001
    cvss: "9.8"
    cvss_version: "3.1"
    type: rce
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "All before 41.3, plus 42.0 and 42.1"   # stays, the reader's text
    fixed: "42.2 and 41.3"                             # stays
    affected_ranges:                  # [] when no cited page states a clear range
      - product: "Pexip Infinity"     # one of the entry's affected_products[], verbatim
        introduced: "0"               # "0" means from the first version
        fixed: "41.3"                 # first version without the flaw, or
      - product: "Pexip Infinity"
        introduced: "42.0"
        last_affected: "42.1"         # last version with it. Never both
    fixed_versions: ["41.3", "42.2"]  # [] when none is stated
    ranges_complete: true             # false when a range is missing, cut or conditional
```

- Three keys, all inside the row. No new top level key, no key in the registry.
- The item keys are those of Part 1's rows (`introduced`, `fixed`, `last_affected`,
  and `scheme` only if Part 1 keeps it), so a consumer reads one shape. The
  coordinator should fix that shape once, for rows and entries. In an entry `scheme`
  is optional: the naming table already holds it for the products it knows.
- `product` is the entry's own string. The build resolves it to the `product:` key
  as it does for `affected_products[]`. The entry stores no key.
- **Shape check, no cut**, in `cm.validate_entry` after `cm:1515`, so the build and
  `--all` run it: the three keys come together; `affected_ranges` is a list of
  mappings with known keys only; `product` is one of `affected_products[]`; every
  version is a quoted text (FAIL on a YAML number, as `cvss_format_defect` does at
  `cr:2301`); not both `fixed` and `last_affected`; `ranges_complete` is a boolean
  and `true` needs at least one range. A key that looks like one of the three and is
  not (`affected_range`, `fixed_version`) FAILs.
- **Must rule, by version:** each row of an entry first published from
  `MATCHABLE_FROM` carries `ranges_complete`. FAIL, in run scope, next to
  `check_cvss_version` (`cr:8006`).
- **Source rule:** `_field_version_texts` (`cr:3678-3703`) also yields every version
  of the new keys as a version token, so `field-tokens` looks for it on the cited
  pages with `_token_on_pages` (`cr:3520-3525`, which also finds "41.3" inside
  "41.3.0"). WARN as today, and left to the verifier when a page is unreadable.
- **The verifier:** add the three keys to the row's claim at
  `tools/claim_ledger.py:175` and to `_CVE_KEYS` at `:1460`. One claim per row, not
  one per range, or the claim count grows where ADR 0043 found the most defects.
- **Small follow ups:** the IOC exemption `cr:2143-2147` reads the new versions;
  `tools/lookup.py:214` adds the keys to its `--json` rows.
- A version table that stays on its page (`prompts/cti-run.md:527`) is
  `ranges_complete: false` with the ranges that the entry does state.

Files: `site/content_model.py`, `tools/check_run.py`, `tools/claim_ledger.py`,
`tools/lookup.py`, `tools/test_check_run.py`, `site/test_build.py`,
`docs/pipeline.md`, `prompts/entry-template.md` and the prompts.

### Part 3: the product summary

- One new key on a product record, `summary_source`, the address of the page the
  summary rests on. The summary keeps the closing `(Publisher, YYYY-MM-DD)` of today.
  The page may be one the entry cites (today's practice) or the vendor's product
  page (Part 3). The key makes both checkable by the verifier.
- `sync_products.py` learns the key in `build_records` (`:211-220`, `:255-260`) and
  `render_block` (`:296-297`), with one more assert in the test that curated fields
  survive.
- The gate gets one function beside `check_product_sync`: the shape rule for every
  product record that has `summary_source`, and in run scope the diff rule for a
  summary this fire wrote (§ 5). It also prints, as a `note` and never a warning,
  the products of this fire's new entries that have no summary. An empty summary
  stays legal: no source, no summary.
- `claim_ledger.py`: the address into `urls` (`:846-847`), product keys from
  `affected_products[]` into the fire's keys (`:977`).
- `cm.validate_registry` stays as it is, apart from the comment at `cm:1707-1711`.
- Left out: a tool that writes the summary (the main agent's `Edit` in Phase 5 works
  today), a summary per alias or edition, any backfill.

Files: `tools/sync_products.py`, `tools/test_sync_products.py`, `tools/check_run.py`,
`tools/test_check_run.py`, `tools/claim_ledger.py`, `docs/pipeline.md` § Products,
the Phase 5 text of the prompts.

If the coordinator wants no new key at all: require that the publisher and date in
the closing citation are those of a `sources[]` record of an entry of this fire that
names the product. That checks today's practice with no change to
`sync_products.py`, and it rules out the vendor's product page unless the entry
cites it.

### Part 5: Detection items and code

The form, which is today's list convention plus the class:

````markdown
**Detection:** look back to at least 20 October 2026:

- Web server logs: requests to the template endpoint that carry PHP tags ([Vendor, 2026-12-28](https://…)).
- Process creation: shells started by the web server account ([Vendor, 2026-12-28](https://…)).
  ```sigma derived
  title: Web server account starts a shell
  status: experimental
  logsource:
    category: process_creation
  detection:
    selection:
      ParentImage|endswith: '\w3wp.exe'
    condition: selection
  ```
````

- **The part:** the label, an optional lead-in of one sentence (the period to
  search), then one list paragraph. Each item is `- <Class>: <sign>`. An entry with
  nothing to hunt leaves the line out, as today.
- **The class** comes from a new key `telemetry_classes` in `site/taxonomy.yaml`,
  which the gate and the site both load already (`cm.parse_taxonomy`, `cm:811`). The
  file holds slugs, the entry writes the words, and the gate compares
  `cm.slugify(class)`. Proposed list, twelve classes, from § 2:
  Web server logs · Application logs · Authentication logs · Audit logs · Process
  creation · File system · Registry · Configuration state · Network telemetry · Mail
  flow · Database logs · Memory.
  Crashes and restarts go under Application logs, DNS and egress under Network
  telemetry, cloud control plane and repository records under Audit logs. An
  organization's own names for them belong to the composed config of Part 5, not to
  this list.
- **Where code lives:** in a fence that hangs on its item, indented two spaces, with
  no empty line before it or inside it. At most one fence per item. Nothing in the
  frontmatter. Reasons in § 0, points 4 and 5: this is the only place that keeps code
  inside the Detection part for every reader of the body without changing the five
  splitters, and the site renders it already.
- **What a piece says about itself:** the fence line. `<format> derived` for code the
  agent wrote from behaviour a cited source states, or `<format> source
  license=<id>` for code taken over, whose source is the citation that closes its
  item. Formats in the public repo: `sigma` and `commands`. An instance adds its own
  through the detection block of its profile, which the gate reads with
  `_load_org_profile` (`cr:1106`).
- **One parser:** `detection_items(main)` in `tools/word_budget.py`, beside
  `labelled` (`wb:96`), returns `[{class, sign, code: {format, origin, license,
  text} | null}]`. The gate, `entry_record.py outline` and the site build use it, so
  `hunts.json` gets its records from the same reading. No copy in the frontmatter.
- **Words:** `wb.plain_prose` (`wb:56`) drops fenced blocks first. Code then costs no
  word in any bound, on the site's word counts too. No entry has a fence, so no
  count of today moves.
- **Gate, shape, no cut** (new `check_detection_code`, called in run scope and in
  `run_all_checks`): a fence stands only on a Detection item of the main analysis;
  no empty line inside; the fence line has a known format and origin; `source` needs
  a license and a citation on its item; no fence mark in summary, actions, immediate
  action or a changelog section; the strict indicator scan and the URL rule of § 3;
  for `sigma` the structural check of § 4. All FAIL: each is cheap to fix and a
  warning that a fire cannot clear breaks the zero warning rule.
- **"Checked":** a `sigma` block that fails the structure check fails the gate, in
  `--all` too. So every published `sigma` block has passed, and the site can label
  it "structure checked, not tested on live data" without a stored mark. Every other
  format is labelled "not checked, not tested".
- **Gate, must rule, by version:** in `check_labelled_lines` (`cr:4163`), for a new
  entry of a fire from `MATCHABLE_FROM`: the Detection part is a list, and every
  item opens with a class of the list. FAIL.
- **Citation checks and the ledger:** `cr._prose_blocks` (`cr:3144`) and
  `claim_ledger._prose_claims` (`claim_ledger.py:116`) take the text without its
  fences. The ledger adds one claim per code block, bound to the citation of its
  item, so the verifier checks every field and value against that page.
- **Updates:** § 7. Code added later is `fields: [body]` with a reader facing record.

Files: `tools/word_budget.py`, `tools/test_word_budget.py`, `tools/check_run.py`,
`tools/test_check_run.py`, `tools/claim_ledger.py`, `site/taxonomy.yaml`,
`docs/pipeline.md`, the decision record that amends 0001, and the texts listed in
§ 10 point 7. The site side (`reader_view.as_bullets`, `cut`, `_hunt_points`, which
cut and re-list Detection text and do not know a fence) is the site brief's.

### Risks

1. **Indentation is the contract.** A fence one empty line away from its item is a
   FAIL. The message has to say how to fix it, and the template needs the example.
2. **A version as a YAML number.** `42.10` read as `42.1` is silent data loss. The
   FAIL on a number is what prevents it, in the model so that the build sees it too.
3. **Indicators the gate cannot see.** A domain or a file name in a rule passes every
   regex. The verifier is the only check, so the code block must be a claim of its
   own, and the prompt has to say that literals are system names or placeholders.
4. **A fire on the old prompt during the push.** The version cut keeps its entries
   out of the must rules. A date cut would not.
5. **More claims per entry.** Ranges repeat the `affected` and `fixed` texts. Kept in
   the row's one claim they add little. As claims of their own they would add cost
   where ADR 0043 measured the most defects.
6. **Product twins.** Records with a summary are not folded by the tool. Expect a
   few more pairs for the audit.
7. **Five readers of one body.** `wb.labelled`, `reader_view.labelled_runs`,
   `cr._prose_blocks`, `cr._labelled_paragraphs` and the ledger each split on blank
   lines. The design avoids touching them. A later wish for code with empty lines
   means changing all five.
8. **`plain_prose` is shared.** The gate, `entry_record.py`, the ledger and the site
   count words with it. The change is one line and no count of today moves, but its
   test belongs in `test_word_budget.py` before anything else builds on it.

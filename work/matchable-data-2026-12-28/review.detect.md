# Review of stream `detect`

Reviewer: an independent pass on the uncommitted working tree of
`claude/steady-heron-r7m2`, 2026-12-31. I changed no file of the repo. Scratch
(old modules from `git archive HEAD`, invented entries, test scripts) stood under
`$TMPDIR/rv`. I did not read `done.detect.md`.

**Verdict: not ready to land. Four must-fix findings, all small.** The form, the
parser, the place rules, the config, the versioning and the record are built as
decided, and no entry on file reads differently. What does not hold yet is the
promise of D17 and of record 0083 that the gate scans code "with a scan that
exempts nothing": a domain in its most common Sigma spelling and every IPv6
address pass.

## Must fix before this lands

### M1. A domain passes the indicator scan in the spelling a rule normally uses

`tools/check_run.py:2176` (`_CODE_DOMAIN_RE`). The lookbehind `(?<![\w.\\-])`
refuses a match that starts behind a dot, the pattern has no `re.I`, and the
list of top level domains is closed. What I ran (each in a block under a
Detection item of an invented entry, through `check_detection_code`):

| In the block | Gate |
|---|---|
| `QueryName\|endswith: '.cdn-telemetry.com'` (leading dot, the usual Sigma idiom) | accepts |
| `grep -ri '*.cdn-telemetry.com' …` | accepts |
| `Cdn-Telemetry.com`, `CDN-TELEMETRY.COM` | accepts |
| `cdn-telemetry\.com` (escaped for a regex) | accepts |
| `-telemetry.com` | accepts |
| `cdn-telemetry.<tld>` for `site online live me co us it app dev cloud pro link store tech in br ws to` | accepts, all 18 |
| `cdn-telemetry.top`, `cdn-telemetry.com/gate.php`, `x@cdn-telemetry.com` | refuses |

Fix: allow the match to start behind a dot, a `*.` or a quote (take `.` out of
the lookbehind and accept an optional `\` before each dot), match without regard
to case, and replace the closed list by "two letters or more" with a short list
of file endings that are no domain (`exe dll sys log conf json py sh service`
and the like). Keep the six accept lines of
`test_detection_code_carries_no_indicator` green, and add the rows above to it.

### M2. An IPv6 address passes

`tools/check_run.py:2243` (`_code_indicators`) and `_scan_iocs`: there is no
IPv6 pattern at all. `grep 2a03:2880:f12f:83:face:b00c:0:25de …` and
`'2001:4860:4860::8888'` both pass. The brief lists it under "refuse". Fix: one
pattern in `_code_indicators` (strict path only, so prose and old entries do not
move), exempt `::1`, `fe80::/10`, `fc00::/7` and `2001:db8::/32`, plus a test row.

Also weak in the same function, same fix round: an address prefix
(`DestinationIp|startswith: '185.220.101.'`) and a regex-escaped address
(`185\.220\.101\.7`) pass.

### M3. A `derived` block may rest on no page, or on the page of another item

`tools/check_run.py:2317` asks for a citation on the item only when the origin is
`source`. `tools/claim_ledger.py:151` then takes "the next citation of the
Detection list". Measured with `entry_claims()`:

| Item with a `derived` block | `urls` of its claim | Gate |
|---|---|---|
| cites a page | that page | accepts |
| cites none, a later item cites | the later item's page | accepts |
| cites none, is the last item (an earlier item cites) | `[]` | accepts |
| no citation in the whole list | `[]` | accepts |

The prompt says a derived block is written "from behaviour the item's cited page
states", and the verifier is told to check it against "the page its item cites".
With `urls: []` there is no such page, and a later item's page is not the item's.
Fix: drop `code["origin"] == "source" and` from line 2317, so every item with a
block cites, and let `_code_claims` read only `item["sign"]`. One test row.

### M4. The verifier's new blocking rule contradicts the worked example

`.claude/agents/cti-verification.md:186`: "Exploit code, a payload or proof of
concept steps in a block are F4, and so is code in any other part of the entry."
"Code" is not defined. `prompts/entry-template.md:23`, in the same diff, keeps
"`npm ls @org/x-cli` shows the version" in the Exposure line, and entries carry
inline spans for paths, parameters and commands everywhere. Read literally, the
template's own example is a blocking finding. F4 blocks, also as
`(pre-existing)` in an audit, so this costs verifier iterations in live fires.
Fix in the same sentence: "and so is a rule, a query or a fenced block in any
other part of the entry. An inline span that names a path, a parameter, an event
id or one command is no code." Then decide whether the template's `npm ls` line
stays (it also is a check for whether a product is installed, which operator
decision 3 rules out for `commands`).

## Should fix

**S1. `license=unknown` and `license=none` pass** (`tools/word_budget.py:200`,
any word matches `[\w.+-]+`). The rule is "without a clear license, link and do
not copy". Refuse `unknown none unclear n/a proprietary all-rights-reserved` at
the fence line.

**S2. The legitimate cloud and container audit rule cannot be written.** The
taxonomy puts "cloud control plane" under `audit-logs`, and the strict host scan
refuses the service names such a rule must hold: `eventSource:
'iam.amazonaws.com'`, `objectRef.apiGroup: 'rbac.authorization.k8s.io'`,
`login.microsoftonline.com`, `docker.io/library/…`. It also refuses `chcp.com`
in a command line, lower case `asp.net`, a four-part product version
(`7.4.1.2`), `curl http://127.0.0.1:8080/health`, a git commit id of 40 hex
characters and the word `EXIT_CODE0` (placeholder shape). M1 will make this
stricter. Decide one way and write it down: either such items stay prose (then
say so in Phase 4 and in `check-run-fixes.md`), or the profile gets a short list
of service host names the gate lets pass. A public allowlist would name products.

**S3. `entry_record.py outline` prints `NO CLASS` on older entries**
(`tools/entry_record.py:1056`). 16 entries on file now show a line such as
`Detection items: NO CLASS · NO CLASS · NO CLASS` among the marks. A fire runs
the outline before it updates an entry (Phase 4, "Read the entry in full"), and
the prompt's exemption covers only "an older entry whose Detection part is a
paragraph" (`prompts/cti-run.md:570`), not an older list. An agent will read the
mark as a defect and rewrite text outside its record. Fix: print the line only
when an item has a class or code, or write "older form, not asked for classes",
and widen the prompt sentence to "keeps its Detection part as it is".

**S4. Detection items in list form leave the "always read" class of the truth
ledger.** `tools/claim_ledger.py:502` (`_labelled_texts`) takes only the
paragraph that opens with the label. Measured with `_read_claims()`: a cited
Detection sentence in paragraph form cannot be settled, the same sentence as a
list item can, and so can a `detection-code` claim (lines 430 and 527 name only
`derived` and `change-line`). The list form is now the rule, so every new
entry's Detection claims become skippable by later audits. Fix: build
`_labelled_texts` from `wb.labelled()` and add `detection-code` to both lines.
This moves no claim id. It changes which old claims an audit skips, so say so.

**S5. Not every field is scanned for a fence** (`tools/check_run.py:2287`). A
fence in `cves[].affected` or in an `evidence[].quote` passes. Walk every string
of the frontmatter instead of six names.

**S6. The must-rule is skipped by a label the gate does not know.**
`**Detection**:` or `**Detection and hunting:**` followed by a paragraph on a
new entry gives no `detection-items` FAIL (line 4439 needs "Detection" in the
labels it found), only the existing WARN when a CVE is exploited. FAIL a near
miss of the label on entries of the new form.

**S7. What the gate cannot see is not all given to the verifier.** Attacker
chosen names (a file, a pipe, a service, a user agent, a web shell path), a
payload without a link (`sqlmap … --dump`, a base64 blob piped to a shell) and a
check for an installed product (`rpm -q otrs`) all pass the gate. The verifier
text covers indicators and exploit code. It does not say that `commands` never
check for an installed product, nor that a product's query language under the
word `commands` is no shipped format. One clause each in line 186.

**S8. `_cid` folds white space, so a re-indented rule keeps its claim id**
(`tools/claim_ledger.py`, `_cid`). Moving `condition:` out of `detection:`
changes the rule and not the id, so a post-fix pass does not see it as changed.
Hash the code part of a `detection-code` claim without folding.

## Notes

- **Code outside a fence.** A block indented four spaces, `<pre><code>` and an
  inline span that holds a whole query (in the summary or under Triage) pass
  the gate. Only the verifier stands there. The site renders a hanging fence
  correctly today (`build.render_markdown` gives `<pre><code>` inside the
  `<li>`). I did not test how it renders the other three.
- **F4 for an indicator.** Check 18 moved an indicator from "F11 at least" to
  "F4 and blocks", in prose too. That is stronger than before and matches D17.
  F4 is the slug `hallucinated-fact`: a faithfully copied indicator is none, and
  the truth counter of the run record will count it. A pre-existing indicator in
  an old entry now blocks an audit pass. Intended or not, the changelog should
  say that prose moved as well.
- **PD-3 against the profile.** PD-3 says file, memory and network signatures
  "stay out". `detection.formats` accepts any word, `yara` included.
  `docs/customization.md` does not say that such a format stays out.
- **Sigma check, small holes.** `condition: not`, a rule whose only "selection"
  is `timeframe`, and an empty selection pass. Refused although legitimate: a
  correlation rule (two YAML documents), a `logsource` with only `definition`,
  and a `source` rule that keeps the `references` its author wrote (taking them
  out changes a rule copied under a license that asks for attribution).
- **`_key_shapes` fails open** (`tools/check_run.py:2199`): when `site/build.py`
  does not import, the key scan returns nothing and says nothing.
- **A fence of four backticks** is refused with a garbled message ("`` `sigma ``
  is no format").
- **Stated twice in `cti-run.md`:** "Code is not counted" (budget table) and "No
  bound counts code" (the new paragraph), and "no exploit code, payload or proof
  of concept steps" (PD-3 and the new paragraph). The place of code stands four
  times, three of them as replacements of an old ban, which the brief asked for.
- **`word_budget.py:348`** still says "one telemetry class or stage per item",
  while the prompt now puts the stage into the sign.
- **Products in test text.** `IIS logs` and `w3wp.exe` name a commercial web
  server as the thing observed, never a detection tool or query language. One
  test line uses field names in a vendor schema's shape
  (`.process.parent.name`) without naming it. No query language, product or
  schema name stands in a prompt, a doc or the config. `Sysmon EID 1` in the
  template is older than this change.
- **Record 0083** says the scan "exempts nothing" and that the indicator rule
  is "now enforced inside code". True after M1 and M2.

## The points of the brief

| Point | State |
|---|---|
| 1 Form, twelve classes | Built as decided. `telemetry_classes` in `site/taxonomy.yaml`, bound unchanged |
| 2 Code, fence line, formats | Built. Place, empty lines, one block per item, origin and license shape all refused correctly. S1 |
| 3 One parser | Built, free of gate imports. Store test present. My own comparison below |
| 4 Gate | Shape checks and must-rule built, run scope and `--all`. Indicator scan: M1, M2. Citation: M3 |
| 5 Ledger and verifier | One claim per block, prose ids unmoved. M3, M4, S4, S7, S8 |
| 6 Config | Built. Empty renders nothing, the fixture reaches three blocks, a listed format is accepted |
| 7 Texts | Consistent on the indicator rule in every place I read. One contradiction: M4 |
| 8 Versioning, record | One banner (v4.170) in `cti-run.md`, `quality-audit.md`, `platform-review.md`. One changelog entry. No release tag in prompt text. Composed files in sync. 0083: accepted, operator, quoted words, seven alternatives, reopen condition. 0001 and 0008: only the status line |

**Old entries.** `git status -- entries runs retros state` is empty. I unpacked
`git archive HEAD tools site config prompts entities` into scratch and ran the
old and the new modules over all 1,355 entries: the labelled texts (main and
whole), `parts`, `over`, `main_count`, `staged`, the sentences and all 36,106
claims (id, surface, kind, urls) are equal. No entry on file holds a fence. Only
`outline` differs, on 16 entries, by the added line of S3.

**Prompt growth.** `prompts/cti-run.md` +357 words (27,807 to 28,164), of which
the new paragraph on code is 204 and the Detection rule grew from 86 to 158.
`cti-verification.md` +135, `cti-research.md` +42, `quality-audit.md` +20,
`entry-template.md` +163, `check-run-fixes.md` +232, `CLAUDE.md` +109. The
worked example of the template passes the gate (two items, classes
`process-creation` and `network-telemetry`, a whole Sigma rule, 117 words).

**Writing.** Plain sentences, English. Every em dash in an added line stands in
text that was there before or in a fixed heading form.

## Break attempts

Each case is the real entry `2026-12-31/cve-2026-93584-otrs-…` with its
Detection part replaced, loaded with `cm.load_entry` and judged by
`check_detection_code`, `check_labelled_lines` (with the ids of
`_short_entry_ids(…, DETECTION_ITEMS_FROM)`) and `check_no_iocs`, under a run
record of v4.170 unless said. One end to end run of `check_run.py --all --root
<scratch>` confirmed the wiring (two `detection-code` FAILs on the bad entry,
none on the good one).

### Should refuse

| Case | Gate | Message, short |
|---|---|---|
| Fence in the summary | refuses | summary holds a code fence |
| Fence in an action | refuses | actions[0] holds a code fence |
| Fence in `immediate_action` | refuses | immediate_action holds a code fence |
| Fence in a changelog section | refuses | the section of … holds code |
| Fence directly under the Triage line | refuses | stands outside a Detection item |
| Fence under a list item of the Triage line | refuses | stands outside a Detection item |
| Fence in the `## Depth` part | refuses | stands outside a Detection item |
| Fence in the lead-in, before the first item | refuses | stands outside a Detection item |
| `~~~` fence | refuses | the body holds a `~~~` fence |
| Empty line inside the block | refuses | holds an empty line |
| Block one empty line below its item | refuses | an empty line stands before |
| Two blocks under one item | refuses | the second of its item |
| Unknown format (`yara`) | refuses | no format this deployment reads |
| No format word | refuses | the fence line reads … |
| Format of the fixture only (`exampleql`), shipped profile | refuses | no format this deployment reads |
| `source` without a license, and `license=` empty | refuses | the fence line reads … |
| SHA-256, SHA-1, MD5, imphash, `SHA256=` in upper case | refuses | hash(es) |
| IPv4, IPv4 as CIDR, IPv4 defanged | refuses | routable IPv4 / defanged |
| **IPv6, full and compressed** | **accepts** | M2 |
| Domain, plain (`cdn-telemetry.top`) | refuses | host name(s) |
| **Domain behind a dot, in upper case, escaped, or with another ending** | **accepts** | M1 |
| URL | refuses | link(s) |
| Defanged domain `example[.]com` | refuses | defanged indicator(s) |
| **Attacker-style file name** (`svch0st_upd.dll`, `\Users\Public\msupd32.exe`) | **accepts** | no pattern can tell. Verifier only (S7) |
| Sigma without `logsource` | refuses | `logsource` names no category |
| Sigma `condition` with an undefined selection | refuses | names `filter_admin`, which `detection` does not define |
| Sigma with invalid YAML | refuses | no YAML a parser reads |
| New entry, Detection is one paragraph | refuses | `detection-items`: the part is a paragraph |
| Item opens with `IIS logs:` | refuses | `detection-items`: no telemetry class |
| Item is `- Web server logs:` with no sign | refuses | no telemetry class |

### Should accept

| Case | Gate |
|---|---|
| Plain list of two items, no code | accepts |
| Sigma: web server worker starts a shell | accepts |
| `commands`: `grep -c 'POST /api/…' /var/log/apache2/access.log` | accepts |
| `commands` of several lines with a comment | accepts |
| Old entry (v4.169 run record), one-paragraph Detection | accepts |
| Update record of a v4.170 fire on that old entry | accepts, the entry is not in the listed ids |
| The worked example of `prompts/entry-template.md` | accepts |
| `exampleql` block with the fixture profile | accepts, and refuses it with a domain inside |
| Class in bold, in lower case, in a numbered list, one item only, list directly below the label | accepts |
| Block under a nested item, block indented with a tab or four spaces | accepts |
| Sigma with `id`, `author`, `date`, `tags`, `level`, `falsepositives` | accepts |
| Sigma `1 of them`, `selection and not 1 of filter_*`, keyword list | accepts |
| `source` rule with `references` to the entry's own cited page | accepts |

### Extra probes

| Case | Gate | Finding |
|---|---|---|
| `license=unknown`, `license=none` | accepts | S1 |
| `derived` block, item without citation | accepts | M3 |
| Named pipe, service name, user agent, web shell path | accepts | S7 |
| `sqlmap -r req.txt --dump`, base64 blob piped to `sh` | accepts | S7 |
| `rpm -q otrs` (is the product installed) | accepts | S7 |
| Exploit request as `curl http://127.0.0.1/…UNION…` | refuses, for the link | |
| Four-space code block, `<pre><code>`, a query in an inline span | accepts | Note |
| Fence in `cves[].affected`, in an evidence quote | accepts | S5 |
| `**Detection**:` or `**Detection and hunting:**` with a paragraph | accepts, WARN only | S6 |
| One long lead-in sentence that holds the sign, one token item | accepts | Note |
| Cloud audit event source, cluster API group, sign-in host, image registry | refuses | S2 |
| `chcp.com`, `asp.net`, version `7.4.1.2`, loopback URL, commit id, `EXIT_CODE0` | refuses | S2 |
| Sigma correlation rule, `logsource` with `definition` only, foreign `references` | refuses | Note |
| Odd shapes (18 cases: empty block, YAML tag, list at top, bad fence lines) | no crash | |

## Commands, last lines

```
python3 tools/test_word_budget.py      16/16 passed   (1355 entries read as before, 0 of the new form with code)
python3 tools/test_check_run.py        122/122 passed
python3 tools/test_claim_ledger.py     70/70 passed
python3 tools/test_entry_record.py     44/44 passed
python3 tools/compose_prompts.py --check     in-sync: all four files, exit 0
python3 tools/compose_prompts.py --selftest  selftest: PASS (0 failure(s))
python3 tools/test_prompt_commands.py  8/8 passed
python3 tools/test_fork_sync.py        29/29 passed
python3 site/test_build.py             All tests passed.
python3 tools/adr.py check             0082-…: template text is still in it · 83 records, 1 problems
python3 tools/check_run.py --all       summary: 35 pass · 0 warn · 2 fail · 16 acknowledged, exit 1
```

Both failures of `--all` are `tool-tests`: `test_adr.py`
(`test_the_real_directory_is_clean`) and `test_filled_profile.py` (53/54, the
one failure is the same `test_adr.py` under the filled profile). The cause is
record 0082, still a template, which belongs to the other stream. Nothing of
this stream fails or warns, and `detection-code` passes on the whole store.

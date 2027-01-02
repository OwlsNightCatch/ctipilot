# Triage C: verification and composition lessons

Line numbers of old files are in the first column as `l.N`. Evidence paths are relative to the repository root. `cti-run` stands for `prompts/cti-run.md`. Notes: VL = `memory/verification-lessons.md`, CL = `memory/composition-lessons.md`, RP = `memory/revised-pages.md`, VT = `memory/csaf-msrc-transcription.md`, KEV = `memory/kev-additions-read-the-cve-record.md`.

## verification-lessons.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| l.11 Iteration 1 finds content defects, 3+ almost only citation metadata (2026-08-02 count) | legacy | One-off measurement from before a tool set each pass's scope (cti-run:805 "The tool decides the scope") | none |
| l.11 Aim late iterations at per-clause citation labels | legacy | cti-run:805 "never narrow or re-shard by hand", docs/adr/0024 | none |
| l.11 Re-derive counts and dates of the notes from the structured block | elsewhere | cti-run:862 "the notes state no count the facts line does not give" | none |
| l.12 Leave one iteration unframed | elsewhere | cti-run:811 "A confirmation after a CLEAN is told nothing else" | none |
| l.12 After NEEDS_FIXES give the deltas, a confirmation gets nothing | elsewhere | cti-run:811 | none |
| l.13 Aim one iteration at the structured blocks | elsewhere | cti-run:792 claims include "`cves[]` records", agents/cti-verification.md:124 "Frontmatter agrees with the body" | none |
| l.14 Budget two iterations for CLEAN | elsewhere | cti-run:788 "two consecutive iterations both CLEAN" | none |
| l.18 False findings at a material rate, most on non-English text (2026-08-05, 2026-08-06) | keep | The rate stands nowhere (the rule itself: cti-run:831) | VL |
| l.19 Re-test a finding against a fresh read before applying | elsewhere | cti-run:831 "re-read the cited passage yourself" | none |
| l.19 `grep -F` on `work/<run-id>/src/` | legacy | The cache is read by `fetch_source.py --grep … cached <URL>` (cti-run:831) | none |
| l.19 Findings that only add a caveat get accepted and inject claims | keep | cti-run:831 covers only a finding that "reverses, removes or weakens" | VL |
| l.20 Record rebuttals, count them in the residual | elsewhere | cti-run:847 "applied\|declined\|partial … or the rebuttal passage", cti-run:856 | none |
| l.20 "No action recommended" is not a ruling | elsewhere | cti-run:833 "Decide every finding first", cti-run:829 "it still gets a decision" | none |
| l.21 Do not grow reflexively sceptical (2026-08-07, 26 findings) | keep | none | VL |
| l.22 A generation-pattern hunt rule is not an indicator list | keep | Nowhere. See unsure 1 | CL |
| l.26 Inverted claims: grep control names and privilege levels | keep | none | CL |
| l.26 Version strings and numbers must be on the page | elsewhere | cti-run:518 `citation-tokens` "dates, versions and scores in a clause appear on its cited page", cti-run:517 | none |
| l.30 Every structured value needs a source | elsewhere | cti-run:55 (KEV membership), cti-run:654, cti-run:197, agents/cti-verification.md:124 | none |
| l.34 Verify quotes on the page, not in the findings | elsewhere | cti-run:518, check `quote-literal` | none |
| l.34 Strip tags to the empty string | elsewhere | cti-run:518 "Strip tags without inserting whitespace" | none |
| l.35 NBSP, PDF breaks: short spans or paraphrase | elsewhere | cti-run:518 "keep the source's own characters", "shorten it to the fragment that hits" | none |
| l.36 Full-sweep method over `src-*` | elsewhere | check `quote-literal`, `--page-checks-since` (tools/check_run.py:8943) | none |
| l.37 The gate runs the sweep | elsewhere | cti-run:518, prompts/quality-audit.md:99 | none |
| l.37 It compares letters and digits, so punctuation and NBSP pass | elsewhere | tools/check_run.py:3389 `_quote_skeleton` "immune to … non-breaking spaces" | none |
| l.37 Punctuation fidelity stays the verifier's job | legacy | agents/cti-verification.md:126 sends quote effort to the quotes the gate could not read | none |
| l.37 Measurement over 83 entries | legacy | One-off. The gate keeps its own measurement in `run_page_checks` (tools/check_run.py:8943) | none |
| l.37 A page edited after publication: judge, never auto-correct | elsewhere | prompts/quality-audit.md:99 "the pass decides it" | none |
| l.41 A lifted sentence needs its `sources[]` record | keep | none | CL |
| l.42 Partial remediation: grep the fact everywhere | elsewhere | cti-run:842 "every surface that restates the text" | none |
| l.43 Re-derive numerals and absolutes | elsewhere | cti-run:517 "Recompute every derived value", cti-run:531 | none |
| l.44 One citation per clause | elsewhere | cti-run:516 | none |
| l.44 A CERT relay carries less than the vendor bulletin | elsewhere | cti-run:112 "vendor advisory > national CERT", cti-run:516 | none |
| l.44 A slug is not a dateline | elsewhere | cti-run:524, check `source-date` | none |
| l.44 Vendor blogs change in place, re-fetch before re-quoting | elsewhere | cti-run:591 | none |
| l.44 Blog and PDF: which one carries the clause | elsewhere | prompts/check-run-fixes.md:100 "such as the PDF behind a landing page" | none |
| l.45 Drop rather than half-source | elsewhere | cti-run:516 "A clause with no row is cut", cti-run:860 | none |
| l.49 A recap post is not the primary | keep | none | CL |
| l.53 Verify each fix against the source in the same pass | elsewhere | cti-run:835 "its new text is swept before the re-spawn", cti-run:845 | none |
| l.57 Gate passes a plain attacker domain, legitimate infrastructure may be named | keep | cti-run:59 bans attacker domains, the allowance and the gate gap stand nowhere (`_scan_iocs` has no domain pattern, tools/check_run.py:2033) | CL |
| l.61 A quote that no longer matches is usually news | keep | prompts/quality-audit.md:99 says "noted and left", see unsure 4 | RP |
| l.61 A record updates its section, the top keeps the old state | elsewhere | cti-run:593 "rewrite each where it stands" | none |
| l.65 Grep the whole entry for undated status words before the first spawn | keep | Rule at cti-run:593, no word list. `status-as-of` reads only fire-written text | RP |
| l.65 Scan script in `work/2026-09-29T2134Z-audit/`, scratchpad sweep | legacy | Folder gone (docs/adr/0077), scratchpad barred (agents/cti-research.md:43) | none |
| l.68 Body quotes mirror evidence quotes | elsewhere | cti-run:518 "every quoted string in the body" | none |
| l.69 `textwrap` with `break_on_hyphens=False` | legacy | `fold()` splits on spaces only (tools/entry_record.py:109) and the tool writes records (cti-run:602) | none |
| l.70 A fix at the cap is unverified, say so, never lower the residual | elsewhere | prompts/quality-audit.md:101 `run_summary.py --unconfirmed-since` names unread claims, cti-run:856 | none |
| l.74 Silently revised page: "as read on <date>", history proves nothing | keep | cti-run:527 covers dating only | RP |
| l.74 Relays repeat the earlier text, attribute each clause | keep | merged with the row above | RP |
| l.74 `quote-literal` re-runs only new quotes | keep | tools/check_run.py:3688 skips committed quotes | RP |
| l.78 The reader's "Published Time" can be the build time | keep | none | RP |
| l.83 A revised CERT alert: replace quotes, rewrite title, Detection, takeaway | elsewhere | cti-run:591 "rewrites the older wording where it stands" (kept quotes: the `quote-literal` row above) | none |
| l.84 Three repeat shapes, fix the whole class | elsewhere | cti-run:860 "A finding is one instance of its class", cti-run:526, 532, 837 | none |
| l.85 A run note "carried in the entries" is checked | elsewhere | cti-run:840 | none |
| l.86 Slice edits are unsafe, assert one match | elsewhere | cti-run:615 "not in the entry, or occurs twice, stops the batch" | none |
| l.87 Lost spawn: re-spawn and ignore partial files | legacy | cti-run:805 "It keeps the rows on disk and answers the rest" | none |
| l.88 Pair findings in file order | elsewhere | cti-run:821 "numbered as `ingest` and `remediation.iter<N>.txt` number them" | none |
| l.92 Newer entries have a bound per part, citations free | elsewhere | check `word-budget` | none |
| l.92 550-word cap counts link text on older entries | elsewhere | check `entry-shape` (tools/check_run.py:7604) | none |
| l.93 Evidence publisher must match a source publisher | elsewhere | check `evidence-binding` (tools/check_run.py:4637, substring either way, not "near-exact") | none |
| l.94 A living page is one `sources[]` record, "updated through" | legacy | tools/check_run.py:7684 "one sources[] record per version", cti-run:524 publication date | none |
| l.95 A decline is re-opened once the field is edited, rewrite `sourcing_note` | elsewhere | cti-run:451 "at most two plain sentences", prompts/check-run-fixes.md:78 | none |
| l.96 Slug cap 60, name the file first | elsewhere | cti-run:541 | none |
| l.100 A page can retract, re-read and grep sibling entries | keep | cti-run:591 covers only the primary and the cited pages of this update | RP |
| l.100 A retraction is an update, sweep removes claim and techniques | elsewhere | cti-run:592 "exploitation-status change", cti-run:593 | none |
| l.101 Run-record list indentation, SafeDumper | legacy | `tools/run_record.py` writes it (prompts/check-run-fixes.md:36 "Generate it, never type it") | none |
| l.102 Product blog only with `content_scope: general-news` | elsewhere | cti-run:736 names the fix, `tools/source_health.py:922` flags `needs-content-fix` | none |
| l.106 Stamp `at` from the clock, never plan ahead | elsewhere | cti-run:544, cti-run:613, check `entry-future-timestamp` | none |
| l.106 A later edit citing a newer fact needs a later `at` | keep | `amend` has no `--at`, see unsure 2 | CL |
| l.107 A tally needs its own citation | elsewhere | cti-run:517 "counted on the page's own list", cti-run:516 | none |
| l.107 A listing index may be cited for the listing | legacy | AGENTS.md:81 "NEVER cite a homepage, listing index" | none |
| l.108 Pay for added words, "Removed from the text:" | legacy | docs/adr/0066, cti-run:592 "No record shortens a published entry for its length" | none |
| l.109 Re-read vendor timelines before the commit | keep | none | RP |
| l.110 Status-page permalink, no anchored URL on a 403 page | keep | none | CL |
| l.111 Adversarial wording pass before the first spawn | elsewhere | cti-run:517, 531, 807 | none |
| l.115 "is replaced" proves nothing, grep | elsewhere | cti-run:593, cti-run:604 | none |
| l.116 Vendor revisions unseen for months (Broadcom) | elsewhere | `tools/revision_watch.py` reads cited advisories, its bound at prompts/quality-audit.md:166 | none |
| l.116 Microsoft revisions never reach a feed | legacy | `fetch_source.py msrc recent --feed` lists released or revised CVEs, `msrc triage --since` filters on the revision date | none |
| l.117 Internal record at most about 12 words | elsewhere | check `changelog-fields` (tools/check_run.py:7332) | none |
| l.118 Versions look like IPv4, cue word within 80 characters | elsewhere | check `ioc-scan` (tools/check_run.py:2033), prompts/check-run-fixes.md:81. See unsure 3 | none |
| l.119 `gate.log` | elsewhere | cti-run:776 | none |
| l.123 An old source can die, fetch it when re-citing | elsewhere | cti-run:591 "re-read each sentence they support", prompts/quality-audit.md:166 `gone` rows | none |
| l.123 AFP text survives on syndication hosts | keep | none | RP |
| l.123 github.com readable only through the fetch tool | legacy | agents/cti-research.md:113 "a GitHub advisory page itself reads with `extract`" | none |
| l.124 Older entries: words on link text, warn on growth | elsewhere | check `entry-shape` (tools/check_run.py:7604) | none |
| l.125 Unsupported strengtheners, state both accounts | elsewhere | cti-run:531, cti-run:63 | none |
| l.126 Strict YAML wants indented list items | elsewhere | check `run-parse`, prompts/check-run-fixes.md:9 | none |
| l.127 `extract` falls to the reader on ENISA EUVD | legacy | `extract` reads EUVD from its API (cti-run:535) | none |
| l.127 CNA record by API, GitHub citing through the fetch tool | legacy | `cve-record` recipe and `extract` (agents/cti-research.md:113) | none |
| l.128 Script-built run record: wrapped scalars | legacy | `tools/run_record.py` | none |
| l.128 `bridge:` prefix in `attempted_methods` | elsewhere | prompts/check-run-fixes.md:82 | none |
| l.128 Slug 60, two roles, no future stamp | elsewhere | cti-run:541, 542, 544 | none |
| l.128 Product only in `affected_products[]` | elsewhere | agents/cti-verification.md:124 "A `product:` key is no finding when …" | none |
| l.129 A cut can sever a citation | elsewhere | cti-run:837 | none |
| l.133 `discovered_at` from the real creation time | elsewhere | cti-run:544 | none |
| l.134 Slug pattern, fix registry `relations[].source` on rename | elsewhere | cti-run:541, check `registry-relations` | none |
| l.135 Do not subtract earlier attempts from a rotation slice | legacy | `tools/plan_sweep.py:42` builds slices, "oldest rotation cursor first" | none |
| l.136 A hedge must survive in title, headline, summary | elsewhere | cti-run:532 | none |
| l.137 Lookback items already dropped, check the drop lines | elsewhere | agents/cti-research.md:63, cti-run:306 | none |
| l.141 Out-of-slice check moved the cursor | legacy | Fixed (cti-run:444 "never counts as attempted") | none |
| l.142 `entry-shape` warns on an uncited added source | elsewhere | tools/check_run.py:7646 | none |
| l.143 `''` for apostrophes, re-parse | elsewhere | check `frontmatter-yaml` (tools/check_run.py:6917) | none |
| l.144 Internal records about 12 words | elsewhere | check `changelog-fields` | none |
| l.145 Check figure captions before "the text does not say" | elsewhere | agents/cti-verification.md:65 "grep it before any finding that says the page lacks something" | none |
| l.146 Date check maps a URL to the last record | legacy | tools/check_run.py:7684 accepts any record's date | none |
| l.147 Read a relayed bulletin at its origin | elsewhere | cti-run:112 "Trace to the most primary source" | none |
| l.148 Grep the whole entry for a superseded fact | elsewhere | cti-run:593, cti-run:842 | none |
| l.149 Re-read the vendor listing for newer builds | keep | none | RP |
| l.149 A reboot instruction belongs to its release only | elsewhere | cti-run:532 | none |
| l.150 Summaries state the development, never the edit | elsewhere | cti-run:604 | none |
| l.151 Audit loop of 7 iterations, quarter sample | legacy | The sample is now a tenth (tools/claim_ledger.py:289), each pass has an exact scope (cti-run:792) | none |

## composition-traps-2026-11-25.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| 550-word bound counts link text | elsewhere | check `entry-shape` (tools/check_run.py:7604) | none |
| A rewrite must cut as many words as it adds | legacy | docs/adr/0066, cti-run:592 | none |
| Cite once per paragraph | legacy | Citations cost no words under `word-budget`, cti-run:837 puts each citation on its clause | none |
| Re-point a citation to the page that carries the fact | elsewhere | cti-run:515, 516 | none |
| Parallel deep reads share a scratchpad | elsewhere | agents/cti-research.md:43 | none |
| An update drops detail the summary still claims | elsewhere | cti-run:519 "a claim cut from there leaves them too" | none |
| A title overstates (open pull request) | elsewhere | cti-run:533, 531 | none |
| A second entry carries the same action | elsewhere | cti-run:629 "Never repeat an action another in-window entry carries" | none |

## csaf-msrc-transcription.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| Affected, fixed, patch timing from structured fields | elsewhere | cti-run:453 | none |
| CSAF `product_status` lists, not the product tree | elsewhere | cti-run:453 "CSAF `product_status` and `remediations[].vendor_fix`" | none |
| Never "no fix" without reading `remediations` | elsewhere | cti-run:453 "\"not stated\" when the CSAF names the fix is a defect", cti-run:454 | none |
| MSRC `revisions[]`: a later CVE date, an earlier patch | keep | none | VT |
| MSRC `vectorString`, `exploited` | elsewhere | `msrc cve` prints both (tools/fetch_source.py:6155) | none |
| Red Hat: the sibling field is the verdict | keep | none | VT |
| CNA, ADP and NVD metrics are different owners | elsewhere | agents/cti-verification.md:98, cti-run:535, check `blocked-source` | none |
| `cna.metrics: null` with an ADP score: CNA never scored | elsewhere | agents/cti-verification.md:98 "CISA's ADP score where the CNA gave none" | none |
| A discloser's CNA column may not be the CNA's | elsewhere | cti-run:453 "Where a discloser's score differs from the CNA's" | none |
| `cvss` holds the base score | elsewhere | cti-run:535 | none |
| A displayed score may be temporal | keep | none | VT |
| CVSS 4.0 beside 3.1 is parallel | keep | none | VT |
| Never rank scores across versions | keep | docs/pipeline.md:1320 covers only the rows of the CVE stream | VT |
| Number in `cvss`, reconciliation in `sourcing_note` | elsewhere | cti-run:453, cti-run:535 | none |
| OSV 404 on ecosystem-less products | keep | none | VT |
| `epss` is a probability, `cve-epss` enforces it | elsewhere | docs/pipeline.md:174, check `cve-epss` | none |
| EUVD renders EPSS as a percentage | keep | tools/fetch_source.py:2866 prints it raw | VT |
| `epss` field, not `percentile`, no suffix | elsewhere | prompts/check-run-fixes.md:28 | none |
| A correction keeps the entry's as-of value | keep | none | VT |
| History of the undefined unit | legacy | The unit is defined (docs/pipeline.md:174) | none |

## kev-additions-read-the-cve-record.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| 2026-10-28 PolyShell: detail sat in the record's references | keep | supports the rule below | KEV |
| For each KEV row read the references and search before a drop | keep | none | KEV |
| Never cite the CVE record or NVD | elsewhere | cti-run:529, AGENTS.md:81 | none |
| A difference seen only there goes to `sourcing_note` | elsewhere | cti-run:453 | none |
| The date check covers only new text, never re-date older cites | elsewhere | tools/check_run.py:7699 "this fire's sections", cti-run:593 "An earlier dated section records its date" | none |
| A global replace hits earlier sections | elsewhere | cti-run:615 | none |
| A moving count is better stated without a count | elsewhere | cti-run:527 dates the state | none |

## dedup-store-wide-cve-index.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| 14 days is a floor, new entry on a covered CVE fails | elsewhere | AGENTS.md:66, cti-run:80, check `dedup` | none |
| `coverage_lookup.py check --file` for every candidate | elsewhere | cti-run:446 | none |
| Read the covered entry's body, not only the status | keep | cti-run:114 names "status and summary" only, see unsure 5 | KEV |
| 2026-08-08 example of two flipped items | legacy | One-off count | none |

## classification-policy.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| One rating, `org_triage` only with a scheme | elsewhere | cti-run:134, cti-run:162, AGENTS.md:72 | none |
| Version-gated enforcement, `store-ratings` sweep | elsewhere | check `store-ratings` (tools/check_run.py:5699) | none |
| Rendered blocks are never hand-edited | elsewhere | AGENTS.md:73 | none |
| A same-day press write-up is no second source | elsewhere | prompts/verification.md:9, cti-run:197 | none |
| What does count as a second source (three examples) | keep | none | CL |

## Old file to new file

- `verification-lessons.md` -> `memory/verification-lessons.md`, `memory/composition-lessons.md`, `memory/revised-pages.md`
- `composition-traps-2026-11-25.md` -> dropped whole
- `csaf-msrc-transcription.md` -> `memory/csaf-msrc-transcription.md`
- `kev-additions-read-the-cve-record.md` -> `memory/kev-additions-read-the-cve-record.md`
- `dedup-store-wide-cve-index.md` -> file dropped, one statement moved to `memory/kev-additions-read-the-cve-record.md`
- `classification-policy.md` -> file dropped, one statement moved to `memory/composition-lessons.md`

## Unsure

1. Generation-pattern lesson (CL) sits close to PD-3 (cti-run:59 "no signature that matches one", docs/adr/0083). The note limits it to behaviour in words. The session may drop it instead.
2. "A later edit needs a later `at`" (CL): `entry_record.py amend` keeps the stamp and has no `--at`, so the only way is a hand edit of the fire's own unpublished record.
3. Prompt wording, not memory: cti-run:545 says the IOC scan exempts a four-part version "only" through a `cves[]` row, but tools/check_run.py also exempts by a version cue word nearby, and prompts/check-run-fixes.md:81 says so.
4. RP says to read a revised page for news. prompts/quality-audit.md:99 says such a page "is noted and left". Compatible, but the prompt does not say to look for news.
5. "Read the covered entry's body" goes a step past PD-13 (cti-run:114, "status and summary").
6. Tool gap: `cve-record` prints the CNA's references only (tools/fetch_source.py:4027), so the CISA-ADP links that carried the PolyShell story are not shown. The KEV note says to read the raw record.
7. Nobody checks punctuation fidelity on quotes the gate could read (l.37 row marked legacy).
8. Overlap with other groups' notes: `memory/verifier-loop-convergence.md` and VL are both about the loop and could be one note. `memory/source-records.md` has a `general-news` rule for tabloid and wire feeds.
9. `memory/MEMORY.md` does not list the five notes of this group yet: `python3 tools/memory.py index`. Their front matter passes `python3 tools/memory.py check`.

# Review of stream `entry-facts` (commit `7319f8aa2`, v4.172)

Reviewer: independent pass, 2026-12-31. I did not read `done.entry-facts.md`. I changed no file of the repo
but this report. Line numbers are those of the commit. During the review another agent put uncommitted edits
into `tools/check_run.py` and `tools/test_check_run.py` (the build stops of the detection stream), so every
comparison below ran on the committed files of `7319f8aa2` and of its parent, exported into scratch.

**Verdict: not ready to land. Four must-fix findings, none of them large.** The part the brief called the
hardest holds: nothing on file moves. The gaps are in what the new data will be worth from the first fire on.

## What holds

- **Only from now on, proven over the whole store.** Tools of the parent commit against the tools of the
  commit, both on this tree's store (1,358 entries, 277 run ids):
  - `check_run.py --all --no-build-tests --no-link-check --verbose`: both exit 0. The only difference is one
    new line, `PASS product-summary: 0 product summaries with a source, each in form` (36 to 37 pass, 3 warn,
    0 fail, 16 acknowledged on both sides. The 3 warnings are the two skipped test suites and main's own
    duration warning of the audit run 2026-12-27T1406Z).
  - `check_run.py <run-id> --fast --verbose` for the six latest runs (2026-12-26 to 2026-12-31, one audit):
    same exit code, same warnings and failures. New lines only: `PASS structured-versions: no new entry of
    this fire owes structured versions`, the `product-summary` PASS and its NOTE. The two failures are on
    both sides (`prompt-version` v4.169 against CHANGELOG v4.172 on the latest fire, `dedup` on 2026-12-26).
  - Claim ledger, `claim_ledger.build()` for every run id, without a base and with `work/<run>/base.sha`
    where it exists (16 runs): 81,210 claims, the two dumps are byte-identical (id, entry, surface, kind,
    text, urls).
  - `entry_record.outline()`, `lookup.record()` (what `--json` prints) and `content_model.validate_entry()`
    for all 1,358 entries, and `validate_registry()`: byte-identical dumps, no schema error, no outline with
    a "Structured versions" line.
- **What decides "new".** One constant in the gate (`STRUCTURED_VERSIONS_FROM`, `tools/check_run.py:2608`),
  one in the tool (`RANGES_SINCE`, `tools/entry_record.py:1052`), held in step by
  `tools/test_check_run.py:3350`. The ledger needs none: the keys join a claim only where the row has them.
  An update of an older entry is never asked for the keys, and `entry_record.py` and the gate refuse them
  there.
- **Shape (D10).** In `site/content_model.py:1346` (`range_defects`, part of `validate_entry`), so the build
  sees it. I ran 58 cases through the parser and the check: a YAML number FAILs (`42.10`, `1.0`, `010`, `41`,
  `-1`, `true`, `null`, `~`, a bare `introduced: 0`), both ends FAIL, `ranges_complete: true` without a range
  FAILs, a product that is none of `affected_products[]` FAILs (another case or a longer name too), a missing
  key of the three FAILs, a look-alike key FAILs.
- **Version strings.** 86 real strings from `cves[].affected` and `.fixed` of the entries and from the titles
  of `state/cves/` rows: none FAILs (table below).
- **Product summaries.** No record on file fails or warns (6 summaries, none with `summary_source`). A summary
  a fire writes without `summary_source` FAILs, a non-http address FAILs, 36 words FAIL. `sync_products.py`
  on a scratch copy of the registry keeps `summary_source` through two syncs (the parent's tool drops it).
  The ledger gives the summary of a product of a new entry to the verifier with its page.
- **Prompts.** Banner v4.172 in the four bannered prompts, `compose_prompts.py --check` in sync, no release
  tag in prompt text, the changelog entry names each text it replaces or extends. The run prompt grew by 421
  words (28,266 to 28,687), `cti-research.md` by 309, `cti-verification.md` by 225, `entry-template.md` by
  83, `computed-advisory.md` by 53, `rule-admitted.md` by 38, `quality-audit.md` by 32.
- **Rules of the task.** No presence check, no TLP, no key renamed or removed, no vendor schema or query
  language. The commit touches nothing under `entries/`, `runs/`, `retros/`, `state/` or
  `entities/registry.yaml`.

## Must fix before this lands

### M1. A fire can backfill or rewrite any product summary, and the verifier never sees it

`tools/check_run.py:2705` and `tools/claim_ledger.py:879`.

What I did: a scratch git store with three products. A new entry of the fire names `New Server`. `Old Gateway`
has a summary on file, `Old Tool` has none, and only older entries name them. The "fire" rewrote the summary
of `Old Gateway` (with the word "leading") and gave `Old Tool` a summary, each with a `summary_source`. Result
of `check_product_summaries(..., run_id=..., new_entries=...)`: no FAIL, no WARN. Result of
`claim_ledger.build(run, base)`: no `registry` claim at all.

Why: the gate's run rule only asks a changed summary for `summary_source`. It does not ask whether the record
had a summary, nor whether a new entry of this fire names the product. The ledger binds a registry claim to
an entry of the fire that holds the key, and a product key is only added for new entries, so a product that
no new entry names has no owner and stays out. "No backfill, only a product of a new entry, only a record
without a summary" stands in the prompt alone, and what breaks it is published on the entity page unverified.

Fix: in run scope FAIL a product summary that differs from the fire's base unless the base summary was empty
and the product resolves from `affected_products[]` of one of this fire's new entries. Decide in one sentence
whether an audit may correct a sourced summary, and if so bind that claim to an entry that names the product
so that a pass reads it. One test with the three products above.

### M2. An unquoted version loses its zero in the worker's file, before the gate can see it

`tools/findings_close.py:168` and `:281`, `tools/findings_digest.py:291` and `:296`.

What I did: a findings file with a `cve_table` row `affected_ranges: [{ product: "Widget Server", introduced:
0, fixed: 5.10 }]`, `fixed_versions: [5.10, 2026-12-05]`. `findings_close.py --check` exits 0. The digest the
main agent composes from prints `fixed: 5.1` and `- 5.1`: findings are read with PyYAML and written back with
`yaml.safe_dump`. The main agent then writes `"5.1"`, quoted, and the content model has nothing to refuse.
The token check does not reliably catch it: `1.1` (from a lost `1.10`) is found inside `1.1.5` on the page
(`tools/check_run.py:3895` only refuses a digit after the token). I ran that case: no warning.

This is the loss D10 names ("`42.10` read as `42.1`"), one step before the place where the commit closes it.

Fix: `findings_close.py` refuses a `cve_table` row whose `affected_ranges[].introduced`, `.fixed`,
`.last_affected` or `fixed_versions[]` is not a string (run `content_model.range_defects` on the row with the
item's `affected_products`, which gives the same messages as the gate), with a test.

### M3. No rule for a range whose start the page does not state, and the gate demands `introduced`

`prompts/cti-run.md:525`, `.claude/agents/cti-research.md:378`, `.claude/agents/cti-verification.md:149`,
`site/content_model.py:1375`.

The prompt knows two starts: a version, or `"0"` "from the first version". Vendors mostly write a bound per
branch and no start: "10.x before 10.0.25; 11.x before 11.0.7", "fixed in 26.0.8; 25.0.15". Of the 1,595
`affected` texts on file 874 give an upper bound and no start, and 399 of those (25% of all) name two or more
versions. 49% of the `fixed` texts name two or more versions. For these the fire has to write `introduced`
(a range without it FAILs) and has three ways, none of them ruled: `"0"` on each range, which makes a patched
10.0.25 read as affected by the range that ends at 11.0.7. A computed `"11.0.0"`, which the prompt forbids
and the page does not print. Or the branch word `"11.x"`, which passes the shape check and no matcher can
order. Different fires will choose differently, nothing is backfilled, and a deterministic match is what the
keys are for.

Fix: one sentence in the three texts and in `docs/pipeline.md`, and one case in the test. My recommendation:
a range whose start no cited page prints is not written. Its fixed version goes to `fixed_versions`, the
words stay in `affected`, and `ranges_complete` is `false`. `"0"` is written only where the page says that
every version before the bound is affected. The verifier gets: a start of `"0"` over a page that bounds the
range to a branch is F3. If the coordinator prefers the branch as the page prints it (`"11.x"`), say that
instead, and say in `docs/pipeline.md` how a consumer reads it. The same sentence should say what a single
affected version is (`introduced` and `last_affected` the same), since the facts line has `versions` for it
and the entry has no such key.

### M4. A decision record is owed

`docs/adr/README.md` asks for a record when a change creates or reshapes the data model of entries or of the
registry, the mechanical gate, or the cost model. This change does all three: three keys on every CVE row of
every new entry with a must-rule from a version constant, a new key on registry records, three new gate
checks with FAILs, a new kind of claim, and one page read for every product without a summary (the gate's
note counts 15, 13, 0, 5 and 12 such products in the last five fires). It also reverses a rule in force: "a product
record carries no `summary` unless an operator writes one" (`docs/pipeline.md` before the commit, and the
comment in `content_model.validate_registry`).

The changelog says the keys extend the model "inside" records 0048 and 0084. Neither covers them: 0048
decides ids for products and vendors and says nothing about summaries, and 0084 decides the facts store of
CVE rows, not entries. The alternatives that D10 to D12 rejected (a claim per range, a date or `schema: 2` as
the start, the product page in `sources[]`, a new spawn, a backfill) stand only in
`work/matchable-data-2026-12-28/decisions.md`, a folder the audit prunes after 14 days. The two sibling
streams each wrote theirs (0083, 0084).

Fix: one record, "New entries carry their versions as data, and a fire says what a product is", with D10 to
D12, their rejected alternatives and a reopen condition (for example the share of rows with `[]`, `[]`,
`false` after a month, and the cost of the product pages). The number is the coordinator's.

## Should fix

### S1. An unquoted version that YAML types but the repo's parser keeps as text passes

`site/content_model.py:1331`. The check sees the parsed value, not the quotes. Unquoted `2024-06-01`, `1e3`,
`1:2`, `0x10`, `1_000`, `.5`, `+1`, `1.` and `12:30:00` pass, because `parse_yaml_subset` keeps them as
text. PyYAML reads all but `1e3` otherwise: a date, 62, 16, 1000, 0.5, 1, 1.0 and 45000 (a YAML 1.2 reader
makes `1e3` a number too). The JSON the build exports
keeps the text, so nothing is lost inside the repo, but `check_frontmatter_yaml_portability`
(`tools/check_run.py:6630`) says that other parsers read the frontmatter, and it only checks that they can.
The reviewer's brief expected `1e3` and the date to FAIL in the content model. They do not. A date is a real
version form (a patch level).
Fix: in the gate, on the raw frontmatter of an entry with the keys, FAIL a scalar of `introduced`, `fixed`,
`last_affected` or `fixed_versions` that PyYAML does not read as `str`.

### S2. A CVE row that an update adds to a new entry is not asked for the keys

`tools/check_run.py:2619`. The must-rule looks at `new_entries` of the fire. I called
`check_structured_versions([], [entry first published at v4.172 with one keyed row and one bare row], ...)`:
no FAIL. Only `outline` says "NO ranges_complete". An entry can so end with keyed and bare rows.
Fix: also judge the rows of an updated entry whose first fire is at or above the constant.

### S3. The gate does not hold the keys against the row's own text

I built a row with `affected: "before 41.3"`, `fixed: "41.3"` and
`affected_ranges: [{introduced: "42.0", fixed: "141.5"}]`, `fixed_versions: ["141.5", "141.5", "1.1"]`,
`ranges_complete: true`, on a cached page that carries all four numbers somewhere: no shape defect, no
`field-tokens` warning. So ranges may contradict `affected`, a fixed version may repeat (the prompt says
"once"), and `R80.10–R80.40` passes as one version. Only the verifier stands against it, and its text is
good ("says what `affected` and `fixed` say", F3).
Fix, cheap parts only: FAIL a repeated `fixed_versions` item, and refuse a token that a dot and a digit
follow (`41.3` inside `41.3.1`).

### S4. Empty lists always pass, and the verifier has no finding for them

`[]`, `[]`, `false` on every row satisfies the must-rule. `.claude/agents/cti-verification.md:149` says "an
empty list is no finding where the pages state no clear range" and names no finding for the other case.
Fix: one clause, for example "an empty list over a cited page that states a clear range is F3".

### S5. The `product-summary` note is not the list Phase 5 says it is

`prompts/cti-run.md:699` sends the fire to "the gate's `product-summary` note" for the products without a
summary. The note names eight and then "…" (`tools/check_run.py:2717`: the fire of 2026-12-31 has 15), it
comes from a gate that runs in Phase 5.5, after Phase 5, and it prints for fires below v4.172 too.
Fix: print every name, bind the note to `STRUCTURED_VERSIONS_FROM` like the must-rule, and let Phase 5 name
the call that lists them.

## Notes

- **What the gate says about a version on no cited page (item 5).** WARN `field-tokens`
  (`tools/check_run.py:4177`), the level `affected` and `fixed` have today, not FAIL. It says nothing when
  the entry has no https source (`:4154`, I ran it: a version on no page, no warning) and nothing when a
  cited page has no cached body (counted as unverifiable). The verifier is told to check the keys against
  the cited page and that a range on the CVE record alone is a finding (F6). F6 is editorial and is no
  verdict of a claim row (`ok|F1|F3|F4|F5|F13|F14|unreadable`), so the row itself reads `ok`.
- **A range a page states only in words.** The texts agree: the words stay in `affected` and `fixed`, the
  range is not written, `ranges_complete` is `false`, and a fixed version the page prints as a number still
  goes to `fixed_versions`. The shape check enforces it: "13.1-37.250 and later releases", "Take 24 or
  lower", "< 7.2.2", "7.4.0 through 7.4.6", "All versions", "n/a" and "master" all FAIL. What is missing is
  M3.
- **Versions in two parts of a page.** A structured version is looked up as one string. "R81.20 Take 158"
  must stand so on the page, and a table with the train in one cell and the take in another gives a warning
  that a fire can only clear by cutting the version. I could not measure how often: this checkout has no
  page cache (`quote-bodies/` is not in git).
- **Invented versions that FAIL:** `2.3-all` and `3.0 (All Editions)` (the words "all", "any", "or" and "and"
  are refused anywhere in a version). I found no real version of that kind in the store.
- **`_RANGE_KEY_LIKE_RE`** (`site/content_model.py:1327`) refuses every key of a `cves[]` row that contains
  `range` or `complete` or starts like `affected_` or `fixed_`. No row on file has one, but a later key such
  as `fixed_note` would stop the gate and the build.
- **Texts.** They say one thing. Small repeats: "Every fact stands once" restates in 26 words what "Version
  boundaries" says two paragraphs above it. The run prompt never names `scheme`, the worker does. Phase 5
  lets the main agent "read the vendor's product page or documentation yourself", which D12 did not ask for
  and which has no passage check before the verifier. `prompts/check-run-fixes.md` has no row for the two
  new labels (their messages carry the fix).
- **Two word counters.** The worker's check counts `text.split()`, the gate `word_budget.reader_words`. On
  four test sentences the worker's count was the same or higher, so the worker is the stricter one.
- **Names.** The new tests use invented names, except `"Microsoft"` as the bare vendor in
  `tools/test_check_run.py:3436`. The new lines of the example in `docs/pipeline.md` repeat the product of
  the example entry that stood there before.
- **Not this stream's:** `python3 tools/sync_products.py --check` reports drift on a copy of this tree's
  registry with the parent's tool and with the new one alike (an alias order, one record).
- **The changelog's count** ("36,454 claims of 1,358 entries") is another way of counting than mine (81,210
  over runs). Both comparisons came out identical.

## Version strings through `content_model._version_defect`

86 strings as vendors write them, each with the first place in the store that holds it. All pass.

| Version | Result | Where it stands |
|---|---|---|
| `15.5.4 HF1` | pass | entry 2026-07-23/solarwinds-serv-u-2026-3-critical-idor-priv-esc-root (affected) |
| `10.3 HF1` | pass | entry 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (fixed) |
| `2026.3 HF4` | pass | entry 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain (affected) |
| `10.3.0.105` | pass | entry 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (fixed) |
| `7.4.3 build 9398` | pass | entry 2026-08-02/adobe-campaign-classic-apsb26-114-cvss10-unauth-rce (fixed) |
| `7.4.4 build 9403` | pass | entry 2026-10-02/adobe-campaign-classic-apsb26-142-134-unauth-cvss10 (fixed) |
| `8.0 U3n` | pass | entry 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (fixed) |
| `ESXi80U3m-25926933` | pass | entry 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (affected) |
| `ESXi-9.1.2.0-25946735` | pass | entry 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (affected) |
| `9.0.2.0200` | pass | entry 2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig (affected) |
| `12.1.4-h6` | pass | entry 2026-05-30/cve-2026-0257-palo-alto-pan-os-globalprotect-pre-auth-authen (fixed) |
| `11.1.4-h33` | pass | entry 2026-05-12/palo-alto-pan-os-cve-2026-0300-first-wave-fixed-builds-now-s (fixed) |
| `17.18.4a` | pass | entry 2026-08-08/cisco-ios-xe-august-2026-hardening-release-cwe-grouped-cves (fixed) |
| `7.4.12-HZ-3` | pass | entry 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap (fixed) |
| `10.1.1-F-2` | pass | entry 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap (fixed) |
| `9.20.4.54` | pass | entry 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap (fixed) |
| `10.6p2` | pass | entry 2026-11-06/cve-2026-123158-openssh-musl-no-pam-password-bypass-sshole (affected) |
| `10.6_p2-r0` | pass | entry 2026-11-06/cve-2026-123158-openssh-musl-no-pam-password-bypass-sshole (fixed) |
| `8u511-b32` | pass | entry 2026-10-21/emudhra-intermediate-ca-keys-recoverable-trust-store-updates (fixed) |
| `8u511-perf-b32` | pass | entry 2026-10-21/emudhra-intermediate-ca-keys-recoverable-trust-store-updates (affected) |
| `12.4.3-03526` | pass | entry 2026-09-03/cve-2026-83548-83549-sonicwall-sma1000-ssrf-cmd-injection (fixed) |
| `15.5.5-014` | pass | entry 2026-09-15/cve-2026-76461-cisco-secure-email-gateway-sqli-root-rce (fixed) |
| `5.36.00.16` | pass | entry 2026-09-06/dell-secure-connect-gateway-dsa-2026-382-token-replay-rce (affected) |
| `R82.10 Take 36` | pass | entry 2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232 (fixed) |
| `R81.20 Take 158` | pass | entry 2026-07-23/check-point-smartconsole-auth-bypass-cve-2026-16232 (fixed) |
| `R82.00.10 Build 2325` | pass | entry 2026-09-10/checkpoint-quantum-vpn-cert-preauth-rce-cvss98 (fixed) |
| `Take 24` | pass | entry 2026-09-10/checkpoint-quantum-vpn-cert-preauth-rce-cvss98 (fixed) |
| `123.xxx.006.29800` | pass | entry 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november (affected) |
| `122.xxx.036.21800` | pass | entry 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november (affected) |
| `123.PPP.006.34400` | pass | entry 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november (fixed) |
| `v9.17.0` | pass | entry 2026-10-10/ahsaycbs-cve-2026-105133-105134-exploited-webshells-xmrig (affected) |
| `v10.3.6.14` | pass | entry 2026-10-10/ahsaycbs-cve-2026-105133-105134-exploited-webshells-xmrig (fixed) |
| `v1.40.0` | pass | entry 2026-10-24/cve-2026-111497-node2shell-brotli-decoder-rce-nodejs-pypi (fixed) |
| `v3.20` | pass | entry 2026-08-28/johnson-controls-ccure9000-victor-unauth-rce (fixed) |
| `7.3.4-7013` | pass | entry 2026-11-07/cve-2026-19868-sonicwall-sonicos-sslvpn-saml-mfa-bypass-kev (fixed) |
| `10.0.26100.34034` | pass | entry 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (fixed) |
| `15.2.2562.46` | pass | entry 2026-08-29/exchange-mrsproxy-auth-bypass-cve-2026-62911-poc (affected) |
| `2019 CU15` | pass | entry 2026-08-29/exchange-mrsproxy-auth-bypass-cve-2026-62911-poc (affected) |
| `2022 CU27` | pass | entry 2026-11-11/microsoft-november-2026-patch-tuesday-preauth-9-8-rows (fixed) |
| `5.14.0-570.60.1+27.2.el9_6_ciq` | pass | entry 2026-10-31/cve-2026-98432-linux-kernel-tcp-uaf-mptcp-remote-root (fixed) |
| `7.4-rc1` | pass | entry 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root (affected) |
| `6.1.190-1` | pass | entry 2026-10-31/cve-2026-98432-linux-kernel-tcp-uaf-mptcp-remote-root (fixed) |
| `h6.1.0` | pass | entry 2026-10-25/qnap-synology-php2shell-qts-quts-hero-fixed-others-unfixed (affected) |
| `c5.2.9` | pass | entry 2026-10-25/qnap-synology-php2shell-qts-quts-hero-fixed-others-unfixed (affected) |
| `BNK-2.4.2-EHF1` | pass | entry 2026-11-24/f5-big-ip-six-unauth-tmm-stack-overflows-engineering-hotfix (fixed) |
| `2.264.9 (beta)` | pass | entry 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated (affected) |
| `1.56.2` | pass | entry 2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce (fixed) |
| `21H2` | pass | entry 2026-06-10/cve-2026-47291-microsoft-june-patch-tuesday-http-sys-pre-aut (affected) |
| `1809` | pass | entry 2026-06-10/cve-2026-47291-microsoft-june-patch-tuesday-http-sys-pre-aut (affected) |
| `Rollout 528` | pass | entry 2026-08-09/teamdavid-tobit-22-cves-unauth-mailbox-takeover-dach (affected) |
| `11.0.x` | pass | entry 2026-07-23/glpi-11-0-8-10-0-26-critical-rce-mfa-bypass (affected) |
| `24.x` | pass | entry 2026-08-29/papercut-ng-mf-tapestry-request-confusion-preauth-rce (affected) |
| `2026.x` | pass | entry 2026-07-11/moveit-transfer-certfr-cve-2026-10699-10698-11903 (affected) |
| `15.0.x` | pass | entry 2026-11-05/seppmail-gateway-15-1-1-unauth-root-rce-and-file-access (affected) |
| `Critical Patch build 7351` | pass | entry 2026-10-29/php2shell-trend-micro-apex-quest-kace-netapp-ontap (fixed) |
| `Service Pack 1 Critical Patch build 20113` | pass | entry 2026-10-29/php2shell-trend-micro-apex-quest-kace-netapp-ontap (fixed) |
| `9.8 SP5` | pass | entry 2026-10-29/php2shell-trend-micro-apex-quest-kace-netapp-ontap (fixed) |
| `KB5129299` | pass | entry 2026-11-11/microsoft-november-2026-patch-tuesday-preauth-9-8-rows (fixed) |
| `2026-09-14` | pass | entry 2026-09-10/checkpoint-quantum-vpn-cert-preauth-rce-cvss98 (fixed) |
| `25.3.0.5525` | pass | entry 2026-10-15/cve-2026-76519-cisco-secure-email-gateway-file-write-root (affected) |
| `4.0.0-beta.462` | pass | docs/pipeline.md, the example row |
| `9.12.0-alpha.3` | pass | row CVE-2026-140379 |
| `3.6.0a16` | pass | row CVE-2026-142277 |
| `1.3.9f` | pass | row CVE-2026-145552 |
| `1.06B02` | pass | row CVE-2015-20131 |
| `3.21.96-LTS` | pass | row CVE-2026-137963 |
| `1.0.0-RC7` | pass | row CVE-2026-132890 |
| `0.99_01` | pass | row CVE-2026-129977 |
| `0.5.0b3.dev89` | pass | row CVE-2025-71479 |
| `5.10.pre3` | pass | row CVE-2026-138295 |
| `6.3.7 build 10` | pass | row CVE-2026-131924 |
| `6.42 Build 32` | pass | row CVE-2025-71477 |
| `6.2.2 Patch Level` | pass | entry 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request (affected) |
| `2026-12-08T14-03-22Z.4257` | pass | row CVE-2026-149067 |
| `7.12.1+261125` | pass | row CVE-2026-142254 |
| `07d1949` | pass | row CVE-2026-137715 |
| `1735d29efa5896352c357bdbf3ba54f471d5a0ef` | pass | row CVE-2026-139939 |
| `2.06b09_beta` | pass | row CVE-2026-147590 |
| `1.0.0.post202612102153` | pass | row CVE-2026-150258 |
| `2026R2.1` | pass | row CVE-2026-150218 |
| `2026.05-1` | pass | row CVE-2026-147507 |
| `5.05v` | pass | row CVE-2026-154166 |
| `8.0-m` | pass | row CVE-2026-159686 |
| `1.22.x` | pass | row CVE-2026-71199 |
| `2-241220` | pass | row CVE-2026-146456 |
| `20250606v2pro` | pass | row CVE-2026-140281 |

Forms a vendor writes that are not in the store, same check:

| Version | Result |
|---|---|
| `9.3(15)`, `15.2(7)E13`, `23.4R2-S5`, `22.7R2.5` | pass |
| `1:9.2p1-2+deb12u9`, `V5.41(ABPM.2)C0`, `143.0.7499.109/.110` | pass |
| `November 2025 Patch 4`, `2.17.1.Final`, `v0.0.0-20240612-abcdef123456`, `140.6esr`, `0` | pass |
| `R80.10–R80.40` (a range with a dash) | pass |
| `*`, `All versions`, `n/a`, `unspecified`, `master` | FAIL (no digit) |
| `< 7.2.2`, `7.4.0 through 7.4.6`, `Take 24 or lower`, `13.1-37.250 and later releases` | FAIL (a range in words) |
| `2.3-all`, `3.0 (All Editions)` | FAIL (the word "all") |

YAML literals without quotes, as `fixed:` of a range, parsed by `parse_yaml_subset` and then checked:

| Literal | Parsed as | Result | PyYAML reads |
|---|---|---|---|
| `42.10` | 42.1 (float) | FAIL | 42.1 |
| `1.0` | 1.0 (float) | FAIL | 1.0 |
| `010` | 10 (int) | FAIL | 8 |
| `41`, `-1` | int | FAIL | int |
| `true`, `null`, `~` | bool, none | FAIL | bool, none |
| `1e3` | "1e3" | pass | "1e3" |
| `2024-06-01` | "2024-06-01" | pass | a date |
| `1:2`, `12:30:00` | text | pass | 62, 45000 |
| `0x10`, `1_000`, `.5`, `+1`, `1.` | text | pass | 16, 1000, 0.5, 1, 1.0 |
| `1.2.3`, `v1.2` | text | pass | text |
| `yes`, `''`, `" 41.3"` | text | FAIL (no version, or a space at an end) | |

## Commands

Run on the tree as it was at the start of the review, before the other agent's edits to the gate.

```
python3 tools/test_check_run.py        131/131 passed
python3 tools/test_claim_ledger.py     73/73 passed
python3 tools/test_entry_record.py     46/46 passed
python3 tools/test_sync_products.py    9/9 passed
python3 tools/test_findings_close.py   14/14 passed
python3 tools/test_lookup.py           14/14 passed
python3 tools/compose_prompts.py --check
    in-sync: prompts/verification.md
    in-sync: .claude/agents/cti-research.md
    in-sync: .claude/agents/cti-verification.md        (exit 0)
python3 tools/test_prompt_commands.py  8/8 passed
python3 tools/adr.py check             84 records, 0 problems
git status --short -- state entries runs retros entities        (prints nothing)
```

Comparisons, in scratch trees with the tools and `site/` of `7319f8aa2^` and of `7319f8aa2` over the store of
this tree:

```
check_run.py --all --no-build-tests --no-link-check --verbose
    old: summary: 36 pass · 3 warn · 0 fail · 16 acknowledged   (exit 0)
    new: summary: 37 pass · 3 warn · 0 fail · 16 acknowledged   (exit 0)
check_run.py <run-id> --fast --verbose           old              new
    2026-12-31T0355Z-intel   82 pass · 2 warn · 1 fail   84 pass · 2 warn · 1 fail
    2026-12-29T0355Z-intel   83 pass · 3 warn · 0 fail   85 pass · 3 warn · 0 fail
    2026-12-28T0355Z-intel   82 pass · 3 warn · 0 fail   84 pass · 3 warn · 0 fail
    2026-12-27T1406Z-audit   79 pass · 8 warn · 0 fail   81 pass · 8 warn · 0 fail
    2026-12-27T0355Z-intel   81 pass · 5 warn · 0 fail   83 pass · 5 warn · 0 fail
    2026-12-26T0355Z-intel   82 pass · 3 warn · 1 fail   84 pass · 3 warn · 1 fail
claim ledger, every run id      1358 entries 277 runs 16 with base 81210 claims    identical (sha1 5f666659)
outline, lookup record, validate_entry, validate_registry    1358 entries          identical (sha1 36b311b9)
sync_products.py on a copy of the registry with one summary_source added
    old: the key is gone after the sync        new: the key stays, a second sync writes the same block
```

Not done: `site/build.py` and `site/test_build.py` (another agent edits `site/` now), and no lookup of real
versions on real cited pages (no page cache in this checkout).

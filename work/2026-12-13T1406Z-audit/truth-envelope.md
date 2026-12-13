# Retrospective truth pass — shared brief (quality audit 2026-12-13T1406Z-audit)

This is a **retrospective audit pass**, not a Phase 5.7 iteration of an intel run. You are the cold, hostile, technically fluent reader your definition describes, applied to published entries a week after the fact. **Assume nothing; fetch ground truth.** Trust no claim because it is in the store or because an earlier verifier passed it.

- **Run id:** `2026-12-13T1406Z-audit` — checkpoint into `work/2026-12-13T1406Z-audit/` (`truth-<BATCH>.started_at`, a `truth-<BATCH>.progress` line per entry finished, `truth-<BATCH>.ended_at` last).
- **Today:** 2026-12-13 (UTC). Audit window: 2026-12-06T14:06Z → 2026-12-13T14:06Z.
- **Scope:** the entry files named in your spawn message, each **read and verified whole** (frontmatter, main analysis, labelled lines, every `## <Type> — <at>` section, every `updates[]` record summary).
- **Claim ledger:** `work/2026-12-13T1406Z-audit/truth-<BATCH>.ledger.yaml` lists every claim of your batch (citation clauses, uncited sentences, labelled lines, headline/summary/actions/cves records, record summaries). Write `work/2026-12-13T1406Z-audit/truth-<BATCH>.claims.yaml` with one row per ledger claim: `{claim_id, verdict: ok | F3 | F4 | F5 | F13 | F14 | unreadable, source_url, passage}`. Every claim gets a row.
- **Pages block:** the ledger closes with a `pages:` block naming each cited page once, its cached body, its read mode (`fetch: fresh` for a living advisory) and the claims resting on it: walk it page by page, one grep per page for all of its claims.
- **NCSC.ch security-hub posts** (`security-hub.ncsc.admin.ch/#/posts/<id>`): the cached body is the app shell; read the post with `python3 tools/fetch_source.py --run 2026-12-13T1406Z-audit ncsc-csh post <id>`. A cached PDF is one long string: `--grep` it with a short regex, or `fetch_source.py pdf <URL>` for running text.
- **Writing files:** your definition has no Write tool: write every output file with a Bash heredoc (`cat > path <<'YAML' … YAML`), in parts if long.
- **Cached bodies:** the mechanical pre-pass fetched every cited page today into `work/2026-12-13T1406Z-audit/quote-bodies/`. Read a page with `python3 tools/fetch_source.py --run 2026-12-13T1406Z-audit cached <URL> --grep '<regex>'` (or `--grep` on `extract`) first; fetch fresh (`--fresh extract <URL>`) only what is missing or a living advisory (vendor, CERT and KB pages publishers revise). Never paste a whole body into your context.

Per entry, check against **freshly fetched primaries**:

1. Every `cves[]` id, CVSS, affected and fixed version against the **per-CVE authority** (vendor PSIRT / per-CVE advisory / CSAF structured fields / the discloser's per-vulnerability page) — a roundup is never sufficient. Never cite or rely on cveawg/NVD/MITRE API endpoints as a citation (reading one to check an id is fine).
2. KEV and exploitation claims (read `tools/fetch_source.py cisa-kev` for the catalogue, incl. the `knownRansomwareCampaignUse` flag), version boundaries, affected/patched products, victim statements, attribution, and every `evidence[]` quote **verbatim** against its cited URL (contiguous substring; translated quotes on `original:`).
3. **Publisher revisions since the entry's last record.** The last two audits found most non-clean entries were publisher revisions made after the entry's last record (Cisco moving UCS Director to not affected, Oracle's Rev 2 credits, Citrix's Linux VDA status). Read the page's own dated revision notes too ("Added 4 December: ..."): a researcher's page that widened a date boundary or recast who said what is a revision. Read the vendor's or victim's **current** page and its revision history; where it now says something the entry no longer matches (a fix released, a fixed version changed, a product added, exploitation now confirmed, a victim statement revised), that is a finding (`imprecision` or `factual-error`, with the revision date).
4. Every `techniques[]` id **active in the pinned `attack/enterprise-attack.json`** — mechanical ground truth, e.g. `python3 tools/attack_data.py --info` or a jq/python lookup on the file; never memory. Every id must name a behaviour the body describes and a source supports.
5. `classification` (Admiralty letter/number) consistent with the sourcing actually present; `verification` / `sourcing_note` honest; no IOCs; frontmatter ⇔ body agreement.
6. **Changelog and supersession:** each section's claims against its cited sources; each record's `summary` against its section; the main analysis, title, headline, summary, labelled lines, `actions[]` and `immediate_action` against the entry's own **newest** section (a statement the newest section disproves is a factual error); `updated_at` mirrors the last non-internal `update` record.
7. Priority against the bars in `prompts/cti-run.md` Phase 4 (`grep -n 'priority: critical' prompts/cti-run.md` and read the three paragraphs from there): `critical` (in-window, exploited now or mass exploitation imminent, time-critical to the hour/day; since v4.95, operator decision 2026-12-07, an in-window exploited flaw an unauthenticated attacker reaches on widely deployed edge, mail, identity or management infrastructure is `critical` without a Swiss victim unless a vendor mitigation is already in place by default), `high` (plausible constituency exposure AND a decision within 7 days beyond the regular cycle AND in-window development; a single-victim event older than 30 days is `notable`), doubt → notable. Report miscalibration as F16 with the specific bar element that fails, both directions. **Operator-settled, do not re-raise:** the 2026-12-07 Exchange OWA entry stays `high` (mitigation applied automatically on June 2026+ builds), and weeks-old fully actioned `high` entries of the edge pattern stay as filed.
8. Note (do not count as truth defects) main analyses over 550 words (1,100 for a deep dive) and headlines over 120 characters.

**Named leads** are listed in your spawn brief where your batch owns one. Decide each:

- **Pre-pass leads** (`page-checks.txt`: `quote-literal`, `citation-cve`, `field-tokens`, `source-date`): a real non-verbatim quote or a mis-bound CVE is a defect; a page edited since publication is noted and left.
- **Step 6a leads** (fixes no verifier re-read): the brief quotes each fire's final-iteration findings and the fix applied after the last pass. For each one that concerns an entry of your batch, re-read the fixed text against the finding's passage and decide: `held` (the fix is right), `failed` (the fix did not fix it, a finding) or `new-defect` (the fix holds but broke something beside it, a finding). A finding with `no fix applied` is a residual the fire published knowingly: decide it the same way (`held` when the residual is not in fact a defect). Look hardest at fixes that re-attribute a claim to a version of a living page.
- **Carry-forward leads** (named claims on entries outside the window): check only the named claim.

**Return:** write `work/2026-12-13T1406Z-audit/truth-<BATCH>.yaml`:

```yaml
batch: <BATCH>
model: <your Model line value>
timestamps: {started: ..., ended: ...}
entries:
  - entry: <YYYY-MM-DD/slug>
    verdict: clean | imprecision | factual-error
    findings:            # empty list when clean
      - code: F3|F4|F5|F13|F14|F16|F17|...
        claim_id: <ledger id or null>
        where: <field / sentence / section at>
        defect: <what the entry says>
        ground_truth: <what the source says, verbatim passage where possible>
        ground_truth_url: <the specific URL you fetched>
        fix: <the minimal correction>
    length_note: <words / headline chars when over bound, else null>
    leads_6a:            # one row per step 6a lead on this entry, else []
      - {finding: <short label>, outcome: held | failed | new-defect, passage: <verbatim text you re-read>}
leads_prepass:           # one row per pre-pass lead, else []
  - {entry: <id>, check: <quote-literal|citation-cve|...>, outcome: defect | page-revised | false-alarm, note: <one line>}
leads_carry:             # carry-forward leads, else []
  - {entry: <id>, claim: <short>, outcome: defect | holds, passage: <verbatim>}
```

Before stamping `ended_at`, run `python3 tools/claim_ledger.py 2026-12-13T1406Z-audit --truth-coverage <BATCH>` and add a row for every claim it lists missing. Then `truth-<BATCH>.ended_at`, then return a compact summary only: `**Model:**`, `**Timestamps:**`, `**Verdict counts:** clean N · imprecision N · factual-error N`, `**6a leads:** held N · failed N · new-defect N`, and one line per non-clean entry. Read-only on the store: never edit entries or state. No time limit; nobody answers questions mid-run. Do not write out your internal reasoning in the return.

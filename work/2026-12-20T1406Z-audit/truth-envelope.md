# Retrospective truth pass — shared brief (quality audit 2026-12-20T1406Z-audit)

This is a **retrospective audit pass**, not a Phase 5.7 iteration of an intel run. You are the cold, hostile, technically fluent reader your definition describes, applied to published entries up to a week after the fact. **Assume nothing; fetch ground truth.** Trust no claim because it is in the store or because an earlier verifier passed it.

- **Run id:** `2026-12-20T1406Z-audit` — checkpoint into `work/2026-12-20T1406Z-audit/` (`truth-<BATCH>.started_at`, a `truth-<BATCH>.progress` line per entry finished, `truth-<BATCH>.ended_at` last).
- **Today:** 2026-12-20 (UTC). Audit window: 2026-12-13T14:06Z → 2026-12-20T14:06Z.
- **Scope:** the entry files named in your spawn brief, each **read and verified whole** (frontmatter, main analysis, labelled lines, every `## <Type> — <at>` section, every `updates[]` record summary).
- **Entries the 2026-12-13 audit last touched:** where an entry's only activity in the window is the 2026-12-13T1406Z-audit's record (a `correction`, `improvement`, `update` or an internal KEV tag / length trim dated 2026-12-13T15:xx), that audit's truth pass read the entry whole on 2026-12-13 and its closing verifier loop ended without a confirmed CLEAN. Verify the whole entry all the same, and look hardest at (a) the text that record changed (read that record's section and `fields`) and (b) publisher revisions since 2026-12-13.
- **Claim ledger:** `work/2026-12-20T1406Z-audit/truth-<BATCH>.ledger.yaml` lists every claim of your batch (citation clauses, uncited sentences, labelled lines, headline/summary/actions/cves records, record summaries). Write `work/2026-12-20T1406Z-audit/truth-<BATCH>.claims.yaml` with one row per ledger claim: `{claim_id, verdict: ok | F3 | F4 | F5 | F13 | F14 | unreadable, source_url, passage}`. Every claim gets a row.
- **Pages block:** the ledger closes with a `pages:` block naming each cited page once, its cached body, its read mode (`fetch: fresh` for a living advisory) and the claims resting on it: walk it page by page, one grep per page for all of its claims.
- **NCSC.ch security-hub posts** (`security-hub.ncsc.admin.ch/#/posts/<id>`): `extract` on the post URL reads the post's API record; if a cached body is the app shell, read the post with `python3 tools/fetch_source.py --run 2026-12-20T1406Z-audit ncsc-csh post <id>`. A cached PDF is one long string: `--grep` it with a short regex, or `fetch_source.py pdf <URL>` for running text.
- **Writing files:** your definition has no Write tool: write every output file with a Bash heredoc (`cat > path <<'YAML' … YAML`), in parts if long (append with `>>`).
- **Cached bodies:** the mechanical pre-pass fetched every cited page today into `work/2026-12-20T1406Z-audit/quote-bodies/`. Read a page with `python3 tools/fetch_source.py --run 2026-12-20T1406Z-audit cached <URL> --grep '<regex>'` first (several URLs in one call); fetch fresh (`--fresh extract <URL>`) only what is missing or a living advisory (vendor, CERT and KB pages publishers revise). Never paste a whole body into your context. cisa.gov pages other than the KEV catalogue (`fetch_source.py cisa-kev <CVE>`) read through `WebFetch` with your definition's outbound-links template.
- **Batching:** put independent reads in one message or one chained Bash call; your context is re-read on every call.

Per entry, check against **freshly fetched primaries**:

1. Every `cves[]` id, CVSS, affected and fixed version against the **per-CVE authority** (vendor PSIRT / per-CVE advisory / CSAF structured fields / the discloser's per-vulnerability page) — a roundup is never sufficient. Never cite or rely on cveawg/NVD/MITRE API endpoints as a citation (reading one to check an id is fine). `cves[].cvss` must be printed by a cited page.
2. KEV and exploitation claims (`tools/fetch_source.py cisa-kev <CVE>` for the catalogue, incl. the `knownRansomwareCampaignUse` flag), version boundaries, affected/patched products, victim statements, attribution, and every `evidence[]` quote **verbatim** against its cited URL (contiguous substring; translated quotes on `original:`).
3. **Publisher revisions since the entry's last record.** The last three audits found most non-clean entries were publisher revisions made after the entry's last record. Read the page's own dated revision notes too ("Added 4 December: ..."). Read the vendor's or victim's **current** page and its revision history; where it now says something the entry no longer matches (a fix released, a fixed version changed, a product added, exploitation now confirmed, a victim statement revised), that is a finding (`imprecision` or `factual-error`, with the revision date and the page's own revision label).
4. Every `techniques[]` id **active in the pinned `attack/enterprise-attack.json`** — `python3 tools/attack_data.py --lookup T…`; never memory. Every id must name a behaviour the body describes and a source supports (no access vector mapped where no source states one).
5. `classification` (Admiralty letter/number) consistent with the sourcing actually present ("who looked?": a vendor advisory plus CERT restatements is one assessor); `verification` / `sourcing_note` honest; no IOCs (attacker-chosen file, pipe, service, task names included); frontmatter ⇔ body agreement.
6. **Changelog and supersession:** each section's claims against its cited sources; each record's `summary` against its section; the main analysis, title, headline, summary, labelled lines, `actions[]` and `immediate_action` against the entry's own **newest** section (a statement the newest section disproves is a factual error); `updated_at` mirrors the last non-internal `update` record. Impact verbs keep the advisory's modality ("could allow" stays "could let") on every surface.
7. Priority against the bars in `prompts/cti-run.md` Phase 4 (`grep -n 'priority: critical' prompts/cti-run.md` and read the three paragraphs from there): `critical` (in-window, exploited now or mass exploitation imminent, time-critical; since v4.95, operator decision 2026-12-07, an in-window exploited flaw an unauthenticated attacker reaches on widely deployed edge, mail, identity or management infrastructure is `critical` without a Swiss victim unless a vendor mitigation is already in place by default), `high` (plausible constituency exposure AND a decision within 7 days beyond the regular cycle AND in-window development; a single-victim event older than 30 days is `notable`), doubt → notable. Report miscalibration as F16 naming the bar element that fails, both directions. **Operator-settled, do not re-raise:** weeks-old fully actioned `high` entries of the edge pattern stay as filed. A constituency incident with no stated behaviour is `routine` with empty `techniques[]` by rule (v4.79), not a defect.
8. Note (do not count as truth defects) main analyses over 550 words (1,100 for a deep dive) and headlines over 120 characters.

**Named leads** are listed in your spawn brief where your batch owns one. Decide each:

- **Pre-pass leads** (`page-checks.txt`: `quote-literal`, `citation-cve`, `field-tokens`, `source-date`): a real non-verbatim quote or a mis-bound CVE is a defect; a page edited since publication is noted and left (say which).
- **Step 6a leads** (fixes no verifier re-read): re-read the fixed text against the finding's passage and decide: `held`, `failed` (a finding) or `new-defect` (the fix holds but broke something beside it, a finding). Look hardest at fixes that re-attribute a claim to a version of a living page.
- **Open questions** the fires left: decide each inside that entry's row (a defect is a finding with its code, a holding call is a one-line `note:`).

**Return:** write `work/2026-12-20T1406Z-audit/truth-<BATCH>.yaml`:

```yaml
batch: <BATCH>
model: <your Model line value>
timestamps: {started: ..., ended: ...}
entries:
  - entry: <YYYY-MM-DD/slug>
    verdict: clean | imprecision | factual-error
    defect: <one line, null when clean>
    ground_truth: <one line, null when clean>
    ground_truth_url: <URL, null when clean>
    passage: <verbatim ground-truth text, null when clean>
    findings:            # empty list when clean
      - code: F3|F4|F5|F13|F14|F16|F17|...
        claim_id: <ledger id or null>
        where: <field / sentence / section at>
        defect: <what the entry says, quoted>
        ground_truth: <what the source says>
        ground_truth_url: <the specific URL you fetched>
        passage: <verbatim text from that page>
        fix: <the minimal correction>
    note: <holding calls on open questions, else null>
    length_note: <words / headline chars when over bound, else null>
    leads_6a:            # one row per step 6a lead on this entry, else []
      - {finding: <short label>, outcome: held | failed | new-defect, passage: <verbatim text you re-read>}
leads_prepass:           # one row per pre-pass lead, else []
  - {entry: <id>, check: <quote-literal|citation-cve|field-tokens|source-date>, outcome: defect | page-revised | false-alarm, note: <one line>}
```

Before stamping `ended_at`, run `python3 tools/claim_ledger.py 2026-12-20T1406Z-audit --truth-coverage <BATCH>` and add a row for every claim it lists missing. Then `truth-<BATCH>.ended_at`, then return a compact summary only: `**Model:**`, `**Timestamps:**`, `**Verdict counts:** clean N · imprecision N · factual-error N`, `**6a leads:** held N · failed N · new-defect N`, and one line per non-clean entry. Read-only on the store: never edit entries or state. No time limit; nobody answers questions mid-run. Do not write out your internal reasoning in the return.

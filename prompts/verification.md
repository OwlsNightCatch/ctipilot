# Verification Policy

Defends the pipeline's published entries against hallucination, vendor hype, fake-news patterns common in CTI feeds, and silent drift over time.

---

## Two-source rule, with carve-outs

**Default:** every claim must be corroborated by ≥2 independent reputable sources before an entry publishes (`verification: multi-source`). Reputable means a publisher present in `sources/sources.json` with `status: "active"` and a NATO Admiralty `reliability` of at least **C** (A/B/C, i.e. not D/E/F), or a previously unseen publisher with a clearly verifiable editorial track record (in which case the agent also proposes them as a `candidate` source). Independence is about first-hand observation, not count: six rewrites of one wire story are one source.

**National-CERT carve-out** (`verification: single-source-national-cert`): when a high-reliability (Admiralty A / B) national CERT or government cybersecurity authority is the **primary disclosing party for its own jurisdiction or for an advisory it owns**, single-source is acceptable.

<!-- ORG-PROFILE:BEGIN org-certs -->
<!-- GENERATED from config/org-profile.yaml — do not edit by hand; edit the config and run: python3 tools/compose_prompts.py --write -->
**National-CERT single-source carve-out list** — a high-reliability (Admiralty A / B) national CERT / government cybersecurity authority acting as the primary disclosing party for its own jurisdiction or an advisory it owns is acceptable as a single source: NCSC-CH, GovCERT.ch, CERT-EU, ENISA, BSI, ANSSI/CERT-FR, NCSC-UK, NCSC-NL, CISA, CCN-CERT, AGID-CSIRT-IT, CERT.at, CERT-PL. The list is deployment-configurable (`national_certs` in config/org-profile.yaml); treat it as the trust bar, illustrative rather than exhaustive for same-tier authorities.
<!-- ORG-PROFILE:END org-certs -->

The reasoning: these organisations *are* the authoritative source for advisories they issue. Their *commentary on someone else's disclosure* still requires the standard two-source rule.

**Victim-own-disclosure carve-out** (`verification: single-source-victim`): a victim's own regulatory filing (SEC 8-K, regulator notice) or public statement about its own incident is authoritative for what it discloses, even before independent press coverage exists.

**Everything else single-source** is `verification: single-source` with a `sourcing_note` naming the situation: the renderer surfaces the badge so the reader sees the reduced confidence.

**Contradictions** (`verification: contradicted`) are surfaced in the run record's verification notes AND on the entry, never silently resolved by picking a side.

---

## Fake-news patterns to defend against

### Ransomware leak-site claims
Frequently inflated. Sometimes wholly fabricated. Some groups list victims they breached only superficially, list re-extorted victims twice, or list organisations they never touched as "marketing".

**Rule:** never publish a leak-site claim as fact unless the named victim has confirmed (or pointedly declined to confirm), or a high-reliability (Admiralty A / B) journalist with original sourcing has corroborated. Mirror-data-only (ransomware.live / ransomlook.io) is an *observation that the group claimed X*, not that X is true. Phrase accordingly or drop.

### Hallucinated CVE numbers
Sub-agents (and humans) sometimes invent CVE identifiers that look plausible but do not exist, or transpose digits.

**Rule:** every CVE id entering an entry's `cves[]` or body, its score and the flaw it names come from the record that owns them (the vendor advisory, the per-CVE CERT advisory, the discloser's per-vulnerability report), never from a roundup alone. An id no owner record carries is dropped and the claim it supported re-checked or removed. A `cves[].cvss` no cited page carries is cited to its owner or set to `null`.

### AI-generated security blogspam
Sites with anonymous "authors", AI-generated stock images, and confidently stated wrong details. They aggregate other people's reporting, sometimes invert facts, and do not respond to corrections.

**Rule:** no named author byline, no editorial-standards page, no corrections track record, LLM-pattern prose → discovery only. Trace to primary. Never cite as primary or corroborating.

### Vendor press releases dressed as research
**Rule:** separate the technical claim from the product pitch. The campaign claim is includable if it stands on its own. The product-efficacy claim is not.

### Months-old news as "new"
**Rule:** check the **original** event date, not the article date: that is what the entry's `event_date` field records. First English coverage of a weeks-old foreign-press story is still timely. The third re-statement of three-week-old news is not.

### Sweeping attribution claims
**Rule:** only accept attribution from organisations with a track record and a stake in being right (frontline IR vendors, national authorities, peer-reviewed research). From anyone else, attribute the *claim*, not the actor: "ESET reports the campaign matches the TTPs of X": never "X is behind it". Entity links (`entities:`) follow the same rule: link the actor the source *names*, with the claim attributed in the body.

### Telegram / X-only sourcing
**Rule:** never publish a claim sourced only from a Telegram channel, X/Twitter post, Mastodon toot, or LinkedIn update. Discovery only. Trace to a publication.

---

## Recency sanity check

Every entry reflects events inside the run's gap-derived recency window (`window_hours`, see `prompts/cti-run.md` PD-7, developing stories up to `developing_window_hours`). Older material qualifies only as one of these:

- a *material new development* on covered ground (→ an `update` changelog record on the existing entry, delta only),
- a vendor advisory freshly relevant (e.g. quietly KEV-listed today),
- a national-CERT publication today referencing prior activity,
- first coverage from a rotational source's own `lookback_hours` (PD-7 (d)),
- late coverage of an exploited or imminently exploitable exposure touching the constituency that the store never covered (PD-7 (e)),
- an open row of `state/coverage_backlog.md`, which an earlier fire verified in-window.

In every case `event_date` states the original date so the reader is never misled.

---

## Quality-gate checklist (agent self-check before the mechanical gate)

- [ ] Every claim has an inline link to a source fetched this run. Every URL in `sources[]` was actually fetched and matches its claim.
- [ ] Zero IOCs anywhere (hashes, IPs, attacker domains/URLs, rule code).
- [ ] Zero vanity metrics.
- [ ] No duplication of covered ground (incl. earlier runs today, and the store-wide CVE index): repeats are changelog records on the existing entry with a material delta, or dropped. Every non-internal record has its `## <Type> — <at>` section, an `internal: true` record has none, and no entry was edited without a record.
- [ ] Every entry's `verification` value is correct: `multi-source` needs ≥2 independent sources. The carve-out described in plain words in `sourcing_note`.
- [ ] Classification set on EVERY entry: never zero ratings: every non-triage-kind entry carries a valid Admiralty `classification` (reliability A–F tracking the cited source's own letter, credibility 1–6 tracking corroboration, assessed independently). Triage-kind entries carry `org_triage` + `classification: null` when a triage scheme is configured, and the Admiralty block like every other kind when none is (`check_run.py` FAILs a missing rating from v3.18).
- [ ] CVE identifiers and scores verified against their owning record and cited to it. `cves[]` records complete (type/vector/auth/status).
- [ ] `evidence[]` present and verbatim on every critical-priority and exploited-status entry: each quote a **contiguous** substring of a fetched page (no ellipsis splices, no re-hedging, two passages = two records).
- [ ] `techniques[]` carries every ATT&CK id the cited sources support (a short body maps a source-stated chain as completely as a long one) and nothing the sources do not support or the body contradicts: and is **never empty on a `threat`/`incident`/`vulnerability` entry** (`check_run.py` FAILs it from v3.18), except a `routine` incident on the constituency whose cited pages state no behavior at all (v4.79), where an invented access vector is the defect. Ids in prose only where essential (no bare ID lists). `affected_products[]` names only products the cited sources name. Any `**Triage:**` discriminator follows from the cited mechanism (omitted, never invented, when the sources give no basis).
- [ ] All entity references resolve in `entities/registry.yaml` (aliases checked). New entities registered with sourced definitions.
- [ ] `priority` calibrated (critical ⇔ immediate_action bar, high ⇔ the `high` bar in `prompts/cti-run.md` Phase 4, i.e. plausible constituency exposure AND an action within 7 days beyond the regular cycle). Every entry clears the strict relevance/actionability gate (no count target or ceiling).
- [ ] Every entry carries the labelled lines its sources support (`prompts/cti-run.md` Phase 4 § The actionability contract: Exposure, Detection, Triage where honest, Defender takeaway), and an updated entry's title, headline, summary, analysis, actions and `cves[]` no longer state anything its own newest section supersedes.
- [ ] `actions[]` clears the do-now bar (`prompts/cti-run.md` Phase 4 § `actions[]`): only concrete, finding-derived, start-now tasks. No generic advice, no body restatement, no in-window duplicates. Empty where nothing qualifies.
- [ ] Deep-dive treatment reserved for an item that earns it. Category rotation used as a tie-breaker only.
- [ ] Run record complete: telemetry, verification counters, notes with drops / single-source / contradictions / parseable lines.
- [ ] **The full gate (`python3 tools/check_run.py "$RUN_ID" --pre-verify`) exits 0 before the first verifier spawn**, and the plain gate (no flag once iteration 1 is recorded) after every fix round that changed an entry and before commit. `--fast` is for the fix loops in between. The verifier reads output whose schema, URLs, taxonomy and dedup are already mechanically clean.
- [ ] **Phase 5.7 ran at least 1 iteration (2 for a CLEAN publish)**, every pass complete over its claim scope, ending in a confirmed CLEAN (two consecutive CLEAN verdicts from independent cold passes) within 8 iterations, or with residuals or a `confirmation_waived` reason in the run record.
- [ ] No `sources[]` URL on the hard-blocked pattern list (NVD/MITRE/cve.org per-CVE pages, homepages, category landings, advisory indexes, enforced by `tools/check_run.py`).
- [ ] Every `sources[]` URL returns HTTP 200 on a live HEAD/GET at commit time (ledger-cached fetches trusted).

---

## Phase 5.7: Final verification sub-agent (URL truth + editorial quality)

After the entries and the run record are written, state is updated and the full gate exits 0, an independent verifier reads the run's output as a hostile, technically fluent SOC reader with no memory of how the run was assembled: every new entry (frontmatter and body), every entry the run appended a changelog record to (read whole, the new section and every changed field checked against the cited sources), and the run record. **The gate to publish is a confirmed CLEAN: two consecutive iterations both CLEAN**, the second an independent cold read by the same `sonnet`-pinned definition. The 8-iteration cap and the low-residual early exit are the fail-open safety valves. A single CLEAN never publishes alone.

**Truth gate.** Every cited URL resolves. Every claim is checked against the page it cites (adjacency: a citation vouches only for its own clause). Every named entity, CVE id, score, version and date traces to a cited page. Every `evidence[]` quote is verbatim. Frontmatter agrees with the body (a `summary` claiming more than the body's sources support is a hallucination with a notification blast radius). Canonical phrasing holds for dates, revisions, version boundaries, scope words and exploitation status.

**Editorial gate.** Relevance to the profiled organization, primary-source strength (vendor PSIRT, research lab, regulator, victim or a national CERT's own finding first, a CERT restating a vendor advisory second-tier, NVD and MITRE never cited), priority calibration, action-item discipline, update-versus-new decisions, vendor-marketing and fake-news tells, contradictions, clarity for a Tier 2 responder, missed angles.

**Every pass answers for an exact claim scope.** `tools/claim_ledger.py` lists every claim of the output and writes each pass's scope: the first pass and every confirmation pass cover every claim, a post-fix pass covers the changed claims, the rest of each remediated surface, every claim of a defect class the previous pass found (v4.113: a class an earlier sweep read clean is not swept again), and a seeded quarter of the rest, and a fix-check pass (v4.60, after the low-residual early exit) covers only the changed claims and the claims that restate them. Every pass reads the shared body cache, the text the composer read, and fetches fresh only for pages nobody cached and for a living advisory no earlier pass of the fire re-read (v4.39, v4.85, and since v4.53 a claim a fix changed reads its static page from the cache, because the fix changed the entry, not the page). A cached copy that lacks the passage is read fresh before a finding rests on it. A large scope is sharded by entry into parallel verifiers that together form one iteration. A pass that leaves in-scope claims unanswered is incomplete and its CLEAN never counts.

**What travels between passes.** A post-fix or fix-check pass gets the previous findings with the remediation applied, to check the fixes first. Later passes, confirmation included, see only the defect *classes* found so far, never the findings: the classes widen the sweep where this run's composition proved weak, while the confirmation still anchors on the output rather than on a previous verdict. A finding labelled `(low confidence)` is advisory and never makes a pass NEEDS_FIXES on its own. Before applying any finding that reverses, removes or weakens a published claim, the main agent re-reads the cited passage itself and declines the finding, with the passage as the rebuttal, when the page does not bear it out.

The finding categories (F1–F18), the scope contract, the report format and the compact return live in [`.claude/agents/cti-verification.md`](../.claude/agents/cti-verification.md). The loop, the decision rules and the remediation table live in `prompts/cti-run.md` Phase 5.7. Iteration records are written by `tools/run_record.py verification ingest` and rendered into the run record's `verification` block. The Ops dashboard at `/ops/` and the per-run pages at `/runs/<run-id>/` surface cap breaches and unconfirmed-CLEAN waivers.

---

## Operator review pattern

Periodically, a human operator reviews:

- `git log -- sources/sources.json` for demotions and candidates. Promote or revert as warranted.
- Recent run records' verification-notes bodies for recurring single-source patterns or repeated drops (a missing source, or a quality issue with an existing one).
- `entities/registry.yaml` growth for duplicate or drifting entity definitions.
- The Ops dashboard's verification panel for cap-breach and residual trends.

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

**Computed advisories** (an entry with a `rule_advisory` block): a rule about the organization's own products decides that the advisory is published, so nobody judges its relevance. This holds only when the ids in the block stand in this fire's `work/<run-id>/advisories.json`. An id this fire added without a row there, or without the file, is F4, and the entry is judged for relevance (F7) like any other. An id the entry carried before this fire needs no row. The agent sets the priority, so it is judged like any other (F16). `work/<run-id>/advisories.json` is the source for the component, the installed version, the computed answer, the rule and the target update. Every other claim follows the rules above. When the vendor's page is the only source, the entry is two or three sentences with `verification: single-source`. When no page can be cited, there is no entry. A source that contradicts the computed answer is cited in the text and noted as `Advisory doubt:` in the run record, and a person settles it in the profile.

**Due findings** (an entry with a `rule_admission` block): the same holds for a rule of `config/vulnerability-rules.yaml` with the action `entry` and the `due[]` and `due_carried[]` lists of `work/<run-id>/cve-stream.json`. An id this fire added without a row there is F4. Its relevance (F7) is not judged, its priority is judged like any other (F16). That row is no source for a claim: the score, the affected and the fixed version need their citation. The two-source rule and its carve-outs apply, and `verification: single-source` is enough when only the vendor's page exists.

**The CVE record** (`https://www.cve.org/CVERecord?id=CVE-…`) may be cited for a fixed version or a workaround and for nothing else (operator decision 2026-12-26). It is `role: corroborating`, beside another source that is primary, for a CVE the entry carries in `cves[]`. It never counts as one of the two sources. A claim that cites it for anything else (a score, the exploitation status, the affected range, a description) is a finding. NVD, cve.mitre.org and the record APIs are never cited.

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
- a lead of the vulnerability stream that clears the relevance gate (PD-7 (d)),
- a due finding of the vulnerability stream (an entry with a `rule_admission` block),
- late coverage of an exploited or imminently exploitable exposure touching the constituency that the store never covered (PD-7 (e)),
- an open row of `state/coverage_backlog.md`, which an earlier fire verified in-window.

In every case `event_date` states the original date so the reader is never misled.

---

## Operator review pattern

Periodically, a human operator reviews:

- `git log -- sources/sources.json` for demotions and candidates. Promote or revert as warranted.
- Recent run records' verification-notes bodies for recurring single-source patterns or repeated drops (a missing source, or a quality issue with an existing one).
- `entities/registry.yaml` growth for duplicate or drifting entity definitions.
- The Ops dashboard's verification panel for cap-breach and residual trends.

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T21:36:31Z · ended_at=2026-12-02T21:41:17Z · duration_seconds=286

## Verification report: 2026-12-02T2049Z-intel (iter3.s1, role post-fix)

### Deltas

- 1 (F14, "two flaws that need no credentials"): confirmed fixed. The takeaway now says the unauthenticated flaws decide the risk, above all CVE-2026-64633 and CVE-2026-58073. See F3 #1 below for the citation placement of that sentence.
- 2 (F14, "one meaningful brake"): confirmed fixed. The sentence says only that the vendor's vector records high attack complexity; kb4893 prints AV:N/AC:H for CVE-2026-58073.
- 3 (F8, Exposure/Detection): confirmed fixed and supported. Bishop Fox carries TCP/9999 "usually internal", Cloud Connect gateway TCP/6180 "internet-facing by design", the three Preconditions, the certificate-validation-failure then channel-replacement then issuance sequence "inside a second or two", the 9.3.0 error-level write guards (misspelled line is "the CVE-2026-58072 signature") and "take that one as read from the code rather than proven in the lab". Main analysis is 546 words, under the 550 bound.
- 4 (F16, priority): declined with reason; I read it cold and agree the prompt's rule ("Doubt resolves to notable") supports `notable`. No finding re-raised.
- 5 (F11, status): declined; a CCCS claim with no first-hand source kept off `cves[].status`. Not re-raised. The sourcing_note wording used to explain it is F11 #2 below.
- 6 (F9, CERT-FR date): confirmed fixed. CERT-FR's Documentation list reads "Bulletin de sécurité Veeam kb4892 du 29 juillet 2026"; kb4892 prints Published 2026-08-04; the sourcing_note states both.
- 7 (F5, "the CNA"): confirmed fixed, the phrase is gone.
- 8 (F11, wording): confirmed fixed. "as of 2026-08-25" replaces "now list", the TCP/9999 antecedent sits in the Exposure line, no relative-time words remain.

Changelog contract (check 10): `updated_at` 2026-12-02T21:12:25Z equals the last non-internal `update` record's `at`, the `## Update — 2026-12-02T21:12:25Z` section matches, the section is the same finding, carries a genuine delta (CCCS Update 1, Bishop Fox chain and no 9.2.x backport, the seventh Veeam ONE CVE), no stale "no party reports exploitation" text survives, `actions[]` is the current set, and the removed `update_of: null` is a retired field. Quote check: the new CCCS evidence quote is a verbatim substring of the cached and fresh page. Every cves[] row (all eleven) was checked against kb4892 (raw HTML fixed-build lists, per-CVE order confirmed) and kb4893.

### F3 Citation does not support the claim

#1 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: "since the unauthenticated flaws decide your risk, above all CVE-2026-64633 and CVE-2026-58073, which chains with CVE-2026-58072 into unauthenticated code execution ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console))". A fresh read of the Bishop Fox post finds no mention of CVE-2026-64633 or Veeam ONE; it covers only the CVE-2026-58073 plus CVE-2026-58072 chain. KB4892 ("remote unauthenticated code execution on the agent host", PR:N) is what carries CVE-2026-64633. Add a KB4892 citation to that part or split the sentence.

### F9 Surface contradiction

#2 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: (low confidence) "The post-authentication flaws matter chiefly as escalation once someone is inside." CVE-2026-58072 is `auth: post-auth` (kb4893 vector PR:L), yet the preceding sentence says it chains with CVE-2026-58073 into unauthenticated code execution and CCCS names it as exploited. Name the Veeam ONE post-authentication flaws, or write "the other post-authentication flaws".

### F11 Editorial advisory

#3 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: sourcing_note runs to five sentences and carries composition rationale ("The CCCS statement is not carried as an exploited status on the CVE records", "so Veeam's builds are used for versions"). "Veeam is the sole assessor here" also sits oddly beside Bishop Fox, which "diffed the two builds, confirmed each root cause, proved the chain against real Veeam binaries" and is listed as a corroborating source. Cut to provenance.

#4 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: (low confidence) record summary says "lists an eleventh CVE, CVE-2026-64632", while the section says only "lists seven CVEs, among them CVE-2026-64632" and never states it is an addition to the ten the entry carried.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 3)

Coverage: no missed angle found (a search for independent exploitation reports of CVE-2026-58072 or CVE-2026-58073 surfaced none beyond CCCS; the entry's single-source treatment of the CCCS claim stands). Run record: its Veeam statements hold (update_of removal, CCCS Update 1, KB4893 carries no exploitation statement, one new CVE in cves_seen); it does not mention the seventh Veeam ONE CVE, an omission only.

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  claim_id: 33edf04be9
  url_or_quote: "since the unauthenticated flaws decide your risk, above all CVE-2026-64633 and CVE-2026-58073, which chains with CVE-2026-58072 into unauthenticated code execution ([Bishop Fox, 2026-08-26](https://bishopfox.com/blog/a-guid-is-not-a-credential-unauthenticated-rce-in-veeam-service-provider-console))"
  summary: "The Bishop Fox post is about Service Provider Console only: a fresh read finds no mention of CVE-2026-64633 or Veeam ONE (0 occurrences) and it supports just the CVE-2026-58073 plus CVE-2026-58072 chain. The clause that names CVE-2026-64633 as the lead unauthenticated flaw is carried by Veeam KB4892 ('remote unauthenticated code execution on the agent host', PR:N), so add a KB4892 citation to that part of the sentence or split it so each citation ends only the clause its page carries."
- code: F11
  category: editorial-advisory
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  claim_id: d6a48ba3d4
  url_or_quote: "The CCCS statement is not carried as an exploited status on the CVE records, and CERT-FR dates the Veeam ONE bulletin 29 July 2026 where Veeam's page prints 2026-08-04."
  summary: "sourcing_note is reader-facing and should be two sentences of provenance; it now runs to five and carries composition rationale ('not carried as an exploited status on the CVE records', 'so Veeam's builds are used for versions'). Its opening 'Veeam is the sole assessor here' also sits oddly beside Bishop Fox, whose post says it 'diffed the two builds, confirmed each root cause, proved the chain against real Veeam binaries' (listed as a corroborating source). Cut to provenance: who published what, the single-authority CCCS exploitation claim, and the CERT-FR/Veeam date and CCCS range discrepancy."
- code: F9
  category: surface-contradiction
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  claim_id: b9b7369260
  url_or_quote: "The post-authentication flaws matter chiefly as escalation once someone is inside."
  summary: "(low confidence) CVE-2026-58072 is recorded auth: post-auth (kb4893 vector PR:L), so it falls under this sentence, yet the sentence before it says CVE-2026-58073 chains with CVE-2026-58072 into unauthenticated code execution and the CCCS update names 58072 as exploited. Read literally the takeaway tells a reader the exploited half of the chain matters only after intrusion. Name the Veeam ONE post-authentication flaws, or say 'the other post-authentication flaws', so the exploited console flaw is not swept in."
- code: F11
  category: editorial-advisory
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  claim_id: 6a1e8f3ae2
  url_or_quote: "Veeam's Veeam ONE bulletin lists an eleventh CVE, CVE-2026-64632, with fixed builds for versions 13.0.2 and 12.3."
  summary: "(low confidence) The record summary calls CVE-2026-64632 'an eleventh CVE', but the section it summarises says only 'lists seven CVEs, among them CVE-2026-64632' and never states that the entry previously carried ten or that this one is an addition. The summary says slightly more than the section; either state the addition in the section or say 'lists seven CVEs, including CVE-2026-64632' in the record summary."
```

## Retro

- The scope's body-cited kb4892 and kb4893 extracts drop the fixed-build lists; only the raw HTML carries them, so each fixed-build claim needed a grep of the html.txt and a CVE-heading order check.
- The scope marked a single Veeam entry's 32 claims across 5 pages `fresh`; one pre-built per-page passage dump for the raw-HTML build lists would make the next pass cheaper.

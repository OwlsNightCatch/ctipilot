**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T17:14:29Z · ended_at=2026-12-02T17:28:10Z · duration_seconds=821

## Verification report: 2026-12-02T1611Z-intel (iter2, role post-fix)

### Deltas

- F3 / fix / NFS2ROOT (takeaway citations): confirmed fixed. The clause now cites the Debian tracker (bookworm 6.1.192-3, trixie 6.12.117-1 fixed), the Red Hat API (RHEL 8 RHSA-2026:103817, RHEL 9, RHEL 10) and both errata pages (105696 RHEL 9, 105695 RHEL 10, both list CVE-2026-99362). Every distribution named is on a cited page.
- F3 / date / NFS2ROOT (Ubuntu, Red Hat API labels): confirmed fixed for those two sources. Ubuntu prints "Publication date 19 November 2026" and "Last updated 1 December 2026"; the API prints public_date 2026-11-19. The same relabelling was not applied to the Red Hat CVE page, see #1.
- F4 / fix / NFS2ROOT (mitigation sentence): confirmed fixed. Red Hat's page lists "disable the NFSv4.1 and NFSv4.2 protocol versions" (vers4.1=n vers4.2=n) and watchTowr says "turn off NFSv4.1 and 4.2 in the NFS service configuration file".
- F3 / modality + F14 / count + F8 / Zammad: confirmed fixed. Exposure and Detection carry "in the default configuration" as GHSA-c35r-vv88-685j words it; the release page lists five plus two (seven) advisories; GHSA-w3cx-rmmc-mvqv carries the Ruby proof-of-concept sentence; summary, record summary, section, sourcing_note and run-record note agree on seven advisories and three that matter.
- F3 / scope + F9 + F14 / Sophos: mostly confirmed fixed. Title, headline, summary now use "targeted" and "mainly through database paths"; the implant sentence carries the task-data bound; the AdaptixC2 sentence states both page statements; the BACS entry is in references[]. Two low-confidence scope residues remain, see #3 and #4.

### F3 — Citation does not support the claim

**#1** `2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root` (claim 2607c36eac): "Red Hat and watchTowr both name turning off NFSv4.1 and 4.2 as a mitigation ([Red Hat, 2026-11-26](https://access.redhat.com/security/cve/cve-2026-99362))". Read fresh on 2026-12-02, that page's data carries public_date 2026-11-19T14:22:44Z and a later 2026-12-02T15:43:17Z timestamp; 2026-11-26 is not the page's own date (only RHEL 8 errata release dates are). The same label sits on the Exposure line, the other takeaway citation and sources[].date. Relabel to 2026-11-19, as was done for the API source.

### F8 — Needs more research

**#2** `2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100`: two supported points dropped out. (1) The page says "the campaign produced an inventory of validated access paths, credentials, and internal network maps across approximately 100 organizations, and that inventory is directly usable by whoever has access to it. The exposure of the operators' server means it is also available to third parties"; neither the Exposure line nor the takeaway carries it. (2) The only post-exploitation implant gets no hunt hook although the page gives behavior ("MessagePack serialization for C2 messaging ... helps identify this family because several other commodity frameworks use JSON instead", pseudo-terminal, screen capture, Go build from a locally modified source tree). Add one cited sentence for each.

### F11 — Editorial / less-is-more (advisory)

**#3** (low confidence, F3 scope) Sophos, claim f4ef693cf1: "CTU says the framework chained its steps without operator direction ... in the best-evidenced case ...". The page's "All stages were chained by the framework without operator direction" closes the single-engagement example (Figure 3); its general wording is "limited human involvement", and it allows that "deployment of the final payload was conducted manually by operators". Scope the clause to that engagement.

**#4** (low confidence, F3 scope) Sophos, claim 6f239cf23d: "Other branches mapped private address space through a server-side request forgery sink ..." follows the page's "separate branch of the same engagement", so it reads as more branches of that engagement; the page lists these only as Table 1 techniques "confirmed in the exposed dataset". Say "other techniques CTU confirmed in the dataset".

**#5** Sophos sourcing_note: the third sentence ("The post also lists operator host addresses and file hashes, which are indicators.") is composition rationale; two sentences of provenance suffice.

**#6** Zammad: the 2026-12-02 detail (session data, bundled Ruby, email intake) sits in the Exposure paragraph (294 words) and again in the section, and the main analysis is 1021/550 words (`entry_record.py outline`). Keep it in the section and cut the Exposure line to the version boundary. The run record defers the rewrite to the audit.

**#7** (low confidence) Run record Zammad note: "fix seven advisories, three of them without CVE ids". All seven GitHub records read "CVE ID: No known CVE" (GHSA-825g-fp4p-9rf5, -58gc-x37j-xv3x, -c35r-vv88-685j, -ccjp-rj44-j9v2, -hwmj-jrcp-hw9q, -w3cx-rmmc-mvqv, -rrhp-x4qc-9hwx); say none carries a CVE id and three matter.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 5)

Coverage: no missed angle found (the window is 1.1 h; KEV window diff in the run record shows zero additions and the catalogue read fresh here agrees; the one-query web search for a December 2 2026 exploited-flaw item returned nothing in window).

All 70 claims in scope have a verdict row in `verification.iter2.claims.yaml` (67 ok, 3 F3 of which two are low confidence). Pages read this pass: the Sophos post (cache and fresh), Zammad 7.3.1 release page and all seven GHSA records (three read in full), DIVD case 00015 and the log-check script, NCSC-NL, Horizon3, Zammad advisory and community statement, 6.5.5 and 7.2.3 notes, DIVD forensic report (recommendation and attribution passages), Red Hat CVE page, Security Data API, both errata, Ubuntu (fresh), Debian tracker, DLA-4942-1 (through the jina rung, the list page is behind a proof-of-work challenge), watchTowr (fresh), OpenSec, ENISA EUVD record, CISA KEV (fresh), FIRST EPSS. The kernel CVE announcement on lore.kernel.org is behind Anubis and WebFetch returns 403, so the fixed-version list was confirmed on the ENISA record that carries the same text.

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: 2607c36eac
  url_or_quote: "Red Hat and watchTowr both name turning off NFSv4.1 and 4.2 as a mitigation ([Red Hat, 2026-11-26](https://access.redhat.com/security/cve/cve-2026-99362)); same label on the Exposure line, on the other takeaway citation and in sources[].date"
  summary: "Read fresh on 2026-12-02, the Red Hat CVE page carries public_date 2026-11-19T14:22:44Z (the Security Data API for the same CVE, relabelled to 2026-11-19 in this run, agrees) and a later 2026-12-02T15:43:17Z timestamp; no 2026-11-26 appears as the page's own date (only RHEL 8 errata release dates do). Relabel the citation and sources[].date to 2026-11-19, as was done for the API source, in the Exposure line, the takeaway (two citations) and sources[]."
- code: F8
  category: needs-more-research
  entry: 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100
  url_or_quote: "CTU says an AdaptixC2 backdoor was observed on victims' systems, yet the exposed campaign records do not document its use against any target; Detection: 'database audit and query logs first, ...'"
  summary: "Two source-supported points dropped out. (1) The page says 'the campaign produced an inventory of validated access paths, credentials, and internal network maps across approximately 100 organizations, and that inventory is directly usable by whoever has access to it. The exposure of the operators' server means it is also available to third parties', which changes what a named victim must assume and is absent from the Exposure line and takeaway. (2) The only post-exploitation implant gets no behavior-level hunt hook although the page gives one: 'MessagePack serialization for C2 messaging ... helps identify this family because several other commodity frameworks use JSON instead', interactive pseudo-terminal and screen capture, and a Go build 'from a locally modified source tree' (no file-name or hash indicator needed). Add one sentence for each, cited to the Sophos post."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100
  claim_id: f4ef693cf1
  url_or_quote: "(low confidence) 'CTU says the framework chained its steps without operator direction and used old configuration weaknesses, not new vulnerabilities: in the best-evidenced case ...'"
  summary: "(low confidence) The page's sentence 'All stages were chained by the framework without operator direction, and each step was conditioned on the previous result' closes its single-engagement example (Figure 3); the page's general wording is 'limited human involvement', and it adds that 'deployment of the final payload was conducted manually by operators' is possible and that the AdaptixC2 backdoor shows 'interactive post-exploitation capabilities that the task records do not describe'. The lead clause generalises the one-engagement statement to the framework. Scope it to the best-evidenced engagement or use 'limited human involvement'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100
  claim_id: 6f239cf23d
  url_or_quote: "(low confidence) 'Other branches mapped private address space through a server-side request forgery sink by response latency, read IBM AS/400 library members over FTP ..., and minted administrator tokens from a signing key ...'"
  summary: "(low confidence) After 'One branch went from an exposed administration console ...' (the page's 'separate branch of the same engagement'), 'Other branches' reads as further branches of that engagement. The page lists the SSRF mapping, the AS/400 FTP recovery and the token forging only as rows of Table 1, 'techniques that CTU researchers confirmed in the exposed dataset', with no statement that they belong to the described task. Say 'Other techniques CTU confirmed in the dataset' instead."
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100
  url_or_quote: "The post also lists operator host addresses and file hashes, which are indicators."
  summary: "sourcing_note should be two sentences of provenance; the third sentence is composition rationale for what the entry leaves out, which the reader does not need."
- code: F11
  category: editorial-advisory
  entry: 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach
  url_or_quote: "main analysis 1021/550 words (entry_record.py outline); Exposure paragraph 294 words"
  summary: "The run added the realtime-session, bundled-Ruby and email-intake detail to the Exposure paragraph and then repeated it in the 2026-12-02 section, so the new material sits twice in the entry while the analysis stays 471 words over its bound. Keep the three-flaw detail in the section and reduce the Exposure line to a pointer plus the version boundary (the run record already defers the rewrite to the audit)."
- code: F11
  category: editorial-advisory
  entry: runs/2026-12-02/2026-12-02T1611Z-intel
  url_or_quote: "(low confidence) 'fix seven advisories, three of them without CVE ids and on surfaces the exploited chain used'"
  summary: "(low confidence) All seven advisories on the 7.3.1 release page read 'CVE ID: No known CVE' on their GitHub records (GHSA-825g-fp4p-9rf5, -58gc-x37j-xv3x, -c35r-vv88-685j, -ccjp-rj44-j9v2, -hwmj-jrcp-hw9q, -w3cx-rmmc-mvqv, -rrhp-x4qc-9hwx), so 'three of them without CVE ids' undercounts if read literally; say 'seven advisories, none with a CVE id, three of which matter here'."
```

## Retro

- The 40 KB Sophos page and the Zammad entry came back as persisted blobs, so I grepped or paged the cached bodies instead of reading whole pages; this cost time but not rigour.
- The cached forensic PDF body is a one-line JSON blob; a `cached --text` option that unwraps it would save a parse step each pass.
- One change: let `claim_ledger.py` emit, per claim, the cached file path (not only the URL) so the grep step needs no `cached` lookup.

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T16:57:22Z · ended_at=2026-12-02T17:09:26Z · duration_seconds=724

## Verification report: 2026-12-02T1611Z-intel (iter1, role first)

All 67 scope claims have a verdict row in `verification.iter1.claims.yaml` (52 ok, 15 non-ok, grouped into the findings below). Pages read this pass: the Sophos post, Zammad release page 7-3-1 and the four GitHub advisories (fresh), DIVD case/CVE records, forensic report PDF, NCSC-NL, Horizon3, DIVD script, Red Hat errata pair, Red Hat Security Data API, Red Hat CVE page, Debian tracker, Ubuntu page, EUVD, OpenSec, watchTowr, CISA KEV (fresh, version 2026.11.30). Unreadable (Anubis wall, advisory only, no finding): lore.kernel.org announcement and linux-nfs message, Debian LTS announcement DLA-4942-1 (the Debian tracker carries the DLA id and the fixed version, so the claims rest on the tracker).

### F3 Citation does not support the claim

**#1** NFS2ROOT (`2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root`), Defender takeaway: "install the distribution kernel that fixes the CVE and reboot, where Debian, RHEL 8, RHEL 9 or RHEL 10 already ship one ([Red Hat, 2026-12-01](https://access.redhat.com/errata/RHSA-2026:105696))". The page: "An update for kernel is now available for Red Hat Enterprise Linux 9." It carries nothing for Debian, RHEL 8 or RHEL 10. Cite the other sources for those facts or drop the lone citation.

**#2** NFS2ROOT, section and body: "([Ubuntu, 2026-11-25](https://ubuntu.com/security/CVE-2026-99362))" and `sources[].date: 2026-11-25`. The page prints "Publication date 19 November 2026" and "Last updated 1 December 2026". The label matches neither. Relabel to the printed revision date in the section, body and sources (claim_ids 3708b26ea8, 919411c323).

**#3** Zammad (`2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach`), Exposure and Detection: "One crafted email to any monitored address blocks email intake ..." and "the crafted message stays in the mailbox until an administrator removes it by hand and the channel is not shown as failing". GHSA-c35r-vv88-685j: "In the default configuration, the email then remained in the mailbox and was retried on every fetch, so all emails received after it were no longer processed". The hedge is dropped in both clauses (the 2026-12-02 section keeps it). Restore it (claim_ids abb353a42b, c629da48eb).

**#4** Sophos (`2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100`): "CTU found no custom implant, bulk exfiltration, ransomware or extortion". The page: "The task data does not show the automated component deploying a custom implant or loader", and the AdaptixC2 binary "was built from a locally modified source tree". The task-data and automated-component bound is dropped (claim_id dad6451858).

**#5 (low confidence)** NFS2ROOT: the Red Hat Security Data API is labelled "(Red Hat, 2026-11-27)" for clauses about the 9.2/9.4 SAP and 9.6/9.8 EUS streams. The record read on 2026-12-02 lists those releases as 2026-11-30, RHEL 10 as 2026-12-01 and RHEL 9 as 2026-12-02, and prints no revision marker. Label it "as read on 2026-12-02" or cite the per-stream errata (claim_ids 24f271ce3d, 92147125ab).

**#6 (low confidence)** Sophos, summary "chained blind SQL injection, a server-role check, xp_cmdshell, a linked-server hop, MySQL user-defined functions and server-side request forgery without operator direction" and body "in the best-evidenced case ... confirmed a Boolean and timing SQL injection on Microsoft SQL Server ... used xp_cmdshell". The page's narrative for that case says "confirmed the backend product and privilege level, discovered an existing database trust relationship" and names no product or xp_cmdshell. Those specifics and SSRF come from Table 1, which describes the whole dataset, and "without operator direction" covers only the described engagement. Figure 3 is an image with no alt text, so I could not confirm (claim_ids b81f9b0c63, a30595dd55).

### F4 Unsupported / hallucinated facts

**#7** NFS2ROOT, Defender takeaway: "turning off NFSv4.1 and 4.2 is the researchers' mitigation and no vendor endorses it". Red Hat's CVE page (cited in the same sentence) lists the mitigation "disable the NFSv4.1 and NFSv4.2 protocol versions on the NFS server" and gives `vers4.1=n` / `vers4.2=n` in /etc/nfs.conf; watchTowr: "turn off NFSv4.1 and 4.2 in the NFS service configuration file". The entry's own actions[0] uses Red Hat's setting. The sentence sits in a paragraph this run edited. Replace with "Red Hat and the researchers name it".

### F8 Needs more research

**#8** Zammad, Exposure and 2026-12-02 section on the bundled-Ruby flaws: GHSA-w3cx-rmmc-mvqv says "Ruby's advisory reports that proof-of-concept exploits for some of these can lead to remote code execution", and the Ruby project page says "We are aware of PoCs that prove some of them can be used to trigger remote code execution" (https://www.ruby-lang.org/en/news/2026/11/18/multiple-vulnerabilities-in-regexp-and-string/). The entry keeps "in the worst case give code execution" and "none reported exploited" and drops the public-PoC fact that bears on urgency for an unauthenticated mail-parsing path.

### F9 Surface contradiction

**#9** Sophos: "An AdaptixC2 backdoor sat on the exposed host, but the task data does not show it deployed against any target". The same page says "This executable was observed on victims' systems, but \"msdtc.exe\" was changed to a randomly generated filename" and later "the exposed campaign records do not document its use against any target". The entry reports only the second. State both and flag the page's own contradiction, because victim-side presence changes the hunt (outbound AdaptixC2 C2, a masqueraded msdtc binary name).

### F11 Editorial / less-is-more flags

**#10** Sophos `sourcing_note`: "which are indicators and are not reproduced here" is composition rationale. The run record names `2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland` as the relevance ground, yet `references[]` omits it and the body states no constituency nexus.

**#11** Zammad `references[]` lists only the BSI entry. The new section adds the bundled-Ruby flaws that `2026-11-20/ruby-4-0-10-regexp-case-conversion-memory-flaws` already covers; consider linking it.

### F14 Quantifier without source

**#12** Zammad Exposure: "Zammad's security releases of 2026-12-02 fix three flaws that carry no CVE id." The release page (https://zammad.com/en/product/releases/7-3-1) lists "Vulnerabilities patched in Zammad 7.2.4 & 7.3.1:" five titles and "Additional vulnerabilities patched in Zammad 7.2.4:" two more, seven GHSA ids in all. The same count error is in the frontmatter summary ("also fix three flaws without CVE ids"), the record summary ("fix three flaws without CVE ids", which also disagrees with the section's "Three of the fixed flaws matter here") and the sourcing_note ("The three flaws fixed on 2026-12-02"). The run record's Zammad note repeats it. Say the releases fix seven advisories and name the three that matter (claim_ids b15d756307, 6326f8bd1d, 656c2de754, 1115c8b8e4).

**#13** Sophos title: "about 100 organisations, mostly financial, hit through SQL injection chained to database command execution". The page: "The campaign involved approximately 100 organizations" and "most confirmed escalation paths passed through a database"; the described SQLi chain is one engagement, and SSRF, exposed consoles, configuration-file credentials, AS/400 and token forging are other paths. The title asserts the mechanism for all roughly 100 (claim_id bb6309f3e8).

### Checks that passed (no finding)
- Changelog contract, both updated entries: `updated_at` equals the last non-internal update `at` (2026-12-02T16:47:57Z, 2026-12-02T16:45:58Z); each record has its matching `## Update` section; every changed frontmatter field and body line in the word diff is named in `fields`; no silent edit; record summaries match their sections apart from the Zammad count (#12).
- NFS2ROOT update: RHSA-2026:105696 (RHEL 9) and RHSA-2026:105695 (RHEL 10) are Issued 2026-12-01 and list CVE-2026-99362; the API lists 9.2 and 9.4 SAP, 9.6 and 9.8 EUS, RHEL 6, RHEL 7 ELS and OpenShift CoreOS exactly as the entry says; CISA catalogue read fresh is version 2026.11.30 with no row for the CVE; Ubuntu rows 24.04, 22.04, 20.04 Vulnerable, no Released row; headline, summary and cves[] fixed list agree.
- Zammad update: the three GHSA pages carry the stated versions, ratings (8.8 High, 9.3 Critical, High), no CVE id, "No action is required" for SaaS and Ruby 3.4.13; the DIVD case URL canonicalisation resolves and the DIVD CVE record carries 8.7 / 9.4 and "UI:P"; KEV lists both CVEs (2026-10-02); new evidence quotes are verbatim.
- Sophos: three evidence quotes verbatim; all body clauses, Exposure, Detection and Defender takeaway trace to the page; no IOCs; Admiralty B2 consistent with `sophos-xops` reliability B and a single source; single-source flag and sourcing_note present; no em dash or workflow language in entry text.
- Run record notes: title lengths (217 to 128, 394 to 152), the 10-record umbrella entry, the BACS entry named as relevance ground, the 1325Z and 1507Z fires, source changes and probe failures agree with the store; the "three flaws" count is the only wrong claim (#12).

### Verdict

NEEDS_FIXES (truth: 7, editorial: 2, advisory: 4)

Coverage: no missed angle found (checked the run record's drop list, the compact coverage brief and one open-web search; nothing dated 2026-12-02 surfaced beyond covered items).

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: 206c6d9e68
  url_or_quote: "install the distribution kernel that fixes the CVE and reboot, where Debian, RHEL 8, RHEL 9 or RHEL 10 already ship one ([Red Hat, 2026-12-01](https://access.redhat.com/errata/RHSA-2026:105696))"
  summary: "RHSA-2026:105696 reads 'An update for kernel is now available for Red Hat Enterprise Linux 9.' and carries nothing for Debian, RHEL 8 or RHEL 10; cite RHSA-2026:105695, the RHEL 8 record and the Debian tracker for those facts, or drop the single citation."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: 3708b26ea8
  url_or_quote: "Ubuntu's page, read on 2026-12-02, still shows 24.04, 22.04 and 20.04 as vulnerable ([Ubuntu, 2026-11-25](https://ubuntu.com/security/CVE-2026-99362)); also the body citation 'Ubuntu shows no fixed kernel on any release from 16.04 to 26.10 ([Ubuntu, 2026-11-25]...)' and sources[].date 2026-11-25"
  summary: "The page prints 'Publication date 19 November 2026' and 'Last updated 1 December 2026'; the label 2026-11-25 matches neither (six days off the revision marker). Relabel to the printed revision date (2026-12-01) in the section, the body and sources[]. Second claim_id: 919411c323."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach
  claim_id: abb353a42b
  url_or_quote: "One crafted email to any monitored address blocks email intake on 7.2.3 and earlier and 7.3.0 ([Zammad advisory GHSA-c35r-vv88-685j, 2026-12-02]...); and Detection: 'the crafted message stays in the mailbox until an administrator removes it by hand and the channel is not shown as failing'"
  summary: "GHSA-c35r-vv88-685j says 'In the default configuration, the email then remained in the mailbox and was retried on every fetch, so all emails received after it were no longer processed'. The Exposure and Detection clauses drop 'in the default configuration' (the 2026-12-02 section keeps it). Restore the bound. Second claim_id: c629da48eb."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100
  claim_id: dad6451858
  url_or_quote: "CTU found no custom implant, bulk exfiltration, ransomware or extortion"
  summary: "The page scopes the implant statement: 'The task data does not show the automated component deploying a custom implant or loader.' It also says the AdaptixC2 binary 'was built from a locally modified source tree' and 'was observed on victims' systems'. 'CTU found no custom implant' drops the task-data and automated-component bound; restate it as the page does."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: 24f271ce3d
  url_or_quote: "(low confidence) 'the 9.x Extended Update Support and SAP streams ... ([Red Hat, 2026-11-27](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json))'; section: 'Red Hat's record also lists fixed kernels for the RHEL 9.2 and 9.4 SAP streams and the 9.6 and 9.8 Extended Update Support streams ... ([Red Hat, 2026-11-27]...)'"
  summary: "(low confidence) The API record read on 2026-12-02 lists releases dated 2026-11-30 (9.2 and 9.4 SAP, 9.6 and 9.8 EUS), 2026-12-01 (RHEL 10) and 2026-12-02 (RHEL 9) and states no revision marker, so the 2026-11-27 label cannot be the page's own date for these clauses. Label it as read on 2026-12-02 or cite the per-stream errata. Second claim_id: 92147125ab."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100
  claim_id: b81f9b0c63
  url_or_quote: "(low confidence) summary: 'The framework chained blind SQL injection, a server-role check, xp_cmdshell, a linked-server hop, MySQL user-defined functions and server-side request forgery without operator direction'; body: 'in the best-evidenced case one task ... confirmed a Boolean and timing SQL injection on Microsoft SQL Server ... used xp_cmdshell'"
  summary: "(low confidence) The page's narrative for the best-evidenced case says 'confirmed the backend product and privilege level, discovered an existing database trust relationship' and names no product or xp_cmdshell; those specifics, and SSRF, come from Table 1, which describes the dataset, and 'All stages were chained by the framework without operator direction' covers only that engagement. Figure 3 (an image, no alt text) may show the chain, so I could not confirm. Re-read the figure or attribute the specifics to Table 1. Second claim_id: a30595dd55."
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  url_or_quote: "turning off NFSv4.1 and 4.2 is the researchers' mitigation and no vendor endorses it"
  summary: "Red Hat's CVE page (https://access.redhat.com/security/cve/cve-2026-99362, cited in the same sentence) lists the mitigation 'disable the NFSv4.1 and NFSv4.2 protocol versions on the NFS server' and gives 'vers4.1=n vers4.2=n' in /etc/nfs.conf; watchTowr says 'turn off NFSv4.1 and 4.2 in the NFS service configuration file'. The entry's own actions[0] uses the Red Hat setting. Replace with 'Red Hat and the researchers name it'; the line sits in a paragraph this run edited."
- code: F8
  category: needs-more-research
  entry: 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach
  url_or_quote: "Memory-safety flaws in the bundled Ruby (rated Critical, CVSS 4.0 9.3) are reachable without an account ... none reported exploited"
  summary: "GHSA-w3cx-rmmc-mvqv says 'Ruby's advisory reports that proof-of-concept exploits for some of these can lead to remote code execution', and the Ruby project page (https://www.ruby-lang.org/en/news/2026/11/18/multiple-vulnerabilities-in-regexp-and-string/) says 'We are aware of PoCs that prove some of them can be used to trigger remote code execution'. The section and Exposure line keep only 'in the worst case give code execution' and 'none reported exploited', dropping the public-PoC fact that bears on urgency for an unauthenticated mail-parsing path. Add it with the upstream citation."
- code: F9
  category: surface-contradiction
  entry: 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100
  url_or_quote: "An AdaptixC2 backdoor sat on the exposed host, but the task data does not show it deployed against any target"
  summary: "The same Sophos page says 'This executable was observed on victims' systems, but \"msdtc.exe\" was changed to a randomly generated filename' and, two paragraphs later, 'the exposed campaign records do not document its use against any target'. The entry reports only the second and the sourcing_note says the link 'rests on colocation and infrastructure only'. State both and flag that the page contradicts itself, because victim-side presence changes what a defender hunts (outbound AdaptixC2 C2 and a masqueraded msdtc binary name)."
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100
  url_or_quote: "CTU names two operator hosts and publishes hashes for a colocated AdaptixC2 sample, which are indicators and are not reproduced here."
  summary: "Composition rationale in sourcing_note (two sentences of provenance suffice). The run record names entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland as the relevance ground, but references[] omits it and the body states no Swiss or constituency nexus; adding it to references[] would let a reader see why a Southeast Asian finance campaign is here."
- code: F11
  category: editorial-advisory
  entry: 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach
  url_or_quote: "references: [2026-06-18/bsi-flags-13-vulnerabilities-patched-in-zammad-7-1-admin-pri]"
  summary: "The 2026-12-02 section adds the bundled-Ruby memory flaws, which entries/2026-11-20/ruby-4-0-10-regexp-case-conversion-memory-flaws (vulnerability/high) already covers; consider declaring it in references[] so the two findings link."
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach
  claim_id: b15d756307
  url_or_quote: "Separately, Zammad's security releases of 2026-12-02 fix three flaws that carry no CVE id."
  summary: "The release page (https://zammad.com/en/product/releases/7-3-1) lists 'Vulnerabilities patched in Zammad 7.2.4 & 7.3.1:' five titles and 'Additional vulnerabilities patched in Zammad 7.2.4:' two more, seven in all (GHSA-825g-fp4p-9rf5, -58gc-x37j-xv3x, -c35r-vv88-685j, -ccjp-rj44-j9v2, -hwmj-jrcp-hw9q, -w3cx-rmmc-mvqv, -rrhp-x4qc-9hwx). The same count error sits in the frontmatter summary ('also fix three flaws without CVE ids'), the record summary ('fix three flaws without CVE ids') and the sourcing_note ('The three flaws fixed on 2026-12-02'); the section itself says 'Three of the fixed flaws matter here', so the record summary also disagrees with the section. Say the releases fix seven advisories and name the three that matter. The run record's Zammad note repeats the count. Other claim_ids: 6326f8bd1d, 656c2de754, 1115c8b8e4."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100
  claim_id: bb6309f3e8
  url_or_quote: "about 100 organisations, mostly financial, hit through SQL injection chained to database command execution"
  summary: "The page says 'The campaign involved approximately 100 organizations' and 'most confirmed escalation paths passed through a database'; SQL injection chained to xp_cmdshell is one best-evidenced engagement, with SSRF, exposed consoles, configuration-file credentials, AS/400 and token forging as other paths. The title asserts the mechanism for all roughly 100. Reword to 'targeted' and 'mostly through database paths'."
```

## Retro
- The scope's `passages` pointers were often a navigation menu or a revision table, so each claim still needed a manual grep; the Zammad release page body is raw HTML and needs stripping before reading.
- Change that would help: have the ledger flag when a cited page lists more items than the clause counts (here seven advisories against "three flaws"), and print the page's own revision marker beside each citation date.

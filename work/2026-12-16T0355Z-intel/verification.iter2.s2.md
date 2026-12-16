**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:21:08Z · ended_at=2026-12-16T05:25:23Z · duration_seconds=255

## Verification report: 2026-12-16T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- 15 (Oracle F14 'Four of them'): confirmed fixed. 'Seven of them, at 9.8, sit in four network-reachable ... components' matches the matrix (XML DB 1, OID 4, MFT 1, Forms 1); 'internet-facing' is gone.
- 16 (Oracle F5 uncited 'need a login'): confirmed fixed. The sentence is cited to the Oracle matrices and now reads 'rows at 9.0 to 9.9 are not remotely exploitable without authentication'; the matrix shows nine such rows, 9.0 to 9.9.
- 17 (Oracle F8 other 19 rows): partly fixed. The 19 rows are now named and the counts hold (4 Linux kernel rows, 9 more Unified Assurance, 2 Utilities Framework, BI EE, MCE, ASAP, NADD), but 'are third-party components' is asserted for all 19 and three rows (BI EE CVE-2026-127566, ASAP CVE-2026-114820, NADD CVE-2026-91403) carry no third-party marker on the page; new F3.
- 18 (Oracle date label, declined): decision accepted. The page prints no release date (metadata Updated Date 2026-12-10); its third-Tuesday schedule and Tenable's 'On December 15, Oracle released' support the 2026-12-15 label.

### F3 Citation does not support the claim

#1 · 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves · claim 5eca987afb · "The other 19 rows are third-party components bundled in Oracle products at 9.1 to 9.8"
  The matrix labels third-party rows by library (Third Party (jackson-databind), Core (Kotlin), Infrastructure (Linux Kernel), Security (Apache Tomcat)), and that holds for 16 of the 19 rows. Three carry no such marker on https://www.oracle.com/security-alerts/cspudec2026.html: CVE-2026-127566 (Oracle Business Intelligence Enterprise Edition | BI Platform Security | TLS | 9.1), CVE-2026-114820 (Oracle Communications ASAP | Security | Multiple | 9.1) and CVE-2026-91403 (Network Analytics Data Director | Security | TLS | 9.1). The page says only that the patches address 'vulnerabilities in Oracle code and in third party components'. The iteration 1 remediation dropped the 'most' that the F8 finding had proposed. Write 'Most of the other 19 rows are bundled third-party components (...); the BI Enterprise Edition, ASAP and Network Analytics Data Director rows are labelled only Security'.
  class: scope

#2 · 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long · claim b18008b15b · "attackers had been in its office network for months before the cantonal police warned it in mid-August 2026"
  20 Minuten's lede says 'Nach monatelangen Versuchen gelang es Hackern, ins Büronetz einer Schweizer Kläranlage einzudringen' (after months of attempts the hackers got in) and the body says 'Die ersten Angriffe hatten bereits Monate zuvor begonnen, ohne dass der Betrieb etwas davon bemerkte' (the first attacks began months earlier). The article never says how long the attackers were inside the network; the entry turns months of attacks into months of presence. Also, 'at a damage of CHF 60,000 to 80,000' drops the hedge: 'schätzt er den finanziellen Schaden auf 60’000 bis 80’000 Franken' (the manager estimates it, with staff effort included). Write 'attacks on its office network began months before ...' and 'estimates the damage, staff effort included, at CHF 60,000 to 80,000'.
  class: modality

#3 · 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long · claim 8d49ff4bea · "attackers had been in its office network for months before the cantonal police warned it in mid-August 2026"
  Same defect as the body: the article dates months of attacks ('Die ersten Angriffe hatten bereits Monate zuvor begonnen'), not months inside the network ('Nach monatelangen Versuchen gelang es Hackern ... einzudringen'). 'damage is CHF 60,000 to 80,000' drops the manager's estimate ('schätzt er ... auf'). 'told 20 Minuten on 2026-12-03' dates the interview by the article's publication date (the page gives only datePublished 2026-12-03), so say 'in a 20 Minuten article of 2026-12-03'.
  class: modality

#4 · 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long · claim 891365a08b · "a months-long office-network compromise found through a law-enforcement chain, with CHF 60,000 to 80,000 damage"
  The article reports months of attack attempts before entry ('Nach monatelangen Versuchen gelang es Hackern ... einzudringen'), not a months-long compromise, and the damage is the manager's estimate ('schätzt er den finanziellen Schaden auf 60’000 bis 80’000 Franken'). Reword the title around attacks that began months before the warning and an estimated CHF 60,000 to 80,000.
  class: modality

#5 · 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long · claim b0f559cc19 · "Swiss wastewater plant's office network compromised for months"
  The article says 'Die ersten Angriffe hatten bereits Monate zuvor begonnen' and 'Nach monatelangen Versuchen gelang es Hackern ... einzudringen': months of attacks, with no statement of how long the attackers were inside. Reword, for example 'Attacks on a Swiss wastewater plant's office network began months before a police warning traced to a seizure in Germany, Interpol and fedpol'.
  class: modality

### F11 Editorial / less-is-more flags

#6 · 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long · claim 310f3e32be · "the public-sector tag is an inference from a water utility"
  The sourcing_note is reader-visible and names a frontmatter field ('tag') and a composition rationale. Cut it to two sentences of provenance: one 20 Minuten article of 2026-12-03 carries the operator's account, and the plant, canton and operator type are not stated and the authorities gave no further information.

#7 · 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long · "We had to replace the whole IT infrastructure, says the plant's manager. (translated from German)"
  The English quote includes 'says the plant's manager', which is not in the `original` ('Wir mussten die ganze IT-Infrastruktur ersetzen'); the attribution sits outside the quoted German in the article ('sagt der Geschäftsführer der betroffenen Schweizer Kläranlage'). Keep the quote to the translated sentence.

### Verdict

NEEDS_FIXES (truth: 5, editorial: 0, advisory: 2)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 40 in scope, 40 with a verdict row (F3 5, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves
  claim_id: "5eca987afb"
  url_or_quote: "The other 19 rows are third-party components bundled in Oracle products at 9.1 to 9.8"
  summary: "The matrix labels third-party rows by library (Third Party (jackson-databind), Core (Kotlin), Infrastructure (Linux Kernel), Security (Apache Tomcat)), and that holds for 16 of the 19 rows. Three carry no such marker on https://www.oracle.com/security-alerts/cspudec2026.html: CVE-2026-127566 (Oracle Business Intelligence Enterprise Edition | BI Platform Security | TLS | 9.1), CVE-2026-114820 (Oracle Communications ASAP | Security | Multiple | 9.1) and CVE-2026-91403 (Network Analytics Data Director | Security | TLS | 9.1). The page says only that the patches address 'vulnerabilities in Oracle code and in third party components'. The iteration 1 remediation dropped the 'most' that the F8 finding had proposed. Write 'Most of the other 19 rows are bundled third-party components (...); the BI Enterprise Edition, ASAP and Network Analytics Data Director rows are labelled only Security'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long
  claim_id: "b18008b15b"
  url_or_quote: "attackers had been in its office network for months before the cantonal police warned it in mid-August 2026"
  summary: "20 Minuten's lede says 'Nach monatelangen Versuchen gelang es Hackern, ins Büronetz einer Schweizer Kläranlage einzudringen' (after months of attempts the hackers got in) and the body says 'Die ersten Angriffe hatten bereits Monate zuvor begonnen, ohne dass der Betrieb etwas davon bemerkte' (the first attacks began months earlier). The article never says how long the attackers were inside the network; the entry turns months of attacks into months of presence. Also, 'at a damage of CHF 60,000 to 80,000' drops the hedge: 'schätzt er den finanziellen Schaden auf 60’000 bis 80’000 Franken' (the manager estimates it, with staff effort included). Write 'attacks on its office network began months before ...' and 'estimates the damage, staff effort included, at CHF 60,000 to 80,000'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long
  claim_id: "8d49ff4bea"
  url_or_quote: "attackers had been in its office network for months before the cantonal police warned it in mid-August 2026"
  summary: "Same defect as the body: the article dates months of attacks ('Die ersten Angriffe hatten bereits Monate zuvor begonnen'), not months inside the network ('Nach monatelangen Versuchen gelang es Hackern ... einzudringen'). 'damage is CHF 60,000 to 80,000' drops the manager's estimate ('schätzt er ... auf'). 'told 20 Minuten on 2026-12-03' dates the interview by the article's publication date (the page gives only datePublished 2026-12-03), so say 'in a 20 Minuten article of 2026-12-03'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long
  claim_id: "891365a08b"
  url_or_quote: "a months-long office-network compromise found through a law-enforcement chain, with CHF 60,000 to 80,000 damage"
  summary: "The article reports months of attack attempts before entry ('Nach monatelangen Versuchen gelang es Hackern ... einzudringen'), not a months-long compromise, and the damage is the manager's estimate ('schätzt er den finanziellen Schaden auf 60’000 bis 80’000 Franken'). Reword the title around attacks that began months before the warning and an estimated CHF 60,000 to 80,000."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long
  claim_id: "b0f559cc19"
  url_or_quote: "Swiss wastewater plant's office network compromised for months"
  summary: "The article says 'Die ersten Angriffe hatten bereits Monate zuvor begonnen' and 'Nach monatelangen Versuchen gelang es Hackern ... einzudringen': months of attacks, with no statement of how long the attackers were inside. Reword, for example 'Attacks on a Swiss wastewater plant's office network began months before a police warning traced to a seizure in Germany, Interpol and fedpol'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long
  claim_id: "310f3e32be"
  url_or_quote: "the public-sector tag is an inference from a water utility"
  summary: "The sourcing_note is reader-visible and names a frontmatter field ('tag') and a composition rationale. Cut it to two sentences of provenance: one 20 Minuten article of 2026-12-03 carries the operator's account, and the plant, canton and operator type are not stated and the authorities gave no further information."
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long
  url_or_quote: "We had to replace the whole IT infrastructure, says the plant's manager. (translated from German)"
  summary: "The English quote includes 'says the plant's manager', which is not in the `original` ('Wir mussten die ganze IT-Infrastruktur ersetzen'); the attribution sits outside the quoted German in the article ('sagt der Geschäftsführer der betroffenen Schweizer Kläranlage'). Keep the quote to the translated sentence."
```

## Retro

The Oracle page is a 100 KB table; one script that parses the risk-matrix rows (score, remote-without-auth, privileges, protocol) settled every count and cves[] row in one call, where per-claim greps would have cost dozens.
Scope passages for table rows were word-overlap windows and often showed a neighbouring row; a ledger helper that prints the whole matrix row for a CVE id on cves[] claims would save the cross-check.
none beyond the above

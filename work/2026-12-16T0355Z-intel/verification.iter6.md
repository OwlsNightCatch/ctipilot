**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T06:07:46Z · ended_at=2026-12-16T06:12:12Z · duration_seconds=266

## Verification report: 2026-12-16T0355Z-intel (iter6, role fix-check)

### Deltas

- 3 wastewater Exposure 'wastewater and other operators': confirmed fixed; 20 Minuten names interfaces to 'Gemeinden, Lieferanten und anderen Betrieben', operator type unstated, sourcing_note consistent.
- 4 NetScaler SVM exposed class: confirmed fixed; CTX697390 lists 'Citrix NetScaler SVM 14.1 BEFORE 14.1-73.64' and '13.1 BEFORE 13.1-64.43', no patch-date start, and the precondition is access to the SVM management IP.
- 5 TYPO3 summary: 'as of 2026-12-16' present; the finisher-option condition for CVE-2026-138254 stays only in the Exposure line (declined for word bound), the summary remains accurate at the level it states, no new defect.
- 6 HashiCorp summary: confirmed fixed; the 2026-12-08 update carries 'Pin Terraform dependencies' and 'Temporarily avoid automated upgrades', the 2026-12-15 update withdraws neither.
- 7 Nemesis absence scoped to The Hacker News relay of ESET: confirmed fixed; the lists end 'among others' and 'and more', the page prints no ESET infection count, Switzerland appears nowhere.
- 8 Trellix priority high declined: not re-judged, no rating claim in this scope.
- 9 Trellix NCSC-NL clause: confirmed fixed; clause now cites the advisory, which names no actor, victim, date or technique of exploitation.
- 10 Brotli mitigations product-specific: confirmed fixed; CSAF gives segmentation for the engineering products and 'Restrict HMI web-server access' for GP6000 Advanced and GPW6000.
- 11 Trellix takeaway urgency: confirmed fixed; takeaway and actions[0] both say 'now', no change window left.
- 13 TeamViewer Conditional Access: frontmatter summary now names it (supported by the bulletin), but the updates[] summary of the 2026-12-16 record still omits it: one F11 advisory.
- 14 DrayTek summary: confirmed fixed; 'As of 2026-12-16 no source reports exploitation, and CISA does not list it' holds (KEV 2026.12.15, CVE-2026-151937 not in KEV).

### F11 Editorial / less-is-more flags

#1 · 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · "updates[] record 2026-12-16T04:44:27Z summary: 'TeamViewer's bulletin TV-2026-1017, last updated 2026-12-15, now publishes the attack requirements: an attacker must know the target's TeamViewer ID ... LAN-only installations may also be affected. The fixed-versions table now lists 15.84.2 for the iOS builds ...'"
  Delta 13 is only half applied. The iteration 5 finding asked that the record summary of the 2026-12-16 update state the Conditional Access layer its section states ('Customers using Conditional Access get an additional layer, because exploitation is then limited to connections the defined rules permit', cited to the bulletin, whose Attack requirements row says so). The fix added the clause to the frontmatter summary, but the updates[] summary still omits it, so the record summary states less than the section (check 10d). Add a short Conditional Access clause to that record summary, or accept it as advisory.
  class: revision

### Verdict

CLEAN

Coverage: not assessed (fix-check, no whole-run checks); no missed angle raised
Claims: 25 in scope, 25 with a verdict row (ok 25)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution
  url_or_quote: "updates[] record 2026-12-16T04:44:27Z summary: 'TeamViewer's bulletin TV-2026-1017, last updated 2026-12-15, now publishes the attack requirements: an attacker must know the target's TeamViewer ID ... LAN-only installations may also be affected. The fixed-versions table now lists 15.84.2 for the iOS builds ...'"
  summary: "Delta 13 is only half applied. The iteration 5 finding asked that the record summary of the 2026-12-16 update state the Conditional Access layer its section states ('Customers using Conditional Access get an additional layer, because exploitation is then limited to connections the defined rules permit', cited to the bulletin, whose Attack requirements row says so). The fix added the clause to the frontmatter summary, but the updates[] summary still omits it, so the record summary states less than the section (check 10d). Add a short Conditional Access clause to that record summary, or accept it as advisory."
```

## Retro

Scope rows for long summaries (Brotli, NetScaler) carry only two pointer passages, so each needs several extra page reads for the other clauses; a per-clause passage list would save calls.
Siemens ProductCERT extracts drop the product-name column, so a product-by-product fix check needs the raw html text; a table-aware extract would help.

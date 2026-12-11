**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:46:55Z · ended_at=2026-12-11T05:54:29Z · duration_seconds=454

## Verification report: 2026-12-11T0355Z-intel (iter3.s1, role post-fix)

### Deltas

- 5 N-able actions[0]/Defender takeaway: confirmed fixed. actions[0] carries only the versioned upgrade (server to Hotfix 5, Agents and Probes to 2026.4.1.40); the Legacy API check sits in the takeaway scoped to 'a server not yet upgraded'; no later-hotfix hedge remains in the entry (grep). Field Effect: 'HF3 permanently removes the Legacy API'; Huntback: 19 of 21 victim servers on build 2026.4.1.26.
- 14 Xerox sourcing_note: confirmed fixed. XRX26-022: 'Both vulnerabilities can be exploited by an unauthenticated remote attacker'; XRX26-016 v6 and v7 carry no CVSS and no exploitation or attacker-authentication statement.
- 15 Xerox v7 (2026-11-13): confirmed fixed. v7 is in sources[], summary, cves[], main analysis and the section; v7 text reads Ticketing Tool and Supplies Tracker Remediated, 'Our Product Security team has completed its review', Fiery 'November 9 - 23, 2026'. One residual (low confidence F3, claim 43a147f4ba): v7 relabels the WorkCentre and AltaLink C80xx/B80xx rows from 'Affected' (v6) to 'Mitigated', which the summary still words as 'stay affected'.
- 16 Xerox cves[CVE-2026-109618]: confirmed fixed. Ticketing Tool dropped from affected, fixed says remediated by Xerox (bulletin 2026-11-13), SPAR 122.xxx.056.31800 added from XRX26-022; CVSS 9.2 owned by XRX26-022; KEV added 2026-10-26.
- 17 Xerox cves[CVE-2026-109619]: confirmed fixed, identical to the CVE-2026-109618 row.

### F3 Citation does not support the claim

#1 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 43a147f4ba · "(low confidence) summary: "WorkCentre 3655, EC7836 and EC7856 and the newly listed AltaLink C8030 to C8070, AltaLink B8045 to B8090, EC8036 and EC8056 stay affected with a system software patch that Xerox says reduces exposure" (https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf)"
  (low confidence) The summary says XRX26-016 leaves these rows 'affected', the label of revision v6 (2026-11-06: 'Xerox WorkCentre 3655, EC7836, EC7856 Affected A System Software Patch to Reduce Exposure'). The current revision v7 (2026-11-13) labels the same rows 'Mitigated A System Software Patch to Reduce Exposure to PHP2Shell Vulnerabilities is available' (still under the 'Affected Products' heading, so the claim may stand), and the 2026-12-11 section names the v7 changes (Ticketing Tool, Supplies Tracker) but not this relabel. Say 'mitigated by an exposure-reducing patch, no fix' or name the v6 label with its date.
  class: revision

### F11 Editorial / less-is-more flags

#2 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim cf4e133ba8 · "N-able has not yet published a definitive indicator-of-compromise procedure for the new claims (and the record summary: "N-able has no definitive indicator-of-compromise procedure for them")"
  Changeable status with no 'as of' date: the statement comes from the page's 'Update: December 9, 2026' block (dateModified 2026-12-09) but the clause is labelled [N-able, 2026-12-07] and the record summary states it in the present tense. Add 'as of 2026-12-09' to the section clause and the record summary.
  class: revision

### Verdict

CLEAN

Coverage: no missed angle found (run record checked: 13 updated ids, 4 new entries and the four KEV additions of 2026-12-10 match the record; Azure APIM CVE-2026-139934 and the December Patch Tuesday zero-days are already stored; the Citrix CTX697390 borderline-drop is a defensible call)
Claims: 56 in scope, 56 with a verdict row (F3 1, ok 55)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: 43a147f4ba
  url_or_quote: "(low confidence) summary: \"WorkCentre 3655, EC7836 and EC7856 and the newly listed AltaLink C8030 to C8070, AltaLink B8045 to B8090, EC8036 and EC8056 stay affected with a system software patch that Xerox says reduces exposure\" (https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bulletin-XRX26-016-for-PHP2Shell-Vulnerabilities-CVE-2026-109618-and-CVE-2026-109619-v7.pdf)"
  summary: "(low confidence) The summary says XRX26-016 leaves these rows 'affected', the label of revision v6 (2026-11-06: 'Xerox WorkCentre 3655, EC7836, EC7856 Affected A System Software Patch to Reduce Exposure'). The current revision v7 (2026-11-13) labels the same rows 'Mitigated A System Software Patch to Reduce Exposure to PHP2Shell Vulnerabilities is available' (still under the 'Affected Products' heading, so the claim may stand), and the 2026-12-11 section names the v7 changes (Ticketing Tool, Supplies Tracker) but not this relabel. Say 'mitigated by an exposure-reducing patch, no fix' or name the v6 label with its date."
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: cf4e133ba8
  url_or_quote: "N-able has not yet published a definitive indicator-of-compromise procedure for the new claims (and the record summary: \"N-able has no definitive indicator-of-compromise procedure for them\")"
  summary: "Changeable status with no 'as of' date: the statement comes from the page's 'Update: December 9, 2026' block (dateModified 2026-12-09) but the clause is labelled [N-able, 2026-12-07] and the record summary states it in the present tense. Add 'as of 2026-12-09' to the section clause and the record summary."
```

## Retro

The Xerox PDF cache files are JSON with the whole text in one string, so a line-oriented grep returns a single 4000-character line; a decoded flat copy per PDF would make the page-by-page grep as cheap as for HTML bodies.
The brief's note that v6 already carried 'mitigated' rows for the WorkCentre and AltaLink C80xx/B80xx models is wrong: v6 labels them 'Affected', v7 'Mitigated'.

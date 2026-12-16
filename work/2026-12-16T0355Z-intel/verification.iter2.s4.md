**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:21:08Z · ended_at=2026-12-16T05:25:00Z · duration_seconds=232

## Verification report: 2026-12-16T0355Z-intel (iter2.s4, role post-fix)

### Deltas

- 19 (F18 FortiWeb actions[1]): hardening half dropped, action is now the bounded compromise check naming reachable-GUI affected builds and the administrator-account / configuration-change artifact; Censys carries the account-survives-upgrade and review advice. Confirmed fixed; one scope-wording residual filed (2db459a44c, low confidence).
- 20 (F11 FortiWeb record summary): record summary now reads 'Censys writes that Fortinet still lists the flaw as not known to be exploited', matching the section; the raw PSIRT page also prints 'Known Exploited | No' (Updated Date Dec 14, 2026), which the extract dropped. Confirmed fixed.
- 37 (F14 Bedag provisional licence): section now says 'St. Gallen lets licence seekers order a provisional fishing licence', which sg.ch states ('ein provisorisches Patent bestellen'); no 'the cantons run a manual fallback' wording remains in body or section. Confirmed fixed.
- 39 (F13 Bedag widened scope): Defender takeaway now says 'a second, possibly separate attack on a six-canton shared system has been reported and Inside IT calls the link between the two attacks unclear'; Inside IT: 'ebenfalls einen Cyberangriff gemeldet ... Ob ein Zusammenhang zwischen den Angriffen besteht, ist unklar'. Confirmed fixed.

### F3 Citation does not support the claim

#1 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · claim 14aedf0764 · "because public proof-of-concept code creates an administrator without credentials and the sources disagree on whether the flaw has been used ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/))"
  (low confidence) The Censys page carries one side only: 'Fortinet lists the flaw as not known to be exploited, and no public reports of exploitation were found as of December 15, 2026'; it never mentions NCSC-CH's 'exploited according to Fortinet', so the clause 'the sources disagree' is not carried by the page that ends the sentence. The disagreement is cited to the PSIRT and NCSC-CH pages in the second paragraph; either cite those two here or end the Censys citation after the proof-of-concept clause.
  class: exploitation

#2 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · claim 2db459a44c · "any FortiWeb whose GUI was reachable from an untrusted network while it ran an affected build"
  (low confidence) Censys scopes the check as 'If a management GUI was reachable while the appliance ran an affected build, review its administrator accounts and recent configuration changes after upgrading', and NCSC-CH's post-upgrade line carries no network qualifier either. 'From an untrusted network' (and 'from outside a management network' in the Defender takeaway, claim 14aedf0764) narrows the population the check applies to, which excludes an appliance whose GUI was reachable only from an internal network where the PoC works the same. Use the page's 'reachable' wording, or name the narrowing as the entry's own judgement.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (run-record whole-run checks belong to shard s1)
Claims: 34 in scope, 34 with a verdict row (F3 2, ok 32)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
  claim_id: "14aedf0764"
  url_or_quote: "because public proof-of-concept code creates an administrator without credentials and the sources disagree on whether the flaw has been used ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/))"
  summary: "(low confidence) The Censys page carries one side only: 'Fortinet lists the flaw as not known to be exploited, and no public reports of exploitation were found as of December 15, 2026'; it never mentions NCSC-CH's 'exploited according to Fortinet', so the clause 'the sources disagree' is not carried by the page that ends the sentence. The disagreement is cited to the PSIRT and NCSC-CH pages in the second paragraph; either cite those two here or end the Censys citation after the proof-of-concept clause."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
  claim_id: "2db459a44c"
  url_or_quote: "any FortiWeb whose GUI was reachable from an untrusted network while it ran an affected build"
  summary: "(low confidence) Censys scopes the check as 'If a management GUI was reachable while the appliance ran an affected build, review its administrator accounts and recent configuration changes after upgrading', and NCSC-CH's post-upgrade line carries no network qualifier either. 'From an untrusted network' (and 'from outside a management network' in the Defender takeaway, claim 14aedf0764) narrows the population the check applies to, which excludes an appliance whose GUI was reachable only from an internal network where the PoC works the same. Use the page's 'reachable' wording, or name the narrowing as the entry's own judgement."
```

## Retro

The extract of the Fortinet PSIRT page drops the 'Known Exploited' table row that the raw html.txt carries; the scope's other-file pointer is what settled it, so a grep of the raw copy should be the first step on any vendor-PSIRT claim.
none other: the scope passages were well located and one page read per source sufficed.

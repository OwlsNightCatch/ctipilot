**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-04T04:36:01Z · ended_at=2026-12-04T04:40:34Z · duration_seconds=273

## Verification report: 2026-12-04T0355Z-intel (iter1.s3, role first)

### F3 Citation does not support the claim

#1 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · claim b0353c459b · "Distribution status as read on 2026-12-03: Red Hat issued fixed kernels for RHEL 9 ... after RHEL 8 and the Extended Update Support and SAP streams, and lists RHEL 6 as not affected and the OpenShift CoreOS images as affected ([Red Hat, 2026-11-19](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json))"
  The paragraph is dated 'as read on 2026-12-03', but the RHEL 6 'not affected' clause comes from the 2026-12-04 re-read (the Correction section says 'now lists', the record summary says 're-read on 2026-12-04, lists RHEL 6 as not affected, where the entry described it as affected'). Red Hat's JSON (package_state: Red Hat Enterprise Linux 6, fix_state 'Not affected') is a living page, so the clause about its current state must name the day it was read. Fix: state 'as read on 2026-12-04' for the Red Hat record (and keep 2026-12-03 only for the sources not re-read, such as Ubuntu and Debian), or split the RHEL 6 and OpenShift clause out with its own read date.
  class: date

#2 · 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie · claim a60489607e · "After the victim approves the code, the operator redeems it against the device registration service and registers an Entra-joined device"
  (low confidence) 'redeems it' has the code as its antecedent. Huntress says the victim's approval hands tokens over and 'The threat actor immediately redeemed that token, targeting the device registration service' (and 'handing access and refresh tokens to the threat actor'). The code is not redeemed at the device registration service. Fix: 'redeems the resulting token against the device registration service'.
  class: attribution

### F11 Editorial / less-is-more flags

#4 · 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie · claim 26704d262b · "The entry now carries that post-takeover step, Huntress's hunt for it and a second action."
  The last sentence of the update record's summary narrates the edit (the entry, 'a second action' is the actions[] field) instead of stating the finding; the section states no such thing (check 10d, 18). Fix: end the summary after the Primary Refresh Token sentence, or state the delta itself (e.g. the hunt: audit-log registrations with the stale ROADtools build and no hardware identifiers).

#5 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · claim afa3e91b89 · "no update yet"
  Title ('no update yet'), headline ('exploited with no update') and summary ('has no security update yet') state a status that can change without an as-of date. The advisory, read 2026-12-04, still prints Revision 1.0, Last Updated 2026-12-02 and 'Security updates are in development'. Fix: add 'as of 2026-12-04 the advisory is still revision 1.0 with no fixed release' once in the body or summary.
  class: date

### F13 Analytical link as fact

#3 · 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie · claim 856a05b107 · "Mail that appears to come from a known contact leads the reader to type a code on a genuine Microsoft sign-in page, which gives the attacker access without the password, and Huntress reports that operators then register their own Entra devices whose tokens survive a password reset until the device is deleted."
  (low confidence) The sentence chains the Vaud campaign's lure to Huntress's registered-device step with 'operators'. Huntress describes a separate November campaign (305 organisations, Adobe-protected NDA lure, sign-ins mostly from US and UK broadband) and names no Swiss victim; neither the canton nor BACS reports any device registration. The body and sourcing_note say so, the frontmatter summary does not. Fix: attribute the step to Huntress's own campaign ('Huntress reports from a separate November campaign at 305 organisations that operators register...') so the summary does not imply Swiss victims had devices registered.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 4)

Coverage: no missed angle found within shard s3 (whole-run checks 19 and 20 belong to s1); the Mitel entry declares MISA-2026-0012 in references[] as a distinct advisory, coverage_lookup shows no other entry for MISA-2026-0015 and no entry for the Huntress page other than the updated Vaud entry
Claims: 31 in scope, 31 with a verdict row (F13 1, F3 2, ok 28)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  claim_id: b0353c459b
  url_or_quote: "Distribution status as read on 2026-12-03: Red Hat issued fixed kernels for RHEL 9 ... after RHEL 8 and the Extended Update Support and SAP streams, and lists RHEL 6 as not affected and the OpenShift CoreOS images as affected ([Red Hat, 2026-11-19](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json))"
  summary: "The paragraph is dated 'as read on 2026-12-03', but the RHEL 6 'not affected' clause comes from the 2026-12-04 re-read (the Correction section says 'now lists', the record summary says 're-read on 2026-12-04, lists RHEL 6 as not affected, where the entry described it as affected'). Red Hat's JSON (package_state: Red Hat Enterprise Linux 6, fix_state 'Not affected') is a living page, so the clause about its current state must name the day it was read. Fix: state 'as read on 2026-12-04' for the Red Hat record (and keep 2026-12-03 only for the sources not re-read, such as Ubuntu and Debian), or split the RHEL 6 and OpenShift clause out with its own read date."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie
  claim_id: a60489607e
  url_or_quote: "After the victim approves the code, the operator redeems it against the device registration service and registers an Entra-joined device"
  summary: "(low confidence) 'redeems it' has the code as its antecedent. Huntress says the victim's approval hands tokens over and 'The threat actor immediately redeemed that token, targeting the device registration service' (and 'handing access and refresh tokens to the threat actor'). The code is not redeemed at the device registration service. Fix: 'redeems the resulting token against the device registration service'."
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie
  claim_id: 856a05b107
  url_or_quote: "Mail that appears to come from a known contact leads the reader to type a code on a genuine Microsoft sign-in page, which gives the attacker access without the password, and Huntress reports that operators then register their own Entra devices whose tokens survive a password reset until the device is deleted."
  summary: "(low confidence) The sentence chains the Vaud campaign's lure to Huntress's registered-device step with 'operators'. Huntress describes a separate November campaign (305 organisations, Adobe-protected NDA lure, sign-ins mostly from US and UK broadband) and names no Swiss victim; neither the canton nor BACS reports any device registration. The body and sourcing_note say so, the frontmatter summary does not. Fix: attribute the step to Huntress's own campaign ('Huntress reports from a separate November campaign at 305 organisations that operators register...') so the summary does not imply Swiss victims had devices registered."
- code: F11
  category: editorial-advisory
  entry: 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie
  claim_id: 26704d262b
  url_or_quote: "The entry now carries that post-takeover step, Huntress's hunt for it and a second action."
  summary: "The last sentence of the update record's summary narrates the edit (the entry, 'a second action' is the actions[] field) instead of stating the finding; the section states no such thing (check 10d, 18). Fix: end the summary after the Primary Refresh Token sentence, or state the delta itself (e.g. the hunt: audit-log registrations with the stale ROADtools build and no hardware identifiers)."
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  claim_id: afa3e91b89
  url_or_quote: "no update yet"
  summary: "Title ('no update yet'), headline ('exploited with no update') and summary ('has no security update yet') state a status that can change without an as-of date. The advisory, read 2026-12-04, still prints Revision 1.0, Last Updated 2026-12-02 and 'Security updates are in development'. Fix: add 'as of 2026-12-04 the advisory is still revision 1.0 with no fixed release' once in the body or summary."
```

## Retro

The Acronis/JS-shell note in the brief did not concern shard s3; pages here were all cached and readable, so each page cost one grep call.
The Red Hat hydra JSON extract is long (about 230 lines of release rows), so locating package_state needed a second sed call; a grep recipe for package_state in the scope passages would save a call.
none beyond that

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-06T15:35:38Z · ended_at=2026-12-06T15:52:46Z · duration_seconds=1028

## Verification report: 2026-12-06T1406Z-audit (iter1.s2, role first)

### F3 Citation does not support the claim

#1 · 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · claim 774ecfcb34 · "Tenable's update of 2026-11-18 added that as of that date Red Hat and Ubuntu had released no fix and Debian had fixed only its unstable branch"
  (low confidence) The cached Tenable FAQ (modified 2026-12-02) lists the 2026-11-18 update as adding 'fixed builds from other Java distributions, mitigation guidance from Keycloak' and the 2026-11-19 update as 'updated fixed builds from Linux distributions'; it carries no 'no fix yet' status for Red Hat, Ubuntu or Debian and now says 'Ubuntu released fixes for its openjdk-17, openjdk-21, openjdk-25 and openjdk-27 packages on November 18'. The Keycloak half is carried (revision note plus 'On November 18, the Keycloak project recommended ...'), the distribution half of the 2026-11-18 version cannot be read on the page as it stands (the Wayback copy was not reachable). Re-read the passage or word it as Tenable's FAQ 'as read on 2026-11-19, before its revision of that day'.
  class: revision

### F4 Unsupported / hallucinated facts

#2 · 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day · claim fd6903df09 · "which grew between reads (216 attempts from 21 addresses on 2026-11-28, 1,841 from 111 for 27 to 30 November in the blog revised on 2026-12-01)"
  (low confidence) No cached Previdian page carries 216 attempts from 21 addresses: the tracker (https://previdian.com/VULN-2026-0010) prose says 'Previdian sensors recorded 22 exploitation attempts from 1 unique attacker IP beginning on 2026-11-27' beside counters of 1,841 and 111, and the blog says 'The initial 22 attempts' and 1,841 from 111. The figure survives from the earlier note ('216 attempts from 21 addresses on its tracker page read on 2026-11-28 at about 04:35 UTC') but the rewrite dropped that read provenance, so the note now states it as page content. Restore the 'tracker page as read on 2026-11-28' wording or drop the 216/21 figure.
  class: count

### F11 Editorial / less-is-more flags

#3 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim 8bd4122474 · "The sourcing note no longer says the Midnight Blue page's metadata carries 2026-11-07: the page prints only November 2026, and the 2026-11-11 date the entry uses is the one BSI gives."
  The correction record's summary names only the Midnight Blue date change, but the sourcing_note was rewritten from about 25 lines to six (the BFMTV-alone, Ransom-ISAC, Unit 42, Reuters/NBC, Sekoia, Dixell and CERT-FR-revision provenance caveats are gone). The summary understates the change (check 10d); either state the shortening in the record or restore the caveats the body still relies on.

#4 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim a8a9674c4f · "the claim that N-able had no fix for the new exploits is dropped from the 2026-11-13 update because Tenable's revised FAQ no longer carries it"
  Reader-facing section narrates its own edits to earlier sections (what was 'dropped' and why); the record summary adds 'Two earlier Tenable-sourced clauses are re-cited to N-able or dropped, and N-able's and Tenable's living pages carry their own page dates.' Composition rationale belongs in an internal record, not the section.

#5 · 2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev · claim 08e39e2de2 · "can no longer be checked and has been taken out of that update."
  Reader-facing correction section narrates the removal of text from the 2026-10-03 update; the fact a reader needs (the Live Protect guide URL now returns a not-found page, so the monitoring/enforce description is unverified) can be stated without describing the edit.

#7 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · "Update 2026-12-06T14:51:52Z record summary: 'Cisco's advisory version 1.9 (2026-12-03) moves UCS Director to not affected and adds Intersight, ... Veeam's KB4976 was published on 2026-11-20.'"
  The body diff also deletes the Unit 42 clause from the Defender takeaway ('and, if it stays on elsewhere, leaves connection pressure ([Unit 42, 2026-11-24] ...)'), 'of 2026-11-23' after nginx 1.31.10 and 1.30.8, and '(translated from German)' after the CERT.at sentence; the record summary and the section state none of these. A deleted clause with no record line is a silent edit in spirit (check 10g/10d); name it in the summary or an internal record.

### F18 Action-item discipline

#6 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim a566218082 · "on any server that had the Legacy API on check the web logs for POST requests to the Axis endpoint /dms/services/ServerUI carrying a SOAP fault and the host for a symlink at the N-central flag file path"
  (pre-existing) actions[0] bundles the upgrade with the hunt that the body's Detection line already gives ('For 4EverAble2Shell, Huntback names POST requests to the Axis endpoint /dms/services/ServerUI, a symlink at the N-central flag file path ...'); only the Hotfix 3 to Hotfix 4 wording changed this fire. Keep the upgrade/Legacy-API action, drop the restated detection.

### Verdict

CLEAN

Coverage: not assessed in shard s2 (checks 19 and 20 belong to shard s1); within the shard no missed angle surfaced
Claims: 68 in scope, 68 with a verdict row (F3 1, F4 1, ok 66)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  claim_id: 774ecfcb34
  url_or_quote: "Tenable's update of 2026-11-18 added that as of that date Red Hat and Ubuntu had released no fix and Debian had fixed only its unstable branch"
  summary: "(low confidence) The cached Tenable FAQ (modified 2026-12-02) lists the 2026-11-18 update as adding 'fixed builds from other Java distributions, mitigation guidance from Keycloak' and the 2026-11-19 update as 'updated fixed builds from Linux distributions'; it carries no 'no fix yet' status for Red Hat, Ubuntu or Debian and now says 'Ubuntu released fixes for its openjdk-17, openjdk-21, openjdk-25 and openjdk-27 packages on November 18'. The Keycloak half is carried (revision note plus 'On November 18, the Keycloak project recommended ...'), the distribution half of the 2026-11-18 version cannot be read on the page as it stands (the Wayback copy was not reachable). Re-read the passage or word it as Tenable's FAQ 'as read on 2026-11-19, before its revision of that day'."
- code: F4
  category: hallucinated-fact
  class: count
  entry: 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day
  claim_id: fd6903df09
  url_or_quote: "which grew between reads (216 attempts from 21 addresses on 2026-11-28, 1,841 from 111 for 27 to 30 November in the blog revised on 2026-12-01)"
  summary: "(low confidence) No cached Previdian page carries 216 attempts from 21 addresses: the tracker (https://previdian.com/VULN-2026-0010) prose says 'Previdian sensors recorded 22 exploitation attempts from 1 unique attacker IP beginning on 2026-11-27' beside counters of 1,841 and 111, and the blog says 'The initial 22 attempts' and 1,841 from 111. The figure survives from the earlier note ('216 attempts from 21 addresses on its tracker page read on 2026-11-28 at about 04:35 UTC') but the rewrite dropped that read provenance, so the note now states it as page content. Restore the 'tracker page as read on 2026-11-28' wording or drop the 216/21 figure."
- code: F11
  category: editorial-advisory
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: 8bd4122474
  url_or_quote: "The sourcing note no longer says the Midnight Blue page's metadata carries 2026-11-07: the page prints only November 2026, and the 2026-11-11 date the entry uses is the one BSI gives."
  summary: "The correction record's summary names only the Midnight Blue date change, but the sourcing_note was rewritten from about 25 lines to six (the BFMTV-alone, Ransom-ISAC, Unit 42, Reuters/NBC, Sekoia, Dixell and CERT-FR-revision provenance caveats are gone). The summary understates the change (check 10d); either state the shortening in the record or restore the caveats the body still relies on."
- code: F11
  category: editorial-advisory
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: a8a9674c4f
  url_or_quote: "the claim that N-able had no fix for the new exploits is dropped from the 2026-11-13 update because Tenable's revised FAQ no longer carries it"
  summary: "Reader-facing section narrates its own edits to earlier sections (what was 'dropped' and why); the record summary adds 'Two earlier Tenable-sourced clauses are re-cited to N-able or dropped, and N-able's and Tenable's living pages carry their own page dates.' Composition rationale belongs in an internal record, not the section."
- code: F11
  category: editorial-advisory
  entry: 2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev
  claim_id: 08e39e2de2
  url_or_quote: "can no longer be checked and has been taken out of that update."
  summary: "Reader-facing correction section narrates the removal of text from the 2026-10-03 update; the fact a reader needs (the Live Protect guide URL now returns a not-found page, so the monitoring/enforce description is unverified) can be stated without describing the edit."
- code: F18
  category: action-item-discipline
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: a566218082
  url_or_quote: "on any server that had the Legacy API on check the web logs for POST requests to the Axis endpoint /dms/services/ServerUI carrying a SOAP fault and the host for a symlink at the N-central flag file path"
  summary: "(pre-existing) actions[0] bundles the upgrade with the hunt that the body's Detection line already gives ('For 4EverAble2Shell, Huntback names POST requests to the Axis endpoint /dms/services/ServerUI, a symlink at the N-central flag file path ...'); only the Hotfix 3 to Hotfix 4 wording changed this fire. Keep the upgrade/Legacy-API action, drop the restated detection."
- code: F11
  category: editorial-advisory
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  url_or_quote: "Update 2026-12-06T14:51:52Z record summary: 'Cisco's advisory version 1.9 (2026-12-03) moves UCS Director to not affected and adds Intersight, ... Veeam's KB4976 was published on 2026-11-20.'"
  summary: "The body diff also deletes the Unit 42 clause from the Defender takeaway ('and, if it stays on elsewhere, leaves connection pressure ([Unit 42, 2026-11-24] ...)'), 'of 2026-11-23' after nginx 1.31.10 and 1.30.8, and '(translated from German)' after the CERT.at sentence; the record summary and the section state none of these. A deleted clause with no record line is a silent edit in spirit (check 10g/10d); name it in the summary or an internal record."
```

## Retro

Living pages (Tenable FAQ, Previdian tracker, Cisco PSIRT) carry only their latest revision in the cache, so claims about an earlier revision's content (Tenable 2026-11-18, Previdian 216/21 on 2026-11-28, Cisco v1.13) are unreadable; the scope could tag such 'as of an earlier revision' claims so the verifier knows up front the page cannot settle them.
cves[] rows and record-summary rows carry no pre-located passage; a pointer to the CNA record or the response matrix row for each would save the lookups (F5 branch ranges needed the cveawg API, Broadcom the matrix table).
none beyond that

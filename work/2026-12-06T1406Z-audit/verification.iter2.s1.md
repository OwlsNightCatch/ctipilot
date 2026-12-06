**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-06T16:01:08Z · ended_at=2026-12-06T16:27:08Z · duration_seconds=1560

## Verification report: 2026-12-06T1406Z-audit (iter2.s1, role post-fix)

### Deltas

- 1 (Mitel sourcing note), 9 (Java4Shell Tenable attribution): entries are in shard s2, not read here.
- 3 Shibboleth: confirmed fixed. cves[CVE-2026-145755] (CVSS 4.0 9.1, OpenSAML C++ before 3.3.2, SP 3.6.1 on Windows), the body sentence and the correction section match EUVD-2026-145859 (published Dec 6, 2026 08:07, 'CVSS 4.0 base score 9.1'); cves_seen gained the id, but the audit report still says cves_seen is unchanged (finding #1).
- 4 Azure APIM: confirmed fixed. cves status [exploited, cisa-kev] and the section sentence match CISA's alert of 2026-12-04 and the KEV catalogue row (added 2026-12-04); the tags list still lacks cisa-kev (finding #11, low confidence).
- 6 BACS: confirmed fixed. The sourcing_note now says the page 'gives no case count and names no sector, victim or entry point'; the BACS page states 'at least two sectors' without naming any, and names no case count.
- 10 Cacti: the sourcing_note now dates the 216 attempts from 21 addresses as the tracker's counters 'as read on 2026-11-28' (it was in the committed entry's note too); the live tracker now reads 1,841 attempts and 111 IPs and Wayback is unreachable, so that one figure is unreadable, not contradicted; 1,841 from 111 on the blog revised 2026-12-01 is confirmed.
- 12 N-able: the section states the fact without narrating the edit and the record summary dropped the composition sentence; one residual wording point is finding #8 (low confidence).
- 14 N-able actions[0] (declined, pre-existing F18): the restatement is still there; carried as an advisory (finding #9).

### F4 Unsupported / hallucinated facts

#1 · docs/audits/2026-12-06-quality-audit · "No new entry; `state/cves_seen.json` unchanged (no CVE added to or removed from an entry). (section 7, Records)"
  state/cves_seen.json is modified on disk: `git diff HEAD -- state/cves_seen.json` adds CVE-2026-145755 (first_seen 2026-12-06, primary_source_url shibboleth.net secadv_20261130.txt) and moves last_updated to 2026-12-06. The report's own facts line says 'cves_seen +1 new, 0 bumped' and section 3 says '(cves_seen +1)'. Fix: say state/cves_seen.json gained CVE-2026-145755 (Shibboleth), not 'unchanged'.
  class: count

#2 · docs/audits/2026-12-06-quality-audit · "`page-checks.txt` raised 18 WARNs over the window, all resolved: the Cacti quote, the SAP tagesschau page, Brotli NX-OS 9.3.19, vCenter 9.0.2.0300, twelve F5 affected-range rows and the N-able page date (section 1)"
  work/2026-12-06T1406Z-audit/page-checks.txt closes with 'summary: 5 pass · 17 warn · 0 fail' and holds 17 ' WARN' rows (2 quote-literal, 14 field-tokens, 1 source-date); the report's own list sums to 17 (1+1+1+1+12+1). The 18 comes from counting the 'WARNINGS (not blocking…' footer line. Fix: 17.
  class: count

#3 · docs/audits/2026-12-06-quality-audit · "**G1 (vulnerabilities), 24 items.** … **G3 (research), 11 items.** (section 4, Correctly droppable)"
  The bullets under G1 enumerate 26 items (#1 to #27 except the recovered #5; findings.G1.yaml holds 27 items) and under G3 12 items (#1, #3 to #13; findings.G3.yaml holds 13, #2 recovered). 26+15+12 = 53 is what the same section states ('the other 53 fail PD-11 today'); 24+15+11 = 50 contradicts it. Fix: G1 26 items, G3 12 items.
  class: count

#4 · docs/audits/2026-12-06-quality-audit · "`correction` with section; main analysis trimmed to 547 words (section 3, Cisco Catalyst SD-WAN Manager row)"
  `python3 tools/entry_record.py outline 2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev` prints 'main analysis 546/550 words (39 in citation anchors), headroom 4', and check_run._main_words gives 546. Fix: 546 (the Cacti figure of 548 holds).
  class: count

#6 · runs/2026-12-06/2026-12-06T1406Z-audit · "(low confidence) 'of the 8 non-clean in-scope entries that were publisher revisions, two were surfaced and set aside as churn (Cisco nginx v1.9, node-js v1.16) and six sat on page families the watch did not match' (run record, Revision watch)"
  (low confidence) node-js v1.16 is the Cisco row behind the 2026-11-07 Brotli entry, which is a carried lead outside the 43 truth-passed entries and outside the 12 non-clean ones (truth-T{A..E}.yaml hold no Brotli entry; report section 3 says '8 of 12 non-clean in-scope entries, plus Cacti and Brotli'). So the 2 + 6 = 8 split does not reconcile with the 8 of 12. Re-read and restate which entries make the eight.
  class: attribution

#7 · runs/2026-12-06/2026-12-06T1406Z-audit · "(low confidence) sub_agents G1 subagent_tokens 303246, G2 302331, G3 302164 (run record frontmatter)"
  (low confidence) work/2026-12-06T1406Z-audit/budget.tsv logs the same spawns at G1 267202, G2 204379 and G3 176475 (the truth-TA..TE rows agree in both files, and the 2026-11-29 audit's G rows agree too). One of the two sets is wrong; the 303K/302K/302K values appear nowhere else in work/. Reconcile against the completion notifications.
  class: count

### F11 Editorial / less-is-more flags

#5 · docs/audits/2026-12-06-quality-audit · "Tool, `tools/revision_watch.py`: two bullets (the `!` REVNOTE marker, the WATCH_RE additions) and 'Tests … (19 of 19 pass)' (section 7)"
  `git diff HEAD -- tools/revision_watch.py` also ships a third change the report and the run record never mention: NORM = 4 with _VOLATILE_V4 and _BULLET (reader 'Published Time:' headers, cookie banners and '*' versus '-' bullets stop counting as revisions; a norm-3 snapshot is still diffed the norm-3 way), with its own test test_reader_headers_cookie_banners_and_bullet_styles_are_not_revisions. The list of fixes shipped in this commit should name it.
  class: count

#8 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 924f16c54a · "(low confidence) 'The Intune and Remote Control shutdown in the 2026-11-14 update is N-able's own statement' (section 2026-12-06T14:54:49Z)"
  (low confidence) the phrase points at the entry's own '## Update — 2026-11-14T04:00:03Z' section, but the cited N-able page has no 2026-11-14 update (its sections are 2026-11-09, 11-12, 11-16 and 11-20; the shutdown sentence sits under 'What comes next'), so a reader can take it for an N-able update date. State the fact directly: 'N-able itself says it temporarily disabled the Intune integration and direct Remote Control'.
  class: revision

#10 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · claim 6279e88ac6 · "'two public proof-of-concept repositories now exist, though no in-the-wild exploitation is reported' (body, Defender takeaway)"
  A status that can change should read 'as of <date>': Ostorlab's page states 'no in-the-wild exploitation is reported, and the CVE is not in CISA KEV as of 2026-12-05', and this fire's section carries the date but the takeaway line does not. Add 'as of 2026-12-05'.
  class: modality

#11 · 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory · claim f3dcb5fbdf · "(low confidence) tags: ['cloud', 'actively-exploited', 'data-breach'] with cves[CVE-2026-139934].status ['exploited', 'cisa-kev']"
  (low confidence) the entry now carries CISA KEV status in cves[] but its tags list lacks `cisa-kev`, which the vCenter CVE-2026-123890 and Cisco SD-WAN CVE-2026-76504 entries carry beside the same status. Add the tag if that is the convention.
  class: exploitation

### F18 Action-item discipline

#9 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim a566218082 · "(pre-existing) actions[0]: '… on any server that had the Legacy API on check the web logs for POST requests to the Axis endpoint /dms/services/ServerUI carrying a SOAP fault and the host for a symlink at the N-central flag file path, treating a hit as a full compromise …'"
  (pre-existing) the action bundles the upgrade with the hunt that the body's Detection line already gives; the iteration-1 decline (text this fire did not change, carried to the next truth pass in the report's watch items) stands. Advisory only.

### Verdict

NEEDS_FIXES (truth: 4, editorial: 0, advisory: 7)

Coverage: no missed angle found (six KEV additions all covered and re-read with cisa-kev; one search for in-window Swiss public-sector incidents surfaced only items already in the store or undated)
Claims: 63 in scope, 63 with a verdict row (ok 62, unreadable 1)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  entry: docs/audits/2026-12-06-quality-audit
  url_or_quote: No new entry; `state/cves_seen.json` unchanged (no CVE added to or removed from an entry). (section 7, Records)
  summary: 'state/cves_seen.json is modified on disk: `git diff HEAD -- state/cves_seen.json` adds CVE-2026-145755 (first_seen 2026-12-06, primary_source_url shibboleth.net secadv_20261130.txt) and moves last_updated to 2026-12-06. The report''s own facts line says ''cves_seen +1 new, 0 bumped'' and section 3 says ''(cves_seen +1)''. Fix: say state/cves_seen.json gained CVE-2026-145755 (Shibboleth), not ''unchanged''.'
  class: count
- code: F4
  category: hallucinated-fact
  entry: docs/audits/2026-12-06-quality-audit
  url_or_quote: '`page-checks.txt` raised 18 WARNs over the window, all resolved: the Cacti quote, the SAP tagesschau page, Brotli NX-OS 9.3.19, vCenter 9.0.2.0300, twelve F5 affected-range rows and the N-able page date (section 1)'
  summary: 'work/2026-12-06T1406Z-audit/page-checks.txt closes with ''summary: 5 pass · 17 warn · 0 fail'' and holds 17 ''  WARN'' rows (2 quote-literal, 14 field-tokens, 1 source-date); the report''s own list sums to 17 (1+1+1+1+12+1). The 18 comes from counting the ''WARNINGS (not blocking…'' footer line. Fix: 17.'
  class: count
- code: F4
  category: hallucinated-fact
  entry: docs/audits/2026-12-06-quality-audit
  url_or_quote: '**G1 (vulnerabilities), 24 items.** … **G3 (research), 11 items.** (section 4, Correctly droppable)'
  summary: 'The bullets under G1 enumerate 26 items (#1 to #27 except the recovered #5; findings.G1.yaml holds 27 items) and under G3 12 items (#1, #3 to #13; findings.G3.yaml holds 13, #2 recovered). 26+15+12 = 53 is what the same section states (''the other 53 fail PD-11 today''); 24+15+11 = 50 contradicts it. Fix: G1 26 items, G3 12 items.'
  class: count
- code: F4
  category: hallucinated-fact
  entry: docs/audits/2026-12-06-quality-audit
  url_or_quote: '`correction` with section; main analysis trimmed to 547 words (section 3, Cisco Catalyst SD-WAN Manager row)'
  summary: '`python3 tools/entry_record.py outline 2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev` prints ''main analysis 546/550 words (39 in citation anchors), headroom 4'', and check_run._main_words gives 546. Fix: 546 (the Cacti figure of 548 holds).'
  class: count
- code: F11
  category: editorial-advisory
  entry: docs/audits/2026-12-06-quality-audit
  url_or_quote: 'Tool, `tools/revision_watch.py`: two bullets (the `!` REVNOTE marker, the WATCH_RE additions) and ''Tests … (19 of 19 pass)'' (section 7)'
  summary: '`git diff HEAD -- tools/revision_watch.py` also ships a third change the report and the run record never mention: NORM = 4 with _VOLATILE_V4 and _BULLET (reader ''Published Time:'' headers, cookie banners and ''*'' versus ''-'' bullets stop counting as revisions; a norm-3 snapshot is still diffed the norm-3 way), with its own test test_reader_headers_cookie_banners_and_bullet_styles_are_not_revisions. The list of fixes shipped in this commit should name it.'
  class: count
- code: F4
  category: hallucinated-fact
  entry: runs/2026-12-06/2026-12-06T1406Z-audit
  url_or_quote: (low confidence) 'of the 8 non-clean in-scope entries that were publisher revisions, two were surfaced and set aside as churn (Cisco nginx v1.9, node-js v1.16) and six sat on page families the watch did not match' (run record, Revision watch)
  summary: (low confidence) node-js v1.16 is the Cisco row behind the 2026-11-07 Brotli entry, which is a carried lead outside the 43 truth-passed entries and outside the 12 non-clean ones (truth-T{A..E}.yaml hold no Brotli entry; report section 3 says '8 of 12 non-clean in-scope entries, plus Cacti and Brotli'). So the 2 + 6 = 8 split does not reconcile with the 8 of 12. Re-read and restate which entries make the eight.
  class: attribution
- code: F4
  category: hallucinated-fact
  entry: runs/2026-12-06/2026-12-06T1406Z-audit
  url_or_quote: (low confidence) sub_agents G1 subagent_tokens 303246, G2 302331, G3 302164 (run record frontmatter)
  summary: (low confidence) work/2026-12-06T1406Z-audit/budget.tsv logs the same spawns at G1 267202, G2 204379 and G3 176475 (the truth-TA..TE rows agree in both files, and the 2026-11-29 audit's G rows agree too). One of the two sets is wrong; the 303K/302K/302K values appear nowhere else in work/. Reconcile against the completion notifications.
  class: count
- code: F11
  category: editorial-advisory
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: 924f16c54a
  url_or_quote: (low confidence) 'The Intune and Remote Control shutdown in the 2026-11-14 update is N-able's own statement' (section 2026-12-06T14:54:49Z)
  summary: '(low confidence) the phrase points at the entry''s own ''## Update — 2026-11-14T04:00:03Z'' section, but the cited N-able page has no 2026-11-14 update (its sections are 2026-11-09, 11-12, 11-16 and 11-20; the shutdown sentence sits under ''What comes next''), so a reader can take it for an N-able update date. State the fact directly: ''N-able itself says it temporarily disabled the Intune integration and direct Remote Control''.'
  class: revision
- code: F18
  category: action-item-discipline
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: a566218082
  url_or_quote: '(pre-existing) actions[0]: ''… on any server that had the Legacy API on check the web logs for POST requests to the Axis endpoint /dms/services/ServerUI carrying a SOAP fault and the host for a symlink at the N-central flag file path, treating a hit as a full compromise …'''
  summary: (pre-existing) the action bundles the upgrade with the hunt that the body's Detection line already gives; the iteration-1 decline (text this fire did not change, carried to the next truth pass in the report's watch items) stands. Advisory only.
- code: F11
  category: editorial-advisory
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  claim_id: 6279e88ac6
  url_or_quote: '''two public proof-of-concept repositories now exist, though no in-the-wild exploitation is reported'' (body, Defender takeaway)'
  summary: 'A status that can change should read ''as of <date>'': Ostorlab''s page states ''no in-the-wild exploitation is reported, and the CVE is not in CISA KEV as of 2026-12-05'', and this fire''s section carries the date but the takeaway line does not. Add ''as of 2026-12-05''.'
  class: modality
- code: F11
  category: editorial-advisory
  entry: 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory
  claim_id: f3dcb5fbdf
  url_or_quote: '(low confidence) tags: [''cloud'', ''actively-exploited'', ''data-breach''] with cves[CVE-2026-139934].status [''exploited'', ''cisa-kev'']'
  summary: (low confidence) the entry now carries CISA KEV status in cves[] but its tags list lacks `cisa-kev`, which the vCenter CVE-2026-123890 and Cisco SD-WAN CVE-2026-76504 entries carry beside the same status. Add the tag if that is the convention.
  class: exploitation
```

## Retro

The scope's pre-located passages were word-overlap pointers that often landed on page metadata (frontmatter and record rows), and the F5 cves rows carried none; I re-derived every passage by hand. Pre-locating by the claim's distinctive tokens, and listing the entry's sources[] pages on rows with no passage, would save most of the page work.
Every audit-report count (WARN total, cves_seen, subtotals, word counts) needed its own file read; a small tool printing the page-checks warn count, the git diff of state files and the entry_record outline counts for the updated entries would make that one call.
none further

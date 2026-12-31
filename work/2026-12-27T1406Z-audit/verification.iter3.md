**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T08:17:56Z · ended_at=2026-12-31T08:32:18Z · duration_seconds=862

## Verification report: 2026-12-27T1406Z-audit (iter3, role fix-check)

### Deltas

- #1 confirmed fixed: section and body carry the local-account condition and say RADIUS or LDAP writes no line
- #2 confirmed fixed: the record summary carries the condition
- #3 confirmed fixed: the section names Gmail or compromised mailboxes, as CERT Polska does
- #4 confirmed fixed: fire-review.md gives 28.6 h from event_date over 19 of 19
- #5 confirmed fixed: 65 is scoped to high and critical in both places
- #6 confirmed fixed: the report names Acronis' second post of 2026-12-29
- #7 partly: the drop line names the follow-up post, but 'the post late' now points at it (F4)
- #9 confirmed fixed: RS or PRA 25.3.3
- #11 confirmed fixed: 'did not know'
- #14 confirmed fixed: the record summary carries the hunt in web and DNS logs
- #17 confirmed fixed: recount gives nine new entries, eight from the severe rule
- #18 confirmed fixed: the update of 3 August is named
- #19 confirmed fixed: request body and the logs that show it
- #20 section fixed, but the sentence implies the patch covers 5.6.1 and the action is unchanged (two F8)
- #21 action and references confirmed; immediate_action keeps the August reason (F13) and the section cites the September update under the August label (F3)
- #22 confirmed fixed: PhantomKiller sentence in the record summary
- #36 confirmed fixed: 'Microsoft saw the campaign resume'
- #37 confirmed fixed: 'internet-facing devices, including'
- #38 confirmed fixed: the action carries ReliaQuest's VPN condition
- #43 confirmed fixed: the FSB tie is gone; 'infrastructure' dropped (F11)
- #44 confirmed fixed: Karma cited, 'user module' cut
- #46 confirmed fixed: 'can leave a line'
- #47 confirmed fixed: login URL sentence cut
- #54 confirmed fixed: body logs and query logs split
- #55 declined, stands
- #56 declined, pre-existing
- #61 confirmed fixed with #37
- #62 partial as recorded, record type cannot change
- #64 confirmed fixed: CVSS 9.2 without a version
- #66 declined, pre-existing
- #67 confirmed fixed: RS or PRA
- #78 confirmed fixed: sk185152 and sk185153 both give the range
- #83 declined, stands
- #84 confirmed fixed: sources remark cut
- #90 confirmed fixed: 'Among guests'
- #91 confirmed fixed: 'Among guests' in the record summary
- #93 declined, pre-existing
- #102 declined, stands

### F3 Citation does not support the claim

#1 · 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited · claim d8cc6bce48 · "Go to 2026.3 Hotfix 4, which closes the later zero-day CVE-2026-86218 ([Huntress, 2026-08-03](https://www.huntress.com/blog/n-able-vulnerability-exploitation))"
  The Hotfix 4 instruction and CVE-2026-86218 stand only in the page's "Update: 9/6/26 @ 7:30 AM ET" block, and the clause cites them under the label 2026-08-03 without naming that update. Fix: "Huntress's update of 6 September says to go to 2026.3 Hotfix 4, which closes the later zero-day CVE-2026-86218" (the date label stays).
  class: revision

#7 · 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster · "BeyondTrust cloud-hosted customers were already patched on 21 April 2026"
  (pre-existing) The vendor wording BleepingComputer quotes is "A patch has been applied to all RS/PRA cloud customers as of April 21, 2026", which gives a date by which, not the day of patching. Fix: "were already patched as of 21 April 2026".
  class: date

### F4 Unsupported / hallucinated facts

#2 · runs/2026-12-27/2026-12-27T1406Z-audit.md · "The 2026-12-31 fire dropped it on Acronis' follow-up post of 2026-12-29. The feed had listed the post late, and the planner is fixed."
  After the fix of iteration 2 finding 7, "the post" reads as the follow-up of 2026-12-29, which nothing shows was listed late. The audit report (section on CVE-2026-75604) says the late-listed post was the one of 12-21: "Acronis' feed did not list its post of 12-21 until after the 12-22 fire had read it". Fix: "The feed had listed the first post, of 12-21, late, and the planner is fixed."
  class: date

### F8 Needs more research

#4 · 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay · "Joomla 3 sites cannot install it. Their separate patch installs only over 5.6.1, so on any other version migrate or remove the extension"
  The new sentence reads as if a Joomla 3 site on 5.6.1 is covered by the patch. The September page says the patch "back-ported four of the five fixes" of that round (all five from 1.0.3), and the August page calls it "the Joomla 3 back-port of that September round". The file inclusion reaches "every version back to 5.5.0", and no cited page says the patch closes CVE-2026-65876 or CVE-2026-67285. Narrow fix: "Their separate patch carries only the September fixes and installs only over 5.6.1, a version the file inclusion also affects, so migrate or remove the extension."
  class: fix

#5 · 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay · "Update every SP Page Builder instance to 6.9.1; 6.7.1 leaves CVE-2026-65876 and CVE-2026-67285 open."
  The action drops the Joomla 3 condition: the September page says "Sites still on Joomla 3 cannot install it", so "every instance" cannot be done there. The fix of iteration 2 finding 20 changed only the section. Narrow fix: "Update every SP Page Builder instance outside Joomla 3 to 6.9.1".
  class: actions

### F11 Editorial / less-is-more flags

#6 · 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory · "while CERT Polska found a high overlap with the Static Tundra cluster"
  CERT Polska's overlap is one of infrastructure: it "shows a high degree of overlap with the infrastructure used by the activity cluster". The entry's sourcing note already says "infrastructure overlap". Fix: "a high infrastructure overlap with the Static Tundra cluster".
  class: attribution

### F13 Analytical link as fact

#3 · 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited · claim a70ae33f54 · "Upgrade every self-hosted N-central server to 2026.3 Hotfix 4 or later, even where Hotfix 1 to 3 is installed, because attackers without credentials gained administrative access and reached managed systems."
  The fix moved the version to Hotfix 4 and kept the August reason. The entry's own section says Hotfix 2 closes this flaw. Huntress gives Hotfix 4 for a "new vulnerability that has been exploited in the wild that is unrelated to the previously disclosed CVEs", so the August intrusions are no reason to move from Hotfix 2 or 3 to 4. Fix: "even where Hotfix 1 to 3 is installed: Hotfix 2 closes this flaw, Hotfix 4 the later exploited zero-day CVE-2026-86218." with the "because ..." clause removed.
  class: fix

### Verdict

NEEDS_FIXES (truth: 3, editorial: 2, advisory: 2)

Coverage: no missed angle found (fix-check: whole-run checks not run)
Claims: 40 in scope, 40 with a verdict row (F13 1, F3 1, ok 38)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  claim_id: "d8cc6bce48"
  url_or_quote: >-
    Go to 2026.3 Hotfix 4, which closes the later zero-day CVE-2026-86218 ([Huntress, 2026-08-03](https://www.huntress.com/blog/n-able-vulnerability-exploitation))
  summary: >-
    The Hotfix 4 instruction and CVE-2026-86218 stand only in the page's "Update: 9/6/26 @ 7:30 AM ET" block, and the clause cites them under the label 2026-08-03 without naming that update. Fix: "Huntress's update of 6 September says to go to 2026.3 Hotfix 4, which closes the later zero-day CVE-2026-86218" (the date label stays).
- code: F4
  category: hallucinated-fact
  class: date
  entry: runs/2026-12-27/2026-12-27T1406Z-audit.md
  url_or_quote: >-
    The 2026-12-31 fire dropped it on Acronis' follow-up post of 2026-12-29. The feed had listed the post late, and the planner is fixed.
  summary: >-
    After the fix of iteration 2 finding 7, "the post" reads as the follow-up of 2026-12-29, which nothing shows was listed late. The audit report (section on CVE-2026-75604) says the late-listed post was the one of 12-21: "Acronis' feed did not list its post of 12-21 until after the 12-22 fire had read it". Fix: "The feed had listed the first post, of 12-21, late, and the planner is fixed."
- code: F13
  category: analytical-link-as-fact
  class: fix
  entry: 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  claim_id: "a70ae33f54"
  url_or_quote: >-
    Upgrade every self-hosted N-central server to 2026.3 Hotfix 4 or later, even where Hotfix 1 to 3 is installed, because attackers without credentials gained administrative access and reached managed systems.
  summary: >-
    The fix moved the version to Hotfix 4 and kept the August reason. The entry's own section says Hotfix 2 closes this flaw. Huntress gives Hotfix 4 for a "new vulnerability that has been exploited in the wild that is unrelated to the previously disclosed CVEs", so the August intrusions are no reason to move from Hotfix 2 or 3 to 4. Fix: "even where Hotfix 1 to 3 is installed: Hotfix 2 closes this flaw, Hotfix 4 the later exploited zero-day CVE-2026-86218." with the "because ..." clause removed.
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay
  url_or_quote: >-
    Joomla 3 sites cannot install it. Their separate patch installs only over 5.6.1, so on any other version migrate or remove the extension
  summary: >-
    The new sentence reads as if a Joomla 3 site on 5.6.1 is covered by the patch. The September page says the patch "back-ported four of the five fixes" of that round (all five from 1.0.3), and the August page calls it "the Joomla 3 back-port of that September round". The file inclusion reaches "every version back to 5.5.0", and no cited page says the patch closes CVE-2026-65876 or CVE-2026-67285. Narrow fix: "Their separate patch carries only the September fixes and installs only over 5.6.1, a version the file inclusion also affects, so migrate or remove the extension."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay
  url_or_quote: >-
    Update every SP Page Builder instance to 6.9.1; 6.7.1 leaves CVE-2026-65876 and CVE-2026-67285 open.
  summary: >-
    The action drops the Joomla 3 condition: the September page says "Sites still on Joomla 3 cannot install it", so "every instance" cannot be done there. The fix of iteration 2 finding 20 changed only the section. Narrow fix: "Update every SP Page Builder instance outside Joomla 3 to 6.9.1".
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-07-13/fsb-centre-16-static-tundra-router-hijacking-advisory
  url_or_quote: >-
    while CERT Polska found a high overlap with the Static Tundra cluster
  summary: >-
    CERT Polska's overlap is one of infrastructure: it "shows a high degree of overlap with the infrastructure used by the activity cluster". The entry's sourcing note already says "infrastructure overlap". Fix: "a high infrastructure overlap with the Static Tundra cluster".
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster
  url_or_quote: >-
    BeyondTrust cloud-hosted customers were already patched on 21 April 2026
  summary: >-
    (pre-existing) The vendor wording BleepingComputer quotes is "A patch has been applied to all RS/PRA cloud customers as of April 21, 2026", which gives a date by which, not the day of patching. Fix: "were already patched as of 21 April 2026".
```

## Retro

The SP Page Builder action restating a fixed section had no claim row; a row for every actions[] or immediate_action of an entry with a changed claim would catch this from the scope.
Run-record lines a fix edits have no claim row either; adding them would make that check explicit.

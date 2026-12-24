**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T05:10:46Z · ended_at=2026-12-24T05:15:28Z · duration_seconds=282

## Verification report: 2026-12-24T0355Z-intel (iter2.s4, role post-fix)

### Deltas

- 25 (ClickDimensions connector citation): confirmed fixed; the connector clause now cites the status page, eSentire only the added-secrets clause (revision date not named in the line, advisory).
- 26 (every Click connector): confirmed fixed in the action; the summary keeps an unbounded 'at each provider' (advisory).
- 27 (need no action for now): confirmed fixed in the section.
- 30 (post-compromise checks): confirmed, the section carries the audit-log, owner, consent and Teams Webinar checks as the status page words them.
- 31 (record summary and replacement secret): confirmed fixed.
- 33 (Apple priority, low confidence): declined; priority unchanged, not re-raised.
- 72 (password reset wording): the false 'which' is fixed, but the sentence drops the university's suspicious-page exception (F3 below).
- 73 (Detection citations): confirmed, BornCity cited for the correspondence clause, sign-in hunt left uncited as advice.
- 74 (so far found no sign): confirmed fixed.
- 75 (German): confirmed dropped from the FAQ-cited clause.
- 76 (registry link to 13 December): confirmed, two separate statements with 'without dating it'.
- 77 (reported on 2026-12-13): 'reported' is gone; the wording can still read as the confirmation date (advisory).
- 80 (Exposure product names): confirmed, BornCity cited and carries Empirum and Enterprise Service Management.
- 81 (precaution and regular rotation): confirmed added to summary and action wording; the date ambiguity remains (advisory).
- 82 (evidence translation): confirmed, English translation in quote with the German in original.

### F3 Citation does not support the claim

#1 · 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read · claim ccf2e8040a · "no password reset is needed for the university accounts, whose passwords the university says were not read."
  The university's exception is dropped. https://zid.univie.ac.at/it-security/e-mail/sicherheitsvorfall-matrix42 says "Da keine Passwörter ausgelesen wurden, müssen Sie Ihr Passwort nicht ändern – es sei denn, Sie vermuten, dass Sie es bereits auf einer verdächtigen Webseite eingegeben haben." (the article page says to change it immediately in that case). The same line tells readers to watch for targeted phishing, which is exactly that case. Add "unless one was entered on a suspicious page", or drop the clause (it concerns only the University's own users).
  class: modality

### F11 Editorial / less-is-more flags

#2 · 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read · claim 4e7cd7c8cc · "Matrix42 separately confirmed an attack on 13 December, said some customer e-mail may be compromised"
  "confirmed an attack on 13 December" (also in the body, "had confirmed ... on 13 December", and the registry record, "confirmed ... on 2026-12-13") still reads as the date of the confirmation; BornCity dates the attack and published on 2026-12-16. "some customer e-mail" can also read as customers' own mailboxes; the source says part of the e-mail traffic between Matrix42 and a subset of customers. Suggest "confirmed the 13 December attack" and "some of its e-mail with customers".
  class: date

#3 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim a881f06977 · "Organisations using it should delete the application secret, revoke connector credentials at each provider"
  The summary still carries the unbounded form the action was fixed for: the status page says "If you use any of these connectors, no action is needed at this time: Oktopost ... and GoToWebinar". Say "revoke the listed connectors' credentials".
  class: scope

#4 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim 260fb28a5b · "In every Entra ID tenant that runs ClickDimensions (Click), delete the Click application registration's client secret"
  Action, Defender takeaway, Exposure and summary give only the Entra ID route. The 2026-12-23 post repeats "Dynamics CRM On-Premises customers: please change the service account password used by your ClickDimensions application", which only the first body paragraph carries. An on-premises CRM owner who reads the action list would miss the step; add that half sentence to the action or Exposure.
  class: scope

#5 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim 1dc1a64e1a · "revoke the credentials of the connectors the vendor lists (Oktopost and GoToWebinar excepted) at each provider ([ClickDimensions status page, 2026-12-21]"
  The connector facts in Exposure and Defender takeaway exist only in the status page's 23 December post, and neither line names that revision next to the 2026-12-21 label (only the update section does). Add "added 2026-12-23" in the takeaway clause; keep the citation date.
  class: revision

#6 · 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup · claim fa2a59cf96 · "and that iPhones on iOS 26 should move to iOS 27"
  The record summary states a heise recommendation the update section does not state (the section says only that every device able to run iOS 26 can run iOS 27), and heise words it softly: users "sollten diese Haltung womöglich überdenken" and Apple "legt ... dezent nahe". Add the sentence to the section or cut it from the summary.
  class: modality

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 5)

Coverage: no missed angle found on this shard's entries (the whole-run checks belong to shard s1)
Claims: 41 in scope, 41 with a verdict row (F3 1, ok 40)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read
  claim_id: "ccf2e8040a"
  url_or_quote: "no password reset is needed for the university accounts, whose passwords the university says were not read."
  summary: >-
    The university's exception is dropped. https://zid.univie.ac.at/it-security/e-mail/sicherheitsvorfall-matrix42 says
    "Da keine Passwörter ausgelesen wurden, müssen Sie Ihr Passwort nicht ändern – es sei denn, Sie vermuten, dass Sie es
    bereits auf einer verdächtigen Webseite eingegeben haben." (the article page says to change it immediately in that
    case). The same line tells readers to watch for targeted phishing, which is exactly that case. Add "unless one was
    entered on a suspicious page", or drop the clause (it concerns only the University's own users).
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read
  claim_id: "4e7cd7c8cc"
  url_or_quote: "Matrix42 separately confirmed an attack on 13 December, said some customer e-mail may be compromised"
  summary: >-
    "confirmed an attack on 13 December" (also in the body, "had confirmed ... on 13 December", and the registry record,
    "confirmed ... on 2026-12-13") still reads as the date of the confirmation; BornCity dates the attack and published on
    2026-12-16. "some customer e-mail" can also read as customers' own mailboxes; the source says part of the e-mail
    traffic between Matrix42 and a subset of customers. Suggest "confirmed the 13 December attack" and "some of its e-mail
    with customers".
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "a881f06977"
  url_or_quote: "Organisations using it should delete the application secret, revoke connector credentials at each provider"
  summary: >-
    The summary still carries the unbounded form the action was fixed for: the status page says "If you use any of these
    connectors, no action is needed at this time: Oktopost ... and GoToWebinar". Say "revoke the listed connectors'
    credentials".
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "260fb28a5b"
  url_or_quote: "In every Entra ID tenant that runs ClickDimensions (Click), delete the Click application registration's client secret"
  summary: >-
    Action, Defender takeaway, Exposure and summary give only the Entra ID route. The 2026-12-23 post repeats "Dynamics CRM
    On-Premises customers: please change the service account password used by your ClickDimensions application", which only
    the first body paragraph carries. An on-premises CRM owner who reads the action list would miss the step; add that
    half sentence to the action or Exposure.
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "1dc1a64e1a"
  url_or_quote: "revoke the credentials of the connectors the vendor lists (Oktopost and GoToWebinar excepted) at each provider ([ClickDimensions status page, 2026-12-21]"
  summary: >-
    The connector facts in Exposure and Defender takeaway exist only in the status page's 23 December post, and neither
    line names that revision next to the 2026-12-21 label (only the update section does). Add "added 2026-12-23" in the
    takeaway clause; keep the citation date.
- code: F11
  category: editorial-advisory
  class: modality
  entry: 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup
  claim_id: "fa2a59cf96"
  url_or_quote: "and that iPhones on iOS 26 should move to iOS 27"
  summary: >-
    The record summary states a heise recommendation the update section does not state (the section says only that every
    device able to run iOS 26 can run iOS 27), and heise words it softly: users "sollten diese Haltung womöglich
    überdenken" and Apple "legt ... dezent nahe". Add the sentence to the section or cut it from the summary.
```

## Retro

The scope walk was cheap: nine cached pages carried all 41 claims; the printed scope rows with long mentions lists were the largest single read.
none

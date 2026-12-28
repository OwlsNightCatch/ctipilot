**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:30:14Z · ended_at=2026-12-28T05:34:39Z · duration_seconds=265

## Verification report: 2026-12-28T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- #2 F5 MSPbots Entra bullet: confirmed fixed, it cites Guardz, which carries the persistence sweep and the application-ID sign-in pivot.
- #3 F8 MSPbots key action: confirmed fixed, Hudu asks to rotate credentials written in articles or company notes.
- #4 F8 MSPbots log action: confirmed fixed, export and keep now precedes the search (SMTPedia: preserve audit logs from 23 December).
- #5 F9 Danfoss sourcing note: confirmed fixed, scoped to the three Claroty flaws; the CVE records show user interaction for those three and none for CVE-2026-129713.
- #6 F3 MSPbots 25 December: confirmed fixed, the date sits on Huntress's confirmation.
- #11 F3 Basware taken or exposed: confirmed fixed in title, headline and summary against Islington (taken) and Equans (may have exposed).
- #12 F3 Basware Islington bound: confirmed fixed in the body; the registry sentence still restates it without the bound (low-confidence finding).

### F3 Citation does not support the claim

#2 · 2026-12-28/basware-intruders-took-historical-supplier-and-invoice · claim fdb8a5b02b · "registry incident:basware-data-breach-2026-12: "Islington Council says supplier and invoice data was taken, Equans Belux that data may have been exposed""
  (low confidence) The registry sentence restates the body without the bound that was just fixed there. Islington speaks only of its own data: "took information relating to Islington Council, including historical supplier and invoice records". As written it can read as all supplier data. Fix: "Islington Council says supplier and invoice data relating to it was taken".
  class: scope

### F8 Needs more research

#1 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "actions[1]: "check for unknown API applications, changed administrator passwords and anonymous POSTs to /api/Tickets; on any sign, isolate the server ... and rotate every password, API key and secret""
  (low confidence) The action makes a lone anonymous POST to /api/Tickets a trigger to isolate and rotate everything. Huntress's check list gives it as a sequence: "an anonymous `POST /api/Tickets` followed by `POST /api/EmailTemplate/preview`" (its IOC table does list the POST alone), and anonymous callers have limited normal use of that endpoint ("gets past the check that normally limits what anonymous callers can do"). The Detection line keeps the sequence. Fix: "anonymous POSTs to /api/Tickets, above all one followed by POST /api/EmailTemplate/preview".
  class: actions

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 36 in scope, 36 with a verdict row (F3 1, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: 'actions[1]: "check for unknown API applications, changed administrator passwords and anonymous POSTs to /api/Tickets; on any sign, isolate the server ... and rotate every password, API key and secret"'
  summary: '(low confidence) The action makes a lone anonymous POST to /api/Tickets a trigger to isolate and rotate everything. Huntress''s check list gives it as a sequence: "an anonymous `POST /api/Tickets` followed by `POST /api/EmailTemplate/preview`" (its IOC table does list the POST alone), and anonymous callers have limited normal use of that endpoint ("gets past the check that normally limits what anonymous callers can do"). The Detection line keeps the sequence. Fix: "anonymous POSTs to /api/Tickets, above all one followed by POST /api/EmailTemplate/preview".'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-28/basware-intruders-took-historical-supplier-and-invoice
  claim_id: "fdb8a5b02b"
  url_or_quote: 'registry incident:basware-data-breach-2026-12: "Islington Council says supplier and invoice data was taken, Equans Belux that data may have been exposed"'
  summary: '(low confidence) The registry sentence restates the body without the bound that was just fixed there. Islington speaks only of its own data: "took information relating to Islington Council, including historical supplier and invoice records". As written it can read as all supplier data. Fix: "Islington Council says supplier and invoice data relating to it was taken".'
```

## Retro

The Blackboard status extract drops the posting time of each update, so dating the 27 December update took two extra reads of the raw page.
Cheaper next pass: have the extract keep statuspage 'Posted' timestamps beside each update.

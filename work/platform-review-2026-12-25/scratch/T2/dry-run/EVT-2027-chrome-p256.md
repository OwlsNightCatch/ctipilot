---
id: EVT-2027-chrome-p256
type: event
title: Chrome stops trusting P-256 authority keys
status: upcoming
priority: medium
origin: agent
created_at: 2026-12-25
created_by: 2026-12-19T0355Z-intel
review_by: 2027-03-22
publish: true
starts: 2027-03-15
ends: 2027-03-15
lead_days: 60
why: Public services whose certificate chain holds such a key show a full-page warning.
hypotheses:
  - Citizen portals keep an affected chain past the date.
watch_terms:
  - P-256
sources:
  - url: "https://blog.google/security/keeping-https-connections-safe-in-chrome/"
    publisher: Google Chrome Security Team
    date: 2026-12-11
    quote: >
      As of March 15, 2027, Chrome intends to stop trusting Certification Authority (CA) keys using
      ECDSA P-256
changes:
  - at: "2026-12-25T14:27:31Z"
    by: 2026-12-19T0355Z-intel
    summary: Created from the sources it cites.
---



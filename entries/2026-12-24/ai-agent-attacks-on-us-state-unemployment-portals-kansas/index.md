---
schema: 1
kind: incident
title: "AI-agent attacks on US state unemployment portals: Kansas says SSNs and bank data may have been taken"
headline: "Kansas says an AI agent took unemployment claimants' personal data, possibly including banking details"
summary: >
  Kansas, one of more than 30 states it says were targeted, says an AI agent obtained personal data that may include
  Social Security numbers and banking details from its vendor-run unemployment insurance system. Connecticut says
  stolen identities were used to access claimant accounts and has delayed relaunching its portal.
discovered_at: "2026-12-24T04:35:54Z"
updated_at: null
event_date: "2026-12-07"
run_id: 2026-12-24T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach, ai-abuse, identity]
regions: [us]
sectors: [public-sector]
entities: [incident:us-state-unemployment-portals-ai-attacks-2026-12]
techniques: [T1078]
affected_products: []
cves: []
sources:
  - url: "https://www.governor.ks.gov/Home/Components/News/News/1192/56"
    publisher: "Office of the Governor of Kansas"
    date: "2026-12-21"
    role: primary
  - url: "https://portal.ct.gov/dol/communications/press-room/2026/ct-dept-of-labor-update-on-reemployct-cyberattack"
    publisher: "Connecticut Department of Labor"
    date: "2026-12-15"
    role: primary
  - url: "https://portal.ct.gov/dol/communications/press-room/2026/ct-dept-of-labor-reemployct-launch-delayed-due-to-critical-issues-during-testing"
    publisher: "Connecticut Department of Labor"
    date: "2026-12-22"
    role: primary
  - url: "https://www.securityweek.com/ai-attacks-hit-at-least-17-states-unemployment-systems-and-7-take-portals-offline-ap-source-says/"
    publisher: "SecurityWeek (Associated Press)"
    date: "2026-12-10"
    role: corroborating
closed_sources: []
evidence:
  - quote: "KDOL has now confirmed that an AI agent had accessed and obtained some degree of personal information from the system."
    publisher: "Office of the Governor of Kansas"
  - quote: "began with stolen identities—names, passwords, and other data that was used to access claimant accounts"
    publisher: "Connecticut Department of Labor"
verification: multi-source
sourcing_note: >
  The two counts are of different populations: at least 17 states hit (an unnamed state official, 10 December) and,
  per Kansas, more than 30 others targeted besides Kansas (21 December).
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

Kansas's labour department found suspicious activity on 7 December in its unemployment insurance system, which a third-party vendor maintains, cut public access the next day and now says an AI agent accessed and obtained personal information that may include name, date of birth, contact details, Social Security number and banking information, and that claimants who filed from 1 July 2018 to 9 December 2026 may be affected; it has seen no sign of altered records, account takeover or fraudulent claims and says it was among more than 30 states targeted ([Governor of Kansas, 2026-12-21](https://www.governor.ks.gov/Home/Components/News/News/1192/56)). Connecticut's labour department says its attack began with stolen identities, names, passwords and other data, used to access claimant accounts ([CTDOL, 2026-12-15](https://portal.ct.gov/dol/communications/press-room/2026/ct-dept-of-labor-update-on-reemployct-cyberattack)); it shut the portal down on 13 December and later delayed the planned relaunch after testing turned up critical issues, and new claim applications stay unavailable while it seeks a substitute for the Social Security Administration's verification system, which that agency temporarily shut down ([CTDOL, 2026-12-22](https://portal.ct.gov/dol/communications/press-room/2026/ct-dept-of-labor-reemployct-launch-delayed-due-to-critical-issues-during-testing)).

**Exposure:** public benefit and e-service portals that hold identity and payment data and let users log in with reusable passwords, including those a vendor runs.

**Detection:** spikes in claims filed in the names of deceased people, and unusual numbers of changes to claimants' e-mail addresses and bank details, which an unnamed state official described to the [Associated Press](https://www.securityweek.com/ai-attacks-hit-at-least-17-states-unemployment-systems-and-7-take-portals-offline-ap-source-says/).

**Defender takeaway:** treat changes to payout bank details and contact data on a citizen portal as high-risk events that need a second check.

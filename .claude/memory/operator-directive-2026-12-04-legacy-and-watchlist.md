---
name: Operator directive 2026-12-04, legacy entries and watchlist
description: The 306 unverified legacy entries stay labelled only (no repair waves) and the org watchlist stays empty, both decided by the operator, so neither is re-raised
type: project
---

Two questions the platform review put to the operator on 2026-12-04, both answered with the recommended option.

**Legacy entries: keep them labelled only.** The 306 pending entries in `state/legacy_review.json` carry the site's "not re-verified" label and the `legacy_unverified` flag in briefbook, alerts, actions and the STIX export (v4.66 build). The six ready repair waves (05 to 10) in `work/cleanup/plan.json` are NOT started. The weekly audit keeps working the queue at its normal pace (`tools/legacy_review.py --next 20`) inside the 2026-10-19 audit budget.

**Watchlist: keep it empty.** `config/org-profile.yaml` stays the generic demo profile with empty watchlists, so no sweep checks named products or suppliers. General coverage of the constituency is unchanged.

**Why:** the operator chose no extra token spend on the old half of the store, and the shipped profile must name no real organization's systems.

**How to apply:** do not propose repair waves, a watchlist fill, or generic standing interests again, in an audit report, a retro suggestion or a review session. A missing legacy repair or an empty watchlist is not a finding. Reopen only when the operator raises it.

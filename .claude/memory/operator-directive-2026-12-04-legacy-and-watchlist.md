---
name: Operator directive 2026-12-04, legacy entries and watchlist
description: The 306 unverified legacy entries stay labelled only (no repair waves). The watchlist was removed on 2026-12-27, and the attack surface that replaced it stays empty in the shipped profile. Neither is re-raised
type: project
---

Two questions the platform review put to the operator on 2026-12-04, both answered with the recommended option.

**Legacy entries: keep them labelled only.** The 306 pending entries in `state/legacy_review.json` carry the site's "not re-verified" label and the `legacy_unverified` flag in briefbook, alerts, actions and the STIX export (v4.66 build). No repair wave runs. The cleanup program that had planned them was retired on 2026-12-26 with its files (`docs/adr/`, the record "The store cleanup program is retired"). The scheduled audit takes no legacy batch (`prompts/quality-audit.md` § Secondary work, v4.21, and the 2026-10-19 audit budget), so the queue moves only when the operator directs a partial audit. The question put to the operator wrongly said the weekly audit re-verifies about 20 a week. The operator was told the correct premise the same day and confirmed "keep labelled only". The other queue, high and critical entries of July to September that no audit read claim by claim, is not covered by this: the audit works it, 30 at a time since 2026-12-27.

**Watchlist: removed.** On 2026-12-04 the operator kept it empty. On 2026-12-27 the operator removed it (decision D24, `docs/adr/0075-the-attack-surface-replaces-the-watchlist.md`): "Replace the watchlist with the attack surface and remove anything to the watchlists." `attack_surface` does its work now, and it stays empty in the shipped profile, as the directive of 2026-12-25 says. So no sweep checks named products or suppliers here, and general coverage of the constituency is unchanged.

**Why:** the operator chose no extra token spend on the old half of the store, and the shipped profile must name no real organization's systems.

**How to apply:** do not propose repair waves, a fill of the attack surface, or generic standing interests again, in an audit report, a retro suggestion or a review session. A missing legacy repair or an empty attack surface is not a finding. Reopen only when the operator raises it.

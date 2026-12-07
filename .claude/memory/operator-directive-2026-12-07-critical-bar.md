---
name: Operator directive 2026-12-07, the critical bar for exploited edge flaws
description: An in-window exploited flaw an unauthenticated attacker reaches on widely deployed edge, mail, identity or management infrastructure is critical without a Swiss victim, unless a vendor mitigation is already in place by default (then high)
type: project
---

Recommendation 6 of the 2026-12-06 quality audit asked whether to restate the `critical` bar. No entry had been `critical` since 2026-10-21, while vCenter CVE-2026-123890 and Barracuda ESG CVE-2026-116606 (November) met the bar on their facts and were filed `high`. The 2026-12-07 Exchange OWA flaw (CVE-2026-145693) was filed `high` too, and its verifier argued for `critical`.

**Decision ("Yes, unless mitigated by default"):** a flaw exploited in the wild, first reported in the window, that an unauthenticated attacker reaches over the network on widely deployed edge, mail, identity or management infrastructure is `critical` without a Swiss victim. The one exception is a vendor mitigation already in place by default on supported builds, applied without the defender's hand (Exchange's emergency mitigation service, a vendor cloud-side fix): that entry is `high`, and its action is to confirm the mitigation took and find the servers it misses. A mitigation the defender has to apply is no exception. Shipped in v4.95 (`prompts/cti-run.md` § `priority: critical`, verifier check 13, audit Phase 3b).

**Why:** `critical` is the only class that pushes a notification to the operator, and the operator wants exploited edge flaws in that channel. "Unsure means high" had absorbed them.

**How to apply:** the 2026-12-07 Exchange entry stays `high` under this rule (its mitigation applies automatically on June 2026 or newer builds), so the audit does not re-grade it. Weeks-old, fully actioned `high` entries of the pattern stay as filed. Do not re-raise the question. Reopen only if the operator does, or if the audit measures the notification channel flooding.

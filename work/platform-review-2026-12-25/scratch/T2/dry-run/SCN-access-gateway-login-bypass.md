---
id: SCN-access-gateway-login-bypass
type: scenario
title: A login bypass in an access gateway or sign-on product opens accounts without a password
status: active
priority: high
origin: agent
created_at: 2026-12-25
created_by: 2026-12-23T0355Z-intel
review_by: 2027-03-25
publish: true
actor_class: Unnamed exploiters
vectors:
  - T1190
product_classes:
  - identity
impact: Takeover of accounts across every service behind the sign-on.
evidence:
  - 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
changes:
  - at: "2026-12-25T14:27:35Z"
    by: 2026-12-23T0355Z-intel
    summary: Created from the sources it cites.
---



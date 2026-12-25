---
id: SCN-edge
type: scenario
title: "An unpatched gateway opens the internal network before the maintenance window"
priority: high
created_at: "2026-12-01"
review_by: "2027-06-01"
actor_class: "Access brokers and extortion groups"
vectors: ["T1190"]
techniques: ["T1505.003", "T1078"]
product_classes: ["network-edge", "mail-gateway"]
impact: "Loss of the internal network and of personal data."
evidence: ["2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina"]
---

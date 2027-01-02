---
name: operator-directive-2027-01-01-lead-rules
description: The operator's order of 2027-01-01 on CVE leads, what was built from it and how to apply it when a rule or the product list changes
type: feedback
---

Operator, 2027-01-01, verbatim: "Ensure that the CVE watch leads and searches only highlight relevant CVEs, check that these are relevant and maybe tighten the rules and loose them for known products or attack surface. Ensure this is all in config."

What was built (record 0089, which supersedes 0082): a score alone makes a lead only for a product on the list of well-known products. A product that is not listed gets a lead when its flaw is exploited, or at 9.3 without a login with an EPSS value of 0.05 or more. Rules about own products are looser than those about the list.

**Why:** in thirty days the score-only rule made 86% of all leads, and 4% of what it alone raised ended in an entry.

**How to apply:**

- Measure before you change a rule: `python3 tools/vuln.py replay --days 30`, and compare the leads with the CVEs of the store's entries. A lead rule is judged by how many of its leads end in an entry, not by how many flaws it names.
- A product whose flaw ends in a high or critical entry and that no rule named goes on `config/well-known-products.yaml`. That is the answer to a miss, not a wider score rule.
- Rules, thresholds and products stand in the config files only (see [[operator-directive-2026-12-27-stream-scope-site]]).
- A rule with an `epss` word also starts when the value reaches its bar at a later read (operator, 2027-01-02: "Build it"): once, for a row on file that no rule ever raised and no fire decided, never for a flaw published before the rows began. The replay uses today's values, so it shows such a lead too early and is an upper estimate. My reading: "searches" meant the research that fires do on the leads. The operator did not confirm it.
- In the sandbox the replay needs `SSL_CERT_FILE=/etc/ssl/cert.pem`, and the anonymous GitHub API limit (60 an hour) ends after a few runs.

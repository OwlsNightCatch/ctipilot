**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:20:06Z · ended_at=2026-12-18T05:25:51Z · duration_seconds=345

## Verification report: 2026-12-18T0355Z-intel (iter3.s5, role post-fix)

### Deltas

- 16 (Redis summary 'restored'): confirmed fixed, page says 'restore our build and release systems'
- 17 (Redis record summary 'restored'): confirmed fixed
- 18 (Redis actions[0] no key steps): confirmed; fresh read of the Redis post (2026-12-18) still carries no APT or RPM key steps
- 19 (Redis Aikido pin advice vs Redis review): confirmed fixed, final section sentence names Aikido's 2026-12-16 pin advice as predating Redis's review
- 25 (NemesIIS 'as early as 2026-12-04'): confirmed fixed, ESET says 'as early as December 4th, or four days before Microsoft disclosed the flaw'
- 26 (NemesIIS record summary bounds): confirmed fixed, 'as early as four days before disclosure and at least three China-aligned groups' matches ESET

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim fac6dec675 · "For all three flaws it says to install the latest Windows and .NET updates and, until then, to restrict access to the affected IIS web applications to trusted networks; where configuration data may have been exposed, to rotate secrets such as ASP.NET machine keys and database credentials, because installing the update does not invalidate compromised credentials or keys; and for CVE-2026-145705 to consider turning HTTP/2 and HTTP/3 off"
  In SSA-135195 (https://cert-portal.siemens.com/productcert/html/ssa-135195.html) the Mitigations list is nested per CVE: the 'restrict access to affected IIS web applications to trusted networks and hosts' bullet sits under CVE-2026-105519 and CVE-2026-142748 only, and the 'If sensitive application configuration data may have been exposed ... rotate potentially disclosed secrets, such as ASP.NET machine keys and database credentials ... Installing the security update does not invalidate previously compromised credentials' bullet sits under CVE-2026-145705, beside its HTTP/2 and HTTP/3 bullet (raw HTML: the <li>CVE-2026-145705</li> is followed by two <ul> blocks). Only the last bullet ('Restrict network access to the IIS web server to trusted networks and hosts only') is general. The clause makes the secret-rotation step apply to all three flaws. Fix: attribute the rotation step (and the HTTP/2-3 step) to CVE-2026-145705, and the web-application access restriction to CVE-2026-105519 and CVE-2026-142748, with the general network-restriction bullet for all three.
  class: scope

#2 · 2026-12-17/redis-development-systems-compromised-secret-dumping-github · claim 7dfc465c32 · "its Redis Cloud Terraform provider version 2.21.0, published on 2026-12-14, was later verified clean ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/))"
  The page's 2026-12-16 text says 'Verification of version 2.21.0 against its source and build records is pending'; the clean result appears only under the 'December 17, 2026, 23:26 UTC' update. The clause says 'later verified clean' with no date and a 2026-12-16 label, which is the undated 'later updated' revision wording. Name the revision: 'was verified clean, per Redis's 2026-12-17 23:26 UTC update'. The Defender takeaway has the same shape ('Redis says no rollback, pinning or reinstall is needed and that new releases are paused until its build pipelines are restored ([Redis, 2026-12-16](...))'): both facts exist only in the 2026-12-17 update, so name that date there too.
  class: revision

### F11 Editorial / less-is-more flags

#3 · 2026-12-17/redis-development-systems-compromised-secret-dumping-github · claim 14b6b69d0b · "new releases are paused while build systems are restored."
  A status that can change reads 'as of <date>' (check 8). The summary (and the record summary, headline-adjacent takeaway) states the release pause as current with no as-of date; the page's 'Last updated: December 17, 2026, 23:26 UTC' is the date it rests on. Suggest 'as of Redis's 2026-12-17 update, new releases are paused while ...'. Advisory only.
  class: date

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 1)

Coverage: no missed angle found (shard s5 reads three entries; whole-run checks belong to s1)
Claims: 36 in scope, 36 with a verdict row (F3 2, ok 34)

### Findings summary (machine-readable)

```yaml
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"
  claim_id: "fac6dec675"
  url_or_quote: "For all three flaws it says to install the latest Windows and .NET updates and, until then, to restrict access to the affected IIS web applications to trusted networks; where configuration data may have been exposed, to rotate secrets such as ASP.NET machine keys and database credentials, because installing the update does not invalidate compromised credentials or keys; and for CVE-2026-145705 to consider turning HTTP/2 and HTTP/3 off"
  summary: "In SSA-135195 (https://cert-portal.siemens.com/productcert/html/ssa-135195.html) the Mitigations list is nested per CVE: the 'restrict access to affected IIS web applications to trusted networks and hosts' bullet sits under CVE-2026-105519 and CVE-2026-142748 only, and the 'If sensitive application configuration data may have been exposed ... rotate potentially disclosed secrets, such as ASP.NET machine keys and database credentials ... Installing the security update does not invalidate previously compromised credentials' bullet sits under CVE-2026-145705, beside its HTTP/2 and HTTP/3 bullet (raw HTML: the <li>CVE-2026-145705</li> is followed by two <ul> blocks). Only the last bullet ('Restrict network access to the IIS web server to trusted networks and hosts only') is general. The clause makes the secret-rotation step apply to all three flaws. Fix: attribute the rotation step (and the HTTP/2-3 step) to CVE-2026-145705, and the web-application access restriction to CVE-2026-105519 and CVE-2026-142748, with the general network-restriction bullet for all three."
- code: "F3"
  category: "claim-not-supported"
  class: "revision"
  entry: "2026-12-17/redis-development-systems-compromised-secret-dumping-github"
  claim_id: "7dfc465c32"
  url_or_quote: "its Redis Cloud Terraform provider version 2.21.0, published on 2026-12-14, was later verified clean ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/))"
  summary: "The page's 2026-12-16 text says 'Verification of version 2.21.0 against its source and build records is pending'; the clean result appears only under the 'December 17, 2026, 23:26 UTC' update. The clause says 'later verified clean' with no date and a 2026-12-16 label, which is the undated 'later updated' revision wording. Name the revision: 'was verified clean, per Redis's 2026-12-17 23:26 UTC update'. The Defender takeaway has the same shape ('Redis says no rollback, pinning or reinstall is needed and that new releases are paused until its build pipelines are restored ([Redis, 2026-12-16](...))'): both facts exist only in the 2026-12-17 update, so name that date there too."
- code: "F11"
  category: "editorial-advisory"
  class: "date"
  entry: "2026-12-17/redis-development-systems-compromised-secret-dumping-github"
  claim_id: "14b6b69d0b"
  url_or_quote: "new releases are paused while build systems are restored."
  summary: "A status that can change reads 'as of <date>' (check 8). The summary (and the record summary, headline-adjacent takeaway) states the release pause as current with no as-of date; the page's 'Last updated: December 17, 2026, 23:26 UTC' is the date it rests on. Suggest 'as of Redis's 2026-12-17 update, new releases are paused while ...'. Advisory only."
```

## Retro

Siemens SSA mitigation nesting (per-CVE vs general bullets) is lost in the extract text and only visible in the raw HTML: a ledger passage taken from the html body for list-structured pages would save a call.
Scope header says in_shard 36 but the scope file lists claims for only three entries; the whole-entry body clauses (e.g. the Redis Defender takeaway) have no row, so revision-label defects on unlisted clauses are found only by reading the entry.

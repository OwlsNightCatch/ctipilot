# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-29T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-29T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-29T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-29T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-29/ansible-galaxy-compromised-through-a-zero-day.md
  - entries/2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported.md
  - entries/2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-29T0355Z-intel --diff --out work/2026-12-29T0355Z-intel/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md (update, fields actions, body, evidence, sources, techniques)
  - entries/2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api.md (update, fields body, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md (update, fields actions, body, cves, evidence, sources, sourcing_note, summary)
  - entries/2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication.md (update, fields actions, body, headline, sources, summary)
  - entries/2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title)
- Run record: runs/2026-12-29/2026-12-29T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 3, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 3.
- Gate result (check_run.py 2026-12-29T0355Z-intel --pre-verify at 2026-12-29T05:54:46Z):
  - PASS quote-literal: 30 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 2 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 108 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 6 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 112 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 30 page(s) mark none; 2 not in the cache
  - summary: 88 pass · 1 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-29T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-29T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated: The cited guide says 'The tool can delete what it created and put the settings back' and 'Its clean-up works through Halo, so it does not touch the request logs'. 'Deletes its traces' drops 'can' and widens it to all traces, so a reader ma… | applied: HaloPSA clean-result bullet says the tool can delete what it created and restore settings, though not request logs (Halo guide wording). | now: "A clean result does not rule compromise out: the tool can delete what it created and restore settings, though not request logs ("
- 2. F3 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated: Halo's guide makes the sign narrower: 'one client address, a few minutes apart, a client that is not a browser, and answers in the 200s'. The Triage line, whose job is to separate benign from hostile, drops the non-browser and success cond… | applied: Triage line now requires the three IIS requests from one non-browser client, answered 2xx. | now: "**Triage:** HaloPSA itself runs the renderer for email-template previews; a renderer starting a shell, or the three IIS requests together from one non-browser client, answered 2xx, is the signal ("
- 4. F13 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated: (low confidence) The record summary puts both ids inside the exploitation sentence, but Halo reports exploitation of 'the zero-day vulnerability published yesterday' (singular), only VulnCheck's 160777 page shows its KEV listing, and cves[… | applied: Record summary ties exploitation to CVE-2026-160777 only and says the fixed builds also fix CVE-2026-160778. | now: "…unpatched self-hosted HaloPSA servers (CVE-2026-160777); 2.250.115 (stable) and 2.264.9 (beta) fix it and CVE-2026-160778. Keep the IIS logs and a database backup, run Halo's compromise checks after upgrading, harden th…"
- 5. F13 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated: (low confidence) Same ambiguity in the section: 'whose flaws are now' can read as both CVEs being exploited, which no cited page states for CVE-2026-160778. Fix together with the record summary. | applied: HaloPSA section names CVE-2026-160777 as the exploited flaw and CVE-2026-160778 as fixed with it. | now: "On 28 December Halo reported exploitation of some unpatched self-hosted HaloPSA servers through the flaw now tracked as CVE-2026-160777; 2.250.115 (stable) and 2.264.9 (beta) fix it and CVE-2026-160778 ("
- 9. F18 2026-12-29/ansible-galaxy-compromised-through-a-zero-day: The fallback cannot be run as written: a git tag has no collection archive checksum to compare with. StepSecurity (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure) compares files with a tag… | applied: Ansible fallback now compares installed files with the publisher's git tag or release, and names the collection that ran. | now: "…SHA-256 checksums with those recorded at approval, or without one, compare the installed files with the publisher's git tag or release; where a collection with an unexplained difference ran, treat those hosts as potenti…"
- 10. F11 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api: "maybe the OS too" has no verb of its own, so it reads as "read and change the OS". The advisory (https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024) says "the attacker may be able to take control of the underlying operating s… | applied: SonicWall summary states the operating-system takeover as its own clause, only where SSH is reachable. | now: "…2026. It lets attackers read and change settings and, where SSH is reachable, may let them take control of the operating system. SonicWall calls exploitation unconfirmed. Fixed in 12.4.3-04052; 12.5.0-03082 and earlier…"
- 12. F11 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting: The body and page state cryptomining but techniques[] has no id for it. Unit 42 (https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/): 'a previously unknown mining-focused RAT we named Digger' and 'GPU mining for financial gain'.… | applied: Added T1496.001 for Digger's GPU mining. | now: "…host's defences and persists through a Run key and a scheduled task, and launches its payload, the Digger RAT, which manages miners and steals credentials, from a one-shot scheduled task that breaks the process chain." | CHECK: this claim is unchanged since the finding

## Notes from the main agent

- The W3C incident post (w3.org/blog/2026/security-incident-of-19-20-december-2026/) answers 403 to the container; it reads through WebFetch.
- The Citrix incident notice on community.citrix.com answers 403 from here; its full text is in the run's cached RSS feed (work/2026-12-29T0355Z-intel/quote-bodies/).
- A CVE-record page (cve.org) is not citable on an entry first published before ADR 0055; the gate refuses it.

# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-29T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-29T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2026-12-29T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-29T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through.md
  - entries/2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed.md
  - entries/2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting.md
- Run record: runs/2026-12-29/2026-12-29T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-29T0355Z-intel --pre-verify at 2026-12-29T05:26:47Z):
  - PASS quote-literal: 30 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 2 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 104 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 6 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 112 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 30 page(s) mark none; 2 not in the cache
  - summary: 87 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-29T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-29T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-29T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 53. F8 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting: The main observed sign for the rogue-ScreenConnect case is missing from Detection. Unit 42: 'defense tampering and payload delivery, carried out by PowerShell running as a LOLBin child of the ScreenConnect client', and the script 'disables… | applied: Unit 42 detection adds PowerShell or cmd.exe started by the remote-access client that disables Defender or logging or adds persistence. | now: (no claim row held the quoted text: check the file)
- 54. F8 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting: Drops that Digger steals credentials ('a previously unknown RAT that manages cryptominers and steals credentials'), which changes the response: credentials on an infected host must be rotated, not only the miner removed. Fix: 'the Digger R… | applied: Digger now described as managing miners and stealing credentials. | now: "An operator-pushed PowerShell script weakens the host's defences and persists through a Run key and a scheduled task, and launches its payload, the Digger RAT, which manages miners and steals credentials, from a one-sho…"
- 55. F8 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting: The access vector in the government case is missing, and it says who is exposed: an internet-facing IIS 'document upload portal' whose 'upload feature did not validate file types. It accepted server-side script files and ran them with SYST… | applied: Government case now names the IIS document portal upload flaw that ran web shells as SYSTEM, and T1190 added. | now: "In a second case, CL-UNK-1332, attackers who had uploaded web shells through a Southeast Asian government's IIS document portal, whose upload form did not validate file types and ran them as SYSTEM, had the IIS worker p…"
- 56. F11 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting: The store already holds what looks like the same campaign: entries/2026-05-28/microsoft-defender-experts-ai-chatbot-search-poisoning-exten.md (ZIP with side-loaded DLL, msiexec ScreenConnect installer 'named to mimic Visual C++ Redistribut… | applied: references[] links the May Microsoft Defender Experts entry on the same campaign. | now: (no claim row held the quoted text: check the file)
- 63. F8 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through: The entry sends SOGo operators to 5.12.14 without saying that this release does not fix the separate file-read flaw mailcow reports exploited the same day. The mailcow release says "there is still no SOGo release with it"; The Hacker News… | applied: SOGo SQL injection entry says 5.12.14 does not close the file-read flaw and links that entry. | now: "…SOGo server to 5.12.14 (5.12.13 at minimum); a distribution package listed as vulnerable needs an upstream or fixed build. This does not close the separate SOGo file-read flaw, for which no SOGo release has a fix yet."
- 64. F8 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through: "Unexpected statements" gives no sign a hunter can run. The cited advisory supplies one: the SQL arrives through the unescaped session key from the cookie ("inject SQL through an unescaped session key"). Fix: "database query logs, where en… | applied: Detection names session-key values containing quotes or SQL syntax in query logs. | now: "Look in database query logs, where enabled, for session-record lookups whose session-key value contains quotes or SQL syntax, and for sessions without a matching login."
- 94. F5 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed: This first paragraph has no citation; the only one sits at the end of the next paragraph, after a blank line. The commune's update (https://www.berikon.ch/_rte/information/3100099) carries the whole list. Fix: join the two paragraphs or ad… | applied: Berikon body is one paragraph closing on the commune's notice. | now: "…attack on an external service provider of the Berikon electricity utility took e-mail directories with subject lines, user accounts with contact details and invoice data with amounts, due dates and payment status."
- 95. F7 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed: Shorten, do not drop: a routine incident with no access vector, no actor and no behavior beyond the data theft is at most two sentences plus its relevance ground; this body runs four sentences. Fix: fold 'what was taken / not taken / power… | applied: Berikon body shortened to two sentences and a short takeaway. | now: (no claim row held the quoted text: check the file)

## Notes from the main agent

- The W3C incident post (w3.org/blog/2026/security-incident-of-19-20-december-2026/) answers 403 to the container; it reads through WebFetch.
- The Citrix incident notice on community.citrix.com answers 403 from here; its full text is in the run's cached RSS feed (work/2026-12-29T0355Z-intel/quote-bodies/).
- A CVE-record page (cve.org) is not citable on an entry first published before ADR 0055; the gate refuses it.

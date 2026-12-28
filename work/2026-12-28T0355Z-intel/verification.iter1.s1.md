**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:07:34Z · ended_at=2026-12-28T05:16:07Z · duration_seconds=513

## Verification report: 2026-12-28T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#1 · 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce · claim 41751fb757 · "Upgrade to 5.5.2 or later; keep the management interface off the public internet until the upgrade is done."
  No page bounds the advice to "until the upgrade is done". The Danfoss advisory lists it as a standing mitigation ("avoiding Internet exposure of all units on public IP", and remote access "only through a secure VPN or in general over a protected network"), and Claroty says to "avoid exposing management interfaces directly to the Internet". The sentence reads as if the interface may go back online once patched, and it contradicts this entry's own actions[0] and Defender takeaway and the referenced 2026-10-13 entry. Fix: cut "until the upgrade is done".
  class: modality

### F4 Unsupported / hallucinated facts

#2 · runs/2026-12-28/2026-12-28T0355Z-intel.md · "the CERT-Bund advisory of 2026-12-22 reached the 2026-12-24 fire, which counted Pexip as patch cycle without opening the vendor bulletin"
  The committed ledger work/2026-12-24T0355Z-intel/bodies.tsv shows that the 12-24 fire did open the bulletin: https://docs.pexip.com/admin/security_bulletins.htm, extract, 104814 chars, fetched 2026-12-24T04:06:25Z (WID-SEC-2026-5503 at 04:05:48Z), inside that fire's S1 window. S1 then recorded Pexip as "patch cycle (authenticated, DoS or no exploitation)". The stated cause of the miss is wrong. Fix: "which read the vendor bulletin and still counted Pexip as patch cycle", or cut the clause after "patch cycle".

### F8 Needs more research

#3 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "on any sign, rotate every password, API key and secret stored in HaloPSA from a clean machine."
  The entry nowhere says to isolate or rebuild a server that shows the signs, although the chain ends in SYSTEM code execution and the WAF alternative in actions[0] leaves the server running. Huntress: "If you find any of these signs, isolate the server and engage your incident response team." The Hacker News: "isolate servers where compromise is found, rebuild any machine where code execution on Windows is confirmed". This changes the response decision. Fix in actions[1]: "on any sign, isolate the server (rebuild it where code execution is confirmed) and rotate ...".
  class: actions

### F11 Editorial / less-is-more flags

#4 · 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce · "type: correction ... Danfoss software 5.5.2 fixes the unauthenticated stack-based buffer overflow CVE-2026-129713"
  The record is typed correction but its section states a vendor development (a fix published in the 22 December revision) and names nothing the entry had wrong. The 2026-10-13 entry records the same revision as an update (2026-12-23). The earlier text was right when written (the advisory then promised an upcoming 5.5.x). Retype it as update, or have the section say which statement is replaced.
  class: revision

#5 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "Omaha and Douglas County officials have confirmed that their 13 December cyberattack was ransomware and that data was stolen, without saying which data."
  The record summary stops after the officials' confirmation, while the section also states "The INC ransomware gang has claimed the attack and threatened to publish the data unless paid". The summary should state what the section states. Fix: add "INC Ransom claims the attack." to updates[].summary.

#6 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "The database, API-key and password-reset stages start no process, so a clean endpoint check proves nothing."
  Huntress says "endpoint telemetry can't rule them out" and "Don't treat a clean check as proof"; "proves nothing" is stronger. Fix: "so a clean endpoint check does not rule them out".
  class: modality

#7 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "techniques: [T1190, T1098, T1059.001, T1134.001]"
  Huntress describes a behaviour with no id: "**Cleanup.** The exploit deletes its own staged files." (indicator removal, file deletion, T1070.004). It is also the reason actions[1] says to snapshot first. Add T1070.004.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 4)

Coverage: no missed angle found (the in-window Nexi, Wallonia-Brussels and New Zealand police items were triaged by S4 and their drops hold; Swiss commune, RailAway and holiday-shutdown items are already covered). Halo posted a further patching update at 05:02 UTC, after the entry's dated 04:31 state.
Claims: 34 in scope, 34 with a verdict row (F3 1, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce
  claim_id: "41751fb757"
  url_or_quote: 'Upgrade to 5.5.2 or later; keep the management interface off the public internet until the upgrade is done.'
  summary: 'No page bounds the advice to "until the upgrade is done". The Danfoss advisory lists it as a standing mitigation ("avoiding Internet exposure of all units on public IP", and remote access "only through a secure VPN or in general over a protected network"), and Claroty says to "avoid exposing management interfaces directly to the Internet". The sentence reads as if the interface may go back online once patched, and it contradicts this entry''s own actions[0] and Defender takeaway and the referenced 2026-10-13 entry. Fix: cut "until the upgrade is done".'
- code: F4
  category: hallucinated-fact
  entry: runs/2026-12-28/2026-12-28T0355Z-intel.md
  url_or_quote: 'the CERT-Bund advisory of 2026-12-22 reached the 2026-12-24 fire, which counted Pexip as patch cycle without opening the vendor bulletin'
  summary: 'The committed ledger work/2026-12-24T0355Z-intel/bodies.tsv shows that the 12-24 fire did open the bulletin: https://docs.pexip.com/admin/security_bulletins.htm, extract, 104814 chars, fetched 2026-12-24T04:06:25Z (WID-SEC-2026-5503 at 04:05:48Z), inside that fire''s S1 window. S1 then recorded Pexip as "patch cycle (authenticated, DoS or no exploitation)". The stated cause of the miss is wrong. Fix: "which read the vendor bulletin and still counted Pexip as patch cycle", or cut the clause after "patch cycle".'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: 'on any sign, rotate every password, API key and secret stored in HaloPSA from a clean machine.'
  summary: 'The entry nowhere says to isolate or rebuild a server that shows the signs, although the chain ends in SYSTEM code execution and the WAF alternative in actions[0] leaves the server running. Huntress: "If you find any of these signs, isolate the server and engage your incident response team." The Hacker News: "isolate servers where compromise is found, rebuild any machine where code execution on Windows is confirmed". This changes the response decision. Fix in actions[1]: "on any sign, isolate the server (rebuild it where code execution is confirmed) and rotate ...".'
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce
  url_or_quote: 'type: correction ... Danfoss software 5.5.2 fixes the unauthenticated stack-based buffer overflow CVE-2026-129713'
  summary: 'The record is typed correction but its section states a vendor development (a fix published in the 22 December revision) and names nothing the entry had wrong. The 2026-10-13 entry records the same revision as an update (2026-12-23). The earlier text was right when written (the advisory then promised an upcoming 5.5.x). Retype it as update, or have the section say which statement is replaced.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: 'Omaha and Douglas County officials have confirmed that their 13 December cyberattack was ransomware and that data was stolen, without saying which data.'
  summary: 'The record summary stops after the officials'' confirmation, while the section also states "The INC ransomware gang has claimed the attack and threatened to publish the data unless paid". The summary should state what the section states. Fix: add "INC Ransom claims the attack." to updates[].summary.'
- code: F11
  category: editorial-advisory
  class: modality
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: 'The database, API-key and password-reset stages start no process, so a clean endpoint check proves nothing.'
  summary: 'Huntress says "endpoint telemetry can''t rule them out" and "Don''t treat a clean check as proof"; "proves nothing" is stronger. Fix: "so a clean endpoint check does not rule them out".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: 'techniques: [T1190, T1098, T1059.001, T1134.001]'
  summary: 'Huntress describes a behaviour with no id: "**Cleanup.** The exploit deletes its own staged files." (indicator removal, file deletion, T1070.004). It is also the reason actions[1] says to snapshot first. Add T1070.004.'
```

## Retro

Run-note claims about earlier fires (late coverage, drops) are the costliest part: they needed greps of old bodies.tsv, news-seen.tsv and run records that the scope file does not point to.
Change: have the composer name the file and line behind each late-coverage sentence, so s1 checks it in one read.

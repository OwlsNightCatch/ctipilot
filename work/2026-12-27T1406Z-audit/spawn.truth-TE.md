# Truth pass truth-TE

Run id: 2026-12-27T1406Z-audit. Today is 2026-12-27 (UTC). Audit window: 2026-12-20T14:06Z to 2026-12-27T14:06Z.
Ledger: `work/2026-12-27T1406Z-audit/truth-TE.ledger.yaml`. Settled claims left out: `work/2026-12-27T1406Z-audit/truth-TE.settled.yaml`.

## Entries

- entries/2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a.md
- entries/2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix.md
- entries/2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain.md
- entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md
- entries/2026-11-22/monai-label-path-traversal-zero-day-found-by-cairn-ai-agents.md
- entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md
- entries/2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap.md
- entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md
- entries/2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated.md
- entries/2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline.md
- entries/2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup.md
- entries/2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer.md
- entries/2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command.md
- entries/2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned.md
- entries/2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december.md
- entries/2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip.md
- entries/2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password.md
- entries/2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition.md
- entries/2026-12-27/rhysida-affiliate-built-its-intrusion-framework.md

## Your contract

You are a retrospective truth pass, tag `truth-TE`. Assume nothing, fetch ground truth. You have no scope file: your scope is every claim in `work/2026-12-27T1406Z-audit/truth-TE.ledger.yaml`, grouped under a `# entry:` line per entry.

- **Stamps.** `truth-TE.started_at` first and `truth-TE.ended_at` last (`date -u +"%Y-%m-%dT%H:%M:%SZ" | tee …`) in place of the `verify.<tag>.*` stamps, progress in `truth-TE.progress`.
- **Reading.** Walk the ledger page by page: its closing `pages:` block names each cited page once, with the claims that rest on it, the cached body and the read mode. One grep call per page answers all its claims. Read a `fetch: fresh` page again with `--fresh`, and a page whole only where the grep leaves a claim open.
- **Checks.** Every claim of the ledger with your checks 1 to 11 and the IOC rule of check 18. A claim an entry carries that the ledger does not list was settled by earlier passes: do not read it. Read the claims marked `why: unread-fix` first and report each as a `leads_6a` row. On its `rating` claim also the priority bar of check 13 and the Admiralty rating against the sourcing present (F17).
- **Output.** `truth-TE.claims.yaml`: one verdict row per ledger claim, in the row shape of your § Return format. `truth-TE.yaml`: a top-level `entries:` list with one row per listed entry, clean ones included, `{entry, verdict: clean|imprecision|factual-error, defect, ground_truth, ground_truth_url, passage}`, where `passage` is the verbatim ground-truth text the main agent re-reads before it acts. An entry with step 6a leads also carries `leads_6a:` rows `{finding, outcome: held|failed|new-defect, passage}`, one per lead.
- **Close.** No `verify_close.py`. Your last call runs `python3 tools/claim_ledger.py 2026-12-27T1406Z-audit --truth-coverage TE` and stamps `ended_at` only once it lists no claim without a row.

## What you check per entry

- every `cves[]` id and CVSS against the **per-CVE authority** (vendor PSIRT / per-CVE advisory / discloser's per-vulnerability page). A roundup, even the same publisher's, is never sufficient (Phase 2 item 4 of the intel run, applied retroactively).
- KEV/exploitation claims, version boundaries, affected/patched products, victim statements, attribution claims, and every `evidence[]` quote verbatim against its cited URL;
- every `techniques[]` id **active in the pinned `attack/enterprise-attack.json`**: mechanical ground truth, never memory;
- `classification` consistency with the sourcing actually present, `closed_sources` tracing to a readable drop file, no IOCs, and frontmatter⇔body agreement. On an updated entry this includes the changelog: each `## <Type> — <at>` section's claims against their cited sources, the record's `summary` against its section, and the main analysis against the current frontmatter (an `update` that moved `cves[].status` to exploited while the analysis still says "no exploitation observed" is a self-contradiction, and a `correction` whose fixed statement is still wrong is a factual error).

## Leads

Report each step 6a lead as a `leads_6a` row. Decide each step 5b lead: a real non-verbatim quote or a mis-bound CVE is a defect, a page edited since publication is an imprecision with the page's present wording as `passage`. Answer each open question in the entry's `defect` field, or as a `note` on a clean row.

- `2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) The cited EUVD page carries 'Exploited since Dec 16, 2026, 12:00:00 AM' and nothing about CISA or an earlier 2026-11-23 reading. The CISA listing date is true (KEV added 2026-12-16, CISA alert of that d… | applied: F5 iControl: CISA 2026-12-16 KEV alert cited on the clause naming the listing day
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:31:00Z [2ad2b954e5]: ENISA's EUVD record now lists the flaw as exploited since 2026-12-16, the day CISA added it to its catalogue (
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:31:00Z [bea12a06a5]: ), not since 2026-11-23 as it did when the previous update was written (
- `2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: Cisco's advisory (https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2) words the impact as "could allow an unauthenticated, remote attacker to bypass aut… | applied: Cisco FMC: summary "could let" and body "could give", Cisco's "could allow" kept on every surface
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: VulnCheck (https://www.vulncheck.com/blog/cisco-fmc-auth-bypass-cve-2026-20079) writes "Any of the following may clear the injected session: Dashboard and widget interaction from authenticated users clears the 'old sess… | applied: Cisco FMC: "dashboard interaction by authenticated users … may clear the injected session"; Detection clause now "a web-UI login may clear the injected session"
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F5: The whole paragraph of the 2026-09-13 section carries no inline citation. Talos (https://blog.talosintelligence.com/fmc-ongoing-exploitation/) does state each fact: "a Python SOCKS5 proxy (socks5.py) and a reverse-SSH t… | applied: Cisco FMC: Talos 2026-09-09 cited at the end of the 2026-09-13 section paragraph
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) VulnCheck's second arm is "on systems that aren’t commonly interacted with or directly authenticated to the web UI"; the clause drops "to the web UI", so a reader can take any login (SSH, API) to close… | applied: Cisco FMC: "appliances whose web UI is rarely used or logged into" on the title, body, record summary and 2026-09-20 section
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): title [33ab43254e]: CVE-2026-20079 — Cisco Secure FMC: unauthenticated bypass to root (CVSS 10.0), likely exploitable only shortly after boot or on appliances whose web UI is rare…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): summary [4040112f78]: CVE-2026-20079 is a CVSS 10.0 authentication bypass in the web interface of Cisco Secure Firewall Management Center that could let an unauthenticated remote at…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [3759cd64df]: Cisco Secure Firewall Management Center is the box that holds the policy, the rules and the credentials for a firewall fleet, and CVE-2026-20079 could give an…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [2fb09f932b]: VulnCheck also found the precondition is fragile — dashboard interaction by authenticated users, cloud-managed session activity, or a periodic cleanup may clea…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [43a40888e2]: Detection, and the discriminator: both advisories key compromise assessment on the same artifact — a `package_info.pl` invocation against `/var/tmp/license.tmp…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [b404499ee2]: Because a web-UI login may clear the injected session, correlate any unauthenticated web-UI activity against appliance boot and uptime records — a request sequ…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-09-13T04:37:32Z [6c2168cdae]: A JSP file appearing in the CSM Tomcat webroot, or a JAR-based executor querying the FMC's own user database, is UAT-12197's signature; Talos lists DNS-over-HT…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:30:04Z [73e85aa264]: VulnCheck says exploitation is likely possible only shortly after boot or on appliances whose web UI is rarely used or logged into (
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): record 2026-12-20T15:30:04Z [b147151656]: Cisco's advisory never said its first release lacked a fix: its revision table dates the per-train hot fixes and the first compromise check to revision 2.0 of…
- `2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: The 2026-12-20T15:34:08Z section's one citation ends a sentence that chains two facts. The cited Hotfix 4 page carries only the second: 'This release supersedes N-central 2026.3 Hotfix 3 (build 2026.3.1.13).' It says no… | applied: N-able third chain: the unsourced "Hotfix 3 status page is no longer published" clause dropped from section and record summary
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F11: 'is covered separately' is composition rationale in reader-facing text (the earlier entry is already in references[]). State the fact the reader needs, for example that the first flaw set is a separate finding, or drop… | applied: Declined: N-able third chain "covered separately": pre-existing advisory; carried forward in the report
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:34:08Z [6f72538207]: N-able's Hotfix 4 notice says the release supersedes Hotfix 3, build 2026.3.1.13 (
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:34:08Z [1c3a4d8a16]: No cited page names the actor or ransomware behind the August chain.
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): record 2026-12-20T15:34:08Z [d3323022d6]: Huntress cannot confirm which exploit the attacker used on the fully patched server and does not say it had been compromised before; no cited page names the ac…
  - open question: reader text 'is covered separately' talks about another entry. Settle it.
- `2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F11: The record summary's second sentence narrates the editorial change ("are now cited") instead of stating a reader-facing fact (check 10d: narrating the edit itself is F11). The 2026-12-20 section carries only the 2026.4.… | applied: N-able 33: record summary sentence narrating the CNA citations cut
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) EUVD-2026-126971 (CVE-2026-129286) reads "An attacker able to supply or modify the update metadata received by the server can write files outside the download directory and execute code" and EUVD-2026-1… | applied: N-able 33: "describe each flaw, most with the authentication it needs"
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) The release notes say "customers running on-premises N-central deployments should upgrade their servers as soon as possible. Hosted N-central servers are upgraded by N-able." The clause drops "on-premis… | applied: N-able 33: "tells on-premises customers to upgrade their servers"
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-11-18T05:12:35Z [bddf0915d1]: N-able's CNA records for twelve of these ids, CVE-2026-129276 to CVE-2026-129287, describe each flaw, most with the authentication it needs (
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:39:57Z [0c532c1f10]: N-able released N-central 2026.4.2 (build 2026.4.2.8) on 2026-12-14 and tells on-premises customers to upgrade their servers to it as soon as possible, after f…
- `2026-11-22/monai-label-path-traversal-zero-day-found-by-cairn-ai-agents`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) The 0.8.7, 0.8.8 and 0.8.9 release notes each rate a fixed flaw critical, but the 0.8.10 notes (https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.10) list no security advisory or severity: "T… | applied: MONAI: record summary "0.8.7 to 0.8.9 … each fixing a critical flaw, and then 0.8.10, which asks server operators to upgrade to it and disables HTTP model uplo…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): record 2026-12-20T15:44:06Z [1f12871342]: MONAI Label released 0.8.7 to 0.8.9 after 0.8.6, each fixing a critical flaw, and then 0.8.10, which asks server operators to upgrade to it and disables HTTP m…
- `2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F11: The section is dated 2026-12-13 but now reports a record update of 2026-12-16, three days after its own heading, which reads as a time paradox. The EUVD read is right (fresh read: 'updated Dec 16, 2026, 1:11:55 AM ... E… | applied: F5 APM: 2026-12-13 section restored to "updated on 2026-12-10"; internal record now says only the Detection line names the new stamp
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): record 2026-12-20T15:25:21Z [2691ef102a]: The EUVD record's revision stamp has moved since (last updated 2026-12-16, same exploitation date), so the Detection line names the new stamp.
- `2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap`
  - step 5b, page check `citation-cve`: the citation that covers 'A fleet already on the September builds is therefore fixed for CVE-2026-131524 only.' is https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x, which does not mention CVE-2026-131524. Another source does, cite that page: https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV
- `2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated`
  - open question: the CNA bound for Zurich Patch 10 was declined without a re-check. Check it.
- `2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline`
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): body [041f38d052]: **Exposure:** an Entra ID tenant that connected Dynamics 365 to ClickDimensions through an application registration whose client secret was entered into the se…
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): body [e51a42af2b]: **Defender takeaway:** delete the Click client secret now and keep it deleted until the vendor says otherwise (
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): body [f236249bbf]: ), revoke the credentials of the connectors the vendor lists in its 23 December post (Oktopost and GoToWebinar excepted) at each provider (
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): section 2026-12-24T04:46:04Z [4233124e97]: It asks administrators to review activity from 18 December for every application registration, account and connector credential used with it, including audit l…
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): section 2026-12-24T04:46:04Z [5cb4f901ed]: It adds that not finding its listed indicators does not confirm an environment was not accessed, and that activity logs are kept only for a limited period, so…
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): section 2026-12-24T04:46:04Z [ffc2a83538]: On 2026-12-23 ClickDimensions said the credentials involved may extend beyond the Dynamics connection to credentials for connectors set up in the product, and…
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): section 2026-12-24T04:46:04Z [da2b94d558]: The same post asks Online customers to rotate the Entra ID client secret, deleting the existing one, while the earlier post below it still says not to enter a…
- `2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup`
  - open question: cves[].status `exploited` rests on Apple's hedged 'may have been exploited'. Report Apple's words as they stand today and whether any second source or KEV listing exists.
- `2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command`
  - step 6a, fix after the last pass of 2026-12-24T0355Z-intel: F18: The iteration-3 fix added "made while the host was unpatched" but left "on an unpatched host" in front of it. The phrase is now doubled and the original defect stands: after actions[0] has upgraded every host, "on an un… | applied: four words removed from the action, nothing added
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): body [c6d71c01bb]: CVSS 3.0 9.8).
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): body [201e28dbdf]: CVSS 3.0 7.5).
  - step 5b, page check `quote-literal`: evidence quote attributed to JVN is not a contiguous passage of https://jvn.jp/en/jp/JVN73624238/, https://jvn.jp/en/jp/JVN87281170/, https://jvn.jp/en/jp/JVN47533099/ (the page(s) it binds to): 'The developer states that attacks exploiting CVE-2026-144980 have been observed.'… Shorten it to the fragment the page carries, split it into two records, or drop the quotation. Saved bodies: work/2026-12-27T1406Z-audit/quote-bodies/
  - open question: four words were deleted from the action after the last read. Re-read the action.
- `2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december`
  - open question: one Exposure clause was moved after the last pass. Re-read the Exposure line.
- `2026-12-27/rhysida-affiliate-built-its-intrusion-framework`
  - open question: priority: `notable` despite the overlap with a Swiss tax office case. Check the overlap's wording.

## House rules

- Scratch files go only under `work/2026-12-27T1406Z-audit/` with your own tag `truth-TE` in the name.
- Seven other passes and three research agents run beside you. Write only your own files.
- Never edit an entry, state or a run record. You report, the main agent applies.
- `passage` is verbatim page text, so the main agent can find it with a literal search in the cached body.
- Mark a doubtful finding `(low confidence)` in `defect`.

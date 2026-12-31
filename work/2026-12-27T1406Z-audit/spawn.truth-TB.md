# Truth pass truth-TB

Run id: 2026-12-27T1406Z-audit. Today is 2026-12-27 (UTC). Audit window: 2026-12-20T14:06Z to 2026-12-27T14:06Z.
Ledger: `work/2026-12-27T1406Z-audit/truth-TB.ledger.yaml`. Settled claims left out: `work/2026-12-27T1406Z-audit/truth-TB.settled.yaml`.

## Entries

- entries/2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable.md
- entries/2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover.md
- entries/2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass.md
- entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md
- entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md
- entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
- entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md
- entries/2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912.md
- entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md
- entries/2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited.md
- entries/2026-12-23/dicker-data-temporary-access-passes-delegated-admin.md
- entries/2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code.md
- entries/2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest.md
- entries/2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw.md

## Your contract

You are a retrospective truth pass, tag `truth-TB`. Assume nothing, fetch ground truth. You have no scope file: your scope is every claim in `work/2026-12-27T1406Z-audit/truth-TB.ledger.yaml`, grouped under a `# entry:` line per entry.

- **Stamps.** `truth-TB.started_at` first and `truth-TB.ended_at` last (`date -u +"%Y-%m-%dT%H:%M:%SZ" | tee …`) in place of the `verify.<tag>.*` stamps, progress in `truth-TB.progress`.
- **Reading.** Walk the ledger page by page: its closing `pages:` block names each cited page once, with the claims that rest on it, the cached body and the read mode. One grep call per page answers all its claims. Read a `fetch: fresh` page again with `--fresh`, and a page whole only where the grep leaves a claim open.
- **Checks.** Every claim of the ledger with your checks 1 to 11 and the IOC rule of check 18. A claim an entry carries that the ledger does not list was settled by earlier passes: do not read it. Read the claims marked `why: unread-fix` first and report each as a `leads_6a` row. On its `rating` claim also the priority bar of check 13 and the Admiralty rating against the sourcing present (F17).
- **Output.** `truth-TB.claims.yaml`: one verdict row per ledger claim, in the row shape of your § Return format. `truth-TB.yaml`: a top-level `entries:` list with one row per listed entry, clean ones included, `{entry, verdict: clean|imprecision|factual-error, defect, ground_truth, ground_truth_url, passage}`, where `passage` is the verbatim ground-truth text the main agent re-reads before it acts. An entry with step 6a leads also carries `leads_6a:` rows `{finding, outcome: held|failed|new-defect, passage}`, one per lead.
- **Close.** No `verify_close.py`. Your last call runs `python3 tools/claim_ledger.py 2026-12-27T1406Z-audit --truth-coverage TB` and stamps `ended_at` only once it lists no claim without a row.

## What you check per entry

- every `cves[]` id and CVSS against the **per-CVE authority** (vendor PSIRT / per-CVE advisory / discloser's per-vulnerability page). A roundup, even the same publisher's, is never sufficient (Phase 2 item 4 of the intel run, applied retroactively).
- KEV/exploitation claims, version boundaries, affected/patched products, victim statements, attribution claims, and every `evidence[]` quote verbatim against its cited URL;
- every `techniques[]` id **active in the pinned `attack/enterprise-attack.json`**: mechanical ground truth, never memory;
- `classification` consistency with the sourcing actually present, `closed_sources` tracing to a readable drop file, no IOCs, and frontmatter⇔body agreement. On an updated entry this includes the changelog: each `## <Type> — <at>` section's claims against their cited sources, the record's `summary` against its section, and the main analysis against the current frontmatter (an `update` that moved `cves[].status` to exploited while the analysis still says "no exploitation observed" is a self-contradiction, and a `correction` whose fixed statement is still wrong is a factual error).

## Leads

Report each step 6a lead as a `leads_6a` row. Decide each step 5b lead: a real non-verbatim quote or a mis-bound CVE is a defect, a page edited since publication is an imprecision with the page's present wording as `passage`. Answer each open question in the entry's `defect` field, or as a `note` on a clean row.

- `2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) CISA describes these behaviours for 'Gunra’s Windows encryptor' (the IsDebuggerPresent check, the C:\\Windows and C:\\Program Files exclusions, drive-letter enumeration); the entry says 'The encryptor'… | applied: Gunra: "The Windows encryptor enumerates drives"
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [495fe1ad1c]: The Windows encryptor enumerates drives through native APIs, checks for a debugger, skips system directories to avoid encrypting non-critical files and encrypt…
- `2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: 'still says' is a statement about the current state of a revisable page, with neither the revision nor the day read in the prose. The cached Adobe page prints 'Last updated on Aug 18, 2026' and, as read 2026-12-20, 'Ado… | applied: Adobe CVE-2026-71362: "Adobe's bulletin, as read on 2026-12-20, still says"
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: Body paragraph 2 closes on the same present-state clause with no revision or read date (Adobe page: 'Last updated on Aug 18, 2026'); give the same 'as of 2026-12-20' anchor. | applied: Adobe CVE-2026-71362: second body clause anchored the same way
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: The record summary restates the undated 'still says' clause; once the section is anchored to 2026-12-20 the summary must carry the same anchor (Adobe's page is last updated 2026-08-18). | applied: Adobe CVE-2026-71362: record summary anchored the same way
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [96253838e5]: while Adobe's bulletin, as read on 2026-12-20, still says it is not aware of exploits.
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:34:08Z [2ff3bf658d]: CISA lists CVE-2026-71362 as a known exploited vulnerability since 2026-09-24, so the flaw no longer sits short of active exploitation, though Adobe's bulletin…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): record 2026-12-20T15:34:08Z [4381ed0243]: CISA has listed CVE-2026-71362 as known exploited since 2026-09-24, though Adobe's bulletin, as read on 2026-12-20, still says it is not aware of exploits; San…
- `2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F13: (low confidence) Wiz's plugin material is not tied to CVE-2026-82329 alone: its CVE-2026-82329 section lists configuration exfiltration, persistent admin accounts, token minting, join-key theft, enumeration and attacker… | applied: JFrog: "a Groovy user plugin dropped on compromised Artifactory instances survives patching"
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F13: (low confidence) Same wording and same page evidence as the body clause: Wiz lists Groovy plugin deployment under post-exploitation on compromised instances in general, not under its CVE-2026-82329 exploitation list. | applied: JFrog: 2026-12-20 section, same narrowing
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F13: (low confidence) Record summary restates the same link; narrow together with the body and section clauses. | applied: JFrog: record summary, "dropped on compromised instances"
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [deed99a6ea]: Wiz reports, in a section it added on 2026-09-17, that a Groovy user plugin dropped on compromised Artifactory instances survives patching and that a stolen Ac…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [65e2c7250d]: No party reported exploitation at disclosure; the updates below record it within days.
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [37e506724d]: **Defender takeaway:** patch every self-hosted branch to its fixed build now.
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:32:55Z [15f9e707b5]: Wiz reports, in a section it added on 2026-09-17, that Groovy user plugins attackers dropped on compromised Artifactory instances survive patching, and that a…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): record 2026-12-20T15:32:55Z [acd277d243]: JFrog's advisory says the flaw may allow an unauthenticated attacker to obtain administrative privileges and publishes a workaround, an additional join key fol…
- `2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root`
  - step 6a, claim no pass has read (2026-12-25T0355Z-intel): section 2026-12-25T04:50:11Z [3ee17312e2]: NFS servers on these can now install and reboot.
  - open question: Ubuntu's page changed on 2026-12-27, read it fresh.
- `2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) Huntress gives the 3,722 count as of December 15 19:21 UTC (Update #9) but prints 'On nearly a third of impacted servers, attackers went beyond the initial exploit' only in Update #7 (as of December 11,… | applied: NemesIIS: 3,722 count kept to 2026-12-15, the nearly-a-third share scoped to 2026-12-11
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) ASEC names only the file C:\Windows\WinSxS\x86_netfx4-aspnet_webadmin_<version>\default.aspx and says it is installed by default; the words 'old' and 'administration page' are not on the ASEC page (Reve… | applied: NemesIIS: "a default.aspx page Windows installs by default in its component store (WinSxS)", ASEC's own wording
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:28:34Z [4783347114]: The ASP.NET filter that strips the cookieless-session token from the URL does not reset its saved query position when it removes a parent-directory segment, so…
- `2026-12-12/czech-interior-ministry-shuts-down-its-network-after`
  - step 6a, claim no pass has read (2026-12-23T0355Z-intel): body [d30b77c6e5]: **Detection:** The sources give no technical account of attacker tooling or on-host behaviour.
  - open question: the Detection line was rewritten from a CTK paraphrase to Lupa's direct quote. Check it.
- `2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access`
  - step 6a, claim no pass has read (2026-12-22T0355Z-intel): body [5e8b5e014f]: Drupal 11.3.x and below, which receive no security coverage, have no fixed release in the advisory.
- `2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited`
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): section 2026-12-24T04:46:04Z [d6c52ebd15]: The upgrade to 10.8.1 covers both.
  - open question: inclusion and priority: single vendor bulletin, no named deployment here. Check the exploitation statement word for word.
- `2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest`
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): body [9f02aa03e0]: **Exposure:** KVM and Proxmox VE hosts whose guests use virtio-net on vhost-net, above all where the guests are run by others, since the attacker needs root in…
  - step 6a, claim no pass has read (2026-12-24T0355Z-intel): body [adf450c175]: On other KVM hosts treat guest root as a possible route to the host until the distribution ships a build.
- `2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw`
  - step 5b, page check `quote-literal`: evidence quote attributed to CleverReach is not a contiguous passage of https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall (the page(s) it binds to): 'Unbefugte Dritte haben eine bis dahin unbekannte Sicherheitslücke ausgenutzt und sich so k'… Shorten it to the fragment the page carries, split it into two records, or drop the quotation. Saved bodies: work/2026-12-27T1406Z-audit/quote-bodies/

## House rules

- Scratch files go only under `work/2026-12-27T1406Z-audit/` with your own tag `truth-TB` in the name.
- Seven other passes and three research agents run beside you. Write only your own files.
- Never edit an entry, state or a run record. You report, the main agent applies.
- `passage` is verbatim page text, so the main agent can find it with a literal search in the cached body.
- Mark a doubtful finding `(low confidence)` in `defect`.

# Truth pass truth-TC

Run id: 2026-12-27T1406Z-audit. Today is 2026-12-27 (UTC). Audit window: 2026-12-20T14:06Z to 2026-12-27T14:06Z.
Ledger: `work/2026-12-27T1406Z-audit/truth-TC.ledger.yaml`. Settled claims left out: `work/2026-12-27T1406Z-audit/truth-TC.settled.yaml`.

## Entries

- entries/2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce.md
- entries/2026-07-09/unk-masstraction-roundcube-edge-exploitation.md
- entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md
- entries/2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce.md
- entries/2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync.md
- entries/2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions.md
- entries/2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce.md
- entries/2026-11-11/vates-xen-orchestra-vsa-2026-062-auth-bypass-exploited.md
- entries/2026-11-25/greynoise-gt13-check-point-management-servers.md
- entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md
- entries/2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm.md
- entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md
- entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md
- entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md
- entries/2026-12-23/cve-2026-128050-mirth-connect-bridgelink-default-admin.md
- entries/2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption.md
- entries/2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function.md
- entries/2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials.md
- entries/2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins.md

## Your contract

You are a retrospective truth pass, tag `truth-TC`. Assume nothing, fetch ground truth. You have no scope file: your scope is every claim in `work/2026-12-27T1406Z-audit/truth-TC.ledger.yaml`, grouped under a `# entry:` line per entry.

- **Stamps.** `truth-TC.started_at` first and `truth-TC.ended_at` last (`date -u +"%Y-%m-%dT%H:%M:%SZ" | tee …`) in place of the `verify.<tag>.*` stamps, progress in `truth-TC.progress`.
- **Reading.** Walk the ledger page by page: its closing `pages:` block names each cited page once, with the claims that rest on it, the cached body and the read mode. One grep call per page answers all its claims. Read a `fetch: fresh` page again with `--fresh`, and a page whole only where the grep leaves a claim open.
- **Checks.** Every claim of the ledger with your checks 1 to 11 and the IOC rule of check 18. A claim an entry carries that the ledger does not list was settled by earlier passes: do not read it. Read the claims marked `why: unread-fix` first and report each as a `leads_6a` row. On its `rating` claim also the priority bar of check 13 and the Admiralty rating against the sourcing present (F17).
- **Output.** `truth-TC.claims.yaml`: one verdict row per ledger claim, in the row shape of your § Return format. `truth-TC.yaml`: a top-level `entries:` list with one row per listed entry, clean ones included, `{entry, verdict: clean|imprecision|factual-error, defect, ground_truth, ground_truth_url, passage}`, where `passage` is the verbatim ground-truth text the main agent re-reads before it acts. An entry with step 6a leads also carries `leads_6a:` rows `{finding, outcome: held|failed|new-defect, passage}`, one per lead.
- **Close.** No `verify_close.py`. Your last call runs `python3 tools/claim_ledger.py 2026-12-27T1406Z-audit --truth-coverage TC` and stamps `ended_at` only once it lists no claim without a row.

## What you check per entry

- every `cves[]` id and CVSS against the **per-CVE authority** (vendor PSIRT / per-CVE advisory / discloser's per-vulnerability page). A roundup, even the same publisher's, is never sufficient (Phase 2 item 4 of the intel run, applied retroactively).
- KEV/exploitation claims, version boundaries, affected/patched products, victim statements, attribution claims, and every `evidence[]` quote verbatim against its cited URL;
- every `techniques[]` id **active in the pinned `attack/enterprise-attack.json`**: mechanical ground truth, never memory;
- `classification` consistency with the sourcing actually present, `closed_sources` tracing to a readable drop file, no IOCs, and frontmatter⇔body agreement. On an updated entry this includes the changelog: each `## <Type> — <at>` section's claims against their cited sources, the record's `summary` against its section, and the main analysis against the current frontmatter (an `update` that moved `cves[].status` to exploited while the analysis still says "no exploitation observed" is a self-contradiction, and a `correction` whose fixed statement is still wrong is a factual error).

## Leads

Report each step 6a lead as a `leads_6a` row. Decide each step 5b lead: a real non-verbatim quote or a mis-bound CVE is a defect, a page edited since publication is an imprecision with the page's present wording as `passage`. Answer each open question in the entry's `defect` field, or as a `note` on a clean row.

- `2026-07-09/unk-masstraction-roundcube-edge-exploitation`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F5: The patch status in the Defender takeaway has no inline citation. The paragraph above it cites only Proofpoint, which calls the flaws 'n-day vulnerabilities' and says the targets 'were all running versions of Roundcube… | applied: Masstraction: CISA KEV catalogue cited at "both exploited CVEs are patched upstream"
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [68e32f21a5]: **Defender takeaway:** the confirmed targets are North American universities, but both exploited CVEs are patched upstream (
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [20e49892fe]: and apply to any exposed unpatched Roundcube instance — so the transferable lesson is to defend webmail as an edge device: patch-verify Roundcube and hunt the…
- `2026-08-15/france-dgfip-tax-authority-credential-intrusion`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) ANSSI's own page says "Du fait du placement de ses sondes de détection, de l'absence de marqueurs de compromission réseau pertinents et de règles de détection spécifiques à cette menace, l'ANSSI n'a pas… | applied: DGFiP: record summary names the edges-only sensor placement and the missing application-log access as The Hacker News's account
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:15:13Z [c1f445ef53]: not a statement on ANSSI's page.
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): record 2026-12-20T15:15:13Z [bf725b7b95]: Four statements corrected: the ministry names credential misuse but does not say no vulnerability was exploited, the edges-only sensor placement and the missin…
- `2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F5: The only link in the Case 3 paragraph is the CVE record, which carries the CVSS and the 'Prior to 1.0.45 and 1.3.21' range but no Microsoft assessment; the clause that gives Microsoft's high-confidence assessment has no… | applied: LiteLLM/Kestra: Microsoft Threat Intelligence 2026-08-26 cited on the high-confidence assessment sentence
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F5: Same Case 3 paragraph: the sentence and its paragraph carry no Microsoft link (the only link is the circl CVE record), yet the miner, curl-pipe-shell and key-value facts are Microsoft's telemetry (Stage 3 and Stage 4 of… | applied: LiteLLM/Kestra: Microsoft citation at the end of the Case 3 paragraph
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [f8b62e0643]: ), a pre-authentication bypass that lets an unauthenticated, network-reachable attacker skip the login mechanism entirely, define a malicious workflow using Ke…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [a6343fa692]: A cryptominer (XMRig, RandomX-tuned) was then deployed, and a later workflow-origin event retrieved and executed a remote script via a curl-pipe-shell pattern…
- `2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F11: The 2026-12-20T15:36:31Z record summary ends 'so those are withdrawn', which narrates the edit, and the section says no such thing (check 10d, no more and no less). The record summary can stop at 'does not itemise ... o… | applied: WordPress: record summary ends at "state the privileges the code runs with"
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): record 2026-12-20T15:36:31Z [dbbb70d5c3]: Robert Ressl's write-up says no authenticated administrative action is involved and that the file inclusion can be turned into code execution; it does not item…
- `2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm`
  - step 6a, claim no pass has read (2026-12-27T0355Z-intel): body [a6c6734260]: **Exposure:** both flaws list PingIDM 7.3.0 to 7.3.3, 7.4.0 to 7.4.3, 7.5.0 to 7.5.3, 8.0.0 to 8.0.2 and 8.1.0 to 8.1.1; CVE-2026-80326 also lists 7.0.0 to 7.0…
  - open question: CVE-2026-80326 is `patch-available` although its record names no fixed version. Check it.
- `2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F16: (low confidence) Censys: 'As of December 18, 2026, no vendor or government source reports exploitation in the wild' and the flaw reaches only 'deployments configured with external identity brokering' (the WebAuthn flaw… | applied: Declined: Keycloak stays high: Red Hat rates it Critical (0-click account takeover), a PoC is public and Keycloak is identity infrastructure the constituency r…
  - open question: priority: `high` on Red Hat's Critical rating and a public PoC, in a non-default brokering configuration.
- `2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function`
  - step 5b, page check `quote-literal`: evidence quote attributed to mySites.guru is not a contiguous passage of https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/ (the page(s) it binds to): 'We know of no reports of exploitation as of 23 December 2026.'… Shorten it to the fragment the page carries, split it into two records, or drop the quotation. Saved bodies: work/2026-12-27T1406Z-audit/quote-bodies/
  - open question: priority: `notable`, a verifier suggested high. Judge it.

## House rules

- Scratch files go only under `work/2026-12-27T1406Z-audit/` with your own tag `truth-TC` in the name.
- Seven other passes and three research agents run beside you. Write only your own files.
- Never edit an entry, state or a run record. You report, the main agent applies.
- `passage` is verbatim page text, so the main agent can find it with a literal search in the cached body.
- Mark a doubtful finding `(low confidence)` in `defect`.

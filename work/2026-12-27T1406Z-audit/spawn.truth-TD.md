# Truth pass truth-TD

Run id: 2026-12-27T1406Z-audit. Today is 2026-12-27 (UTC). Audit window: 2026-12-20T14:06Z to 2026-12-27T14:06Z.
Ledger: `work/2026-12-27T1406Z-audit/truth-TD.ledger.yaml`. Settled claims left out: `work/2026-12-27T1406Z-audit/truth-TD.settled.yaml`.

## Entries

- entries/2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass.md
- entries/2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce.md
- entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md
- entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md
- entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md
- entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md
- entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md
- entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md
- entries/2026-12-17/cve-2026-151754-barracuda-email-security-gateway.md
- entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md
- entries/2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills.md
- entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md
- entries/2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas.md
- entries/2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read.md
- entries/2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do.md
- entries/2026-12-26/adminer-unauthenticated-remote-code-execution-through.md

## Your contract

You are a retrospective truth pass, tag `truth-TD`. Assume nothing, fetch ground truth. You have no scope file: your scope is every claim in `work/2026-12-27T1406Z-audit/truth-TD.ledger.yaml`, grouped under a `# entry:` line per entry.

- **Stamps.** `truth-TD.started_at` first and `truth-TD.ended_at` last (`date -u +"%Y-%m-%dT%H:%M:%SZ" | tee …`) in place of the `verify.<tag>.*` stamps, progress in `truth-TD.progress`.
- **Reading.** Walk the ledger page by page: its closing `pages:` block names each cited page once, with the claims that rest on it, the cached body and the read mode. One grep call per page answers all its claims. Read a `fetch: fresh` page again with `--fresh`, and a page whole only where the grep leaves a claim open.
- **Checks.** Every claim of the ledger with your checks 1 to 11 and the IOC rule of check 18. A claim an entry carries that the ledger does not list was settled by earlier passes: do not read it. Read the claims marked `why: unread-fix` first and report each as a `leads_6a` row. On its `rating` claim also the priority bar of check 13 and the Admiralty rating against the sourcing present (F17).
- **Output.** `truth-TD.claims.yaml`: one verdict row per ledger claim, in the row shape of your § Return format. `truth-TD.yaml`: a top-level `entries:` list with one row per listed entry, clean ones included, `{entry, verdict: clean|imprecision|factual-error, defect, ground_truth, ground_truth_url, passage}`, where `passage` is the verbatim ground-truth text the main agent re-reads before it acts. An entry with step 6a leads also carries `leads_6a:` rows `{finding, outcome: held|failed|new-defect, passage}`, one per lead.
- **Close.** No `verify_close.py`. Your last call runs `python3 tools/claim_ledger.py 2026-12-27T1406Z-audit --truth-coverage TD` and stamps `ended_at` only once it lists no claim without a row.

## What you check per entry

- every `cves[]` id and CVSS against the **per-CVE authority** (vendor PSIRT / per-CVE advisory / discloser's per-vulnerability page). A roundup, even the same publisher's, is never sufficient (Phase 2 item 4 of the intel run, applied retroactively).
- KEV/exploitation claims, version boundaries, affected/patched products, victim statements, attribution claims, and every `evidence[]` quote verbatim against its cited URL;
- every `techniques[]` id **active in the pinned `attack/enterprise-attack.json`**: mechanical ground truth, never memory;
- `classification` consistency with the sourcing actually present, `closed_sources` tracing to a readable drop file, no IOCs, and frontmatter⇔body agreement. On an updated entry this includes the changelog: each `## <Type> — <at>` section's claims against their cited sources, the record's `summary` against its section, and the main analysis against the current frontmatter (an `update` that moved `cves[].status` to exploited while the analysis still says "no exploitation observed" is a self-contradiction, and a `correction` whose fixed statement is still wrong is a factual error).

## Leads

Report each step 6a lead as a `leads_6a` row. Decide each step 5b lead: a real non-verbatim quote or a mis-bound CVE is a defect, a page edited since publication is an imprecision with the page's present wording as `passage`. Answer each open question in the entry's `defect` field, or as a `note` on a clean row.

- `2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) Calif writes 'The researcher who started all this found around 40,000 Macs with Screen Sharing reachable from the Internet' and links his x.com post: the figure is that researcher's scan, which Calif re… | applied: macOS: "Calif cites a researcher's scan that found around 40,000 Macs"
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) Record summary carries the same attribution as the section clause; align with whatever wording the section takes. | applied: macOS: record summary aligned with the section
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T15:31:00Z [14a6df669a]: Calif cites a researcher's scan that found around 40,000 Macs and explains the number by offices, labs and rack-mounted Mac minis (
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): record 2026-12-20T15:31:00Z [706dec0893]: Apple says a network attacker may be able to authenticate to Screen Sharing without valid credentials; root access is what NCSC-NL reports from the observed at…
- `2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: Sansec's page says 'Nobody needs to open the email because the malicious code runs while Magento renders it. The attack can also succeed when email delivery fails.' (The Hacker News: 'the attack can succeed even if emai… | applied: StyleSmuggler: "the attack can also succeed when delivery fails", Sansec's hedge restored
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [398ea94f0a]: The bug abuses Magento's own template engine through the `styles` property of a `POST /graphql` request to smuggle PHP past existing input safeguards, in two s…
- `2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: The record states an Okta hedge that the 2026-12-20 section never carries. The section's compromise paragraph ("In at least one tenant, multiple misconfigurations enabled the compromise: the deprecated Implicit Grant le… | applied: ARTEX: Okta's "very likely linked to the use of pentest2browser" added with its hedge to the section's compromise sentence
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): section 2026-12-20T16:00:56Z [8e9b86898d]: Okta says it observed intrusion activity very likely linked to the use of pentest2browser, and in at least one tenant multiple misconfigurations enabled the co…
- `2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F3: (low confidence) Trellix's advisory (https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/) says "Limit direct internet access to your controller", "Keep management port 3000 restricted" and "Where ag… | applied: Trellix: actions[0] "limit direct internet access to the controller and restrict management port 3000, as Trellix advises"
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F16: (low confidence) An exploited, unauthenticated, network-reachable flaw on a security management appliance is critical unless a vendor mitigation is in place by default without the defender's hand (then high). Trellix's… | applied: Declined: Trellix stays high: Hotfix 25 reaches online HX appliances automatically; the HX-DMZ manual step is carried to the next priority calibration
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): actions[0] [2fa04bf0ab]: Confirm every HX appliance runs the Security Content version Trellix lists for its release (999.108/999.208 or higher on HX Primary 10.0.x and 5.3.3), disconne…
  - step 6a, claim no pass has read (2026-12-20T1406Z-audit): body [8f5953ab3e]: **Detection:** web access logs on the console for requests to the PDF generation endpoint with unusual query parameters and for Host header values that do not…
  - open question: priority: kept `high` because Hotfix 25 reaches online appliances automatically, while HX-DMZ needs a manual hotfix.
- `2026-12-17/cve-2026-151754-barracuda-email-security-gateway`
  - step 6a, fix after the last pass of 2026-12-20T1406Z-audit: F16: (low confidence) The update makes the vendor fix unconditional: 'Patch BNSF-40690 has been deployed automatically to ESG appliances. Please confirm that the patch has been applied.' (https://trust.barracuda.com/security… | applied: Declined: Barracuda stays critical: 9.1.x and earlier get no patch and compromised appliances need review today
  - open question: priority: kept `critical` although the patch deploys automatically, because 9.1.x and earlier get none.
- `2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure`
  - open question: priority: `high` with no stated exploitation. Judge it against the high bar.
- `2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills`
  - step 6a, claim no pass has read (2026-12-22T0355Z-intel): headline [8ced285f5a]: LeaderboardCoup: malicious skills topped skills.sh's Hot list; 4,164 confirmed to carry a Windows infostealer loader
  - open question: the final headline and the registry summary were changed after the last verifier read them. Re-read the counts.
- `2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read`
  - open question: relevance rests on a 2018 trade article naming Swiss cantons as customers. Check it.

## House rules

- Scratch files go only under `work/2026-12-27T1406Z-audit/` with your own tag `truth-TD` in the name.
- Seven other passes and three research agents run beside you. Write only your own files.
- Never edit an entry, state or a run record. You report, the main agent applies.
- `passage` is verbatim page text, so the main agent can find it with a literal search in the cached body.
- Mark a doubtful finding `(low confidence)` in `defect`.

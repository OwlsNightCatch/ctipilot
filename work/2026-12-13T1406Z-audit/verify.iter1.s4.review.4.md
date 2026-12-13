# review entries/2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 3/3, evidence 3/3, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-71362 — Adobe Commerce and Magento Open Source: an unauthenticated attacker switches a customer session to another customer's account (CVSS 9.1), and a WAF vendor reports it is already blocking attempts"
    5  headline: "Adobe Commerce carries an unauthenticated customer account takeover, and Sansec says its WAF is already blocking attempts"
    6  summary: >
    7    Adobe published APSB26-92 on 2026-08-11 for seven flaws in Adobe Commerce, Adobe Commerce B2B and
    8    Magento Open Source, headed by CVE-2026-71362, an incorrect-authorization flaw rated CVSS 9.1 that
    9    Adobe's own table records as needing no authentication, no administrator privileges and no user
   10    interaction. Sansec reviewed the patch and states the flaw lets an attacker switch a customer session
   11    to another customer's account, and that its Shield WAF is already blocking exploitation attempts;
   12    Adobe states in the same bulletin that it is not aware of any exploits in the wild. The fix ships as
   13    isolated patch files rather than a release, so a merchant must be on the latest -p release of their
   14    line before it can be applied.
   15  discovered_at: "2026-08-16T05:15:00Z"
   16  updated_at: null
   17  event_date: "2026-08-11"
   18  run_id: 2026-08-16T0411Z-intel
   19  priority: high
   20  immediate_action: null
   21  tags: [vulnerabilities, auth-bypass, pre-auth, priv-esc, patch-available, data-breach]
   22  regions: [global, europe]
   23  sectors: [retail, technology, public-sector]
   24  entities: []
   25  techniques: [T1190, T1539]
   26  affected_products: ["Adobe Commerce", "Adobe Commerce B2B", "Magento Open Source"]
   27  cves:
   28    - id: CVE-2026-71362
   29      cvss: "9.1"
   30      epss: null
   31      type: auth-bypass
   32      vector: zero-click
   33      auth: pre-auth
   34      status: [exploited, patch-available, cisa-kev]
   35      affected: "Adobe Commerce 2.4.9-2026-jul, 2.4.8-2026-jul, 2.4.7-2026-jul, 2.4.6-2026-jul, 2.4.5-2026-jul and 2.4.4-2026-jul, each and earlier; Adobe Commerce B2B 1.5.3-2026-jul, 1.5.2-2026-jul, 1.4.2-2026-jul, 1.3.4-2026-jul and 1.3.3-2026-jul, each and earlier; Magento Open Source 2.4.9-2026-jul, 2.4.8-2026-jul, 2.4.7-2026-jul and 2.4.6-2026-jul, each and earlier"
   36      fixed: "Adobe Commerce 2.4.9-2026-aug through 2.4.4-2026-aug; Adobe Commerce B2B 1.5.3-2026-aug through 1.3.3-2026-aug; Magento Open Source 2.4.9-2026-aug through 2.4.6-2026-aug — distributed as isolated patch files, applied on top of the latest -p release for the line"
   37  sources:
        … 3 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 38-49
   50  closed_sources: []
   51  evidence:
        … 3 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 52-57
   58  verification: multi-source
   59  sourcing_note: >
   60    Adobe's bulletin states it is not aware of exploits in the wild, while Sansec reports its WAF
   61    blocking exploitation attempts against this CVE and BleepingComputer reports attempts detected;
   62    no party reports a compromised store. Scores, affected and fixed versions and the authentication
   63    preconditions come from Adobe's own vulnerability table.
   64  confidence: high
   65  references: []
   66  deep_dive: false
   67  deep_dive_category: null
   68  org_triage: null
   69  classification:
   70    reliability: A
   71    credibility: 2
   72  watchlist_hit: false
   73  actions:
   74    - "Apply the APSB26-92 isolated patch to every Adobe Commerce, Commerce B2B and Magento Open Source storefront — this needs the line's latest -p release in place first, so budget that step rather than assuming a one-file drop-in — and because the flaw hands over a customer session rather than a shell, invalidate existing customer sessions after patching instead of only upgrading."
   75  updates:
   76    - at: "2026-12-13T14:33:23Z"
   77      run_id: 2026-12-13T1406Z-audit
   78      type: update
   79      internal: true
   80      summary: >
   81        CISA lists CVE-2026-71362 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   82        records. The sourcing note was cut to two sentences of provenance, the closing clause on session
   83        invalidation became the Defender takeaway paragraph, and a reference to the house constituency was
   84        reworded.
   85      fields: [body, cves, sourcing_note]
   86  migrated_from: null
   87  ---
   88  
   89  Adobe's 2026-08-11 bulletin APSB26-92 fixes seven vulnerabilities in Adobe Commerce, Adobe Commerce B2B and Magento Open Source, five of them rated Critical ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)). The one that matters operationally is CVE-2026-71362, an incorrect-authorization flaw (CWE-863) which Adobe's own vulnerability table scores at CVSS 9.1 and records as requiring no authentication, no administrator privileges and no user interaction ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)). Sansec, which reviewed the patch, describes the effect concretely: the flaw lets an attacker switch a customer session to another customer account, giving access to that account and its private customer data, and Adobe's fix changes the way Magento handles customer identity in the account session ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)).
   90  
   91  The exploitation picture depends on who is speaking, and both readings belong in a triage decision. Adobe states in the bulletin that it is not aware of any exploits in the wild for any issue in the update ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)). Sansec states that its Shield web application firewall already blocks exploitation attempts against this flaw ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)), and BleepingComputer reports that attempts to exploit CVE-2026-71362 have been detected ([BleepingComputer, 2026-08-12](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-adobe-commerce-flaw-to-hijack-customer-accounts/)). Nobody reports a confirmed compromised store, so this sits between "patched, quiet" and "actively exploited" — which for a pre-authentication account takeover on an internet-facing storefront is close enough to the latter to act on.
   92  
   93  The deployment detail is what will actually cost teams time. APSB26-92 ships as isolated patch files rather than a new security release or new Composer packages, and merchants must be running the latest -p release for their supported release line before the corresponding isolated patch can be applied ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)). A store several -p releases behind therefore has a two-step upgrade in front of it, not a patch. The affected ranges differ by product and the difference matters for inventory: Adobe Commerce is listed from 2.4.9-2026-jul down to 2.4.4-2026-jul, Adobe Commerce B2B from 1.5.3-2026-jul down to 1.3.3-2026-jul, and Magento Open Source only from 2.4.9-2026-jul down to 2.4.6-2026-jul, each "and earlier", with the fixes in the corresponding -2026-aug builds of each line ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)).
   94  
   95  For the public sector the exposure is narrower than a general Magento advisory suggests but is real: public-sector bodies that run ticketing, publication or fee-payment storefronts on Commerce or Magento hold exactly the customer records this flaw hands over, and the payment-adjacent data in those accounts is what makes a session takeover worth automating.
   96  
   97  Detection, in vendor-neutral terms: because the flaw operates on session identity rather than injecting code, the signal is in application and web-access logs rather than on the host. Look for requests where a session identifier is presented against a customer account other than the one it was issued to, for a single session identifier or source address touching multiple distinct customer account contexts in quick succession, and for account-area page views and order-history reads that arrive without the preceding authentication sequence that normally establishes them. There is no file to find and no process to spot — a successful attack looks like an ordinary logged-in customer.
   98  
   99  **Defender takeaway:** the post-patch session invalidation matters as much as the patch.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -15,0 +16 @@ discovered_at: "2026-08-16T05:15:00Z"
{+updated_at: null+}
@@ -33 +34 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -59,13 +60,4 @@ sourcing_note: >
[-The vendor and the discloser describe the exploitation picture differently and both readings are-]
[-  carried here rather than reconciled.-]  Adobe's bulletin states it is not aware of exploits in the [-wild-]
[-  for any flaw in this update; Sansec, which reviewed the patch, states-]{+wild, while Sansec reports+} its[-own-] WAF[-is already-]
  blocking exploitation attempts against this [-CVE,-]{+CVE+} and BleepingComputer reports attempts [-as detected. These are-]
[-  not strictly contradictory — Adobe speaks to its own visibility at publication, Sansec to what its-]
[-  sensors saw. The CVE record carries `exploited` on the rule this store applies consistently: the flag-]
[-  marks observed exploitation activity in the wild reported by a named party, which attempts against a-]
[-  WAF are, and it is not a claim of confirmed compromise —-]{+detected;+}
  no party reports a compromised [-store, and-]
[-  the body says so. This window's SAP Commerce Cloud entry carries it on the same basis.-]{+store.+} Scores, affected and fixed [-version lines-]{+versions+} and the authentication
  preconditions [-are transcribed-]{+come+} from Adobe's own vulnerability [-table, not from the-]
[-  reporting. This flaw was disclosed on 2026-08-11 and is outside this run's window; it is published-]
[-  now because earlier fires whose windows covered it did not, and the gap was recovered by this run's-]
[-  completeness check.-]{+table.+}
@@ -73 +64,0 @@ confidence: high
[-update_of: null-]
@@ -83,0 +75,11 @@ actions:
{+updates:+}
{+  - at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-71362 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records. The sourcing note was cut to two sentences of provenance, the closing clause on session+}
{+      invalidation became the Defender takeaway paragraph, and a reference to the house constituency was+}
{+      reworded.+}
{+    fields: [body, cves, sourcing_note]+}
@@ -93 +95 @@ The deployment detail is what will actually cost teams time. APSB26-92 ships as
For [-this constituency-]{+the public sector+} the exposure is narrower than a general Magento advisory suggests …
@@ -95 +97,3 @@ For this constituency the exposure is narrower than a general Magento advisory s
… spot — a successful attack looks like an ordinary logged-in [-customer, which is why-]{+customer.+}

{+**Defender takeaway:**+} the post-patch session invalidation matters as much as the patch.

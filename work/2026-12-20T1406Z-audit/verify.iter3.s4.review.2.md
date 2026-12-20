# review entries/2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 4/4, evidence 3/3, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-71362 — Adobe Commerce and Magento Open Source: pre-authentication customer account takeover (CVSS 9.1), listed by CISA as exploited"
    5  headline: "Adobe Commerce carries an unauthenticated customer account takeover that CISA lists as exploited"
    6  summary: >
    7    Adobe's APSB26-92 of 2026-08-11 fixes CVE-2026-71362 in Adobe Commerce, Adobe Commerce B2B and
    8    Magento Open Source, an incorrect-authorization flaw rated CVSS 9.1 that Adobe records as needing
    9    no authentication, privileges or user interaction. Sansec says it lets an attacker switch a
   10    customer session to another customer's account and that its Shield WAF was already blocking
   11    attempts; Adobe's bulletin says it is not aware of any exploits in the wild, but CISA has listed
   12    the flaw as known exploited since 2026-09-24. The fix ships as isolated patch files that need the
   13    latest -p release of the line.
   14  discovered_at: "2026-08-16T05:15:00Z"
   15  updated_at: null
   16  event_date: "2026-08-11"
   17  run_id: 2026-08-16T0411Z-intel
   18  priority: high
   19  immediate_action: null
   20  tags: [vulnerabilities, auth-bypass, pre-auth, priv-esc, patch-available, data-breach, actively-exploited, cisa-kev]
   21  regions: [global, europe]
   22  sectors: [retail, technology, public-sector]
   23  entities: []
   24  techniques: [T1190]
   25  affected_products: ["Adobe Commerce", "Adobe Commerce B2B", "Magento Open Source"]
   26  cves:
   27    - id: CVE-2026-71362
   28      cvss: "9.1"
   29      epss: null
   30      type: auth-bypass
   31      vector: zero-click
   32      auth: pre-auth
   33      status: [exploited, patch-available, cisa-kev]
   34      affected: "Adobe Commerce 2.4.9-2026-jul, 2.4.8-2026-jul, 2.4.7-2026-jul, 2.4.6-2026-jul, 2.4.5-2026-jul and 2.4.4-2026-jul, each and earlier; Adobe Commerce B2B 1.5.3-2026-jul, 1.5.2-2026-jul, 1.4.2-2026-jul, 1.3.4-2026-jul and 1.3.3-2026-jul, each and earlier; Magento Open Source 2.4.9-2026-jul, 2.4.8-2026-jul, 2.4.7-2026-jul and 2.4.6-2026-jul, each and earlier"
   35      fixed: "Adobe Commerce 2.4.9-2026-aug through 2.4.4-2026-aug; Adobe Commerce B2B 1.5.3-2026-aug through 1.3.3-2026-aug; Magento Open Source 2.4.9-2026-aug through 2.4.6-2026-aug — distributed as isolated patch files, applied on top of the latest -p release for the line"
   36  sources:
        … 4 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 37-52
   53  closed_sources: []
   54  evidence:
        … 3 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 55-60
   61  verification: multi-source
   62  sourcing_note: >
   63    Adobe's bulletin states it is not aware of exploits in the wild, while Sansec reports its WAF
   64    blocking exploitation attempts against this CVE and BleepingComputer reports attempts detected;
   65    CISA lists it as known exploited since 2026-09-24, though no party names a compromised store. Scores, affected and fixed versions and the authentication
   66    preconditions come from Adobe's own vulnerability table.
   67  confidence: high
   68  references: []
   69  deep_dive: false
   70  deep_dive_category: null
   71  org_triage: null
   72  classification:
   73    reliability: A
   74    credibility: 2
   75  watchlist_hit: false
   76  actions:
   77    - "Apply the APSB26-92 isolated patch to every Adobe Commerce, Commerce B2B and Magento Open Source storefront — this needs the line's latest -p release in place first, so budget that step rather than assuming a one-file drop-in — and because the flaw hands over a customer session rather than a shell, invalidate existing customer sessions after patching instead of only upgrading."
   78  updates:
   79  … 2026-12-13T14:33:23Z correction: Sansec says a takeover gives access to the victim's account and private customer data; no cited source mentions payment data, which the analysis had named as what makes a takeover worth automating. The detection paragraph no longer says a takeover leaves no file to find, which no cited source states. CISA added CVE-2026-71362 to its Known Exploited Vulnerabilities catalogue on 2026-09-24.
   89    - at: "2026-12-20T15:34:08Z"
   90      run_id: 2026-12-20T1406Z-audit
   91      type: correction
   92      summary: >
   93        CISA has listed CVE-2026-71362 as known exploited since 2026-09-24, though Adobe's bulletin still
   94        says it is not aware of exploits; Sansec describes a switch to another customer's session, not
   95        session-cookie theft.
   96      fields: [body, headline, sourcing_note, summary, tags, techniques, title]
   97  migrated_from: null
   98  ---
   99  
  100  Adobe's 2026-08-11 bulletin APSB26-92 fixes seven vulnerabilities in Adobe Commerce, Adobe Commerce B2B and Magento Open Source, five of them rated Critical ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)). The one that matters operationally is CVE-2026-71362, an incorrect-authorization flaw (CWE-863) which Adobe's own vulnerability table scores at CVSS 9.1 and records as requiring no authentication, no administrator privileges and no user interaction ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)). Sansec, which reviewed the patch, describes the effect concretely: the flaw lets an attacker switch a customer session to another customer account, giving access to that account and its private customer data, and Adobe's fix changes the way Magento handles customer identity in the account session ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)).
  101  
  102  The exploitation picture depends on who is speaking, and both readings belong in a triage decision. Adobe states in the bulletin that it is not aware of any exploits in the wild for any issue in the update ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)). Sansec states that its Shield web application firewall already blocks exploitation attempts against this flaw ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)), and BleepingComputer reports that attempts to exploit CVE-2026-71362 have been detected ([BleepingComputer, 2026-08-12](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-adobe-commerce-flaw-to-hijack-customer-accounts/)). CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 2026-09-24 ([CISA KEV catalogue, 2026-09-24](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), while Adobe's bulletin still says it is not aware of exploits.
  103  
  104  The deployment detail is what will actually cost teams time. APSB26-92 ships as isolated patch files rather than a new security release or new Composer packages, and merchants must be running the latest -p release for their supported release line before the corresponding isolated patch can be applied ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)). A store several -p releases behind therefore has a two-step upgrade in front of it, not a patch. The affected ranges differ by product and the difference matters for inventory: Adobe Commerce is listed from 2.4.9-2026-jul down to 2.4.4-2026-jul, Adobe Commerce B2B from 1.5.3-2026-jul down to 1.3.3-2026-jul, and Magento Open Source only from 2.4.9-2026-jul down to 2.4.6-2026-jul, each "and earlier", with the fixes in the corresponding -2026-aug builds of each line ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)).
  105  
  106  For the public sector the exposure is narrower than a general Magento advisory suggests but is real: public-sector bodies that run ticketing, publication or fee-payment storefronts on Commerce or Magento hold the customer accounts this flaw hands over, and with them what Sansec calls the victim's private customer data ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)).
  107  
  108  Detection, in vendor-neutral terms: because the flaw operates on session identity rather than injecting code, the signal is in application and web-access logs rather than on the host. Look for requests where a session identifier is presented against a customer account other than the one it was issued to, for a single session identifier or source address touching multiple distinct customer account contexts in quick succession, and for account-area page views and order-history reads that arrive without the preceding authentication sequence that normally establishes them.
  109  
  110  **Defender takeaway:** the post-patch session invalidation matters as much as the patch.
  111  
  112  ## Correction — 2026-12-13T14:33:23Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 70 words, lines 112-115
  116  ## Correction — 2026-12-20T15:34:08Z
  117  
  118  CISA lists CVE-2026-71362 as a known exploited vulnerability since 2026-09-24, so the flaw no longer sits short of active exploitation, though Adobe's bulletin still says it is not aware of exploits and no party names a compromised store ([CISA KEV catalogue, 2026-09-24](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json); [Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)). Sansec describes the flaw as switching a customer session to another customer's account, not as stealing a session cookie ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "CVE-2026-71362 — Adobe Commerce and Magento Open Source: [-an unauthenticated attacker switches a-]{+pre-authentication+} customer[-session to another customer's-] account {+takeover+} (CVSS 9.1), [-and a WAF vendor reports it is already blocking attempts"-]{+listed by CISA as exploited"+}
headline: "Adobe Commerce carries an unauthenticated customer account [-takeover, and Sansec says its WAF is already blocking attempts"-]{+takeover that CISA lists as exploited"+}
@@ -7,8 +7,7 @@ summary: >
  [-Adobe published-]{+Adobe's+} APSB26-92 [-on-]{+of+} 2026-08-11 [-for seven flaws-]{+fixes CVE-2026-71362+} in Adobe Commerce, Adobe Commerce B2B and
  Magento Open Source,[-headed by CVE-2026-71362,-] an incorrect-authorization flaw rated CVSS 9.1 that [-Adobe's own table-]{+Adobe+} records as needing
  no authentication,[-no administrator-] privileges [-and no-]{+or+} user interaction. Sansec [-reviewed the patch and states the flaw-]{+says it+} lets an attacker switch a
  customer session to another customer's [-account,-]{+account+} and that its Shield WAF [-is-]{+was+} already blocking[-exploitation-]
  attempts; [-Adobe states in the same-]{+Adobe's+} bulletin [-that-]{+says+} it is not aware of any exploits in the [-wild.-]{+wild, but CISA has listed+}
{+  the flaw as known exploited since 2026-09-24.+} The fix ships as isolated patch files [-rather than a release, so a merchant must be on-]{+that need+} the
  latest -p release of [-their-]
[-  line before it can be applied.-]{+the line.+}
@@ -21 +20 @@ immediate_action: null
tags: [vulnerabilities, auth-bypass, pre-auth, priv-esc, patch-available, [-data-breach]-]{+data-breach, actively-exploited, cisa-kev]+}
@@ -25 +24 @@ entities: []
techniques: [-[T1190, T1539]-]{+[T1190]+}
@@ -66 +65 @@ sourcing_note: >
  {+CISA lists it as known exploited since 2026-09-24, though+} no party [-reports-]{+names+} a compromised store. Scores, affected and fixed versions and the …
@@ -89,0 +89,8 @@ updates:
  {+- at: "2026-12-20T15:34:08Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      CISA has listed CVE-2026-71362 as known exploited since 2026-09-24, though Adobe's bulletin still+}
{+      says it is not aware of exploits; Sansec describes a switch to another customer's session, not+}
{+      session-cookie theft.+}
{+    fields: [body, headline, sourcing_note, summary, tags, techniques, title]+}
@@ -95 +102 @@ Adobe's 2026-08-11 bulletin APSB26-92 fixes seven vulnerabilities in Adobe Comme
… that attempts to exploit CVE-2026-71362 have been detected ([BleepingComputer, 2026-08-12](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-adobe-commerce-flaw-to-hijack-customer-accounts/)). [-Nobody reports a confirmed compromised store, so this sits between "patched, quiet" and "actively exploited" — which for a pre-authentication account takeover on an internet-facing storefront is close enough to-]{+CISA added+} the [-latter-]{+flaw+} to [-act on.-]{+its Known Exploited Vulnerabilities catalogue on 2026-09-24 ([CISA KEV catalogue, 2026-09-24](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), while Adobe's bulletin still says it is not aware of exploits.+}
@@ -107,0 +115,4 @@ Sansec says a takeover gives the attacker access to the victim's account and pri

{+## Correction — 2026-12-20T15:34:08Z+}

{+CISA lists CVE-2026-71362 as a known exploited vulnerability since 2026-09-24, so the … (66 words, whole in the current state above) … to another customer's account, not as stealing a session cookie ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)).+}

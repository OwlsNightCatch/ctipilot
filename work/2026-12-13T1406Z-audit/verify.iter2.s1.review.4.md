# review entries/2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 3/4, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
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
   50    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   51      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   52      date: "2026-09-24"
   53      role: corroborating
   54  closed_sources: []
   55  evidence:
        … 3 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 56-61
   62  verification: multi-source
   63  sourcing_note: >
   64    Adobe's bulletin states it is not aware of exploits in the wild, while Sansec reports its WAF
   65    blocking exploitation attempts against this CVE and BleepingComputer reports attempts detected;
   66    no party reports a compromised store. Scores, affected and fixed versions and the authentication
   67    preconditions come from Adobe's own vulnerability table.
   68  confidence: high
   69  references: []
   70  deep_dive: false
   71  deep_dive_category: null
   72  org_triage: null
   73  classification:
   74    reliability: A
   75    credibility: 2
   76  watchlist_hit: false
   77  actions:
   78    - "Apply the APSB26-92 isolated patch to every Adobe Commerce, Commerce B2B and Magento Open Source storefront — this needs the line's latest -p release in place first, so budget that step rather than assuming a one-file drop-in — and because the flaw hands over a customer session rather than a shell, invalidate existing customer sessions after patching instead of only upgrading."
   79  updates:
   80    - at: "2026-12-13T14:33:23Z"
   81      run_id: 2026-12-13T1406Z-audit
   82      type: correction
   83      summary: >
   84        Sansec says a takeover gives access to the victim's account and private customer data; no cited
   85        source mentions payment data, which the analysis had named as what makes a takeover worth automating.
   86        The detection paragraph now says a successful takeover typically leaves no host artefact, where it had
   87        said there is no file to find. CISA added CVE-2026-71362 to its Known Exploited Vulnerabilities
   88        catalogue on 2026-09-24.
   89      fields: [body, cves, sourcing_note, sources]
   90  migrated_from: null
   91  ---
   92  
   93  Adobe's 2026-08-11 bulletin APSB26-92 fixes seven vulnerabilities in Adobe Commerce, Adobe Commerce B2B and Magento Open Source, five of them rated Critical ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)). The one that matters operationally is CVE-2026-71362, an incorrect-authorization flaw (CWE-863) which Adobe's own vulnerability table scores at CVSS 9.1 and records as requiring no authentication, no administrator privileges and no user interaction ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)). Sansec, which reviewed the patch, describes the effect concretely: the flaw lets an attacker switch a customer session to another customer account, giving access to that account and its private customer data, and Adobe's fix changes the way Magento handles customer identity in the account session ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)).
   94  
   95  The exploitation picture depends on who is speaking, and both readings belong in a triage decision. Adobe states in the bulletin that it is not aware of any exploits in the wild for any issue in the update ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)). Sansec states that its Shield web application firewall already blocks exploitation attempts against this flaw ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)), and BleepingComputer reports that attempts to exploit CVE-2026-71362 have been detected ([BleepingComputer, 2026-08-12](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-adobe-commerce-flaw-to-hijack-customer-accounts/)). Nobody reports a confirmed compromised store, so this sits between "patched, quiet" and "actively exploited" — which for a pre-authentication account takeover on an internet-facing storefront is close enough to the latter to act on.
   96  
   97  The deployment detail is what will actually cost teams time. APSB26-92 ships as isolated patch files rather than a new security release or new Composer packages, and merchants must be running the latest -p release for their supported release line before the corresponding isolated patch can be applied ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)). A store several -p releases behind therefore has a two-step upgrade in front of it, not a patch. The affected ranges differ by product and the difference matters for inventory: Adobe Commerce is listed from 2.4.9-2026-jul down to 2.4.4-2026-jul, Adobe Commerce B2B from 1.5.3-2026-jul down to 1.3.3-2026-jul, and Magento Open Source only from 2.4.9-2026-jul down to 2.4.6-2026-jul, each "and earlier", with the fixes in the corresponding -2026-aug builds of each line ([Adobe PSIRT, 2026-08-11](https://helpx.adobe.com/security/products/magento/apsb26-92.html)).
   98  
   99  For the public sector the exposure is narrower than a general Magento advisory suggests but is real: public-sector bodies that run ticketing, publication or fee-payment storefronts on Commerce or Magento hold the customer accounts this flaw hands over, and with them what Sansec calls the victim's private customer data ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)).
  100  
  101  Detection, in vendor-neutral terms: because the flaw operates on session identity rather than injecting code, the signal is in application and web-access logs rather than on the host. Look for requests where a session identifier is presented against a customer account other than the one it was issued to, for a single session identifier or source address touching multiple distinct customer account contexts in quick succession, and for account-area page views and order-history reads that arrive without the preceding authentication sequence that normally establishes them. A successful takeover typically leaves no host artefact and looks like an ordinary logged-in customer.
  102  
  103  **Defender takeaway:** the post-patch session invalidation matters as much as the patch.
  104  
  105  ## Correction — 2026-12-13T14:33:23Z
  106  
  107  Sansec says a takeover gives the attacker access to the victim's account and private customer data ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)); none of the cited sources mentions payment data, which the analysis had named as what makes a takeover worth automating. A successful takeover typically leaves no host artefact, where the analysis had said flatly that there is no file to find. CISA added CVE-2026-71362 to its Known Exploited Vulnerabilities catalogue on 2026-09-24 ([CISA KEV catalogue, 2026-09-24](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -15,0 +16 @@ discovered_at: "2026-08-16T05:15:00Z"
{+updated_at: null+}
@@ -33 +34 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -48,0 +50,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-09-24"+}
{+    role: corroborating+}
@@ -59,13 +64,4 @@ sourcing_note: >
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
@@ -73 +68,0 @@ confidence: high
[-update_of: null-]
@@ -83,0 +79,11 @@ actions:
{+updates:+}
{+  - at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Sansec says a takeover gives access to the victim's account and private customer data; no cited+}
{+      source mentions payment data, which the analysis had named as what makes a takeover worth automating.+}
{+      The detection paragraph now says a successful takeover typically leaves no host artefact, where it had+}
{+      said there is no file to find. CISA added CVE-2026-71362 to its Known Exploited Vulnerabilities+}
{+      catalogue on 2026-09-24.+}
{+    fields: [body, cves, sourcing_note, sources]+}
@@ -93 +99,7 @@ The deployment detail is what will actually cost teams time. APSB26-92 ships as
For [-this constituency-]{+the public sector+} the exposure is narrower than a general Magento advisory suggests … ticketing, publication or fee-payment storefronts on Commerce or Magento hold[-exactly-] the customer [-records-]{+accounts+} this flaw hands over, and {+with them what Sansec calls+} the [-payment-adjacent-]{+victim's private customer+} data {+([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)).+}

{+Detection,+} in [-those accounts-]{+vendor-neutral terms: because the flaw operates on session identity rather than injecting code, the signal+} is [-what makes-]{+in application and web-access logs rather than on the host. Look for requests where+} a session {+identifier is presented against a customer account other than the one it … (53 words, whole in the current state above) … arrive without the preceding authentication sequence that normally establishes them. A successful+} takeover [-worth automating.-]{+typically leaves no host artefact and looks like an ordinary logged-in customer.+}

{+**Defender takeaway:** the post-patch session invalidation matters as much as the patch.+}

{+## Correction — 2026-12-13T14:33:23Z+}
@@ -95 +107 @@ For this constituency the exposure is narrower than a general Magento advisory s
[-Detection, in vendor-neutral terms: because-]{+Sansec says a takeover gives+} the [-flaw operates on session identity rather than injecting code,-]{+attacker access to+} the [-signal is in application-]{+victim's account+} and [-web-access logs rather than on the host. Look for requests where a session identifier is presented against a-]{+private+} customer [-account other than-]{+data ([Sansec, 2026-08-11](https://sansec.io/research/adobe-commerce-account-takeover-apsb26-92)); none of the cited sources mentions payment data, which+} the [-one it was issued to, for-]{+analysis had named as what makes+} a [-single session identifier or source address touching multiple distinct customer account contexts in quick succession, and for account-area page views and order-history reads that arrive without-]{+takeover worth automating. A successful takeover typically leaves no host artefact, where+} the [-preceding authentication sequence-]{+analysis had said flatly+} that [-normally establishes them. There-]{+there+} is no file to [-find and no process-]{+find. CISA added CVE-2026-71362+} to [-spot — a successful attack looks like an ordinary logged-in customer, which is why the post-patch session invalidation matters as much as the patch.-]{+its Known Exploited Vulnerabilities catalogue on 2026-09-24 ([CISA KEV catalogue, 2026-09-24](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+}

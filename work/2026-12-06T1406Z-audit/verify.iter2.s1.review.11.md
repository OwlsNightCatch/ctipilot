# review entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Shibboleth SP OpenSAML-C: critical forged-session flaw in the default ECP endpoint, fixed in OpenSAML-C 3.3.2 (Service Provider 3.6.1 on Windows)"
    5  headline: "Shibboleth SP: unauthenticated forged-session flaw in the default ECP endpoint; update OpenSAML-C or disable ECP"
    6  summary: >
    7    The Shibboleth Consortium's advisory of 2026-11-30 rates a flaw in the OpenSAML C++ library critical: an unauthenticated attacker can forge SAML sessions with any content through the Service Provider's ECP endpoint, which is enabled by default, and so defeat the access control in front of every protected resource. The fix is OpenSAML-C 3.3.2 (Service Provider 3.6.1 on Windows, the libsaml13 package on RPM systems), or disabling the ECP binding; the advisory carries no CVE id and does not say whether the flaw is exploited.
    8  discovered_at: "2026-12-02T12:02:00Z"
    9  updated_at: null
   10  event_date: "2026-11-30"
   11  run_id: 2026-12-02T1135Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, auth-bypass, pre-auth, default-config, patch-available]
   15  regions: [global]
   16  sectors: [public-sector, education]
   17  entities: ["product:shibboleth-service-provider"]
   18  techniques: [T1190, T1606.002]
   19  affected_products: ["Shibboleth Service Provider"]
   20  cves:
   21    - id: CVE-2026-145755
   22      cvss: "9.1"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [patch-available]
   28      affected: "OpenSAML C++ before 3.3.2, as used by the Shibboleth Service Provider (before 3.6.1 on Windows)"
   29      fixed: "OpenSAML-C 3.3.2; Service Provider 3.6.1 on Windows"
   30  sources:
   31    - url: "https://shibboleth.net/community/advisories/secadv_20261130.txt"
   32      publisher: "Shibboleth Consortium (Service Provider Security Advisory)"
   33      date: "2026-11-30"
   34      role: primary
   35    - url: "https://shibboleth.atlassian.net/wiki/x/JgDHXgE"
   36      publisher: "Shibboleth Consortium (advisory FAQ and mitigations)"
   37      date: "2026-11-30"
   38      role: primary
   39    - url: "https://shibboleth.net/community/advisories/secadv_20261130a.txt"
   40      publisher: "Shibboleth Consortium (second advisory, ODBC storage plugin)"
   41      date: "2026-11-30"
   42      role: corroborating
   43    - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1648/"
   44      publisher: "CERT-FR (CERTFR-2026-AVI-1648)"
   45      date: "2026-12-01"
   46      role: corroborating
   47    - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859"
   48      publisher: "ENISA EUVD (EUVD-2026-145859)"
   49      date: "2026-12-06"
   50      role: corroborating
   51    - url: "https://help.switch.ch/aai/guides/sp/"
   52      publisher: "SWITCH (AAI Shibboleth Service Provider guide, undated page, read 2026-12-02)"
   53      date: "2026-12-02"
   54      role: corroborating
   55  closed_sources: []
   56  evidence:
        … 3 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 57-65
   66  verification: single-source
   67  sourcing_note: >-
   68    The Shibboleth Consortium discloses its own flaw and CERT-FR restates it, with no CVE id (ENISA's
   69    EUVD ties it to CVE-2026-145755 on 2026-12-06), no
   70    exploitation status and no affected range from the vendor (CERT-FR lists Service Provider versions
   71    before 3.6.1, the vendor ties the fix to OpenSAML-C 3.3.2). Swiss exposure rests on the undated
   72    SWITCH guide describing the Service Provider as protecting web services operated in the SWITCH
   73    AAI, and no source names a Swiss victim or deployment count.
   74  confidence: high
   75  references: []
   76  deep_dive: false
   77  deep_dive_category: null
   78  org_triage: null
   79  classification:
   80    reliability: A
   81    credibility: 2
   82  watchlist_hit: false
   83  actions:
   84    - "Update OpenSAML-C to 3.3.2 on every Shibboleth Service Provider (Windows: Service Provider 3.6.1; RPM systems: the libsaml13 package, updating shibboleth alone does not fix it), or until then disable the ECP/PAOS and SOAP bindings and confirm that the ECP path returns the unconfigured-location error."
   85  updates:
   86    - at: "2026-12-06T14:53:28Z"
   87      run_id: 2026-12-06T1406Z-audit
   88      type: correction
   89      summary: >
   90        The SWITCH guide that grounds the Swiss exposure carries no date of its own and says the Service
   91        Provider protects web services operated in the SWITCH AAI, and the ECP-request hunt is marked as an
   92        inference from the endpoint the vendor names, not a vendor-published pattern. ENISA's EUVD record of
   93        2026-12-06 ties the flaw to CVE-2026-145755, scored CVSS 4.0 9.1.
   94      fields: [body, sources, sourcing_note, cves]
   95  migrated_from: null
   96  ---
   97  
   98  The Shibboleth Consortium's Service Provider advisory of 2026-11-30 rates a message-processing flaw in the OpenSAML C++ library critical: an unauthenticated attacker can forge sessions containing any information, defeating the access control in front of every resource the software protects ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). OpenSAML message processing and the Service Provider's security features were combined so that the Service Provider accepts forged SAML assertions to establish a session, and under the right conditions the forged messages can appear to come from any trusted Identity Provider and carry any data the attacker wants ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). The vector is the SAML 2 Enhanced Client/Proxy (ECP) endpoint, which is enabled by default; a similar flaw in the SOAP endpoints is of much less value because they do not create sessions ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)).
   99  
  100  The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RPM-based systems the libsaml13 package carries it, and updating the shibboleth package alone does not fix the issue ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). CERT-FR lists Service Provider versions before 3.6.1 as affected ([CERT-FR, 2026-12-01](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1648/)). Neither notice names a CVE id; ENISA's EUVD record of 2026-12-06 ties the flaw to CVE-2026-145755 and scores it CVSS 4.0 9.1 ([ENISA EUVD, 2026-12-06](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859)). The vendor does not say whether the flaw is exploited; it says evidence of abuse can usually be seen in web access logs and that it is holding that detail back for a short time ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). A second advisory of the same day fixes SQL injection in the optional ODBC storage plugin in Service Provider 3.6.1 ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130a.txt)).
  101  
  102  **Exposure:** every Shibboleth Service Provider running OpenSAML-C older than 3.3.2 whose ECP/PAOS binding is still enabled, which is the default; the vendor says most deployments do not use ECP and that anyone unsure almost certainly does not ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). After an update, the startup line of the shibd log shows OpenSAML-C 3.3.2 ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). SWITCH documents the Service Provider as the component that protects web services operated in the SWITCH AAI, so its members' services are in scope; no source reports a Swiss victim ([SWITCH, 2026-12-02](https://help.switch.ch/aai/guides/sp/)).
  103  
  104  **Detection:** web access logs on the Service Provider host, where the vendor says exploitation evidence usually shows and has not yet published the pattern; until it does, requests to the ECP endpoint path from clients that are not known ECP clients are the place to look, an inference from the endpoint the vendor names rather than a published pattern ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).
  105  
  106  **Triage:** ECP requests are legitimate only where an organisation enabled ECP clients on purpose, which the vendor says most do not; on a deployment without such clients, any request to the ECP endpoint is unexpected ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).
  107  
  108  **Defender takeaway:** the vendor says the flaw MUST be patched or mitigated ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). Update OpenSAML-C to 3.3.2 now; where that waits, disable the ECP/PAOS and SOAP bindings in protocols.xml (or the explicit endpoint elements in older shibboleth2.xml files) and confirm that the ECP path returns the unconfigured-location error, and mitigate end-of-life Red Hat 6 and 7 hosts that have no updated package ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).
  109  
  110  ## Correction — 2026-12-06T14:53:28Z
  111  
  112  The SWITCH guide that grounds the Swiss exposure prints no date, so it is cited as read on 2026-12-02, and it describes the Service Provider as protecting web services operated in the SWITCH AAI ([SWITCH, 2026-12-02](https://help.switch.ch/aai/guides/sp/)). The hunt for ECP requests from unknown clients is an inference from the endpoint the vendor names: the vendor says only that evidence of abuse can usually be seen in web access logs and is holding the detail back for now ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). ENISA's EUVD record of 2026-12-06 ties the flaw to CVE-2026-145755, scored CVSS 4.0 9.1, for OpenSAML C++ before 3.3.2 ([ENISA EUVD, 2026-12-06](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -20 +20,10 @@ affected_products: ["Shibboleth Service Provider"]
cves:
  [-[]-]{+- id: CVE-2026-145755+}
{+    cvss: "9.1"+}
{+    epss: null+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "OpenSAML C++ before 3.3.2, as used by the Shibboleth Service Provider (before 3.6.1 on Windows)"+}
{+    fixed: "OpenSAML-C 3.3.2; Service Provider 3.6.1 on Windows"+}
@@ -37,0 +47,4 @@ sources:
  {+- url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859"+}
{+    publisher: "ENISA EUVD (EUVD-2026-145859)"+}
{+    date: "2026-12-06"+}
{+    role: corroborating+}
@@ -39,2 +52,2 @@ sources:
    publisher: "SWITCH (AAI Shibboleth Service Provider guide, [-dated by page metadata)"-]{+undated page, read 2026-12-02)"+}
    date: [-"2026-11-30"-]{+"2026-12-02"+}
@@ -54,2 +67,7 @@ verification: single-source
sourcing_note: [->-]{+>-+}
  The Shibboleth Consortium [-is the disclosing vendor for-]{+discloses+} its own [-product,-]{+flaw+} and CERT-FR restates [-its advisory, so there is one assessor. No-]{+it, with no+} CVE id [-exists in the advisory or in CERT-FR's notice,-]{+(ENISA's+}
{+  EUVD ties it to CVE-2026-145755 on 2026-12-06), no+}
{+  exploitation status+} and[-the advisory gives-] no [-affected-version range: CERT-FR-]{+affected range from the vendor (CERT-FR+} lists Service Provider versions
  before 3.6.1,[-while-] the vendor ties the fix to OpenSAML-C [-3.3.2. The vendor states no exploitation status and withholds the log pattern for now. The SWITCH page's date is its metadata date, and-]{+3.3.2).+} Swiss exposure rests on [-that page-]{+the undated+}
{+  SWITCH guide+} describing the Service Provider as[-the component-] protecting web services {+operated+} in the [-Swiss AAI federation;-]{+SWITCH+}
{+  AAI, and+} no source names a Swiss victim or deployment count.
@@ -67 +85,10 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-06T14:53:28Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The SWITCH guide that grounds the Swiss exposure carries no date of its own and says the Service+}
{+      Provider protects web services operated in the SWITCH AAI, and the ECP-request hunt is marked as an+}
{+      inference from the endpoint the vendor names, not a vendor-published pattern. ENISA's EUVD record of+}
{+      2026-12-06 ties the flaw to CVE-2026-145755, scored CVSS 4.0 9.1.+}
{+    fields: [body, sources, sourcing_note, cves]+}
@@ -73 +100 @@ The Shibboleth Consortium's Service Provider advisory of 2026-11-30 rates a mess
The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RPM-based systems the libsaml13 package carries it, and updating the shibboleth package alone does not fix the issue ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). CERT-FR lists Service Provider versions before 3.6.1 as affected ([CERT-FR, 2026-12-01](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1648/)). [-No-]{+Neither notice names a+} CVE [-id appears in either notice.-]{+id; ENISA's EUVD record of 2026-12-06 ties the flaw to CVE-2026-145755 and scores it CVSS 4.0 9.1 ([ENISA EUVD, 2026-12-06](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859)).+} The vendor does not say whether the flaw is exploited; it says evidence of abuse can usually be seen in web access logs and that it is holding that detail back for a short time ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). A second advisory of the same day fixes SQL injection in the optional ODBC storage plugin in Service Provider 3.6.1 ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130a.txt)).
@@ -75 +102 @@ The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RP
**Exposure:** every Shibboleth Service Provider running OpenSAML-C older than 3.3.2 whose ECP/PAOS binding is still enabled, which is the default; the vendor says most deployments do not use ECP and that anyone unsure almost certainly does not ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). After an update, the startup line of the shibd log shows OpenSAML-C 3.3.2 ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). SWITCH documents the Service Provider as the component that protects web services {+operated+} in the [-Swiss AAI federation,-]{+SWITCH AAI,+} so [-federation-]{+its+} members' services are in scope; no source reports a Swiss victim ([SWITCH, [-2026-11-30](https://help.switch.ch/aai/guides/sp/)).-]{+2026-12-02](https://help.switch.ch/aai/guides/sp/)).+}
@@ -77 +104 @@ The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RP
**Detection:** web access logs on the Service Provider host, where the vendor says exploitation evidence usually shows and has not yet published the pattern; until it does,[-look for-] requests to the ECP endpoint path from clients that are not known ECP clients {+are the place to look, an inference from the endpoint the vendor names rather than a published pattern+} ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).
@@ -81,0 +109,4 @@ The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RP

{+## Correction — 2026-12-06T14:53:28Z+}

{+The SWITCH guide that grounds the Swiss exposure prints no date, so it is cited as read on 2026-12-02, and it describes the Service Provider as protecting web services operated in the SWITCH AAI ([SWITCH, 2026-12-02](https://help.switch.ch/aai/guides/sp/)). The hunt for ECP requests from unknown clients is an inference from the endpoint the vendor names: the vendor says only that evidence of abuse can usually be seen in web access logs and is holding the detail back for now ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). ENISA's EUVD record of 2026-12-06 ties the flaw to CVE-2026-145755, scored CVSS 4.0 9.1, for OpenSAML C++ before 3.3.2 ([ENISA EUVD, 2026-12-06](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859)).+}

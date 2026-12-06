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
   20  cves: []
   21  sources:
   22    - url: "https://shibboleth.net/community/advisories/secadv_20261130.txt"
   23      publisher: "Shibboleth Consortium (Service Provider Security Advisory)"
   24      date: "2026-11-30"
   25      role: primary
   26    - url: "https://shibboleth.atlassian.net/wiki/x/JgDHXgE"
   27      publisher: "Shibboleth Consortium (advisory FAQ and mitigations)"
   28      date: "2026-11-30"
   29      role: primary
   30    - url: "https://shibboleth.net/community/advisories/secadv_20261130a.txt"
   31      publisher: "Shibboleth Consortium (second advisory, ODBC storage plugin)"
   32      date: "2026-11-30"
   33      role: corroborating
   34    - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1648/"
   35      publisher: "CERT-FR (CERTFR-2026-AVI-1648)"
   36      date: "2026-12-01"
   37      role: corroborating
   38    - url: "https://help.switch.ch/aai/guides/sp/"
   39      publisher: "SWITCH (AAI Shibboleth Service Provider guide, undated page, read 2026-12-02)"
   40      date: "2026-12-02"
   41      role: corroborating
   42  closed_sources: []
   43  evidence:
        … 3 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 44-52
   53  verification: single-source
   54  sourcing_note: >-
   55    The Shibboleth Consortium discloses its own flaw and CERT-FR restates it, with no CVE id, no
   56    exploitation status and no affected range from the vendor (CERT-FR lists Service Provider versions
   57    before 3.6.1, the vendor ties the fix to OpenSAML-C 3.3.2). Swiss exposure rests on the undated
   58    SWITCH guide describing the Service Provider as protecting web services operated in the SWITCH
   59    AAI, and no source names a Swiss victim or deployment count.
   60  confidence: high
   61  references: []
   62  deep_dive: false
   63  deep_dive_category: null
   64  org_triage: null
   65  classification:
   66    reliability: A
   67    credibility: 2
   68  watchlist_hit: false
   69  actions:
   70    - "Update OpenSAML-C to 3.3.2 on every Shibboleth Service Provider (Windows: Service Provider 3.6.1; RPM systems: the libsaml13 package, updating shibboleth alone does not fix it), or until then disable the ECP/PAOS and SOAP bindings and confirm that the ECP path returns the unconfigured-location error."
   71  updates:
   72    - at: "2026-12-06T14:53:28Z"
   73      run_id: 2026-12-06T1406Z-audit
   74      type: correction
   75      summary: >
   76        The SWITCH guide that grounds the Swiss exposure carries no date of its own and says the Service
   77        Provider protects web services operated in the SWITCH AAI, and the ECP-request hunt is marked as an
   78        inference from the endpoint the vendor names, not a vendor-published pattern.
   79      fields: [body, sources, sourcing_note]
   80  migrated_from: null
   81  ---
   82  
   83  The Shibboleth Consortium's Service Provider advisory of 2026-11-30 rates a message-processing flaw in the OpenSAML C++ library critical: an unauthenticated attacker can forge sessions containing any information, defeating the access control in front of every resource the software protects ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). OpenSAML message processing and the Service Provider's security features were combined so that the Service Provider accepts forged SAML assertions to establish a session, and under the right conditions the forged messages can appear to come from any trusted Identity Provider and carry any data the attacker wants ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). The vector is the SAML 2 Enhanced Client/Proxy (ECP) endpoint, which is enabled by default; a similar flaw in the SOAP endpoints is of much less value because they do not create sessions ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)).
   84  
   85  The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RPM-based systems the libsaml13 package carries it, and updating the shibboleth package alone does not fix the issue ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). CERT-FR lists Service Provider versions before 3.6.1 as affected ([CERT-FR, 2026-12-01](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1648/)). No CVE id appears in either notice. The vendor does not say whether the flaw is exploited; it says evidence of abuse can usually be seen in web access logs and that it is holding that detail back for a short time ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). A second advisory of the same day fixes SQL injection in the optional ODBC storage plugin in Service Provider 3.6.1 ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130a.txt)).
   86  
   87  **Exposure:** every Shibboleth Service Provider running OpenSAML-C older than 3.3.2 whose ECP/PAOS binding is still enabled, which is the default; the vendor says most deployments do not use ECP and that anyone unsure almost certainly does not ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). After an update, the startup line of the shibd log shows OpenSAML-C 3.3.2 ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). SWITCH documents the Service Provider as the component that protects web services operated in the SWITCH AAI, so its members' services are in scope; no source reports a Swiss victim ([SWITCH, 2026-12-02](https://help.switch.ch/aai/guides/sp/)).
   88  
   89  **Detection:** web access logs on the Service Provider host, where the vendor says exploitation evidence usually shows and has not yet published the pattern; until it does, requests to the ECP endpoint path from clients that are not known ECP clients are the place to look, an inference from the endpoint the vendor names rather than a published pattern ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).
   90  
   91  **Triage:** ECP requests are legitimate only where an organisation enabled ECP clients on purpose, which the vendor says most do not; on a deployment without such clients, any request to the ECP endpoint is unexpected ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).
   92  
   93  **Defender takeaway:** the vendor says the flaw MUST be patched or mitigated ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). Update OpenSAML-C to 3.3.2 now; where that waits, disable the ECP/PAOS and SOAP bindings in protocols.xml (or the explicit endpoint elements in older shibboleth2.xml files) and confirm that the ECP path returns the unconfigured-location error, and mitigate end-of-life Red Hat 6 and 7 hosts that have no updated package ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).
   94  
   95  ## Correction — 2026-12-06T14:53:28Z
   96  
   97  The SWITCH guide that grounds the Swiss exposure prints no date, so it is cited as read on 2026-12-02, and it describes the Service Provider as protecting web services operated in the SWITCH AAI ([SWITCH, 2026-12-02](https://help.switch.ch/aai/guides/sp/)). The hunt for ECP requests from unknown clients is an inference from the endpoint the vendor names: the vendor says only that evidence of abuse can usually be seen in web access logs and is holding the detail back for now ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -39,2 +39,2 @@ sources:
    publisher: "SWITCH (AAI Shibboleth Service Provider guide, [-dated by page metadata)"-]{+undated page, read 2026-12-02)"+}
    date: [-"2026-11-30"-]{+"2026-12-02"+}
@@ -54,2 +54,6 @@ verification: single-source
sourcing_note: [->-]{+>-+}
  The Shibboleth Consortium [-is the disclosing vendor for-]{+discloses+} its own [-product,-]{+flaw+} and CERT-FR restates [-its advisory, so there is one assessor. No-]{+it, with no+} CVE [-id exists in the advisory or in CERT-FR's notice,-]{+id, no+}
{+  exploitation status+} and[-the advisory gives-] no [-affected-version range: CERT-FR-]{+affected range from the vendor (CERT-FR+} lists Service Provider versions
  before 3.6.1,[-while-] the vendor ties the fix to OpenSAML-C [-3.3.2. The vendor states no exploitation status and withholds the log pattern for now. The SWITCH page's date is its metadata date, and-]{+3.3.2).+} Swiss exposure rests on [-that page-]{+the undated+}
{+  SWITCH guide+} describing the Service Provider as[-the component-] protecting web services {+operated+} in the [-Swiss AAI federation;-]{+SWITCH+}
{+  AAI, and+} no source names a Swiss victim or deployment count.
@@ -67 +71,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-06T14:53:28Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The SWITCH guide that grounds the Swiss exposure carries no date of its own and says the Service+}
{+      Provider protects web services operated in the SWITCH AAI, and the ECP-request hunt is marked as an+}
{+      inference from the endpoint the vendor names, not a vendor-published pattern.+}
{+    fields: [body, sources, sourcing_note]+}
@@ -75 +87 @@ The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RP
**Exposure:** every Shibboleth Service Provider running OpenSAML-C older than 3.3.2 whose ECP/PAOS binding is still enabled, which is the default; the vendor says most deployments do not use ECP and that anyone unsure almost certainly does not ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). After an update, the startup line of the shibd log shows OpenSAML-C 3.3.2 ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). SWITCH documents the Service Provider as the component that protects web services {+operated+} in the [-Swiss AAI federation,-]{+SWITCH AAI,+} so [-federation-]{+its+} members' services are in scope; no source reports a Swiss victim ([SWITCH, [-2026-11-30](https://help.switch.ch/aai/guides/sp/)).-]{+2026-12-02](https://help.switch.ch/aai/guides/sp/)).+}
@@ -77 +89 @@ The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RP
**Detection:** web access logs on the Service Provider host, where the vendor says exploitation evidence usually shows and has not yet published the pattern; until it does,[-look for-] requests to the ECP endpoint path from clients that are not known ECP clients {+are the place to look, an inference from the endpoint the vendor names rather than a published pattern+} ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).
@@ -81,0 +94,4 @@ The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RP

{+## Correction — 2026-12-06T14:53:28Z+}

{+The SWITCH guide that grounds the Swiss exposure prints no date, so it is cited as read on 2026-12-02, and it describes the Service Provider as protecting web services operated in the SWITCH AAI ([SWITCH, 2026-12-02](https://help.switch.ch/aai/guides/sp/)). The hunt for ECP requests from unknown clients is an inference from the endpoint the vendor names: the vendor says only that evidence of abuse can usually be seen in web access logs and is holding the detail back for now ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).+}

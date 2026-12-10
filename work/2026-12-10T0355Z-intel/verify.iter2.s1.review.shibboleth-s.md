# review entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md against 91098b5e37fa886adc72c0ab0830c5799de1c850 for 2026-12-10T0355Z-intel: current state and every change whole; collapsed: sources 6/6, evidence 3/4, updates 1/2, sections 0/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Shibboleth SP OpenSAML-C: critical forged-session flaw in the default ECP endpoint, fixed in OpenSAML-C 3.3.2 (Service Provider 3.6.1 on Windows)"
    5  headline: "Shibboleth SP: unauthenticated forged-session flaw in the default ECP endpoint; update OpenSAML-C or disable ECP"
    6  summary: >
    7    The Shibboleth Consortium's advisory of 2026-11-30 rates a flaw in the OpenSAML C++ library critical: an unauthenticated attacker can forge SAML sessions with any content through the Service Provider's ECP endpoint, which is enabled by default, and so defeat the access control in front of every protected resource. The fix is OpenSAML-C 3.3.2 (Service Provider 3.6.1 on Windows, the libsaml13 package on RPM systems), or disabling the ECP binding; the advisory (CVE-2026-145755 per its revision of 2026-12-08) does not say whether the flaw is exploited, and its revision publishes how to find attempts in web-server access logs.
    8  discovered_at: "2026-12-02T12:02:00Z"
    9  updated_at: "2026-12-10T04:53:29Z"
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
        … 6 sources record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 31-54
   55  closed_sources: []
   56  evidence:
        … 2 evidence record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 57-62
   63    - quote: "but all three would likely be present in a successful exploit."
   64      publisher: "Shibboleth Consortium (Service Provider Security Advisory)"
   65      source_url: "https://shibboleth.net/community/advisories/secadv_20261130.txt"
        … 1 evidence record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 66-68
   69  verification: single-source
   70  sourcing_note: >-
   71    The Shibboleth Consortium discloses its own flaw, with the CVE id added in its 2026-12-08 revision, and states no exploitation status; CERT-FR restates the advisory and ENISA's EUVD scores it. Swiss exposure rests on the undated SWITCH guide describing the Service Provider as protecting web services operated in the SWITCH AAI, and no source names a Swiss victim or deployment count.
   72  confidence: high
   73  references: []
   74  deep_dive: false
   75  deep_dive_category: null
   76  org_triage: null
   77  classification:
   78    reliability: A
   79    credibility: 2
   80  watchlist_hit: false
   81  actions:
   82    - "Update OpenSAML-C to 3.3.2 on every Shibboleth Service Provider (Windows: Service Provider 3.6.1; RPM systems: the libsaml13 package, updating shibboleth alone does not fix it), or until then disable the ECP/PAOS and SOAP bindings and confirm that the ECP path returns the unconfigured-location error."
   83    - "Search the web server's access logs (not the Service Provider's own) over the full retention period for requests to the ECP endpoint path whose query string carries SAMLResponse, Signature or SigAlg parameters."
   84  updates:
   85  … 2026-12-06T14:53:28Z correction: The SWITCH guide that grounds the Swiss exposure carries no date of its own and says the Service Provider protects web services operated in the SWITCH AAI, and the ECP-request hunt is marked as an inference from the endpoint the vendor names, not a vendor-published pattern. ENISA's EUVD record of 2026-12-06 ties the flaw to CVE-2026-145755, scored CVSS 4.0 9.1.
   94    - at: "2026-12-10T04:53:29Z"
   95      run_id: 2026-12-10T0355Z-intel
   96      type: update
   97      summary: >
   98        The Shibboleth Project revised its advisory on 2026-12-08 to add the forensic hunt pattern for the
   99        ECP and SOAP request-forgery flaw (web-server access logs, ECP endpoint requests whose query string
  100        carries SAMLResponse, Signature and SigAlg) and to note CVE-2026-145755 as assigned.
  101      fields: [actions, body, evidence, sourcing_note, summary]
  102  migrated_from: null
  103  ---
  104  
  105  The Shibboleth Consortium's Service Provider advisory of 2026-11-30 rates a message-processing flaw in the OpenSAML C++ library critical: an unauthenticated attacker can forge sessions containing any information, defeating the access control in front of every resource the software protects ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). OpenSAML message processing and the Service Provider's security features were combined so that the Service Provider accepts forged SAML assertions to establish a session, and under the right conditions the forged messages can appear to come from any trusted Identity Provider and carry any data the attacker wants ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). The vector is the SAML 2 Enhanced Client/Proxy (ECP) endpoint, which is enabled by default; a similar flaw in the SOAP endpoints is of much less value because they do not create sessions ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)).
  106  
  107  The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RPM-based systems the libsaml13 package carries it, and updating the shibboleth package alone does not fix the issue ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). CERT-FR lists Service Provider versions before 3.6.1 as affected ([CERT-FR, 2026-12-01](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1648/)). The advisory's revision of 2026-12-08 notes CVE-2026-145755 as assigned ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)), and ENISA's EUVD record of 2026-12-06 scores it CVSS 4.0 9.1 ([ENISA EUVD, 2026-12-06](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859)). The vendor does not say whether the flaw is exploited. A second advisory of the same day fixes SQL injection in the optional ODBC storage plugin in Service Provider 3.6.1 ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130a.txt)).
  108  
  109  **Exposure:** every Shibboleth Service Provider running OpenSAML-C older than 3.3.2 whose ECP/PAOS binding is still enabled, which is the default; the vendor says most deployments do not use ECP and that anyone unsure almost certainly does not ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). After an update, the startup line of the shibd log shows OpenSAML-C 3.3.2 ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). SWITCH documents the Service Provider as the component that protects web services operated in the SWITCH AAI, so its members' services are in scope; no source reports a Swiss victim ([SWITCH, 2026-12-02](https://help.switch.ch/aai/guides/sp/)).
  110  
  111  **Detection:** web-server access logs, not the Service Provider's own logs: the vendor says attempts hit the ECP endpoint path (usually `/Shibboleth.sso/SAML2/ECP`), that legitimate access to it normally carries no query string, and that attacks carry a query string with `SAMLResponse`, `Signature` and `SigAlg` parameters, any of which is suspect and all three likely present in a successful exploit ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). The flaw predates the fix, so search the full retention period.
  112  
  113  **Triage:** ECP requests are legitimate only where an organisation enabled ECP clients on purpose, which the vendor says most do not, and a legitimate one normally carries no query string; on a deployment without ECP clients, any request to the ECP endpoint is unexpected ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE); [Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)).
  114  
  115  **Defender takeaway:** the vendor says the flaw MUST be patched or mitigated ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). Update OpenSAML-C to 3.3.2 now; where that waits, disable the ECP/PAOS and SOAP bindings in protocols.xml (or the explicit endpoint elements in older shibboleth2.xml files) and confirm that the ECP path returns the unconfigured-location error, and mitigate end-of-life Red Hat 6 and 7 hosts that have no updated package ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).
  116  
  117  ## Correction — 2026-12-06T14:53:28Z
  118  
  119  The SWITCH guide that grounds the Swiss exposure prints no date, so it is cited as read on 2026-12-02, and it describes the Service Provider as protecting web services operated in the SWITCH AAI ([SWITCH, 2026-12-02](https://help.switch.ch/aai/guides/sp/)). ENISA's EUVD record of 2026-12-06 ties the flaw to CVE-2026-145755, scored CVSS 4.0 9.1, for OpenSAML C++ before 3.3.2 ([ENISA EUVD, 2026-12-06](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859)).
  120  
  121  ## Update — 2026-12-10T04:53:29Z
  122  
  123  The Shibboleth Project revised its advisory on 2026-12-08 (history lines "Addition of forensic detection detail" and "Note CVE assigned"). Scanning for past or active attacks is done on the access logs of the web server running the Service Provider, not the Service Provider's own logs. Attempts target the ECP endpoint path (usually `/Shibboleth.sso/SAML2/ECP`), legitimate access to which normally carries no query string, while attacks carry a query string with `SAMLResponse`, `Signature` and `SigAlg` parameters; any of them is suspect and all three would likely be present in a successful exploit ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). The revision also records CVE-2026-145755 as assigned to the flaw ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 91098b5e37fa886adc72c0ab0830c5799de1c850: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… on RPM systems), or disabling the ECP binding; the advisory [-carries no CVE id and-]{+(CVE-2026-145755 per its revision of 2026-12-08)+} does not say whether the flaw is [-exploited.-]{+exploited, and its revision publishes how to find attempts in web-server access logs.+}
@@ -9 +9 @@ discovered_at: "2026-12-02T12:02:00Z"
updated_at: [-null-]{+"2026-12-10T04:53:29Z"+}
@@ -62,0 +63,3 @@ evidence:
  {+- quote: "but all three would likely be present in a successful exploit."+}
{+    publisher: "Shibboleth Consortium (Service Provider Security Advisory)"+}
{+    source_url: "https://shibboleth.net/community/advisories/secadv_20261130.txt"+}
@@ -68,6 +71 @@ sourcing_note: >-
  The Shibboleth Consortium discloses its own [-flaw and CERT-FR restates it,-]{+flaw,+} with [-no-]{+the+} CVE id [-(ENISA's-]
[-  EUVD ties it to CVE-2026-145755 on 2026-12-06), no-]
[-  exploitation status-]{+added in its 2026-12-08 revision,+} and {+states+} no [-affected range from the vendor (CERT-FR lists Service Provider versions-]
[-  before 3.6.1, the vendor ties-]{+exploitation status; CERT-FR restates+} the [-fix to OpenSAML-C 3.3.2).-]{+advisory and ENISA's EUVD scores it.+} Swiss exposure rests on the undated SWITCH guide describing the …
@@ -84,0 +83 @@ actions:
  {+- "Search the web server's access logs (not the Service Provider's own) over the full retention period for requests to the ECP endpoint path whose query string carries SAMLResponse, Signature or SigAlg parameters."+}
@@ -94,0 +94,8 @@ updates:
  {+- at: "2026-12-10T04:53:29Z"+}
{+    run_id: 2026-12-10T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      The Shibboleth Project revised its advisory on 2026-12-08 to add the forensic hunt pattern for the+}
{+      ECP and SOAP request-forgery flaw (web-server access logs, ECP endpoint requests whose query string+}
{+      carries SAMLResponse, Signature and SigAlg) and to note CVE-2026-145755 as assigned.+}
{+    fields: [actions, body, evidence, sourcing_note, summary]+}
@@ -100 +107 @@ The Shibboleth Consortium's Service Provider advisory of 2026-11-30 rates a mess
… lists Service Provider versions before 3.6.1 as affected ([CERT-FR, 2026-12-01](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1648/)). [-Neither notice names a CVE id;-]{+The advisory's revision of 2026-12-08 notes CVE-2026-145755 as assigned ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)), and+} ENISA's EUVD record of 2026-12-06[-ties the flaw to CVE-2026-145755 and-] scores it CVSS 4.0 9.1 ([ENISA EUVD, 2026-12-06](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859)). The vendor does not say whether the flaw is [-exploited; it says evidence of abuse can usually be seen in web access logs and that it is holding that detail back for a short time ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).-]{+exploited.+} A second advisory of the same day fixes SQL injection …
@@ -104 +111 @@ The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RP
**Detection:** [-web-]{+web-server+} access [-logs on-]{+logs, not+} the Service [-Provider host, where-]{+Provider's own logs:+} the vendor says [-exploitation evidence usually shows and has not yet published the pattern; until it does, requests to-]{+attempts hit+} the ECP endpoint path [-from clients-]{+(usually `/Shibboleth.sso/SAML2/ECP`),+} that [-are not known ECP clients are the place-]{+legitimate access+} to [-look, an inference from the endpoint the vendor names rather than-]{+it normally carries no query string, and that attacks carry+} a [-published pattern-]{+query string with `SAMLResponse`, `Signature` and `SigAlg` parameters, any of which is suspect and all three likely present in a successful exploit+} ([Shibboleth [-FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).-]{+Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). The flaw predates the fix, so search the full retention period.+}
@@ -106 +113 @@ The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RP
… ECP clients on purpose, which the vendor says most do [-not;-]{+not, and a legitimate one normally carries no query string;+} on a deployment without [-such-]{+ECP+} clients, any request to the ECP endpoint is unexpected ([Shibboleth FAQ, [-2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).-]{+2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE); [Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)).+}
@@ -112 +119,5 @@ The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RP
… protecting web services operated in the SWITCH AAI ([SWITCH, 2026-12-02](https://help.switch.ch/aai/guides/sp/)).[-The hunt for ECP requests from unknown clients is an inference from the endpoint the vendor names: the vendor says only that evidence of abuse can usually be seen in web access logs and is holding the detail back for now ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).-] ENISA's EUVD record of 2026-12-06 ties the flaw to CVE-2026-145755, …

{+## Update — 2026-12-10T04:53:29Z+}

{+The Shibboleth Project revised its advisory on 2026-12-08 (history lines "Addition of … (106 words, whole in the current state above) … revision also records CVE-2026-145755 as assigned to the flaw ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)).+}

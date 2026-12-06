---
schema: 1
kind: vulnerability
title: "Shibboleth SP OpenSAML-C: critical forged-session flaw in the default ECP endpoint, fixed in OpenSAML-C 3.3.2 (Service Provider 3.6.1 on Windows)"
headline: "Shibboleth SP: unauthenticated forged-session flaw in the default ECP endpoint; update OpenSAML-C or disable ECP"
summary: >
  The Shibboleth Consortium's advisory of 2026-11-30 rates a flaw in the OpenSAML C++ library critical: an unauthenticated attacker can forge SAML sessions with any content through the Service Provider's ECP endpoint, which is enabled by default, and so defeat the access control in front of every protected resource. The fix is OpenSAML-C 3.3.2 (Service Provider 3.6.1 on Windows, the libsaml13 package on RPM systems), or disabling the ECP binding; the advisory carries no CVE id and does not say whether the flaw is exploited.
discovered_at: "2026-12-02T12:02:00Z"
updated_at: null
event_date: "2026-11-30"
run_id: 2026-12-02T1135Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, auth-bypass, pre-auth, default-config, patch-available]
regions: [global]
sectors: [public-sector, education]
entities: ["product:shibboleth-service-provider"]
techniques: [T1190, T1606.002]
affected_products: ["Shibboleth Service Provider"]
cves:
  - id: CVE-2026-145755
    cvss: "9.1"
    epss: null
    type: auth-bypass
    vector: zero-click
    auth: pre-auth
    status: [patch-available]
    affected: "OpenSAML C++ before 3.3.2, as used by the Shibboleth Service Provider (before 3.6.1 on Windows)"
    fixed: "OpenSAML-C 3.3.2; Service Provider 3.6.1 on Windows"
sources:
  - url: "https://shibboleth.net/community/advisories/secadv_20261130.txt"
    publisher: "Shibboleth Consortium (Service Provider Security Advisory)"
    date: "2026-11-30"
    role: primary
  - url: "https://shibboleth.atlassian.net/wiki/x/JgDHXgE"
    publisher: "Shibboleth Consortium (advisory FAQ and mitigations)"
    date: "2026-11-30"
    role: primary
  - url: "https://shibboleth.net/community/advisories/secadv_20261130a.txt"
    publisher: "Shibboleth Consortium (second advisory, ODBC storage plugin)"
    date: "2026-11-30"
    role: corroborating
  - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1648/"
    publisher: "CERT-FR (CERTFR-2026-AVI-1648)"
    date: "2026-12-01"
    role: corroborating
  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859"
    publisher: "ENISA EUVD (EUVD-2026-145859)"
    date: "2026-12-06"
    role: corroborating
  - url: "https://help.switch.ch/aai/guides/sp/"
    publisher: "SWITCH (AAI Shibboleth Service Provider guide, undated page, read 2026-12-02)"
    date: "2026-12-02"
    role: corroborating
closed_sources: []
evidence:
  - quote: "This is a *critical* vulnerability and MUST be patched or mitigated"
    publisher: "Shibboleth Consortium (Service Provider Security Advisory)"
    source_url: "https://shibboleth.net/community/advisories/secadv_20261130.txt"
  - quote: "The attack vector is specific to the SAML 2 Enhanced Client/Proxy"
    publisher: "Shibboleth Consortium (Service Provider Security Advisory)"
    source_url: "https://shibboleth.net/community/advisories/secadv_20261130.txt"
  - quote: "The ECP/PAOS endpoint is the important one to disable, and most do not use that feature."
    publisher: "Shibboleth Consortium (advisory FAQ and mitigations)"
    source_url: "https://shibboleth.atlassian.net/wiki/x/JgDHXgE"
verification: single-source
sourcing_note: >-
  The Shibboleth Consortium discloses its own flaw and CERT-FR restates it, with no CVE id (ENISA's
  EUVD ties it to CVE-2026-145755 on 2026-12-06), no
  exploitation status and no affected range from the vendor (CERT-FR lists Service Provider versions
  before 3.6.1, the vendor ties the fix to OpenSAML-C 3.3.2). Swiss exposure rests on the undated
  SWITCH guide describing the Service Provider as protecting web services operated in the SWITCH
  AAI, and no source names a Swiss victim or deployment count.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "Update OpenSAML-C to 3.3.2 on every Shibboleth Service Provider (Windows: Service Provider 3.6.1; RPM systems: the libsaml13 package, updating shibboleth alone does not fix it), or until then disable the ECP/PAOS and SOAP bindings and confirm that the ECP path returns the unconfigured-location error."
updates:
  - at: "2026-12-06T14:53:28Z"
    run_id: 2026-12-06T1406Z-audit
    type: correction
    summary: >
      The SWITCH guide that grounds the Swiss exposure carries no date of its own and says the Service
      Provider protects web services operated in the SWITCH AAI, and the ECP-request hunt is marked as an
      inference from the endpoint the vendor names, not a vendor-published pattern. ENISA's EUVD record of
      2026-12-06 ties the flaw to CVE-2026-145755, scored CVSS 4.0 9.1.
    fields: [body, sources, sourcing_note, cves]
migrated_from: null
---

The Shibboleth Consortium's Service Provider advisory of 2026-11-30 rates a message-processing flaw in the OpenSAML C++ library critical: an unauthenticated attacker can forge sessions containing any information, defeating the access control in front of every resource the software protects ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). OpenSAML message processing and the Service Provider's security features were combined so that the Service Provider accepts forged SAML assertions to establish a session, and under the right conditions the forged messages can appear to come from any trusted Identity Provider and carry any data the attacker wants ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). The vector is the SAML 2 Enhanced Client/Proxy (ECP) endpoint, which is enabled by default; a similar flaw in the SOAP endpoints is of much less value because they do not create sessions ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)).

The fix is OpenSAML-C 3.3.2, shipped in Service Provider 3.6.1 on Windows; on RPM-based systems the libsaml13 package carries it, and updating the shibboleth package alone does not fix the issue ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). CERT-FR lists Service Provider versions before 3.6.1 as affected ([CERT-FR, 2026-12-01](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1648/)). Neither notice names a CVE id; ENISA's EUVD record of 2026-12-06 ties the flaw to CVE-2026-145755 and scores it CVSS 4.0 9.1 ([ENISA EUVD, 2026-12-06](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859)). The vendor does not say whether the flaw is exploited; it says evidence of abuse can usually be seen in web access logs and that it is holding that detail back for a short time ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). A second advisory of the same day fixes SQL injection in the optional ODBC storage plugin in Service Provider 3.6.1 ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130a.txt)).

**Exposure:** every Shibboleth Service Provider running OpenSAML-C older than 3.3.2 whose ECP/PAOS binding is still enabled, which is the default; the vendor says most deployments do not use ECP and that anyone unsure almost certainly does not ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). After an update, the startup line of the shibd log shows OpenSAML-C 3.3.2 ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). SWITCH documents the Service Provider as the component that protects web services operated in the SWITCH AAI, so its members' services are in scope; no source reports a Swiss victim ([SWITCH, 2026-12-02](https://help.switch.ch/aai/guides/sp/)).

**Detection:** web access logs on the Service Provider host, where the vendor says exploitation evidence usually shows and has not yet published the pattern; until it does, requests to the ECP endpoint path from clients that are not known ECP clients are the place to look, an inference from the endpoint the vendor names rather than a published pattern ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).

**Triage:** ECP requests are legitimate only where an organisation enabled ECP clients on purpose, which the vendor says most do not; on a deployment without such clients, any request to the ECP endpoint is unexpected ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).

**Defender takeaway:** the vendor says the flaw MUST be patched or mitigated ([Shibboleth Consortium, 2026-11-30](https://shibboleth.net/community/advisories/secadv_20261130.txt)). Update OpenSAML-C to 3.3.2 now; where that waits, disable the ECP/PAOS and SOAP bindings in protocols.xml (or the explicit endpoint elements in older shibboleth2.xml files) and confirm that the ECP path returns the unconfigured-location error, and mitigate end-of-life Red Hat 6 and 7 hosts that have no updated package ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)).

## Correction — 2026-12-06T14:53:28Z

The SWITCH guide that grounds the Swiss exposure prints no date, so it is cited as read on 2026-12-02, and it describes the Service Provider as protecting web services operated in the SWITCH AAI ([SWITCH, 2026-12-02](https://help.switch.ch/aai/guides/sp/)). The hunt for ECP requests from unknown clients is an inference from the endpoint the vendor names: the vendor says only that evidence of abuse can usually be seen in web access logs and is holding the detail back for now ([Shibboleth FAQ, 2026-11-30](https://shibboleth.atlassian.net/wiki/x/JgDHXgE)). ENISA's EUVD record of 2026-12-06 ties the flaw to CVE-2026-145755, scored CVSS 4.0 9.1, for OpenSAML C++ before 3.3.2 ([ENISA EUVD, 2026-12-06](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859)).

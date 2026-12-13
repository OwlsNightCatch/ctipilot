# review entries/2026-11-19/idunno-anticsrf-cve-2026-131914-exploited-no-patch-w3wp-rce.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 2/2, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-131914, Idunno.AntiCsrf 0.9.1 and earlier, a defunct anti-CSRF module for ASP.NET WebForms: one unauthenticated POST with a crafted CSRF form field is deserialized without validation and runs code in the IIS worker process; Mandiant observed exploitation in the wild and no patch exists, so the module has to be removed (CVSS 4.0 9.3)"
    5  headline: "Idunno.AntiCsrf (ASP.NET WebForms) unauthenticated deserialization RCE exploited, no patch: remove the module"
    6  summary: >
    7    Mandiant published CVE-2026-131914 on 2026-11-18 for Idunno.AntiCsrf, an open-source anti-CSRF HTTP module for ASP.NET WebForms last released in December 2008: any anonymously reachable page that does not opt out passes a crafted CSRF form field to an unvalidated deserializer, so one POST runs code in the IIS worker process (CVSS 4.0 9.3). Mandiant states that exploitation in the wild has been observed, names no actor, and says the project has no active maintainer or official patch, so the fix is to remove the module, and Mandiant adds that environments with evidence of exploitation should rotate the secrets held in the web configuration and inspect the web root.
    8  discovered_at: "2026-11-19T05:16:00Z"
    9  updated_at: null
   10  event_date: "2026-11-18"
   11  run_id: 2026-11-19T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, actively-exploited, no-patch]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:idunno-anticsrf"]
   18  techniques: [T1190]
   19  affected_products: ["Idunno.AntiCsrf"]
   20  cves:
   21    - id: CVE-2026-131914
   22      cvss: "9.3 (CVSS 4.0)"
   23      epss: null
   24      type: deserialization
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, no-patch, cisa-kev]
   28      affected: "Idunno.AntiCsrf.dll 0.9.1.0 (0.9.1 Beta) and earlier, including internally recompiled copies"
   29      fixed: "none; the project is defunct and Mandiant says to remove the module"
   30  sources:
        … 2 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 31-38
   39  closed_sources: []
   40  evidence:
        … 2 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 41-46
   47  verification: single-source
   48  sourcing_note: >
   49    Mandiant is the CNA, the discoverer and the only source of the exploitation statement, which names no actor, victim count or technique detail and rests on an incident-response case; the ENISA record carries the score and description but not that statement, and dates the record 2026-11-19 where Mandiant's advisory timeline dates its publication 2026-11-18. The project's archived CodePlex page could not be read (it asks for a login), so "no patch" rests on Mandiant's statement that the project has no maintainer or official patch.
   50  confidence: medium
   51  references: []
   52  deep_dive: false
   53  deep_dive_category: null
   54  org_triage: null
   55  classification:
   56    reliability: B
   57    credibility: 2
   58  watchlist_hit: false
   59  actions:
   60    - "Search every ASP.NET WebForms application's Web.config and bin directory for Idunno.AntiCsrf by name, not by file hash because recompiled copies keep the flaw, and remove the module and its DLL, replacing it with a supported anti-forgery mechanism; on any server with evidence of exploitation, such as IIS requests to .aspx pages that returned 302 or 500 with unusually large request sizes, rotate the machineKey, encryption keys and database credentials in Web.config and applicationHost.config, because Mandiant observed exploitation and no patch exists."
   61  updates:
   62    - at: "2026-12-13T14:33:24Z"
   63      run_id: 2026-12-13T1406Z-audit
   64      type: update
   65      internal: true
   66      summary: >
   67        CISA lists CVE-2026-131914 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   68        records.
   69      fields: [cves]
   70  migrated_from: null
   71  ---
   72  
   73  Mandiant published advisory MNDT-2026-0048 and CVE-2026-131914 on 2026-11-18 for Idunno.AntiCsrf, a defunct open-source anti-CSRF HTTP module for ASP.NET WebForms, last released as 0.9.1 Beta in December 2008 on the since-retired CodePlex platform and with no active maintainer or official patch ([Mandiant, 2026-11-18](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md)). In the module's PreRequestHandlerExecute step, once the CSRF cookie and the CSRF form field are both non-empty, it deserializes the form field with a parameterless ObjectStateFormatter, which performs no MAC, signature, encryption or machineKey validation and enforces no SerializationBinder restrictions, so a crafted serialized .NET object in that field runs code in the IIS worker process, w3wp.exe; one POST with no prior authentication or valid CSRF token suffices ([Mandiant, 2026-11-18](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md)).
   74  
   75  The module runs before the page lifecycle, so any anonymously reachable .aspx page, or any page that relies on application-level session checks inside Page_Load, is reachable unless it opts out through ISuppressCsrfCheck or the SuppressCsrfCheck attribute; pipeline-level authentication rules run earlier and keep anonymous requests away from pages they protect ([Mandiant, 2026-11-18](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md)). After the sink the module raises its own error, so the response is HTTP 302 when customErrors is active and HTTP 500 when its mode is Off, and recompiled or customised copies keep the sink under different file hashes ([Mandiant, 2026-11-18](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md)). Mandiant states that active exploitation in the wild has been observed, names no actor, and says Google's FLARE team completed the root-cause analysis during an incident-response investigation on 2026-11-04 ([Mandiant, 2026-11-18](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md)); the ENISA record scores the flaw CVSS 4.0 9.3 ([ENISA EUVD, 2026-11-19](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-129432)).
   76  
   77  **Exposure:** an ASP.NET WebForms application whose Web.config registers Idunno.AntiCsrf.AntiCsrfModule under httpModules or modules, or whose bin directory holds Idunno.AntiCsrf.dll; Mandiant says to search by name, not by hash ([Mandiant, 2026-11-18](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md)).
   78  
   79  **Detection:** IIS logs for anomalous POST requests to .aspx endpoints that return 302 or 500 with elevated request size (cs-bytes, where logged), carrying the module's default cookie __CSRFCOOKIE and form field __CSRFTOKEN, and process-creation telemetry for children of w3wp.exe, which follows from code execution in the worker; if the csrfSettings section is omitted from Web.config, a setter bug overwrites the fallback form field name with RaiseException, so the default field name is not a reliable hunting key on every deployment ([Mandiant, 2026-11-18](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md)).
   80  
   81  **Triage:** the module's own tokens are a GUID cookie and a short serialized GUID in the form field, so a cookie that is not a GUID, or a large Base64 value in the CSRF form field, is not legitimate token traffic ([Mandiant, 2026-11-18](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md)).
   82  
   83  **Defender takeaway:** remove the module and its DLL and replace it with a supported anti-forgery mechanism, since no patch exists; on environments with evidence of exploitation, Mandiant says to rotate all secrets stored in Web.config and applicationHost.config, machineKey and encryption keys and database credentials included, and to inspect the web roots for unauthorized files ([Mandiant, 2026-11-18](https://github.com/mandiant/Vulnerability-Disclosures/blob/master/2026/MNDT-2026-0048.md)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -27 +27 @@ cves:
    status: [exploited, [-no-patch]-]{+no-patch, cisa-kev]+}
@@ -61 +61,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-13T14:33:24Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-131914 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves]+}

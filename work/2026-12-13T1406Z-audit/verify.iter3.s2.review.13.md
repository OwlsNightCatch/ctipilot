# review entries/2026-11-22/monai-label-path-traversal-zero-day-found-by-cairn-ai-agents.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 3/4, evidence 4/5, updates 1/2, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-133968, MONAI Label through 0.8.5: an unauthenticated path traversal in the datastore upload endpoints gives arbitrary file write and code execution, exploited since September 2026 (Amazon says Cairn AI agents found it as a zero-day against East Asian university servers); fixed in 0.8.6, authentication is off by default"
    5  headline: "MONAI Label CVE-2026-133968 exploited since September: upgrade to 0.8.6; authentication is off by default"
    6  summary: >
    7    The MONAI Label 0.8.6 security release of 2026-11-22 fixes CVE-2026-133968, a path traversal in the PUT /datastore/image and PUT /datastore/label endpoints of the medical-imaging annotation server that writes files anywhere the server process can write, reachable without credentials in the default configuration; the CVE record says it was exploited from September 2026. Amazon Threat Intelligence reports that a Chinese-nexus operator's Cairn AI agents found it as a zero-day, went from API mapping to arbitrary file write in about 11 minutes and later to a root shell on a university server.
    8  discovered_at: "2026-11-22T04:42:00Z"
    9  updated_at: null
   10  event_date: "2026-11-20"
   11  run_id: 2026-11-22T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, zero-day, actively-exploited, pre-auth, rce, path-traversal, ai-abuse, patch-available]
   15  regions: [global]
   16  sectors: [education]
   17  entities: ["product:monai-label", "tool:cairn-exploitation-engine"]
   18  techniques: [T1595.002, T1190, T1059.006, T1546.018, T1110.003, T1090]
   19  affected_products: ["MONAI Label"]
   20  cves:
   21    - id: CVE-2026-133968
   22      cvss: null
   23      epss: null
   24      type: path-traversal
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available, cisa-kev]
   28      affected: "MONAI Label through 0.8.5; authentication is off by default, and with authentication on the ANNOTATOR role is enough"
   29      fixed: "0.8.6"
   30  sources:
        … 3 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 31-42
   43    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   44      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   45      date: "2026-11-23"
   46      role: corroborating
   47  closed_sources: []
   48  evidence:
        … 4 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 49-60
   61    - quote: "Project MONAI MONAI Label Path Traversal Vulnerability"
   62      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   63      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   64  verification: multi-source
   65  sourcing_note: >
   66    Amazon does not name the product but links the project's advisory, whose promise of a fix in the next release the 0.8.6 release notes of 2026-11-22 supersede, and its campaign dates support the exploitation since September 2026. That the agents, not the operator, chose each step is Amazon's reading of the operator's exposed logs and has no second source.
   67  confidence: high
   68  references: []
   69  deep_dive: false
   70  deep_dive_category: null
   71  org_triage: null
   72  classification:
   73    reliability: B
   74    credibility: 2
   75  watchlist_hit: false
   76  actions:
   77    - "Upgrade every MONAI Label server to 0.8.6 (pip install -U monailabel==0.8.6, or the projectmonai/monailabel:0.8.6 image), because CVE-2026-133968 is exploited and every version through 0.8.5 is affected."
   78    - "On every MONAI Label 0.8.5 or older server that was reachable from an untrusted network, review it for unexpected file changes before it returns to service, starting with sitecustomize.py, authorized_keys and cron entries that the service account wrote and nobody deployed, because the upgrade does not evict an attacker who is already in."
   79  updates:
   80  … 2026-11-22T14:43:20Z improvement internal: The Detection line's image-parameter and dot-prefix detail comes from the project's security advisory, not the 0.8.6 release notes; the clause now cites the advisory beside the release notes.
   88    - at: "2026-12-13T14:33:23Z"
   89      run_id: 2026-12-13T1406Z-audit
   90      type: update
   91      internal: true
   92      summary: >
   93        CISA lists CVE-2026-133968 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   94        records. The CVSS score was removed from the CVE record and the title because no cited page prints
   95        it.
   96      fields: [cves, title, sourcing_note, sources, evidence]
   97  migrated_from: null
   98  ---
   99  
  100  MONAI Label 0.8.6, released on 2026-11-22 as a security release, fixes CVE-2026-133968, rated critical: `PUT /datastore/image` and `PUT /datastore/label` built the destination path from the image ID and label tag without confining it to the datastore, so a caller could write files anywhere the server process can write, in all versions up to and including 0.8.5 ([Project MONAI, 2026-11-22](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6)). The project's advisory adds that arbitrary file write can lead to remote code execution, for example through application code, `authorized_keys` or cron, that authentication is off by default and that with authentication on the ANNOTATOR role is enough ([Project MONAI, 2026-11-18](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94)). The same release fixes a second path traversal in session upload: `PUT /session/?uncompress=true` extracted uploaded tar archives without checking member names, and session IDs were used as paths without validation, in all versions up to and including 0.8.5 ([Project MONAI, 2026-11-22](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6)).
  101  
  102  Amazon Threat Intelligence found on 2026-09-10 a publicly reachable, unauthenticated instance of Cairn, an open-source autonomous AI penetration-testing framework, whose exposed history showed a roughly 48-hour campaign from 2026-09-08 against IP addresses of universities in East Asia outside mainland China ([Amazon Threat Intelligence, 2026-11-20](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)). Against a medical-imaging AI application the agents mapped the API, found an upload endpoint with a filename parameter, tested it for path traversal and reached arbitrary file write in about 11 minutes; in a later session they wrote a Python reverse shell to `sitecustomize.py` and triggered a training endpoint, which started a new Python process that imported it and gave a root shell ([Amazon Threat Intelligence, 2026-11-20](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)). The operator later gave the agents a proxy into a second university network that ran the same software, which Amazon infers it had reached through the same flaw, and Amazon assesses with moderate confidence that the actor is Chinese-nexus; the same agents ran 16 hours against a hardened Redis instance and tried more than 30,000 credential combinations against a GPU server without success ([Amazon Threat Intelligence, 2026-11-20](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)).
  103  
  104  **Exposure:** any MONAI Label server through 0.8.5 that untrusted clients can reach; authentication is off by default (`MONAI_LABEL_AUTH_ENABLE=False`), so any client that can connect can write files, and with authentication on the ANNOTATOR role is enough ([Project MONAI, 2026-11-22](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6); [Project MONAI, 2026-11-18](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94)).
  105  
  106  **Detection:** web or reverse-proxy access logs for PUT requests to the two datastore endpoints whose `image` parameter carries parent-directory sequences or a leading dot, which the fix neutralises or rejects, and for tar uploads to `PUT /session/` with `uncompress=true` ([Project MONAI, 2026-11-22](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6); [Project MONAI, 2026-11-18](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94)); unexpected creation or change of `sitecustomize.py`, `authorized_keys` or cron entries by the service account; and a Python interpreter started by the service after a training-endpoint call that then opens an outbound connection ([Project MONAI, 2026-11-18](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94); [Amazon Threat Intelligence, 2026-11-20](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)).
  107  
  108  **Defender takeaway:** upgrade to 0.8.6, which the project calls a security release for every deployment, and whatever the version keep the server off untrusted networks, turn authentication on with roles only for trusted users and run it as an unprivileged account that can write only to the datastore; on a 0.8.5 or older server that was reachable from an untrusted network, the project asks for a review for unexpected file changes before it returns to service ([Project MONAI, 2026-11-22](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6)). Amazon's own advice is to favour high-confidence detections that trigger automated response, because the agents ran for hours without a break ([Amazon Threat Intelligence, 2026-11-20](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4 +4 @@ kind: vulnerability
… Asian university servers); fixed in 0.8.6, authentication is off by [-default (CVSS 3.1 9.8)"-]{+default"+}
@@ -22 +22 @@ cves:
    cvss: [-"9.8"-]{+null+}
@@ -27 +27 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -42,0 +43,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-11-23"+}
{+    role: corroborating+}
@@ -56,0 +61,3 @@ evidence:
  {+- quote: "Project MONAI MONAI Label Path Traversal Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -59 +66 @@ sourcing_note: >
[-The CVSS 3.1 score of 9.8 is the CVE record's; Amazon's campaign dates support the exploitation since September 2026.-]  Amazon does not name the product [-and-]{+but+} links the project's [-advisory as the one released for the flaw it found; the advisory page still says the-]{+advisory, whose promise of a+} fix[-will be-] in the next [-release, which-]{+release+} the 0.8.6 release notes of 2026-11-22 [-supersede.-]{+supersede, and its campaign dates support the exploitation since September 2026.+} That the agents, not the operator, chose each step is …
@@ -80,0 +88,9 @@ updates:
  {+- at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-133968 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records. The CVSS score was removed from the CVE record and the title because no cited page prints+}
{+      it.+}
{+    fields: [cves, title, sourcing_note, sources, evidence]+}

# review entries/2026-11-22/monai-label-path-traversal-zero-day-found-by-cairn-ai-agents.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 4/8, evidence 5/5, updates 2/3, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-133968, MONAI Label through 0.8.5: an unauthenticated path traversal in the datastore upload endpoints gives arbitrary file write and code execution, exploited since September 2026 (Amazon says Cairn AI agents found it as a zero-day against East Asian university servers); fixed in 0.8.6, authentication is off by default"
    5  headline: "MONAI Label CVE-2026-133968 exploited since September: upgrade to 0.8.10; authentication is off by default"
    6  summary: >
    7    The MONAI Label 0.8.6 security release of 2026-11-22 fixes CVE-2026-133968, a path traversal in the PUT /datastore/image and PUT /datastore/label endpoints of the medical-imaging annotation server that writes files anywhere the server process can write, reachable without credentials in the default configuration; Amazon's campaign dates put its exploitation from September 2026. Amazon Threat Intelligence reports that a Chinese-nexus operator's Cairn AI agents found it as a zero-day, went from API mapping to arbitrary file write in about 11 minutes and later to a root shell on a university server.
    8  discovered_at: "2026-11-22T04:42:00Z"
    9  updated_at: "2026-12-20T15:44:06Z"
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
        … 4 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 31-46
   47    - url: "https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.7"
   48      publisher: "Project MONAI (MONAI Label 0.8.7 release notes)"
   49      date: null
   50      role: primary
   51    - url: "https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.8"
   52      publisher: "Project MONAI (MONAI Label 0.8.8 release notes)"
   53      date: null
   54      role: primary
   55    - url: "https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.9"
   56      publisher: "Project MONAI (MONAI Label 0.8.9 release notes)"
   57      date: null
   58      role: primary
   59    - url: "https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.10"
   60      publisher: "Project MONAI (MONAI Label 0.8.10 release notes)"
   61      date: null
   62      role: primary
   63  closed_sources: []
   64  evidence:
        … 5 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 65-79
   80  verification: multi-source
   81  sourcing_note: >
   82    Amazon does not name the product but links the project's advisory, whose promise of a fix in the next release the 0.8.6 release notes of 2026-11-22 supersede, and its campaign dates support the exploitation since September 2026. That the agents, not the operator, chose each step is Amazon's reading of the operator's exposed logs and has no second source.
   83  confidence: high
   84  references: []
   85  deep_dive: false
   86  deep_dive_category: null
   87  org_triage: null
   88  classification:
   89    reliability: B
   90    credibility: 2
   91  watchlist_hit: false
   92  actions:
   93    - "Upgrade every MONAI Label server to 0.8.10 (pip install --upgrade monailabel==0.8.10, or the projectmonai/monailabel:0.8.10 image), because CVE-2026-133968 is exploited, every version through 0.8.5 is affected and 0.8.7 to 0.8.9 fix further critical flaws."
   94    - "On every MONAI Label 0.8.5 or older server that was reachable from an untrusted network, review it for unexpected file changes before it returns to service, starting with sitecustomize.py, authorized_keys and cron entries that the service account wrote and nobody deployed, because the upgrade does not evict an attacker who is already in."
   95  updates:
   96  … 2026-11-22T14:43:20Z improvement internal: The Detection line's image-parameter and dot-prefix detail comes from the project's security advisory, not the 0.8.6 release notes; the clause now cites the advisory beside the release notes.
  104  … 2026-12-13T14:33:23Z update internal: CISA lists CVE-2026-133968 in its Known Exploited Vulnerabilities catalog, which the CVE status now records. The CVSS score was removed from the CVE record and the title because no cited page prints it.
  113    - at: "2026-12-20T15:44:06Z"
  114      run_id: 2026-12-20T1406Z-audit
  115      type: update
  116      summary: >
  117        MONAI Label released 0.8.7 to 0.8.10 after 0.8.6, fixing further critical flaws, and asks servers to
  118        run 0.8.10, so the upgrade target moves to 0.8.10.
  119      fields: [actions, body, headline, sources, summary]
  120  migrated_from: null
  121  ---
  122  
  123  MONAI Label 0.8.6, released on 2026-11-22 as a security release, fixes CVE-2026-133968, rated critical: `PUT /datastore/image` and `PUT /datastore/label` built the destination path from the image ID and label tag without confining it to the datastore, so a caller could write files anywhere the server process can write, in all versions up to and including 0.8.5 ([Project MONAI, 2026-11-22](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6)). The project's advisory adds that arbitrary file write can lead to remote code execution, for example through application code, `authorized_keys` or cron, that authentication is off by default and that with authentication on the ANNOTATOR role is enough ([Project MONAI, 2026-11-18](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94)). The same release fixes a second path traversal in session upload: `PUT /session/?uncompress=true` extracted uploaded tar archives without checking member names, and session IDs were used as paths without validation, in all versions up to and including 0.8.5 ([Project MONAI, 2026-11-22](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6)).
  124  
  125  Amazon Threat Intelligence found on 2026-09-10 a publicly reachable, unauthenticated instance of Cairn, an open-source autonomous AI penetration-testing framework, whose exposed history showed a roughly 48-hour campaign from 2026-09-08 against IP addresses of universities in East Asia outside mainland China ([Amazon Threat Intelligence, 2026-11-20](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)). Against a medical-imaging AI application the agents mapped the API, found an upload endpoint with a filename parameter, tested it for path traversal and reached arbitrary file write in about 11 minutes; in a later session they wrote a Python reverse shell to `sitecustomize.py` and triggered a training endpoint, which started a new Python process that imported it and gave a root shell ([Amazon Threat Intelligence, 2026-11-20](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)). The operator later gave the agents a proxy into a second university network that ran the same software, which Amazon infers it had reached through the same flaw, and Amazon assesses with moderate confidence that the actor is Chinese-nexus; the same agents ran 16 hours against a hardened Redis instance and tried more than 30,000 credential combinations against a GPU server without success ([Amazon Threat Intelligence, 2026-11-20](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)).
  126  
  127  **Exposure:** any MONAI Label server through 0.8.5 that untrusted clients can reach; authentication is off by default (`MONAI_LABEL_AUTH_ENABLE=False`), so any client that can connect can write files, and with authentication on the ANNOTATOR role is enough ([Project MONAI, 2026-11-22](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6); [Project MONAI, 2026-11-18](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94)).
  128  
  129  **Detection:** web or reverse-proxy access logs for PUT requests to the two datastore endpoints whose `image` parameter carries parent-directory sequences or a leading dot, which the fix neutralises or rejects, and for tar uploads to `PUT /session/` with `uncompress=true` ([Project MONAI, 2026-11-22](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6); [Project MONAI, 2026-11-18](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94)); unexpected creation or change of `sitecustomize.py`, `authorized_keys` or cron entries by the service account; and a Python interpreter started by the service after a training-endpoint call that then opens an outbound connection ([Project MONAI, 2026-11-18](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94); [Amazon Threat Intelligence, 2026-11-20](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)).
  130  
  131  **Defender takeaway:** upgrade to 0.8.10, as the project now asks ([Project MONAI](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.10)), and whatever the version keep the server off untrusted networks, turn authentication on with roles only for trusted users and run it as an unprivileged account that can write only to the datastore; on a 0.8.5 or older server that was reachable from an untrusted network, the project asks for a review for unexpected file changes before it returns to service ([Project MONAI, 2026-11-22](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6)). Amazon's own advice is to favour high-confidence detections that trigger automated response, because the agents ran for hours without a break ([Amazon Threat Intelligence, 2026-11-20](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)).
  132  
  133  ## Update — 2026-12-20T15:44:06Z
  134  
  135  MONAI Label 0.8.6 is no longer the release to run. 0.8.7 is a security release every server deployment should take, fixing a critical remote code execution through a client-supplied `bundle_path` in task requests ([Project MONAI](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.7)), and 0.8.8, also a security release, fixes critical remote code execution through request values in bundle inference and training ([Project MONAI](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.8)). 0.8.9 fixes the default network exposure of unauthenticated servers, rated critical: with authentication disabled, the server now listens on 127.0.0.1 by default ([Project MONAI](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.9)). 0.8.10 asks operators to upgrade their servers to it, especially those that accept model uploads or training requests, and disables HTTP model uploads by default ([Project MONAI](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.10)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-133968, MONAI Label through 0.8.5: an unauthenticated path trav
headline: "MONAI Label CVE-2026-133968 exploited since September: upgrade to [-0.8.6;-]{+0.8.10;+} authentication is off by default"
@@ -7 +7 @@ summary: >
… process can write, reachable without credentials in the default configuration; [-the CVE record says it was exploited-]{+Amazon's campaign dates put its exploitation+} from September 2026. Amazon Threat Intelligence reports that a Chinese-nexus …
@@ -9 +9 @@ discovered_at: "2026-11-22T04:42:00Z"
updated_at: [-null-]{+"2026-12-20T15:44:06Z"+}
@@ -46,0 +47,16 @@ sources:
  {+- url: "https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.7"+}
{+    publisher: "Project MONAI (MONAI Label 0.8.7 release notes)"+}
{+    date: null+}
{+    role: primary+}
{+  - url: "https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.8"+}
{+    publisher: "Project MONAI (MONAI Label 0.8.8 release notes)"+}
{+    date: null+}
{+    role: primary+}
{+  - url: "https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.9"+}
{+    publisher: "Project MONAI (MONAI Label 0.8.9 release notes)"+}
{+    date: null+}
{+    role: primary+}
{+  - url: "https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.10"+}
{+    publisher: "Project MONAI (MONAI Label 0.8.10 release notes)"+}
{+    date: null+}
{+    role: primary+}
@@ -77 +93 @@ actions:
  - "Upgrade every MONAI Label server to [-0.8.6-]{+0.8.10+} (pip install [--U monailabel==0.8.6,-]{+--upgrade monailabel==0.8.10,+} or the [-projectmonai/monailabel:0.8.6-]{+projectmonai/monailabel:0.8.10+} image), because CVE-2026-133968 is [-exploited and-]{+exploited,+} every version through 0.8.5 is [-affected."-]{+affected and 0.8.7 to 0.8.9 fix further critical flaws."+}
@@ -96,0 +113,7 @@ updates:
  {+- at: "2026-12-20T15:44:06Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      MONAI Label released 0.8.7 to 0.8.10 after 0.8.6, fixing further critical flaws, and asks servers to+}
{+      run 0.8.10, so the upgrade target moves to 0.8.10.+}
{+    fields: [actions, body, headline, sources, summary]+}
@@ -108 +131,5 @@ Amazon Threat Intelligence found on 2026-09-10 a publicly reachable, unauthentic
**Defender takeaway:** upgrade to [-0.8.6, which-]{+0.8.10, as+} the project [-calls a security release for every deployment,-]{+now asks ([Project MONAI](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.10)),+} and whatever the version keep the server off untrusted networks, …

{+## Update — 2026-12-20T15:44:06Z+}

{+MONAI Label 0.8.6 is no longer the release to run. 0.8.7 is … (107 words, whole in the current state above) … or training requests, and disables HTTP model uploads by default ([Project MONAI](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.10)).+}

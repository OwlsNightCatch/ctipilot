# review entries/2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710.md against 49f2002ace9c59da4181c14dd76270732fe1404a for 2026-12-20T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-123710 and CVE-2026-110697, Red Hat Quay: anonymous registry signing-key takeover (CVSS 3.1 9.8) and cross-tenant robot-token theft (9.9)"
    5  headline: "Red Hat Quay: anonymous signing-key takeover and cross-tenant token theft; update to your branch's fixed release"
    6  summary: "Red Hat's CNA records say an unauthenticated client of Red Hat Quay can obtain an anonymous registry token, present it to the service-key rotation endpoint and install its own signing key (CVE-2026-123710, CVSS 3.1 9.8), and that an account able to create a namespace containing an underscore can retrieve other tenants' robot tokens (CVE-2026-110697, 9.9). As read on 2026-12-20, Red Hat's pages list fixed releases for Quay 3.9, 3.10, 3.12 and 3.14 to 3.18, Quay 5.0 and mirror registry for Red Hat OpenShift 2.0; NCSC Switzerland lists exploitation as unknown."
    7  discovered_at: "2026-11-14T04:08:00Z"
    8  updated_at: "2026-12-20T04:32:51Z"
    9  event_date: "2026-11-11"
   10  run_id: 2026-11-14T0255Z-intel
   11  priority: notable
   12  immediate_action: null
   13  tags: [vulnerabilities, supply-chain, pre-auth, auth-bypass, patch-available]
   14  regions: [global]
   15  sectors: [technology]
   16  entities: ["product:red-hat-quay", "product:mirror-registry-for-red-hat-openshift"]
   17  techniques: [T1190, T1606, T1525, T1195.002, T1528, T1550.001]
   18  affected_products: ["Red Hat Quay", "Mirror registry for Red Hat OpenShift"]
   19  cves:
   20    - id: CVE-2026-123710
   21      cvss: "9.8"
   22      epss: "0.00657"
   23      type: auth-bypass
   24      vector: zero-click
   25      auth: pre-auth
   26      status: [patch-available]
   27      affected: "Red Hat Quay before 3.9.28, 3.10.28, 3.12.24, 3.14.10, 3.15.9, 3.16.7, 3.17.7 and 3.18.3 on each branch; Red Hat Quay 5.0 and mirror registry for Red Hat OpenShift 2.0 before the builds in Red Hat's fixed-releases table"
   28      fixed: "3.9.28, 3.10.28, 3.12.24, 3.14.10, 3.15.9, 3.16.7, 3.17.7, 3.18.3; Quay 5.0 (RHEA-2026:102634) and mirror registry for Red Hat OpenShift 2.0 (RHSA-2026:100818) per Red Hat's fixed-releases table; mitigation: restrict /keys to trusted internal components"
   29    - id: CVE-2026-110697
   30      cvss: "9.9"
   31      epss: "0.00741"
   32      type: logic-flaw
   33      vector: zero-click
   34      auth: post-auth
   35      status: [patch-available]
   36      affected: "Red Hat Quay before 3.9.28, 3.10.28, 3.12.24, 3.14.10, 3.15.9, 3.16.7, 3.17.7 and 3.18.3 on each branch; Red Hat Quay 5.0 and mirror registry for Red Hat OpenShift 2.0 before the builds in Red Hat's fixed-releases table"
   37      fixed: "3.9.28, 3.10.28, 3.12.24, 3.14.10, 3.15.9, 3.16.7, 3.17.7, 3.18.3; Quay 5.0 (RHEA-2026:102634) and mirror registry for Red Hat OpenShift 2.0 (RHSA-2026:100818) per Red Hat's fixed-releases table"
   38  sources:
        … 2 sources record(s) unchanged since 49f2002ace9c59da4181c14dd76270732fe1404a, lines 39-46
   47    - url: "https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json"
   48      publisher: "Red Hat (CSAF VEX, CVE-2026-123710)"
   49      date: "2026-11-11"
   50      role: primary
        … 1 sources record(s) unchanged since 49f2002ace9c59da4181c14dd76270732fe1404a, lines 51-54
   55  closed_sources: []
   56  evidence:
        … 2 evidence record(s) unchanged since 49f2002ace9c59da4181c14dd76270732fe1404a, lines 57-62
   63  verification: single-source
   64  sourcing_note: "Red Hat is the CNA and the source of both flaws' scores, and NCSC Switzerland restates its advisory; the eight Quay 3 version numbers come from Red Hat's CVE-2026-110697 page, because the fixed-releases tables list one erratum per branch without them, and no statement covers branches 3.11 and 3.13, which is not evidence that they are unaffected. A third-party repository created on 2026-11-13 claims a proof of concept for CVE-2026-110697, which no vendor or authority refers to and which is not linked."
   65  confidence: high
   66  references: []
   67  deep_dive: false
   68  deep_dive_category: null
   69  org_triage: null
   70  classification:
   71    reliability: A
   72    credibility: 2
   73  watchlist_hit: false
   74  actions:
   75    - "Update every Red Hat Quay registry to its branch's fixed release (3.9.28, 3.10.28, 3.12.24, 3.14.10, 3.15.9, 3.16.7, 3.17.7, 3.18.3, or Quay 5.0 erratum RHEA-2026:102634) and every mirror registry for Red Hat OpenShift 2.0 to RHSA-2026:100818 and, until then, restrict the /keys endpoint at the proxy or load balancer to trusted internal components."
   76  updates:
   77    - at: "2026-12-20T04:32:51Z"
   78      run_id: 2026-12-20T0355Z-intel
   79      type: update
   80      summary: >
   81        Red Hat's pages for both flaws list fixed releases for Red Hat Quay 5.0 (released 2026-11-23) and
   82        for mirror registry for Red Hat OpenShift 2.0 (released 2026-11-20), the two products first listed
   83        as affected with no fix. The mitigation for the /keys endpoint is unchanged.
   84      fields: [actions, body, cves, sources, sourcing_note, summary, tags, title]
   85  migrated_from: null
   86  ---
   87  
   88  Red Hat's record for CVE-2026-123710 says an unauthenticated client of Red Hat Quay can obtain an anonymous registry token with an audience it chooses, present it to the service-key rotation endpoint and install its own approved signing key with no expiry ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710)). NCSC Switzerland summarises the impact as letting network attackers with anonymous or low-privileged access read, overwrite or poison private container images and steal registry credentials, compromising the software supply chain ([NCSC Switzerland, 2026-11-13](https://security-hub.ncsc.admin.ch/#/posts/13178)). The condition is that the /keys endpoint is reachable by untrusted clients ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710)); NCSC Switzerland names the prerequisite as network access to the /keys endpoint, anonymous or with any valid account ([NCSC Switzerland, 2026-11-13](https://security-hub.ncsc.admin.ch/#/posts/13178)).
   89  
   90  CVE-2026-110697 lets an attacker who creates a namespace containing an underscore match and retrieve robot accounts and their decrypted tokens from other tenants' namespaces; Red Hat says it needs no elevated privileges or victim interaction and that, where Quay is OpenShift's integrated registry, stolen robot credentials can inject malicious images into CI/CD pipelines ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)).
   91  
   92  Red Hat's page for the second flaw lists the fixed builds 3.9.28, 3.10.28, 3.12.24, 3.14.10, 3.15.9, 3.16.7, 3.17.7 and 3.18.3 and says Quay.io is already fixed ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)). As read on 2026-12-20, the fixed-releases tables on Red Hat's pages for both flaws list errata for Red Hat Quay 5.0 (RHEA-2026:102634, released 2026-11-23) and mirror registry for Red Hat OpenShift 2.0 (RHSA-2026:100818, released 2026-11-20) as well ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710); [Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)), and Red Hat's CSAF record for the first flaw, in revision 3 of 2026-11-26, links ten errata (RHSA-2026:99019 and 99021 to 99027 for the Quay 3 branches and the two above) and lists Quay 5.0 and the mirror registry as fixed ([Red Hat, 2026-11-11](https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json)). NCSC Switzerland lists the exploitation status as unknown ([NCSC Switzerland, 2026-11-13](https://security-hub.ncsc.admin.ch/#/posts/13178)).
   93  
   94  **Exposure:** a Red Hat Quay registry, the mirror registry for Red Hat OpenShift included, whose /keys endpoint untrusted clients can reach ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710)), and for the second flaw a multi-tenant registry where an account can create namespaces ([NCSC Switzerland, 2026-11-13](https://security-hub.ncsc.admin.ch/#/posts/13178)).
   95  
   96  **Detection:** in Quay audit logs, service_key_rotate and service_key_delete events with a null expiration_date and approved service keys nobody recognises ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710)); for token theft, registry pulls or pushes that do not match expected robot-account usage ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)). A planted signing key persists across restarts and can delete the instance's legitimate keys ([NCSC Switzerland, 2026-11-13](https://security-hub.ncsc.admin.ch/#/posts/13178)).
   97  
   98  **Defender takeaway:** update to the fixed release of your branch (Quay 5.0 and mirror registry for Red Hat OpenShift 2.0 each have one) and, until then, restrict /keys at the proxy or load balancer to trusted internal components; a deleted rogue key is not durable before the fix, because the anonymous request can install a new one ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710)). Where /keys was reachable, treat registry images as unverified until the keys are reviewed and, for the second flaw, restrict who can create namespaces with an underscore and rotate robot tokens of any namespace that collides with one ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)).
   99  
  100  ## Update — 2026-12-20T04:32:51Z
  101  
  102  Red Hat has shipped fixes for the two products first listed as affected with no fix. As read on 2026-12-20, the fixed-releases tables on Red Hat's pages for CVE-2026-123710 and CVE-2026-110697 list RHEA-2026:102634 for Red Hat Quay 5.0 (released 2026-11-23) and RHSA-2026:100818 for mirror registry for Red Hat OpenShift 2.0 (released 2026-11-20) ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710); [Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)). Red Hat's CSAF record for CVE-2026-123710, revision 3 of 2026-11-26, lists both as fixed ([Red Hat, 2026-11-11](https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json)). The mitigation text for the /keys endpoint is unchanged ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 49f2002ace9c59da4181c14dd76270732fe1404a: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4 +4 @@ kind: vulnerability
title: "CVE-2026-123710 and CVE-2026-110697, Red Hat Quay:[-an-] anonymous[-client can install its own-] registry [-signing key and read or overwrite every private image-]{+signing-key takeover+} (CVSS 3.1 [-9.8),-]{+9.8)+} and [-a low-privilege account can steal other tenants' robot tokens (9.9); fixed in Quay 3.9.28 to 3.18.3, no fix for Quay 5 or the mirror registry, no exploitation reported"-]{+cross-tenant robot-token theft (9.9)"+}
@@ -6 +6 @@ headline: "Red Hat Quay: anonymous signing-key takeover and cross-tenant token t
… signing key (CVE-2026-123710, CVSS 3.1 9.8), and that an account [-that can-]{+able to+} create a namespace containing an underscore can retrieve other tenants' robot tokens (CVE-2026-110697, 9.9). {+As read on 2026-12-20,+} Red [-Hat-]{+Hat's pages list+} fixed [-both in-]{+releases for+} Quay [-3.9.28, 3.10.28, 3.12.24, 3.14.10, 3.15.9, 3.16.7, 3.17.7-]{+3.9, 3.10, 3.12+} and [-3.18.3, lists-]{+3.14 to 3.18,+} Quay [-5-]{+5.0+} and[-the-] mirror registry for Red Hat OpenShift [-2 as affected with no fix, and-]{+2.0;+} NCSC Switzerland lists exploitation as unknown."
@@ -8 +8 @@ discovered_at: "2026-11-14T04:08:00Z"
updated_at: [-null-]{+"2026-12-20T04:32:51Z"+}
@@ -13 +13 @@ immediate_action: null
tags: [vulnerabilities, supply-chain, pre-auth, auth-bypass, [-patch-available, no-patch]-]{+patch-available]+}
@@ -26,3 +26,3 @@ cves:
    status: [-[patch-available, no-patch]-]{+[patch-available]+}
… 3.16.7, 3.17.7 and 3.18.3 on each branch; Red Hat Quay [-5-]{+5.0+} and mirror registry for Red Hat OpenShift [-2 affected"-]{+2.0 before the builds in Red Hat's fixed-releases table"+}
    fixed: "3.9.28, 3.10.28, 3.12.24, 3.14.10, 3.15.9, 3.16.7, 3.17.7, 3.18.3;[-none for-] Quay [-5-]{+5.0 (RHEA-2026:102634)+} and mirror registry for Red Hat OpenShift [-2;-]{+2.0 (RHSA-2026:100818) per Red Hat's fixed-releases table;+} mitigation: restrict /keys to trusted internal components"
@@ -35,3 +35,3 @@ cves:
    status: [-[patch-available, no-patch]-]{+[patch-available]+}
… 3.16.7, 3.17.7 and 3.18.3 on each branch; Red Hat Quay [-5-]{+5.0+} and mirror registry for Red Hat OpenShift [-2 affected"-]{+2.0 before the builds in Red Hat's fixed-releases table"+}
    fixed: "3.9.28, 3.10.28, 3.12.24, 3.14.10, 3.15.9, 3.16.7, 3.17.7, 3.18.3;[-none for-] Quay [-5-]{+5.0 (RHEA-2026:102634)+} and mirror registry for Red Hat OpenShift [-2"-]{+2.0 (RHSA-2026:100818) per Red Hat's fixed-releases table"+}
@@ -49 +49 @@ sources:
    date: [-"2026-11-13"-]{+"2026-11-11"+}
@@ -51,4 +50,0 @@ sources:
[-  - url: "https://access.redhat.com/solutions/7149923"-]
[-    publisher: "Red Hat (solution article on CVE-2026-123710)"-]
[-    date: "2026-11-13"-]
[-    role: corroborating-]
@@ -68 +64 @@ verification: single-source
sourcing_note: "Red Hat is the CNA and the [-only assessor-]{+source+} of both [-flaws;-]{+flaws' scores, and+} NCSC Switzerland restates its [-advisory. The CVE-2026-123710 page does not render its fixed-build table, so-]{+advisory;+} the [-builds shown for it are those-]{+eight Quay 3 version numbers come from+} Red Hat's CVE-2026-110697 [-page lists, and Red Hat's security data names-]{+page, because+} the [-same eight builds for both; Red Hat's CSAF record lists Quay 5-]{+fixed-releases tables list one erratum per branch without them,+} and[-the mirror registry for Red Hat OpenShift 2 as known affected with no fix;-] no statement covers branches 3.11 and 3.13, which is not evidence that they are unaffected.[-Whether open user registration is on by default, which CVE-2026-110697 needs in practice, was not verified.-] A third-party repository created on 2026-11-13 claims a proof of concept for [-CVE-2026-110697;-]{+CVE-2026-110697, which+} no vendor or authority refers to[-it,-] and [-it-]{+which+} is not [-linked. Press reports of 2026-11-12 that no fixed version was known are stale."-]{+linked."+}
@@ -79,2 +75,10 @@ actions:
… its branch's fixed release (3.9.28, 3.10.28, 3.12.24, 3.14.10, 3.15.9, 3.16.7, [-3.17.7-]{+3.17.7, 3.18.3,+} or [-3.18.3)-]{+Quay 5.0 erratum RHEA-2026:102634) and every mirror registry for Red Hat OpenShift 2.0 to RHSA-2026:100818+} and, until then, restrict the /keys endpoint at the proxy or load balancer to trusted internal [-components; on any instance whose /keys endpoint untrusted clients could reach, review audit logs-]{+components."+}
{+updates:+}
{+  - at: "2026-12-20T04:32:51Z"+}
{+    run_id: 2026-12-20T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Red Hat's pages+} for [-service_key_rotate-]{+both flaws list fixed releases for Red Hat Quay 5.0 (released 2026-11-23)+} and
      [-service_key_delete events-]{+for mirror registry for Red Hat OpenShift 2.0 (released 2026-11-20), the two products first listed+}
{+      as affected+} with [-a null expiration_date and remove unrecognised approved service keys, because deleting a rogue key is not durable before-]{+no fix. The mitigation for+} the [-fix and resetting passwords or regenerating robot tokens does not revoke it."-]
[-updates: []-]{+/keys endpoint is unchanged.+}
{+    fields: [actions, body, cves, sources, sourcing_note, summary, tags, title]+}
@@ -84 +88 @@ migrated_from: null
… /keys endpoint is reachable by untrusted clients ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710)); [-anonymous-]{+NCSC Switzerland names the prerequisite as network+} access [-is on by default, and turning it off does not protect, because-]{+to the /keys endpoint, anonymous or with+} any valid[-Quay-] account [-can still exploit the flaw ([Red Hat, 2026-11-13](https://access.redhat.com/solutions/7149923)).-]{+([NCSC Switzerland, 2026-11-13](https://security-hub.ncsc.admin.ch/#/posts/13178)).+}
@@ -88 +92,5 @@ CVE-2026-110697 lets an attacker who creates a namespace containing an underscor
… and 3.18.3 and says Quay.io is already fixed ([Red Hat, [-2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)); its-]{+2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)). As read on 2026-12-20, the fixed-releases tables on Red Hat's pages … (47 words, whole in the current state above) … 2026-11-20) as well ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710); [Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)), and Red Hat's+} CSAF record for the first [-flaw-]{+flaw, in revision 3 of 2026-11-26,+} links [-eight Quay errata, RHSA-2026:99019-]{+ten errata (RHSA-2026:99019+} and 99021 to [-99027, as its fixes-]{+99027 for the Quay 3 branches and the two above)+} and lists[-Red Hat-] Quay [-5-]{+5.0+} and the mirror registry[-for Red Hat OpenShift 2-] as [-affected with no fix available-]{+fixed+} ([Red Hat, [-2026-11-13](https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json)).-]{+2026-11-11](https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json)).+} NCSC Switzerland lists the exploitation status as unknown ([NCSC Switzerland, …

{+**Exposure:** a Red Hat Quay registry, the mirror registry for Red Hat … (41 words, whole in the current state above) … a multi-tenant registry where an account can create namespaces ([NCSC Switzerland, 2026-11-13](https://security-hub.ncsc.admin.ch/#/posts/13178)).+}

{+**Detection:** in Quay audit logs, service_key_rotate and service_key_delete events with a null … (56 words, whole in the current state above) … across restarts and can delete the instance's legitimate keys ([NCSC Switzerland, 2026-11-13](https://security-hub.ncsc.admin.ch/#/posts/13178)).+}
@@ -90 +98 @@ Red Hat's page for the second flaw lists the fixed builds 3.9.28, 3.10.28, 3.12.
[-**Exposure:** a Red Hat Quay registry, standalone, deployed by the Quay Operator on OpenShift or as-]{+**Defender takeaway:** update to+} the {+fixed release of your branch (Quay 5.0 and+} mirror registry for Red Hat [-OpenShift, whose-]{+OpenShift 2.0 each have one) and, until then, restrict+} /keys [-endpoint untrusted clients-]{+at the proxy or load balancer to trusted internal components; a deleted rogue key is not durable before the fix, because the anonymous request+} can [-reach, and-]{+install a new one ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710)). Where /keys was reachable, treat registry images as unverified until the keys are reviewed and,+} for the second [-flaw a multi-tenant registry where an account-]{+flaw, restrict who+} can create namespaces {+with an underscore and rotate robot tokens of any namespace that collides with one+} ([Red Hat, [-2026-11-13](https://access.redhat.com/solutions/7149923); [NCSC Switzerland, 2026-11-13](https://security-hub.ncsc.admin.ch/#/posts/13178)).-]{+2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)).+}
@@ -92 +100 @@ Red Hat's page for the second flaw lists the fixed builds 3.9.28, 3.10.28, 3.12.
[-**Detection:** in Quay audit logs, service_key_rotate and service_key_delete events with a null expiration_date and approved service keys nobody recognises ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710)); for token theft, registry pulls or pushes that do not match expected robot-account usage ([Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)). A planted signing key survives password resets and robot-token regeneration ([Red Hat, 2026-11-13](https://access.redhat.com/solutions/7149923)).-]{+## Update — 2026-12-20T04:32:51Z+}
@@ -94 +102 @@ Red Hat's page for the second flaw lists the fixed builds 3.9.28, 3.10.28, 3.12.
[-**Defender takeaway:** update to the fixed release of your branch and, until then, restrict /keys at the proxy or load balancer to trusted internal components; a deleted rogue key is not durable before-]{+Red Hat has shipped fixes for+} the [-fix, because-]{+two products first listed as affected with no fix. As read on 2026-12-20,+} the [-anonymous request can install a new one-]{+fixed-releases tables on Red Hat's pages for CVE-2026-123710 and CVE-2026-110697 list RHEA-2026:102634 for Red Hat Quay 5.0 (released 2026-11-23) and RHSA-2026:100818 for mirror registry for Red Hat OpenShift 2.0 (released 2026-11-20)+} ([Red Hat, [-2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710)). Where /keys was reachable, treat registry images-]{+2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710); [Red Hat, 2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)). Red Hat's CSAF record for CVE-2026-123710, revision 3 of 2026-11-26, lists both+} as [-unverified until the keys are reviewed and,-]{+fixed ([Red Hat, 2026-11-11](https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json)). The mitigation text+} for the [-second flaw, restrict who can create namespaces with an underscore and rotate robot tokens of any namespace that collides with one-]{+/keys endpoint is unchanged+} ([Red Hat, [-2026-11-11](https://access.redhat.com/security/cve/cve-2026-110697)).-]{+2026-11-11](https://access.redhat.com/security/cve/cve-2026-123710)).+}

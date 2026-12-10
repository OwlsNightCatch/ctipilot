# review entries/2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now.md against 91098b5e37fa886adc72c0ab0830c5799de1c850 for 2026-12-10T0355Z-intel: current state and every change whole; collapsed: sources 2/4, evidence 5/8, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Apereo CAS 7.3.x: unauthenticated remote code execution through the theme header, fixed in 7.3.8.3, likely used in three SSO compromises in October 2026, no CVE"
    5  headline: "Apereo CAS RCE likely used in three SSO compromises, about 9,000 TOTP seeds taken; no CVE, update to 7.3.9 or 8.0.5"
    6  summary: >
    7    Apereo's advisory of 2026-09-08 describes an unauthenticated remote code execution flaw in every CAS 7.3.x deployment, reachable through a crafted theme header sent to the public login endpoint, fixed in 7.3.8.3 and without a CVE. CrowdStrike reported on 2026-12-07 three compromises of CAS servers between 2026-10-04 and 2026-10-09 whose likely entry point matches that flaw, one of which took about 9,000 TOTP seeds and SAML and OAuth signing keys. A second Apereo advisory of 2026-12-04 adds fixes in 7.3.9 and 8.0.5 for servers acting as a SAML2 identity provider or an OAuth or OpenID Connect provider.
    8  discovered_at: "2026-09-11T04:36:00Z"
    9  updated_at: "2026-12-10T05:01:51Z"
   10  event_date: "2026-09-08"
   11  run_id: 2026-09-11T0410Z-intel
   12  priority: critical
   13  immediate_action:
   14    title: "Update every Apereo CAS server, then check it for compromise and rotate what it could read"
   15    action: >
   16      CrowdStrike reports three compromises of Apereo CAS single sign-on deployments in October 2026 whose likely entry point is an unauthenticated remote code execution flaw that Apereo fixed in 7.3.8.3 on 2026-09-08 and that has no CVE, so a CVE-keyed scanner does not list it.
   17      Update every CAS 7.3.x server to 7.3.9 and every 8.0.x server to 8.0.5 now, then on each server that ran a build before 7.3.8.3 with a login endpoint untrusted hosts could reach, review child processes of the Java CAS process and outbound connections, and rotate the SAML and OAuth signing keys, Kerberos keytabs, TOTP secrets and service credentials the server could read wherever anything shows.
   18  tags: [vulnerabilities, rce, pre-auth, actively-exploited, patch-available, ai-abuse]
   19  regions: [global, europe]
   20  sectors: [public-sector, education, technology, finance]
   21  entities: ["product:apereo-cas"]
   22  techniques: [T1190, T1059.004, T1552.004, T1098.004, T1572, T1558.003, T1070.004]
   23  affected_products: ["Apereo CAS"]
   24  cves: []
   25  sources:
        … 1 sources record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 26-29
   30    - url: "https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/"
   31      publisher: "CrowdStrike Counter Adversary Operations"
   32      date: "2026-12-07"
   33      role: primary
   34    - url: "https://apereo.github.io/2026/12/04/vuln/"
   35      publisher: "Apereo Community Blog (CAS project)"
   36      date: "2026-12-04"
   37      role: primary
        … 1 sources record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 38-41
   42  closed_sources: []
   43  evidence:
        … 5 evidence record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 44-59
   60    - quote: "This vulnerability allows an unauthenticated attacker to execute arbitrary commands on a CAS server by sending a crafted `theme` header to the public login endpoint."
   61      publisher: "Apereo Community Blog (CAS project)"
   62      source_url: "https://apereo.github.io/2026/09/08/vuln/"
   63    - quote: "The likely initial vector was an unauthenticated Spring Expression Language (SpEL) injection vulnerability in Apereo CAS with no assigned CVE"
   64      publisher: "CrowdStrike Counter Adversary Operations"
   65      source_url: "https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/"
   66    - quote: "In one case, the threat actor re-exploited the same CAS instance using a SpEL injection in the CAS theme-resolution mechanism"
   67      publisher: "CrowdStrike Counter Adversary Operations"
   68      source_url: "https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/"
   69  verification: multi-source
   70  sourcing_note: >
   71    The flaw and the fixes come from Apereo's own advisories and the intrusions from CrowdStrike's first-hand report, which calls the match to the September flaw likely because it did not observe the first exploit directly. CERT-FR carried the September advisory independently.
   72  confidence: medium
   73  references: []
   74  deep_dive: false
   75  deep_dive_category: null
   76  org_triage: null
   77  classification:
   78    reliability: A
   79    credibility: 2
   80  watchlist_hit: false
   81  actions:
   82    - "Update every Apereo CAS 7.3.x server to 7.3.9 and every 8.0.x server to 8.0.5, with release 7.3.8.3 the floor for the theme-header flaw, and read the running version directly because the flaw has no CVE for a scanner to match, since CrowdStrike links three SSO compromises to it as the likely entry point."
   83    - "On every CAS server that ran 7.3.x before 7.3.8.3 with a login endpoint untrusted hosts could reach, review child processes of the Java CAS process and outbound connections from the host, and where either shows activity rotate the SAML and OAuth signing keys, Kerberos keytabs, TOTP secrets and service credentials the server could read, because CrowdStrike saw the operator take exactly these."
   84  updates:
   85    - at: "2026-12-10T05:01:51Z"
   86      run_id: 2026-12-10T0355Z-intel
   87      type: update
   88      summary: >
   89        CrowdStrike reported on 2026-12-07 three compromises of Apereo CAS single sign-on servers between
   90        2026-10-04 and 2026-10-09 that it links, as the likely entry point, to Apereo's 2026-09-08 advisory,
   91        which has no CVE, and that advisory now describes the mechanism. A second Apereo advisory of
   92        2026-12-04 adds fixes in 7.3.9 and 8.0.5 for servers acting as a SAML2, OAuth or OpenID Connect
   93        provider.
   94      fields: [actions, body, entities, evidence, headline, immediate_action, priority, sectors, sources, sourcing_note, summary, tags, techniques, title]
   95  migrated_from: null
   96  ---
   97  
   98  Apereo's advisory of 2026-09-08 describes an unauthenticated remote code execution flaw in the CAS server: a crafted `theme` header sent to the public login endpoint reaches Thymeleaf as part of a view name and ends in unrestricted Spring expression evaluation, so commands run with the privileges of the CAS service account, with no credentials, optional module or user interaction needed; every 7.3.x deployment is affected whatever its configuration and release 7.3.8.3 fixes it ([Apereo, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)). Anonymous third-party researchers reported the issues on 2026-09-04, which Apereo describes as almost entirely driven by AI analysis ([Apereo, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)), and CERT-FR carried the advisory on 2026-09-10 ([CERT-FR, 2026-09-10](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1150/)).
   99  
  100  CrowdStrike reported on 2026-12-07 three successive compromises of CAS servers between 2026-10-04 and 2026-10-09, at a US logistics company, a multinational insurer and a US insurer, by one unattributed operator that it describes as LLM-assisted and human-guided ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)). It did not observe the first exploit, but every command the operator issued was a child of the Java CAS process, and in one case the operator re-exploited the instance through a theme-resolution expression injection whose characteristics closely match the September advisory, which CrowdStrike takes as the likely entry point in all three and notes has no assigned CVE ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)).
  101  
  102  At the logistics company the operator dumped the directory, overwrote four account passwords and generated SSO tickets for six downstream applications. At the multinational insurer it took around 9,000 TOTP seeds from the Oracle MFA database, Kerberos keytabs and SAML and OAuth signing keys, added an SSH key for the service account, tried reverse tunnels through the corporate HTTP proxy and then cleaned up. At the US insurer, on three load-balanced servers, it decrypted stored credentials, Kerberoasted six service accounts, extracted a LAPS password and took a wildcard TLS private key ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)). A second Apereo advisory of 2026-12-04 covers further vulnerabilities in 7.3.x and 8.0.x when the server is a SAML2 identity provider or an OAuth or OpenID Connect provider, with details withheld and fixes in 7.3.9 and 8.0.5 ([Apereo, 2026-12-04](https://apereo.github.io/2026/12/04/vuln/)).
  103  
  104  **Exposure:** a CAS 7.3.x server before 7.3.8.3 whose login endpoint untrusted hosts can reach, whatever its configuration ([Apereo, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)), and for the December advisory a 7.3.x or 8.0.x server below 7.3.9 or 8.0.5 that acts as a SAML2, OAuth or OpenID Connect provider ([Apereo, 2026-12-04](https://apereo.github.io/2026/12/04/vuln/)). The September flaw has no assigned CVE, which CrowdStrike says makes it harder for vulnerability scanners and patch management to detect or prioritize ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)).
  105  
  106  **Detection:** process-creation telemetry for children of the Java CAS process, which CrowdStrike says to monitor, and, because it advises egress allowlists for CAS hosts, egress logs for connections the server does not normally make, the corporate proxy included ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)); also new keys in the service account's authorized-keys file, password overwrites and unexpected ticket issuance in directory and CAS logs, and bursts of Kerberos service-ticket requests, which follow from the operator's steps. An update does not invalidate the keys, TOTP seeds and keytabs already taken, so a server exposed before updating needs that review as well.
  107  
  108  **Defender takeaway:** update every CAS server to 7.3.9 or 8.0.5 now, check the running version directly, and on any server exposed before updating review children of the CAS process and egress and rotate the signing keys, TOTP secrets, keytabs and service credentials it could read if anything shows.
  109  
  110  ## Update — 2026-12-10T05:01:51Z
  111  
  112  CrowdStrike's report of 2026-12-07 links three compromises of CAS servers between 2026-10-04 and 2026-10-09 to the September flaw as the likely entry point, in one of which the operator re-exploited the instance through a theme-resolution injection whose characteristics closely match the September advisory, and at a multinational insurer the operator took around 9,000 TOTP seeds, Kerberos keytabs and SAML and OAuth signing keys ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)). CrowdStrike recommends updating to release 7.3.8.3 or later, egress allowlists for CAS instances, monitoring for anomalous child processes of the Java CAS process, and suggests considering minimal containers with only the runtime dependencies required and disabling or restricting interpreters such as JShell and Python where not operationally required ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)).
  113  
  114  The 2026-09-08 advisory, as read on 2026-12-10, states the mechanism: a crafted theme header sent to the public login endpoint reaches Thymeleaf as part of a view name and ends in unrestricted Spring expression evaluation, with command execution as the CAS service account ([Apereo, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)). Apereo's advisory of 2026-12-04 covers a series of further vulnerabilities in 7.3.x and 8.0.x that apply when the server is a SAML2 identity provider or an OAuth or OpenID Connect provider, with details withheld and fixes in 7.3.9 and 8.0.5 ([Apereo, 2026-12-04](https://apereo.github.io/2026/12/04/vuln/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 91098b5e37fa886adc72c0ab0830c5799de1c850: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "Apereo [-CAS: an embargoed remote-code-execution disclosure affects every 7.3.x deployment regardless of configuration — patched to-]{+CAS 7.3.x: unauthenticated remote code execution through the theme header, fixed in+} 7.3.8.3, {+likely used in three SSO compromises in October 2026,+} no [-CVE or technical detail published yet"-]{+CVE"+}
headline: [-"Apereo's own advisory: \"you are affected if you simply run CAS\" — patch now, technical detail is still under embargo"-]{+"Apereo CAS RCE likely used in three SSO compromises, about 9,000 TOTP seeds taken; no CVE, update to 7.3.9 or 8.0.5"+}
@@ -7,5 +7 @@ summary: >
  [-Apereo, the project behind the CAS single sign-on/identity-provider server widely deployed across-]
[-  higher education and government portals, disclosed on-]{+Apereo's advisory of+} 2026-09-08 [-a vulnerability affecting-]{+describes an unauthenticated remote code execution flaw in+} every CAS 7.3.x [-deployment "regardless of configuration" that "will lead-]{+deployment, reachable through a crafted theme header sent+} to[-remote code execution-]
[-  attempts." Fixed-] the [-same day-]{+public login endpoint, fixed+} in {+7.3.8.3 and without a CVE. CrowdStrike reported on 2026-12-07 three compromises of+} CAS [-7.3.8.3; no CVE, CVSS score,-]{+servers between 2026-10-04 and 2026-10-09 whose likely entry point matches that flaw, … (46 words, whole in the current state above) … in 7.3.9 and 8.0.5 for servers acting as a SAML2 identity provider+} or [-technical detail has been-]
[-  published, under the project's formal grace-window disclosure process.-]{+an OAuth or OpenID Connect provider.+}
@@ -12,0 +9 @@ discovered_at: "2026-09-11T04:36:00Z"
{+updated_at: "2026-12-10T05:01:51Z"+}
@@ -15,3 +12,7 @@ run_id: 2026-09-11T0410Z-intel
priority: [-high-]{+critical+}
immediate_action:
  [-null-]{+title: "Update every Apereo CAS server, then check it for compromise and rotate what it could read"+}
{+  action: >+}
{+CrowdStrike reports three compromises of Apereo CAS single sign-on deployments in October … (44 words, whole in the current state above) … that has no CVE, so a CVE-keyed scanner does not list it.+}
{+Update every CAS 7.3.x server to 7.3.9 and every 8.0.x server to … (65 words, whole in the current state above) … TOTP secrets and service credentials the server could read wherever anything shows.+}
tags: [vulnerabilities, rce, [-patch-available]-]{+pre-auth, actively-exploited, patch-available, ai-abuse]+}
@@ -19,3 +20,3 @@ regions: [global, europe]
sectors: [public-sector, education, [-technology]-]{+technology, finance]+}
entities: [-[]-]{+["product:apereo-cas"]+}
techniques: [-[T1190]-]{+[T1190, T1059.004, T1552.004, T1098.004, T1572, T1558.003, T1070.004]+}
@@ -28,0 +30,8 @@ sources:
  {+- url: "https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/"+}
{+    publisher: "CrowdStrike Counter Adversary Operations"+}
{+    date: "2026-12-07"+}
{+    role: primary+}
{+  - url: "https://apereo.github.io/2026/12/04/vuln/"+}
{+    publisher: "Apereo Community Blog (CAS project)"+}
{+    date: "2026-12-04"+}
{+    role: primary+}
@@ -50,0 +60,9 @@ evidence:
  {+- quote: "This vulnerability allows an unauthenticated attacker to execute arbitrary commands on a CAS server by sending a crafted `theme` header to the public login endpoint."+}
{+    publisher: "Apereo Community Blog (CAS project)"+}
{+    source_url: "https://apereo.github.io/2026/09/08/vuln/"+}
{+  - quote: "The likely initial vector was an unauthenticated Spring Expression Language (SpEL) injection vulnerability in Apereo CAS with no assigned CVE"+}
{+    publisher: "CrowdStrike Counter Adversary Operations"+}
{+    source_url: "https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/"+}
{+  - quote: "In one case, the threat actor re-exploited the same CAS instance using a SpEL injection in the CAS theme-resolution mechanism"+}
{+    publisher: "CrowdStrike Counter Adversary Operations"+}
{+    source_url: "https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/"+}
@@ -53,7 +71 @@ sourcing_note: >
  [-Confidence held at medium rather than high because Apereo has deliberately withheld the-]
[-  vulnerable component, the CWE class,-]{+The flaw and+} the [-authentication precondition-]{+fixes come from Apereo's own advisories+} and[-any CVSS score during-]
[-  its disclosure grace window ("additional details will be provided once-] the [-security grace window-]
[-  passes") —-]{+intrusions from CrowdStrike's first-hand report, which calls+} the [-fact of-]{+match to+} the {+September+} flaw [-and the patch are two-source verified (the project's own-]
[-  disclosure plus CERT-FR's independent advisory-]{+likely because it did not observe+} the [-same window), but-]{+first exploit directly. CERT-FR carried+} the [-technical substance a-]
[-  Tier 2/3 responder would want is not yet public from any source. No CVE has been assigned as of-]
[-  this writing, so no CVE identifier is recorded here.-]{+September advisory independently.+}
@@ -70,2 +82,13 @@ actions:
  - [-"Upgrade-]{+"Update+} every Apereo CAS 7.3.x [-deployment-]{+server+} to [-the patched 7.3.8.3-]{+7.3.9 and every 8.0.x server to 8.0.5, with+} release [-now, without waiting-]{+7.3.8.3 the floor+} for the [-technical write-up-]{+theme-header flaw, and read the running version directly because the flaw has no CVE for a scanner to match, since CrowdStrike links three SSO compromises to it as the likely entry point."+}
{+- "On every CAS server that ran 7.3.x before 7.3.8.3 with a … (63 words, whole in the current state above) … the server could read, because CrowdStrike saw the operator take exactly these."+}
{+updates:+}
{+  - at: "2026-12-10T05:01:51Z"+}
{+    run_id: 2026-12-10T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CrowdStrike reported on 2026-12-07 three compromises of Apereo CAS single sign-on servers between+}
{+      2026-10-04 and 2026-10-09 that it links, as the likely entry point, to Apereo's 2026-09-08 advisory,+}
{+      which has no CVE, and that advisory now describes the mechanism. A second+} Apereo [-says will follow once the grace window passes — the vendor states the issue affects any standard deployment regardless-]{+advisory+} of
      [-feature use, customization-]{+2026-12-04 adds fixes in 7.3.9 and 8.0.5 for servers acting as a SAML2, OAuth+} or [-theme."-]
[-updates: []-]{+OpenID Connect+}
{+      provider.+}
{+    fields: [actions, body, entities, evidence, headline, immediate_action, priority, sectors, sources, sourcing_note, summary, tags, techniques, title]+}
@@ -75 +98,11 @@ migrated_from: null
[-Apereo,-]{+Apereo's advisory of 2026-09-08 describes an unauthenticated remote code execution flaw in+} the[-open-source project behind-] CAS [-(Central Authentication Service) —-]{+server:+} a [-widely deployed SSO/identity-provider server used across higher education and, per CERT-FR's advisory the same day, flagged-]{+crafted `theme` header sent+} to the [-French government constituency — disclosed a vulnerability on 2026-09-08 under its formal grace-window vulnerability-response process, which withholds technical detail for-]{+public login endpoint reaches Thymeleaf as part of+} a [-period after the fix ships ([Apereo Community Blog, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)). What Apereo does state: the issue is not tied to any specific feature, extension, customized UI or theme,-]{+view name+} and [-"you are affected if you simply-]{+ends in unrestricted Spring expression evaluation, so commands+} run [-CAS"; exploitation "will lead to remote code execution attempts" ([Apereo Community Blog, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)). The affected release line-]{+with the privileges of the CAS service account, with no credentials, optional module or user interaction needed; every 7.3.x deployment+} is [-7.3.x. A third party, working anonymously and describing-]{+affected whatever+} its [-analysis-]{+configuration and release 7.3.8.3 fixes it ([Apereo, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)). Anonymous third-party researchers reported the issues on 2026-09-04, which Apereo describes+} as [-"almost-]{+almost+} entirely driven by [-AI," reported-]{+AI analysis ([Apereo, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)), and CERT-FR carried+} the [-issue-]{+advisory+} on [-2026-09-04,-]{+2026-09-10 ([CERT-FR, 2026-09-10](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1150/)).+}

{+CrowdStrike reported on 2026-12-07 three successive compromises of CAS servers between 2026-10-04+} and [-Apereo's security team validated, tested-]{+2026-10-09, at a US logistics company, a multinational insurer and a US insurer, by one unattributed operator that it describes as LLM-assisted+} and [-shipped-]{+human-guided ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)). It did not observe the first exploit, but every … (42 words, whole in the current state above) … re-exploited the instance through a theme-resolution expression injection whose characteristics closely match+} the [-fix-]{+September advisory, which CrowdStrike takes+} as {+the likely entry point in all three and notes has no assigned CVE ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)).+}

{+At the logistics company the operator dumped the directory, overwrote four account … (132 words, whole in the current state above) … provider, with details withheld and fixes in 7.3.9 and 8.0.5 ([Apereo, 2026-12-04](https://apereo.github.io/2026/12/04/vuln/)).+}

{+**Exposure:** a+} CAS {+7.3.x server before+} 7.3.8.3 [-on 2026-09-08 — described-]{+whose login endpoint untrusted hosts can reach, whatever its configuration ([Apereo, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)), and for the December advisory a 7.3.x or 8.0.x server below 7.3.9 or 8.0.5 that acts+} as a [-drop-in replacement for standard deployments ([Apereo Community Blog, 2026-09-08](https://apereo.github.io/2026/09/08/vuln/)). No CVE identifier-]{+SAML2, OAuth+} or [-CVSS score-]{+OpenID Connect provider ([Apereo, 2026-12-04](https://apereo.github.io/2026/12/04/vuln/)). The September flaw+} has [-been published as-]{+no assigned CVE, which CrowdStrike says makes it harder for vulnerability scanners and patch management to detect or prioritize ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)).+}

{+**Detection:** process-creation telemetry for children+} of [-this writing — an unusual gap-]{+the Java CAS process, which CrowdStrike says to monitor, and, because it advises egress allowlists+} for [-an RCE-class disclosure. CERT-FR (ANSSI) independently carried-]{+CAS hosts, egress logs for connections+} the [-advisory-]{+server does not normally make,+} the [-same window, rating-]{+corporate proxy included ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)); also new keys in+} the [-risk "arbitrary remote code execution" (translated-]{+service account's authorized-keys file, password overwrites and unexpected ticket issuance in directory and CAS logs, and bursts of Kerberos service-ticket requests, which follow+} from [-French) ([CERT-FR, 2026-09-10](https://www.cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1150/)).-]{+the operator's steps. An update does not invalidate the keys, TOTP seeds and keytabs already taken, so a server exposed before updating needs that review as well.+}

{+**Defender takeaway:** update every CAS server to 7.3.9 or 8.0.5 now, check … (48 words, whole in the current state above) … TOTP secrets, keytabs and service credentials it could read if anything shows.+}
@@ -77 +110 @@ Apereo, the open-source project behind CAS (Central Authentication Service) —
[-Because Apereo's own language deliberately omits the vulnerable component, the authentication precondition and the trigger mechanism during the embargo window, this is patch-now guidance rather than a hunt-and-detect brief: organizations running CAS 7.3.x should upgrade to the fixed 7.3.8.3 release without waiting for the technical write-up Apereo says will follow once the grace window passes.-]{+## Update — 2026-12-10T05:01:51Z+}
@@ -79 +112 @@ Because Apereo's own language deliberately omits the vulnerable component, the a
[-**Defender takeaway:** CAS is commonly a single point-]{+CrowdStrike's report+} of [-failure for an institution's whole authentication surface, so a "you are affected if you simply run CAS" advisory on an RCE-class issue warrants-]{+2026-12-07 links three compromises of CAS servers between 2026-10-04 and 2026-10-09 to+} the [-same urgency-]{+September flaw+} as {+the likely entry point, in one of which the operator re-exploited the instance through+} a [-confirmed pre-auth flaw even before-]{+theme-resolution injection whose characteristics closely match+} the [-technical detail lands — patch to 7.3.8.3 now,-]{+September advisory,+} and [-treat the coming technical write-up as-]{+at a multinational insurer+} the [-trigger-]{+operator took around 9,000 TOTP seeds, Kerberos keytabs and SAML and OAuth signing keys ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)). CrowdStrike recommends updating+} to [-re-check-]{+release 7.3.8.3 or later, egress allowlists+} for [-any signs-]{+CAS instances, monitoring for anomalous child processes+} of[-prior exploitation once-] the [-specifics are known.-]{+Java CAS process, and suggests considering minimal containers with only the runtime dependencies required and disabling or restricting interpreters such as JShell and Python where not operationally required ([CrowdStrike, 2026-12-07](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)).+}
@@ -80,0 +114 @@ Because Apereo's own language deliberately omits the vulnerable component, the a
{+The 2026-09-08 advisory, as read on 2026-12-10, states the mechanism: a crafted … (87 words, whole in the current state above) … provider, with details withheld and fixes in 7.3.9 and 8.0.5 ([Apereo, 2026-12-04](https://apereo.github.io/2026/12/04/vuln/)).+}

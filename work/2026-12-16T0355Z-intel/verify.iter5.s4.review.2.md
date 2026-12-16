# review entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md against 29bd48b087c2e1f368deedca9c6a7c31cc1e1817 for 2026-12-16T0355Z-intel: current state and every change whole; collapsed: sources 5/5, evidence 3/4, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "HashiCorp CI compromise: bot accounts pushed secret-stealing workflows to 12 repositories, HCP Terraform suspended after unauthorized access"
    5  headline: "HashiCorp CI compromise: secret-stealing workflows in 12 repositories; HCP Terraform restored after unauthorized access"
    6  summary: >
    7    On 2026-12-05 two HashiCorp bot accounts pushed branches with secret-stealing GitHub Actions workflows to 12 hashicorp repositories; Aikido says credentials, apparently including release keys, left the CI of at least six repositories, while HashiCorp has found no evidence of a compromised signing key, unauthorized release signing or a compromised release.
    8    On 2026-12-09 HashiCorp suspended HCP Terraform after finding unauthorized access there; a small subset of customers was impacted and notified directly, and on 2026-12-15 it said it had restored the service, with auto-apply switched off on every workspace.
    9    HashiCorp advises pinning dependencies and pausing automated upgrades.
   10  discovered_at: "2026-12-10T04:51:22Z"
   11  updated_at: "2026-12-16T04:49:51Z"
   12  event_date: "2026-12-05"
   13  run_id: 2026-12-10T0355Z-intel
   14  priority: notable
   15  immediate_action: null
   16  tags: [supply-chain, cloud]
   17  regions: [global]
   18  sectors: [technology]
   19  entities: ["incident:hashicorp-ci-compromise-2026-12"]
   20  techniques: [T1195.002, T1078, T1552]
   21  affected_products: ["HCP Terraform", "HashiCorp Terraform", "HashiCorp Vault"]
   22  cves: []
   23  sources:
        … 5 sources record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 24-43
   44  closed_sources: []
   45  evidence:
        … 3 evidence record(s) unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, lines 46-54
   55    - quote: "We have fully restored service of HCP Terraform and customers can resume operations."
   56      publisher: "HashiCorp (bulletin HCSEC-2026-64)"
   57      source_url: "https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844"
   58  verification: multi-source
   59  sourcing_note: >
   60    HashiCorp's bulletin confirms the incident and its findings so far; the credential exposure and the attacker's technique are Aikido's and StepSecurity's reading of run logs and public events, and HashiCorp has not confirmed which credentials left.
   61  confidence: medium
   62  references: []
   63  deep_dive: false
   64  deep_dive_category: null
   65  org_triage: null
   66  classification:
   67    reliability: B
   68    credibility: 2
   69  watchlist_hit: false
   70  actions:
   71    - "Pin Terraform dependencies with dependency lock files, obtain Terraform providers through official channels such as the Terraform Registry, and avoid automated upgrades of Terraform, providers and other HashiCorp software until HashiCorp's investigation and security validation conclude."
   72    - "On every HCP Terraform Standard or Premium organization, export the audit trail through the Audit trails API back to 2026-11-26 before HashiCorp's extended retention ends on 2026-12-28, and re-enable auto-apply only after reviewing the workspaces it was switched off on."
   73  updates:
   74  … 2026-12-12T04:35:06Z update: HashiCorp added an update to its bulletin on 2026-12-11 saying a small subset of HCP Terraform customers was impacted by the unauthorized access and notified directly, with the service still suspended during security hardening; it does not say how many customers or what was reached.
   82  … 2026-12-15T04:37:10Z update: HashiCorp's 2026-12-14 bulletin update says it expected HCP Terraform back in service by 8 pm Eastern on 2026-12-14 and is adding a feature that requires customers to re-enable operations for their tenant.
   90    - at: "2026-12-16T04:49:51Z"
   91      run_id: 2026-12-16T0355Z-intel
   92      type: update
   93      summary: >
   94        HashiCorp's bulletin update of 2026-12-15 says HCP Terraform is fully restored with auto-apply
   95        switched off on every workspace, extends audit-log retention for Standard and Premium customers back
   96        to 2026-11-26 until 2026-12-28, and says it rotated the credentials and keys inside HCP Terraform.
   97      fields: [actions, body, evidence, headline, summary]
   98  migrated_from: null
   99  ---
  100  
  101  HashiCorp says it identified malicious activity involving its CI systems on 2026-12-05 ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). Aikido reports that on that day two HashiCorp bot accounts pushed branches with GitHub Actions workflows and Go tests that steal CI secrets and cloud identity tokens to 12 hashicorp repositories, among them Vault, Packer, the developer site and the AWS, Google, Azure and HCP Terraform providers ([Aikido Security, 2026-12-07](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk)). Run logs show credentials leaving the CI of at least six repositories; they appear to include release keys, credentials for the Signore signing service, an Artifactory token, a Terraform Registry sync token, several GitHub tokens and a Vercel token ([Aikido Security, 2026-12-07](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk)). StepSecurity writes that the attacker changed technique six times in about 80 minutes and, after a run was held, switched to payloads that contact no outside host ([StepSecurity, 2026-12-07](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline)).
  102  
  103  HashiCorp's updates of 2026-12-08 and 2026-12-15 say its investigation found no evidence that the Signore signing key was compromised or exfiltrated, no unauthorized successful release signing from 2026-12-04 to 2026-12-12, no evidence in its review of commits and merges to main and release branches that any published release was compromised, and no evidence of tampering in the official release channels ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). On 2026-12-09 it added that it identified unauthorized access within HCP Terraform and suspended the service, that self-managed Vault, Terraform, Packer, Boundary, Consul and Nomad are not affected by it, and that HashiCorp-maintained providers, including those for AWS, Azure and GCP, were verified for release integrity ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). Aikido notes that HashiCorp has not said how the attacker got into HCP Terraform or whether customer data such as secrets and state was accessed ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)).
  104  
  105  StepSecurity separately reports that on 2026-12-08 and 2026-12-09 three accounts with write access to Fivetran's Terraform provider pushed code that steals CI secrets, and found nothing that ties it to the HashiCorp attack ([StepSecurity, 2026-12-10](https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline)).
  106  
  107  **Exposure:** organizations on HCP Terraform: the service was suspended from 2026-12-09 and, by HashiCorp's update of 2026-12-15, is restored with auto-apply switched off on all runs and workspaces, which customers re-enable at their discretion; HashiCorp says a small subset of customers was impacted and notified them directly ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)), and its bulletin gives no count; Aikido noted as of its 2026-12-10 update that HashiCorp had not said whether customer data such as secrets and state was accessed ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)). HashiCorp reports that access and the CI compromise in one bulletin without saying whether they are connected ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)). HashiCorp's release checks cover only what it maintains: third-party, community and partner providers are outside them ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).
  108  
  109  **Detection:** review activity logs for the indicators HashiCorp published, and in your own GitHub organizations watch for commits from machine accounts whose author email does not match the organization's, which StepSecurity found on every attacker commit from the Vault bot ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844); [StepSecurity, 2026-12-07](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline)).
  110  
  111  **Defender takeaway:** pin Terraform and its providers with dependency lock files, use the Terraform Registry as the source and pause automated upgrades of HashiCorp software, as the bulletin advised on 2026-12-08 and, as of 2026-12-15, has not withdrawn; HCP Terraform users should look for a direct notice from HashiCorp, list the credentials held in variable sets and state so they can be rotated if access is confirmed, and export the audit trail before 2026-12-28 ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844); [Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)).
  112  
  113  ## Update — 2026-12-12T04:35:06Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 84 words, lines 113-116
  117  ## Update — 2026-12-15T04:37:10Z   … unchanged since 29bd48b087c2e1f368deedca9c6a7c31cc1e1817, 63 words, lines 117-120
  121  ## Update — 2026-12-16T04:49:51Z
  122  
  123  HashiCorp's update of 2026-12-15 (05:33 UTC) says HCP Terraform is fully restored and customers can resume operations, and that it turned off auto-apply on all runs and workspaces so that customers resume at their discretion; they have to log in and re-enable auto approve themselves ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). For Standard and Premium tier customers it extended audit-log retention to include data back to and including 2026-11-26; the extension expires on 2026-12-28, when the normal 14-day retention returns, and the logs are readable through the Audit trails API ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).
  124  
  125  Inside HCP Terraform it rotated all cloud access, internal service-to-service, source-control and internal cryptography credentials and keys, changed network segmentation and service trust policies, rebuilt the hosting and deployment infrastructure and removed all bots from the HashiCorp GitHub organization. The bulletin still does not say how the HCP Terraform environment was reached or how many customers were impacted ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 29bd48b087c2e1f368deedca9c6a7c31cc1e1817: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "HashiCorp CI compromise: bot accounts pushed secret-stealing workflows t
… "HashiCorp CI compromise: secret-stealing workflows in 12 repositories; HCP Terraform [-suspended-]{+restored+} after unauthorized access"
@@ -8 +8 @@ summary: >
… subset of customers was impacted and notified directly, and on [-2026-12-14-]{+2026-12-15+} it [-expected-]{+said it had restored+} the [-service back by 8 pm Eastern that day.-]{+service, with auto-apply switched off on every workspace.+}
@@ -11 +11 @@ discovered_at: "2026-12-10T04:51:22Z"
updated_at: [-"2026-12-15T04:37:10Z"-]{+"2026-12-16T04:49:51Z"+}
@@ -54,0 +55,3 @@ evidence:
  {+- quote: "We have fully restored service of HCP Terraform and customers can resume operations."+}
{+    publisher: "HashiCorp (bulletin HCSEC-2026-64)"+}
{+    source_url: "https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844"+}
@@ -68,0 +72 @@ actions:
  {+- "On every HCP Terraform Standard or Premium organization, export the audit … (41 words, whole in the current state above) … re-enable auto-apply only after reviewing the workspaces it was switched off on."+}
@@ -85,0 +90,8 @@ updates:
  {+- at: "2026-12-16T04:49:51Z"+}
{+    run_id: 2026-12-16T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      HashiCorp's bulletin update of 2026-12-15 says HCP Terraform is fully restored with auto-apply+}
{+      switched off on every workspace, extends audit-log retention for Standard and Premium customers back+}
{+      to 2026-11-26 until 2026-12-28, and says it rotated the credentials and keys inside HCP Terraform.+}
{+    fields: [actions, body, evidence, headline, summary]+}
@@ -91 +103 @@ HashiCorp says it identified malicious activity involving its CI systems on 2026
HashiCorp's [-update-]{+updates+} of 2026-12-08 [-says-]{+and 2026-12-15 say+} its investigation found no evidence that the Signore signing key … or exfiltrated, no unauthorized successful release signing from 2026-12-04 to [-2026-12-08 and-]{+2026-12-12,+} no [-integrity issue-]{+evidence+} in[-the Vault release binaries it checked, and that-] its [-assessment-]{+review+} of [-other credentials-]{+commits and merges to main+} and [-releases continues-]{+release branches that any published release was compromised, and no evidence of tampering in the official release channels+} ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). On 2026-12-09 it added that it identified unauthorized …
@@ -95 +107 @@ StepSecurity separately reports that on 2026-12-08 and 2026-12-09 three accounts
**Exposure:** organizations on HCP Terraform: the service was suspended from [-2026-12-09,-]{+2026-12-09 and, by+} HashiCorp's[-last bulletin-] update[-(2026-12-14) expected it back by 8 pm Eastern that day and, as-] of 2026-12-15, [-no later confirmation appears,-]{+is restored+} with [-a feature that will require-]{+auto-apply switched off on all runs and workspaces, which+} customers[-to-] re-enable [-operations for-]{+at+} their [-tenant;-]{+discretion;+} HashiCorp says a small subset of customers was impacted and … bulletin without saying whether they are connected ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)). [-Organizations that build with HashiCorp tools or-]{+HashiCorp's release checks cover only what it maintains: third-party, community and partner+} providers [-may be exposed if the assessment HashiCorp has not finished finds further credentials, releases or distribution processes affected-]{+are outside them+} ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).
@@ -99 +111 @@ StepSecurity separately reports that on 2026-12-08 and 2026-12-09 three accounts
… Registry as the source and pause automated upgrades of HashiCorp [-software while-]{+software, as+} the [-investigation continues,-]{+bulletin advised on 2026-12-08 and,+} as [-HashiCorp advises;-]{+of 2026-12-15, has not withdrawn;+} HCP Terraform users should look for a direct notice from [-HashiCorp and-]{+HashiCorp,+} list the credentials held in variable sets and state so they can be rotated if access is [-confirmed-]{+confirmed, and export the audit trail before 2026-12-28+} ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844); [Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)).
@@ -107,0 +120,6 @@ HashiCorp updated its bulletin on 2026-12-14 (19:31 UTC): it is preparing HCP Te

{+## Update — 2026-12-16T04:49:51Z+}

{+HashiCorp's update of 2026-12-15 (05:33 UTC) says HCP Terraform is fully restored … (88 words, whole in the current state above) … and the logs are readable through the Audit trails API ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).+}

{+Inside HCP Terraform it rotated all cloud access, internal service-to-service, source-control and … (60 words, whole in the current state above) … Terraform environment was reached or how many customers were impacted ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).+}

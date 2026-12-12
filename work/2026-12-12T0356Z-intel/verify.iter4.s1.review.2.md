# review entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md against 37e38e9f6147e0d4d08e370f5a5f0f284444823e for 2026-12-12T0356Z-intel: current state and every change whole; collapsed: sources 5/5, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "HashiCorp CI compromise: bot accounts pushed secret-stealing workflows to 12 repositories, HCP Terraform suspended after unauthorized access"
    5  headline: "HashiCorp CI compromise: secret-stealing workflows in 12 repositories; HCP Terraform suspended after unauthorized access"
    6  summary: >
    7    On 2026-12-05 two HashiCorp bot accounts pushed branches with secret-stealing GitHub Actions workflows to 12 hashicorp repositories; Aikido says run logs show credentials, apparently including release keys, left the CI of at least six repositories, while HashiCorp has found no evidence of a compromised signing key, an unauthorized release signing or a compromised release.
    8    On 2026-12-09 HashiCorp suspended HCP Terraform after finding unauthorized access there; on 2026-12-11 it said a small subset of customers was impacted and notified directly, and the service was still suspended as of that update.
    9    HashiCorp advises pinning dependencies and pausing automated upgrades.
   10  discovered_at: "2026-12-10T04:51:22Z"
   11  updated_at: "2026-12-12T04:35:06Z"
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
        … 5 sources record(s) unchanged since 37e38e9f6147e0d4d08e370f5a5f0f284444823e, lines 24-43
   44  closed_sources: []
   45  evidence:
        … 1 evidence record(s) unchanged since 37e38e9f6147e0d4d08e370f5a5f0f284444823e, lines 46-48
   49    - quote: "A small subset of customers have been impacted, and we have notified those customers directly."
   50      publisher: "HashiCorp"
   51      source_url: "https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844"
        … 1 evidence record(s) unchanged since 37e38e9f6147e0d4d08e370f5a5f0f284444823e, lines 52-54
   55  verification: multi-source
   56  sourcing_note: >
   57    HashiCorp's bulletin confirms the incident and its findings so far; the credential exposure and the attacker's technique are Aikido's and StepSecurity's reading of run logs and public events, and HashiCorp has not confirmed which credentials left.
   58  confidence: medium
   59  references: []
   60  deep_dive: false
   61  deep_dive_category: null
   62  org_triage: null
   63  classification:
   64    reliability: B
   65    credibility: 2
   66  watchlist_hit: false
   67  actions:
   68    - "Pin Terraform dependencies with dependency lock files, obtain Terraform providers through official channels such as the Terraform Registry, and avoid automated upgrades of Terraform, providers and other HashiCorp software until HashiCorp's investigation and security validation conclude."
   69  updates:
   70    - at: "2026-12-12T04:35:06Z"
   71      run_id: 2026-12-12T0356Z-intel
   72      type: update
   73      summary: >
   74        HashiCorp added an update to its bulletin on 2026-12-11 saying a small subset of HCP Terraform
   75        customers was impacted by the unauthorized access and notified directly, with the service still
   76        suspended during security hardening; it does not say how many customers or what was reached.
   77      fields: [summary, evidence, body]
   78  migrated_from: null
   79  ---
   80  
   81  HashiCorp says it identified malicious activity involving its CI systems on 2026-12-05 ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). Aikido reports that on that day two HashiCorp bot accounts pushed branches with GitHub Actions workflows and Go tests that steal CI secrets and cloud identity tokens to 12 hashicorp repositories, among them Vault, Packer, the developer site and the AWS, Google, Azure and HCP Terraform providers ([Aikido Security, 2026-12-07](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk)). Run logs show credentials leaving the CI of at least six repositories; they appear to include release keys, credentials for the Signore signing service, an Artifactory token, a Terraform Registry sync token, several GitHub tokens and a Vercel token ([Aikido Security, 2026-12-07](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk)). StepSecurity writes that the attacker changed technique six times in about 80 minutes and, after a run was held, switched to payloads that contact no outside host ([StepSecurity, 2026-12-07](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline)).
   82  
   83  HashiCorp's update of 2026-12-08 says its investigation found no evidence that the Signore signing key was compromised or exfiltrated, no unauthorized successful release signing from 2026-12-04 to 2026-12-08 and no integrity issue in the Vault release binaries it checked, and that its assessment of other credentials and releases continues ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). On 2026-12-09 it added that it identified unauthorized access within HCP Terraform and suspended the service, that self-managed Vault, Terraform, Packer, Boundary, Consul and Nomad are not affected by it, and that HashiCorp-maintained providers, including those for AWS, Azure and GCP, were verified for release integrity ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). Aikido notes that HashiCorp has not said how the attacker got into HCP Terraform or whether customer data such as secrets and state was accessed ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)).
   84  
   85  StepSecurity separately reports that on 2026-12-08 and 2026-12-09 three accounts with write access to Fivetran's Terraform provider pushed code that steals CI secrets, and found nothing that ties it to the HashiCorp attack ([StepSecurity, 2026-12-10](https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline)).
   86  
   87  **Exposure:** organizations on HCP Terraform: the service was still suspended as of 2026-12-11, HashiCorp says a small subset of customers was impacted and notified them directly ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)), and its bulletin gives no count; Aikido noted as of its 2026-12-10 update that HashiCorp had not said whether customer data such as secrets and state was accessed ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)). HashiCorp reports that access and the CI compromise in one bulletin without saying whether they are connected ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)). Organizations that build with HashiCorp tools or providers may be exposed if the assessment HashiCorp has not finished finds further credentials, releases or distribution processes affected ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).
   88  
   89  **Detection:** review activity logs for the indicators HashiCorp published, and in your own GitHub organizations watch for commits from machine accounts whose author email does not match the organization's, which StepSecurity found on every attacker commit from the Vault bot ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844); [StepSecurity, 2026-12-07](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline)).
   90  
   91  **Defender takeaway:** pin Terraform and its providers with dependency lock files, use the Terraform Registry as the source and pause automated upgrades of HashiCorp software while the investigation continues, as HashiCorp advises; HCP Terraform users should look for a direct notice from HashiCorp and list the credentials held in variable sets and state so they can be rotated if access is confirmed ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844); [Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)).
   92  
   93  ## Update — 2026-12-12T04:35:06Z
   94  
   95  HashiCorp added an update to its bulletin on 2026-12-11 (18:25 UTC) saying that a small subset of customers have been impacted by the unauthorized access in the HCP Terraform environment and that it has notified those customers directly ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). HCP Terraform services continue to be suspended during security hardening in preparation for restoration, and the investigation is ongoing ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). The update does not say how many customers were impacted, what data or credentials the access reached or how it happened ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 37e38e9f6147e0d4d08e370f5a5f0f284444823e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -8 +8,2 @@ summary: >
  On 2026-12-09 HashiCorp suspended HCP Terraform after finding unauthorized access [-there,-]{+there; on 2026-12-11 it said a small subset of customers was impacted+} and {+notified directly, and the service was still suspended as of that update.+}
{+  HashiCorp+} advises pinning dependencies and pausing automated upgrades.
@@ -10 +11 @@ discovered_at: "2026-12-10T04:51:22Z"
updated_at: [-null-]{+"2026-12-12T04:35:06Z"+}
@@ -47,0 +49,3 @@ evidence:
  {+- quote: "A small subset of customers have been impacted, and we have notified those customers directly."+}
{+    publisher: "HashiCorp"+}
{+    source_url: "https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844"+}
@@ -65 +69,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-12T04:35:06Z"+}
{+    run_id: 2026-12-12T0356Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      HashiCorp added an update to its bulletin on 2026-12-11 saying a small subset of HCP Terraform+}
{+      customers was impacted by the unauthorized access and notified directly, with the service still+}
{+      suspended during security hardening; it does not say how many customers or what was reached.+}
{+    fields: [summary, evidence, body]+}
@@ -75 +87 @@ StepSecurity separately reports that on 2026-12-08 and 2026-12-09 three accounts
**Exposure:** organizations on HCP [-Terraform have the open question:-]{+Terraform:+} the service [-is-]{+was still+} suspended {+as of 2026-12-11, HashiCorp says a small subset of customers was impacted+} and {+notified them directly ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)), and its bulletin gives no count; Aikido noted as of its 2026-12-10 update that+} HashiCorp [-has-]{+had+} not said whether [-workspace variables or-]{+customer data such as secrets and+} state [-were read-]{+was accessed+} ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)). HashiCorp reports that access and the CI …
@@ -79 +91,5 @@ StepSecurity separately reports that on 2026-12-08 and 2026-12-09 three accounts
… the investigation continues, as HashiCorp advises; HCP Terraform users should {+look for a direct notice from HashiCorp and+} list the credentials held in variable sets and state so they can be rotated if [-HashiCorp confirms they were accessed-]{+access is confirmed+} ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844); [Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)).

{+## Update — 2026-12-12T04:35:06Z+}

{+HashiCorp added an update to its bulletin on 2026-12-11 (18:25 UTC) saying … (84 words, whole in the current state above) … data or credentials the access reached or how it happened ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).+}

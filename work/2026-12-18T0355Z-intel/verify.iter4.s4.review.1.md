# review entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md against a34395d0dccc3a5acd60aab2b8928286e7ff39fe for 2026-12-18T0355Z-intel: current state and every change whole; collapsed: sources 4/4, evidence 2/4, updates 3/4, sections 3/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "HashiCorp CI compromise: bot accounts pushed secret-stealing workflows to 12 repositories, HCP Terraform suspended over potential customer API-token misuse"
    5  headline: "HashiCorp CI compromise: no customer-data access through a platform compromise found, but API tokens possibly misused"
    6  summary: >
    7    On 2026-12-05 two HashiCorp bot accounts pushed secret-stealing GitHub Actions workflows to 12 repositories; Aikido says credentials, apparently including release keys, left the CI of at least six, while HashiCorp has found no evidence of a compromised signing key or release. HashiCorp suspended HCP Terraform on 2026-12-09 and said on 2026-12-15 it had restored it; on 2026-12-17 it said it found no evidence customer data was accessed through a compromise of the platform, but reported potential malicious use of customer API tokens in a small subset of organizations. As of 2026-12-17 its advice to pin dependencies has not been withdrawn.
    8  discovered_at: "2026-12-10T04:51:22Z"
    9  updated_at: "2026-12-18T04:44:26Z"
   10  event_date: "2026-12-05"
   11  run_id: 2026-12-10T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [supply-chain, cloud]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["incident:hashicorp-ci-compromise-2026-12"]
   18  techniques: [T1195.002, T1078, T1552]
   19  affected_products: ["HCP Terraform", "HashiCorp Terraform", "HashiCorp Vault"]
   20  cves: []
   21  sources:
        … 4 sources record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 22-37
   38  closed_sources: []
   39  evidence:
   40    - quote: "We have found no evidence that customer data within the HCP Terraform platform was accessed through a compromise of the platform or its cryptographic systems."
   41      publisher: "HashiCorp"
   42      source_url: "https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844"
   43    - quote: "During our investigation, we also identified potential malicious use of customer API tokens within a small subset of HCP Terraform customer organizations."
   44      publisher: "HashiCorp"
   45      source_url: "https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844"
        … 2 evidence record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 46-51
   52  verification: multi-source
   53  sourcing_note: >
   54    HashiCorp's bulletin confirms the incident and the exposure of internal automation credentials, and states its own conclusions on the HCP Terraform review, which no independent check confirms. Which credentials left, including the apparent release keys, and the attacker's technique are Aikido's and StepSecurity's reading of run logs and public events.
   55  confidence: medium
   56  references: []
   57  deep_dive: false
   58  deep_dive_category: null
   59  org_triage: null
   60  classification:
   61    reliability: B
   62    credibility: 2
   63  watchlist_hit: false
   64  actions:
   65    - "Pin Terraform dependencies with dependency lock files, obtain Terraform providers through official channels such as the Terraform Registry, and avoid automated upgrades of Terraform, providers and other HashiCorp software until HashiCorp's investigation and security validation conclude."
   66    - "On every HCP Terraform Standard or Premium organization, export the audit trail through the Audit trails API back to 2026-11-26 before HashiCorp's extended retention ends on 2026-12-28, review it for API-token activity you cannot account for, because HashiCorp reports potential misuse of customer API tokens, and rotate the tokens it does not explain, and re-enable auto-apply only after reviewing the workspaces it was switched off on."
   67  updates:
   68  … 2026-12-12T04:35:06Z update: HashiCorp added an update to its bulletin on 2026-12-11 saying a small subset of HCP Terraform customers was impacted by the unauthorized access and notified directly, with the service still suspended during security hardening; it does not say how many customers or what was reached.
   76  … 2026-12-15T04:37:10Z update: HashiCorp's 2026-12-14 bulletin update says it expected HCP Terraform back in service by 8 pm Eastern on 2026-12-14 and is adding a feature that requires customers to re-enable operations for their tenant.
   84  … 2026-12-16T04:49:51Z update: HashiCorp's bulletin update of 2026-12-15 says HCP Terraform is fully restored with auto-apply switched off on every workspace, extends audit-log retention for Standard and Premium customers back to 2026-11-26 until 2026-12-28, and says it rotated the credentials and keys inside HCP Terraform.
   92    - at: "2026-12-18T04:44:26Z"
   93      run_id: 2026-12-18T0355Z-intel
   94      type: update
   95      summary: >
   96        HashiCorp's 2026-12-17 bulletin update closes its review of customer-data access in HCP Terraform:
   97        no evidence that customer data was accessed through a compromise of the platform, but potential
   98        malicious use of customer API tokens in a small subset of customer organizations, which it notified.
   99        HashiCorp says it suspended the service because it initially could not rule out a link to the CI
  100        compromise.
  101      fields: [actions, body, evidence, headline, sources, sourcing_note, summary, title]
  102  migrated_from: null
  103  ---
  104  
  105  HashiCorp says it identified malicious activity involving its CI systems on 2026-12-05 ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). Aikido reports that on that day two HashiCorp bot accounts pushed branches with GitHub Actions workflows and Go tests that steal CI secrets and cloud identity tokens to 12 hashicorp repositories, among them Vault, Packer, the developer site and the AWS, Google, Azure and HCP Terraform providers ([Aikido Security, 2026-12-07](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk)). Run logs show credentials leaving the CI of at least six repositories; they appear to include release keys, credentials for the Signore signing service, an Artifactory token, a Terraform Registry sync token, several GitHub tokens and a Vercel token ([Aikido Security, 2026-12-07](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk)). StepSecurity writes that the attacker changed technique six times in about 80 minutes and, after a run was held, switched to payloads that contact no outside host ([StepSecurity, 2026-12-07](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline)).
  106  
  107  HashiCorp's updates of 2026-12-08 and 2026-12-15 say its investigation found no evidence that the Signore signing key was compromised or exfiltrated, no unauthorized successful release signing from 2026-12-04 to 2026-12-12, no evidence in its review of commits and merges to main and release branches that any published release was compromised, and no evidence of tampering in the official release channels ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). On 2026-12-09 it added that it identified unauthorized access within HCP Terraform and suspended the service, that self-managed Vault, Terraform, Packer, Boundary, Consul and Nomad are not affected by it, and that HashiCorp-maintained providers, including those for AWS, Azure and GCP, were verified for release integrity ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). Its update of 2026-12-17 closes its review of customer-data access in HCP Terraform: no evidence that customer data was accessed through a compromise of the platform or its cryptographic systems, and the customer API tokens it suspects were misused were used within their existing permissions ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).
  108  
  109  StepSecurity separately reports that on 2026-12-08 and 2026-12-09 three accounts with write access to Fivetran's Terraform provider pushed code that steals CI secrets, and found nothing that ties it to the HashiCorp attack ([StepSecurity, 2026-12-10](https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline)).
  110  
  111  **Exposure:** organizations on HCP Terraform: the service was suspended from 2026-12-09 and, by HashiCorp's update of 2026-12-15, is restored with auto-apply switched off on all runs and workspaces, which customers re-enable at their discretion; HashiCorp says potential malicious use of customer API tokens occurred in a small subset of customer organizations, which it notified so they could investigate their own token use, and its bulletin gives no count ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). HashiCorp's release checks cover only what it maintains: third-party, community and partner providers are outside them ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).
  112  
  113  **Detection:** review activity logs for the indicators HashiCorp published, and in your own GitHub organizations watch for commits from machine accounts whose author email does not match the organization's, which StepSecurity found on every attacker commit from the Vault bot ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844); [StepSecurity, 2026-12-07](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline)).
  114  
  115  **Defender takeaway:** pin Terraform and its providers with dependency lock files, use the Terraform Registry as the source and pause automated upgrades of HashiCorp software, as the bulletin advised on 2026-12-08 and, as of 2026-12-17, has not withdrawn; HCP Terraform users should look for a direct notice from HashiCorp and, because it reports potential misuse of customer API tokens, review the audit trail for API-token activity they cannot account for, rotate the tokens it does not explain and export the audit trail before 2026-12-28 ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).
  116  
  117  ## Update — 2026-12-12T04:35:06Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 84 words, lines 117-120
  121  ## Update — 2026-12-15T04:37:10Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 63 words, lines 121-124
  125  ## Update — 2026-12-16T04:49:51Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 148 words, lines 125-130
  131  ## Update — 2026-12-18T04:44:26Z
  132  
  133  HashiCorp updated bulletin HCSEC-2026-64 on 2026-12-17 (20:22 UTC) with the end of its investigation into customer-data access in HCP Terraform: it found no evidence that customer data within HCP Terraform was accessed through a compromise of the platform or its cryptographic systems ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). It now describes two attack paths over overlapping periods: the malicious activity in its internal CI systems detected on 2026-12-05, which exposed internal automation credentials, and potential malicious use of customer API tokens within a small subset of HCP Terraform customer organizations, which it notified so they could investigate their own use of those tokens ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).
  134  
  135  HashiCorp says it suspended the service because it initially could not rule out a connection between the two, and has concluded that the tokens were used within the scope of their existing permissions; it adds that HCP Terraform does not store customer API tokens, only one-way HMAC-SHA512 hashes of them ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). The bulletin gives no count of organizations and does not say where the tokens came from ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain a34395d0dccc3a5acd60aab2b8928286e7ff39fe: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: incident
… accounts pushed secret-stealing workflows to 12 repositories, HCP Terraform suspended [-after unauthorized access"-]{+over potential customer API-token misuse"+}
headline: "HashiCorp CI compromise: [-secret-stealing workflows in 12 repositories; HCP Terraform restored after unauthorized access"-]{+no customer-data access through a platform compromise found, but API tokens possibly misused"+}
@@ -7,3 +7 @@ summary: >
  On 2026-12-05 two HashiCorp bot accounts pushed[-branches with-] secret-stealing GitHub Actions workflows to 12[-hashicorp-] repositories; Aikido says credentials, apparently including release keys, left the CI of at least [-six repositories,-]{+six,+} while HashiCorp has found no evidence of a compromised signing [-key, unauthorized release signing-]{+key+} or[-a compromised-] release.[-On 2026-12-09-] HashiCorp suspended HCP Terraform [-after finding unauthorized access; a small subset of customers was impacted and notified,-]{+on 2026-12-09+} and {+said+} on 2026-12-15[-said-] it had restored [-the service, with auto-apply off on every workspace.-]
[-  HashiCorp advised-]{+it;+} on [-2026-12-08 pinning-]{+2026-12-17 it said it found no evidence customer data was accessed through a compromise of the platform, but reported potential malicious use of customer API tokens in a small subset of organizations. As of 2026-12-17 its advice to pin+} dependencies[-and pausing automated upgrades, and-] has not [-withdrawn that.-]{+been withdrawn.+}
@@ -11 +9 @@ discovered_at: "2026-12-10T04:51:22Z"
updated_at: [-"2026-12-16T04:49:51Z"-]{+"2026-12-18T04:44:26Z"+}
@@ -36,4 +33,0 @@ sources:
[-  - url: "https://www.aikido.dev/blog/hcp-terraform-unauthorized-access"-]
[-    publisher: "Aikido Security"-]
[-    date: "2026-12-09"-]
[-    role: corroborating-]
@@ -46 +40 @@ evidence:
  - quote: [-"HashiCorp has identified unauthorized access-]{+"We have found no evidence that customer data+} within the HCP Terraform [-environment (previously known as Terraform Cloud, Terraform SaaS)."-]{+platform was accessed through a compromise of the platform or its cryptographic systems."+}
@@ -49 +43 @@ evidence:
  - quote: [-"A-]{+"During our investigation, we also identified potential malicious use of customer API tokens within a+} small subset of [-customers have been impacted, and we have notified those customers directly."-]{+HCP Terraform customer organizations."+}
@@ -60 +54 @@ sourcing_note: >
  HashiCorp's bulletin confirms the incident and[-its findings so far;-] the[-credential-] exposure {+of internal automation credentials, and states its own conclusions on the HCP Terraform review, which no independent check confirms. Which credentials left, including the apparent release keys,+} and the attacker's technique are Aikido's and StepSecurity's reading of run logs and public [-events, and HashiCorp has not confirmed which credentials left.-]{+events.+}
@@ -72 +66 @@ actions:
… back to 2026-11-26 before HashiCorp's extended retention ends on 2026-12-28, {+review it for API-token activity you cannot account for, because HashiCorp reports potential misuse of customer API tokens, and rotate the tokens it does not explain,+} and re-enable auto-apply only after reviewing the workspaces it was …
@@ -97,0 +92,10 @@ updates:
  {+- at: "2026-12-18T04:44:26Z"+}
{+    run_id: 2026-12-18T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      HashiCorp's 2026-12-17 bulletin update closes its review of customer-data access in HCP Terraform:+}
{+      no evidence that customer data was accessed through a compromise of the platform, but potential+}
{+      malicious use of customer API tokens in a small subset of customer organizations, which it notified.+}
{+      HashiCorp says it suspended the service because it initially could not rule out a link to the CI+}
{+      compromise.+}
{+    fields: [actions, body, evidence, headline, sources, sourcing_note, summary, title]+}
@@ -103 +107 @@ HashiCorp says it identified malicious activity involving its CI systems on 2026
… Azure and GCP, were verified for release integrity ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). [-Aikido notes that HashiCorp has not said how the attacker got into-]{+Its update of 2026-12-17 closes its review of customer-data access in+} HCP [-Terraform or whether-]{+Terraform: no evidence that+} customer data[-such as secrets and state-] was accessed [-([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)).-]{+through a compromise of the platform or its cryptographic systems, and the customer API tokens it suspects were misused were used within their existing permissions ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).+}
@@ -107 +111 @@ StepSecurity separately reports that on 2026-12-08 and 2026-12-09 three accounts
… and workspaces, which customers re-enable at their discretion; HashiCorp says {+potential malicious use of customer API tokens occurred in+} a small subset of [-customers was impacted and-]{+customer organizations, which it+} notified [-them directly ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)),-]{+so they could investigate their own token use,+} and its bulletin gives no [-count; Aikido noted as of its 2026-12-10 update that HashiCorp had not said whether customer data such as secrets and state was accessed ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)). HashiCorp reports that access and the CI compromise in one bulletin without saying whether they are connected ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)).-]{+count ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).+} HashiCorp's release checks cover only what it maintains: third-party, community …
@@ -111 +115 @@ StepSecurity separately reports that on 2026-12-08 and 2026-12-09 three accounts
… software, as the bulletin advised on 2026-12-08 and, as of [-2026-12-15,-]{+2026-12-17,+} has not withdrawn; HCP Terraform users should look for a direct notice from [-HashiCorp, list-]{+HashiCorp and, because it reports potential misuse of customer API tokens, review+} the [-credentials held in variable sets and state so-]{+audit trail for API-token activity+} they [-can be rotated if access is confirmed,-]{+cannot account for, rotate the tokens it does not explain+} and export the audit trail before 2026-12-28 ([HashiCorp, [-2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844); [Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)).-]{+2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).+}
@@ -125,0 +130,6 @@ Inside HCP Terraform it rotated all cloud access, internal service-to-service, s

{+## Update — 2026-12-18T04:44:26Z+}

{+HashiCorp updated bulletin HCSEC-2026-64 on 2026-12-17 (20:22 UTC) with the end of … (101 words, whole in the current state above) … so they could investigate their own use of those tokens ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).+}

{+HashiCorp says it suspended the service because it initially could not rule … (70 words, whole in the current state above) … organizations and does not say where the tokens came from ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).+}

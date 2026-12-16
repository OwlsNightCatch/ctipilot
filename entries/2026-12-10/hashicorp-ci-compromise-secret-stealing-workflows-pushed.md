---
schema: 1
kind: incident
title: "HashiCorp CI compromise: bot accounts pushed secret-stealing workflows to 12 repositories, HCP Terraform suspended after unauthorized access"
headline: "HashiCorp CI compromise: secret-stealing workflows in 12 repositories; HCP Terraform restored after unauthorized access"
summary: >
  On 2026-12-05 two HashiCorp bot accounts pushed branches with secret-stealing GitHub Actions workflows to 12 hashicorp repositories; Aikido says credentials, apparently including release keys, left the CI of at least six repositories, while HashiCorp has found no evidence of a compromised signing key, unauthorized release signing or a compromised release.
  On 2026-12-09 HashiCorp suspended HCP Terraform after finding unauthorized access; a small subset of customers was impacted and notified, and on 2026-12-15 said it had restored the service, with auto-apply off on every workspace.
  HashiCorp advised on 2026-12-08 pinning dependencies and pausing automated upgrades, and has not withdrawn that.
discovered_at: "2026-12-10T04:51:22Z"
updated_at: "2026-12-16T04:49:51Z"
event_date: "2026-12-05"
run_id: 2026-12-10T0355Z-intel
priority: notable
immediate_action: null
tags: [supply-chain, cloud]
regions: [global]
sectors: [technology]
entities: ["incident:hashicorp-ci-compromise-2026-12"]
techniques: [T1195.002, T1078, T1552]
affected_products: ["HCP Terraform", "HashiCorp Terraform", "HashiCorp Vault"]
cves: []
sources:
  - url: "https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844"
    publisher: "HashiCorp (bulletin HCSEC-2026-64)"
    date: "2026-12-07"
    role: primary
  - url: "https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk"
    publisher: "Aikido Security"
    date: "2026-12-07"
    role: corroborating
  - url: "https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline"
    publisher: "StepSecurity"
    date: "2026-12-07"
    role: corroborating
  - url: "https://www.aikido.dev/blog/hcp-terraform-unauthorized-access"
    publisher: "Aikido Security"
    date: "2026-12-09"
    role: corroborating
  - url: "https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline"
    publisher: "StepSecurity"
    date: "2026-12-10"
    role: corroborating
closed_sources: []
evidence:
  - quote: "HashiCorp has identified unauthorized access within the HCP Terraform environment (previously known as Terraform Cloud, Terraform SaaS)."
    publisher: "HashiCorp"
    source_url: "https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844"
  - quote: "A small subset of customers have been impacted, and we have notified those customers directly."
    publisher: "HashiCorp"
    source_url: "https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844"
  - quote: "Exposed credentials appear to include HashiCorp's release keys and the credentials for Signore, its signing service, along with an Artifactory token, a Terraform Registry sync token and several GitHub tokens."
    publisher: "Aikido Security"
    source_url: "https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk"
  - quote: "We have fully restored service of HCP Terraform and customers can resume operations."
    publisher: "HashiCorp (bulletin HCSEC-2026-64)"
    source_url: "https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844"
verification: multi-source
sourcing_note: >
  HashiCorp's bulletin confirms the incident and its findings so far; the credential exposure and the attacker's technique are Aikido's and StepSecurity's reading of run logs and public events, and HashiCorp has not confirmed which credentials left.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Pin Terraform dependencies with dependency lock files, obtain Terraform providers through official channels such as the Terraform Registry, and avoid automated upgrades of Terraform, providers and other HashiCorp software until HashiCorp's investigation and security validation conclude."
  - "On every HCP Terraform Standard or Premium organization, export the audit trail through the Audit trails API back to 2026-11-26 before HashiCorp's extended retention ends on 2026-12-28, and re-enable auto-apply only after reviewing the workspaces it was switched off on."
updates:
  - at: "2026-12-12T04:35:06Z"
    run_id: 2026-12-12T0356Z-intel
    type: update
    summary: >
      HashiCorp added an update to its bulletin on 2026-12-11 saying a small subset of HCP Terraform
      customers was impacted by the unauthorized access and notified directly, with the service still
      suspended during security hardening; it does not say how many customers or what was reached.
    fields: [summary, evidence, body]
  - at: "2026-12-15T04:37:10Z"
    run_id: 2026-12-15T0355Z-intel
    type: update
    summary: >
      HashiCorp's 2026-12-14 bulletin update says it expected HCP Terraform back in service by 8 pm
      Eastern on 2026-12-14 and is adding a feature that requires customers to re-enable operations for
      their tenant.
    fields: [body, summary]
  - at: "2026-12-16T04:49:51Z"
    run_id: 2026-12-16T0355Z-intel
    type: update
    summary: >
      HashiCorp's bulletin update of 2026-12-15 says HCP Terraform is fully restored with auto-apply
      switched off on every workspace, extends audit-log retention for Standard and Premium customers back
      to 2026-11-26 until 2026-12-28, and says it rotated the credentials and keys inside HCP Terraform.
    fields: [actions, body, evidence, headline, summary]
migrated_from: null
---

HashiCorp says it identified malicious activity involving its CI systems on 2026-12-05 ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). Aikido reports that on that day two HashiCorp bot accounts pushed branches with GitHub Actions workflows and Go tests that steal CI secrets and cloud identity tokens to 12 hashicorp repositories, among them Vault, Packer, the developer site and the AWS, Google, Azure and HCP Terraform providers ([Aikido Security, 2026-12-07](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk)). Run logs show credentials leaving the CI of at least six repositories; they appear to include release keys, credentials for the Signore signing service, an Artifactory token, a Terraform Registry sync token, several GitHub tokens and a Vercel token ([Aikido Security, 2026-12-07](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk)). StepSecurity writes that the attacker changed technique six times in about 80 minutes and, after a run was held, switched to payloads that contact no outside host ([StepSecurity, 2026-12-07](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline)).

HashiCorp's updates of 2026-12-08 and 2026-12-15 say its investigation found no evidence that the Signore signing key was compromised or exfiltrated, no unauthorized successful release signing from 2026-12-04 to 2026-12-12, no evidence in its review of commits and merges to main and release branches that any published release was compromised, and no evidence of tampering in the official release channels ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). On 2026-12-09 it added that it identified unauthorized access within HCP Terraform and suspended the service, that self-managed Vault, Terraform, Packer, Boundary, Consul and Nomad are not affected by it, and that HashiCorp-maintained providers, including those for AWS, Azure and GCP, were verified for release integrity ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). Aikido notes that HashiCorp has not said how the attacker got into HCP Terraform or whether customer data such as secrets and state was accessed ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)).

StepSecurity separately reports that on 2026-12-08 and 2026-12-09 three accounts with write access to Fivetran's Terraform provider pushed code that steals CI secrets, and found nothing that ties it to the HashiCorp attack ([StepSecurity, 2026-12-10](https://www.stepsecurity.io/blog/fivetran-ci-secret-theft-timeline)).

**Exposure:** organizations on HCP Terraform: the service was suspended from 2026-12-09 and, by HashiCorp's update of 2026-12-15, is restored with auto-apply switched off on all runs and workspaces, which customers re-enable at their discretion; HashiCorp says a small subset of customers was impacted and notified them directly ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)), and its bulletin gives no count; Aikido noted as of its 2026-12-10 update that HashiCorp had not said whether customer data such as secrets and state was accessed ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)). HashiCorp reports that access and the CI compromise in one bulletin without saying whether they are connected ([Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)). HashiCorp's release checks cover only what it maintains: third-party, community and partner providers are outside them ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).

**Detection:** review activity logs for the indicators HashiCorp published, and in your own GitHub organizations watch for commits from machine accounts whose author email does not match the organization's, which StepSecurity found on every attacker commit from the Vault bot ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844); [StepSecurity, 2026-12-07](https://www.stepsecurity.io/blog/hashicorp-ci-bot-compromise-timeline)).

**Defender takeaway:** pin Terraform and its providers with dependency lock files, use the Terraform Registry as the source and pause automated upgrades of HashiCorp software, as the bulletin advised on 2026-12-08 and, as of 2026-12-15, has not withdrawn; HCP Terraform users should look for a direct notice from HashiCorp, list the credentials held in variable sets and state so they can be rotated if access is confirmed, and export the audit trail before 2026-12-28 ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844); [Aikido Security, 2026-12-09](https://www.aikido.dev/blog/hcp-terraform-unauthorized-access)).

## Update — 2026-12-12T04:35:06Z

HashiCorp added an update to its bulletin on 2026-12-11 (18:25 UTC) saying that a small subset of customers have been impacted by the unauthorized access in the HCP Terraform environment and that it has notified those customers directly ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). HCP Terraform services continue to be suspended during security hardening in preparation for restoration, and the investigation is ongoing ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). The update does not say how many customers were impacted, what data or credentials the access reached or how it happened ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).

## Update — 2026-12-15T04:37:10Z

HashiCorp updated its bulletin on 2026-12-14 (19:31 UTC): it is preparing HCP Terraform service restoration and expects return to service by 8 pm Eastern / 5 pm Pacific on Monday 2026-12-14 ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). Following the suspension, it is implementing a feature that will require customers to re-enable operations for their tenant, and lets them resume operations at their discretion and control ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).

## Update — 2026-12-16T04:49:51Z

HashiCorp's update of 2026-12-15 (05:33 UTC) says HCP Terraform is fully restored and customers can resume operations, and that it turned off auto-apply on all runs and workspaces so that customers resume at their discretion; they have to log in and re-enable auto approve themselves ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)). For Standard and Premium tier customers it extended audit-log retention to include data back to and including 2026-11-26; the extension expires on 2026-12-28, when the normal 14-day retention returns, and the logs are readable through the Audit trails API ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).

Inside HCP Terraform it rotated all cloud access, internal service-to-service, source-control and internal cryptography credentials and keys, changed network segmentation and service trust policies, rebuilt the hosting and deployment infrastructure and removed all bots from the HashiCorp GitHub organization. The bulletin still does not say how the HCP Terraform environment was reached or how many customers were impacted ([HashiCorp, 2026-12-07](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844)).

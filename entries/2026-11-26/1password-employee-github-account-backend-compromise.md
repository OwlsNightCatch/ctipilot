---
schema: 1
kind: incident
title: "1Password: a fake-recruiter coding challenge led to a stolen GitHub token, a malicious release and theft of user records; vaults not affected"
headline: "1Password breach: fake-recruiter lure, stolen GitHub token, malicious release took user records; vaults untouched"
summary: >
  1Password's reports of 2026-12-17 trace its November breach to a fake recruiter's coding challenge, which a developer ran on a personal computer; the attacker pivoted to the developer's Linux work device, stole a GitHub CLI token, cloned repositories, stole secrets through workflows overwritten on unprotected branches and pushed a release tag that bypassed review and deployed malicious code to a production backend. That service exported rows of two tables for a subset of U.S.-environment users; 1Password says no vault data was accessed and does not state how many customers are affected.
discovered_at: "2026-11-26T05:04:20Z"
updated_at: "2026-12-19T04:58:32Z"
event_date: "2026-11-19"
run_id: 2026-11-26T0356Z-intel
priority: notable
immediate_action: null
tags: [data-breach, supply-chain, identity, phishing]
regions: [global]
sectors: [technology]
entities: ["incident:1password-employee-github-account-backend-compromise-2026-11", "product:1password"]
techniques: [T1566.003, T1204.002, T1021.004, T1528, T1078.004, T1550.001, T1213.003, T1552.001, T1677, T1072, T1213.006, T1074.002]
affected_products: ["1Password"]
cves: []
sources:
  - url: "https://1password.com/blog/update-on-nov-2026-security-incident"
    publisher: "1Password"
    date: "2026-11-25"
    role: primary
  - url: "https://www.bleepingcomputer.com/news/security/1password-customer-data-stolen-after-employee-github-account-breach/"
    publisher: "BleepingComputer"
    date: "2026-11-25"
    role: corroborating
  - url: "https://1password.com/blog/security-incident-root-cause-remediation-nov-2026"
    publisher: "1Password (root cause and remediation)"
    date: "2026-12-17"
    role: primary
  - url: "https://1password.com/blog/security-incident-technical-analysis-nov-2026"
    publisher: "1Password (technical analysis)"
    date: "2026-12-17"
    role: primary
  - url: "https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/"
    publisher: "SecurityWeek"
    date: "2026-12-18"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The actor used the account to access source code and push malicious code to backend services, which downloaded administrative data pertaining to our customers."
    publisher: "1Password"
    source_url: "https://1password.com/blog/update-on-nov-2026-security-incident"
  - quote: "The attacker also copied source code from private repositories and gained access to our CI/CD system."
    publisher: "1Password"
    source_url: "https://1password.com/blog/update-on-nov-2026-security-incident"
  - quote: "At no time were customer vault contents accessed by, or available to, the attacker."
    publisher: "1Password"
    source_url: "https://1password.com/blog/update-on-nov-2026-security-incident"
  - quote: "In November 2026, a threat actor used a stolen GitHub token to access and download 1Password source code, then pushed malicious code that our release process deployed to a production backend service."
    publisher: "1Password"
    source_url: "https://1password.com/blog/security-incident-root-cause-remediation-nov-2026"
  - quote: "Misconfigured tag protection rules allowed the bypassing of our deployment and approval processes and let the threat actor's code reach production."
    publisher: "1Password"
    source_url: "https://1password.com/blog/security-incident-technical-analysis-nov-2026"
  - quote: "Branch protection only covered main and release branches, so the new branch was unprotected."
    publisher: "1Password"
    source_url: "https://1password.com/blog/security-incident-technical-analysis-nov-2026"
verification: single-source-victim
sourcing_note: >
  1Password's incident post, root-cause report and technical analysis are the sources: SecurityWeek and BleepingComputer restate them and add no independent observation, and 1Password says CrowdStrike's validation is ongoing. That no vault data was accessed and that the exposed tokens were not abused is 1Password's assertion, and the number of customers in the affected subset is still not stated.
confidence: high
references: ["2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed", "2026-12-17/redis-development-systems-compromised-secret-dumping-github"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates:
  - at: "2026-12-19T04:58:32Z"
    run_id: 2026-12-19T0355Z-intel
    type: update
    summary: >
      1Password's technical analysis dates the attacker's first use of the stolen GitHub token to
      2026-11-17, says the secrets stolen through overwritten workflows included three GitHub App private
      keys the attacker turned to once the token was revoked, and says the attack shows signs of AI
      assistance; its root-cause report says CrowdStrike's validation is ongoing, and its 2026-11-25 post
      says all affected customers were notified by 2026-12-01.
    fields: [body, evidence, headline, references, sources, sourcing_note, summary, tags, techniques, title]
  - at: "2026-12-20T15:17:46Z"
    run_id: 2026-12-20T1406Z-audit
    type: correction
    internal: true
    summary: >
      event_date moved from the disclosure date to 2026-11-19, the day 1Password's timeline says malicious
      code reached production and data was downloaded.
    fields: [event_date]
  - at: "2026-12-27T15:14:51Z"
    run_id: 2026-12-27T1406Z-audit
    type: correction
    summary: >
      The copied contact details are names, email addresses and the language setting, not sign-in
      addresses. The bot account's token failed on the several repositories the attacker tried it against.
    fields: [body]
migrated_from: null
---

1Password disclosed on 2026-11-25 that an attacker with access to an employee's corporate GitHub account pushed malicious code to backend services that downloaded administrative data about customers, copied private-repository source code and reached the CI/CD system ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)). Its technical analysis traces this to a fake recruiter on LinkedIn whose live coding challenge, run on a developer's personal computer, carried malicious code; an established SSH connection let the attacker pivot to the developer's Linux work device, which had only partial security tooling, and steal a GitHub CLI OAuth token ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). With it the attacker cloned repositories, read repository rulesets to avoid protected branches and tags, overwrote workflows on new unprotected branches so that CI printed encoded repository secrets to job logs, and pushed a tag matching the release pattern, which a tag-protection gap let skip pull-request review and which deployed malicious code to a production backend service ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). 1Password rolled that service back 24 minutes after it went live ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)) and says vault contents and the keys that protect them were not affected ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)).

The records taken for a subset of users, whose size is not stated, came from the `users` and `file_references` tables of the U.S. environment ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)): names and email addresses, account and user identifiers, timestamps such as account creation, public keys, Secure Remote Password verifiers, which give no way to sign in, and parameters, and tokens embedded in some invitation, provisioning and account-recovery emails ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)). The tokens complete an invitation or recovery only together with an SSO sign-in or an emailed code ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)), which 1Password lengthened from six numeric digits to ten alphanumeric characters ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).

**Exposure:** organisations with accounts in 1Password's U.S. environment (1Password.com), since names, email addresses and identifiers were copied for a subset of users, especially those using automated identity-provider provisioning or account recovery, because tokens in those emailed links were among the data; 1Password says it sent notices to all customers whose data was included ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).

**Detection:** in the identity provider's and 1Password's administrator audit records, invitation, provisioning and account-recovery events since about 2026-11-19 that no administrator or user requested; in mail-gateway logs, inbound mail that imitates 1Password invitations or recovery messages with real tenant or user details. For your own GitHub organization, the attacker's path to look for is ruleset reads and secret-name listings across many repositories by one token, new branches that overwrite workflow files, and release-pattern tags not created by the release automation ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). These checks are analysis from the reports' data classes and attack steps.

**Triage:** a legitimate invitation or recovery message follows an administrator's or user's own action; one that arrives without it is the signal.

**Defender takeaway:** warn users about phishing that mentions invitations or account recovery and watch for unrequested provisioning events; BleepingComputer reports 1Password is not requiring customers to change account passwords or Secret Keys ([BleepingComputer, 2026-11-25](https://www.bleepingcomputer.com/news/security/1password-customer-data-stolen-after-employee-github-account-breach/)). For your own pipelines, 1Password's fixes name the gaps: let only approved release automation create release-pattern tags and require an approved pull request before tagging, move long-lived release tokens into protected environments, issue publishing credentials per job, block inbound remote sessions to corporate devices and refuse access from Linux devices without the full security tooling ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).

## Update — 2026-12-19T04:58:32Z

The developer last used the stolen token legitimately on 2026-11-16 and the attacker first used it on 2026-11-17, cloning repositories within about nine minutes ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026); [SecurityWeek, 2026-12-18](https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/)). A credential hard-coded in a stolen repository gave only a file listing of one non-production storage bucket, and a bot account's personal access token returned 404 on the repositories it was tried against, the organization having disabled classic personal access tokens earlier in 2026 ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). The secrets stolen through the overwritten workflows included three GitHub App private keys, which gave write access to code and releases and which the attacker turned to when responders revoked the token ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)).

The malicious service read whole tables with its own production credentials, wrote the rows as files into the customer file-attachments bucket under invented account identifiers and served them through signed 24-hour download links on the content-delivery network ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). After the rollback the attacker tried to re-tag the release from a second repository and add it to the Kubernetes manifests of a third, and in the following days kept replaying blocked or rotated credentials, the last evidence being on 2026-11-26 ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). 1Password says several aspects of the attack suggest it was AI-assisted, among them its speed, verbose commit messages, descriptive per-task user agents and sign-in attempts from the user agents of an AI coding agent ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)); it has engaged CrowdStrike to validate the investigation, and CrowdStrike's work is ongoing ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).

The stolen user records carry a last successful authentication time only for activity before early 2023, since 1Password no longer tracks it there ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)), and 1Password says it has no evidence of attempts to guess or abuse the confirmation-code flows ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)). It notified all affected customers by 2026-12-01 ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)); it also blocks inbound remote access to corporate devices with a technical control and is deprecating internal use of Linux corporate devices ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).

## Correction — 2026-12-27T15:14:51Z

The copied contact details are names, email addresses and the language setting, not sign-in addresses ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)). The bot account's token returned 404 on the several repositories the attacker tried it against ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)).

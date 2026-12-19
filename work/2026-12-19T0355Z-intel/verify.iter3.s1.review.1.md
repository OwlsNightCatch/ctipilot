# review entries/2026-11-26/1password-employee-github-account-backend-compromise.md against 79e1a7e5c7b683551466e0f3895a0b61c0917cce for 2026-12-19T0355Z-intel: current state and every change whole; collapsed: sources 2/5, evidence 3/6, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "1Password: a fake-recruiter coding challenge led to a stolen GitHub token, a malicious release and theft of user records; vaults not affected"
    5  headline: "1Password breach: fake-recruiter lure, stolen GitHub token, malicious release took user records; vaults untouched"
    6  summary: >
    7    1Password's reports of 2026-12-17 trace its November breach to a fake recruiter's coding challenge, which a developer ran on a personal computer; the attacker pivoted to the developer's Linux work device, stole a GitHub CLI token, cloned repositories, stole secrets through workflows overwritten on unprotected branches and pushed a release tag that bypassed review and deployed malicious code to a production backend. That service exported rows of two tables for a subset of U.S.-environment users; 1Password says no vault data was accessed and does not state how many customers are affected.
    8  discovered_at: "2026-11-26T05:04:20Z"
    9  updated_at: "2026-12-19T04:58:32Z"
   10  event_date: "2026-11-25"
   11  run_id: 2026-11-26T0356Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [data-breach, supply-chain, identity, phishing]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["incident:1password-employee-github-account-backend-compromise-2026-11", "product:1password"]
   18  techniques: [T1566.003, T1204.002, T1021.004, T1528, T1078.004, T1550.001, T1213.003, T1552.001, T1677, T1072, T1213.006, T1074.002]
   19  affected_products: ["1Password"]
   20  cves: []
   21  sources:
        … 2 sources record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 22-29
   30    - url: "https://1password.com/blog/security-incident-root-cause-remediation-nov-2026"
   31      publisher: "1Password (root cause and remediation)"
   32      date: "2026-12-17"
   33      role: primary
   34    - url: "https://1password.com/blog/security-incident-technical-analysis-nov-2026"
   35      publisher: "1Password (technical analysis)"
   36      date: "2026-12-17"
   37      role: primary
   38    - url: "https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/"
   39      publisher: "SecurityWeek"
   40      date: "2026-12-18"
   41      role: corroborating
   42  closed_sources: []
   43  evidence:
        … 3 evidence record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 44-52
   53    - quote: "In November 2026, a threat actor used a stolen GitHub token to access and download 1Password source code, then pushed malicious code that our release process deployed to a production backend service."
   54      publisher: "1Password"
   55      source_url: "https://1password.com/blog/security-incident-root-cause-remediation-nov-2026"
   56    - quote: "Misconfigured tag protection rules allowed the bypassing of our deployment and approval processes and let the threat actor's code reach production."
   57      publisher: "1Password"
   58      source_url: "https://1password.com/blog/security-incident-technical-analysis-nov-2026"
   59    - quote: "Branch protection only covered main and release branches, so the new branch was unprotected."
   60      publisher: "1Password"
   61      source_url: "https://1password.com/blog/security-incident-technical-analysis-nov-2026"
   62  verification: single-source-victim
   63  sourcing_note: >
   64    1Password's incident post, root-cause report and technical analysis are the sources: SecurityWeek and BleepingComputer restate them and add no independent observation, and 1Password says CrowdStrike's validation is ongoing. That no vault data was accessed and that the exposed tokens were not abused is 1Password's assertion, and the number of customers in the affected subset is still not stated.
   65  confidence: high
   66  references: ["2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed", "2026-12-17/redis-development-systems-compromised-secret-dumping-github"]
   67  deep_dive: false
   68  deep_dive_category: null
   69  org_triage: null
   70  classification:
   71    reliability: B
   72    credibility: 2
   73  watchlist_hit: false
   74  actions: []
   75  updates:
   76    - at: "2026-12-19T04:58:32Z"
   77      run_id: 2026-12-19T0355Z-intel
   78      type: update
   79      summary: >
   80        1Password's technical analysis dates the attacker's first use of the stolen GitHub token to
   81        2026-11-17, says the secrets stolen through overwritten workflows included three GitHub App private
   82        keys the attacker turned to once the token was revoked, and says the attack shows signs of AI
   83        assistance; its root-cause report says CrowdStrike's validation is ongoing, and its 2026-11-25 post
   84        says all affected customers were notified by 2026-12-01.
   85      fields: [body, evidence, headline, references, sources, sourcing_note, summary, tags, techniques, title]
   86  migrated_from: null
   87  ---
   88  
   89  1Password disclosed on 2026-11-25 that an attacker with access to an employee's corporate GitHub account pushed malicious code to backend services that downloaded administrative data about customers, copied private-repository source code and reached the CI/CD system ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)). Its technical analysis traces this to a fake recruiter on LinkedIn whose live coding challenge, run on a developer's personal computer, carried malicious code; an established SSH connection let the attacker pivot to the developer's Linux work device, which had only partial security tooling, and steal a GitHub CLI OAuth token ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). With it the attacker cloned repositories, read repository rulesets to avoid protected branches and tags, overwrote workflows on new unprotected branches so that CI printed encoded repository secrets to job logs, and pushed a tag matching the release pattern, which a tag-protection gap let skip pull-request review and which deployed malicious code to a production backend service ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). 1Password rolled that service back 24 minutes after it went live ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)) and says vault contents and the keys that protect them were not affected ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)).
   90  
   91  The records taken for a subset of users, whose size is not stated, came from the `users` and `file_references` tables of the U.S. environment ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)): names and email addresses, account and user identifiers, timestamps such as account creation, public keys, Secure Remote Password verifiers, which give no way to sign in, and parameters, and tokens embedded in some invitation, provisioning and account-recovery emails ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)). The tokens complete an invitation or recovery only together with an SSO sign-in or an emailed code ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)), which 1Password lengthened from six numeric digits to ten alphanumeric characters ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).
   92  
   93  **Exposure:** organisations with accounts in 1Password's U.S. environment (1Password.com), since names, sign-in addresses and identifiers were copied for a subset of users, especially those using automated identity-provider provisioning or account recovery, because tokens in those emailed links were among the data; 1Password says it sent notices to all customers whose data was included ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).
   94  
   95  **Detection:** in the identity provider's and 1Password's administrator audit records, invitation, provisioning and account-recovery events since about 2026-11-19 that no administrator or user requested; in mail-gateway logs, inbound mail that imitates 1Password invitations or recovery messages with real tenant or user details. For your own GitHub organization, the attacker's path shows in audit logs as ruleset reads and secret-name listings across many repositories by one token, new branches that overwrite workflow files, release-pattern tags not created by the release automation, and changes to rulesets, environments or repository secrets ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). These checks are analysis from the reports' data classes and attack steps.
   96  
   97  **Triage:** a legitimate invitation or recovery message follows an administrator's or user's own action; one that arrives without it is the signal.
   98  
   99  **Defender takeaway:** warn users about phishing that mentions invitations or account recovery and watch for unrequested provisioning events; BleepingComputer reports 1Password is not requiring customers to change account passwords or Secret Keys ([BleepingComputer, 2026-11-25](https://www.bleepingcomputer.com/news/security/1password-customer-data-stolen-after-employee-github-account-breach/)). For your own pipelines, 1Password's fixes name the gaps: let only approved release automation create release-pattern tags and require an approved pull request before tagging, move long-lived release tokens into protected environments, issue publishing credentials per job, block inbound remote sessions to corporate devices and refuse access from devices without the full security tooling ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).
  100  
  101  ## Update — 2026-12-19T04:58:32Z
  102  
  103  The developer last used the stolen token legitimately on 2026-11-16 and the attacker first used it on 2026-11-17, cloning repositories within about nine minutes ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026); [SecurityWeek, 2026-12-18](https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/)). A credential hard-coded in a stolen repository gave only a file listing of one non-production storage bucket, and a bot account's personal access token returned 404 on every repository, the organization having disabled classic personal access tokens earlier in 2026 ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). The secrets stolen through the overwritten workflows included three GitHub App private keys, which gave write access to code and releases and which the attacker turned to when responders revoked the token ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)).
  104  
  105  The malicious service read whole tables with its own production credentials, wrote the rows as files into the customer file-attachments bucket under invented account identifiers and served them through signed 24-hour download links on the content-delivery network ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). After the rollback the attacker tried to re-tag the release from a second repository and add it to the Kubernetes manifests of a third, and in the following days kept replaying blocked or rotated credentials, the last evidence being on 2026-11-26 ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). 1Password says several aspects of the attack suggest it was AI-assisted, among them its speed, verbose commit messages, descriptive per-task user agents and sign-in attempts from the user agents of an AI coding agent ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)); it has engaged CrowdStrike to validate the investigation, which is ongoing ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).
  106  
  107  The stolen user records carry a last successful authentication time only for activity before early 2023, since 1Password no longer tracks it there ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)), and 1Password says it has no evidence of attempts to guess or abuse the confirmation-code flows ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)). It notified all affected customers by 2026-12-01 ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)); it also blocks inbound remote access to corporate devices with a technical control and is deprecating internal use of Linux corporate devices ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 79e1a7e5c7b683551466e0f3895a0b61c0917cce: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: incident
title: "1Password: [-an attacker used an employee's corporate GitHub account to push malicious code-]{+a fake-recruiter coding challenge led+} to[-backend services that downloaded administrative data about-] a [-subset of customers, and copied private-repository source code-]{+stolen GitHub token, a malicious release+} and [-reached the CI/CD system;-]{+theft of user records;+} vaults[-were-] not affected"
headline: "1Password [-breach via an employee-]{+breach: fake-recruiter lure, stolen+} GitHub [-account exported customer-]{+token, malicious release took user+} records; vaults [-not affected"-]{+untouched"+}
@@ -7 +7 @@ summary: >
  [-1Password disclosed-]{+1Password's reports of 2026-12-17 trace its November breach to a fake recruiter's coding challenge, which a developer ran+} on [-2026-11-25 that an-]{+a personal computer; the+} attacker [-who had gained access-]{+pivoted+} to [-an employee's corporate-]{+the developer's Linux work device, stole a+} GitHub [-account-]{+CLI token, cloned repositories, stole secrets through workflows overwritten on unprotected branches and+} pushed {+a release tag that bypassed review and deployed+} malicious code to [-backend services, which downloaded administrative data about-]{+a production backend. That service exported rows of two tables for+} a subset of [-customers: names, email addresses, identifiers, public keys, protocol parameters and tokens embedded in some emailed invitation, provisioning and account-recovery links. The attacker also copied private-repository source code and reached the CI/CD system, and 1Password rotated every credential that may have been exposed.-]{+U.S.-environment users;+} 1Password says {+no+} vault [-contents, vault keys and recovery keys were not affected-]{+data was accessed+} and[-the exposed tokens need an SSO sign-in or an emailed code, which it lengthened; it-] does not [-say how the account was compromised or-]{+state+} how many customers are affected.
@@ -9 +9 @@ discovered_at: "2026-11-26T05:04:20Z"
updated_at: [-null-]{+"2026-12-19T04:58:32Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [data-breach, supply-chain, [-identity]-]{+identity, phishing]+}
@@ -18 +18 @@ entities: ["incident:1password-employee-github-account-backend-compromise-2026-1
techniques: [-[T1078.004,-]{+[T1566.003, T1204.002, T1021.004, T1528, T1078.004, T1550.001,+} T1213.003, [-T1528]-]{+T1552.001, T1677, T1072, T1213.006, T1074.002]+}
@@ -29,0 +30,12 @@ sources:
  {+- url: "https://1password.com/blog/security-incident-root-cause-remediation-nov-2026"+}
{+    publisher: "1Password (root cause and remediation)"+}
{+    date: "2026-12-17"+}
{+    role: primary+}
{+  - url: "https://1password.com/blog/security-incident-technical-analysis-nov-2026"+}
{+    publisher: "1Password (technical analysis)"+}
{+    date: "2026-12-17"+}
{+    role: primary+}
{+  - url: "https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/"+}
{+    publisher: "SecurityWeek"+}
{+    date: "2026-12-18"+}
{+    role: corroborating+}
@@ -40,0 +53,9 @@ evidence:
  {+- quote: "In November 2026, a threat actor used a stolen GitHub token to access and download 1Password source code, then pushed malicious code that our release process deployed to a production backend service."+}
{+    publisher: "1Password"+}
{+    source_url: "https://1password.com/blog/security-incident-root-cause-remediation-nov-2026"+}
{+  - quote: "Misconfigured tag protection rules allowed the bypassing of our deployment and approval processes and let the threat actor's code reach production."+}
{+    publisher: "1Password"+}
{+    source_url: "https://1password.com/blog/security-incident-technical-analysis-nov-2026"+}
{+  - quote: "Branch protection only covered main and release branches, so the new branch was unprotected."+}
{+    publisher: "1Password"+}
{+    source_url: "https://1password.com/blog/security-incident-technical-analysis-nov-2026"+}
@@ -43 +64 @@ sourcing_note: >
  1Password's[-own-] incident [-post is-]{+post, root-cause report and technical analysis are+} the [-only source:-]{+sources: SecurityWeek and+} BleepingComputer [-restates it-]{+restate them+} and [-adds-]{+add+} no independent observation, and [-the post-]{+1Password+} says [-it will be kept current-]{+CrowdStrike's validation is ongoing. That no vault data was accessed+} and[-may have been edited since first publication. The claim-] that[-no account takeover has been seen with-] the exposed tokens {+were not abused+} is 1Password's [-assertion. The post does not say how the GitHub account was compromised, when the malicious code was pushed or removed, how-]{+assertion, and+} the [-activity was detected, how many-]{+number of+} customers[-are-] in the affected [-subset, or who the attacker is.-]{+subset is still not stated.+}
@@ -45 +66 @@ confidence: high
references: [-[]-]{+["2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed", "2026-12-17/redis-development-systems-compromised-secret-dumping-github"]+}
@@ -54 +75,11 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-19T04:58:32Z"+}
{+    run_id: 2026-12-19T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      1Password's technical analysis dates the attacker's first use of the stolen GitHub token to+}
{+      2026-11-17, says the secrets stolen through overwritten workflows included three GitHub App private+}
{+      keys the attacker turned to once the token was revoked, and says the attack shows signs of AI+}
{+      assistance; its root-cause report says CrowdStrike's validation is ongoing, and its 2026-11-25 post+}
{+      says all affected customers were notified by 2026-12-01.+}
{+    fields: [body, evidence, headline, references, sources, sourcing_note, summary, tags, techniques, title]+}
@@ -58 +89 @@ migrated_from: null
1Password disclosed on 2026-11-25 that[-on 2026-11-19 it began investigating indications that-] an attacker [-had gained-]{+with+} access to an employee's corporate GitHub account [-([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)). The attacker used the account to access source code and push-]{+pushed+} malicious code to backend [-services, which-]{+services that+} downloaded administrative data about [-customers; the attacker also-]{+customers,+} copied {+private-repository+} source code[-from private repositories-] and [-gained access to-]{+reached+} the CI/CD [-system, which holds infrastructure secrets, and 1Password rotated every credential that may have been exposed-]{+system+} ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)). [-It says-]{+Its technical analysis traces this to a fake recruiter on LinkedIn whose live coding challenge, run on a developer's personal computer, carried malicious code; an established SSH connection let the attacker pivot to+} the [-actor-]{+developer's Linux work device, which+} had [-stolen-]{+only partial security tooling, and steal+} a {+GitHub CLI OAuth+} token {+([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). With it the attacker cloned repositories, read repository rulesets to … (49 words, whole in the current state above) … matching the release pattern, which a tag-protection gap let skip pull-request review+} and {+which deployed malicious code to a production backend service ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). 1Password rolled+} that {+service back 24 minutes after it went live ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)) and says+} vault [-contents,-]{+contents and+} the keys that protect [-them, account recovery keys and its apps and browser extensions-]{+them+} were not affected ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)).
@@ -60 +91 @@ migrated_from: null
… for a subset of users, whose size is not stated, [-are-]{+came from the `users` and `file_references` tables of the U.S. environment ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)):+} names and email addresses, account and user identifiers, {+timestamps such as+} account [-creation and last sign-in times,-]{+creation,+} public keys, Secure Remote Password [-protocol-]{+verifiers, which give no way to sign in, and+} parameters, {+and+} tokens embedded in [-certain emailed-]{+some+} invitation, [-SCIM Bridge and Hosted Provisioning,-]{+provisioning+} and account-recovery [-links, and non-secret internal metadata-]{+emails+} ([1Password, [-2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)). Those-]{+2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)). The+} tokens complete an invitation or recovery only together with an SSO sign-in or an emailed [-code,-]{+code ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)),+} which 1Password[-has-] lengthened from six numeric digits to ten alphanumeric [-characters, and it says it found no evidence of account takeover with the exposed tokens; its advice to customers is caution about phishing that mentions invitations or account recovery, that it will never ask for the account password or Secret Key, keeping both safe, and reporting suspicious messages to its support address-]{+characters+} ([1Password, [-2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)). BleepingComputer adds that the harvested name and email list is useful for such phishing ([BleepingComputer, 2026-11-25](https://www.bleepingcomputer.com/news/security/1password-customer-data-stolen-after-employee-github-account-breach/)).-]{+2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).+}
@@ -62 +93 @@ The records taken for a subset of users, whose size is not stated, are names and
**Exposure:** [-any organisation-]{+organisations+} with [-1Password accounts,-]{+accounts in 1Password's U.S. environment (1Password.com),+} since[-users'-] names, sign-in addresses and identifiers were[-in the-] copied [-records, and-]{+for a subset of users,+} especially [-one-]{+those+} using [-SCIM-]{+automated identity-provider+} provisioning or account recovery, because tokens in those emailed links were among the data; 1Password says it [-notified a small number of users with pending invitations or recoveries directly-]{+sent notices to all customers whose data was included+} ([1Password, [-2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)).-]{+2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).+}
@@ -64 +95 @@ The records taken for a subset of users, whose size is not stated, are names and
… 1Password invitations or recovery messages with real tenant or user [-details;-]{+details. For your own GitHub organization, the attacker's path shows in audit logs as ruleset reads+} and [-user reports of recovery codes nobody asked for.-]{+secret-name listings across many repositories by one token, new branches that overwrite workflow files, release-pattern tags not created by the release automation, and changes to rulesets, environments or repository secrets ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)).+} These checks are analysis from the {+reports'+} data classes [-the post lists, which publishes no indicator.-]{+and attack steps.+}
@@ -68 +99,9 @@ The records taken for a subset of users, whose size is not stated, are names and
**Defender takeaway:** [-1Password's own advice covers-]{+warn users about+} phishing [-caution, never sharing the password-]{+that mentions invitations+} or [-Secret Key and reporting suspicious messages,-]{+account recovery+} and {+watch for unrequested provisioning events;+} BleepingComputer [-says it-]{+reports 1Password+} is not requiring customers to change[-their-] account passwords or Secret Keys ([BleepingComputer, [-2026-11-25](https://www.bleepingcomputer.com/news/security/1password-customer-data-stolen-after-employee-github-account-breach/));-]{+2026-11-25](https://www.bleepingcomputer.com/news/security/1password-customer-data-stolen-after-employee-github-account-breach/)). For your own pipelines, 1Password's fixes name+} the [-action is-]{+gaps: let only approved release automation create release-pattern tags and require an approved pull request before tagging, move long-lived release tokens into protected environments, issue publishing credentials per job, block inbound remote sessions+} to [-warn users-]{+corporate devices and refuse access from devices without the full security tooling ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).+}

{+## Update — 2026-12-19T04:58:32Z+}

{+The developer last used the stolen token legitimately on 2026-11-16 and the attacker first used it on 2026-11-17, cloning repositories within+} about [-phishing that mentions invitations or account recovery-]{+nine minutes ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026); [SecurityWeek, 2026-12-18](https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/)). A credential hard-coded in a stolen repository gave only a file listing of one non-production storage bucket,+} and {+a bot account's personal access token returned 404 on every repository, the … (41 words, whole in the current state above) … overwritten workflows included three GitHub App private keys, which gave write access+} to [-watch for unrequested provisioning events. For your own pipelines-]{+code and releases and which+} the [-mechanism is one employee source-control identity that could push-]{+attacker turned+} to [-backend services-]{+when responders revoked the token ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)).+}

{+The malicious service read whole tables with its own production credentials, wrote the rows as files into the customer file-attachments bucket under invented account identifiers+} and [-reach CI/CD, so require review-]{+served them through signed 24-hour download links+} on the [-deploy path-]{+content-delivery network ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). After the rollback the attacker tried to re-tag the release from a second repository and add it to the Kubernetes manifests of a third,+} and [-alert-]{+in the following days kept replaying blocked or rotated credentials, the last evidence being+} on [-pushes-]{+2026-11-26 ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). 1Password says several aspects of the attack suggest it was AI-assisted, among them its speed, verbose commit messages, descriptive per-task user agents+} and [-workflow changes made-]{+sign-in attempts from the user agents of an AI coding agent ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)); it has engaged CrowdStrike to validate the investigation, which is ongoing ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).+}

{+The stolen user records carry a last successful authentication time only for … (61 words, whole in the current state above) … 2026-12-01 ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)); it also blocks inbound remote access to corporate devices+} with [-employee tokens.-]{+a technical control and is deprecating internal use of Linux corporate devices ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).+}

# review entries/2026-11-26/1password-employee-github-account-backend-compromise.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 5/5, evidence 6/6, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "1Password: a fake-recruiter coding challenge led to a stolen GitHub token, a malicious release and theft of user records; vaults not affected"
    5  headline: "1Password breach: fake-recruiter lure, stolen GitHub token, malicious release took user records; vaults untouched"
    6  summary: >
    7    1Password's reports of 2026-12-17 trace its November breach to a fake recruiter's coding challenge, which a developer ran on a personal computer; the attacker pivoted to the developer's Linux work device, stole a GitHub CLI token, cloned repositories, stole secrets through workflows overwritten on unprotected branches and pushed a release tag that bypassed review and deployed malicious code to a production backend. That service exported rows of two tables for a subset of U.S.-environment users; 1Password says no vault data was accessed and does not state how many customers are affected.
    8  discovered_at: "2026-11-26T05:04:20Z"
    9  updated_at: "2026-12-19T04:58:32Z"
   10  event_date: "2026-11-19"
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
        … 5 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 22-41
   42  closed_sources: []
   43  evidence:
        … 6 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 44-61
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
   76  … 2026-12-19T04:58:32Z update: 1Password's technical analysis dates the attacker's first use of the stolen GitHub token to 2026-11-17, says the secrets stolen through overwritten workflows included three GitHub App private keys the attacker turned to once the token was revoked, and says the attack shows signs of AI assistance; its root-cause report says CrowdStrike's validation is ongoing, and its 2026-11-25 post says all affected customers were notified by 2026-12-01.
   86    - at: "2026-12-20T15:17:46Z"
   87      run_id: 2026-12-20T1406Z-audit
   88      type: correction
   89      internal: true
   90      summary: >
   91        event_date moved from the disclosure date to 2026-11-19, the day 1Password's timeline says malicious
   92        code reached production and data was downloaded.
   93      fields: [event_date]
   94  migrated_from: null
   95  ---
   96  
   97  1Password disclosed on 2026-11-25 that an attacker with access to an employee's corporate GitHub account pushed malicious code to backend services that downloaded administrative data about customers, copied private-repository source code and reached the CI/CD system ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)). Its technical analysis traces this to a fake recruiter on LinkedIn whose live coding challenge, run on a developer's personal computer, carried malicious code; an established SSH connection let the attacker pivot to the developer's Linux work device, which had only partial security tooling, and steal a GitHub CLI OAuth token ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). With it the attacker cloned repositories, read repository rulesets to avoid protected branches and tags, overwrote workflows on new unprotected branches so that CI printed encoded repository secrets to job logs, and pushed a tag matching the release pattern, which a tag-protection gap let skip pull-request review and which deployed malicious code to a production backend service ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). 1Password rolled that service back 24 minutes after it went live ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)) and says vault contents and the keys that protect them were not affected ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)).
   98  
   99  The records taken for a subset of users, whose size is not stated, came from the `users` and `file_references` tables of the U.S. environment ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)): names and email addresses, account and user identifiers, timestamps such as account creation, public keys, Secure Remote Password verifiers, which give no way to sign in, and parameters, and tokens embedded in some invitation, provisioning and account-recovery emails ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)). The tokens complete an invitation or recovery only together with an SSO sign-in or an emailed code ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)), which 1Password lengthened from six numeric digits to ten alphanumeric characters ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).
  100  
  101  **Exposure:** organisations with accounts in 1Password's U.S. environment (1Password.com), since names, sign-in addresses and identifiers were copied for a subset of users, especially those using automated identity-provider provisioning or account recovery, because tokens in those emailed links were among the data; 1Password says it sent notices to all customers whose data was included ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).
  102  
  103  **Detection:** in the identity provider's and 1Password's administrator audit records, invitation, provisioning and account-recovery events since about 2026-11-19 that no administrator or user requested; in mail-gateway logs, inbound mail that imitates 1Password invitations or recovery messages with real tenant or user details. For your own GitHub organization, the attacker's path shows in audit logs as ruleset reads and secret-name listings across many repositories by one token, new branches that overwrite workflow files, and release-pattern tags not created by the release automation ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). These checks are analysis from the reports' data classes and attack steps.
  104  
  105  **Triage:** a legitimate invitation or recovery message follows an administrator's or user's own action; one that arrives without it is the signal.
  106  
  107  **Defender takeaway:** warn users about phishing that mentions invitations or account recovery and watch for unrequested provisioning events; BleepingComputer reports 1Password is not requiring customers to change account passwords or Secret Keys ([BleepingComputer, 2026-11-25](https://www.bleepingcomputer.com/news/security/1password-customer-data-stolen-after-employee-github-account-breach/)). For your own pipelines, 1Password's fixes name the gaps: let only approved release automation create release-pattern tags and require an approved pull request before tagging, move long-lived release tokens into protected environments, issue publishing credentials per job, block inbound remote sessions to corporate devices and refuse access from Linux devices without the full security tooling ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).
  108  
  109  ## Update — 2026-12-19T04:58:32Z
  110  
  111  The developer last used the stolen token legitimately on 2026-11-16 and the attacker first used it on 2026-11-17, cloning repositories within about nine minutes ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026); [SecurityWeek, 2026-12-18](https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/)). A credential hard-coded in a stolen repository gave only a file listing of one non-production storage bucket, and a bot account's personal access token returned 404 on every repository, the organization having disabled classic personal access tokens earlier in 2026 ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). The secrets stolen through the overwritten workflows included three GitHub App private keys, which gave write access to code and releases and which the attacker turned to when responders revoked the token ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)).
  112  
  113  The malicious service read whole tables with its own production credentials, wrote the rows as files into the customer file-attachments bucket under invented account identifiers and served them through signed 24-hour download links on the content-delivery network ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). After the rollback the attacker tried to re-tag the release from a second repository and add it to the Kubernetes manifests of a third, and in the following days kept replaying blocked or rotated credentials, the last evidence being on 2026-11-26 ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)). 1Password says several aspects of the attack suggest it was AI-assisted, among them its speed, verbose commit messages, descriptive per-task user agents and sign-in attempts from the user agents of an AI coding agent ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)); it has engaged CrowdStrike to validate the investigation, and CrowdStrike's work is ongoing ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).
  114  
  115  The stolen user records carry a last successful authentication time only for activity before early 2023, since 1Password no longer tracks it there ([1Password, 2026-12-17](https://1password.com/blog/security-incident-technical-analysis-nov-2026)), and 1Password says it has no evidence of attempts to guess or abuse the confirmation-code flows ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)). It notified all affected customers by 2026-12-01 ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)); it also blocks inbound remote access to corporate devices with a technical control and is deprecating internal use of Linux corporate devices ([1Password, 2026-12-17](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10 +10 @@ updated_at: "2026-12-19T04:58:32Z"
event_date: [-"2026-11-25"-]{+"2026-11-19"+}
@@ -85,0 +86,8 @@ updates:
  {+- at: "2026-12-20T15:17:46Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    internal: true+}
{+    summary: >+}
{+      event_date moved from the disclosure date to 2026-11-19, the day 1Password's timeline says malicious+}
{+      code reached production and data was downloaded.+}
{+    fields: [event_date]+}

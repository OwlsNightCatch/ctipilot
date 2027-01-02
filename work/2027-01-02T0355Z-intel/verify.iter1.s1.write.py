import yaml, sys
W = sys.argv[1]
PD = "https://projectdiscovery.io/blog/post-mortem-1-january-2027-incident"
SD = "https://safedep.io/blog/projectdiscovery-supply-chain-attack-nuclei-templates"
SS = "https://www.stepsecurity.io/blog/projectdiscovery-ci-credential-exposure-ongoing"
DOC = "https://docs.projectdiscovery.io/tools/nuclei/overview"
SIE = "https://cert-portal.siemens.com/productcert/html/ssa-252411.html"
BC = "https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/"
CEN = "https://censys.com/advisory/cve-2026-127227/"
rows = [
 ("6dd5759a76","ok",PD,"One lane registered a GitHub account, opened the pull request and read the token, which could push to `main` and create a release."),
 ("bf7356bee6","ok",PD,"All of them have been replaced, and Nuclei `v3.12.0` no longer trusts the old key."),
 ("94d8d6c5ed","ok",PD,"The agent’s template sent the machine’s environment to our self-hosted [interactsh]"),
 ("08cedbb275","ok",PD,"The agent went further than we intended and made changes in our public repositories."),
 ("8105f62140","ok",PD,"Nuclei versions before `v3.12.0` still trust the old key, so please update even if you were not affected."),
 ("322d6c9086","F3",SS,"| `nuclei-action@v3` and `nuclei-action/cache@v3` | 05:25 to 06:48 (secrets logged from 05:57) | Rotate job secrets, delete run logs |"),
 ("5d5e569498","ok",PD,"If you ran `v10.5.6` or `main` with `-code` in the window, rotate any secrets that were in that machine’s environment, as a precaution."),
 ("42c37831c5","ok",SD,"the gcloud login file, the Kubernetes service account token and tokens from the GCP, AWS and ECS metadata services"),
 ("2d57adb443","ok",PD,"The only limits we wrote were “no DoS, no social engineering”."),
 ("3a5c0a0787","ok",PD,"A workflow in `nuclei-templates` ran on `pull_request_target` with a stored token and passed the pull request’s file names through a bare `xargs`."),
 ("2e5fdfcd68","ok",PD,"Release `v10.5.6` was published at 04:44 UTC on 1 January and removed at 06:12 UTC"),
 ("4784eab261","ok",SD,"The stealer then sends the environment variables, cloud credentials and Kubernetes tokens of that machine to an outside server."),
 ("a00948d273","ok",PD,"Probes that referenced the retest database did not read customer data, which we confirmed from the database logs."),
 ("6a76903e7d","ok",PD,"Every credential involved has been replaced, and Nuclei `v3.12.0` no longer trusts the old signing key."),
 ("b5503a9911","ok",SS,"A SHA from before 1 January protects you from the moved branch itself. It does not protect nested references."),
 ("5997684d89","ok",SS,"check template directories, CI caches and container images for `code/probes/`."),
 ("4ee673cce9","ok",SS,"so check your scan configuration, selected templates and execution records."),
 ("db176f833a","ok",SD,"GitHub does not hide secrets in that form, so anyone who can read the log can read them."),
 ("247c0c5732","ok",PD,"Our pipeline signed whatever was pushed to `main`."),
 ("14b7d1372f","ok",PD,"| pulled projectdiscovery/interactsh-server:v1.3.0 | after 05:30 | Re-pull by digest."),
 ("be6a540533","ok",SS,"[Nuclei disables the code protocol by default](https://docs.projectdiscovery.io/templates/protocols/code)"),
 ("69a03cdc5f","ok",SS,"A download alone does not show that a probe ran."),
 ("9cfb4d2313","F4",SD,"print `PDCP_API_KEY`, the git authorization header, the job environment and the Docker configuration file as hexadecimal text"),
 ("317177050e","ok",PD,"The credentials that appeared in public logs were our own.** They include our template-signing key."),
 ("f2aff99d8d","F3",PD,"If a workflow log has any of the markers listed above, rotate every secret that job had access to."),
 ("d8c2949485","ok",SD,"On 1 January 2027, Nuclei Templates v10.5.6 shipped seven templates that ProjectDiscovery’s CI signed without review."),
 ("30a4ebd919","ok",SD,"Every push to `main` starts the “Template Sign” workflow. It signs every template in the repository with the official template key"),
 ("046a146dd3","ok",DOC,"Nuclei is a fast vulnerability scanner designed to probe modern applications, infrastructure, cloud platforms, and networks"),
 ("1d78d14d8e","F3",BC,"incident responders are investigating cyberattacks where the Keycloak vulnerability is suspected to have provided initial access"),
 ("2c211f762a","ok",SIE,"Disable all external identity providers in the IEM Pro Keycloak."),
 ("2a3f913cf5","ok",CEN,"Upstream Keycloak before 26.8.3 (the project names 26.8.2 and has published no lower bound); Red Hat build of Keycloak 26.4 before 26.4.19"),
 ("3b3b280fa9","ok",SIE,"All versions if an external identity provider (IdP) is configured for login affected by [CVE-2026-127227]"),
 ("be65ad5189","ok",SIE,"Review users created or linked through the IdP. Check federated identity links and users created at first login."),
 ("8d8eef6ebe","ok",SIE,"Industrial Edge Management contains an authentication bypass vulnerability in the integrated Keycloak component"),
 ("f38cd8f7c6","ok",SIE,"Siemens is preparing further fixes and recommends specific mitigations for products where fixes are not or not yet available."),
]
with open(f"{W}/verification.iter1.s1.claims.yaml","w") as f:
    yaml.safe_dump({"claims":[dict(claim_id=a,verdict=b,source_url=c,passage=d[:200]) for a,b,c,d in rows]}, f, sort_keys=False, allow_unicode=True, width=1000)

PDE = "2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5"
KC = "2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering"
RC = "2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated"
def F(code, cat, entry, quote, summary, cls=None, claim=None):
    d = dict(code=code, category=cat)
    if cls: d["class"] = cls
    d["entry"] = entry
    if claim: d["claim_id"] = claim
    d["url_or_quote"] = quote
    d["summary"] = summary
    return d
findings = [
 F("F3","claim-not-supported",PDE,
   "actions[1]: \"Replace every secret a job could read if it ran `nuclei-action@v3` or `cache@v3` (05:25 to 06:48 UTC)\"",
   "No cited page names a bare `cache@v3`. StepSecurity names `nuclei-action@v3` and `nuclei-action/cache@v3` (table of affected actions, 05:25 to 06:48, secrets logged from 05:57); the post-mortem names only `nuclei-action@v3`. As written a reader takes `cache@v3` for GitHub's own `actions/cache@v3` and either rotates every secret of unrelated workflows or misses the ProjectDiscovery sub-action. Fix: write `projectdiscovery/nuclei-action/cache@v3` and rest it on StepSecurity.",
   cls="actions", claim="322d6c9086"),
 F("F4","hallucinated-fact",PDE,
   "Triage: \"A hexadecimal log block counts when it decodes to environment variables.\"",
   "No cited page limits a hit to environment variables. SafeDep says the actions@v1 code printed `PDCP_API_KEY`, the git authorization header, the job environment and the Docker configuration file as hexadecimal text, and StepSecurity says goreleaser printed 'the environment and Docker config'. A triager who follows the rule discards a dump of registry credentials or the git header. Fix: cut the sentence, or say any such block in a run of the window counts, whether it decodes to environment variables, a Docker configuration, an API key or a git credential header (SafeDep).",
   cls="uncited", claim="9cfb4d2313"),
 F("F3","claim-not-supported",PDE,
   "Defender takeaway: \"Do not trust a signature check in Nuclei below v3.12.0, and rotate what a public job log held.\"",
   "The condition 'public' is on no cited page as a limit on rotation. The post-mortem: 'If a workflow log has any of the markers listed above, rotate every secret that job had access to.' SafeDep: 'Replace every secret of a workflow that ran' the actions, and 'anyone who can read the log can read them'; StepSecurity mentions public repositories only to say who else could read. A team with private repositories reads that it need not rotate, against actions[1]. Fix: 'rotate what an affected job log held', public or private.",
   cls="scope", claim="f2aff99d8d"),
 F("F8","needs-more-research",PDE,
   "actions[2]: \"remove that template copy and rotate the secrets on that machine.\"",
   "Missing decision: the scan results themselves hold the secrets. SafeDep: 'The results file therefore contains the user’s own secrets, and each saved or uploaded copy exposes them again.' StepSecurity: 'rotate the secrets on that machine and treat the scan results as sensitive.' A team that rotates but leaves result files, CI artifacts or uploaded reports in place keeps the values readable. Fix: add to actions[2] to delete or restrict the results of those -code scans and every uploaded copy; the clause 'ProjectDiscovery says that server is its own, ...' can be shortened to pay for it.",
   cls="actions"),
 F("F8","needs-more-research",PDE,
   "actions[1]: \"Delete those logs and pin the actions to full commit SHAs.\"",
   "Dropped condition that changes what an IR team does. StepSecurity: 'Before deleting logs that contain secrets, record the run and job IDs, timestamps and resolved commits, and keep any copy under restricted access.' The action orders deletion first and destroys the evidence of which commit each job ran. Fix: 'Record run and job IDs, times and resolved commits, then delete those logs'.",
   cls="actions"),
 F("F8","needs-more-research",PDE,
   "actions[1]: \"or `projectdiscovery/actions@v1` `setup/go` or `goreleaser` (04:30 to 05:19 UTC)\"",
   "Narrows who must act. The post-mortem's row is any workflow 'using projectdiscovery/actions@v1', and StepSecurity says 'Some actions in `projectdiscovery/actions`, such as `templates/stats` and `setup/templateman`, call `setup/go@v1` internally'. A workflow that calls only those would not be rotated. Fix: 'any `projectdiscovery/actions@v1` step, including `templates/stats` and `setup/templateman`, which call `setup/go@v1`'.",
   cls="scope"),
 F("F8","needs-more-research",PDE,
   "Exposure: \"Nuclei runs with `-code` (off by default) on release v10.5.6 or on `main` templates of 04:14 to 06:54 UTC\"",
   "Missing how to tell who is exposed: v10.5.6 arrived by itself. StepSecurity: 'Nuclei checks for newer templates when it runs and updates them unless that check is turned off. An install that ran a scan between 04:44 and 06:12 UTC may have pulled `v10.5.6`.' A reader who never updated templates by hand concludes he is not affected. Fix: add that templates update automatically, so any -code scan between 04:44 and 06:12 UTC on 1 January may have run them.",
   cls="scope"),
 F("F8","needs-more-research",RC,
   "Whole-run check 19: the entry's actions[1] and Detection check accounts only; the run note says \"Rocket.Chat's 10 December pre-authentication code execution advisory (GHSA-275v-8m8g-q3wq, no CVE) ... never covered\"",
   "The fire surfaced a Critical unauthenticated RCE chain on the same product and ships nothing about it to readers. https://github.com/RocketChat/Rocket.Chat/security/advisories/GHSA-275v-8m8g-q3wq (2026-12-10): 'Two security issues form a complete pre-auth RCE chain', 'requires no credentials or victim interaction', affected >= 7.9.0, <= 9.1.0-rc.4, patched 9.1.0, 9.0.1, 8.9.2, 8.8.3, 8.7.3, 8.6.5, 8.5.6. A server still below those needs a host compromise check, not only the account review this entry asks for. Fix: one cited sentence under Exposure or the takeaway.",
   cls="exploitation"),
 F("F8","needs-more-research",KC,
   "cves[CVE-2026-127227] (and cves[CVE-2026-114461]): no fixed_versions list on the row",
   "The fire rewrote the row (`cves` is a declared field) and the cited Censys page states the fixed releases ('Fixed in Keycloak 26.8.3 (December 15, 2026), Red Hat build of Keycloak 26.4.19 and 26.6.10, and Red Hat Single Sign-On 7.6.15'), yet the row carries no fixed_versions, unlike the fire's new vulnerability entries. Values to write on both rows: fixed_versions [\"26.8.3\", \"26.4.19\", \"26.6.10\", \"7.6.15\"]; no affected_ranges, since the pages state no start beyond a branch.",
   cls="version"),
 F("F3","claim-not-supported",KC,
   "headline: \"Keycloak flaw also hits Siemens Industrial Edge Management Pro: no fix as of 2 January, exploitation suspected\"",
   "(low confidence) 'exploitation suspected' follows the Siemens clause and reads as suspected exploitation of Siemens IEM. The Siemens advisory reports none; the suspicion is BleepingComputer's 2026-12-20 report on Keycloak in general, from unnamed incident responders, before the Siemens advisory. Fix: drop the tail, or name whose suspicion it is ('Keycloak exploitation suspected').",
   cls="exploitation", claim="1d78d14d8e"),
]
with open(f"{W}/verification.iter1.s1.findings.yaml","w") as f:
    yaml.safe_dump(findings, f, sort_keys=False, allow_unicode=True, width=1000)
notes = {
 "model": "Sonnet 5.6 (`claude-sonnet-5-6`)",
 "coverage": "no missed angle found (F10 count 0); one item the fire surfaced but did not carry is filed as F8 on the Rocket.Chat entry. Run notes: facts line, tool-change note (50 rowless lines), actions@v1 window and candidate source checked against disk and pages.",
 "retro": [
  "The three ProjectDiscovery pages had to be read whole, since a dozen claims and all the F8 candidates turn on conditions the matched passages did not show.",
  "The scope pointed the Siemens summary quote at an extract that drops the SUMMARY block; only the raw page copy carried it. Keeping the summary section in the extract would save the extra grep.",
 ],
 "telemetry": "webfetch_calls=0 websearch_calls=2 bridge_fetches=3 urls_checked=8",
}
with open(f"{W}/verification.iter1.s1.notes.yaml","w") as f:
    yaml.safe_dump(notes, f, sort_keys=False, allow_unicode=True, width=1000)

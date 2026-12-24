**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T04:53:57Z · ended_at=2026-12-24T04:59:25Z · duration_seconds=328

## Verification report: 2026-12-24T0355Z-intel (iter1.s3, role first)

### F3 Citation does not support the claim

#1 · 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · claim df112923c5 · "into host root on Proxmox VE 9.2, where QEMU runs as root without seccomp, on Debian 13 and Ubuntu 26.04, and on AlmaLinux 10.2 together with a separate libvirt bug"
  The issue says "Proxmox VE 9.2 directly (...), and Debian 13 (10 of 10), Ubuntu 26.04 (...) and AlmaLinux 10.2 with SELinux enforcing (10 of 12) together with a libvirt bug": the separate libvirt bug is needed for Debian 13 and Ubuntu 26.04 too, not only AlmaLinux. The entry therefore tells Debian and Ubuntu admins the QEMU flaw alone gives host root. Rewrite as: host root on Proxmox VE 9.2 directly; on Debian 13, Ubuntu 26.04 and AlmaLinux 10.2 only together with a separate libvirt bug.
  class: scope

#2 · 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · claim 0d3c031468, 5f6429c023, cea5b8521a · "title 'lets guest root reach the KVM host'; headline 'lets guest root take over the KVM host'; summary 'lets root inside a KVM guest ... gain code execution on the host'"
  Proxmox says the bug "could be exploited ... resulting in code execution as root on the host" and Red Hat "This could lead to a denial of service or host code execution"; all three surfaces say a flat "lets". The headline also says "take over the KVM host" for all KVM hosts, while Red Hat says an escaped guest on RHEL "gains only the privileges of this confined context" and the issue needs a second libvirt bug for root on Debian, Ubuntu and AlmaLinux. Use "could let", and bind root/takeover to Proxmox VE (e.g. "could give guest root host root on Proxmox VE").
  class: modality

#3 · 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · claim 92b6ec958e · "On other KVM hosts treat guest root as a possible route to the host until the distribution ships a build, and keep sVirt confinement enforced, which limits an escape to the QEMU context"
  Red Hat states the containment only for its own product ("On Red Hat Enterprise Linux, QEMU processes run under libvirt ... confined by SELinux to a per-guest sVirt domain"), and the reporter says he reached host root on AlmaLinux 10.2 "with SELinux enforcing" (and on Debian 13 and Ubuntu 26.04) by adding a libvirt bug. The takeaway applies the limit to every other KVM host and resolves that contradiction silently. Scope it to RHEL and say the reporter reports bypassing it through a separate libvirt bug.
  class: scope

#4 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim d292b94e47 · "delete the Click client secret now and keep it deleted until the vendor says otherwise, revoke the connector credentials held by each provider, then check for secrets added ... ([eSentire, 2026-12-21])"
  The cited eSentire advisory (datePublished and dateModified 2026-12-21) has no mention of connectors at all (grep of extract and raw page: none); the connector step this fire added is only on the vendor status page, in the post of 2026-12-23. Move the eSentire citation to the secret and added-secrets clauses and cite https://status.clickdimensions.com/ for the connector clause, naming the two exempt connectors.
  class: attribution

#6 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim 9bb3c263eb · "(Oktopost and GoToWebinar need no action)"
  Low severity: the status page says "no action is needed at this time"; the bound was dropped. Write "need no action for now".
  class: modality

#11 · 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · claim d638ab2848 · "[QEMU issue tracker, 2026-12-22](https://gitlab.com/qemu-project/qemu/-/work_items/4940)"
  (low confidence) The GitLab API record for the issue gives created_at 2026-11-25T00:27Z and updated_at 2026-12-22T09:27Z, confidential false; the text ("because this issue will become public") suggests it was confidential until about 22 December, but the page states no date of its publication. Confirm 2026-12-22 is the date it became public, or say the report was filed 25 November and made public later.
  class: date

### F8 Needs more research

#7 · 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · claim ba916f273b, 4c70ac86ae · "Debian lists its unstable qemu package as unfixed ... and Ubuntu 24.04 shows "Needs evaluation""
  The same Debian tracker table marks bookworm (and bookworm security), trixie (and trixie security) and forky/sid all "vulnerable", and the Ubuntu table shows "Needs evaluation" for every release including 26.04 LTS, the one the reporter demonstrated. As written a Debian 12/13 operator can read only unstable as affected. State Debian 12 and 13 are vulnerable with no fixed build and Ubuntu has not yet evaluated any release, and name them in Exposure.
  class: scope

#8 · 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · "the guest programs for code execution and host root are not attached to the public report"
  The entry carries poc-public (tags and cves status) but the body never says what is public. The issue attaches a guest trigger program (vqreset.c, "Build the attached vqreset.c ... use it as /init") whose observer shows the kernel writing into freed memory, plus logs and "the attached patch against master". Say that a freed-memory trigger and an upstream patch are attached while the code-execution and host-root programs are not.
  class: exploitation

#9 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · "**Detection:** the application's activity is recorded in the Entra ID service-principal sign-in logs ... and review whether the application owner's account ... was used to add secrets to other applications"
  The vendor post of 2026-12-23 gives the post-compromise checks the entry drops: in audit logs, "secrets or certificates added to any application registration, new application registrations, new owners added to an application, and new permissions or consents that you do not recognise", sign-ins of any Teams Webinar connector app registration, and each connector provider audit log. Add the registration, owner, consent and Teams Webinar checks to Detection or the new section.
  class: actions

### F9 Surface contradiction

#10 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim 4c4a98ed89 · "asked customers to replace or revoke them, rotate the Entra ID client secret and review activity from 18 December"
  The changelog summary relays "rotate the Entra ID client secret" alone, while the section and actions keep the vendor earlier and still-posted instruction not to create or enter a replacement in Click ("Do not create or enter a replacement secret into Click until we confirm it is safe"). A reader acting on the summary would enter a new secret. Add the caveat, e.g. "delete the old secret; the earlier post still says to enter no new one in Click".
  class: actions

### F14 Quantifier without source

#5 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim 2c510fc665 · "revoke the credentials of every Click connector in use at its provider"
  The vendor post says "If you use any of these connectors, no action is needed at this time: Oktopost ... and GoToWebinar", and the entry own section says they need no action. The action, which readers execute on its own, says "every Click connector". Say "every connector the vendor lists (not Oktopost or GoToWebinar)".
  class: scope

### F16 Org-triage or priority miscalibration

#12 · 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup · "priority: notable"
  (low confidence) Priority was not changed by this fire, but the entry is KEV-listed, exploitation-reported in targeted attacks on widely deployed government devices, and its own action says to roll out "ahead of the normal cycle" and move iOS 26 iPhones now; that reads as the high bar (plausible exposure, decision within 7 days). Consider high.
  class: exploitation

### Verdict

NEEDS_FIXES (truth: 6, editorial: 4, advisory: 2)

Coverage: no missed angle found within this shard (whole-run checks 19 and 20 belong to shard s1)
Claims: 39 in scope, 39 with a verdict row (F14 1, F3 7, ok 31)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest
  claim_id: "df112923c5"
  url_or_quote: "into host root on Proxmox VE 9.2, where QEMU runs as root without seccomp, on Debian 13 and Ubuntu 26.04, and on AlmaLinux 10.2 together with a separate libvirt bug"
  summary: 'The issue says "Proxmox VE 9.2 directly (...), and Debian 13 (10 of 10), Ubuntu 26.04 (...) and AlmaLinux 10.2 with SELinux enforcing (10 of 12) together with a libvirt bug": the separate libvirt bug is needed for Debian 13 and Ubuntu 26.04 too, not only AlmaLinux. The entry therefore tells Debian and Ubuntu admins the QEMU flaw alone gives host root. Rewrite as: host root on Proxmox VE 9.2 directly; on Debian 13, Ubuntu 26.04 and AlmaLinux 10.2 only together with a separate libvirt bug.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest
  claim_id: ["0d3c031468", "5f6429c023", "cea5b8521a"]
  url_or_quote: "title 'lets guest root reach the KVM host'; headline 'lets guest root take over the KVM host'; summary 'lets root inside a KVM guest ... gain code execution on the host'"
  summary: 'Proxmox says the bug "could be exploited ... resulting in code execution as root on the host" and Red Hat "This could lead to a denial of service or host code execution"; all three surfaces say a flat "lets". The headline also says "take over the KVM host" for all KVM hosts, while Red Hat says an escaped guest on RHEL "gains only the privileges of this confined context" and the issue needs a second libvirt bug for root on Debian, Ubuntu and AlmaLinux. Use "could let", and bind root/takeover to Proxmox VE (e.g. "could give guest root host root on Proxmox VE").'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest
  claim_id: "92b6ec958e"
  url_or_quote: "On other KVM hosts treat guest root as a possible route to the host until the distribution ships a build, and keep sVirt confinement enforced, which limits an escape to the QEMU context"
  summary: 'Red Hat states the containment only for its own product ("On Red Hat Enterprise Linux, QEMU processes run under libvirt ... confined by SELinux to a per-guest sVirt domain"), and the reporter says he reached host root on AlmaLinux 10.2 "with SELinux enforcing" (and on Debian 13 and Ubuntu 26.04) by adding a libvirt bug. The takeaway applies the limit to every other KVM host and resolves that contradiction silently. Scope it to RHEL and say the reporter reports bypassing it through a separate libvirt bug.'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "d292b94e47"
  url_or_quote: "delete the Click client secret now and keep it deleted until the vendor says otherwise, revoke the connector credentials held by each provider, then check for secrets added ... ([eSentire, 2026-12-21])"
  summary: 'The cited eSentire advisory (datePublished and dateModified 2026-12-21) has no mention of connectors at all (grep of extract and raw page: none); the connector step this fire added is only on the vendor status page, in the post of 2026-12-23. Move the eSentire citation to the secret and added-secrets clauses and cite https://status.clickdimensions.com/ for the connector clause, naming the two exempt connectors.'
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "2c510fc665"
  url_or_quote: "revoke the credentials of every Click connector in use at its provider"
  summary: 'The vendor post says "If you use any of these connectors, no action is needed at this time: Oktopost ... and GoToWebinar", and the entry own section says they need no action. The action, which readers execute on its own, says "every Click connector". Say "every connector the vendor lists (not Oktopost or GoToWebinar)".'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "9bb3c263eb"
  url_or_quote: "(Oktopost and GoToWebinar need no action)"
  summary: 'Low severity: the status page says "no action is needed at this time"; the bound was dropped. Write "need no action for now".'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest
  claim_id: ["ba916f273b", "4c70ac86ae"]
  url_or_quote: "Debian lists its unstable qemu package as unfixed ... and Ubuntu 24.04 shows \"Needs evaluation\""
  summary: 'The same Debian tracker table marks bookworm (and bookworm security), trixie (and trixie security) and forky/sid all "vulnerable", and the Ubuntu table shows "Needs evaluation" for every release including 26.04 LTS, the one the reporter demonstrated. As written a Debian 12/13 operator can read only unstable as affected. State Debian 12 and 13 are vulnerable with no fixed build and Ubuntu has not yet evaluated any release, and name them in Exposure.'
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest
  url_or_quote: "the guest programs for code execution and host root are not attached to the public report"
  summary: 'The entry carries poc-public (tags and cves status) but the body never says what is public. The issue attaches a guest trigger program (vqreset.c, "Build the attached vqreset.c ... use it as /init") whose observer shows the kernel writing into freed memory, plus logs and "the attached patch against master". Say that a freed-memory trigger and an upstream patch are attached while the code-execution and host-root programs are not.'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  url_or_quote: "**Detection:** the application's activity is recorded in the Entra ID service-principal sign-in logs ... and review whether the application owner's account ... was used to add secrets to other applications"
  summary: 'The vendor post of 2026-12-23 gives the post-compromise checks the entry drops: in audit logs, "secrets or certificates added to any application registration, new application registrations, new owners added to an application, and new permissions or consents that you do not recognise", sign-ins of any Teams Webinar connector app registration, and each connector provider audit log. Add the registration, owner, consent and Teams Webinar checks to Detection or the new section.'
- code: F9
  category: surface-contradiction
  class: actions
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "4c4a98ed89"
  url_or_quote: "asked customers to replace or revoke them, rotate the Entra ID client secret and review activity from 18 December"
  summary: 'The changelog summary relays "rotate the Entra ID client secret" alone, while the section and actions keep the vendor earlier and still-posted instruction not to create or enter a replacement in Click ("Do not create or enter a replacement secret into Click until we confirm it is safe"). A reader acting on the summary would enter a new secret. Add the caveat, e.g. "delete the old secret; the earlier post still says to enter no new one in Click".'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest
  claim_id: "d638ab2848"
  url_or_quote: "[QEMU issue tracker, 2026-12-22](https://gitlab.com/qemu-project/qemu/-/work_items/4940)"
  summary: '(low confidence) The GitLab API record for the issue gives created_at 2026-11-25T00:27Z and updated_at 2026-12-22T09:27Z, confidential false; the text ("because this issue will become public") suggests it was confidential until about 22 December, but the page states no date of its publication. Confirm 2026-12-22 is the date it became public, or say the report was filed 25 November and made public later.'
- code: F16
  category: org-triage
  class: exploitation
  entry: 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup
  url_or_quote: "priority: notable"
  summary: '(low confidence) Priority was not changed by this fire, but the entry is KEV-listed, exploitation-reported in targeted attacks on widely deployed government devices, and its own action says to roll out "ahead of the normal cycle" and move iOS 26 iPhones now; that reads as the high bar (plausible exposure, decision within 7 days). Consider high.'
```

## Retro

The GitLab issue page states no date in the extract; its API record was needed to see the 2026-11-25 creation date.
Claim passages matched by word overlap missed the reporter's Proxmox-direct versus libvirt-bug contrast; reading the whole issue once settled it.
none further

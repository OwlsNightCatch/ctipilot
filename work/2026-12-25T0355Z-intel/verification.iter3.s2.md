**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-25T05:01:56Z · ended_at=2026-12-25T05:08:14Z · duration_seconds=378

## Verification report: 2026-12-25T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- 3 (F4 NFS2ROOT Defender takeaway): confirmed fixed; it now names Ubuntu generic 16.04+ and 20.04 HWE fixes, matching the Ubuntu page read fresh.
- 4 (F3 NFS2ROOT 16.04 Legacy Support): confirmed fixed in the section, cves fixed, action and record summary; the Ubuntu row reads 'via Legacy Support add-on'.
- 5 (F3 NFS2ROOT kernel list): confirmed fixed; 'among others' is carried and linux-aws-5.15, linux-gcp-5.15 (20.04) and linux-azure-nvidia (24.04) are listed vulnerable.
- 6 (F3 dbmilch Exposure hedge): confirmed fixed; 'could be affected' matches the customer letter's 'könnten'.
- 8 (F3 Movable Type 'Since 24 December'): confirmed fixed; summary says 'as Six Apart added on 24 December', body says 'observed by 24 December'.
- 15 (F11 anacron title): confirmed fixed; 'lets a planted file run as root' agrees with the disclosure.
- 16 (F11 anacron testing status): confirmed fixed; 'listed testing at 2.3-53' matches the tracker's version table, and the summary carries 25 December.

### F8 Needs more research

#1 · 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december · "**Exposure:** Hosts and images with anacron 2.3-46 through 2.3-53"
  The entry never says since when the backdoor shipped, so a responder cannot bound which past images and hosts were exposed. The cited oss-security post is titled 'backdoor in upstream anacron since Dec 2025' (https://seclists.org/oss-sec/2026/q4/1312) and the cited tracker lists 'Accepted anacron 2.3-46 (source) into unstable' under 2025-12-18 and '2.3-46 MIGRATED to testing' under 2025-12-22 (https://tracker.debian.org/pkg/anacron). Add to Exposure that the affected versions have been in Debian unstable since 18 December 2025 and testing since 22 December 2025, cited to the tracker.
  class: date

### F9 Surface contradiction

#2 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · "OpenShift CoreOS images for 4.12, 4.14, 4.16, 4.17, 4.18, 4.22 and 5.0"
  (low confidence) The cited Red Hat record (https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json), read fresh, also has a package_state row: 'Red Hat OpenShift Container Platform 5', package 'openshift/ose-rhel-coreos-10', fix_state 'Affected', beside the 5.0 fix for the ose-rhel-coreos-9 image (RHSA-2026:113675). cves[].fixed and the summary give 5.0 CoreOS images as fixed without it. Exposure is small (cluster nodes rarely run nfsd) and the wording predates this fire; if kept, say the 5.0 fix covers the RHEL 9 based image and the RHEL 10 CoreOS image of OpenShift 5 is still listed affected.
  class: scope

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 1)

Coverage: no missed angle found
Claims: 35 in scope, 35 with a verdict row (ok 35)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: date
  entry: 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december
  url_or_quote: "**Exposure:** Hosts and images with anacron 2.3-46 through 2.3-53"
  summary: "The entry never says since when the backdoor shipped, so a responder cannot bound which past images and hosts were exposed. The cited oss-security post is titled 'backdoor in upstream anacron since Dec 2025' (https://seclists.org/oss-sec/2026/q4/1312) and the cited tracker lists 'Accepted anacron 2.3-46 (source) into unstable' under 2025-12-18 and '2.3-46 MIGRATED to testing' under 2025-12-22 (https://tracker.debian.org/pkg/anacron). Add to Exposure that the affected versions have been in Debian unstable since 18 December 2025 and testing since 22 December 2025, cited to the tracker."
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  url_or_quote: "OpenShift CoreOS images for 4.12, 4.14, 4.16, 4.17, 4.18, 4.22 and 5.0"
  summary: "(low confidence) The cited Red Hat record (https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json), read fresh, also has a package_state row: 'Red Hat OpenShift Container Platform 5', package 'openshift/ose-rhel-coreos-10', fix_state 'Affected', beside the 5.0 fix for the ose-rhel-coreos-9 image (RHSA-2026:113675). cves[].fixed and the summary give 5.0 CoreOS images as fixed without it. Exposure is small (cluster nodes rarely run nfsd) and the wording predates this fire; if kept, say the 5.0 fix covers the RHEL 9 based image and the RHEL 10 CoreOS image of OpenShift 5 is still listed affected."
```

## Retro

The Ubuntu CVE page repeats every package per release, so verifying 'still vulnerable' lists needed a throwaway parser; a per-release status table in the fetch recipe would save those calls.
The OpenSec raw page is one very large JSON line; a plain grep of it overflows the console, so only -o windows are usable.

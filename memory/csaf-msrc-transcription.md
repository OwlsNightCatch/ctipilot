---
name: csaf-msrc-transcription
description: Open when you transcribe patch timing, scores, EPSS or an affected verdict from MSRC, Red Hat, OSV, EUVD or a CVE record.
type: feedback
area: pipeline
---

# Reading vulnerability records

## Rules

- **Read MSRC's `revisions[]` for patch timing** (`python3 tools/fetch_source.py msrc cve <CVE>` prints them). Why: a July-dated CVE can carry a June patch ("inadvertently left out of Patch Tuesday").
- **Transcribe the verdict field, never membership in a list.** Why: in every format the enumeration is the scope of assessment and a sibling field is the verdict. Red Hat's `package_state[]` (`securitydata/cve/<id>.json`) lists every product assessed, and the row's `fix_state` (`Affected`, `Not affected`, `Will not fix`) is the verdict. On 2026-08-19 a Keycloak "Not affected" shipped as "Affected with no fix".
- **Check the vector for `E:`, `RL:` or `RC:` before you call two scores contradictory.** Why: a displayed vendor score may be the temporal one.
- **Read every element of `cna.metrics`.** Why: a CNA that publishes CVSS 4.0 and 3.1 side by side gives parallel metrics, not a self-correction.
- **Never rank scores across CVSS versions.**
- **Do not read an OSV 404 on a product without a package ecosystem (Joomla extensions, firmware) as unreachable.** The CVE API has no ecosystem requirement: `python3 tools/fetch_source.py cve-record <CVE>`.

## Facts

- ENISA EUVD renders EPSS as a percentage, FIRST.org returns the probability. On 2026-09-06 EUVD gave `0.71` for CVE-2026-83548 and FIRST.org `0.00710`. The `enisa-euvd` recipe prints EUVD's figure unconverted.
- Only older entries carry `cves[].epss`. A correction converts the unit and keeps the entry's own as-of value, it never puts in today's number.

## Recorded elsewhere

- [pipeline.md](../docs/pipeline.md): the `cvss`, `cvss_version` and `epss` fields.
- [cti-run.md](../prompts/cti-run.md): CVE provenance, structured fields over prose, the CNA's base score.

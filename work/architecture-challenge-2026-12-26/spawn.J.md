# Lane J: standards crosswalk

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. Your report file is `work/architecture-challenge-2026-12-26/lanes/J.md`.

## Goal

One table for the operator's report. One row for each standard or practice below. Other lanes (A to I, K) run beside you and judge their own area in depth. You build the whole table from the standards' source texts and the repository. The commander will send you a follow-up message when the other lanes have finished, so that you can reconcile your rows with their evidence. Do not wait for them. Finish your own table first.

## Rows

From the lanes: FIRST CTI SIG curriculum (intelligence cycle, requirements), CTI-CMM, CVSS 4.0, EPSS, CISA KEV, CISA SSVC, the Admiralty system, ICD 203, ICD 206, a probability yardstick (PHIA), the CVE record format, CPE 2.3, package URL, CSAF 2.0, VEX, the OSV schema, OWASP Top 10 for LLM Applications, STIX 2.1, TAXII 2.1, the MISP core format, the OpenCTI data model, MITRE ATT&CK, MITRE D3FEND, ENISA's five properties of actionable information.

Your own rows, in depth: **ISO/IEC 27001:2022 control 5.7 (threat intelligence)** with ISO/IEC 27002 guidance where public summaries exist, **NIST SP 800-150** (Guide to Cyber Threat Information Sharing), **NIST Cybersecurity Framework 2.0** (the ID.RA subcategories on threat intelligence and vulnerabilities, and others that apply), **TLP 2.0** (FIRST), and **the reporting duties that bind the organization's sector in its country**. Take sector and country from `config/org-profile.yaml` (the shipped profile is a generic public example). Search by law and country, never by an organization's name. For the country in the profile, find the incident-reporting duty for critical infrastructure and public bodies, the data-breach notification duty, and any sector rule, each from the official text.

## Columns

What the standard asks (one or two lines, from the text you read, with the URL). What the platform does (`path:line` or a decision record). The state: **aligned**, **partly**, **not**, or **set aside by decision** with the record number. The evidence. And whether closing the gap would help a reader or only tick a box. A gap that helps no reader is named and left.

## Where to look

- `docs/adr/README.md` for decisions that set a standard aside (0001 no IOCs, 0007 no TLP gate, 0010 one rating, 0009 ATT&CK pinned).
- `docs/pipeline.md` for the data model, `site/stix_model.py`, `site/misp_model.py`, `tools/vuln*.py`, `tools/attack_data.py`, `config/org-profile.yaml`.
- For the reporting duties: does any entry kind, field or page help the organization meet a reporting deadline (for example by marking that an incident class is reportable)? If nothing does, say whether that would help a reader of this platform or belongs elsewhere.

## Method hints

- Read each standard's source text at least at the level of its requirements list. ISO texts are not public. Use the public control text summaries and mark the row "from public summaries".
- Be strict about "aligned": the platform does what the text asks, with evidence. "Partly" names the part that is missing.
- At most 40 rows. Keep each cell short. After the table, list the five gaps that would help a reader most and the gaps you name and leave.

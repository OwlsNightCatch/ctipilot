# Remediation applied after verifier iteration 1 (findings in verification.iter1.findings.yaml, numbered by list position)

Brotli entry (2026-11-07/cve-2026-111497-...):
- #0 F3 Apple citations: Defender takeaway now cites each device class to its own page (iPhone/iPad 149715, Macs 149718, Watch 149722, Vision Pro 149724, Apple TV 149721). verify: the clause.
- #3 F4 cves[].fixed: dropped the UMC IIS rule; the IIS request-filtering rule is now attributed to PCS neo only. verify: cves[].fixed and the Update section.
- #4 F14 "nearly all with no fix": now "none with a fix" in the body; the summary was rewritten and says none of the 28 SSA-678870 software products has a fix. verify: body para 1, summary.
- #5 F3 revision attached to both advisories: summary and body now attribute the 2026-11-24 revision to SSA-242944 only; SSA-678870 is described separately. verify: summary, body.
- #9 F3 "V3.20 P17.1": actions[0] now reads V3.20.17.1 (the 2026-11-12 section keeps the earlier wording as history). verify: actions[0].
- #15 F8: restored one clause in the takeaway for SSA-678870 (Teamcenter, Opcenter, Process Preparation X knowledge-base mitigations; Brotli blocked at the firewall for HyperLynx, PADS, Xpedition), cited to SSA-678870. To stay within 550 words the Mitel and Cisco paragraphs were trimmed. verify: takeaway, word count (main analysis now 511).
- #20 F11: title and summary shortened to the decision-relevant state. verify: both.
- #21 F11: Update section no longer refers to the 2026-11-12 section. verify: the section.
- #22 F11: the seven new product keys were added to entities[] and `entities` was added to the record's fields.

NFS2ROOT entry (2026-11-27/cve-2026-99362-...):
- #1 F3: ENISA record date corrected to 2026-11-28 in the body and in sources[]. verify: first paragraph and sources.
- #2 F3: Update section now says the 6.12 backport kernel for bookworm and the trixie, forky and sid kernels. verify: the section.

Booba entry (2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap):
- #6 F4: title, summary, body and Detection now say no victim has confirmed an entry route and relay Proven Data's unconfirmed RDP, phishing and no-EDR-host PowerShell report; the takeaway carries Proven Data's checklist (phishing-resistant MFA on remote access, RDP off the internet or behind a VPN or gateway requiring it). verify: those fields.
- #7 F3: "encrypted the plant's network" replaced by "hit" in title, summary, body and the registry records. verify: those.
- #8 F3: "managed-detection arm of Malwarebytes" removed (now "whose MDR service covered the local government's side"). verify: body para 1.
- #18 F12: verification set to single-source (incident rests on ThreatDown alone; the profile has two further sources, stated in sourcing_note). verify: verification, sourcing_note.

WP Rocket entry (2026-11-29/wp-rocket-cve-2026-125812-unauthenticated-php-file-write):
- #11 F3: the several-operators statement is now Patchstack's own undated statement, not tied to 2026-11-26. verify: body para 2.
- #12 F5: Exposure now says the version and the two features are readable in the plugin list and the WP Rocket settings. verify: Exposure.
- #13 F5: "CVSS 3.1" dropped (Patchstack says CVSS 9.8). verify: title and summary.
- #23 F11: sourcing_note cut to two sentences, CWE note removed. verify: sourcing_note.

CSIRT Italia entry (2026-11-29/csirt-italia-ai-agent-bulletin-deepseek-harness-pentagi):
- #10 F3: the observed-cases clause split in two, each cited; the real-time malicious code now attaches to the observed campaigns. verify: body para 1.
- #16 F8: kept cves[] empty (declined to carry 38 CVE records in a threat entry); the takeaway now says the table with its PoC and exploitation flags exists only on the bulletin page. verify: takeaway.

NoMachine entry (2026-11-29/nomachine-personal-edition-windows-installer-trojanised):
- #14 F5 uncited websocket sentence: Detection sentence now cites SU11X00294. verify: Detection.
- #17 F8: payload impact sentence added from AR11X01397 (remote-access tool; run commands with administrator rights; read, copy, change, delete files; view the screen). verify: body.
- #19 F7: entry cut to one narrative paragraph plus four short labelled lines; kept at routine. verify: the whole entry.
- #24 F11: the installer file name replaced by "the 10.2.3 Windows installer" / "that installer". verify: body, title.

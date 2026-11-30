---
schema: 1
kind: threat
title: "Hunt.io: exposed attacker directories show a crew staging a Swiss tax office's domain-controller database through ntdsutil install-from-media, a Java loader posing as the SQL Server JDBC driver and an exploit kit for edge services; the Swiss victim is unnamed, the access route is not shown and complete transfer is unconfirmed"
headline: "Crew staged a Swiss tax office's AD database; CloudSEK ties it to a Rhysida affiliate, Hunt.io names no group"
summary: >
  Hunt.io recovered three exposed attacker directories and reports a domain-controller workflow against "a Swiss tax office": a log of ntdsutil install-from-media creation and a script that copies the Active Directory database and registry hives from a controller share to staging. Complete off-host transfer is not confirmed, the victim is unnamed and the access route is not shown. Hunt.io assesses a financially motivated, Chinese-speaking, Southeast Asia-based crew and names no group, while CloudSEK, from a separate server, says the same infrastructure and victims belong to a Russian-speaking Rhysida ransomware affiliate whose ransomware stage it describes: Defender disabled by Group Policy, Veeam backups deleted before encryption and exfiltration with AzCopy to its own Azure storage.
discovered_at: "2026-11-28T05:01:00Z"
updated_at: "2026-11-30T04:28:01Z"
event_date: "2026-11-25"
run_id: 2026-11-28T0355Z-intel
priority: notable
immediate_action: null
tags: [organized-crime, ransomware]
regions: [switzerland, us]
sectors: [public-sector]
entities: ["product:microsoft-active-directory", "actor:rhysida"]
techniques: [T1003.003, T1039, T1557.001, T1059.003, T1071.001, T1219, T1078, T1133, T1190, T1003.006, T1484.001, T1685, T1490, T1486, T1567.002, T1053.005, T1021.002]
affected_products: ["Microsoft Active Directory", "Metabase"]
cves: []
sources:
  - url: "https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms"
    publisher: "Hunt.io"
    date: "2026-11-25"
    role: primary
  - url: "https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks"
    publisher: "CloudSEK TRIAD"
    date: "2026-11-29"
    role: corroborating
closed_sources: []
evidence:
  - quote: "a Bangladeshi university's Kerberos material exported at scale, and a Swiss tax office's domain database and hives staged off an internal share. Neither is US."
    publisher: "Hunt.io"
    source_url: "https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms"
  - quote: "A log reports ntdsutil install-from-media creation; a script copies the domain database and registry hives from a controller share to staging, XOR-decoding bytes with 0xA5, then requests IFM removal."
    publisher: "Hunt.io"
    source_url: "https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms"
  - quote: "Complete off-host transfer is not independently confirmed."
    publisher: "Hunt.io"
    source_url: "https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms"
  - quote: "University material already contains monitoring access and credentials; the Swiss output begins after execution is available. Neither explains how access was first obtained."
    publisher: "Hunt.io"
    source_url: "https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms"
  - quote: "Their presence establishes availability, not successful operation against any named target."
    publisher: "Hunt.io"
    source_url: "https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms"
  - quote: "We read this as a Chinese-speaking, Southeast Asia-based cybercrime operation running a Russian-authored toolkit."
    publisher: "Hunt.io"
    source_url: "https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms"
  - quote: "Both collections also reference the same victims, including the US manufacturer and the Swiss tax office described in Hunt.io’s report."
    publisher: "CloudSEK TRIAD"
    source_url: "https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks"
  - quote: "linking the operation Hunt.io documented to a Russian-speaking Rhysida ransomware affiliate"
    publisher: "CloudSEK TRIAD"
    source_url: "https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks"
  - quote: "Every confirmed foothold came from leaked credentials, default passwords or an unpatched application."
    publisher: "CloudSEK TRIAD"
    source_url: "https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks"
  - quote: "schedules a backup-deletion task that searches mounted drives for Veeam backup files and deletes them. Encryption only starts after deletion reports completion."
    publisher: "CloudSEK TRIAD"
    source_url: "https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks"
verification: single-source
sourcing_note: >
  Each vendor is the only source for its own claim: Hunt.io's recovered files for the Swiss victim's material and CloudSEK's separately recovered server for the Rhysida attribution, and CloudSEK names the Swiss tax office in one sentence with no further detail. The report calls the victim only "a Swiss tax office", so the level of government is not stated; Hunt.io calls its attribution not validated and CloudSEK's is an inference from shared infrastructure and victims, Russian-language operator notes and Rhysida encryptor builds.
confidence: medium
references: ["2026-08-09/metabase-unauth-sqli-zeroday-exploited-framework-tally"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 3
watchlist_hit: false
actions: []
updates:
  - at: "2026-11-30T04:28:01Z"
    run_id: 2026-11-30T0355Z-intel
    type: update
    summary: >
      CloudSEK, which analysed a separate exposed staging server of a Rhysida ransomware affiliate, says
      its infrastructure and victims overlap Hunt.io's directories, the Swiss tax office included, and
      reads the operation as that Russian-speaking affiliate's, where Hunt.io had named no group; the
      Swiss victim still rests on Hunt.io's recovered files.
    fields: [affected_products, body, entities, evidence, headline, references, sources, sourcing_note, summary, tags, techniques]
migrated_from: null
---

Hunt.io recovered the contents of three exposed open directories and, reading the operators' own files, reports a domain-controller workflow against a Swiss tax office: a log records ntdsutil install-from-media creation, and a script copies the domain database and registry hives from a controller share to staging, decodes them with a single-byte XOR and requests removal of the media ([Hunt.io, 2026-11-25](https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms)). Hunt.io says complete off-host transfer is not independently confirmed, that an NTLM-relay run against an internal LDAP service belongs to the same environment and that the Swiss output begins after code execution was available, so the first access is not shown ([Hunt.io, 2026-11-25](https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms)).

The same files hold a Java class registered as a `java.sql.Driver` service provider that poses as Microsoft's SQL Server JDBC driver: its boot routine runs when an application loads the JAR and either polls an HTTPS endpoint on TCP 8443 for commands passed to `cmd.exe` or unpacks an Apollo-derived Windows executable under the Java temp directory ([Hunt.io, 2026-11-25](https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms)). Hunt.io also lists a Poseidon-derived Linux implant, a commercial employee-monitoring product that the operators drive with custom clients, and staged exploits for Citrix NetScaler (CVE-2025-5777), FreePBX (CVE-2025-57819) and PHP2Shell (CVE-2026-109618 and CVE-2026-109619), which it says show availability, not successful use against any target ([Hunt.io, 2026-11-25](https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms)).

Hunt.io reads the operation as a Chinese-speaking, Southeast Asia-based crew running a Russian-authored toolkit and names no group ([Hunt.io, 2026-11-25](https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms)). CloudSEK, which recovered a separate staging server of a Rhysida ransomware affiliate, says a proxy and the Mythic host from Hunt.io's report appear in that operator's tooling and that both collections reference the same victims, and it reads the operation as the Russian-speaking affiliate's ([CloudSEK, 2026-11-29](https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks)). In CloudSEK's account the footholds came from leaked VPN credentials on gateways without MFA, a default administrator password and one unpatched Metabase flaw, CVE-2026-72898; the operator then stole domain credentials, disabled Defender through a Group Policy object, deleted Veeam backup files before encrypting and exfiltrated with AzCopy to attacker-controlled Azure Blob storage ([CloudSEK, 2026-11-29](https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks)).

**Exposure:** Active Directory domain controllers and Java application servers that load third-party JARs ([Hunt.io, 2026-11-25](https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms)); in CloudSEK's account, VPN gateways without MFA, Metabase instances exposed to CVE-2026-72898 ([CloudSEK, 2026-11-29](https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks)).

**Detection:** on domain controllers, ntdsutil install-from-media creation that no administrator requested, and NTLM relay and coercion activity; on Java application servers, a JAR whose service-provider descriptor names a `com.microsoft.sqlserver.jdbc` class that matches no vendor build, `java` writing an executable under the temp directory and starting a child process, and HTTPS polling to TCP 8443 ([Hunt.io, 2026-11-25](https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms)). For the ransomware stage, Group Policy changes that disable Defender, add exclusions or plant scheduled tasks while raising the policy version number, scheduled tasks created over administrative shares that delete Veeam backup files, and AzCopy on servers or large outbound transfers to Azure Blob storage accounts the organisation does not own ([CloudSEK, 2026-11-29](https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks)).

**Defender takeaway:** hunt domain controllers for install-from-media creation and share-staged copies of the directory database and hives, and enforce SMB signing and LDAP channel binding against the relay and coercion tooling ([Hunt.io, 2026-11-25](https://hunt.io/blog/open-directory-us-hospital-manufacturer-law-firms)); because CloudSEK ties the crew to a ransomware affiliate, a hit may precede encryption, so check Defender Group Policy changes, backup immutability and AzCopy egress in the same pass. The Swiss victim rests on Hunt.io's recovered files, with no Swiss body or the victim commenting.

## Update — 2026-11-30T04:28:01Z

CloudSEK TRIAD published on 2026-11-29 its analysis of a Rhysida ransomware affiliate's exposed staging server and says the infrastructure and victims overlap the Hunt.io directories, the Swiss tax office among them, and reads the Hunt.io activity as that Russian-speaking affiliate's, where Hunt.io had read a Chinese-speaking crew and named no group ([CloudSEK, 2026-11-29](https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks)). CloudSEK names the Swiss tax office in one sentence and gives no further detail on it, so the Swiss victim still rests on Hunt.io's recovered files and no Swiss body or other outlet has confirmed it.

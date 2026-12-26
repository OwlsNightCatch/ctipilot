U="https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-"
OUT=[]
def e(i,*pairs):
    OUT.append("=== entry "+i)
    for o,n in pairs:
        OUT.extend(["--- replace",o,"--- with",n])
e("2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce",
 ("come only with Ubuntu Pro ([Ubuntu, 2026-11-18](https://ubuntu.com/security/CVE-2026-114938))",
  "come only with Ubuntu Pro, as of 26 December ([Ubuntu, 2026-11-18](https://ubuntu.com/security/CVE-2026-114938))"))
e("2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina",
 ("attackers also try already-fixed flaws in older versions, so check an appliance that ran below 15.1.2 for more than this one (",
  "SEPPmail says attackers also try already-fixed flaws in older versions and urges upgrading ("))
e("2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync",
 ("Any PHP file in `/wp-content/uploads/elementor/forms/` is a strong sign of compromise; if one is there, look for backdoors (",
  "Where the upload folder holds a PHP file, look for backdoors as well ("))
e("2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw",
 (f"Other advisories of 21 December fix host file writes by malicious containers (pve-container 6.1.30, lxc-pve 7.0.0-3) ([Proxmox, 2026-12-21]({U}878807)) and through remote migration",
  f"Other advisories of 21 December fix host file writes by malicious containers that use host-managed DHCP (pve-container 6.1.30, lxc-pve 7.0.0-3) ([Proxmox, 2026-12-21]({U}878807)) or are backed up in suspend mode ([Proxmox, 2026-12-21]({U}878806)), and through remote migration"),
 ("and the file-write flaws any node running untrusted containers or migrating guests",
  "and the file-write flaws any node running untrusted containers that use host-managed DHCP or are backed up in suspend mode, or migrating guests"),
 (f'  - url: "{U}878807"\n    publisher: "Proxmox (PSA-2026-00132-1)"',
  f'  - url: "{U}878806"\n    publisher: "Proxmox (PSA-2026-00131-1)"\n    date: "2026-12-21"\n    role: corroborating\n  - url: "{U}878807"\n    publisher: "Proxmox (PSA-2026-00132-1)"'),
 ("Proxmox states each flaw and fixed package in its own advisories; the default-configuration prerequisites and log traces of the console flaws come from the reporter's advisory, and the scores from the CVE records VulnCheck assigned. Only the console advisory names CVE ids.",
  "Proxmox's advisories state flaws and fixed packages; console prerequisites and traces come from the reporter and StepSecurity, VE 8/7 status from StepSecurity, scores from VulnCheck's CVE records. Only the console advisory names CVE ids."))
e("2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce",
 ("The timeline is what puts this in scope now rather than in July. Wordfence's published timeline","Wordfence's published timeline"))
e("2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition",
 ("and review access and network logs for unusual activity.\"","and check the RTE Web host's network logs for connections to addresses that are not configured hosts.\""),
 ('fixed: "10.3.1.5 (RTE Web and Web Deployment Manager)"','fixed: "10.3.1.5 (RTE Web)"'))
e("2026-12-26/adminer-unauthenticated-remote-code-execution-through",
 ("Compare the Adminer files with known-good copies and, if they changed, rotate the database logins entered through them (",
  "Compare the Adminer files with known-good copies and change database logins from any installation that may have been tampered with ("))
e("2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december",
 ("can run one specific payload as\n  root. Fixed builds","can run one specific payload as\n  root from a file a local user places. Fixed builds"),
 ('affected_products: ["Debian GNU/Linux", "Ubuntu"]','affected_products: ["Debian GNU/Linux", "Kali Linux", "Ubuntu"]'))
B="https://blog.redteam-pentesting.de/2026/docusnap-deserialization/"
A="https://www.redteam-pentesting.de/advisories/rt-sa-2026-002"
e("2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command",
 (f"the advisory includes a proof of concept ([RedTeam Pentesting, 2026-12-08]({A})).",
  f"the advisory includes a proof of concept ([RedTeam Pentesting, 2026-12-08]({A})). The server RedTeam tested held a highly privileged Active Directory service account with a path to Domain Admin ([RedTeam Pentesting, 2026-12-08]({B}))."),
 (f"the upload endpoint is on the HTTPS API, port 9001 ([RedTeam Pentesting, 2026-12-08]({A})).",
  f"the upload endpoint is on the HTTPS API, port 9001 ([RedTeam Pentesting, 2026-12-08]({A})). The fix moves discovery authentication to per-discovery keys, which `LegacyAuthEnabled` can disable: leave it off ([RedTeam Pentesting, 2026-12-08]({B}))."),
 ("**Detection:** requests to `/Discovery/UploadSnapshot/` on port 9001 from hosts that are not discovery clients, and command interpreters started by the Docusnap server process.",
  f"**Detection:** calls to the `OnlineDiscovery` SignalR endpoint and to `/Discovery/UploadSnapshot/` (port 9001) from hosts that are not discovery clients, uploaded file names starting `DBG_`, which skip encryption ([RedTeam Pentesting, 2026-12-08]({A})), and command interpreters started by the Docusnap server process."),
 (f'  - url: "https://www.docusnap.com/de/on-premises/docs/release-notes/2026-10-27/"',
  f'  - url: "{B}"\n    publisher: "RedTeam Pentesting (blog)"\n    date: "2026-12-08"\n    role: corroborating\n  - url: "https://www.docusnap.com/de/on-premises/docs/release-notes/2026-10-27/"'),
 ('  - "Upgrade Docusnap Server to 15.0.528.26302 or 14.0.2895.26300."',
  '  - "Upgrade Docusnap Server to 15.0.528.26302 or 14.0.2895.26300, and leave `LegacyAuthEnabled` off."'))
e("2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip",
 ("It predates the CVE record published on 25 December ([ENISA EUVD, 2026-12-25](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167280)).",
  "RSA's advisory predates the CVE record of 25 December ([RSA, 2026-11-16](https://community.rsa.com/s/article/RSA-2026-21-Critical-Security-Update-for-RSA-Authentication-Manager); [ENISA EUVD, 2026-12-25](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167280))."),
 ("\n\n**Defender takeaway:** treat CT-KIP as open to anyone who can reach the Web Tier, and patch ahead of the regular cycle.",""))
M="https://www.mongodb.com/docs/ops-manager/current/tutorial/upgrade-ops-manager/"
e("2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password",
 ('"Upgrade Ops Manager to 8.0.29 or 9.0.3, and move 7.0 installations, now end of life, to 8.0.29 or 9.0.3; 7.0.23 closes CVE-2026-159120 only as a stopgap."',
  '"Upgrade Ops Manager to 8.0.29 or 9.0.3; 7.0 is end of life: take it to its latest patch, at least 7.0.23 (closes CVE-2026-159120), then on to 8.0.29."'),
 (f"MongoDB's alerts list further Ops Manager flaws fixed in the same releases",
  f"A 7.0 installation goes to the latest 7.0 patch before 8.0, and to 9.0 only from 8.0 ([MongoDB, 2026-12-26]({M})). MongoDB's alerts list further Ops Manager flaws fixed in the same releases"),
 ('  - url: "https://www.bleepingcomputer.com/news/security/critical-mongodb-ops-manager-flaw-lets-hackers-reset-admin-passwords/"',
  f'  - url: "{M}"\n    publisher: "MongoDB (Ops Manager upgrade guide, undated)"\n    date: "2026-12-26"\n    role: corroborating\n  - url: "https://www.bleepingcomputer.com/news/security/critical-mongodb-ops-manager-flaw-lets-hackers-reset-admin-passwords/"'))
e("2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins",
 ("PHP files (`.php`, or `.PHTML`, `.php7` or `.php.` where a site rejects `.php`)","PHP files (`.php`, `.phar`, or `.PHTML`, `.php7` or `.php.` where a site rejects `.php`)"),
 ("The Contact Form 7 uploader up to 1.3.9.7 (","The Contact Form 7 uploader up to 1.3.9.7 with custom blacklist types configured ("),
 ('affected: "Drag and Drop Multiple File Upload for Contact Form 7 up to and including 1.3.9.7"','affected: "Drag and Drop Multiple File Upload for Contact Form 7 up to and including 1.3.9.7, with custom blacklist types configured"'))
open("work/2026-12-26T0355Z-intel/records/batch.7.txt","w").write("\n".join(OUT)+"\n")

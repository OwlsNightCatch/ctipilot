# writes batch.2.txt from (entry id, [(old, new), ...]); each old must occur exactly once
import pathlib, sys
root = pathlib.Path('/home/user/ctipilot')
out, bad = [], []
CUR = None
def entry(eid): 
    global CUR
    CUR = eid
    out.append(f'=== entry {eid}')
def sub(old, new):
    n = (root / 'entries' / f'{CUR}.md').read_text().count(old)
    if n != 1:
        bad.append((CUR, n, old[:80]))
    out.extend(['--- replace', old, '--- with', new])

# WordPress
entry('2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins')
CEN = '([Censys, 2026-12-23](https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/))'
sub('title: "Scripted mass exploitation of WordPress file-upload plugins:', 'title: "Scripted mass exploitation of WordPress plugins:')
sub('headline: "Scripted attacks on WordPress upload plugins, one unpatched: check upload folders for webshells"',
    'headline: "Scripted attacks on WordPress plugins, one unpatched: check /wp-content/ for webshells"')
sub('''  An operator scripted unauthenticated uploads against WordPress file-upload plugins and planted webshells on a
  few sites, Censys reports. Patch the plugins and check upload folders.''',
    '''  An operator scripted unauthenticated attacks against WordPress plugins and planted webshells on a few sites,
  Censys reports. Patch, remove LocateAndFilter, which has no fix, and check /wp-content/.''')
P1 = 'https://patchstack.com/database/wordpress/plugin/ninja-forms-uploads/vulnerability/wordpress-ninja-forms-file-uploads-plugin-3-3-34-unauthenticated-arbitrary-file-upload-vulnerability'
P2 = 'https://patchstack.com/database/wordpress/plugin/ninja-forms-uploads/vulnerability/wordpress-ninja-forms-file-uploads-plugin-3-3-36-unauthenticated-arbitrary-file-deletion-vulnerability'
sub('''    publisher: "WordPress.org plugin directory"
    date: "2026-12-04"
    role: corroborating''', f'''    publisher: "WordPress.org plugin directory"
    date: "2026-12-04"
    role: corroborating
  - url: "{P1}"
    publisher: "Patchstack"
    date: "2026-10-01"
    role: corroborating
  - url: "{P2}"
    publisher: "Patchstack"
    date: "2026-11-11"
    role: corroborating''')
sub('"Upgrade Ninja Forms File Uploads to 3.3.27, the Contact Form 7 uploader to 1.3.9.8 or later and Podlove to 4.5.2; remove LocateAndFilter, which has no patch."',
    '"Upgrade Ninja Forms File Uploads to 3.3.37 or later, the Contact Form 7 uploader to 1.4.2 or later and Podlove to 4.5.2 or later; remove LocateAndFilter, which has no patch."')
sub('The plugins used include Ninja Forms File Uploads (CVE-2026-0740), the Contact Form 7 uploader (CVE-2026-5718), Podlove (CVE-2026-13001), Elementor Pro, Forminator and Locate and Filter, for which Censys lists no CVE',
    'The plugins targeted include Ninja Forms File Uploads (CVE-2026-0740), the Contact Form 7 uploader (CVE-2026-5718), Podlove (CVE-2026-13001), Elementor Pro (CVE-2026-32475), Forminator (CVE-2026-15748) and Locate and Filter, for which Censys lists no CVE')
sub('([SecurityWeek, 2026-04-08](https://www.securityweek.com/hackers-targeting-critical-ninja-forms-bug-that-exposes-wordpress-sites-to-takeover/)); the Contact Form 7',
    f'([SecurityWeek, 2026-04-08](https://www.securityweek.com/hackers-targeting-critical-ninja-forms-bug-that-exposes-wordpress-sites-to-takeover/)); later unauthenticated upload and file-deletion flaws are fixed in 3.3.35 ([Patchstack, 2026-10-01]({P1})) and 3.3.37 ([Patchstack, 2026-11-11]({P2})); the Contact Form 7')
sub('fixed in 1.3.9.8 per its changelog ([WordPress.org, 2026-11-22](https://wordpress.org/plugins/drag-and-drop-multiple-file-upload-contact-form-7/))',
    'fixed in 1.3.9.8, with 1.3.9.9 closing another unauthenticated code execution and 1.4.2 hardening upload checks ([WordPress.org, 2026-11-22](https://wordpress.org/plugins/drag-and-drop-multiple-file-upload-contact-form-7/))')
sub(f'''**Detection:** search from 12 December {CEN}:

- PHP files in upload folders, including `.PHTML`, `.php7` and `.php.` names.
- Webshell copies kept outside folders that a plugin cleans, for example in `/wp-content/`, and re-uploads after hourly cleanup.
- `.htaccess` files in upload folders that turn PHP execution back on.
- Web logs for unauthenticated upload requests to plugin endpoints followed by requests for the stored file.''',
    f'''**Detection:** for this operator, search from 12 December {CEN}:

- PHP files anywhere under `/wp-content/`, including `/wp-content/cache/podlove/`, with `.PHTML`, `.php7` and `.php.` names.
- Webshell copies kept outside folders that a plugin cleans, and re-uploads after hourly cleanup.
- `.htaccess` files in upload folders that turn PHP execution back on.
- Web logs for unauthenticated requests to plugin endpoints followed by requests for the stored file, and outbound fetches by the web server (Podlove).''')

# RSA
entry('2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip')
RSA = '([RSA, 2026-11-16](https://community.rsa.com/s/article/RSA-2026-21-Critical-Security-Update-for-RSA-Authentication-Manager))'
EUVD = '([ENISA EUVD, 2026-12-25](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167280))'
sub('  attacker run code. Patch the primary, every replica and every Web Tier, or disable CT-KIP.',
    '  attacker run code. Patch the primary, every replica and every Web Tier; if that must wait, disable or filter\n  CT-KIP as RSA describes.')
sub('event_date: "2026-12-25"', 'event_date: "2026-11-16"')
sub('''  - id: CVE-2026-90436
    cvss: "9.8"''', '''  - id: CVE-2026-90436
    cvss: null''')
sub('or have a WAF or reverse proxy validate CT-KIP requests against the CtkipService WSDL."',
    'or, where a WAF or reverse proxy already exists, block direct CT-KIP traffic to the Web Tier and have it validate requests against the CtkipService WSDL."')
sub(f'The CVE record of CVE-2026-103052 calls it a related issue to the Axis flaw CVE-2026-90436 {EUVD}.',
    f"RSA's advisory lists both CVE-2026-103052 and the Axis flaw CVE-2026-90436 {RSA}. Last modified on 16 November, it predates the CVE record published on 25 December {EUVD}.")
sub('for CT-KIP requests from sources that should not be provisioning tokens, and process starts under the web application server. No source has published a sign of exploitation.',
    'for CT-KIP requests carrying a SOAP fault, the delivery CISA describes for the Axis flaw ([CISA KEV, 2026-12-23](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)), where request bodies are logged, and process starts under the web application server.')

# Rocket
entry('2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition')
RK = '([Rocket Software, 2026-12-16](https://community.rocketsoftware.com/rocket-host-access-24/rocket-te-web-rte-web-and-rocket-web-deployment-manager-wdm-security-vulnerability-36712))'
sub('Rocket Software says RTE Web, its browser-based terminal emulator,', "Rocket Software's notice, updated 22 December, says RTE Web, its browser-based terminal emulator,")
sub('([ENISA EUVD, 2026-12-18](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-161232)), and Rocket TE Desktop deployments managed through WDM; RTE Desktop itself needs no upgrade',
    "([ENISA EUVD, 2026-12-18](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-161232)). Rocket's first notice said all releases; Rocket TE Desktop deployments managed through WDM are affected too, and RTE Desktop itself needs no upgrade")
sub('''**Detection:** RTE Web and network logs for WebSocket sessions from unexpected clients and connections from the RTE Web host to internal addresses that are not configured hosts.

**Defender takeaway:** upgrading is not enough, because stored mainframe credentials have to be changed as well.''',
    '''**Detection:** network logs for connections from the RTE Web host to internal addresses that are not configured hosts.''')

# IBM
entry('2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated')
sub('  - quote: "acht het NCSC het aannemelijk dat kwaadwillenden pogingen tot misbruik zullen ondernemen."',
    '  - quote: "the NCSC considers it likely that malicious actors will attempt exploitation. (translated from Dutch)"\n    original: "acht het NCSC het aannemelijk dat kwaadwillenden pogingen tot misbruik zullen ondernemen."')

# MongoDB
entry('2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password')
sub('headline: "MongoDB Ops Manager: with self-registration on, outsiders can set the Global Owner password; upgrade now"',
    'headline: "MongoDB Ops Manager: with self-registration on, outsiders can set a local Global Owner password; upgrade"')
sub('''  Where self-registration is enabled, as by default, an unauthenticated party can set another MongoDB Ops
  Manager user's password, including the Global Owner's (CVE-2026-155101). Upgrade to 8.0.29 or 9.0.3.''',
    '''  Where self-registration is enabled, as by default, an unauthenticated party can set another local user's
  password in MongoDB Ops Manager, including the Global Owner's (CVE-2026-155101). Upgrade to 8.0.29 or 9.0.3.''')
sub('verification: multi-source', 'verification: single-source')
sub("  CERT-FR lists 8.0.29 and 9.0.3 themselves as affected; MongoDB's release notes for both carry the fix.",
    "  MongoDB is the sole originator; the other sources restate it. CERT-FR lists 8.0.29 and 9.0.3 themselves as affected, while MongoDB's release notes for both carry the fix.")
sub('and for unexpected password reset events', 'and for password resets on administrator accounts that their holders did not request')

# Docusnap
entry('2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command')
sub('and 14.x before 14.0.2895.26300; the upload endpoint', 'and releases before 14.0.2895.26300, older major versions included; the upload endpoint')
sub('affected: "Docusnap 15 before 15.0.528.26302, including SP1; 14.x before 14.0.2895.26300"',
    'affected: "Docusnap 15 before 15.0.528.26302, including SP1; all releases before 14.0.2895.26300"')
sub('requests to the discovery snapshot upload endpoint on port 9001', 'requests to `/Discovery/UploadSnapshot/` on port 9001')
sub('  RedTeam names 15.0.517.26300 as the fixed Docusnap 15 build; the vendor and CVE record name 15.0.528.26302, used here.',
    "  RedTeam Pentesting names 15.0.517.26300 as the fixed Docusnap 15 build. Docusnap's release notes and the CVE record name 15.0.528.26302.")
sub('No source has published a sign of exploitation.', 'Neither RedTeam Pentesting, Docusnap nor the CVE record reports exploitation.')

# authentik
entry('2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication')
sub('''  Two authentik flaws allow anonymous access behind nginx forward-auth and, where a provider accepts federated
  OIDC JWTs, impersonation of any user. Upgrade to 2026.5.9 or 2026.8.7.''',
    '''  Two authentik flaws allow anonymous access behind nginx forward-auth and, where a provider accepts federated
  OIDC JWTs, impersonation of any user by whoever gets the source to issue a chosen username. Upgrade to
  2026.5.9 or 2026.8.7.''')
sub('can act as that user, which also turns the account into a service account', "can act as that user wherever that provider's tokens are accepted, which also turns the account into a service account")
sub('**Exposure:** releases 2026.5.8 and earlier, and up to 2026.8.6;',
    '**Exposure:** releases before 2026.5.9, and 2026.8.0 to 2026.8.6 ([ENISA EUVD, 2026-12-26](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-167330));')
sub('authentik events for accounts that unexpectedly became service accounts.', "a person's user account that has turned into a service account.")
sub('verification: multi-source\nsourcing_note: null',
    "verification: single-source\nsourcing_note: >\n  Both flaws are documented by authentik's own security advisories. The ENISA EUVD records restate the CVE entries assigned by VulnCheck and add no independent confirmation.")

# ZeroTier
entry('2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be')
sub('event_date: "2026-12-25"', 'event_date: "2026-12-21"')
sub('classification:\n  reliability: A', 'classification:\n  reliability: B')
sub("  Only ZeroTier's own account. Its status page renders by script, so the cited address returns the same post as text.",
    "  Only ZeroTier's own account.")
sub('; if any appear, recreate the network', '')

# Adminer
entry('2026-12-26/adminer-unauthenticated-remote-code-execution-through')
THN = '([The Hacker News, 2026-12-25](https://thehackernews.com/2026/12/adminer-fixes-critical-pre-auth-rce.html))'
sub('lets visitors without an account run code on PDO PostgreSQL installs', 'lets visitors without an account run code where the PDO PostgreSQL driver is installed')
sub('runs code without login on PDO PostgreSQL installs: update to 6.3.4', 'runs code without login where PDO PostgreSQL is installed: update to 6.3.4')
sub('''  A visitor without an account can run code on servers running Adminer through 6.3.3 with PDO PostgreSQL, and a
  proof of concept is public. Update to 6.3.4.''',
    '''  A visitor without an account can run code on servers running Adminer through 6.3.3 with the PDO PostgreSQL
  driver installed, and a proof of concept is public. Update to 6.3.4.''')
sub('verification: multi-source\nsourcing_note: null',
    "verification: single-source\nsourcing_note: >\n  The flaw is described by Adminer's own advisory. The Hacker News restates it and checked the Docker image tags itself.")
sub('**Exposure:** Adminer through 6.3.3, including the official Docker image. The attack',
    f'**Exposure:** Adminer through 6.3.3, including the official Docker image. Having the pdo_pgsql driver installed is enough, whichever database Adminer is used for {THN}. The attack')
sub('; search back before patching, and check the host for processes started by the web server.',
    f'; also search logs from before the update. Compare the Adminer files with known-good copies and, if they changed, rotate the database logins entered through them {THN}, and check the host for processes started by the web server.')

# Elementor
entry('2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync')
sub('A successful attack writes a PHP file to `/wp-content/uploads/elementor/forms/`; also check logs for requests to `/wp-admin/admin-ajax.php` and look for backdoors where either shows compromise',
    'Any PHP file in `/wp-content/uploads/elementor/forms/` is a strong sign of compromise; if one is there, look for backdoors')
sub('relay Wordfence on exploitation, and Censys observed one operator.',
    "relay Wordfence on exploitation, and Censys observed one operator. SecurityWeek prints CVSS 9.8; 9.0 is Patchstack's score as assigning authority.")

# Forminator
entry('2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce')
sub(f'The script submits a public form with forged field settings that turn a text field into an upload field accepting PHP {CEN}. ', '')

# SEPPmail
entry('2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina')
SM = '([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/))'
sub('on a very small, single-digit number of cloud instances, and that on current findings', 'on a very small, single-digit number of cloud instances, whose customers it is contacting directly, and that on current findings')
sub('no data was exposed or exfiltrated there ([SEPPmail status page, 2026-12-23](https://seppmail.statuspal.eu/incidents/260837)). ',
    f'no data was exposed or exfiltrated there ([SEPPmail status page, 2026-12-23](https://seppmail.statuspal.eu/incidents/260837)). It calls attacker access to data on appliances very unlikely {SM}. ')
sub(' The release notes rate it CVSS 8.6 with the CVE id still pending ([SEPPmail release notes, 2026-12-25](https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html)).', '')
sub('**Defender takeaway:** install 15.1.2.2 before GINA goes back on, even where 15.1.2.1 is already installed.',
    f'**Defender takeaway:** attackers also try already-fixed flaws in older versions, so check an appliance that ran below 15.1.2 for more than this one {SM}.')

# anacron
entry('2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december')
sub('([Tenable Research, 2026-12-25](https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor)). Ubuntu 26.10 desktop',
    '([Tenable Research, 2026-12-25](https://www.tenable.com/blog/cve-2026-159651-frequently-asked-questions-about-the-anacron-supply-chain-backdoor)); 2.3-46 reached Debian unstable on 18 December 2025 ([Debian, 2026-12-25](https://tracker.debian.org/pkg/anacron)). Ubuntu 26.10 desktop')
sub('**Defender takeaway:** update or remove anacron,', '**Defender takeaway:** on any host or image with an affected version, update or remove anacron,')
sub('Fixed builds are now out for Ubuntu 26.10, where Ubuntu published 2.3-50ubuntu1.1 on 25 December (',
    'Ubuntu 26.10 now has a fixed build, 2.3-50ubuntu1.1, published on 25 December (')

# Proxmox
entry('2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw')
SS = '([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root))'
sub('headline: "Proxmox VE: update now; one flaw may issue PAM login tickets, and no VE 8 console fix was found"',
    'headline: "Proxmox VE: update now; one flaw may issue PAM login tickets; no VE 8 console fix in no-subscription repo"')
sub('''  Proxmox advisories of 21 and 22 December fix a PAM flaw that might issue login tickets and console paths to
  root. StepSecurity found no fixed console packages for unsupported Proxmox VE 8 as of 24 December.''',
    '''  Proxmox advisories of 21 and 22 December fix PAM flaws that might issue login tickets or accept any password
  for passwordless accounts, and console flaws giving root; none reports exploitation. StepSecurity found no
  fixed VE 8 console packages in pve-no-subscription.''')
sub('''"Install the packages fixed by Proxmox's advisories of 21 and 22 December (libpve-access-control, qemu-server, pve-container, lxc-pve, libpve-network-api-perl, libpve-rs-perl, spiceterm, vncterm) on every Proxmox VE node now, the PSA-2026-00140-1 builds on Backup Server, Mail Gateway and Datacenter Manager, plus libpmg-rs-perl on Mail Gateway; check that no enabled PAM account is passwordless or, on Backup Server and Datacenter Manager, expired at PAM level."''',
    '''"Install the packages fixed by Proxmox's advisories of 21 and 22 December on every Proxmox VE 9 node, then close consoles opened before the upgrade; patch Backup Server, Mail Gateway and Datacenter Manager (PSA-2026-00140-1, plus libpmg-rs-perl on Mail Gateway); check that no enabled PAM account is passwordless, or PAM-expired on Backup Server and Datacenter Manager."''')
sub('"Move Proxmox VE 8 nodes to VE 9: VE 8 is out of support and no fixed spiceterm or vncterm was found for it. Until then keep VM.Console and Sys.Console with accounts trusted with the host."',
    '"Move Proxmox VE 8 and 7 nodes to VE 9: no fixed spiceterm or vncterm was found for them in pve-no-subscription. Until then keep VM.Console and Sys.Console with accounts trusted with the host, and block port 3128 (SPICE path only)."')
sub('line: No fixed console packages were found for Proxmox VE 8. Keep console rights with trusted accounts and move those nodes to VE 9.',
    'line: No fixed VE 8 or 7 console packages found in pve-no-subscription; keep console rights with trusted accounts and move to VE 9.')
sub('''StepSecurity found no fixed console packages for Proxmox VE 8, which reached end of support in August 2026. On 24 December the newest VE 8 packages were spiceterm 3.3.1 and vncterm 1.8.2, and it advises treating VE 8 as affected ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)).''',
    f'''StepSecurity found no fixed console packages for Proxmox VE 8, out of support since August 2026, or for VE 7 in the pve-no-subscription repository on 24 December, and advises treating VE 8 as affected; it could not check pve-enterprise. Consoles opened before an upgrade keep the old code until closed, and blocking port 3128 covers only the SPICE path {SS}.''')
sub('a `spiceterm_resize` line with a width above 2560 or a height above 1440 in a SPICE proxy task, or a VNC proxy task',
    f'in logs from before the upgrade, a `spiceterm_resize` line in a SPICE proxy task far beyond screen sizes (overflow needs width times height above about 27.5 billion, and large ordinary windows also exceed 2560 by 1440 {SS}), or a VNC proxy task')

if bad:
    for b in bad: print('NOMATCH', b)
    sys.exit(1)
(root / 'work/2026-12-26T0355Z-intel/records/batch.2.txt').write_text('\n'.join(out) + '\n')
print('ok', sum(1 for l in out if l == '--- replace'), 'replacements')

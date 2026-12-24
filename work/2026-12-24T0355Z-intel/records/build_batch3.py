import sys
R='work/2026-12-24T0355Z-intel'
out=[]
def entry(eid, updated=False, reps=(), summary=None):
    out.append(f'=== entry {eid}')
    if updated: out.append('type: update')
    text=open(f'entries/{eid}.md').read()
    for old,new in reps:
        n=text.count(old)
        if n!=1: sys.exit(f'{eid}: {n}x {old[:80]!r}')
        text=text.replace(old,new)
        out.extend(['--- replace',old,'--- with',new])
    if summary:
        out.extend(['--- summary',summary])

QB='https://www.quantum.com/en/service-support/security-bulletins/'
QN=QB+'december-2026-zero-day-catdv-vulnerability'
QC=f'([Quantum, 2026-12-24]({QN}))'
E1='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503'
E2='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494'
old_q=open('entries/2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited.md').read()
def para(text,start):
    for l in text.split('\n'):
        if l.startswith(start): return l
    sys.exit('no para '+start)

entry('2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command', reps=[
 ('CVE-2026-139968, arbitrary code execution through the Listing Framework that the admin panel and Data API use, plus',
  'CVE-2026-139968, a flaw in the Listing Framework (used by the admin panel and Data API) that could allow arbitrary code execution, plus'),
 ('as are PowerCMS Cloud and the unsupported 4 series and older',
  'as are PowerCMS Cloud, where mt-wizard.cgi had been disabled by 4 December, and the unsupported 4 series and older'),
 ('On PowerCMS, delete mt-wizard.cgi."','On self-hosted PowerCMS, delete mt-wizard.cgi."'),
 ('Search web access logs for requests to mt-wizard.cgi and mt-data-api.cgi;','Search web access logs for suspicious requests to mt-wizard.cgi and mt-data-api.cgi;'),
 ('; on PowerCMS delete mt-wizard.cgi ([JVN, 2026-12-09](https://jvn.jp/en/jp/JVN47533099/)). Until then delete','. Until then delete'),
 ('([JPCERT/CC, 2026-12-22](https://www.jpcert.or.jp/english/at/2026/at260042.html)).',
  '([JPCERT/CC, 2026-12-22](https://www.jpcert.or.jp/english/at/2026/at260042.html)). On self-hosted PowerCMS, delete mt-wizard.cgi ([JVN, 2026-12-09](https://jvn.jp/en/jp/JVN47533099/)).'),
])

entry('2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas', reps=[
 ('''  Kansas says an AI agent obtained personal data that may include Social Security numbers and banking details, from
  its vendor-run unemployment insurance system, one of more than 30 states it says were targeted. Connecticut says''',
  '''  Kansas, one of more than 30 states it says were targeted, says an AI agent obtained personal data that may include
  Social Security numbers and banking details from its vendor-run unemployment insurance system. Connecticut says'''),
 ('''  Counts of affected states differ by source and date: at least 17 (an unnamed state official, early December) and
  more than 30 (Kansas).''',
  '''  The two counts are of different populations: at least 17 states hit (an unnamed state official, 10 December) and,
  per Kansas, more than 30 others targeted besides Kansas (21 December).'''),
])

qp1=para(old_q.split('\n---\n',1)[1],"Quantum's security bulletin")
entry('2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited', updated=True, reps=[
 ('where its investigation indicates attackers created unauthorized administrator accounts.',
  "where its investigation indicates attackers created unauthorized administrator accounts and then used CatDV's reporting function to write files to the server."),
 (f'''  - url: "{QB}"
    publisher: "Quantum"
    date: "2026-12-21"''', f'''  - url: "{QN}"
    publisher: "Quantum"
    date: "2026-12-24"'''),
 (f'source_url: "{QB}"', f'source_url: "{QN}"'),
 ('Quantum speaks for its own product, and its bulletin and downloads page print no day, so they are cited as read on 2026-12-21.',
  'Quantum speaks for its own product; its CatDV bulletin and downloads page print no publication day and are cited as read on 2026-12-24 and 2026-12-21.'),
 (qp1, f"""Quantum's CatDV security bulletin says it identified previously unknown vulnerabilities affecting CatDV Server that were exploited during a confirmed security incident involving a customer running CatDV Server 10.8.0 {QC}. Its investigation indicates that attackers exploited a vulnerability to create unauthorized administrator user accounts, used them to obtain authenticated access and then exploited the reporting functionality to write files to the underlying server; Quantum says successful exploitation could allow unauthorized commands on the server and access to credentials available to it {QC}. The bulletin names no CVE, no victim and no indicators; both CVE records list Quantum's bulletin index as a reference ([ENISA EUVD, 2026-12-21]({E1}); [ENISA EUVD, 2026-12-21]({E2}))."""),
 ('**Exposure:** CatDV Server builds before 10.8.1, with no lower bound stated (',
  f'**Exposure:** CatDV Server builds before 10.8.1; Quantum lists all versions as affected {QC}, and the CVE record states no lower bound ('),
 (para(old_q,'**Detection:**'),
  f"**Detection:** application audit data and server and web access logs: administrator accounts nobody provisioned, account-creation requests from unfamiliar addresses followed by authenticated sessions of the new account (an inference from the mechanism Quantum describes, which publishes no indicators), and unexpected executable files on the server, which Quantum advises inspecting for along with the server logs {QC}. Upgrading does not remove an account created before the update."),
 (para(old_q,'**Defender takeaway:**'),
  f"**Defender takeaway:** if you run CatDV Server, upgrade to 10.8.1 outside the regular cycle, public-facing instances first, or take the server offline until you can, then check for administrator accounts and executable files you did not create {QC}; no change for estates that do not run it."),
 ('then audit its user list for administrator accounts nobody on the team created: the update closes the creation path but does not remove an account an attacker already made.',
  'taking any that cannot be upgraded offline, then audit its user list for administrator accounts nobody on the team created and the server for unexpected executable files: the update closes the creation path but does not remove what an attacker already made.'),
 ('The upgrade to 10.8.1 covers both.',
  f"The upgrade to 10.8.1 covers both. Quantum's CatDV bulletin also says that after authenticating, the attackers exploited CatDV's reporting functionality to write files to the server, that successful exploitation could allow unauthorized command execution and access to credentials, and advises reviewing server logs, inspecting for unexpected executable files and taking the server offline until 10.8.1 can be installed {QC}."),
], summary="CISA listed both Quantum CatDV Server flaws as exploited on 2026-12-23: the account-creation flaw CVE-2026-156441 and the authenticated SQL injection CVE-2026-156442, both fixed in 10.8.1; Quantum's bulletin also describes files written to the server after sign-in.")

entry('2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest', reps=[
 ("and that under libvirt's sVirt confinement an escape gains only","and that on RHEL, under libvirt's sVirt confinement, an escape gains only"),
])

entry('2026-12-23/dicker-data-temporary-access-passes-delegated-admin', updated=True, reps=[
 ('or Owner on your Azure subscriptions, remove',
  'or Owner on your Azure subscriptions ([Dicker Data, 2026-12-23](https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions)), remove'),
])

entry('2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root', updated=True, reps=[
 ('and lists RHEL 6 as not affected and the OpenShift CoreOS images as affected ([Red Hat','and lists RHEL 6 as not affected ([Red Hat'),
 ('the step OpenSec, watchTowr and Red Hat all name','the step OpenSec, watchTowr and Red Hat name'),
 ("or Ubuntu's generic 18.04 LTS and later kernels already ship one","or Ubuntu's generic 18.04 LTS and later kernels already ship one (18.04 and 20.04 need Ubuntu Pro; 20.04's 5.15 HWE kernel lacks one)"),
 ('and keep the port restriction on every host that still runs an unfixed kernel.','and keep the port restriction on unfixed hosts.'),
 ('and the generic Ubuntu kernels of 18.04 LTS and later, while some Ubuntu flavours are still listed vulnerable)',
  "and the generic Ubuntu kernels of 18.04 LTS and later, 18.04 and 20.04 only with Ubuntu Pro, while 20.04's 5.15 HWE kernel and some Ubuntu flavours are still listed vulnerable)"),
 ('generic 20.04 LTS 5.4.0-259.279 and 18.04 LTS 4.15.0-275.287','generic 20.04 LTS 5.4.0-259.279 and 18.04 LTS 4.15.0-275.287 (both with Ubuntu Pro)'),
 ('which were still marked vulnerable on 2026-12-10, and for 20.04 and 18.04 LTS (','which were still marked vulnerable on 2026-12-10, and, with Ubuntu Pro, for 20.04 and 18.04 LTS ('),
 ('and linux-azure-nvidia on 24.04 (','and linux-azure-nvidia on 24.04, as is the 5.15 HWE kernel on 20.04 ('),
])

entry('2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline', updated=True, reps=[
 ('revoke connector credentials at each provider and review activity from 2026-12-18.',"revoke the listed connectors' credentials at each provider and review activity from 2026-12-18."),
 ('secrets added to other applications and connector activity since 2026-12-18."',
  'secrets added to other applications and connector activity since 2026-12-18; where Click connects to Dynamics CRM On-Premises, change the service-account password it uses."'),
 ('revoke the credentials of the connectors the vendor lists (Oktopost and GoToWebinar excepted)',
  'revoke the credentials of the connectors the vendor lists in its 23 December post (Oktopost and GoToWebinar excepted)'),
 ('and an organisation that gave the product connector credentials (','and, per the vendor\'s 23 December post, an organisation that gave the product connector credentials ('),
])

entry('2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup', updated=True,
 summary='heise reports that no iOS 26 build for iPhone carries the MobileBackup fix and that every device able to run iOS 26 can run iOS 27; whether iOS 26 is affected at all is unclear.')

entry('2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland', updated=True,
 summary='Geneva and Solothurn joined Basel-Stadt and Basel-Landschaft on 2026-12-23 in cutting back internet-facing services over the holidays as a precaution against cyberattacks, and BACS warned that an attack can succeed before a security team has seen the alerts.')

entry('2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read', reps=[
 ('''  confirmed an attack on 13 December, said some customer e-mail may be compromised and, as a precaution, advised''',
  '''  confirmed the 13 December attack, said some of its e-mail with customers may be compromised and, as a precaution, advised'''),
 ('Matrix42 had confirmed an attack on some internal systems on 13 December, said','Matrix42 had confirmed the 13 December attack on some of its internal systems, said'),
 ('whose passwords the university says were not read.',
  'whose passwords the university says were not read, unless one was entered on a suspicious page ([University of Vienna, 2026-12-23](https://zid.univie.ac.at/it-security/e-mail/sicherheitsvorfall-matrix42)).'),
])

FP='([Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29))'
entry('2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do', reps=[
 (f'Below version 9 there is no hotfix: isolate the system and upgrade it to STARFACE 11 {FP}.',
  f"STARFACE's release notes list hotfixes only for branches 9, 10 and 11 ([STARFACE release notes, 2026-12-23](https://www.starface.de/support/de/versionhistory.php)); for older systems Fluxpunkt advises isolating them and upgrading to STARFACE 11 {FP}."),
 ('below version 9 there is none, so keep such a system offline and upgrade it.','no hotfix is listed below version 9, so keep such a system offline and upgrade it.'),
 ('and issue new ones only after cleanup, remove the known','and issue new ones only after cleanup, snapshot the VM and export logs and call lists before deleting anything, remove the known'),
 ('Entra app secrets and directory service accounts included.',f'Entra app secrets and directory service accounts included {FP}.'),
 ('on a hit, have the provider block the SIP trunk credentials at once, reinstall and rotate',
  'on a hit, have the provider block the SIP trunk credentials at once, snapshot the VM and export logs and call lists before deleting anything, then reinstall and rotate'),
 ("""  The attack path, the persistence and the data read out are Fluxpunkt's analysis; it sells the Shield protection module it
  recommends. STARFACE confirms targeted attacks and ships the fix.""",
  """  The attack path and persistence are Fluxpunkt's analysis (it sells the Shield module it recommends). STARFACE confirms
  targeted attacks, ships the fix and, in a partner notice BornCity reproduces, reports SIP credentials read out."""),
])

entry('2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated', reps=[
 ('  IBM is the only source and speaks for its own product.',
  "  IBM is the only source on the flaws in its own product; CISA's catalogue is cited only for the bundled Brotli decoder's exploitation status."),
])

entry('2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs', reps=[
 ('''  "Exploited in the wild" is the CNA record's wording; the only use described in any source is a Forgejo
  contributor, against the Forgejo organisation on Codeberg.''',
  '''  "Exploited in the wild" is the CNA record's wording; the only use described is by a Forgejo contributor, against the
  Forgejo organisation on Codeberg.'''),
 ('and says anonymous issue search leaked issues in public repositories with private owners until the issue index is rebuilt on the bleve, elasticsearch and meilisearch indexers',
  'and says that on the bleve, elasticsearch and meilisearch indexers its fix for anonymous issue search, which leaked issues in public repositories with private owners, takes effect only once the issue index is rebuilt'),
])

NS='([Netskope, 2026-12-22](https://threatlabs.netskope.com/blog/2026/12/syncpress-multi-crime-ops))'
entry('2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials', reps=[
 ('MSI Netskope classes as MetaStealer-like; the advisory',f'MSI Netskope classes as MetaStealer-like {NS}; the advisory'),
 ('on infrastructure it says seems to connect them','on infrastructure it says appears to link them to the WordPress operation'),
 ('''  All observations come from Netskope Threat Labs, which saw the plugins on the sites it sampled; the news report
  relays it.''','''  Netskope Threat Labs observed the campaign; the news report relays it and adds that the cited CVE does not exist.'''),
 ('techniques: [T1078, T1204.004, T1218.007, T1053.005, T1564, T1566.001, T1204.002, T1056.003]',
  'techniques: [T1078, T1189, T1204.004, T1218.007, T1059.005, T1059.007, T1053.005, T1564, T1566.001, T1204.002, T1056.003]'),
])
open(f'{R}/records/batch.3.txt','w').write('\n'.join(out)+'\n')
print('ok')

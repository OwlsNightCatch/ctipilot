import re, yaml, glob, os
R = '/home/user/ctipilot/work/2026-12-20T1406Z-audit'
QB = R + '/quote-bodies/'
FILES = {
 'sansec': ['574418cfdd60689b.extract.txt', '574418cfdd60689b.html.txt'],
 'thn': ['a6f7e900dd408223.extract.txt', 'a6f7e900dd408223.html.txt'],
 'adobe': ['575398a084e8bc2c.extract.txt', '575398a084e8bc2c.html.txt'],
 'ncsc': ['14af1607d2ba96b4.extract.txt'],
 'fbfmep': ['46df6ba40b62daf9.extract.txt'],
 'fmep': ['cd87eccb455bd756.extract.txt', 'cd87eccb455bd756.html.txt'],
 'rh': ['7706b68226bd96c1.extract.txt'],
 'gn': ['6c787a85e2e6a1c1.extract.txt'],
 'acr': ['6c6677ef580dacf2.extract.txt'],
 'fbjm': ['dadb788542e4777a.extract.txt'],
 'censys': ['31acbd3cee4b3e14.extract.txt'],
 'bc': ['5ba708d91b205e45.extract.txt', '5ba708d91b205e45.html.txt'],
 'srf': ['d1b65af682b97617.extract.txt', 'd1b65af682b97617.url.txt'],
 'watson': ['ff11435ae063d06e.html.txt'],
 'axpo': ['105d1130068ceaff.extract.txt', '105d1130068ceaff.html.txt'],
 'fbbtee': ['626cf756f98331a9.extract.txt'],
}
URL = {
 'sansec': 'https://sansec.io/research/stylesmuggler-0day',
 'thn': 'https://thehackernews.com/2026/09/unpatched-magento-and-adobe-commerce.html',
 'adobe': 'https://helpx.adobe.com/security/products/magento/apsb26-146.html',
 'ncsc': 'https://security-hub.ncsc.admin.ch/#/posts/12915',
 'fbfmep': 'https://frenchbreaches.com/alertes/f-d-ration-des-magistrats-des-enseignants-et-du-personnel-de-l-tat-du-valais-fmep-mxuyp6adbr3r46eou3u',
 'fmep': 'https://www.fmep.ch/information-concernant-un-incident-de-cybersecurite/',
 'rh': 'https://access.redhat.com/security/cve/CVE-2026-114461',
 'gn': 'https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign',
 'acr': 'https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc',
 'fbjm': 'https://frenchbreaches.com/alertes/jm-contactless-cyberattaque-fuite-donnees-festivals-suisse-mxv8dig6yhf9q9do59k',
 'censys': 'https://censys.com/advisory/cve-2026-127227/',
 'bc': 'https://www.bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations/',
 'srf': 'https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal',
 'watson': 'https://www.watson.ch/wirtschaft/schweiz/326298761-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal',
 'axpo': 'https://www.axpo.com/ch/de/newsroom/medienmitteilungen/2026/axpo-reagiert-auf-cyberangriff---infrastruktur-und-stromversorgung.html',
 'fbbtee': 'https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo',
}
def norm(s): return re.sub(r'\s+', ' ', s)
BODY = {}
for k, fl in FILES.items():
    BODY[k] = norm(' '.join(open(QB + f, errors='replace').read() for f in fl if os.path.exists(QB + f)))

ROWS = [
 ('e1952e91d3','ok','sansec','Adobe shipped its hotfix on September 7, three days after the first confirmed exploitation.'),
 ('d178e6283f','ok','sansec','Applying the StyleSmuggler hotfix alone does not stop it.'),
 ('2a84a1ed3a','ok','sansec','Check the spool file itself, not just `crontab -l` output.'),
 ('cd252b5487','ok','adobe','Authentication required to exploit? No'),
 ('7d97665378','ok','sansec','Sansec found the campaign on September 4th, 22:40 UTC and reproduced the chain on clean installations within hours.'),
 ('5d9d88cf83','F3','sansec','The attack can also succeed when email delivery fails.'),
 ('ba1c258ecf','ok','thn','Disrex said both of its infections were poisoned through `var/log/system.log` instead and would have been missed by that check'),
 ('94d50911a2','ok','sansec','Later attempts aimed `styles[first]` at `../var/log/system.log` and `../var/log/exception.log`, so any file the web user can append to is a target.'),
 ('9003ef7a1f','ok','adobe','Improper Neutralization of Special Elements Used in a Template Engine ( CWE-1336 )'),
 ('56c5f7ecc0','ok','sansec','Download `VULN-39341-composer-patches.zip` from `repo.magento.com` and apply it as a'),
 ('22413ed448','ok','thn','Both stores were breached inside the roughly eight-hour window between the first exploitation Sansec observed and the moment any defence for it existed, Disrex said.'),
 ('9f908e3c17','ok','thn','the store emailed its own owner a failed-transaction notice in which the template variables were never resolved'),
 ('cf2d0771bc','ok','sansec','The first victim ran 2.4.6-p15 with the July and August 2026 patches applied and `security:patch-status` clean.'),
 ('060fbeb0f2','ok','sansec','a second attempt that succeeded by using a file uploaded through Magento\'s custom options instead. Both came from the same operator.'),
 ('d4cf71afa4','ok','thn','Disrex described the binary as a stripped, statically linked Rust program'),
 ('c9c85ab2e0','ok','sansec','Traced, it still installs itself but never beacons'),
 ('85804e7a47','ok','sansec','Only the first four bytes are really NTP.'),
 ('744f571d37','ok','sansec','It emits nine 48-byte datagrams about 10 milliseconds apart every 60 seconds, where a real client sends one.'),
 ('cfda88bf1d','ok','sansec','`vendor/magento/framework/App/View.php` was edited to load remote code on demand.'),
 ('1a9dff91bd','ok','sansec','The `w_pm` flag decides whether the web shell path would work at all.'),
 ('abba4a0625','ok','adobe','CVSS vector: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H'),
 ('dd6857d585','ok','sansec','Older versions in those branches are affected too, but the patch is unverified there.'),
 ('a3743fc42a','ok','ncsc','The flaw is being actively exploited to install persistent backdoors.'),
 ('837a52fc3f','ok','sansec','fixed in Adobe bulletin APSB26-153 on October 13, 2026.'),
 ('f08020df00','ok','thn','the company said it handled two compromised stores and a third that was attacked but not breached'),
 ('4170160ab7','ok','thn','roughly eleven hours after the implant first ran'),
 ('32f91b1549','ok','thn','is evidence that the exploit succeeded, Disrex said.'),
 ('ad7ba6aaa6','ok','sansec','whether `pub/media` is writable.'),
 ('c2ca415f75','ok','adobe','Adobe is aware of CVE-2026-75650 being exploited in the wild.'),
 ('b57b22e46e','ok','thn','Magento\'s own "an error occurred generating this content" fallback text appearing inside the address block as a third tell'),
 ('ff083fd0d8','ok','sansec','And every datagram is marked NTPv4 **server** mode, which a client has no reason to send at all.'),
 ('723cbe9d44','ok','sansec','Follow Adobe\'s rotation checklist, starting with the encryption key.'),
 ('86c4b63c3a','ok','sansec','Every version from 2.4.4 up to and including 2.4.9 is affected.'),
 ('5ee91bccec','ok','sansec','So far, we have no indication that the backdoor has been weaponized.'),
 ('d0e3f443cf','ok','sansec','is a CVSS 10.0 bypass of this patch, fixed in Adobe bulletin APSB26-153 on October 13, 2026.'),
 ('9e6ca5d6f1','ok','sansec','A store compromised on September 9 had a different approach.'),
 ('b1827d87bc','ok','fbjm','Les pirates affirment que les données attribuées à JM Contactless proviennent de la même infrastructure compromise.'),
 ('1af9e66492','ok','fmep','Le 9 décembre dernier, notre prestataire informatique, chargé notamment de la gestion de notre base de données des membres, a été victime d’une cyberattaque.'),
 ('04a5bac362','ok','fbbtee','Dans un communiqué de presse daté du 14 décembre 2026, [BTEE SA](https://www.bteesa.com/) confirme une intrusion informatique ayant affecté son application AWHM'),
 ('63541f63d1','ok','fbfmep','d\'une taille de 43,7 Mo, et identifié **19 975 chaînes distinctes correspondant à des adresses e-mail, dont 8 373 associées au domaine de l\'État du Valais et à ses sous-domaines.**'),
 ('ad05bc31a7','ok','fmep','Selon les informations communiquées, une partie des données de la base de données a pu être extraite par des personnes non autorisées.'),
 ('ac02221070','ok','fmep','C’est le 14 décembre que la FMEP a pris connaissance de la situation.'),
 ('885520c092','ok','fbfmep','confirme avoir été touchée par une cyberattaque visant son prestataire informatique.'),
 ('ac4883b2ff','ok','fbfmep','sans toutefois révéler publiquement l\'identité de son prestataire.'),
 ('b84ce3c5c9','ok','fmep','Les données bancaires et les mots de passe ne sont pas concernés selon les informations actuellement à notre disposition.'),
 ('1da720e3ee','ok','censys','Fixed in Keycloak 26.8.3 (December 15, 2026), Red Hat build of Keycloak 26.4.19 and 26.6.10, and Red Hat Single Sign-On 7.6.15'),
 ('91497b70e2','ok','rh','Red Hat severity: Important · CVSS 3 8.1 (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N) · CWE-287'),
 ('14a6fb38f3','F16','censys','As of December 18, 2026, no vendor or government source reports exploitation in the wild.'),
 ('174510f1e4','ok','rh','A flaw was found in the WebAuthn Passwordless Authenticator component of Keycloak'),
 ('d693551944','ok','rh','The Red Hat Product Security team has assessed the severity of this vulnerability as Critical, given that it allows for a 0-click account takeover by a low-privileged attacker.'),
 ('0c23680466','ok','rh','| Red Hat Single Sign-On 7.6.15 | RHSA-2026:115640 | 2026-12-15 | keycloak-services |'),
 ('ba7282ac29','ok','rh','Public date: 2026-12-15T14:30:00Z'),
 ('177b47efbc','ok','gn','confirmed attack activity between October 17th and November 2nd, 2026, impacting at least 22 distinct organizations globally.'),
 ('59a3fdbb82','ok','bc','GreyNoise says the 22 victim organizations are spread across 17 countries'),
 ('ded1e94213','ok','gn','Our visibility into this attack activity stopped around November 2nd, 2026'),
 ('2775fb0490','ok','gn','The victim orgs sit in sectors including financial services, energy, government, transportation, mining, engineering, and manufacturing.'),
 ('3464d2c649','ok','acr','Published: 2026-12-15T16:00:00Z · Updated: 2026-12-17T12:00:00Z'),
 ('c7da39e55f','ok','acr','Fixed build: 1.9.3.1039 (HF5).'),
 ('e43ec493c1','ok','watson','(hkl/awp/sda)'),
 ('cc0ec3e919','ok','axpo','Netze und Kraftwerke sind nicht betroffen und laufen reibungslos.'),
]
bad = []
out = []
for cid, v, k, p in ROWS:
    if norm(p) not in BODY[k]:
        bad.append((cid, k, p[:70]))
    out.append({'claim_id': cid, 'verdict': v, 'source_url': URL[k], 'passage': p[:200]})
print('rows', len(ROWS), 'not verbatim:', bad)
open(R + '/verification.iter3.s1.claims.yaml', 'w').write('claims:\n' + yaml.safe_dump(out, allow_unicode=True, default_flow_style=False, width=10000, sort_keys=False).replace('\n- ', '\n  - ').replace('claims:\n- ', 'claims:\n  - ') if False else '')
yaml.safe_dump({'claims': out}, open(R + '/verification.iter3.s1.claims.yaml', 'w'), allow_unicode=True, default_flow_style=False, width=10000, sort_keys=False)
# compare with scope ids
ids = re.findall(r'claim_id: "([0-9a-f]{10})"', open(R + '/scope.iter3.s1.yaml').read())
have = {r[0] for r in ROWS}
print('scope', len(ids), 'missing', [i for i in ids if i not in have], 'extra', [i for i in have if i not in ids])

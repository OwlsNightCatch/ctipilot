import json, re, sys
base = '/home/user/ctipilot/work/2027-01-02T0355Z-intel/'
G = 'https://github.com/RocketChat/Rocket.Chat/security/advisories/GHSA-c4hh-x6mf-88r9'
R = 'https://github.com/RocketChat/Rocket.Chat/security/advisories/GHSA-275v-8m8g-q3wq'
V = 'https://www.vulncheck.com/advisories/meteor-before-3.3.4-3.4.3-and-3.5.4-prototype-pollution-via-ejson-escape'
O = 'https://blog.ostorlab.co/meteor-ddp-account-takeover-cve-2026-162163.html'
M = 'https://github.com/meteor/meteor'
RC = 'https://github.com/RocketChat/Rocket.Chat'
FI = 'https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html'
F24 = 'https://www.france24.com/fr/france/20261231-sites-suspendus-donn%C3%A9es-vol%C3%A9es-les-services-publics-sous-une-vague-de-cyberattaques'
OF = 'https://www.ouest-france.fr/societe/cyberattaque/le-site-de-traitement-des-permis-de-conduire-suspendu-par-prevention-apres-une-suspicion-de-cyberattaque-5c1893c0-04f3-11f2-9efb-48a3d252f214'
FB = 'https://frenchbreaches.com/alertes/bourges-cyberattaque-site-mairie-laurent-nunez-myc4h9nmkr9ijcdclch'
LF = 'https://www.lefigaro.fr/secteur/high-tech/un-pirate-revendique-une-vaste-cyberattaque-contre-le-ministere-du-logement-et-de-la-ville-20270101'
rows = [
 ('3dcd574628', V, 'contains a prototype pollution vulnerability in the EJSON $escape decoder that bypasses the restricted collection ID selector check'),
 ('cd52de2f54', G, 'There is no known workaround. Disabling the **Password Reset** setting does not prevent exploitation.'),
 ('a0992735f7', G, 'We have observed this vulnerability being exploited in the wild. Upgrade immediately.'),
 ('eb5103f772', G, "An attacker without an account can read a user's password reset token, set a new password and log in as that user, including as an administrator."),
 ('7ff6d7bb57', G, 'Upgrade to 9.1.3, 9.0.3, 8.9.4, 8.8.5, 8.7.5, 8.6.7, 8.5.8 or later. These releases update Meteor to a fixed version.'),
 ('c2d65f109d', G, 'Reset the passwords and two-factor authentication of privileged users, and revoke their sessions and personal access tokens.'),
 ('5e0d4fd34c', G, 'Package: other Rocket.Chat · affected >= 9.1.0, < 9.1.3 · patched 9.1.3'),
 ('09c56c80c9', O, '| Meteor 3.5.x | before 3.5.4 | before 3.5.5 | 3.5.5 |'),
 ('ec60bcc719', G, 'Published: 2027-01-01T16:48:40Z'),
 ('affc44611c', G, 'Two-factor authentication is not sufficient protection, because the same technique can be used to recover TOTP secrets.'),
 ('ff812f2f73', R, 'affected >= 7.9.0, <= 9.1.0-rc.4 · patched >=9.1.0, >=9.0.1'),
 ('5e9acf4395', V, 'Meteor before 3.3.4, 3.4 before 3.4.3, and 3.5 before 3.5.4 contains a prototype pollution vulnerability'),
 ('8cb639d9ed', G, 'affected >= 8.9.0, < 8.9.4 · patched 8.9.4'),
 ('ff3e1ab1e0', O, 'No release on the 3.3 line or older fixes both issues, so move to 3.4.4 or 3.5.5'),
 ('635cd6a178', G, 'Review administrator accounts and recent password changes.'),
 ('f55a4f1102', O, 'If a reverse proxy or WAF records WebSocket frames, search for `requestLoginTokenForUser`, `$expr` and `__proto__` in the DDP messages.'),
 ('1e21cd3fea', G, "We have observed this vulnerability being exploited in the wild."),
 ('0f0d215371', G, 'repeatedly with queries against the stored token, and uses the responses to recover it one character at a time.'),
 ('83a2f7b9eb', R, 'patched >=9.1.0, >=9.0.1, >=8.9.2, >=8.8.3, >=8.7.3, >=8.6.5, >=8.5.6'),
 ('1833296779', G, 'Upgrading does not remove an attacker who already has access. If your server was exposed, also:'),
 ('6cff6572ff', O, 'Then review the accounts for unexpected password resets, new TOTP enrollments, new sessions and changed recovery addresses.'),
 ('618e5eb277', O, 'DDP frames are not logged by default, so a missing log is not proof that no attempt occurred.'),
 ('f52159a194', M, 'Use the same code whether you’re developing for web, iOS, Android, or desktop for a seamless update experience for your users.'),
 ('d9ad227f8e', RC, 'open-source, secure, fully customizable communications platform developed in TypeScript for organizations with high standards of data protection'),
 ('25f5224963', FI, 'Une compromission de données a été caractérisée en fin de matinée'),
 ('50fbfe57b2', FI, '*"Tous les sites internet ouverts au public du ministère de l\'Intérieur"* vont fermer durant les trois prochains jours'),
 ('a63baa4271', F24, 'pourrait se cacher derrière les récentes cyberattaques, selon le parquet de'),
 ('9321c8c2a2', F24, 'Pendant plusieurs heures, il a affiché une page noire et le message "Defaced by 0xRuby"'),
 ('1793189b63', FI, 'Le ministère de l\'Intérieur confirme jeudi 31 décembre, dans un communiqué, que *"des données à caractère personnel"* ont pu *"être dérobées"*'),
 ('2898e0974f', OF, 'Nous avons eu une intrusion dans le système de France Titres'),
 ('8956be8571', FI, 'lors de la cyberattaque du site France Titres'),
 ('38701e43cd', F24, 'avoir demandé à l\'Anssi de réévaluer, "dans les meilleurs délais", "son appréciation" sur le vote électronique'),
 ('7ec76d9b79', FB, 'À ce stade, aucune exfiltration de données personnelles des habitants n\'a été confirmée.'),
 ('9c3965c6fc', LF, 'Quelque 13,3 millions de profils nominatifs seraient concernés.'),
 ('86f6c0f7cc', LF, 'devra être confirmée par le ministère en question, qui n’a pas encore réagi.'),
]
bodies = {G:'f976902ece219b56', R:'da92809cdd72b290', V:'9e4b7c9c1fe876dd', O:'b36eae0ccf1c54b2', M:'cd42bee01eee1613', RC:'2f265c9e8e4b941b',
          FI:'3c91bc622f481603', F24:'23b80275d27dffd9', OF:'d95a2ef64182436f', FB:'4b7567a406916ca8', LF:'e4d27ac0b4082668'}
def norm(s): return re.sub(r'\s+', ' ', s)
bad = []
for cid, url, p in rows:
    t = norm(open(base + 'quote-bodies/' + bodies[url] + '.extract.txt').read())
    if norm(p) not in t or len(p) > 200: bad.append((cid, len(p), p))
print('rows', len(rows), 'unique', len({r[0] for r in rows}), 'not verbatim or too long:', bad)
if '--write' in sys.argv and not bad:
    with open(base + 'verification.iter5.s1.claims.yaml', 'w') as f:
        f.write('claims:\n')
        for cid, url, p in rows:
            f.write('- {claim_id: "%s", verdict: ok, source_url: %s, passage: %s}\n' % (cid, json.dumps(url), json.dumps(p, ensure_ascii=False)))
    print('written')

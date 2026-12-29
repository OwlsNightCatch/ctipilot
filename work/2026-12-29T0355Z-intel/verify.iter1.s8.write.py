import json
W='/home/user/ctipilot/work/2026-12-29T0355Z-intel/'
LL='https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md'
IT='https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/'
XP='https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83'
XO='https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm'
WZ='https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/'
B2='https://www.berikon.ch/_rte/information/3100099'
B1='https://www.berikon.ch/_rte/information/3099892'
C='https://api.github.com/repos/LiteLoaderCC/claude-risk-control-report/commits?path=README.en.md&per_page=50'
rows=[
('a1b27337cb','ok',LL,'**Update (2026-12-28): the latest stable release, `20.3155.2`, has removed `umber-finch`.**'),
('89804a50db','ok',IT,"Ce sont les serveurs d'Anthropic qui l'envoient, avec la liste des vérifications à effectuer."),
('7ad83055a4','ok',IT,"Addy Osmani, membre de l'équipe Claude Code chez Anthropic, [a confirmé sur X]"),
('85af21be75','ok',IT,'la dernière version stable, mise en ligne le 28 décembre 2026.'),
('65ea12ce62','ok',IT,"Le fichier `umber-finch.bin` est livré avec l'application, mais il est chiffré, et la clé n'est pas sur votre ordinateur."),
('12263f1da4','F3',C,'2026-12-26T13:27:20Z ff35e201 docs: add three-platform Claude risk-control reporting disclosure (first commit of README.en.md; 2026-12-28 is the update)'),
('f6c834a18d','ok',IT,"Il s'agissait d'un test mené sur certains comptes Claude Desktop, pour nous aider à repérer les fermes de comptes et les personnes qui revendent l'accès à Claude"),
('479191a228','ok',IT,"le paramètre `disableEssentialTelemetry` permettait de le bloquer, d'après [un autre audit]"),
('bf3019fe67','ok',LL,'This chapter documents `19.39161.4` and `20.3155.1`. Stable `20.3155.2` no longer contains `umber-finch`'),
('bba43e6224','ok',LL,'The server first hands the client a temporary key (`grant`); the client uses it to decrypt a local wasm program.'),
('147c2d5209','ok',IT,"l'identifiant unique de Windows (`MachineGuid`), les clés publiques de la puce TPM, la carte mère, le BIOS et les disques."),
('e3cd3d6508','F3',IT,"Il n'a trouvé aucune trace de leur lecture, même si certaines requêtes du module n'ont pas pu être déchiffrées."),
('9fb7c5e548','ok',IT,'Le fichier était présent dans les applications Windows, macOS et Linux, au moins depuis le 15 décembre 2026.'),
('b65e2a27e6','ok',IT,'Le constat est le même pour Linux, ainsi que pour la version 19.39161.8, publiée pour la branche précédente.'),
('0c9741edb8','ok',IT,"pour Windows et macOS : le fichier et le code qui l'exécutait ont disparu."),
('f80b535c3b','ok',IT,'le nombre de comptes concernés, les données conservées et leur utilisation éventuelle pour bannir des utilisateurs.'),
('86c5406d23','ok',XP,"It's possible to execute arbitrary code on the server with the rights of the author of the page WikiManager.CreateWiki"),
('614e418960','ok',XO,'The authenticator can accept an ID token received in the authentication response without verifying its signature.'),
('141d4b202d','ok',XO,'Advisory: GHSA-89rh-j7g3-3hrm - Published: 2026-12-28T15:49:15Z - Severity: Critical'),
('c1ca80962a','F3',XP,'View right on that page is enough, which unauthenticated users have by default'),
('cdd7d60a20','ok',XP,'This vulnerability has been patched in XWiki 16.10.18, 17.10.9 and 18.4.0-rc-1.'),
('3617029d2c','F18',XO,'Version 2.25.3 only contains a partial fix. ## Workarounds There is no workaround for this vulnerability.'),
('957bff0fa5','ok',XP,'xwiki-platform-wiki-ui-mainwiki · affected >= 5.4, < 16.10.18 · patched 16.10.18'),
('8f630db391','ok',XO,'oidc-authenticator · affected >= 2.8.1, < 2.26.0 · patched 2.26.0'),
('9446a3d0c0','ok',XO,"| Privileges Required | None | No account is required to perform the attack. |"),
('aab220fdec','ok',XP,'View right on that page is enough, which unauthenticated users have by default, and no action from an administrator is needed.'),
('4e9d5b3d71','ok',XO,'An unauthenticated attacker can use this to log in as any user, including administrators, and then execute arbitrary code on the server.'),
('e03b702031','ok',XP,'affected >= 17.0.0-rc-1, < 17.10.9 · patched 17.10.9'),
('58ac33437a','ok',XO,'Only instances using OpenID Connect Authenticator to authenticate users are affected.'),
('1538619882','ok',WZ,'The release notes of the current versions list further security fixes whose details XWiki publishes only after the embargo period.'),
('b22b3d5644','ok',XP,'the rights of the author of the page WikiManager.CreateWiki, through the `wikiId` URL parameter.'),
('22cc7cf116','ok',WZ,'The target is therefore the current version of the branch, not the minimum version.'),
('adf84adb93','ok',B1,'Ein externer Dienstleister des Elektrizitätswerks Berikon ist Opfer eines gezielten Cyberangriffs geworden.'),
('08a0c037e4','ok',B1,'Dabei wurden auch Daten von Kundinnen und Kunden sowie weiteren Kontaktpersonen entwendet.'),
('879aa04373','ok',B2,'Am 23. Dezember 2026 hat die Gemeinde über den Cyberangriff auf den IT-Dienstleister des Elektrizitätswerks der Gemeinde Berikon informiert.'),
('dd17749c18','ok',B2,'Die Stromversorgung der Gemeinde Berikon war zu keinem Zeitpunkt gefährdet.'),
('7f230a473c','ok',B1,'Cyberangriff auf IT-Dienstleister des Elektrizitätswerks – Kundendaten der Gemeinde Berikon betroffen'),
('52e32b59b5','ok',B2,'verzichten Sie auf eine Zahlung und nehmen bitte im neuen Jahr mit uns Kontakt auf.'),
('3f7a4290ea','F5',B2,'Nach aktuellem Kenntnisstand wurden folgende Daten entwendet:'),
('6dcc5bd1ff','ok',B2,'Nicht entwendet wurden nach aktuellem Kenntnisstand Kundenbankverbindungen, Kreditkartendaten, PDF-Rechnungen und besonders schützenswerte Daten.'),
('b9e8d27d4c','ok',B2,'Die entwendeten Daten können für gezielte Betrugsversuche verwendet werden.'),
('f3e018ded3','ok',B2,'Insbesondere wurden Daten von Kundinnen und Kunden sowie weiteren Kontaktpersonen entwendet.'),
]
with open(W+'verification.iter1.s8.claims.yaml','w',encoding='utf-8') as f:
    f.write('claims:\n')
    for cid,v,u,p in rows:
        f.write('- '+json.dumps({'claim_id':cid,'verdict':v,'source_url':u,'passage':p[:200]},ensure_ascii=False)+'\n')

E1='2026-12-29/claude-desktop-shipped-a-server-unlocked-device-check-module'
E2='2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code'
E3='2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed'
findings=[
{'code':'F3','category':'claim-not-supported','class':'date','entry':E1,'claim_id':'12263f1da4',
 'url_or_quote':'[LiteLoaderCC, 2026-12-28]('+LL+')',
 'summary':"The report was published on 26 December, not 28: the GitHub commit history of README.en.md shows its first commit 2026-12-26T13:27:20Z ('docs: add three-platform Claude risk-control reporting disclosure', evidence publication 13:42Z); 2026-12-28 is the 'Update (2026-12-28)' that added the 20.3155.2 removal note. Fix: sources[] date and the body citation label become 2026-12-26, and the sentence about 20.3155.2 can name the 28 December update."},
{'code':'F3','category':'claim-not-supported','class':'modality','entry':E1,'claim_id':'e3cd3d6508',
 'url_or_quote':'and no reading of conversations was found',
 'summary':"IT-Connect's sentence carries a limit the entry drops: 'Il n'a trouvé aucune trace de leur lecture, même si certaines requêtes du module n'ont pas pu être déchiffrées' (no trace found, although some of the module's requests could not be decrypted). Fix: '..., and no reading of conversations was found, although some of the module's requests could not be decrypted'."},
{'code':'F3','category':'claim-not-supported','class':'scope','entry':E2,'claim_id':'c1ca80962a',
 'url_or_quote':'Unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki',
 'summary':"The summary drops the condition: the advisory says 'View right on that page is enough, which unauthenticated users have by default'; an instance that denies guests view right is not open to unauthenticated visitors. The body keeps 'by default'. Fix: 'By default, unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki, ...'."},
{'code':'F8','category':'needs-more-research','class':'version','entry':E2,
 'url_or_quote':'**Defender takeaway:** aim above the minimum. A hosting provider reports that current XWiki releases list further security fixes still under embargo',
 'summary':"The entry's own cited WZ-IT page changes the upgrade decision and the entry omits it: 16.10.17 was the last officially supported 16.10 release and CVE-2026-144296, -147171, -147545 and -152807 have no 16.10 fix; three other guest code-execution flaws of 15-17 December (CVE-2026-154961, -152762, -152679, all CVSS 9.3) need at least 17.10.11, 18.4.3 or 18.10.0, and 18.4.0 (which the action's '18.4.0-rc-1' minimum sits below) lacks the CVE-2026-152762 fix ('Anyone running 18.4.0 does not have this fix'). Replace the takeaway sentence with, for example: 'Move off 16.10 (out of support, flaws unfixed) and aim for at least 17.10.11, 18.4.3 or 18.10.0: three more guest code-execution flaws were published on 15-17 December (WZ-IT, 2026-12-18)'. Its 'current XWiki releases' also needs 'as of 18 December'."},
{'code':'F18','category':'action-item-discipline','class':'actions','entry':E2,'claim_id':'3617029d2c',
 'url_or_quote':'then review administrator sign-ins since it was deployed.',
 'summary':"No cited page reports exploitation, so the sign-in review is not the bounded compromise check an exploited flaw may carry: it is open-ended ('since it was deployed') and repeats the Detection line ('administrator sign-ins that no identity-provider log explains'). Fix: end the action after 'there is no workaround)'."},
{'code':'F5','category':'missing-citation','class':'uncited','entry':E3,'claim_id':'3f7a4290ea',
 'url_or_quote':'A targeted attack on an external service provider of the Berikon electricity utility took e-mail directories with subject lines, user accounts with contact details, and invoice data including amounts, due dates and payment status.',
 'summary':"This first paragraph has no citation; the only one sits at the end of the next paragraph, after a blank line. The commune's update ("+B2+") carries the whole list. Fix: join the two paragraphs or add [Gemeinde Berikon, 2026-12-27] to the sentence."},
{'code':'F7','category':'drop','entry':E3,
 'url_or_quote':'body: two paragraphs of three sentences plus a Defender takeaway',
 'summary':"Shorten, do not drop: a routine incident with no access vector, no actor and no behavior beyond the data theft is at most two sentences plus its relevance ground; this body runs four sentences. Fix: fold 'what was taken / not taken / power supply' and the do-not-pay advice into two sentences and remove the Defender takeaway, whose second half ('ask your billing or IT provider which of your data it holds') is generic."},
]
with open(W+'verification.iter1.s8.findings.yaml','w',encoding='utf-8') as f:
    for x in findings:
        f.write('- '+json.dumps(x,ensure_ascii=False)+'\n')
notes={'model':'Sonnet 5.6 (`claude-sonnet-5-6`)','coverage':'no missed angle found (shard 8 of 8: whole-run checks belong to s1)',
'retro':['The LiteLoaderCC GitHub file page prints no publication date, so dating it took three calls to the commits API.','A single grep over that 320-line report overflowed the console and had to be re-read from the saved file.','For GitHub file citations, having the claim ledger list the first-commit date in the pages block would remove that lookup.'],
'telemetry':'webfetch_calls=0 websearch_calls=0 bridge_fetches=6 urls_checked=9'}
with open(W+'verification.iter1.s8.notes.yaml','w',encoding='utf-8') as f:
    for k,v in notes.items():
        f.write(k+': '+json.dumps(v,ensure_ascii=False)+'\n')

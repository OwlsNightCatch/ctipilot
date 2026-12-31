import sys
p='/home/user/ctipilot/work/2026-12-29T0355Z-intel/findings.S3.yaml'
t=open(p).read()
def add(anchor, lines):
    global t
    assert t.count(anchor)==1, anchor
    t=t.replace(anchor, anchor + ''.join('\n'+l for l in lines))
A='https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure'
add('passage: "Red Hat has not said whether it was affected." }', [
 '      - { text: "Self-hosted operators should review imports since 7 December and rotate import-worker credentials", kind: post-compromise-check, owner: "StepSecurity", source_url: "%s", passage: "rotate the credentials your import workers hold" }' % A,
 '      - { text: "Publishers should rotate Galaxy API tokens", kind: post-compromise-check, owner: "StepSecurity", source_url: "%s", passage: "**rotate Galaxy API tokens** used for publishing" }' % A,
])
M='https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b'
add('passage: "Set `SKIP_SOGO=y` in `mailcow.conf` and run `docker compose up -d`. This turns off webmail, CalDAV/CardDAV and ActiveSync." }', [
 '      - { text: "Alternative workaround: the project nginx rules in a site custom file, then docker compose restart", kind: interim-mitigation, owner: "mailcow", source_url: "%s", passage: "Or create `data/conf/nginx/site.sogo-workaround.custom` with these lines:" }' % M,
])
H='https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html'
add('passage: "Searches by The Hacker News found no public reports of attacks exploiting the flaw, and CISA\'s Known Exploited Vulnerabilities catalog had no entry for it as of today." }', [
 '      - { text: "One of 17 CVE records Apache published for ActiveMQ Classic that weekend", kind: fact, owner: "The Hacker News", source_url: "%s", passage: "The flaw is one of 17 CVE records Apache published for ActiveMQ Classic over the same weekend." }' % H,
])
C='https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g'
add('passage: "affected >= 1.2.0, <= 1.2.31 · patched none listed" }', [
 '      - { text: "Severity 9.8 Critical", kind: fact, owner: "Cacti project", source_url: "%s", passage: "Severity: 9.8 (Critical)" }' % C,
 '      - { text: "No CVE identifier", kind: fact, owner: "Cacti project", source_url: "%s", passage: "CVE ID: No known CVE" }' % C,
])
G='https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/'
add('passage: "At 23:12 and 23:13 UTC, the identity sub-agents refused to test the credentials against government and then bank portals." }', [
 '      - { text: "The stolen dump held more than 400,000 .uz credentials", kind: fact, owner: "Group-IB", source_url: "%s", passage: "test a stolen dump of more than 400,000 .uz credentials against bank and government portals" }' % G,
])
add('passage: "The exploit commands targeted four websites and one server in Uzbekistan." }', [
 '      - { text: "The operator cloned a public proof-of-concept and edited a target list", kind: claim, owner: "Group-IB", source_url: "%s", passage: "the operator cloned a public proof-of-concept, edited a target list" }' % G,
 '      - { text: "Targets were mostly currency and cryptocurrency exchange services", kind: claim, owner: "Group-IB", source_url: "%s", passage: "most of them currency and cryptocurrency exchange services" }' % G,
])
K='https://krakow.pl/aktualnosci/351190,29,komunikat,cyberatak_na_urzad_miasta_krakowa___informacje_o_funkcjonowaniu_urzedu_i_dostepnosci_uslug_miejskich.html'
add('passage: "nie jest obecnie możliwe wskazanie terminu przywrócenia pełnej funkcjonalności wszystkich systemów" }', [
 '      - { text: "Most city systems remain technically working", kind: claim, owner: "City of Krakow", source_url: "%s", passage: "Zdecydowana większość systemów informatycznych urzędu pozostaje sprawna technicznie." }' % K,
 '      - { text: "Document issuance, cash-desk payments, e-mail and telephone contact are restricted", kind: fact, owner: "City of Krakow", source_url: "%s", passage: "w zakresie wydawania dokumentów, zaświadczeń i decyzji, dokonywania płatności w kasach urzędu, odbioru korespondencji przesyłanej pocztą e-mail oraz kontaktu telefonicznego." }' % K,
])
t=t.replace('fixed: "2.442; LTS 2.426.3"','fixed: "2.442; LTS 2.426.3 and 2.440.1"')
open(p,'w').write(t)
print('ok')

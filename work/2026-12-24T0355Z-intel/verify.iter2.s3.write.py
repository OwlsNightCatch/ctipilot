import yaml
W='work/2026-12-24T0355Z-intel/'
I1='https://www.ibm.com/support/pages/node/7301976'
I2='https://www.ibm.com/support/pages/node/7301977'
KEV='https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json'
UB='https://ubuntu.com/security/CVE-2026-99362'
RH='https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json'
RHP='https://access.redhat.com/security/cve/cve-2026-99362'
U1='https://ubuntu.com/security/notices/USN-9900-1'
U7='https://ubuntu.com/security/notices/USN-9907-1'
RTS='https://www.rts.ch/info/regions/geneve/2026/article/cyberattaques-geneve-renforce-sa-securite-durant-les-fetes-29458020.html'
SO='https://so.ch/verwaltung/staatskanzlei/medien/medienmitteilung/news/temporaere-einschraenkung-einzelner-online-dienste/'
NZZ='https://www.nzz.ch/schweiz/firmen-und-behoerden-haengen-ueber-die-festtage-ihre-server-vom-internet-ab-aus-angst-vor-ki-getriebenen-cyberangriffen-ld.10098550'
BL='https://www.blick.ch/fr/suisse/romande/cyberattaques-geneve-ferme-des-services-en-ligne-pour-les-fetes/g0nkev4'
KSDA='https://www.bluewin.ch/de/news/cyberangriffe-mit-ki-agenten-werden-zum-neuen-standard-li.3713623'
rows=[
('a8e889eb4c','ok',I1,'IBM Security Verify Access and IBM Verify Identity Access could allow a remote unauthenticated attacker to execute arbitrary systems commands'),
('145b7c6fb1','ok',I2,'could allow a remote attacker to bypass authentication due to improper authentication and certificate validation'),
('3d596b263f','F4',KEV,'"cveID": "CVE-2026-111497", "vendorProject": "Google", "product": "Brotli" -- the entry lists this CISA feed in sources[]'),
('af5a2fd900','ok',I1,'## Workarounds and Mitigations None'),
('773c46ebb5','ok',I2,'[Download IBM Verify Identity Access v11.0.4] ... [Download IBM Security Verify Access v10.0.9.5]'),
('89dca4eff0','ok',I1,'| IBM Verify Identity Access | 11.0 - 11.0.3.2 IF1 | ; CVE-2026-125351 CVSS Base score: 9.8 AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H'),
('a0dd51fd2c','ok',I2,'CVE-2026-17205 ... CVSS Base score: 9.8 (AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H)'),
('4eb58c317e','ok',I2,'CVE-2026-16820 ... bypass authentication and impersonate other users; CVSS Base score: 9.1 (AV:N/AC:L/PR:N/UI:N)'),
('ca7a60b716','ok',I2,'CVE-2026-19495 ... forge security tokens due to improper authentication; CVSS Base score: 9.1 (AV:N/AC:L/PR:N/UI:N)'),
('5a444b6974','ok',I2,'CVE-2026-13261 ... in certain configurations may provide weaker than expected cryptographic validation of user supplied data; 9.1'),
('983bf78c3a','ok',I2,'CVE-2026-16995 ... execute arbitrary code due to unsafe deserialization of Java objects; Base score: 9 (AV:N/AC:H/PR:N/UI:N/S:C)'),
('02922267e3','ok',I1,'21 Dec 2026: Initial Publication'),
('712bdbfcb9','ok',I1,'due to an improper neutralization of special elements used in a template engine'),
('5a62229bab','ok',I2,'IBM Security Verify Access Appliance could allow a remote attacker to forge security tokens due to improper authentication.'),
('2d3336d3e9','ok',I1,'A buffer overflow vulnerability in the Brotli decoder (c/dec/decode.c) in Google Brotli versions 1.0.3 through 1.2.0'),
('5c4113fbe8','ok',KEV,'"cveID": "CVE-2026-111497" ... "dateAdded": "2026-10-27"'),
('f885b440bc','ok',I1,'| IBM Security Verify Access Docker | 10.0 - 10.0.9.4 IF1 | ... ## Workarounds and Mitigations None'),
('fb67cdb1f4','ok',I2,'IBM Verify Identity Access Federation Runtime may be vulnerable to an information disclosure attack.'),
('4db67791d7','ok',I1,'CWE-1336: Improper Neutralization of Special Elements Used in a Template Engine'),
('056122fd43','ok',I2,'IBM encourages customers to update their systems promptly.'),
('0e88c008c3','ok',U1,'linux-image-generic – 6.8.0-163.163'),
('ae18f483f0','ok',RHP,'| Red Hat OpenShift Container Platform 4.18 | RHSA-2026:115812 | 2026-12-18 |'),
('e921a316e5','F3',UB,'20.04 LTS focal Fixed in 5.4.0-259.279 Ubuntu Pro Fix available with Ubuntu Pro; linux-hwe-5.15 20.04 LTS focal Vulnerable'),
('48dbfccb74','F3',UB,'18.04 LTS bionic Fixed in 4.15.0-275.287 Ubuntu Pro Fix available with Ubuntu Pro'),
('455917b4a4','ok',UB,'linux 26.10 stonking Fixed in 7.3.0-15.15, 26.04 LTS 7.0.0-48.48, 24.04 LTS 6.8.0-163.163, 22.04 LTS 5.15.0-217.227'),
('972a1d6205','F3',UB,'20.04 LTS focal Fixed in 5.4.0-259.279 Ubuntu Pro Fix available with Ubuntu Pro .'),
('aaaca9b2f8','F3',UB,'18.04 LTS bionic Fixed in 4.15.0-275.287 Ubuntu Pro Fix available with Ubuntu Pro .'),
('d171d09635','ok',U7,'linux-image-generic – 5.15.0.217.182 ; CVE-2026-99362 listed'),
('0ddee0306b','ok',UB,'| linux-kvm | ... 22.04 LTS jammy | Vulnerable | ; linux-azure-nvidia 24.04 LTS noble Vulnerable work in progress'),
('64965c0ebe','ok',RH,'Red Hat OpenShift Container Platform 5 ... "fix_state": "Affected", "package_name": "openshift/ose-rhel-coreos-10"'),
('4a95029db5','F3',UB,'20.04 LTS focal Fixed in 5.4.0-259.279 Ubuntu Pro ; linux-hwe-5.15 | 20.04 LTS focal | Vulnerable'),
('11413c6cf9','ok',RHP,'| Red Hat OpenShift Container Platform 4.12 | RHSA-2026:113734 | 2026-12-17 |'),
('100c4eccea','ok',KSDA,'Seit November registrierte das Bundesamt für Cybersicherheit (Bacs) in der Schweiz 29 bestätigte Cyberangriffe'),
('795412f7b6','ok',NZZ,'Zusätzlich hat der Kanton bereits am vergangenen Freitag ein sogenanntes Geoblocking eingerichtet.'),
('5fa03e6c15','ok',RTS,'il "a fallu faire un choix parmi les plus de 200 démarches ... Ce sont les démarches qui doivent être accessibles 24 h sur 24 qui ont été maintenues'),
('69eeb7a125','ok',SO,'Alle verbleibenden Dienste sind während dieser Zeit ausschliesslich aus der Schweiz, Lichtenstein, Deutschland, Österreich, Italien'),
('c659de9e5c','ok',NZZ,'Der Kanton Basel-Landschaft nimmt besonders exponierte Online-Dienste ... bis zum 4. Januar 2027 vom Netz'),
('acfaa03c96','ok',RTS,"Le canton de Bâle-Ville et le Jura ont restreint l'accès à des services en ligne depuis l'étranger."),
('e4cc3a70b5','ok',BL,"La situation est tendue, non pas en raison des jours fériés, mais parce que les agents d'IA agissent très rapidement"),
('329e07f27b','ok',NZZ,'empfiehlt grundsätzlich, aus dem Internet erreichbare Systeme präventiv vom Netz zu nehmen, falls Schwachstellen nicht innerhalb von maximal 24 Stunden behoben werden können'),
('46c5259191','ok',NZZ,'Am Mittwoch teilte zudem Solothurn mit, [seine Online-Dienste ebenfalls zu beschränken]'),
('2c83ee0418','F13',BL,"évoquant un contexte de «forte tension» lié à la multiplication des cybermenaces"),
]
assert len(rows)==42 and len({r[0] for r in rows})==42
yaml.safe_dump({'claims':[{'claim_id':c,'verdict':v,'source_url':u,'passage':p[:200]} for c,v,u,p in rows]},open(W+'verification.iter2.s3.claims.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
E_N='2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root'
E_I='2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated'
E_B='2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland'
findings=[
{'code':'F3','category':'claim-not-supported','class':'fix','entry':E_N,
 'claim_id':['aaaca9b2f8','e921a316e5','972a1d6205','4a95029db5','48dbfccb74'],
 'url_or_quote':"section: 'and for 20.04 and 18.04 LTS' then 'NFS servers running the generic kernel on these releases can now install it'; action and takeaway: 'generic Ubuntu kernels of 18.04 LTS and later'; cves[].fixed: 'generic 20.04 LTS 5.4.0-259.279 and 18.04 LTS 4.15.0-275.287'",
 'summary':"The cited Ubuntu CVE page (raw page; the extract drops the chip) marks both of those fixes as subscription-only: '20.04 LTS focal Fixed in 5.4.0-259.279 Ubuntu Pro Fix available with Ubuntu Pro' and the same for 18.04 4.15.0-275.287; 22.04 and later carry no such mark. The condition was dropped (introduced by the iteration 1 fix adding 20.04 and 18.04), so a host without Ubuntu Pro cannot 'install it and reboot' and would read itself as patchable. Add '(with Ubuntu Pro)' wherever 20.04 and 18.04 appear: section, action, takeaway, cves[].fixed."},
{'code':'F14','category':'quantifier-without-source','class':'scope','entry':E_N,
 'claim_id':['e921a316e5','972a1d6205','4a95029db5'],
 'url_or_quote':"action: 'the generic Ubuntu kernels of 18.04 LTS and later'; takeaway: \"Ubuntu's generic 18.04 LTS and later kernels already ship one\"",
 'summary':"The same Ubuntu page lists the 20.04 hardware-enablement kernel as still unfixed: 'linux-hwe-5.15 | 20.04 LTS focal | Vulnerable' (HWE kernels install as linux-image-generic-hwe-NN.04, the naming the cached notices show for other releases). 'Generic kernels of 18.04 and later' therefore covers a generic HWE kernel with no fix. Say '20.04's 5.15 HWE kernel is still listed vulnerable' or bound the phrase to the linux package."},
{'code':'F9','category':'surface-contradiction','class':'fix','entry':E_N,
 'url_or_quote':"main analysis: 'and lists RHEL 6 as not affected and the OpenShift CoreOS images as affected' ([Red Hat](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json))",
 'summary':"Superseded by this fire's own section, summary and cves[] ('fixed CoreOS images for OpenShift 4.12, 4.14, 4.16, 4.17, 4.18, 4.22 and 5.0'); the record's affected_release rows for those are dated 2026-12-15 to 2026-12-18, only OpenShift 5 coreos-10 stays Affected. The iteration 1 fix updated the Ubuntu sentence of the same paragraph but left this one. Rewrite it to the current state (or bound it: 'listed them as affected on 2026-12-04; fixed images have since shipped')."},
{'code':'F4','category':'hallucinated-fact','class':'attribution','entry':E_I,
 'claim_id':'3d596b263f',
 'url_or_quote':"sourcing_note: 'IBM is the only source and speaks for its own product.'",
 'summary':"The entry's sources[] and body also cite CISA's KEV feed (added by the iteration 1 fix for the Brotli sentence), so 'IBM is the only source' is false as written. Narrow to: 'IBM is the only source on the flaws in its own product; CISA's catalogue is cited only for the bundled Brotli decoder's exploitation status.'"},
{'code':'F13','category':'analytical-link-as-fact','class':'attribution','entry':E_B,
 'claim_id':'2c83ee0418',
 'url_or_quote':"record summary: 'Geneva and Solothurn joined Basel-Stadt and Basel-Landschaft on 2026-12-23 in cutting back internet-facing services over the holidays as a precaution against AI-agent attacks'",
 'summary':"(low confidence) Neither the section nor the frontmatter summary says the two cantons act against AI-agent attacks: the Solothurn release never mentions AI ('Risiko automatisierter oder gezielter Cyberangriffe') and Blick has Geneva's government citing 'la multiplication des cybermenaces'. NZZ attributes the Basel and Solothurn measures to AI agents, not Geneva's. Drop 'against AI-agent attacks' (write 'as a precaution against cyberattacks') so the record states what the section states."},
]
yaml.safe_dump(findings,open(W+'verification.iter2.s3.findings.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
notes={
'model':'Sonnet 5.6 (`claude-sonnet-5-6`)',
'deltas':[
 '5 (BACS action, geo-blocking cantons): confirmed fixed; Geneva, Solothurn and Basel-Landschaft each take services offline and geo-block per RTS, so.ch and NZZ.',
 '9 (more than 200 online procedures): confirmed fixed.',
 '11 (NFS, flavours): confirmed; the generic linux package and listed flavours match the Ubuntu table. See the new F14 on the 20.04 HWE kernel in the action and takeaway.',
 '12 (20.04 and 18.04 added): versions match the Ubuntu table, but the fix introduced a new defect: both are Ubuntu Pro only (F3).',
 '13 (OpenShift CoreOS): cves[], section and summary match the Red Hat record; the main analysis still says the CoreOS images are affected (F9).',
 '14 (IBM modality): confirmed fixed on title, headline and summary.',
 '15 (certain configurations, could allow): confirmed fixed against bulletin 7301977.',
 '16 (reverse-proxy claims): confirmed removed; Detection rests only on the template-engine mechanism.',
 '17 (Brotli CVE-2026-111497): sentence matches bulletin 7301976 and the KEV feed (added 2026-10-27, no other bulletin id is in KEV), but the sourcing_note now contradicts the added source (F4).',
 '18 (priority): declined by the main agent; not re-raised.',
 '21 (takeaway wording): confirmed fixed.',
],
'coverage':'no missed angle found (run-wide checks 19 and 20 belong to shard s1)',
'retro':[
 'The first IBM bulletin is 363 KB and 296 CVE blocks: the first broad grep spilled to a file; a per-CVE parse in the scope file (IBM-sourced rows only) would save two calls.',
 'The Ubuntu Pro marker is only in the raw CVE page, not in the extract: having the extract keep that chip would let composer and verifier see the condition.',
],
'telemetry':'webfetch_calls=0 websearch_calls=0 bridge_fetches=5 urls_checked=19',
}
yaml.safe_dump(notes,open(W+'verification.iter2.s3.notes.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)

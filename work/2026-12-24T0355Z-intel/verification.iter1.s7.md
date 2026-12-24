**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T04:53:56Z · ended_at=2026-12-24T04:59:37Z · duration_seconds=341

## Verification report: 2026-12-24T0355Z-intel (iter1.s7, role first)

### F3 Citation does not support the claim

#2 · 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read · claim 77ee490702 · "**Detection:** sign-ins from unfamiliar sources with accounts and keys shared with Matrix42, and phishing that cites real Matrix42 correspondence or addresses users by their university account ([University of Vienna, 2026-12-23](https://zid.univie.ac.at/it-security/e-mail/sicherheitsvorfall-matrix42))"
  The cited FAQ says nothing about keys, sign-ins from unfamiliar sources or Matrix42 correspondence (grep of the raw page: none). It says the main risk is targeted phishing asking users to sign in on linked pages, and that the read data could make fake mail more credible. The correspondence exposure is in the vendor notice relayed by BornCity (not cited on this line). Fix: cite the FAQ only for the phishing part, and cite BornCity for the correspondence or word the sign-in hunt as the brief's own advice with no citation on it.

#3 · 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read · claim 69f4abf3fd · "found no sign that notified customers' Matrix42 environments were accessed"
  Dropped hedge: BornCity's relay reads "Nach dem derzeitigen Stand der Untersuchungen gibt es keine Anhaltspunkte dafür" and says the investigation is not finished ("Matrix42 schreibt, dass die Untersuchung noch nicht abgeschlossen ist"). Fix: "has so far found no sign".
  class: modality

#4 · 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read · claim 15e0e2fb0f · "The University of Vienna, which obtains software ordering and deployment services (SAM portal, deployment system) from the German vendor Matrix42, reports ..."
  The clause is cited to the university FAQ, which calls Matrix42 only "ein externer IT-Dienstleister"; neither university page says it is German (no "deutsch"/"Frankfurt" in the raw pages). That is BornCity's statement. Fix: drop "German" here or cite BornCity for it.
  class: attribution

#6 · 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read · claim b298de119d · "reported on 2026-12-13"
  The source dates the attack, not a report: "Matrix42 bestätigt, dass es am Sonntag, dem 13. Dezember 2026, einen Cyberangriff auf einige seiner internen IT-Systeme gegeben habe" (BornCity, published 2026-12-16). Fix the registry summary to "an attack of 2026-12-13".
  class: date

#8 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 08307d38bd · "Install the December .NET Framework update (4.8 at 4.8.4813.0 or later, 4.8.1 at 4.8.9366.0 or later)"
  The MSRC record's table (fetched fresh) gives a different 4.8.1 fixed build for Windows 11 26H2: "Windows 11 version 26H2 | KB5137299 ... AND 4.8.10011.0". A 26H2 host above 4.8.9366.0 but below 4.8.10011.0 would pass this check while unpatched. Fix: "4.8.1 at 4.8.9366.0 or later (4.8.10011.0 on Windows 11 26H2)" in immediate_action (the watchTowr-attributed body sentence may stay).
  class: version

### F4 Unsupported / hallucinated facts

#1 · 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read · claim a1de5b47e0 · "no password reset is needed for the university accounts themselves, which the university says were not read."
  False as written: "which" refers to the accounts, but the university FAQ says the read database held "E-Mail-Adressen ... und technische Kennungen der Benutzerkonten" (and the body's own first sentence says account identifiers were read). What was not read is passwords ("Da keine Passwörter ausgelesen wurden, müssen Sie Ihr Passwort nicht ändern"). Fix: "no password reset is needed for the university accounts, whose passwords the university says were not read."
  class: scope

### F5 Claims missing inline citation

#9 · 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read · claim eeded48d0a · "**Exposure:** organisations running Matrix42 products (Empirum, service management) or exchanging credentials with the vendor"
  The product names are a fact the narrative never states or cites (BornCity carries "Softwareverteilung (Empirum) und Enterprise Service Management"); add a BornCity citation to the line.
  class: uncited

### F11 Editorial / less-is-more flags

#10 · 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read · claim 4d081def58 · "Matrix42 confirmed an attack on 13 December, said some customer e-mail may be compromised and advised changing passwords and rotating keys used with its environment."
  Reads as if the confirmation came on 13 December (the attack did; BornCity published the notice on 16 December), and drops the vendor's "vorsorglich" and "regelmäßig": the keys advice is precautionary regular rotation. Suggest "confirmed the 13 December attack ... and, as a precaution, advised changing passwords and regularly rotating keys". The same applies to the action's "as the vendor advises".

#11 · 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read · "evidence[0].quote: "Im Zuge eines Cyberangriffs wurden von Unbefugten auch personenbezogene Daten ...""
  The reader-facing evidence quote is untranslated German (identical to original). Put an English translation in quote with "(translated from German)" and keep the German in original.

#12 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim cc61491150 · "Hosts that already installed them need nothing further; the rest should install them"
  Out of MSRC's FAQ context, "need nothing further" reads against the entry's own instruction to check and rotate keys on exposed hosts. Suggest "need no further update step for this correction".

#13 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 25631e5030 · "Huntress says that on 2026-12-11 attackers had gone beyond the initial exploit on nearly a third of impacted servers"
  This is a state as of Huntress's 11 December update (count "As of December 11 at 22:31 UTC"), not an event of that day; write "as of 2026-12-11".
  class: date

### F13 Analytical link as fact

#5 · 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read · claim b298de119d · "An attack on internal IT systems of Matrix42 ... reported on 2026-12-13, in which the University of Vienna says e-mail addresses and account identifiers of its users were read from the vendor's sign-in service"
  No cited page says the university's data was read in the 13 December attack on internal systems: neither university page gives any date or mentions 13 December (grep: none), and BornCity does not mention the University of Vienna. The registry record (and the body's "Matrix42 had confirmed an attack ... on 13 December") state the link as fact. It is a likely inference, so fix by saying it: the university gives no date for the attack and Matrix42 separately reported one on internal systems on 13 December; drop "in which the University of Vienna says" in favour of two statements.
  class: attribution

### F14 Quantifier without source

#7 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim fcfd1f163a · "was deployed through the flaw about a month later, in two cases with different builds and servers."
  "Two cases" is the number of cases ReversingLabs examined, not the number of deployments: ReversingLabs says Huntress described deployments "in several of the incidents it was investigating" and Huntress (cited by this entry) writes "Across several incidents, we are also seeing threat actors deploy the NukeRAT". Fix: "Huntress saw it deployed in several incidents; the two cases ReversingLabs examined used different builds and servers".
  class: count

### Verdict

NEEDS_FIXES (truth: 8, editorial: 1, advisory: 4)

Coverage: no missed angle found (one search for a second Matrix42 source found none; run-wide coverage is shard s1's)
Claims: 32 in scope, 32 with a verdict row (F13 1, F14 1, F3 4, F4 1, F5 1, ok 24)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read
  claim_id: "a1de5b47e0"
  url_or_quote: 'no password reset is needed for the university accounts themselves, which the university says were not read.'
  summary: 'False as written: "which" refers to the accounts, but the university FAQ says the read database held "E-Mail-Adressen ... und technische Kennungen der Benutzerkonten" (and the body''s own first sentence says account identifiers were read). What was not read is passwords ("Da keine Passwörter ausgelesen wurden, müssen Sie Ihr Passwort nicht ändern"). Fix: "no password reset is needed for the university accounts, whose passwords the university says were not read."'
- code: F3
  category: claim-not-supported
  entry: 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read
  claim_id: "77ee490702"
  url_or_quote: '**Detection:** sign-ins from unfamiliar sources with accounts and keys shared with Matrix42, and phishing that cites real Matrix42 correspondence or addresses users by their university account ([University of Vienna, 2026-12-23](https://zid.univie.ac.at/it-security/e-mail/sicherheitsvorfall-matrix42))'
  summary: 'The cited FAQ says nothing about keys, sign-ins from unfamiliar sources or Matrix42 correspondence (grep of the raw page: none). It says the main risk is targeted phishing asking users to sign in on linked pages, and that the read data could make fake mail more credible. The correspondence exposure is in the vendor notice relayed by BornCity (not cited on this line). Fix: cite the FAQ only for the phishing part, and cite BornCity for the correspondence or word the sign-in hunt as the brief''s own advice with no citation on it.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read
  claim_id: "69f4abf3fd"
  url_or_quote: 'found no sign that notified customers'' Matrix42 environments were accessed'
  summary: 'Dropped hedge: BornCity''s relay reads "Nach dem derzeitigen Stand der Untersuchungen gibt es keine Anhaltspunkte dafür" and says the investigation is not finished ("Matrix42 schreibt, dass die Untersuchung noch nicht abgeschlossen ist"). Fix: "has so far found no sign".'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read
  claim_id: "15e0e2fb0f"
  url_or_quote: 'The University of Vienna, which obtains software ordering and deployment services (SAM portal, deployment system) from the German vendor Matrix42, reports ...'
  summary: 'The clause is cited to the university FAQ, which calls Matrix42 only "ein externer IT-Dienstleister"; neither university page says it is German (no "deutsch"/"Frankfurt" in the raw pages). That is BornCity''s statement. Fix: drop "German" here or cite BornCity for it.'
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read
  claim_id: "b298de119d"
  url_or_quote: 'An attack on internal IT systems of Matrix42 ... reported on 2026-12-13, in which the University of Vienna says e-mail addresses and account identifiers of its users were read from the vendor''s sign-in service'
  summary: 'No cited page says the university''s data was read in the 13 December attack on internal systems: neither university page gives any date or mentions 13 December (grep: none), and BornCity does not mention the University of Vienna. The registry record (and the body''s "Matrix42 had confirmed an attack ... on 13 December") state the link as fact. It is a likely inference, so fix by saying it: the university gives no date for the attack and Matrix42 separately reported one on internal systems on 13 December; drop "in which the University of Vienna says" in favour of two statements.'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read
  claim_id: "b298de119d"
  url_or_quote: 'reported on 2026-12-13'
  summary: 'The source dates the attack, not a report: "Matrix42 bestätigt, dass es am Sonntag, dem 13. Dezember 2026, einen Cyberangriff auf einige seiner internen IT-Systeme gegeben habe" (BornCity, published 2026-12-16). Fix the registry summary to "an attack of 2026-12-13".'
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "fcfd1f163a"
  url_or_quote: 'was deployed through the flaw about a month later, in two cases with different builds and servers.'
  summary: '"Two cases" is the number of cases ReversingLabs examined, not the number of deployments: ReversingLabs says Huntress described deployments "in several of the incidents it was investigating" and Huntress (cited by this entry) writes "Across several incidents, we are also seeing threat actors deploy the NukeRAT". Fix: "Huntress saw it deployed in several incidents; the two cases ReversingLabs examined used different builds and servers".'
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "08307d38bd"
  url_or_quote: 'Install the December .NET Framework update (4.8 at 4.8.4813.0 or later, 4.8.1 at 4.8.9366.0 or later)'
  summary: 'The MSRC record''s table (fetched fresh) gives a different 4.8.1 fixed build for Windows 11 26H2: "Windows 11 version 26H2 | KB5137299 ... AND 4.8.10011.0". A 26H2 host above 4.8.9366.0 but below 4.8.10011.0 would pass this check while unpatched. Fix: "4.8.1 at 4.8.9366.0 or later (4.8.10011.0 on Windows 11 26H2)" in immediate_action (the watchTowr-attributed body sentence may stay).'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read
  claim_id: "eeded48d0a"
  url_or_quote: '**Exposure:** organisations running Matrix42 products (Empirum, service management) or exchanging credentials with the vendor'
  summary: 'The product names are a fact the narrative never states or cites (BornCity carries "Softwareverteilung (Empirum) und Enterprise Service Management"); add a BornCity citation to the line.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read
  claim_id: "4d081def58"
  url_or_quote: 'Matrix42 confirmed an attack on 13 December, said some customer e-mail may be compromised and advised changing passwords and rotating keys used with its environment.'
  summary: 'Reads as if the confirmation came on 13 December (the attack did; BornCity published the notice on 16 December), and drops the vendor''s "vorsorglich" and "regelmäßig": the keys advice is precautionary regular rotation. Suggest "confirmed the 13 December attack ... and, as a precaution, advised changing passwords and regularly rotating keys". The same applies to the action''s "as the vendor advises".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/matrix42-cyberattack-university-of-vienna-account-data-read
  url_or_quote: 'evidence[0].quote: "Im Zuge eines Cyberangriffs wurden von Unbefugten auch personenbezogene Daten ..."'
  summary: 'The reader-facing evidence quote is untranslated German (identical to original). Put an English translation in quote with "(translated from German)" and keep the German in original.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "cc61491150"
  url_or_quote: 'Hosts that already installed them need nothing further; the rest should install them'
  summary: 'Out of MSRC''s FAQ context, "need nothing further" reads against the entry''s own instruction to check and rotate keys on exposed hosts. Suggest "need no further update step for this correction".'
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "25631e5030"
  url_or_quote: 'Huntress says that on 2026-12-11 attackers had gone beyond the initial exploit on nearly a third of impacted servers'
  summary: 'This is a state as of Huntress''s 11 December update (count "As of December 11 at 22:31 UTC"), not an event of that day; write "as of 2026-12-11".'
```

## Retro

The scope passages for the CVE fix claim pointed at a CERT-EU and Truesec summary, not the MSRC build table that decides the version thresholds; a version-threshold claim should carry the MSRC Security Updates rows as its passage.
The cached ReversingLabs page was too long for one read and needed four greps.
none beyond these

---
schema: 1
kind: incident
title: "pCloud Pass intrusion: attackers gained access to an encrypted copy of vault data and e-mail addresses, the flaw is unnamed"
headline: "pCloud Pass: attackers gained access to an encrypted vault copy on 2026-11-27; the flaw is unnamed"
summary: >
  The Swiss provider pCloud told affected customers on 2026-11-30 that attackers who entered its pCloud Pass password-manager systems on 2026-11-27 saw customers' e-mail addresses and gained access to an encrypted copy of the vault data, which its first statement had left open. pCloud says the master password was not exposed and that it patched the vulnerability used, but names neither the flaw nor the number of accounts.
discovered_at: "2026-12-02T12:02:40Z"
updated_at: null
event_date: "2026-11-27"
run_id: 2026-12-02T1135Z-intel
priority: routine
immediate_action: null
tags: [data-breach, identity]
regions: [switzerland]
sectors: [technology]
entities: ["incident:pcloud-pass-intrusion-2026-11", "product:pcloud-pass"]
techniques: [T1555.005]
affected_products: ["pCloud Pass"]
cves: []
sources:
  - url: "https://www.clubic.com/actualite-642046-cyberattaque-contre-pcloud-pass-l-editeur-reconnait-que-les-pirates-ont-eu-acces-aux-coffres-forts-chiffres.html"
    publisher: "Clubic (relays pCloud's customer e-mail of 2026-11-30, which Clubic received)"
    date: "2026-12-01"
    role: primary
  - url: "https://www.heise.de/en/news/pCloud-reports-successful-attack-on-pCloud-Pass-11544361.html"
    publisher: "heise online (relays pCloud's e-mail to affected customers)"
    date: "2026-12-01"
    role: corroborating
closed_sources: []
evidence: []
verification: single-source-victim
sourcing_note: >
  The only assessor is the victim: pCloud's customer e-mail of 2026-11-30, which Clubic says it received and heise describes, and no pCloud web page was found for it. The flaw class, the account count and the entry point are undisclosed. The offline-guessing risk is Clubic's reading.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

pCloud, a Swiss provider, says it stopped within hours the 2026-11-27 intrusion into its pCloud Pass password-manager systems and that its cloud storage was not affected ([heise online, 2026-12-01](https://www.heise.de/en/news/pCloud-reports-successful-attack-on-pCloud-Pass-11544361.html)). Its e-mail to affected customers of 2026-11-30 says the attackers saw customers' e-mail addresses and gained access to an encrypted copy of the vault data, which its first communication had left open, and neither the flaw nor the number of accounts is named ([Clubic, 2026-12-01](https://www.clubic.com/actualite-642046-cyberattaque-contre-pcloud-pass-l-editeur-reconnait-que-les-pirates-ont-eu-acces-aux-coffres-forts-chiffres.html)). No source names a Swiss public body among the affected.

**Defender takeaway:** establish whether staff keep work credentials in pCloud Pass; where they do, treat a weak or reused master password as a compromised vault, since Clubic notes an encrypted copy can be guessed offline ([Clubic, 2026-12-01](https://www.clubic.com/actualite-642046-cyberattaque-contre-pcloud-pass-l-editeur-reconnait-que-les-pirates-ont-eu-acces-aux-coffres-forts-chiffres.html)), and rotate the most sensitive credentials first, mail and online banking in pCloud's own advice ([heise online, 2026-12-01](https://www.heise.de/en/news/pCloud-reports-successful-attack-on-pCloud-Pass-11544361.html)). Changing the master password now does not protect a copy the attackers may hold, and pCloud asks customers who enabled two-factor authentication to switch it off, reconfigure it and generate new backup codes ([Clubic, 2026-12-01](https://www.clubic.com/actualite-642046-cyberattaque-contre-pcloud-pass-l-editeur-reconnait-que-les-pirates-ont-eu-acces-aux-coffres-forts-chiffres.html)).

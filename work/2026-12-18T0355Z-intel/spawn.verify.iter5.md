# Brief verify.iter5: cold-reader verification, iteration 5, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 5, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-18T0355Z-intel/scope.iter5.yaml. Write verification.iter5.claims.yaml, verification.iter5.findings.yaml and verification.iter5.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter5` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3.md
  - entries/2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data.md
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - - Single-source carve-outs: Ti&m (the company's statement through Inside IT, its own notice unreachable), SIG Geneva (the utility's own notice, undated, read 2026-12-18, with two press relays of its 2026-12-17 statement), Joomla Regular Labs Library (mySites.guru report of one user's server logs pl…
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T05:40:58Z):
  - PASS quote-literal: 16 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 24 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 131 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 100 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 13 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-18T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-18T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F4 runs/2026-12-18/2026-12-18T0355Z-intel: Run-record note (Verification & coverage notes, Single-source carve-outs line, line 612) calls the Joomla entry's primary a 'hosting-provider report'. The cited mySites.guru page (https://mysites.guru/blog/regular-labs-library-joomla-3-fil… | applied: Run-record carve-out note now says "mySites.guru report of one user's server logs plus EUVD"; the cited page says a mySites.guru user saw the attacks in their own servers' logs, no page says hosting provider.
- 2. F3 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data: The SIG notice says 'Le 16 décembre, SIG a été victime d'un vol de données concernant plusieurs milliers de clients particuliers' and lists the data classes, but nowhere says the theft went through an online service (no 'en ligne', 'formul… | applied: SIG notice has no "online service" wording (re-read; grep of the cached notice finds none). Title, headline, summary and registry note drop it; the body now says SIG reports the theft and that Keystone-ATS and 20 Minutes describe it as goi…
- 3. F3 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data: The cited bluewin page says only 'Avec les données volées, des personnes malveillantes pourraient se faire passer pour l'entreprise dans des communications. En cas de doute, il ne faut cliquer sur aucun lien, ni ouvrir aucune pièce jointe.… | applied: SMS/WhatsApp and the sender check are on SIG's notice (re-read), not on bluewin: the warning clause is now cited to the SIG notice, bluewin stays on the no-fraudulent-use clause.
- 4. F11 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: The summary's 'within two hours' has no anchor. Lava dates it from the intruder's login on 16 December ('A day later, an intruder logged in with a backdoor account ... and less than two hours later it had stolen the device's configuration'… | applied: "within two hours" anchored to the login ("of the intruder's login" in the summary, "of logging in" in immediate_action and the record summary, work file and record amended).
- 5. F11 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3: sourcing_note credits the affected range to the Joomla CNA, but cves[].affected and the summary add 'the Joomla 4, 5 and 6 builds are not affected', which ENISA's record does not carry (it lists 'Regular Labs Library extension for Joomla 1… | applied: Joomla sourcing_note: the Joomla 4, 5 and 6 exclusion is named as mySites.guru's own check of those builds.

## Notes from the main agent

- SIG Geneva: SIG's own notice prints no date, so its source date is the day it was read (2026-12-18). "Through an online service" is Keystone-ATS's description (bluewin page description) and 20 Minutes' (headline and text); the notice does not say it.
- FortiWeb: Lava's page dates the intruder's login to 2026-12-16 and the configuration theft to less than two hours later.
- SIG Geneva: the body was shortened after the last gate (the sentence on security updates left the body; the summary keeps it, SIG's notice states it).

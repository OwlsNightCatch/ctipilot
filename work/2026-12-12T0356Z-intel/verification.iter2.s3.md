**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:02:34Z · ended_at=2026-12-12T05:08:26Z · duration_seconds=352

## Verification report: 2026-12-12T0356Z-intel (iter2.s3, role post-fix)

### Deltas

- 15 (Neuchatel 'second'): confirmed fixed. The 2026-12-12 section says 'announced on 2026-12-11 a precautionary shutdown' with no 'second'; the earlier 2026-12-09 shutdown is cited to ICTjournal ('désactiver préventivement ... le 9 décembre', restored 'dans la nuit du 9 au 10 décembre'); record summary says 'offline again'.
- 19 (God Mode title/headline Sri Lanka): title and headline now say visa, passport and immigration/migration data and no longer assert 'travellers' applications' in six countries, but the Exposure line (0d125ee772) and Defender takeaway (43bdb6e6d4) still apply visa/passport applications to all six countries' portals, which the Sri Lanka RCMS section contradicts (F14), and the headline's 'back offices' is a low-confidence F14.
- 21 (EUVD date label): confirmed fixed. Cites and sources[].date read 2026-11-30 (page: Published Nov 30, 2026); body names 'updated on 2026-12-11'.
- 25 (Exposure ranges): confirmed fixed. Exposure line states 4.0.0 to before 6.4.6, 7.0.0 to before 7.3.8, 8.0.0 to before 8.1.7, 8.2.0 to before 8.2.5, 8.3.0 to before 8.3.7, vite-plus before 1.5.1; matches the GHSA affected/patched table.
- 26 (evidence quote): confirmed fixed. evidence[1] reads 'Exploited since Dec 11, 2026, 12:00:00 AM.' verbatim in the EUVD extract.

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 9f0bf14be0 · "it also says the reviewed material does not establish ARTEX attribution, an AI model or autonomous operation ([Hudson Rock, 2026-12-11](https://www.infostealers.com/article/inside-an-exposed-nemesiis-workspace-targeting-government-systems/))"
  Hudson Rock's text is 'The reviewed second-server material does not independently establish ARTEX attribution, a particular AI model, or autonomous operation.' The entry drops 'independently', turns 'a particular AI model' into 'an AI model' (which reads as no AI use shown, where the page says only that no specific model is established, and the same paragraph says 'Task and intent references suggest a structured workflow') and drops the 'second-server' bound. Restore the qualifiers: 'does not independently establish ARTEX attribution, a particular AI model or autonomous operation in the second-server material it reviewed'.
  class: attribution

#5 · 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads · claim fb4d054b76 · "(low confidence) An unauthenticated request can therefore inject an import that pulls a file from outside the project into the module graph ... ([Vite advisory, 2026-11-10](https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7))"
  (low confidence) The GHSA page says 'By sending an HTTP request to the dev server, a arbitrary code execution was possible' and shows an unauthenticated-looking GET in its PoC, but never uses 'unauthenticated'; that word is on the EUVD record ('A remote unauthenticated attacker can inject an import'), which the entry cites for the previous sentence. Cite EUVD as well on this clause, or drop the word.
  class: scope

### F9 Surface contradiction

#6 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "(low confidence) immediate_action.action: 'is exploited against IIS hosts running ASP.NET on .NET Framework, a day after Microsoft's 2026-12-08 fix' versus Defender takeaway: 'Huntress counts impacted servers from the first exploitation it observed, on 2026-12-08'"
  (low confidence) The immediate_action still dates the exploitation 'a day after' the 2026-12-08 fix, while the main analysis now says Huntress observed the first exploitation on 2026-12-08 (Huntress update #7: 'since the first exploitation we observed on December 8'; its background still says December 9, Bitdefender dates the campaign start to 2026-12-09 08:44 UTC). The update section discloses the Huntress discrepancy, but the immediate_action states one date as fact. Say 'within a day of' or 'exploited from 2026-12-09 in most reports' so the two lines agree.
  class: date

### F14 Quantifier without source

#2 · 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries · claim 0d125ee772 · "**Exposure:** Federal, cantonal and communal officials who filed visa or passport applications through the portals of the six countries, in particular on diplomatic or service passports; the applications carry passport numbers, itineraries, phone numbers and home addresses."
  The researcher's page (https://eaton-works.com/2026/12/10/god-mode-at-the-border/) describes the Sri Lanka exposure as 'Vulnerabilities in the Readmission Case Management System (RCMS) made it possible to manage deportation/readmission applications for 40k individuals being sent back to Sri Lanka from EU Member States and beyond': a returnee case system, not a portal where visa or passport applications are filed. Zambia is 'searching the passport/traveler database'. The itinerary, phone and home-address fields come from Bayerischer Rundfunk's reading of files via 20 Minuten, which names no country. Scope the line to the systems where applications were exposed (Nigeria, Ethiopia, Fiji, Ghana; passport/traveller records in Zambia) and say the contact fields are those reported for the published files.
  class: scope

#3 · 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries · claim 43bdb6e6d4 · "**Defender takeaway:** Treat the service-passport numbers, itineraries, mobile numbers and home addresses that official travellers submitted to these six countries' portals as exposed"
  Same defect as the Exposure line: Sri Lanka's exposed system is the RCMS deportation/readmission case system (researcher's page), not a portal officials submit travel applications to, and no cited page ties service-passport numbers, itineraries, mobile numbers and home addresses to all six countries. Narrow 'these six countries' portals' to the portals whose applications the researcher shows exposed.
  class: scope

#4 · 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries · claim 33f22fa609 · "(low confidence) Six countries' immigration back offices exposed visa, passport and migration data"
  (low confidence) The researcher's page describes Zambia's exposure as 'A vulnerable web API in the Zambia Immigration Management System (ZIMS) opened to door to searching the passport/traveler database' and Fiji's as an account-based view of 'all 24k visa/permit applications' on the Immigration Hub platform; only Nigeria's International Passport Backoffice, Ethiopia's and Ghana's admin portals are back offices on the page. 'back offices' for all six is the entry's own scope word; 'immigration systems' (as the title says) is the page's level.
  class: scope

### Verdict

NEEDS_FIXES (truth: 3, editorial: 0, advisory: 3)

Coverage: no missed angle found
Claims: 52 in scope, 52 with a verdict row (F14 3, F3 2, ok 47)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 9f0bf14be0
  url_or_quote: "it also says the reviewed material does not establish ARTEX attribution, an AI model or autonomous operation ([Hudson Rock, 2026-12-11](https://www.infostealers.com/article/inside-an-exposed-nemesiis-workspace-targeting-government-systems/))"
  summary: "Hudson Rock's text is 'The reviewed second-server material does not independently establish ARTEX attribution, a particular AI model, or autonomous operation.' The entry drops 'independently', turns 'a particular AI model' into 'an AI model' (which reads as no AI use shown, where the page says only that no specific model is established, and the same paragraph says 'Task and intent references suggest a structured workflow') and drops the 'second-server' bound. Restore the qualifiers: 'does not independently establish ARTEX attribution, a particular AI model or autonomous operation in the second-server material it reviewed'."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries
  claim_id: 0d125ee772
  url_or_quote: "**Exposure:** Federal, cantonal and communal officials who filed visa or passport applications through the portals of the six countries, in particular on diplomatic or service passports; the applications carry passport numbers, itineraries, phone numbers and home addresses."
  summary: "The researcher's page (https://eaton-works.com/2026/12/10/god-mode-at-the-border/) describes the Sri Lanka exposure as 'Vulnerabilities in the Readmission Case Management System (RCMS) made it possible to manage deportation/readmission applications for 40k individuals being sent back to Sri Lanka from EU Member States and beyond': a returnee case system, not a portal where visa or passport applications are filed. Zambia is 'searching the passport/traveler database'. The itinerary, phone and home-address fields come from Bayerischer Rundfunk's reading of files via 20 Minuten, which names no country. Scope the line to the systems where applications were exposed (Nigeria, Ethiopia, Fiji, Ghana; passport/traveller records in Zambia) and say the contact fields are those reported for the published files."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries
  claim_id: 43bdb6e6d4
  url_or_quote: "**Defender takeaway:** Treat the service-passport numbers, itineraries, mobile numbers and home addresses that official travellers submitted to these six countries' portals as exposed"
  summary: "Same defect as the Exposure line: Sri Lanka's exposed system is the RCMS deportation/readmission case system (researcher's page), not a portal officials submit travel applications to, and no cited page ties service-passport numbers, itineraries, mobile numbers and home addresses to all six countries. Narrow 'these six countries' portals' to the portals whose applications the researcher shows exposed."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries
  claim_id: 33f22fa609
  url_or_quote: "(low confidence) Six countries' immigration back offices exposed visa, passport and migration data"
  summary: "(low confidence) The researcher's page describes Zambia's exposure as 'A vulnerable web API in the Zambia Immigration Management System (ZIMS) opened to door to searching the passport/traveler database' and Fiji's as an account-based view of 'all 24k visa/permit applications' on the Immigration Hub platform; only Nigeria's International Passport Backoffice, Ethiopia's and Ghana's admin portals are back offices on the page. 'back offices' for all six is the entry's own scope word; 'immigration systems' (as the title says) is the page's level."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads
  claim_id: fb4d054b76
  url_or_quote: "(low confidence) An unauthenticated request can therefore inject an import that pulls a file from outside the project into the module graph ... ([Vite advisory, 2026-11-10](https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7))"
  summary: "(low confidence) The GHSA page says 'By sending an HTTP request to the dev server, a arbitrary code execution was possible' and shows an unauthenticated-looking GET in its PoC, but never uses 'unauthenticated'; that word is on the EUVD record ('A remote unauthenticated attacker can inject an import'), which the entry cites for the previous sentence. Cite EUVD as well on this clause, or drop the word."
- code: F9
  category: surface-contradiction
  class: date
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: "(low confidence) immediate_action.action: 'is exploited against IIS hosts running ASP.NET on .NET Framework, a day after Microsoft's 2026-12-08 fix' versus Defender takeaway: 'Huntress counts impacted servers from the first exploitation it observed, on 2026-12-08'"
  summary: "(low confidence) The immediate_action still dates the exploitation 'a day after' the 2026-12-08 fix, while the main analysis now says Huntress observed the first exploitation on 2026-12-08 (Huntress update #7: 'since the first exploitation we observed on December 8'; its background still says December 9, Bitdefender dates the campaign start to 2026-12-09 08:44 UTC). The update section discloses the Huntress discrepancy, but the immediate_action states one date as fact. Say 'within a day of' or 'exploited from 2026-12-09 in most reports' so the two lines agree."
```

## Retro

The scope's one-grep-per-page walk worked; fetch_source --grep prints the whole extract header for each hit, so a multi-token alternation on a long page floods the output (head cut some matches).
Previdian's page carries two inconsistent counts (initial assessment 'one sensor attempt' vs decision summary 74); a passage pointing at the current-count block would save a read.
none otherwise

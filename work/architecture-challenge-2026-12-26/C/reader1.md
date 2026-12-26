| card | decision | priority | clause | conflict clause or - | certainty | reason in at most 15 words |
|---|---|---|---|---|---|---|
| 1 | publish | notable | PD-11 (b) own mechanics | high bar: non-default configuration, unexploited | likely | Pre-auth bypass and impersonation on identity provider; preconditions limit priority. |
| 2 | publish | high | PD-11 (a) | doubt about relevance | likely | Hosted users must recreate networks and re-enrol MFA now. |
| 3 | publish | notable | Phase 2 item 8 unauthenticated management control | PD-11 (b) patch cycle | coin-flip | Unauthenticated command execution on credential-holding monitoring server; internal only. |
| 4 | publish | notable | PD-11 (d) | PD-7 recency window | coin-flip | Actionable identity vishing analysis, but sources are a week old. |
| 5 | publish | notable | PD-11 (c) | high bar: 7-day decision | likely | Swiss federal nexus; brief travellers on targeted phishing risk. |
| 6 | publish | critical | exploited edge and mail flaws are critical | - | sure | Swiss mail gateway exploited; disable GINA today. |
| 7 | publish | notable | PD-11 (c) | breach gate / doubt about relevance | likely | Swiss supplier breach with transferable authentic-data phishing lesson. |
| 8 | publish | critical | priority critical bar | - | sure | Exploited zero-day on internet-facing servers; no fix, act now. |
| 9 | publish | high | PD-11 (b) own mechanics | PD-7 recency window | likely | Public root exploits, container escape, major distributions unfixed. |
| 10 | drop | - | calibration: statistics without defender takeaway | PD item 9 annual report | likely | Vendor telemetry statistics; advice is generic. |
| 11 | publish | routine | PD-11 (c) | calibration: only for awareness | coin-flip | Swiss prosecution nexus, but little changes for a responder. |
| 12 | publish | notable | PD-11 (a) | PD-11 (b) patch cycle / doubt about relevance | likely | Unauthenticated controller RCE, Linux fix pending; segment and inventory. |
| 13 | publish | high | PD-11 (c) | - | sure | Cantonal IT provider attacked; direct constituency incident. |
| 14 | publish | high | PD-11 (a) | critical bar: ongoing campaign | likely | Widely used JDK supply chain; pause apt installs, check logs. |
| 15 | publish | notable | PD-11 (b) own mechanics | doubt about relevance | coin-flip | Public Wi-Fi bypass PoC, unpatched; small-office router relevance indirect. |
| 16 | publish | high | PD-11 (b) exploited or imminent | PD-7 recency window; narrow affected builds | likely | Unauthenticated file read, public PoC, probing; late coverage. |
| 17 | drop | - | PD-8 no material delta | PD-8 exploitation-status change | coin-flip | Resumed reconnaissance and tool size change no defender action. |
| 18 | publish | high | PD-11 (b) exploited in the wild | high bar: non-default configuration | likely | KEV-listed; exposed dev servers leak secrets and run code. |
| 19 | publish | high | PD-11 (b) exploited or imminent | critical bar: unsure means high | likely | Pre-auth RCE, Swiss vendor, exploitation claimed by EUVD only. |
| 20 | drop | - | breach gate | breach gate (c) actor may target constituency | likely | US hospital, no nexus, no technique or behaviour stated. |
| 21 | publish | high | PD-11 (c) | - | likely | Swiss host's database backups possibly taken; rotate credentials. |
| 22 | publish | notable | PD-11 (a) | high bar: unexploited | likely | Signing can be forged, unpatched; hardening decision available. |
| 23 | publish | notable | PD-8 changelog rule: fresh patch | calibration: marginal item | likely | Analyst tool carries exploited decoder; fixed installer exists. |
| 24 | publish | high | PD-11 (b) exploited in the wild | critical bar: exploited, time-critical | likely | Unauthenticated exploited include, no fix, hunt for webshells. |
| 25 | publish | notable | PD-11 (c) | incident floor | likely | Communal supplier intrusion; vendor-hosted dependency lesson. |
| 26 | publish | notable | PD-11 (d) | doubt about relevance | likely | Primary analysis with structural detection for AI-assisted triage. |
| 27 | drop | - | calibration 7 days | PD-11 (a) | coin-flip | Vendor access change; no threat, news mostly a week old. |
| 28 | publish | routine | incident floor | PD-11 (c) sector and neighbour nexus | likely | Government mobile mail intrusion; containment lesson, no vector. |
| 29 | publish | notable | PD-11 (a) | PD-11 (b) patch cycle; non-default configuration | coin-flip | Ubiquitous PHP, NCSC-CH advisory; prerequisites limit urgency. |
| 30 | publish | routine | incident floor | calibration: only for awareness | likely | Swiss federal subsidiary breach at partner; phishing warning. |

Unclear or guessed:
1. "newly disclosed or newly weaponised (in-window)" / "(e) late coverage of a critical/high miss": cards 4, 9, 16 need a guess whether old sources were a miss.
2. "widely deployed edge, mail, identity or management infrastructure": web CMS (cards 19, 24) is not named, so critical versus high is a guess.
3. "an anonymous or pre-authentication path to the identity core" covers only the core; unauthenticated RCE on internal management or OT servers (cards 3, 12) has no plain verdict, while item 8 says "publish when none fails".
4. "Each of these alone means `notable` or lower: ... non-default configuration": "non-default" is unclear for a common integration mode (cards 1, 18).
5. "a confirmed incident, regulatory action ... and a transferable lesson" versus "\"Only for awareness\": drop": conflicts for law-enforcement and small breach items (cards 11, 30).
6. "no access vector, actor or behavior beyond the impact": "a flaw at a partner" (cards 28, 30) may or may not count as a vector.
7. "a material new development": whether resumed reconnaissance counts (card 17) is open.

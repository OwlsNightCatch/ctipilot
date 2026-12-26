card | decision | priority | clause | conflict clause or - | certainty | reason in at most 15 words
---|---|---|---|---|---|---
1 | publish | notable | PD-11 (b) own mechanics | item 8 named precondition (nginx forward-auth only) | likely | Anonymous access through an identity proxy, technique public in fix diff; deployment mode limits exposure
2 | publish | notable | breach gate (d) supply-chain blast radius | priority high (b) decision within 7 days | likely | Concrete rebuild and MFA task; constituency use unproven, key theft unconfirmed, so doubt gives notable
3 | publish | notable | Phase 2 item 8 (management product, no precondition) | PD-11 (b) "internet-facing infrastructure" | likely | Unauthenticated command execution on credential-holding monitoring server; no precondition stops it, no exploitation
4 | publish | notable | PD-11 (d) primary technical analysis | PD-7 recency (sources eight days old) | coin-flip | Active SSO vishing cluster with usable detection and help-desk hardening; sources outside the window
5 | publish | notable | PD-11 (c) nexus and transferable lesson | calibration "only for awareness" | likely | Federal travellers' passport data exposed; departments can identify and brief affected travellers
6 | publish | critical | exploited edge and management flaws are critical | exception for vendor-side mitigation (cloud only) | sure | Swiss mail gateway exploited now; appliance operators must disable GINA by hand today
7 | publish | routine | PD-11 (c) home-region nexus | doubt about relevance | coin-flip | Swiss SaaS breach feeding authentic-data phishing; no public body named as customer
8 | publish | critical | critical bar (exploited in the wild, time-critical) | "Unsure means high" (authentication and scale unstated) | likely | Exploited, no fix until 29 December, internet-facing servers must be blocked now
9 | publish | notable | PD-11 (a) changes patching and hunting | PD-11 (b) normal patch cadence, no exploitation | likely | Seven public root exploits, container escape, major distributions unfixed; local foothold needed
10 | drop | - | calibration "statistics without a defender takeaway" | PD-9 annual reports get one entry | coin-flip | Vendor telemetry percentages and generic hygiene; nothing highly relevant to the profile
11 | drop | - | calibration "only for awareness" | PD-11 (c) home-region nexus | likely | Swiss prosecution, but no method, sector or lesson changes defender action
12 | publish | notable | PD-11 (a) near-term change | doubt about relevance; PD-11 (b) not internet-facing | coin-flip | Pre-auth controller code execution, Linux runtimes unfixed, segmentation is the only control
13 | publish | routine | incident floor (constituency itself, kept not dropped) | priority high (incident in region, sector, supply chain) | likely | Cantonal provider attacked; no vector, actor or behavior stated beyond the impact
14 | publish | high | PD-11 (a) and supply-chain blast radius | - | sure | Widely used JDK repository credentials leaked; pause installs and check build logs now
15 | drop | - | doubt about relevance | PD-11 (b) otherwise forcing (public PoC, unpatched) | coin-flip | Home-router class within radio range; use in the constituency is only indirect
16 | publish | notable | PD-7 (e) late coverage, imminently exploitable | priority high (c) in-window | likely | Unauthenticated file read, public PoC, probing; only two builds affected, sources days old
17 | drop | - | PD-8 no material delta | PD-8 (a) new actor activity (reconnaissance resumed) | likely | Covered story; card says the defender lever is unchanged from the entry
18 | publish | notable | PD-11 (b) exploited in the wild | non-default configuration (--host) | likely | New KEV listing confirms exploitation; only network-exposed development servers are reachable
19 | publish | high | PD-11 (b) exploited, own mechanics | "Doubt resolves to notable" (exploitation from EUVD only) | likely | Unauthenticated code execution through public forms on a Swiss-made CMS, claimed exploited
20 | drop | - | breach gate | breach gate (c) actor that plausibly also targets | likely | United States hospital, no nexus, no vector or technique, awareness only
21 | publish | notable | PD-11 (c) supplier in the home region | incident floor | likely | Swiss host's database backups downloaded; customers can check notice and rotate stored secrets
22 | publish | notable | PD-11 (a) hardening change | PD-11 (b) no exploitation, on-path precondition | likely | SMB signing no longer protects; no Windows update, mitigations need a decision
23 | drop | - | PD-11 (b) normal patch cadence | PD-8 (a) fresh patch on a covered flaw | coin-flip | Code execution through Wireshark not established, no exploitation there; ordinary tool update
24 | publish | notable | PD-11 (b) exploited in the wild | doubt about relevance (end-of-life Joomla 3) | likely | Webshell campaigns, no fix; municipal sites plausibly still run Joomla 3
25 | publish | notable | PD-11 (c) sector nexus and transferable lesson | incident floor (flaw and product unnamed) | likely | Hosted municipal supplier breached through exploited Microsoft flaw; Swiss communes share the dependency
26 | publish | notable | PD-11 (d) primary technical analysis | calibration 7 days | coin-flip | Structural detection and hardening for AI-assisted analysis; little malware use, no nexus
27 | drop | - | calibration "only for awareness" | PD-11 (a) near-term change | likely | Vendor portal access change, no threat or flaw; original report a week old
28 | publish | notable | PD-11 (c) sector nexus and transferable lesson | incident floor | likely | Neighbouring ministry's mobile management abused; outside notice and containment are transferable, vector unknown
29 | drop | - | item 8 named precondition (non-default settings) | release triaged by its worst flaw (mod_php code execution) | coin-flip | Every critical flaw needs an uncommon setup; no exploitation, normal patch cadence
30 | publish | routine | incident floor | PD-11 (c) transferable lesson | likely | Federal rail subsidiary data theft through unnamed partner; no vector, only phishing awareness

Certainty rates the publish/drop decision. The priority is less certain on 2, 7, 13, 16, 19, 21, 25 and 28.

Where the rule text was unclear:
1. "it is `routine` and at most two sentences plus its transfer ground" against "an incident in its region, sector or supply chain" (high bar): the Bedag case meets both. I let the floor win.
2. "no access vector, actor or behavior beyond the impact": it is unclear whether a stated containment step, a do-now customer task or an unnamed exploited flaw lifts an incident off the floor (21, 25, 28).
3. "internet-facing infrastructure" and "edge, mail, identity or management product": internal monitoring servers, OT controllers, print servers and CMS are not placed (3, 8, 12, 19).
4. "names the precondition that stops the attack (a non-default setting ... a rare deployment mode)": nothing says how common a setup must be to stop counting as one (1, 18, 29).
5. "Annual and quarterly threat reports get **one** entry" against "statistics without a defender takeaway" (drop): it is unclear whether PD-9 admits a report or only shapes it (10).
6. "drop items whose freshest source is outside `window_hours`" against "first coverage from a source's longer lookback": a card does not show which lookback applied (4, 16, 27).
7. "doubt about *relevance to this constituency* resolves toward drop": with an empty product watchlist, almost every product item carries that doubt (2, 12, 15, 24).
8. "exploited in the wild" sets no minimum evidence: a bare EUVD flag or a single vendor's telemetry had to be guessed at (19, 24).

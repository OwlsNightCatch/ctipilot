**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-07T04:23:14Z · ended_at=2026-12-07T04:28:30Z · duration_seconds=316

## Verification report: 2026-12-07T0356Z-intel (iter1.s2, role first)

### F3 Citation does not support the claim

#1 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · claim 41a709c337 · "Kubio and seven sibling WordPress plugins run attacker JavaScript in wp-admin and create hidden administrators"
  The title asserts that all eight plugins run the attacker JavaScript and create hidden administrators. Wordfence (https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/) says 'Kubio was the only plugin for which we observed the malicious notice execute' and 'We did not observe this payload execute through the other affected plugins, but their notification handling remains vulnerable'; the four legacy plugins cached the notice but did not display it, and 'The SiteLeads and iConvert feeds were clean when we checked them'. Reword so only Kubio is stated as having executed the chain and the seven siblings as sharing the unescaped-notice flaw.
  class: modality

#2 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · claim f66a48183e · "attackers placed malicious notices on two vendor-operated feeds that eight ExtendThemes WordPress plugins poll"
  Wordfence names the two poisoned feeds as kubiobuilder.com (Kubio) and extendthemes.com (the four legacy plugins: Colibri, Mesmerize, Materialis, One Page Express). SiteLeads, iConvert Email Marketer and iConvert Promoter request their own product websites, and 'The SiteLeads and iConvert feeds were clean when we checked them'. Five plugins poll the poisoned feeds, eight print notice content unescaped. The same sentence also says 'The plugins print the notice unescaped' without the page's 'can' or the fact that only Kubio displayed it.
  class: scope

#3 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · claim 326ad3e21f · "placed malicious notices on two vendor-operated feeds that the plugins poll for dashboard promotions, and the plugins print a notice's message field unescaped, so its JavaScript runs for every logged-in user who opens wp-admin"
  Same defect as the summary, in the opening clause. The page says 'its unescaped content can run arbitrary JavaScript in the browser of any logged-in user who opens wp-admin' (a dropped hedge: the notice executed only through Kubio, the legacy plugins skipped it on a date check) and that SiteLeads and iConvert feeds were clean. 'The plugins poll' the poisoned feeds covers five plugins, not eight. State the five, keep 'can', and say seven siblings carry the flaw without observed execution.
  class: scope

#4 · 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes · claim efa5f52fa2 · "the bus company's agent read EC2 role credentials through that request forgery, on an instance whose metadata service required no session token, then changed an ECR repository's tag immutability, replaced the image under the release tag, restored the setting and restarted the deployment"
  The sentence chains the EC2 role credentials straight to the ECR change. Gambit (https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents) says 'The EksNodeRole credentials had read access to AWS Secrets Manager. Among the 30 or more secrets was a long-term IAM access key (DevopsAccessKey) that could be used to assume a role with Action=* and Resource=*', and only then 'It later pushed a modified container image to ECR'. The omitted hop (node-role credentials, Secrets Manager key, assumed wildcard role) is the principal a defender must look for in the account audit trail that the section's closing sentence points to. Add the hop or narrow the sentence.
  class: scope

### F4 Unsupported / hallucinated facts

#5 · 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes · claim 67a7bedd5b · "It also describes cloud and CDN control-plane changes at four US victims: ECR tag immutability changed and restored, MX records moved to Cloudflare Email Routing, an EKS cluster-admin access entry created."
  The new section describes control-plane changes at three victims: a US bus company (ECR), a US retailer (MX records, Cloudflare tunnel) and a US print-on-demand platform (EKS access entry). The fourth victim in the section, the US parking operator, is a JWT-secret reinfection with no control-plane change, and the record's own list names three changes. Change 'four' to 'three' so the record states what the section states.
  class: count

### F8 Needs more research

#8 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · "**Detection:** ... In web logs, user-creation and plugin-upload requests from one administrator session seconds after a dashboard load match the chain; Wordfence's post lists the indicators and feed endpoints."
  Two supported detection tells dropped out. (1) Wordfence: 'because the image source is the relative path x, each page view that displays the notice can generate a 404 request for /wp-admin/x in the server's access logs' (the earliest web-log signal, listed under Server Logs as 404s from administrator sessions followed by the user-creation and plugin-upload requests). (2) The plugin's own cached notification transient (for Kubio '_transient_kubio_remote_notifications' containing 'onerror') tells a defender whether the poisoned notice was delivered, which the takeaway's 'delete the cached notices' presupposes. The web-log sentence in the entry is also uncited and generic. Add both tells with the Wordfence citation.

### F13 Analytical link as fact

#6 · 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes · claim dc459ab1d4 · "it names that actor Ling and calls it a rebranded ARTEX"; entities now include "tool:artex""
  Gambit's post ties 'Ling - its rebranded ARTEX' to the actor behind the October 2026 Railway breach and its AI-platform-provider and agent-runtime-startup targets ('The same threat actor, or more precisely "Ling" - its rebranded ARTEX, employed very different techniques depending on the target'). No cited page says Ling or ARTEX operated the Strix/Cairn/Hermes retail-skimmer campaign; the retail primary (autonomous-ai-agents-online-retailers-25-a-company) contains no ARTEX mention, and the synthesis post introduces that campaign only as 'a financially motivated operator who used three open-source AI frameworks'. The section never names Railway, so 'the same threat actor' has no antecedent and reads as this entry's operator, and the added `tool:artex` entity asserts the link. Name the Railway-breach actor as Gambit's example, state that Gambit does not link it to the retail operator, and drop `tool:artex` from entities (techniques and sources fields can stay).
  class: attribution

### F15 Name collision unflagged

#7 · 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes · claim dc459ab1d4 · "calls it a rebranded ARTEX"
  In the store, ARTEX is registry key tool:artex, an open-source multi-agent LLM penetration-testing framework carried by 10+ entries (Storm-0940, FBI FLASH, Sophos CTU, Accenture APEX). Gambit uses ARTEX as the earlier name of an actor ('Ling - its rebranded ARTEX'), and 'Ling' resolves to nothing in the registry. The section reuses the codename for a different kind of entity with no disambiguation. Add one clause saying Gambit uses ARTEX as an actor name while other coverage uses it for the framework.

### F16 Org-triage or priority miscalibration

#9 · 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven · claim d2d6a7b8b4 · "priority: notable"
  Rated notable, yet Wordfence reports an active compromise: the poisoned Kubio notice 'had no time boundary and a display delay of zero days, so Kubio showed it as soon as the feed had been cached', Kubio has 'more than 80,000 active installations' (roughly 145,000 more on the four legacy plugins), 'The kubiobuilder.com endpoint was still serving the payload' at 11:16 UTC, removal 'has not been confirmed', and the plugins are closed so no fix can be downloaded. Any admin dashboard visit on an exposed Kubio site yields a hidden administrator, and the action (deactivate or block the feed, audit admin accounts) falls inside 7 days. WordPress is widely deployed across public-sector sites. That clears the high bar (plausible constituency exposure and a decision within 7 days beyond the regular cycle); set high or record why notable holds.

### Verdict

NEEDS_FIXES (truth: 7, editorial: 2, advisory: 0)

Coverage: no missed angle found in shard s2 (whole-run checks 19 and 20 belong to shard s1); no stored entry on the earlier BdThemes feed-poisoning incident exists to cross-reference
Claims: 33 in scope, 33 with a verdict row (F13 1, F3 4, F4 1, ok 27)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  claim_id: 41a709c337
  url_or_quote: "Kubio and seven sibling WordPress plugins run attacker JavaScript in wp-admin and create hidden administrators"
  summary: "The title asserts that all eight plugins run the attacker JavaScript and create hidden administrators. Wordfence (https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/) says 'Kubio was the only plugin for which we observed the malicious notice execute' and 'We did not observe this payload execute through the other affected plugins, but their notification handling remains vulnerable'; the four legacy plugins cached the notice but did not display it, and 'The SiteLeads and iConvert feeds were clean when we checked them'. Reword so only Kubio is stated as having executed the chain and the seven siblings as sharing the unescaped-notice flaw."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  claim_id: f66a48183e
  url_or_quote: "attackers placed malicious notices on two vendor-operated feeds that eight ExtendThemes WordPress plugins poll"
  summary: "Wordfence names the two poisoned feeds as kubiobuilder.com (Kubio) and extendthemes.com (the four legacy plugins: Colibri, Mesmerize, Materialis, One Page Express). SiteLeads, iConvert Email Marketer and iConvert Promoter request their own product websites, and 'The SiteLeads and iConvert feeds were clean when we checked them'. Five plugins poll the poisoned feeds, eight print notice content unescaped. The same sentence also says 'The plugins print the notice unescaped' without the page's 'can' or the fact that only Kubio displayed it."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  claim_id: 326ad3e21f
  url_or_quote: "placed malicious notices on two vendor-operated feeds that the plugins poll for dashboard promotions, and the plugins print a notice's message field unescaped, so its JavaScript runs for every logged-in user who opens wp-admin"
  summary: "Same defect as the summary, in the opening clause. The page says 'its unescaped content can run arbitrary JavaScript in the browser of any logged-in user who opens wp-admin' (a dropped hedge: the notice executed only through Kubio, the legacy plugins skipped it on a date check) and that SiteLeads and iConvert feeds were clean. 'The plugins poll' the poisoned feeds covers five plugins, not eight. State the five, keep 'can', and say seven siblings carry the flaw without observed execution."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes
  claim_id: efa5f52fa2
  url_or_quote: "the bus company's agent read EC2 role credentials through that request forgery, on an instance whose metadata service required no session token, then changed an ECR repository's tag immutability, replaced the image under the release tag, restored the setting and restarted the deployment"
  summary: "The sentence chains the EC2 role credentials straight to the ECR change. Gambit (https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents) says 'The EksNodeRole credentials had read access to AWS Secrets Manager. Among the 30 or more secrets was a long-term IAM access key (DevopsAccessKey) that could be used to assume a role with Action=* and Resource=*', and only then 'It later pushed a modified container image to ECR'. The omitted hop (node-role credentials, Secrets Manager key, assumed wildcard role) is the principal a defender must look for in the account audit trail that the section's closing sentence points to. Add the hop or narrow the sentence."
- code: F4
  category: hallucinated-fact
  class: count
  entry: 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes
  claim_id: 67a7bedd5b
  url_or_quote: "It also describes cloud and CDN control-plane changes at four US victims: ECR tag immutability changed and restored, MX records moved to Cloudflare Email Routing, an EKS cluster-admin access entry created."
  summary: "The new section describes control-plane changes at three victims: a US bus company (ECR), a US retailer (MX records, Cloudflare tunnel) and a US print-on-demand platform (EKS access entry). The fourth victim in the section, the US parking operator, is a JWT-secret reinfection with no control-plane change, and the record's own list names three changes. Change 'four' to 'three' so the record states what the section states."
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes
  claim_id: dc459ab1d4
  url_or_quote: "it names that actor Ling and calls it a rebranded ARTEX"; entities now include \"tool:artex\""
  summary: "Gambit's post ties 'Ling - its rebranded ARTEX' to the actor behind the October 2026 Railway breach and its AI-platform-provider and agent-runtime-startup targets ('The same threat actor, or more precisely \"Ling\" - its rebranded ARTEX, employed very different techniques depending on the target'). No cited page says Ling or ARTEX operated the Strix/Cairn/Hermes retail-skimmer campaign; the retail primary (autonomous-ai-agents-online-retailers-25-a-company) contains no ARTEX mention, and the synthesis post introduces that campaign only as 'a financially motivated operator who used three open-source AI frameworks'. The section never names Railway, so 'the same threat actor' has no antecedent and reads as this entry's operator, and the added `tool:artex` entity asserts the link. Name the Railway-breach actor as Gambit's example, state that Gambit does not link it to the retail operator, and drop `tool:artex` from entities (techniques and sources fields can stay)."
- code: F15
  category: name-collision-unflagged
  entry: 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes
  claim_id: dc459ab1d4
  url_or_quote: "calls it a rebranded ARTEX"
  summary: "In the store, ARTEX is registry key tool:artex, an open-source multi-agent LLM penetration-testing framework carried by 10+ entries (Storm-0940, FBI FLASH, Sophos CTU, Accenture APEX). Gambit uses ARTEX as the earlier name of an actor ('Ling - its rebranded ARTEX'), and 'Ling' resolves to nothing in the registry. The section reuses the codename for a different kind of entity with no disambiguation. Add one clause saying Gambit uses ARTEX as an actor name while other coverage uses it for the framework."
- code: F8
  category: needs-more-research
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  url_or_quote: "**Detection:** ... In web logs, user-creation and plugin-upload requests from one administrator session seconds after a dashboard load match the chain; Wordfence's post lists the indicators and feed endpoints."
  summary: "Two supported detection tells dropped out. (1) Wordfence: 'because the image source is the relative path x, each page view that displays the notice can generate a 404 request for /wp-admin/x in the server's access logs' (the earliest web-log signal, listed under Server Logs as 404s from administrator sessions followed by the user-creation and plugin-upload requests). (2) The plugin's own cached notification transient (for Kubio '_transient_kubio_remote_notifications' containing 'onerror') tells a defender whether the poisoned notice was delivered, which the takeaway's 'delete the cached notices' presupposes. The web-log sentence in the entry is also uncited and generic. Add both tells with the Wordfence citation."
- code: F16
  category: org-triage
  entry: 2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven
  claim_id: d2d6a7b8b4
  url_or_quote: "priority: notable"
  summary: "Rated notable, yet Wordfence reports an active compromise: the poisoned Kubio notice 'had no time boundary and a display delay of zero days, so Kubio showed it as soon as the feed had been cached', Kubio has 'more than 80,000 active installations' (roughly 145,000 more on the four legacy plugins), 'The kubiobuilder.com endpoint was still serving the payload' at 11:16 UTC, removal 'has not been confirmed', and the plugins are closed so no fix can be downloaded. Any admin dashboard visit on an exposed Kubio site yields a hidden administrator, and the action (deactivate or block the feed, audit admin accounts) falls inside 7 days. WordPress is widely deployed across public-sector sites. That clears the high bar (plausible constituency exposure and a decision within 7 days beyond the regular cycle); set high or record why notable holds."
```

## Retro

The Gambit synthesis cache body exceeds the console limit, so reading it whole cost a persisted-file round trip; a per-claim passage window around the cited paragraph would have sufficed.
Rating-surface claims (priority, classification) have no verdict code for editorial findings, so an F16 finding had to name a claim row marked ok.
none

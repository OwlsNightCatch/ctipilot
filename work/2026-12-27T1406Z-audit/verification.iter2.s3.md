**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T07:50:48Z · ended_at=2026-12-31T08:02:21Z · duration_seconds=693

## Verification report: 2026-12-27T1406Z-audit (iter2.s3, role post-fix)

### Deltas

- #20 GTG hotel scoping: applied and scoped to affected hotels; see the new F8 (no hotel named, no sign to check).
- #93 Trellix narrating sentence: confirmed removed.
- #111 CaptiveCrunch Black Lotus hedge: confirmed against the page.
- #112 CaptiveCrunch first-version statement: confirmed; no page names government or diplomatic travellers as campaign targets.
- #113 ARTEX action (disable those showing Expel's pattern): confirmed in the action text.
- #114 ARTEX narrating clause: confirmed removed.
- #155 Langflow score dispute: confirmed (maintainer 9.9, GitHub Advisory Database 8.4, updated 2026-12-16).
- #156 Langflow record summary: confirmed, it now includes the score sentence.
- #170 isolated-vm transferList path: confirmed against maintainer and Endor Labs.
- #171 isolated-vm body path: confirmed.
- #188 authentik 'could take over' (correction section): confirmed.
- #189 authentik change line: confirmed.
- #190 authentik narration removed, 'upgrade within days', record summary: confirmed.
- #196 UNC1151 hunt action dropped, sender-domain caveat kept: confirmed.
- #197 UNC1151 phrase fixed: confirmed.
- #198 UNC1151 registry attribution (pre-existing): declined and carried forward.
- #162 Gunra summary: applied as proposed, but the proposed wording drops 'including' (new F3).
- #163 Gunra section quote: confirmed.
- #164 Gunra record summary states the detection change: confirmed.

### F3 Citation does not support the claim

#1 · 2026-08-28/isolated-vm-toctou-type-confusion-sandbox-escape · claim cf9a63b8a6 · ""isolated-vm (1M+ weekly downloads) is the sandbox of record ...: Endor Labs names n8n ..., Activepieces, Mastra AI ..., Budibase ..., Sim.ai, Directus and Rocket.Chat as production consumers ... ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4))""
  The paragraph's only citation is the one this fire put at its end, the maintainer advisory, and it carries none of these facts (no line of its body matches n8n, Activepieces, Mastra, Budibase, Sim.ai, Directus, Rocket or weekly). Endor Labs' page carries them ("isolated-vm (1M+ weekly downloads), a sandbox that is widely used in popular AI-related projects like n8n, Activepieces, or Mastra AI"). Fix: cite [Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm) at the end of the first sentence.
  class: attribution

#2 · 2026-08-01/captivecrunch-storm-2945-hospitality-captive-portal-rat · claim 26968dda98, c8d63a2911, 0a39df0b30 · ""Storm-2945 resumed the CaptiveCrunch campaign on 29 September 2026" (update section and record summary) and "the campaign resumed on 29 September" (main analysis)"
  The page dates the observation, not the resumption: "On September 29, 2026, Microsoft Threat Intelligence observed Storm-2945, a sub-cluster of Midnight Blizzard, resuming their CaptiveCrunch campaign". The summary field already has it right. Fix all three: "Microsoft saw the campaign resume on 29 September 2026".
  class: date

#3 · 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable · claim 34abd0e44c · "summary: "Initial access is primarily exploitation of known vulnerabilities in internet-facing firewall and VPN appliances""
  The advisory says "primarily through the exploitation of known vulnerabilities in internet-facing devices [T1190], including firewall and VPN appliances". The summary drops "including" and so puts "primarily" on firewall and VPN appliances only (wording the previous pass proposed). Fix, as the correction section already reads: "... in internet-facing devices, firewall and VPN appliances included".
  class: scope

### F8 Needs more research

#4 · 2026-08-01/captivecrunch-storm-2945-hospitality-captive-portal-rat · claim 4503a477d1 · "actions[1]: "Enforce always-on, full-tunnel VPN on corporate devices so DNS and web traffic leave through the corporate network before touching a venue gateway""
  ReliaQuest makes the control work only on a condition the action drops: "Effective implementation requires the VPN to establish automatically on network connection, with controls that prevent internet access until the tunnel is active." It matters here because the lure fires on the connectivity check. Fix: add "that starts automatically and blocks internet access until the tunnel is up".
  class: actions

#5 · 2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage · claim ad1523fa9e, 23250204be · ""Staff who used the WiFi of such a hotel need a compromise check of the phone or computer they used ... No source states how the named implants persist on a host.""
  The check cannot be run: Anthropic names no vendor, hotel or country and gives no sign. Its report points to Microsoft's ("Microsoft Threat Intelligence published a report on the method of theft and malware delivery used here"), which gives persistence ("CornFlake registers a Windows service, a Registry Run key, a scheduled task"). Fix: say that no hotel is named and point the check at those three mechanisms, cited to Microsoft, in place of the last sentence (no service names).

#6 · 2026-12-31/cve-2026-156971-lemonldap-ng-missing-saml-signature-check · claim 09fe54566c · ""Detection: ... look for ... directory password changes made through the login form.""
  The sign matches every legitimate renewal, which the cited announcement gives as the form's purpose: "The login form can renew an expired password: an anonymous user submits a username, an old password and a new one." Fix: "... password changes made through the login form for accounts whose password had not expired".

#7 · 2026-12-31/cve-2026-156971-lemonldap-ng-missing-saml-signature-check · claim 4e0ca1a26e · ""Two flaws weaken a mandatory second factor ... (CVE-2026-135672)" and "Defender takeaway: ... Until you upgrade, set tokenUseGlobalStorage to 1 and give every federation a template ...""
  A reader who requires a second factor gets no exposure test or interim step for the bypass CVE-2026-135672. The announcement gives one: "Since version 2.0.16, the attack fails when the victim's existing second factor has an authentication level above the first factor's level. By default no such level is set." Fix: add that condition; it can replace "Seven of the 14 flaws announced let an attacker log in as someone else or take over an account."
  class: fix

### F11 Editorial / less-is-more flags

#8 · 2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage · claim 6eb7e66b48 · ""The hotel WiFi lures were not limited to travellers with a link to Ukraine, as first published.""
  The sentence reads as if the first version already said this (section and record summary). Fix: "The first version tied the hotel WiFi lures to Ukraine-linked travellers; they were not limited to them."

### Verdict

NEEDS_FIXES (truth: 3, editorial: 4, advisory: 1)

Coverage: no missed angle found
Claims: 101 in scope, 101 with a verdict row (F3 5, ok 96)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-08-28/isolated-vm-toctou-type-confusion-sandbox-escape
  claim_id: "cf9a63b8a6"
  url_or_quote: >-
    "isolated-vm (1M+ weekly downloads) is the sandbox of record ...: Endor Labs names n8n ..., Activepieces, Mastra AI ..., Budibase ..., Sim.ai, Directus and Rocket.Chat as production consumers ... ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4))"
  summary: >-
    The paragraph's only citation is the one this fire put at its end, the maintainer advisory, and it carries none of these facts (no line of its body matches n8n, Activepieces, Mastra, Budibase, Sim.ai, Directus, Rocket or weekly). Endor Labs' page carries them ("isolated-vm (1M+ weekly downloads), a sandbox that is widely used in popular AI-related projects like n8n, Activepieces, or Mastra AI"). Fix: cite [Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm) at the end of the first sentence.
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-08-01/captivecrunch-storm-2945-hospitality-captive-portal-rat
  claim_id: ["26968dda98", "c8d63a2911", "0a39df0b30"]
  url_or_quote: >-
    "Storm-2945 resumed the CaptiveCrunch campaign on 29 September 2026" (update section and record summary) and "the campaign resumed on 29 September" (main analysis)
  summary: >-
    The page dates the observation, not the resumption: "On September 29, 2026, Microsoft Threat Intelligence observed Storm-2945, a sub-cluster of Midnight Blizzard, resuming their CaptiveCrunch campaign". The summary field already has it right. Fix all three: "Microsoft saw the campaign resume on 29 September 2026".
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable
  claim_id: "34abd0e44c"
  url_or_quote: >-
    summary: "Initial access is primarily exploitation of known vulnerabilities in internet-facing firewall and VPN appliances"
  summary: >-
    The advisory says "primarily through the exploitation of known vulnerabilities in internet-facing devices [T1190], including firewall and VPN appliances". The summary drops "including" and so puts "primarily" on firewall and VPN appliances only (wording the previous pass proposed). Fix, as the correction section already reads: "... in internet-facing devices, firewall and VPN appliances included".
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-08-01/captivecrunch-storm-2945-hospitality-captive-portal-rat
  claim_id: "4503a477d1"
  url_or_quote: >-
    actions[1]: "Enforce always-on, full-tunnel VPN on corporate devices so DNS and web traffic leave through the corporate network before touching a venue gateway"
  summary: >-
    ReliaQuest makes the control work only on a condition the action drops: "Effective implementation requires the VPN to establish automatically on network connection, with controls that prevent internet access until the tunnel is active." It matters here because the lure fires on the connectivity check. Fix: add "that starts automatically and blocks internet access until the tunnel is up".
- code: F8
  category: needs-more-research
  entry: 2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage
  claim_id: ["ad1523fa9e", "23250204be"]
  url_or_quote: >-
    "Staff who used the WiFi of such a hotel need a compromise check of the phone or computer they used ... No source states how the named implants persist on a host."
  summary: >-
    The check cannot be run: Anthropic names no vendor, hotel or country and gives no sign. Its report points to Microsoft's ("Microsoft Threat Intelligence published a report on the method of theft and malware delivery used here"), which gives persistence ("CornFlake registers a Windows service, a Registry Run key, a scheduled task"). Fix: say that no hotel is named and point the check at those three mechanisms, cited to Microsoft, in place of the last sentence (no service names).
- code: F8
  category: needs-more-research
  entry: 2026-12-31/cve-2026-156971-lemonldap-ng-missing-saml-signature-check
  claim_id: "09fe54566c"
  url_or_quote: >-
    "Detection: ... look for ... directory password changes made through the login form."
  summary: >-
    The sign matches every legitimate renewal, which the cited announcement gives as the form's purpose: "The login form can renew an expired password: an anonymous user submits a username, an old password and a new one." Fix: "... password changes made through the login form for accounts whose password had not expired".
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-31/cve-2026-156971-lemonldap-ng-missing-saml-signature-check
  claim_id: "4e0ca1a26e"
  url_or_quote: >-
    "Two flaws weaken a mandatory second factor ... (CVE-2026-135672)" and "Defender takeaway: ... Until you upgrade, set tokenUseGlobalStorage to 1 and give every federation a template ..."
  summary: >-
    A reader who requires a second factor gets no exposure test or interim step for the bypass CVE-2026-135672. The announcement gives one: "Since version 2.0.16, the attack fails when the victim's existing second factor has an authentication level above the first factor's level. By default no such level is set." Fix: add that condition; it can replace "Seven of the 14 flaws announced let an attacker log in as someone else or take over an account."
- code: F11
  category: editorial-advisory
  entry: 2026-09-13/gtg-20006-anthropic-russia-ai-orchestrated-espionage
  claim_id: "6eb7e66b48"
  url_or_quote: >-
    "The hotel WiFi lures were not limited to travellers with a link to Ukraine, as first published."
  summary: >-
    The sentence reads as if the first version already said this (section and record summary). Fix: "The first version tied the hotel WiFi lures to Ukraine-linked travellers; they were not limited to them."
```

## Retro

Brief s3 lists 9 entries but scope s3 covers 10 others in part (gunra, zerotier, F5, macOS, konfipay sit in s4's brief; UNC1151, ARTEX, Trellix, authentik claims are not in this scope); split brief and scope from one shard list.
A wording a previous pass proposed was applied verbatim and carried a new narrowing (Gunra summary); proposed fixes need checking against the page sentence too.
The extract of the ReliaQuest page drops its Key Points and the GitHub advisory extract drops the 9.9 score, each costing a raw-page read; keeping those blocks in the extract would avoid it.

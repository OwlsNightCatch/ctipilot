# review entries/2026-11-05/vaud-m365-device-code-phishing-campaign-romandie.md against 093c17e266d85f8157633cd605589fa7e0c045ad for 2026-12-04T0355Z-intel: current state and every change whole; collapsed: evidence 4/5, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "Vaud and BACS warn of device-code phishing against Microsoft 365 in Switzerland: several organisations affected, one lure re-sent to 1,000+ contacts"
    5  headline: "Device-code phishing against Microsoft 365 in Switzerland: Vaud and BACS report cases; one lure sent to 1,000+"
    6  summary: >
    7    The canton of Vaud said on 2026-11-04 that a Microsoft 365 device-code phishing campaign is running in French-speaking Switzerland with several organisations affected, and BACS reported several cases in its week-48 review of 2026-12-01, one in which the lure was re-sent from the taken-over mailbox to more than a thousand contacts. Mail that appears to come from a known contact leads the reader to type a code on a genuine Microsoft sign-in page, which gives the attacker access without the password, and Huntress reports from a November campaign it tracked, with no Swiss victim named and no link to the Vaud campaign established, that operators then register their own Entra devices whose tokens survive a password reset until the device is deleted. Microsoft documents a Conditional Access policy that blocks the device code flow for tenants that do not need it, and BACS adds limiting it to IP ranges or regions.
    8  discovered_at: "2026-11-05T03:56:00Z"
    9  updated_at: "2026-12-04T04:33:30Z"
   10  event_date: "2026-11-04"
   11  run_id: 2026-11-05T0255Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [phishing, identity, cloud]
   15  regions: [switzerland]
   16  sectors: []
   17  entities: ["campaign:m365-device-code-phishing-romandie-2026-11", "product:microsoft-365"]
   18  techniques: [T1566.002, T1528, T1078.004, T1098.005]
   19  affected_products: ["Microsoft 365", "Microsoft Entra ID"]
   20  cves: []
   21  sources:
   22    - url: "https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365"
   23      publisher: "Canton of Vaud (news item, in French)"
   24      date: "2026-11-04"
   25      role: primary
   26    - url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-authentication-flows"
   27      publisher: "Microsoft Learn (Block authentication flows with Conditional Access policy)"
   28      date: "2026-04-07"
   29      role: corroborating
   30    - url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows"
   31      publisher: "Microsoft Learn (Authentication flows as a condition in Conditional Access policy)"
   32      date: "2026-03-24"
   33      role: corroborating
   34    - url: "https://www.huntress.com/blog/device-code-phishing-m365-registrations"
   35      publisher: "Huntress"
   36      date: "2026-12-03"
   37      role: corroborating
   38    - url: "https://www.bacs.admin.ch/de/26w48-de"
   39      publisher: "BACS (NCSC.ch), Wochenrückblick Woche 48 (in German)"
   40      date: "2026-12-01"
   41      role: corroborating
   42  closed_sources: []
   43  evidence:
        … 4 evidence record(s) unchanged since 093c17e266d85f8157633cd605589fa7e0c045ad, lines 44-59
   60    - quote: "A password reset alone doesn't remove the access; the device has to be deleted."
   61      publisher: "Huntress"
   62      source_url: "https://www.huntress.com/blog/device-code-phishing-m365-registrations"
   63  verification: single-source
   64  sourcing_note: >
   65    The canton of Vaud's notice, a first-party cantonal authority, is the only source for the campaign, and BACS's week-48 review of 2026-12-01 independently reports several device-code phishing cases without naming Vaud or the lure infrastructure, so it corroborates the technique and not the campaign. The Conditional Access lever and the sign-in telemetry come from Microsoft's documentation, the scoping option and post-takeover steps from BACS, and the registered-device step from Huntress's own telemetry, which names no Swiss victim.
   66  confidence: medium
   67  references:
   68    - 2026-05-23/fbi-psa260521-kali365-oauth-device-code-phaas-bypasses-m365
   69    - 2026-10-23/m365-token-spray-replay-rogue-entra-devices-mfa-wipe
   70  deep_dive: false
   71  deep_dive_category: null
   72  org_triage: null
   73  classification:
   74    reliability: A
   75    credibility: 2
   76  watchlist_hit: false
   77  actions:
   78    - "In every Microsoft 365 tenant your organisation runs or administers, audit device code sign-ins with the authentication protocol filter of the sign-in logs and, where no documented device needs the flow, create a Conditional Access policy with the Authentication flows condition set to Device code flow and Block access, starting in report-only mode and excluding emergency-access accounts and, where devices register through it, the Device Registration Service."
   79    - "For every account that approved a device code or was reported phished, list its registered Entra devices and MFA methods in the audit log and delete the ones nobody enrolled, because a password reset does not remove a registered device's access."
   80  updates:
   81  … 2026-12-02T04:51:38Z update: BACS's week-48 review reports several device-code phishing cases in Switzerland in the past week, with a code valid for 15 minutes by default, no credential prompt for an already signed-in victim and, in one case, the lure re-sent from the taken-over mailbox to more than a thousand contacts; BACS also advises limiting the flow to IP ranges or regions.
   90    - at: "2026-12-04T04:33:30Z"
   91      run_id: 2026-12-04T0355Z-intel
   92      type: update
   93      summary: >
   94        Huntress reports, from its own managed identity telemetry, a November 2026 device-code phishing
   95        campaign that registered rogue Entra devices at 305 organisations, with no Swiss victim named: the
   96        device's Primary Refresh Token survives a password reset, so the device itself must be deleted, and
   97        Huntress hunts for registrations with the toolkit's stale default build and no hardware identifiers.
   98      fields: [actions, body, evidence, sources, sourcing_note, summary, techniques, title]
   99  migrated_from: null
  100  ---
  101  
  102  The canton of Vaud said on 2026-11-04 that a phishing campaign is currently running in French-speaking Switzerland and that several organisations have already been affected (translated from French) ([Canton of Vaud, 2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)). The messages can appear to come from a company or a known contact and invite the reader to view an invoice, open a document or verify information through a link; the campaign uses device-code phishing, which gets the victim to type a code on a genuine Microsoft authentication page and so gives the attackers fraudulent access to the Microsoft 365 account ([Canton of Vaud, 2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)). The links printed in the notice combine a company-style name and a portal word on a workers.dev subdomain whose second label starts with a cloud-storage word and an identifier, and the canton says other addresses can be used too ([Canton of Vaud, 2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)). The notice names no actor, kit, count of organisations, sector or start date. BACS's week-48 review of 2026-12-01 reports several device-code phishing cases in the past week (translated from German): the code the victim types was generated beforehand by the attacker and is valid for 15 minutes by default, a victim who is already signed in to Microsoft sees no credential prompt, and in the case BACS describes the lure was re-sent from the taken-over mailbox to more than a thousand contacts, which it calls chain phishing ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26w48-de)).
  103  
  104  **Exposure:** any Microsoft 365 tenant whose users can complete the device code flow, which Microsoft describes as meant for devices without local input such as shared devices or digital signage and as a high-risk method that phishing can use ([Microsoft Learn, 2026-03-24](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows)).
  105  
  106  **Detection:** mail, web proxy and DNS telemetry for links to workers.dev subdomains of the structure above; in the Entra sign-in logs, device code events found with the authentication protocol filter ([Microsoft Learn, 2026-03-24](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows)). Microsoft says protocol tracking persists through token refreshes, so later sign-ins in the same session can fall under an authentication-flows policy, and it records an original transfer method property in the activity details of the Conditional Access sign-in logs ([Microsoft Learn, 2026-03-24](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows)). Huntress's hunt for the follow-on step is Entra audit-log device registrations that report the stale default build string of the public ROADtools toolkit and carry no hardware identifiers ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).
  107  
  108  **Triage:** Microsoft documents device code sign-in for shared devices and signage; a device-code sign-in by a user who has no such device, soon after that user received a mailed link, falls outside that use ([Microsoft Learn, 2026-03-24](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows)).
  109  
  110  **Defender takeaway:** where the tenant has no documented need for device code flow, Microsoft recommends blocking it with a Conditional Access policy, testing in report-only mode and auditing existing use first ([Microsoft Learn, 2026-04-07](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-authentication-flows)). Tell users never to enter a Microsoft login code at a third party's request and to call IT support at once after entering one, as the canton instructs ([Canton of Vaud, 2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)). BACS adds that where the flow is needed it can be limited to specific IP address ranges or regions, and that after a takeover the response is to end active sessions, revoke access tokens, reset passwords and warn all potential recipients ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26w48-de)). Where the operator registered a device, Huntress says a password reset alone does not remove the access and the device must be deleted ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).
  111  
  112  ## Update — 2026-12-02T04:51:38Z   … unchanged since 093c17e266d85f8157633cd605589fa7e0c045ad, 235 words, lines 112-115
  116  ## Update — 2026-12-04T04:33:30Z
  117  
  118  Huntress reports that, through November 2026, device-code phishing led to 468 rogue device registrations across 326 identities in 305 organisations, from lures disguised as an Adobe-protected non-disclosure agreement and sign-ins through the Microsoft Authentication Broker application, mostly from residential and business broadband in the US and UK, with no named actor and no Swiss victim named ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)). After the victim approves the code, the operator redeems the resulting token against the device registration service and registers an Entra-joined device; a device registered to a compromised account receives a Primary Refresh Token that keeps working after a password reset and can satisfy Conditional Access rules that require a registered device, so the device has to be deleted ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)). No IP address served more than two victims, so Huntress says IP blocklists will not stop the activity ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).
  119  
  120  Huntress's hunt: device-code sign-ins that show an interrupt for the Authentication Broker application and then move to non-interactive sign-ins from a programmatic user agent, and audit-log device registrations that report the toolkit's stale default Windows build and carry no hardware identifiers. If one is found it says to delete the device in Entra ID, revoke the user's sessions and reset the credentials, and as prevention to limit who can register or join devices and how many, and to require MFA to register a device ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 093c17e266d85f8157633cd605589fa7e0c045ad: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -4 +4 @@ kind: threat
title: "Vaud and BACS warn of device-code phishing against Microsoft 365[-accounts-] in [-Switzerland, with-]{+Switzerland:+} several organisations [-already affected and, in-]{+affected,+} one[-case BACS describes, the-] lure re-sent[-from a taken-over mailbox-] to [-more than 1,000-]{+1,000++} contacts"
@@ -7,5 +7 @@ summary: >
  The canton of Vaud said on 2026-11-04 that a Microsoft 365 device-code phishing campaign is running in French-speaking Switzerland [-and that-]{+with+} several organisations[-are already-] affected, and BACS reported several[-device-code phishing-] cases in its week-48 review of 2026-12-01, one in which the lure was re-sent from the taken-over mailbox to more than a thousand contacts. Mail that appears to come from a known contact leads the reader to type a code on a genuine Microsoft sign-in page, which gives the attacker access {+without the password, and Huntress reports from a November campaign it tracked, with no Swiss victim named and no link+} to the [-account without its password.-]{+Vaud campaign established, that operators then register their own Entra devices whose tokens survive a password reset until the device is deleted.+} Microsoft documents a Conditional Access policy that blocks the device code flow for tenants that do not need it, and BACS adds limiting it to IP ranges or regions.
@@ -13 +9 @@ discovered_at: "2026-11-05T03:56:00Z"
updated_at: [-"2026-12-02T04:51:38Z"-]{+"2026-12-04T04:33:30Z"+}
@@ -22 +18 @@ entities: ["campaign:m365-device-code-phishing-romandie-2026-11", "product:micro
techniques: [T1566.002, T1528, [-T1078.004]-]{+T1078.004, T1098.005]+}
@@ -38,3 +34,3 @@ sources:
  - url: [-"https://developers.cloudflare.com/workers/configuration/routing/workers-dev/"-]{+"https://www.huntress.com/blog/device-code-phishing-m365-registrations"+}
    publisher: [-"Cloudflare Docs (workers.dev routes)"-]{+"Huntress"+}
    date: [-"2026-09-22"-]{+"2026-12-03"+}
@@ -63,0 +60,3 @@ evidence:
  {+- quote: "A password reset alone doesn't remove the access; the device has to be deleted."+}
{+    publisher: "Huntress"+}
{+    source_url: "https://www.huntress.com/blog/device-code-phishing-m365-registrations"+}
@@ -66,5 +65 @@ sourcing_note: >
  The canton of Vaud's notice, a first-party cantonal [-authority speaking for its own jurisdiction,-]{+authority,+} is the only source for the [-campaign; it names no-]
[-  actor, phishing kit, number or sector of affected organisations or start date.-]{+campaign, and+} BACS's week-48 [-review, a federal authority,-]{+review of 2026-12-01+} independently reports several device-code phishing cases[-in the past week-] without naming [-Vaud, Romandie, a canton-]{+Vaud+} or the lure infrastructure, so it corroborates the technique and not the campaign. The[-notice (French) and the review (German) are quoted here in English translation. The-] Conditional Access lever and the sign-in telemetry come from Microsoft's documentation, the scoping option and[-the-] post-takeover steps from [-BACS.-]{+BACS, and the registered-device step from Huntress's own telemetry, which names no Swiss victim.+}
@@ -83,0 +79 @@ actions:
  {+- "For every account that approved a device code or was reported phished, list its registered Entra devices and MFA methods in the audit log and delete the ones nobody enrolled, because a password reset does not remove a registered device's access."+}
@@ -93,0 +90,9 @@ updates:
  {+- at: "2026-12-04T04:33:30Z"+}
{+    run_id: 2026-12-04T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Huntress reports, from its own managed identity telemetry, a November 2026 device-code phishing+}
{+      campaign that registered rogue Entra devices at 305 organisations, with no Swiss victim named: the+}
{+      device's Primary Refresh Token survives a password reset, so the device itself must be deleted, and+}
{+      Huntress hunts for registrations with the toolkit's stale default build and no hardware identifiers.+}
{+    fields: [actions, body, evidence, sources, sourcing_note, summary, techniques, title]+}
@@ -97 +102 @@ migrated_from: null
The canton of Vaud said on 2026-11-04 that a phishing campaign is currently running in French-speaking Switzerland and that several organisations have already been affected (translated from French) ([Canton of Vaud, 2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)). The messages can appear to come from a company or a known contact and invite the reader to view an invoice, open a document or verify information through a link; the campaign uses device-code phishing, which gets the victim to type a code on a genuine Microsoft authentication page and so gives the attackers fraudulent access to the Microsoft 365 account ([Canton of Vaud, 2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)). The links printed in the notice combine a company-style name and a portal word on a workers.dev subdomain whose second label starts with a cloud-storage word and an identifier, and the canton says other addresses can be used too ([Canton of Vaud, [-2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)); workers.dev is the route assigned to every Cloudflare Worker ([Cloudflare Docs, 2026-09-22](https://developers.cloudflare.com/workers/configuration/routing/workers-dev/)).-]{+2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)).+} The notice names no actor, kit, count of organisations, sector or start date. BACS's week-48 review of 2026-12-01 reports several device-code phishing cases in the past week (translated from German): the code the victim types was generated beforehand by the attacker and is valid for 15 minutes by default, a victim who is already signed in to Microsoft sees no credential prompt, and in the case BACS describes the lure was re-sent from the taken-over mailbox to more than a thousand contacts, which it calls chain phishing ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26w48-de)).[-BACS names no canton or lure infrastructure.-]
@@ -101 +106 @@ The canton of Vaud said on 2026-11-04 that a phishing campaign is currently runn
**Detection:** mail, web proxy and DNS telemetry for links to workers.dev subdomains of the structure above; in the Entra sign-in logs, device code events found with the authentication protocol filter ([Microsoft Learn, 2026-03-24](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows)). Microsoft says protocol tracking persists through token refreshes, so later sign-ins in the same session can fall under an authentication-flows policy, and it records an original transfer method property in the activity details of the Conditional Access sign-in logs ([Microsoft Learn, 2026-03-24](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows)). {+Huntress's hunt for the follow-on step is Entra audit-log device registrations that report the stale default build string of the public ROADtools toolkit and carry no hardware identifiers ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).+}
@@ -105 +110 @@ The canton of Vaud said on 2026-11-04 that a phishing campaign is currently runn
**Defender takeaway:** where the tenant has no documented need for device code flow, Microsoft recommends blocking it with a Conditional Access policy, testing in report-only mode and auditing existing use first ([Microsoft Learn, 2026-04-07](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-authentication-flows)). Tell users never to enter a Microsoft login code at a third party's[-request, and that anyone who has entered a code or validated an authentication-] request [-must-]{+and to+} call IT support at [-once, which is-]{+once after entering one, as+} the [-canton's own instruction-]{+canton instructs+} ([Canton of Vaud, 2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)). BACS adds that where the flow is needed it can be limited to specific IP address ranges or regions, and that after a takeover the response is to end active sessions, revoke access tokens, reset passwords and warn all potential recipients ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26w48-de)). {+Where the operator registered a device, Huntress says a password reset alone does not remove the access and the device must be deleted ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).+}
@@ -109,0 +115,6 @@ BACS's week-48 review of 2026-12-01 reports several cases of device-code phishin

{+## Update — 2026-12-04T04:33:30Z+}

{+Huntress reports that, through November 2026, device-code phishing led to 468 rogue device registrations across 326 identities in 305 organisations, from lures disguised as an Adobe-protected non-disclosure agreement and sign-ins through the Microsoft Authentication Broker application, mostly from residential and business broadband in the US and UK, with no named actor and no Swiss victim named ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)). After the victim approves the code, the operator redeems the resulting token against the device registration service and registers an Entra-joined device; a device registered to a compromised account receives a Primary Refresh Token that keeps working after a password reset and can satisfy Conditional Access rules that require a registered device, so the device has to be deleted ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)). No IP address served more than two victims, so Huntress says IP blocklists will not stop the activity ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).+}

{+Huntress's hunt: device-code sign-ins that show an interrupt for the Authentication Broker application and then move to non-interactive sign-ins from a programmatic user agent, and audit-log device registrations that report the toolkit's stale default Windows build and carry no hardware identifiers. If one is found it says to delete the device in Entra ID, revoke the user's sessions and reset the credentials, and as prevention to limit who can register or join devices and how many, and to require MFA to register a device ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).+}

---
schema: 1
kind: threat
title: "Vaud and BACS warn of device-code phishing against Microsoft 365 in Switzerland: several organisations affected, one lure re-sent to 1,000+ contacts"
headline: "Device-code phishing against Microsoft 365 in Switzerland: Vaud and BACS report cases; one lure sent to 1,000+"
summary: >
  The canton of Vaud said on 2026-11-04 that a Microsoft 365 device-code phishing campaign is running in French-speaking Switzerland with several organisations affected, and BACS reported several cases in its week-48 review of 2026-12-01, one in which the lure was re-sent from the taken-over mailbox to more than a thousand contacts. Mail that appears to come from a known contact leads the reader to type a code on a genuine Microsoft sign-in page, which gives the attacker access without the password, and Huntress reports from a November campaign it tracked, with no Swiss victim named and no link to the Vaud campaign established, that operators then register their own Entra devices whose tokens survive a password reset until the device is deleted. Microsoft documents a Conditional Access policy that blocks the device code flow for tenants that do not need it, and BACS adds limiting it to IP ranges or regions.
discovered_at: "2026-11-05T03:56:00Z"
updated_at: "2026-12-04T04:33:30Z"
event_date: "2026-11-04"
run_id: 2026-11-05T0255Z-intel
priority: high
immediate_action: null
tags: [phishing, identity, cloud]
regions: [switzerland]
sectors: []
entities: ["campaign:m365-device-code-phishing-romandie-2026-11", "product:microsoft-365"]
techniques: [T1566.002, T1528, T1078.004, T1098.005]
affected_products: ["Microsoft 365", "Microsoft Entra ID"]
cves: []
sources:
  - url: "https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365"
    publisher: "Canton of Vaud (news item, in French)"
    date: "2026-11-04"
    role: primary
  - url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-authentication-flows"
    publisher: "Microsoft Learn (Block authentication flows with Conditional Access policy)"
    date: "2026-04-07"
    role: corroborating
  - url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows"
    publisher: "Microsoft Learn (Authentication flows as a condition in Conditional Access policy)"
    date: "2026-03-24"
    role: corroborating
  - url: "https://www.huntress.com/blog/device-code-phishing-m365-registrations"
    publisher: "Huntress"
    date: "2026-12-03"
    role: corroborating
  - url: "https://www.bacs.admin.ch/de/26w48-de"
    publisher: "BACS (NCSC.ch), Wochenrückblick Woche 48 (in German)"
    date: "2026-12-01"
    role: corroborating
closed_sources: []
evidence:
  - quote: "A phishing campaign is currently running in French-speaking Switzerland. Several organisations have already been affected."
    original: "Une campagne de hameçonnage (phishing) est actuellement en cours en Suisse romande. Plusieurs organisations ont déjà été touchées."
    publisher: "Canton of Vaud"
    source_url: "https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365"
  - quote: "This campaign uses a technique called Device Code Phishing. It consists of getting you to enter a code on a legitimate Microsoft authentication page."
    original: "Cette campagne utilise une technique appelée Device Code Phishing. Elle consiste à vous faire saisir un code sur une page d'authentification Microsoft légitime."
    publisher: "Canton of Vaud"
    source_url: "https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365"
  - quote: "In the past week BACS observed several cases of so-called device-code phishing."
    original: "Das BACS hat in der vergangenen Woche mehrere Fälle von sogenanntem «Device-Code-Phishing» beobachtet."
    publisher: "BACS (NCSC.ch)"
    source_url: "https://www.bacs.admin.ch/de/26w48-de"
  - quote: "This code is valid for 15 minutes by default."
    original: "Dieser Code ist standardmässig 15 Minuten gültig."
    publisher: "BACS (NCSC.ch)"
    source_url: "https://www.bacs.admin.ch/de/26w48-de"
  - quote: "A password reset alone doesn't remove the access; the device has to be deleted."
    publisher: "Huntress"
    source_url: "https://www.huntress.com/blog/device-code-phishing-m365-registrations"
verification: single-source
sourcing_note: >
  The canton of Vaud's notice, a first-party cantonal authority, is the only source for the campaign, and BACS's week-48 review of 2026-12-01 independently reports several device-code phishing cases without naming Vaud or the lure infrastructure, so it corroborates the technique and not the campaign. The Conditional Access lever and the sign-in telemetry come from Microsoft's documentation, the scoping option and post-takeover steps from BACS, and the registered-device step from Huntress's own telemetry, which names no Swiss victim.
confidence: medium
references:
  - 2026-05-23/fbi-psa260521-kali365-oauth-device-code-phaas-bypasses-m365
  - 2026-10-23/m365-token-spray-replay-rogue-entra-devices-mfa-wipe
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "In every Microsoft 365 tenant your organisation runs or administers, audit device code sign-ins with the authentication protocol filter of the sign-in logs and, where no documented device needs the flow, create a Conditional Access policy with the Authentication flows condition set to Device code flow and Block access, starting in report-only mode and excluding emergency-access accounts and, where devices register through it, the Device Registration Service."
  - "For every account that approved a device code or was reported phished, list its registered Entra devices and MFA methods in the audit log and delete the ones nobody enrolled, because a password reset does not remove a registered device's access."
updates:
  - at: "2026-12-02T04:51:38Z"
    run_id: 2026-12-02T0355Z-intel
    type: update
    summary: >
      BACS's week-48 review reports several device-code phishing cases in Switzerland in the past week,
      with a code valid for 15 minutes by default, no credential prompt for an already signed-in victim
      and, in one case, the lure re-sent from the taken-over mailbox to more than a thousand contacts;
      BACS also advises limiting the flow to IP ranges or regions.
    fields: [body, evidence, headline, sources, sourcing_note, summary, title]
  - at: "2026-12-04T04:33:30Z"
    run_id: 2026-12-04T0355Z-intel
    type: update
    summary: >
      Huntress reports, from its own managed identity telemetry, a November 2026 device-code phishing
      campaign that registered rogue Entra devices at 305 organisations, with no Swiss victim named: the
      device's Primary Refresh Token survives a password reset, so the device itself must be deleted, and
      Huntress hunts for registrations with the toolkit's stale default build and no hardware identifiers.
    fields: [actions, body, evidence, sources, sourcing_note, summary, techniques, title]
migrated_from: null
---

The canton of Vaud said on 2026-11-04 that a phishing campaign is currently running in French-speaking Switzerland and that several organisations have already been affected (translated from French) ([Canton of Vaud, 2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)). The messages can appear to come from a company or a known contact and invite the reader to view an invoice, open a document or verify information through a link; the campaign uses device-code phishing, which gets the victim to type a code on a genuine Microsoft authentication page and so gives the attackers fraudulent access to the Microsoft 365 account ([Canton of Vaud, 2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)). The links printed in the notice combine a company-style name and a portal word on a workers.dev subdomain whose second label starts with a cloud-storage word and an identifier, and the canton says other addresses can be used too ([Canton of Vaud, 2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)). The notice names no actor, kit, count of organisations, sector or start date. BACS's week-48 review of 2026-12-01 reports several device-code phishing cases in the past week (translated from German): the code the victim types was generated beforehand by the attacker and is valid for 15 minutes by default, a victim who is already signed in to Microsoft sees no credential prompt, and in the case BACS describes the lure was re-sent from the taken-over mailbox to more than a thousand contacts, which it calls chain phishing ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26w48-de)).

**Exposure:** any Microsoft 365 tenant whose users can complete the device code flow, which Microsoft describes as meant for devices without local input such as shared devices or digital signage and as a high-risk method that phishing can use ([Microsoft Learn, 2026-03-24](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows)).

**Detection:** mail, web proxy and DNS telemetry for links to workers.dev subdomains of the structure above; in the Entra sign-in logs, device code events found with the authentication protocol filter ([Microsoft Learn, 2026-03-24](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows)). Microsoft says protocol tracking persists through token refreshes, so later sign-ins in the same session can fall under an authentication-flows policy, and it records an original transfer method property in the activity details of the Conditional Access sign-in logs ([Microsoft Learn, 2026-03-24](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows)). Huntress's hunt for the follow-on step is Entra audit-log device registrations that report the stale default build string of the public ROADtools toolkit and carry no hardware identifiers ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).

**Triage:** Microsoft documents device code sign-in for shared devices and signage; a device-code sign-in by a user who has no such device, soon after that user received a mailed link, falls outside that use ([Microsoft Learn, 2026-03-24](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-authentication-flows)).

**Defender takeaway:** where the tenant has no documented need for device code flow, Microsoft recommends blocking it with a Conditional Access policy, testing in report-only mode and auditing existing use first ([Microsoft Learn, 2026-04-07](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-authentication-flows)). Tell users never to enter a Microsoft login code at a third party's request and to call IT support at once after entering one, as the canton instructs ([Canton of Vaud, 2026-11-04](https://www.vd.ch/actualites/actualite/news/26768-campagne-de-phishing-ciblant-les-comptes-microsoft-365)). BACS adds that where the flow is needed it can be limited to specific IP address ranges or regions, and that after a takeover the response is to end active sessions, revoke access tokens, reset passwords and warn all potential recipients ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26w48-de)). Where the operator registered a device, Huntress says a password reset alone does not remove the access and the device must be deleted ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).

## Update — 2026-12-02T04:51:38Z

BACS's week-48 review of 2026-12-01 reports several cases of device-code phishing in the past week and a method it is observing more often (translated from German) ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26w48-de)). In the case it describes, an employee received an e-mail that looked like it came from an external business contact and asked them to download a PDF through a link; the link led to an attacker-controlled page that displayed a code to type on a genuine Microsoft sign-in page, a code the attackers had generated beforehand in a device sign-in process they started, valid for 15 minutes by default ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26w48-de)). Entering it authorizes the attacker's device and gives access to mail, calendar and files without the account password, and a victim who is already signed in to Microsoft sees no credential prompt, which BACS calls especially dangerous ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26w48-de)). The message was then re-sent from the compromised mailbox to more than a thousand contacts, which BACS calls chain phishing, so such attacks can spread through companies and partner networks within a short time ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26w48-de)). BACS's measures: disable the device code flow if it is not needed, restrict it to specific IP address ranges or regions if it is, review the logs for suspicious sign-ins, and after a takeover end active sessions, revoke access tokens, reset passwords and warn all potential recipients ([BACS, 2026-12-01](https://www.bacs.admin.ch/de/26w48-de)). BACS does not mention the Vaud campaign, Romandie or any hosting service.

## Update — 2026-12-04T04:33:30Z

Huntress reports that, through November 2026, device-code phishing led to 468 rogue device registrations across 326 identities in 305 organisations, from lures disguised as an Adobe-protected non-disclosure agreement and sign-ins through the Microsoft Authentication Broker application, mostly from residential and business broadband in the US and UK, with no named actor and no Swiss victim named ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)). After the victim approves the code, the operator redeems the resulting token against the device registration service and registers an Entra-joined device; a device registered to a compromised account receives a Primary Refresh Token that keeps working after a password reset and can satisfy Conditional Access rules that require a registered device, so the device has to be deleted ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)). No IP address served more than two victims, so Huntress says IP blocklists will not stop the activity ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).

Huntress's hunt: device-code sign-ins that show an interrupt for the Authentication Broker application and then move to non-interactive sign-ins from a programmatic user agent, and audit-log device registrations that report the toolkit's stale default Windows build and carry no hardware identifiers. If one is found it says to delete the device in Entra ID, revoke the user's sessions and reset the credentials, and as prevention to limit who can register or join devices and how many, and to require MFA to register a device ([Huntress, 2026-12-03](https://www.huntress.com/blog/device-code-phishing-m365-registrations)).

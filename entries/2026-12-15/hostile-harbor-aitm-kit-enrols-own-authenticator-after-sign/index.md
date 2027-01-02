---
schema: 1
kind: threat
title: "Hostile Harbor: an AiTM phishing kit relays Microsoft 365 sign-in and MFA, then enrols its own authenticator about 18 seconds later behind residential proxies"
headline: "Hostile Harbor AiTM kit enrols its own authenticator about 18 seconds after a relayed Microsoft 365 sign-in"
summary: >
  Huntress describes Hostile Harbor, an adversary-in-the-middle phishing kit that relays a real Microsoft 365 sign-in and its MFA prompt, so push, SMS and authenticator codes all pass, and then registers a code-only authenticator on the account about 18 seconds after the first kit sign-in.
  It buys a residential proxy near each victim, so the password sign-in looks local; a password reset alone leaves the attacker's authenticator in place. Huntress assesses with moderate-to-high confidence that the kit is a variant of RedLogin.
discovered_at: "2026-12-15T04:29:06Z"
updated_at: null
event_date: "2026-12-14"
run_id: 2026-12-15T0355Z-intel
priority: notable
immediate_action: null
tags: [phishing, identity]
regions: [global]
sectors: []
entities: ["tool:hostile-harbor", "tool:redlogin", "product:microsoft-365"]
techniques: [T1557, T1566.002, T1098.005, T1078.004, T1090.002, T1564.008]
affected_products: ["Microsoft 365", "Microsoft Entra ID"]
cves: []
sources:
  - url: "https://www.huntress.com/blog/hostile-harbor-phishing-kit"
    publisher: "Huntress"
    date: "2026-12-14"
    role: primary
closed_sources: []
evidence:
  - quote: "Within about 18 seconds of a successful sign-in, the kit opens Microsoft's My Sign-Ins app and quietly enrolls an authenticator the attacker controls."
    publisher: "Huntress"
    source_url: "https://www.huntress.com/blog/hostile-harbor-phishing-kit"
  - quote: "Push approvals, SMS codes and authenticator codes all pass straight through."
    publisher: "Huntress"
    source_url: "https://www.huntress.com/blog/hostile-harbor-phishing-kit"
verification: single-source
sourcing_note: >
  Huntress is the discovering lab and reports from its own identity-threat telemetry across its partner organizations, so its figures are not global prevalence; the RedLogin report it relies on for the attribution was not read.
confidence: medium
references: ["2026-11-05/vaud-m365-device-code-phishing-campaign-romandie"]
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

Huntress describes Hostile Harbor, an adversary-in-the-middle phishing kit for Microsoft 365 that relays a real sign-in and a real MFA prompt, so push, SMS and authenticator-code MFA all pass through ([Huntress, 2026-12-14](https://www.huntress.com/blog/hostile-harbor-phishing-kit)). From the inbox rules the kit leaves behind, Huntress infers that most victims arrive by email from an already compromised trusted business contact, with lures that start on trusted sites before redirecting to the kit ([Huntress, 2026-12-14](https://www.huntress.com/blog/hostile-harbor-phishing-kit)). One lure path points at Microsoft's own authorize endpoint with a silent sign-in request for a disposable application the operator registered; the request fails, Microsoft redirects the browser to the application's redirect address, and the link names no destination ([Huntress, 2026-12-14](https://www.huntress.com/blog/hostile-harbor-phishing-kit)).

The landing page shows an error to datacenter visitors and a verification gate to residential ones; when the victim enters the password, the kit requests a residential proxy near the visitor, so the sign-in looks local in the victim's logs, while the MFA prompt is driven from the kit host and shows as MFA from a datacenter address ([Huntress, 2026-12-14](https://www.huntress.com/blog/hostile-harbor-phishing-kit)). With the token the kit host opens My Sign-Ins, opens Account Controls V2 three to six seconds later and, about 18 seconds after the first kit sign-in, registers a code-only authenticator with no phone behind it; 206 of the 256 incidents Huntress analysed in detail followed this full path ([Huntress, 2026-12-14](https://www.huntress.com/blog/hostile-harbor-phishing-kit)). Huntress assesses with moderate-to-high confidence that Hostile Harbor is a new variant of RedLogin, a kit reported by Push Security ([Huntress, 2026-12-14](https://www.huntress.com/blog/hostile-harbor-phishing-kit)).

**Exposure:** Microsoft 365 and Entra ID tenants whose users sign in with push, SMS or authenticator-code MFA; FIDO2 security keys, passkeys and Windows Hello for Business bind the sign-in to the real Microsoft domain, so the relay cannot complete them. Impossible-travel alerts and country blocks see nothing unusual at the password step because the proxy sits in the victim's own city ([Huntress, 2026-12-14](https://www.huntress.com/blog/hostile-harbor-phishing-kit)).

**Detection:** Entra sign-in and authentication-method audit logs for a new software authenticator registered within a minute or two of a My Sign-Ins sign-in from a datacenter address, and one datacenter address completing MFA into My Sign-Ins and Account Controls V2 for several identities in a day; failed sign-ins with error AADSTS7000229 for an application the tenant has never seen, across many users, catch each new silent-sign-in application; mail and click logs for links to a Microsoft sign-in host that contain the authorize path and `prompt=none` with an encoded address in the state value; and mailbox audit for inbox rules that hide mail from a single outside domain ([Huntress, 2026-12-14](https://www.huntress.com/blog/hostile-harbor-phishing-kit)).

**Triage:** shared exits such as Cloudflare WARP and commercial VPNs carry thousands of legitimate users, so a sign-in from one is no signal; a new authenticator enrolled seconds after a password sign-in whose MFA came from a datacenter address is ([Huntress, 2026-12-14](https://www.huntress.com/blog/hostile-harbor-phishing-kit)).

**Defender takeaway:** treat a password sign-in followed by MFA from another network and a new software authenticator seconds later as an account takeover: revoke all sessions and refresh tokens, remove authentication methods nobody can account for, then reset the password and remove the inbox rules, because a reset alone leaves the attacker's authenticator and sessions in place ([Huntress, 2026-12-14](https://www.huntress.com/blog/hostile-harbor-phishing-kit)). Huntress also lists phishing-resistant authentication and a Conditional Access policy on the "Register security information" user action that requires a compliant device, a trusted location or a Temporary Access Pass ([Huntress, 2026-12-14](https://www.huntress.com/blog/hostile-harbor-phishing-kit)).

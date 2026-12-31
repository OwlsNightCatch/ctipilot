# review entries/2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "'Helix' data-extortion cluster pairs voice phishing with device-code phishing and automated SharePoint exfiltration"
    5  headline: "'Helix' extortion cluster (likely BlackFile lineage) vishes staff into device-code sign-ins, then loots SharePoint"
    6  summary: >
    7    ReliaQuest documented a previously unreported data-extortion cluster it calls Helix, assessed as a
    8    likely continuation of the BlackFile (UNC6671) and ShinyHunters ecosystems on shared registrar and
    9    hosting infrastructure. Operators phone a target, in some cases posing as the target's manager,
   10    and walk them through an Entra ID device-code sign-in that captures a session token without
   11    a password and sidesteps Conditional Access, register a new Authenticator within minutes for
   12    persistence, then run automated SharePoint enumeration and bulk exfiltration. SharePoint + Entra ID
   13    is the default stack of Swiss and EU public-sector tenants; disabling the device-code flow is
   14    the single highest-impact control.
   15  discovered_at: "2026-07-10T12:53:00Z"
   16  updated_at: null
   17  event_date: "2026-07-08"
   18  run_id: 2026-07-10T1228Z-intel
   19  priority: high
   20  immediate_action: null
   21  tags:
   22    - identity
   23    - phishing
   24    - cloud
   25    - data-breach
   26    - organized-crime
   27  regions:
   28    - global
   29  sectors:
   30    - public-sector
   31    - finance
   32    - technology
   33  entities:
   34    - actor:helix-extortion
   35    - actor:unc6671
   36    - actor:shinyhunters
   37  techniques: [T1566.004, T1528, T1098.005, T1213.002]
   38  affected_products: ["Microsoft SharePoint", "Microsoft Entra ID", "Microsoft 365"]
   39  cves: []
   40  sources:
        … 2 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 41-48
   49  closed_sources: []
   50  evidence:
        … 3 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 51-56
   57  verification: single-source
   58  sourcing_note: >
   59    ReliaQuest observed the attack chain in its own incidents, and BleepingComputer relays it. The link to the BlackFile
   60    and ShinyHunters ecosystem is ReliaQuest's assessment, stated as likely.
   61  confidence: high
   62  references:
   63    - 2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns
   64  deep_dive: false
   65  deep_dive_category: null
   66  org_triage: null
   67  classification:
   68    reliability: B
   69    credibility: 2
   70  watchlist_hit: false
   71  actions:
   72    - "Block or tightly scope the Entra ID device-code authentication flow tenant-wide — ReliaQuest names this the single highest-impact control, because it neutralises the session-token capture regardless of how convincing the vishing pretext is."
   73    - "Alert on a new MFA-authenticator registration occurring within minutes of a device-code sign-in from a residential-proxy IP the account has never used — that co-occurrence is Helix's persistence artifact and is otherwise indistinguishable from normal user activity."
   74    - "Hunt SharePoint/Graph access logs for enumeration using contentclass:STS_Site and wildcard search queries at automation speed from a non-browser (python-requests) user-agent, followed by bulk downloads — the automated-collection stage is the most reliable fingerprint."
   75  updates:
   76    - at: "2026-12-31T07:44:21Z"
   77      run_id: 2026-12-27T1406Z-audit
   78      type: correction
   79      summary: >
   80        Not every Helix case has a confirmed phone call, so start a hunt from the device-code sign-in and
   81        the new authenticator, not from a reported call by a supposed manager.
   82      fields: [body, headline, sourcing_note, summary, title, verification]
   83  migrated_from: null
   84  ---
   85  
   86  ReliaQuest's Threat Research team published (2026-07-08) a spotlight on **Helix**, a data-extortion cluster it assesses as a likely continuation of the now-fragmented **BlackFile** (UNC6671) operation and the broader **ShinyHunters** ecosystem — an assessment resting on a shared credential-harvesting-domain registrar (also used by the Scattered Spider/"The Com" community) and an exfiltration host four addresses away, on the same autonomous system, from a confirmed BlackFile address two months earlier ([ReliaQuest, 2026-07-08](https://reliaquest.com/blog/threat-spotlight-helix-new-name-in-data-extortion-ecosystem)). ReliaQuest is explicit that this is likely-ecosystem-continuation, not confirmed attribution — but "organizations already tracking those groups should treat Helix as an extension of the same data extortion campaigns."
   87  
   88  The device-code-phishing-defeats-Conditional-Access primitive itself was covered earlier today in the Huntress Railway/LSHIY analysis (see references); Helix's contribution is the full extortion kill chain wrapped around it. Initial contact is voice phishing. In a confirmed case the caller posed as the target's manager and talked them through entering a device code into Chrome, and ReliaQuest has seen the group spoof a manager's name on the caller ID. The session token is captured without any password crossing the phone line, and the device-code flow bypasses Conditional Access ([ReliaQuest, 2026-07-08](https://reliaquest.com/blog/threat-spotlight-helix-new-name-in-data-extortion-ecosystem); [BleepingComputer, 2026-07-09](https://www.bleepingcomputer.com/news/security/new-helix-vishing-group-emerges-in-sharepoint-data-theft-attacks/)). Persistence is deliberately minimal and hard to spot: the operator registers a new MFA Authenticator on the account, typically within minutes of sign-in, from the same residential proxy used for access — "the only persistence artifact is a legitimate MFA registration." Sign-in infrastructure is geo-matched to the target's real city to avoid impossible-travel alerts, rotating through 15+ residential IPs against a single mailbox. Collection is automated and identical across incidents — the operator issues `contentclass:STS_Site` and wildcard SharePoint searches to inventory reachable content, then bulk-downloads, using a `python-requests` user-agent from an IP reserved for exfiltration and never used for access. Dwell before mass exfil ranged from under an hour to over a week, which ReliaQuest takes as a sign of deliberate tuning to each environment's value and detectability. In at least one case the operator actively tested containment after the account was disabled, re-attempting MFA registration and a password reset.
   89  
   90  **Defender takeaway:** the identity-based entry techniques (vishing, device-code phishing, MFA-registration persistence) are now shared tradecraft across the fragmenting data-extortion ecosystem, so detections built for Helix apply to BlackFile/ShinyHunters successors too. **Triage:** legitimate device-code authentication is rare in modern tenants (mostly CLI/headless flows), and a new MFA registration or a manager phone call can each be benign alone — the signal is the *sequence* within a short window: a device-code sign-in from a never-seen residential IP, then a new Authenticator registered minutes later, then automated `python-requests` SharePoint enumeration and bulk download disproportionate to the user's baseline.
   91  
   92  ## Correction — 2026-12-31T07:44:21Z
   93  
   94  Not every Helix case has a confirmed phone call. Where voice phishing was not confirmed, ReliaQuest keeps social engineering as its working hypothesis ([ReliaQuest, 2026-07-08](https://reliaquest.com/blog/threat-spotlight-helix-new-name-in-data-extortion-ecosystem)), so start a hunt from the device-code sign-in and the new authenticator, not from a reported call.

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: threat
title: "'Helix' data-extortion cluster pairs [-manager-impersonation vishing-]{+voice phishing+} with device-code phishing and automated SharePoint exfiltration"
headline: [-"ReliaQuest: new 'Helix'-]{+"'Helix'+} extortion cluster [-(BlackFile/ShinyHunters-]{+(likely BlackFile+} lineage) vishes staff into device-code sign-ins, then [-bulk-loots-]{+loots+} SharePoint"
@@ -9,2 +9,2 @@ summary: >
  hosting infrastructure. Operators phone a [-target impersonating their named manager (spoofed-]
[-  caller-ID),-]{+target, in some cases posing as the target's manager,+}
{+  and+} walk them through an Entra ID device-code sign-in that captures …
@@ -13,2 +13,2 @@ summary: >
  is the default[-identity/collaboration-] stack [-across-]{+of+} Swiss and EU public-sector [-tenants, so the-]
[-  playbook is directly reachable;-]{+tenants;+} disabling the device-code flow is
  the single highest-impact control.
@@ -15,0 +16 @@ discovered_at: "2026-07-10T12:53:00Z"
{+updated_at: null+}
@@ -56 +57 @@ evidence:
verification: [-multi-source-]{+single-source+}
@@ -58,4 +59,2 @@ sourcing_note: >
[-The kill-chain TTPs are directly observed by-]  ReliaQuest [-across multiple incidents and corroborated-]
[-  by BleepingComputer;-]{+observed+} the [-attribution-]{+attack chain in its own incidents, and BleepingComputer relays it. The link+} to the [-BlackFile/ShinyHunters-]{+BlackFile+}
{+  and ShinyHunters+} ecosystem is ReliaQuest's [-assessment-]
[-  (shared registrar and hosting-adjacent infrastructure),-]{+assessment,+} stated as [-"likely", not confirmed attribution.-]
[-  Classification B2.-]{+likely.+}
@@ -63 +61,0 @@ confidence: high
[-update_of: null-]
@@ -76,0 +75,8 @@ actions:
{+updates:+}
{+  - at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Not every Helix case has a confirmed phone call, so start a hunt from the device-code sign-in and+}
{+      the new authenticator, not from a reported call by a supposed manager.+}
{+    fields: [body, headline, sourcing_note, summary, title, verification]+}
@@ -82 +88 @@ ReliaQuest's Threat Research team published (2026-07-08) a spotlight on **Helix*
… extortion kill chain wrapped around it. Initial contact is voice [-phishing in which-]{+phishing. In a confirmed case+} the [-operator impersonates-]{+caller posed as+} the target's[-actual-] manager[-by name on a spoofed caller-ID-] and [-talks-]{+talked+} them through entering a device code into [-Chrome —-]{+Chrome, and ReliaQuest has seen+} the {+group spoof a manager's name on the caller ID. The+} session token is captured without any password crossing the phone … exfil ranged from under an hour to over a week, {+which ReliaQuest takes as+} a {+sign of+} deliberate tuning to each environment's value and detectability. In at …
@@ -84 +90,5 @@ The device-code-phishing-defeats-Conditional-Access primitive itself was covered
… — the signal is the *sequence* within a short window:[-an unfamiliar manager-impersonation call, then-] a device-code sign-in from a never-seen residential IP, then a …

{+## Correction — 2026-12-31T07:44:21Z+}

{+Not every Helix case has a confirmed phone call. Where voice phishing … (42 words, whole in the current state above) … the device-code sign-in and the new authenticator, not from a reported call.+}

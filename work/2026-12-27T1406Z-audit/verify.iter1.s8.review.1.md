# review entries/2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 0/1, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "CERT Polska: UNC1151/Ghostwriter shifts to Gmail with real-time 2FA-relay phishing against officials and public administration"
    5  headline: "CERT-PL: Ghostwriter/UNC1151 now phishes Gmail with a live 2FA-relay panel that defeats TOTP and SMS"
    6  summary: >
    7    CERT Polska reports that the UNC1151/Ghostwriter group has, since
    8    March 2026, run a high-intensity Gmail phishing campaign against political and
    9    public-life figures, senior officials, researchers, journalists, and public-administration
   10    and law-enforcement staff. The fake login panel relays the second factor in real time —
   11    harvesting the password then requesting the TOTP/SMS code for an immediate automated
   12    login — defeating both app-based and SMS 2FA. Push FIDO2/WebAuthn for exposed EU/CH
   13    public-sector Gmail identities; TOTP and SMS are not sufficient against this design.
   14  discovered_at: "2026-07-09T04:32:59Z"
   15  updated_at: null
   16  event_date: "2026-06-12"
   17  run_id: 2026-07-09T0409Z-intel
   18  priority: high
   19  immediate_action: null
   20  tags: [phishing, nation-state, identity, russia-nexus]
   21  regions: [europe]
   22  sectors: [public-sector, defense]
   23  entities: ["campaign:frostyneighbor-2026-05-campaign"]
   24  techniques: [T1566.002, T1111]
   25  cves: []
   26  sources:
   27    - url: "https://cert.pl/en/posts/2026/06/UNC1151-gmail-campaign/"
   28      publisher: "CERT Polska (NASK)"
   29      date: "2026-06-12"
   30      role: primary
   31  closed_sources: []
   32  evidence:
        … 2 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 33-36
   37  verification: single-source-national-cert
   38  sourcing_note: "CERT Polska is the only source and reports what it observed itself in its own jurisdiction."
   39  confidence: high
   40  references: []
   41  deep_dive: false
   42  deep_dive_category: null
   43  org_triage: null
   44  classification:
   45    reliability: A
   46    credibility: 2
   47  watchlist_hit: false
   48  actions:
   49    - "Enforce FIDO2/WebAuthn hardware-bound second factors for any staff whose Google/Gmail identity intersects public-administration, law-enforcement status: the relay defeats TOTP and SMS codes."
   50    - "Search Google sign-in logs for a login from an unfamiliar network shortly after the user opened a page that imitates the Gmail login. Do not hunt by sender domain: the mails come from Gmail accounts or compromised mailboxes, and the phishing domains only host the panels."
   51  updates:
   52    - at: "2026-12-27T15:19:30Z"
   53      run_id: 2026-12-27T1406Z-audit
   54      type: correction
   55      summary: >
   56        CERT Polska published its report on 12 June 2026, not on 8 July.
   57      fields: [actions, body, event_date, regions, sources, sourcing_note, summary, techniques]
   58  migrated_from: null
   59  ---
   60  
   61  CERT Polska (NASK) reports that **UNC1151/Ghostwriter**, which for years phished Polish-provider webmail (Onet, WP, Interia), has since March 2026 run high-intensity campaigns, mainly on weekdays, against **Gmail accounts**, in recent weeks with new phishing domains almost daily ([CERT Polska, 2026-06-12](https://cert.pl/en/posts/2026/06/UNC1151-gmail-campaign/)). The lure imitates a Gmail security/administrator notice ("suspicious activity", "account may be blocked") written in Polish, generally without obvious language errors, and sent from purpose-created Gmail accounts or compromised mailboxes with a spoofed display name, frequently via BCC to obscure the target list. Targeting is broad — political and public-life figures, senior officials, researchers, journalists, public-administration and law-enforcement staff, and their family and social contacts — with some campaigns narrowed to specific professional groups such as translators and court experts.
   62  
   63  The core technical escalation over prior campaigns is a **real-time second-factor relay**: after harvesting the password, the fake login panel displays a second form requesting the TOTP/SMS code, which the operators feed into an automated login against the real account, defeating both app-based (Google Authenticator) and SMS-based factors ([CERT Polska, 2026-06-12](https://cert.pl/en/posts/2026/06/UNC1151-gmail-campaign/)). Infrastructure mixes dedicated phishing domains on `.icu`/`.digital`/`.top` TLDs with abuse of `*.netlify.app` subdomains, plus fake panels planted on compromised Polish websites whose main pages are left untouched to avoid tipping off the site owner.
   64  
   65  **Defender takeaway:** the campaign is written in Polish for Polish targets, but the panel works against any workforce that signs in with Google identities. The operational consequence is concrete: TOTP and SMS OTP no longer bound the risk for high-value targets — only phishing-resistant, hardware-bound FIDO2/WebAuthn does. The strongest detection signal is not credential entry but the near-simultaneous automated login from an unfamiliar ASN immediately after a user touches a flagged phishing URL.
   66  
   67  ## Correction — 2026-12-27T15:19:30Z
   68  
   69  CERT Polska published its report on 12 June 2026, not on 8 July. The phishing mails come from Gmail accounts made for the purpose or from compromised mailboxes, and the phishing domains only host the fake login page, so a hunt for those domains among mail senders finds nothing ([CERT Polska, 2026-06-12](https://cert.pl/en/posts/2026/06/UNC1151-gmail-campaign/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
  CERT Polska reports that the[-Belarus-linked-] UNC1151/Ghostwriter group has, since
@@ -15 +15,2 @@ discovered_at: "2026-07-09T04:32:59Z"
{+updated_at: null+}
event_date: [-"2026-07-08"-]{+"2026-06-12"+}
@@ -20 +21 @@ tags: [phishing, nation-state, identity, russia-nexus]
regions: [-[europe, switzerland, dach]-]{+[europe]+}
@@ -22,0 +24 @@ entities: ["campaign:frostyneighbor-2026-05-campaign"]
{+techniques: [T1566.002, T1111]+}
@@ -27 +29 @@ sources:
    date: [-"2026-07-08"-]{+"2026-06-12"+}
@@ -36 +38 @@ verification: single-source-national-cert
sourcing_note: [-"Single-source under the national-CERT carve-out: CERT-]{+"CERT+} Polska[-(NASK, Admiralty A)-] is the [-discovering-]{+only source+} and [-disclosing authority for its own jurisdiction; no independent corroboration required for-]{+reports what it observed itself in+} its own [-findings."-]{+jurisdiction."+}
@@ -38 +39,0 @@ confidence: high
[-update_of: null-]
@@ -48,2 +49,9 @@ actions:
… factors for any staff whose Google/Gmail identity intersects public-administration, law-enforcement [-or watchlisted-profession status — real-time-]{+status: the+} relay defeats TOTP and SMS [-OTP."-]{+codes."+}
  - [-"Hunt mail-gateway-]{+"Search Google sign-in+} logs for[-Gmail-lookalike sender display names on newly-registered .icu/.digital/.top domains and *.netlify.app subdomains; alert on-] a login[-to a user's account-] from an unfamiliar [-ASN occurring seconds-]{+network shortly+} after [-that-]{+the+} user [-visits-]{+opened+} a [-flagged-]{+page that imitates the Gmail login. Do not hunt by sender domain: the mails come from Gmail accounts or compromised mailboxes, and the+} phishing [-URL."-]{+domains only host the panels."+}
{+updates:+}
{+  - at: "2026-12-27T15:19:30Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      CERT Polska published its report on 12 June 2026, not on 8 July.+}
{+    fields: [actions, body, event_date, regions, sources, sourcing_note, summary, techniques]+}
@@ -53 +61 @@ migrated_from: null
CERT Polska (NASK) reports that [-**UNC1151/Ghostwriter** — the Belarus-linked cluster that-]{+**UNC1151/Ghostwriter**, which+} for years phished Polish-provider webmail (Onet, WP, [-Interia) —-]{+Interia),+} has since March 2026 [-shifted at high, near-daily intensity to-]{+run high-intensity campaigns, mainly on weekdays, against+} **Gmail accounts**, {+in recent weeks+} with new phishing domains[-appearing-] almost daily ([CERT Polska, [-2026-07-08](https://cert.pl/en/posts/2026/06/UNC1151-gmail-campaign/)).-]{+2026-06-12](https://cert.pl/en/posts/2026/06/UNC1151-gmail-campaign/)).+} The lure imitates a Gmail security/administrator notice ("suspicious activity", "account may be blocked") written in [-error-free Polish-]{+Polish, generally without obvious language errors,+} and sent from purpose-created Gmail accounts or compromised mailboxes with …
@@ -55 +63 @@ CERT Polska (NASK) reports that **UNC1151/Ghostwriter** — the Belarus-linked c
… defeating both app-based (Google Authenticator) and SMS-based factors ([CERT Polska, [-2026-07-08](https://cert.pl/en/posts/2026/06/UNC1151-gmail-campaign/)).-]{+2026-06-12](https://cert.pl/en/posts/2026/06/UNC1151-gmail-campaign/)).+} Infrastructure mixes dedicated phishing domains on `.icu`/`.digital`/`.top` TLDs with abuse … are left untouched to avoid tipping off the site owner.[-The initial lure maps to `T1566.002 Phishing: Spearphishing Link`; the live-relay capture is best described qualitatively (CERT Polska does not name specific AitM tooling).-]
@@ -57 +65,5 @@ The core technical escalation over prior campaigns is a **real-time second-facto
**Defender takeaway:** [-this-]{+the campaign+} is {+written in Polish for Polish targets, but+} the [-same actor cluster tracked as `campaign:frostyneighbor-2026-05-campaign` (Poland/Lithuania/Ukraine), now with a Gmail-specific, 2FA-defeating tradecraft shift directly relevant to-]{+panel works against+} any[-EU/CH government, law-enforcement or public-administration-] workforce that [-uses-]{+signs in with+} Google identities. The operational consequence is concrete: TOTP and SMS …

{+## Correction — 2026-12-27T15:19:30Z+}

{+CERT Polska published its report on 12 June 2026, not on 8 … (52 words, whole in the current state above) … hunt for those domains among mail senders finds nothing ([CERT Polska, 2026-06-12](https://cert.pl/en/posts/2026/06/UNC1151-gmail-campaign/)).+}

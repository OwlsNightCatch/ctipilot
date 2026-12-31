**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T06:03:20Z · ended_at=2026-12-31T06:09:56Z · duration_seconds=396

## Verification report: 2026-12-31T0355Z-intel (iter3.s8, role post-fix)

### Deltas

- 23 papercut Detection order: confirmed fixed (Requests bullet sits below Application logs, which carries the PaperCut citation).
- 25 papercut record summary: confirmed fixed ('version 24 sites that cannot move to 26 use 25.0.15').
- 27 papercut verification: confirmed applied (multi-source, sourcing_note rewritten, both fields declared in the record).
- 30 deadtag record summary and section: confirmed fixed.
- 34 mobiliar: confirmed fixed ('digital customer services' matches Netzwoche).
- 37 ansible: advice now dated before the restart, but the edit dropped 'if any' from StepSecurity's wording (F3).
- 39 us-agencies Google Trust Services: confirmed (takeaway and action, supported by BSI).
- 40 us-agencies plans wording: fixed in summary, headline and Exposure; the title still states the distrust as fact (F3).
- 41 us-agencies 'No attack is reported': confirmed deleted.
- 47 ubiquiti: confirmed fixed (all three cves[] records carry the affected string).
- 61 hyflock second intrusion: confirmed fixed (probable, with the Ransom-ISAC limit).
- 64 hyflock sentence: confirmed fixed.

### F3 Citation does not support the claim

#1 · 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first · claim b600c48001 · "title: "US agencies list algorithms for accelerated migration; Windows, Chrome and Edge drop P-256 CA trust in 2027""
  The title states the distrust as fact. The pages announce plans: Chrome 'intends to stop trusting' (https://blog.google/security/keeping-https-connections-safe-in-chrome/), Microsoft gives a 'planned removal implementation timeline' and Windows removes trust in P-256 root certificates (https://raw.githubusercontent.com/TrustedRootProgram/Program-Requirements/main/Announcements.md), Edge 'plans to stop trusting' (https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/). The iteration 2 fix (item 40) reworded the summary, headline and Exposure line but left the title. Fix: '...; Windows, Chrome and Edge plan to end P-256 trust in 2027'.
  class: modality

#2 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · ""Before the restart, StepSecurity advised not to re-download until Red Hat says which versions were affected" (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)"
  The page says 'Do not re-download from Galaxy when it returns until Red Hat publishes which versions, if any, were affected.' The iteration 2 fix (item 37) dropped 'if any', so the sentence now presumes versions were affected, beside the Community's finding of no tampering. Fix: '... until Red Hat says which versions, if any, were affected'.
  class: modality

### F8 Needs more research

#3 · 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits · "section 2026-12-31T04:47:44Z: "One loader covers iOS 18.0 to 18.7." (https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos)"
  Who is exposed is cut short. The page says the loader 'covers iOS 18.0 to 18.7 and also names files for iOS 26' and 'The flaws that the iOS 18 stealer relies on were fixed by iOS 26.3 and iOS 18.7.7'. The unchanged Exposure line still reads '18.4 to 18.7', so a team with iOS 26.0 to 26.2 phones reads them as not exposed. Replace the sentence with: 'One loader covers iOS 18.0 to 18.7 and also names files for iOS 26; the flaws the stealer relies on were fixed by iOS 26.3 and 18.7.7.'
  class: scope

### F11 Editorial / less-is-more flags

#4 · 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first · "**Defender takeaway:** replace certificates from Google Trust Services P-256 intermediates now ... replace other affected certificates before 23 February 2027"
  The takeaway repeats actions[0] (Google Trust Services intermediates now, move the rest before 23 February 2027). A takeaway beside actions[] is optional: keep only what the action does not carry (DSA and IKE groups 22 to 24 immediately, start moving off P-256 and Ed25519) with the Google revocation reason.

#5 · 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers · ""When it blocked its customer portal and app, Mobiliar said its digital customer services would stay restricted until the security gap is closed" (https://www.netzwoche.ch/news/2026-12-11/mobiliar-sperrt-kundenportal-und-app-nach-cyberangriff)"
  An 11 December forward-looking statement stands where the primary of 30 December gives the current state: 'Der Zugang zu den digitalen Kundendiensten bleibt aus Sicherheitsgründen weiterhin eingeschränkt' (https://www.cash.ch/news/top-news/mobiliar-knapp-700000-kunden-von-cyberattacke-betroffen-995538). Replace with 'Its digital customer services were still restricted on 30 December', cited to cash.ch, or cut.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 2)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 39 in scope, 39 with a verdict row (F3 1, ok 38)

### Findings summary (machine-readable)

```yaml
- {"code": "F3", "category": "claim-not-supported", "class": "modality", "entry": "2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first", "claim_id": "b600c48001", "url_or_quote": "title: \"US agencies list algorithms for accelerated migration; Windows, Chrome and Edge drop P-256 CA trust in 2027\"", "summary": "The title states the distrust as fact. The pages announce plans: Chrome 'intends to stop trusting' (https://blog.google/security/keeping-https-connections-safe-in-chrome/), Microsoft gives a 'planned removal implementation timeline' and Windows removes trust in P-256 root certificates (https://raw.githubusercontent.com/TrustedRootProgram/Program-Requirements/main/Announcements.md), Edge 'plans to stop trusting' (https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/). The iteration 2 fix (item 40) reworded the summary, headline and Exposure line but left the title. Fix: '...; Windows, Chrome and Edge plan to end P-256 trust in 2027'."}
- {"code": "F3", "category": "claim-not-supported", "class": "modality", "entry": "2026-12-29/ansible-galaxy-compromised-through-a-zero-day", "url_or_quote": "\"Before the restart, StepSecurity advised not to re-download until Red Hat says which versions were affected\" (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)", "summary": "The page says 'Do not re-download from Galaxy when it returns until Red Hat publishes which versions, if any, were affected.' The iteration 2 fix (item 37) dropped 'if any', so the sentence now presumes versions were affected, beside the Community's finding of no tampering. Fix: '... until Red Hat says which versions, if any, were affected'."}
- {"code": "F8", "category": "needs-more-research", "class": "scope", "entry": "2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits", "url_or_quote": "section 2026-12-31T04:47:44Z: \"One loader covers iOS 18.0 to 18.7.\" (https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos)", "summary": "Who is exposed is cut short. The page says the loader 'covers iOS 18.0 to 18.7 and also names files for iOS 26' and 'The flaws that the iOS 18 stealer relies on were fixed by iOS 26.3 and iOS 18.7.7'. The unchanged Exposure line still reads '18.4 to 18.7', so a team with iOS 26.0 to 26.2 phones reads them as not exposed. Replace the sentence with: 'One loader covers iOS 18.0 to 18.7 and also names files for iOS 26; the flaws the stealer relies on were fixed by iOS 26.3 and 18.7.7.'"}
- {"code": "F11", "category": "editorial-advisory", "entry": "2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first", "url_or_quote": "**Defender takeaway:** replace certificates from Google Trust Services P-256 intermediates now ... replace other affected certificates before 23 February 2027", "summary": "The takeaway repeats actions[0] (Google Trust Services intermediates now, move the rest before 23 February 2027). A takeaway beside actions[] is optional: keep only what the action does not carry (DSA and IKE groups 22 to 24 immediately, start moving off P-256 and Ed25519) with the Google revocation reason."}
- {"code": "F11", "category": "editorial-advisory", "entry": "2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers", "url_or_quote": "\"When it blocked its customer portal and app, Mobiliar said its digital customer services would stay restricted until the security gap is closed\" (https://www.netzwoche.ch/news/2026-12-11/mobiliar-sperrt-kundenportal-und-app-nach-cyberangriff)", "summary": "An 11 December forward-looking statement stands where the primary of 30 December gives the current state: 'Der Zugang zu den digitalen Kundendiensten bleibt aus Sicherheitsgründen weiterhin eingeschränkt' (https://www.cash.ch/news/top-news/mobiliar-knapp-700000-kunden-von-cyberattacke-betroffen-995538). Replace with 'Its digital customer services were still restricted on 30 December', cited to cash.ch, or cut."}
```

## Retro

Brief s8 (written 06:01) and scope s8 (06:03) come from different shard splits: the brief lists redcap, ubiquiti, hyflock, papercut and ansible, the scope holds hyflock, us-agencies, mobiliar, deadtag and systancia.
I answered the scope's claims and checked the brief's deltas; redcap and the other claims of the brief-only entries sit in the s2 to s4 scopes and were not re-read here.
Write the briefs after the scope split so each shard's entry list and deltas follow the entries it verifies.

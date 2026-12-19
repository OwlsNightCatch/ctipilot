**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-19T05:32:47Z · ended_at=2026-12-19T05:37:26Z · duration_seconds=279

## Verification report: 2026-12-19T0355Z-intel (iter3.s4, role post-fix)

### Deltas

- 10 (lausanne announcement-and-contact clause): confirmed fixed. The clause now cites blue News and Watson, both of which carry the Friday communiqué (identity, subscription, postal, e-mail and phone data stolen; no bank details or passwords; no fraudulent use seen), and Watson alone states 'Le nombre de clients touchés n'est pas précisé' and that tl cannot yet contact the people concerned. Radio LFM is kept only on the protective-measures clause, which it carries verbatim. The 'three days after the first disruption' derivation rests on Watson's 'mardi soir' and 'ce vendredi'.
- 12 (keycloak sourcing_note): confirmed fixed. Red Hat's raw page data carries field_cve_public_date 2026-12-15T14:30:00.000Z and lists Red Hat build of Keycloak 26.4.19 (RHSA-2026:115617), 26.6.10 (RHSA-2026:115628) and Red Hat Single Sign-On 7.6.15 (RHSA-2026:115640), so the note's claim that the page data lists the fixed builds holds; the PoC dates and the no-exploitation statement are Censys's.

### F4 Unsupported / hallucinated facts

#1 · 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering · claim 7f7d1cdb7f · "cves[CVE-2026-114461] auth: pre-auth"
  (low confidence) Neither cited page states an authentication requirement for CVE-2026-114461: the Keycloak 26.8.3 notes only title it 'Authentication Bypass to 0-click Account Takeover in Keycloak WebAuthn Passwordless Authenticator', and Censys calls it 'a WebAuthn passwordless authentication bypass'. The CVE Program record's CNA vector (a lookup, not a citation) is CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N, PR:L, which by this entry's own convention for CVE-2026-127227 (PR:L, valid brokered account, post-auth) reads post-auth. Re-read the CNA record and set auth to post-auth, or null if no cited page carries it.
  class: scope

### F11 Editorial / less-is-more flags

#2 · 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack · "summary: 'transport runs normally, but traveller information platforms are not fully working.' and Exposure: 'whom tl cannot yet contact individually.'"
  Both are statuses that change, written in the present tense with no 'as of' date, while the pages that carry them (blue News and Watson, 2026-12-18) state them for that day only ('ne sont pour l'heure pas en mesure de contacter directement', 'ne sont toutefois toujours pas totalement fonctionnels'). Anchor them, for example 'as of 2026-12-18, transport runs normally but traveller information platforms are not fully working'. Advisory, not blocking.
  class: date

### Verdict

CLEAN

Coverage: no missed angle found (shard s4 owns no whole-run check). Dedup lookup shows Keycloak CVE-2026-127227 was dropped twice earlier for lacking a PoC or exploitation, so the reopen condition (public PoC) is met.
Claims: 37 in scope, 37 with a verdict row (F4 1, ok 36)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering
  claim_id: "7f7d1cdb7f"
  url_or_quote: "cves[CVE-2026-114461] auth: pre-auth"
  summary: "(low confidence) Neither cited page states an authentication requirement for CVE-2026-114461: the Keycloak 26.8.3 notes only title it 'Authentication Bypass to 0-click Account Takeover in Keycloak WebAuthn Passwordless Authenticator', and Censys calls it 'a WebAuthn passwordless authentication bypass'. The CVE Program record's CNA vector (a lookup, not a citation) is CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N, PR:L, which by this entry's own convention for CVE-2026-127227 (PR:L, valid brokered account, post-auth) reads post-auth. Re-read the CNA record and set auth to post-auth, or null if no cited page carries it."
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack
  url_or_quote: "summary: 'transport runs normally, but traveller information platforms are not fully working.' and Exposure: 'whom tl cannot yet contact individually.'"
  summary: "Both are statuses that change, written in the present tense with no 'as of' date, while the pages that carry them (blue News and Watson, 2026-12-18) state them for that day only ('ne sont pour l'heure pas en mesure de contacter directement', 'ne sont toutefois toujours pas totalement fonctionnels'). Anchor them, for example 'as of 2026-12-18, transport runs normally but traveller information platforms are not fully working'. Advisory, not blocking."
```

## Retro

The mentions: lines on French-language pages search English terms (Friday, customers, affected, individually), which return x0 and settle nothing; searching the French equivalents would make them useful.
The Red Hat CVE extract drops the per-product package-state data (fixed builds, public date) that only the raw html.txt carries; flagging 'fixed builds are in the raw page data' on cves[] rows of access.redhat.com pages would save a grep.

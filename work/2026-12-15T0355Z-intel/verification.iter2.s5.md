**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-15T05:02:01Z · ended_at=2026-12-15T05:05:14Z · duration_seconds=193

## Verification report: 2026-12-15T0355Z-intel (iter2.s5, role post-fix)

### Deltas

- 28 (Czech Detection tooling sentence): confirmed fixed, BleepingComputer says officials did not confirm the attack type or attackers and the sources give no tooling; but the same Detection paragraph now has an uncited CVE/fix clause (new F5 c679b96a1c).
- 29 (Czech record summary attribution): confirmed fixed, summary now says ČTK reported the internal network destroyed and the minister said rebuilding may take weeks; Deník.cz (ČTK) carries both.
- 30 (Czech China or Russia): confirmed fixed, body says 'for example, China or Russia' as Deník.cz ('například Číny či Ruska').
- 31 (address of the account): confirmed fixed, forum24 'Adresa účtu ... naposled byla aktivní v srpnu 2025' (feminine byla agrees with adresa); body, Detection and takeaway now say the address of the account.
- 32 (Hostile Harbor Triage): confirmed fixed, unsourced benign-baseline clause gone; Huntress carries 'Cloudflare WARP and several commercial VPN exits ... thousands of legitimate users'.
- 33 (Huntress also lists): confirmed fixed, page lists phishing-resistant MFA and the Register-security-information Conditional Access policy (compliant device or trusted location, or Temporary Access Pass).
- 34 (declined, flaw-or-credential sentence): decline is reasonable, the sentence concerns the union application and no ČTK source states a flaw or credential route; Deník N's flaw claim is reported separately as unconfirmed.

### F5 Claims missing inline citation

#1 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim c679b96a1c · "Deník N's unconfirmed link to NemesIIS (CVE-2026-142748) remains a reason to check hosts that were unpatched and reachable since Microsoft's fix."
  The Detection sentence carries no citation, and the paragraph's only cite (forum24) states neither the CVE id nor a fix. The body never names CVE-2026-142748 or the fix; the earlier cited clause to Novinky was removed in this fire's rewrite. Novinky (https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479) says 'NemesIIS (CVE-2026-142748) ... Microsoft chybu oznámil v úterý 8. prosince a ve stejný den vydal opravu'. Restore that inline cite.
  class: fix

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 0)

Coverage: no missed angle found
Claims: 34 in scope, 34 with a verdict row (F5 1, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F5
  category: missing-citation
  class: fix
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: "c679b96a1c"
  url_or_quote: "Deník N's unconfirmed link to NemesIIS (CVE-2026-142748) remains a reason to check hosts that were unpatched and reachable since Microsoft's fix."
  summary: "The Detection sentence carries no citation, and the paragraph's only cite (forum24) states neither the CVE id nor a fix. The body never names CVE-2026-142748 or the fix; the earlier cited clause to Novinky was removed in this fire's rewrite. Novinky (https://www.novinky.cz/clanek/internet-a-pc-bezpecnost-reagoval-stat-pozde-microsoft-opravil-kritickou-chybu-dva-dny-pred-utokem-na-cesko-40613479) says 'NemesIIS (CVE-2026-142748) ... Microsoft chybu oznámil v úterý 8. prosince a ve stejný den vydal opravu'. Restore that inline cite."
```

## Retro

The scope's passages for derived Detection claims pointed at BleepingComputer where the real support sits on Novinky; a claim-to-page hint from the ledger for derived rows would save a grep.
Lupa was not in the cache for the summary's restoration clause, one fresh extract resolved it.

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T17:44:46Z · ended_at=2026-12-20T17:55:30Z · duration_seconds=644

## Verification report: 2026-12-20T1406Z-audit (iter3.s3, role post-fix)

### Deltas

- 22 (F5 actions[1]): confirmed fixed. actions[1] now takes the 2026-12-16 start from ENISA's EUVD record ('Exploited since Dec 16, 2026') and the parenthetical 'the day CISA listed the flaw' is right (KEV added 2026-12-16; CISA alert of that day lists CVE-2026-41225).
- 27 (F5 2026-12-17 section): confirmed fixed. The review view shows the 2026-12-17 section unchanged since the base and its record summary and body agree on 2026-11-23; the 2026-12-20 correction supersedes it. One low-confidence note on the correction's clause (finding on claim 1357400cd5).
- 31 (JFrog 'patched 12 August'): confirmed fixed. Body reads 'advisory published 12 August'; the JFrog table gives 12 Aug 2026 | 12 Aug 2026 for CVE-2026-66384.
- 46 (macOS 'stated earlier'): confirmed fixed. The residential/university wording is gone from the correction and the 2026-08-11 section; the exposure sentence now carries only Calif's offices, labs and rack-mounted Mac minis explanation.
- 52 (nginx Synology label): confirmed fixed. Citations and the sources[] record are labelled 2026-11-19 (page prints Publish Time 2026-11-19).
- 53 (nginx second label): label confirmed fixed, but the same remediation rewrote the 2026-12-13 section's DSM Enterprise sentence in place, so the 2026-12-20 correction and its record summary now describe a statement that section no longer makes (new F4, claims d7f5da9dad and b7c08b5514).
- 62 (Citrix 'identical'): confirmed fixed. Summary reads 'mechanically similar' and 'which Huntress assesses is likely run by an initial-access broker'; Huntress writes 'so mechanically similar that by the latest case we could predict the next artifact' and 'Not every victim experienced all seven beats'.
- 64 (DrayTek rce tag): confirmed fixed. tags are [vulnerabilities, pre-auth, poc-public, patch-available]; title, headline, summary and techniques no longer assert code execution except as the removed repository's account.

### F3 Citation does not support the claim

#6 · 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass · claim 61bfaada62 · "Calif gives the exposed population as around 40,000 Macs and explains the number by offices, labs and rack-mounted Mac minis"
  (low confidence) Calif writes 'The researcher who started all this found around 40,000 Macs with Screen Sharing reachable from the Internet' and links his x.com post: the figure is that researcher's scan, which Calif relays (the 2026-08-11 section says so). Calif only explains why the number is high. Say 'Calif cites a researcher's scan of around 40,000 Macs'.
  class: attribution

#7 · 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass · claim b5ec0b036c · "Calif gives the exposed population as around 40,000 Macs"
  (low confidence) Record summary carries the same attribution as the section clause; align with whatever wording the section takes.
  class: attribution

#8 · 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a · claim 1357400cd5 · "exploited since 2026-12-16, the day CISA added it to its catalogue, not since 2026-11-23 as it did when the previous update was written ([ENISA EUVD-2026-29986]"
  (low confidence) The cited EUVD page carries 'Exploited since Dec 16, 2026, 12:00:00 AM' and nothing about CISA or an earlier 2026-11-23 reading. The CISA listing date is true (KEV added 2026-12-16, CISA alert of that day) but sits on the CISA alert cited elsewhere in the entry, so the clause that ends on the EUVD link does not carry it. Add the CISA alert citation after 'the day CISA added it'.
  class: date

### F4 Unsupported / hallucinated facts

#1 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim d7f5da9dad · "Synology's SA-26:20 has listed DSM Enterprise 1.0 as fixed in 1.0.1-101205-1 or 1.0.1-101795-1 or above since its revision of 2026-12-11, two days before the previous update described that fix as still ongoing"
  No update section of the entry now says the fix is 'still ongoing'. This fire rewrote the 2026-12-13 Update section in place (diff @@ -472 +476): the base text read 'while DSM Enterprise 1.0 is still listed as ongoing ([Synology, 2026-12-09]', the current text reads 'and on 2026-12-11 to list DSM Enterprise 1.0 as fixed in 1.0.1-101205-1 or 1.0.1-101795-1 or above ([Synology, 2026-11-19]'. The 2026-12-18 update does not mention Synology. The correction therefore describes a statement the entry no longer carries, and the 2026-12-13 record summary (DSM 6.2 only) does not state the DSM Enterprise fact its section now holds. Synology revision 7 (2026-12-11, 'Update fix status for DSM Enterprise 1.0') is right. Fix as on the F5 entry: restore the 2026-12-13 sentence to its original wording with the citation labelled 2026-11-19, so the correction supersedes it, or else drop the 'described that fix as still ongoing' clause here and in the record summary.
  class: revision

#2 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim b7c08b5514 · "which the 2026-12-13 update described as still pending, so the product needs the update rather than HTTP/2 turned off"
  Record summary of the 2026-12-20 correction repeats the same claim about the 2026-12-13 update. The 2026-12-13 section as it now stands lists DSM Enterprise 1.0 as fixed (Synology SA-26:20 revision 7, 2026-12-11), so the published entry contradicts its own record summary. Resolve together with the section finding above.
  class: revision

### F13 Analytical link as fact

#3 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · claim c02a49ae9f · "a Groovy user plugin dropped through this flaw survives patching"
  (low confidence) Wiz's plugin material is not tied to CVE-2026-82329 alone: its CVE-2026-82329 section lists configuration exfiltration, persistent admin accounts, token minting, join-key theft, enumeration and attacker SSH keys, and the Groovy plugin deployment sits in a separate list headed 'Since admin access is granted to the actor, post-exploitation varies. Across compromised Artifactory instances, we observed', after chains of CVE-2026-42018, CVE-2026-42016 and CVE-2026-82329. Consider 'dropped on compromised Artifactory instances' in place of 'through this flaw'.
  class: attribution

#4 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · claim 93befade1c · "Groovy user plugins attackers dropped through this flaw survive patching"
  (low confidence) Same wording and same page evidence as the body clause: Wiz lists Groovy plugin deployment under post-exploitation on compromised instances in general, not under its CVE-2026-82329 exploitation list.
  class: attribution

#5 · 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass · claim dfcabf0cfe · "Wiz reports that Groovy plugins dropped through the flaw survive patching"
  (low confidence) Record summary restates the same link; narrow together with the body and section clauses.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 6)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 58 in scope, 58 with a verdict row (F13 3, F3 3, F4 2, ok 48, unreadable 2)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: revision
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: "d7f5da9dad"
  url_or_quote: "Synology's SA-26:20 has listed DSM Enterprise 1.0 as fixed in 1.0.1-101205-1 or 1.0.1-101795-1 or above since its revision of 2026-12-11, two days before the previous update described that fix as still ongoing"
  summary: "No update section of the entry now says the fix is 'still ongoing'. This fire rewrote the 2026-12-13 Update section in place (diff @@ -472 +476): the base text read 'while DSM Enterprise 1.0 is still listed as ongoing ([Synology, 2026-12-09]', the current text reads 'and on 2026-12-11 to list DSM Enterprise 1.0 as fixed in 1.0.1-101205-1 or 1.0.1-101795-1 or above ([Synology, 2026-11-19]'. The 2026-12-18 update does not mention Synology. The correction therefore describes a statement the entry no longer carries, and the 2026-12-13 record summary (DSM 6.2 only) does not state the DSM Enterprise fact its section now holds. Synology revision 7 (2026-12-11, 'Update fix status for DSM Enterprise 1.0') is right. Fix as on the F5 entry: restore the 2026-12-13 sentence to its original wording with the citation labelled 2026-11-19, so the correction supersedes it, or else drop the 'described that fix as still ongoing' clause here and in the record summary."
- code: F4
  category: hallucinated-fact
  class: revision
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: "b7c08b5514"
  url_or_quote: "which the 2026-12-13 update described as still pending, so the product needs the update rather than HTTP/2 turned off"
  summary: "Record summary of the 2026-12-20 correction repeats the same claim about the 2026-12-13 update. The 2026-12-13 section as it now stands lists DSM Enterprise 1.0 as fixed (Synology SA-26:20 revision 7, 2026-12-11), so the published entry contradicts its own record summary. Resolve together with the section finding above."
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass
  claim_id: "c02a49ae9f"
  url_or_quote: "a Groovy user plugin dropped through this flaw survives patching"
  summary: "(low confidence) Wiz's plugin material is not tied to CVE-2026-82329 alone: its CVE-2026-82329 section lists configuration exfiltration, persistent admin accounts, token minting, join-key theft, enumeration and attacker SSH keys, and the Groovy plugin deployment sits in a separate list headed 'Since admin access is granted to the actor, post-exploitation varies. Across compromised Artifactory instances, we observed', after chains of CVE-2026-42018, CVE-2026-42016 and CVE-2026-82329. Consider 'dropped on compromised Artifactory instances' in place of 'through this flaw'."
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass
  claim_id: "93befade1c"
  url_or_quote: "Groovy user plugins attackers dropped through this flaw survive patching"
  summary: "(low confidence) Same wording and same page evidence as the body clause: Wiz lists Groovy plugin deployment under post-exploitation on compromised instances in general, not under its CVE-2026-82329 exploitation list."
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass
  claim_id: "dfcabf0cfe"
  url_or_quote: "Wiz reports that Groovy plugins dropped through the flaw survive patching"
  summary: "(low confidence) Record summary restates the same link; narrow together with the body and section clauses."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass
  claim_id: "61bfaada62"
  url_or_quote: "Calif gives the exposed population as around 40,000 Macs and explains the number by offices, labs and rack-mounted Mac minis"
  summary: "(low confidence) Calif writes 'The researcher who started all this found around 40,000 Macs with Screen Sharing reachable from the Internet' and links his x.com post: the figure is that researcher's scan, which Calif relays (the 2026-08-11 section says so). Calif only explains why the number is high. Say 'Calif cites a researcher's scan of around 40,000 Macs'."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass
  claim_id: "b5ec0b036c"
  url_or_quote: "Calif gives the exposed population as around 40,000 Macs"
  summary: "(low confidence) Record summary carries the same attribution as the section clause; align with whatever wording the section takes."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a
  claim_id: "1357400cd5"
  url_or_quote: "exploited since 2026-12-16, the day CISA added it to its catalogue, not since 2026-11-23 as it did when the previous update was written ([ENISA EUVD-2026-29986]"
  summary: "(low confidence) The cited EUVD page carries 'Exploited since Dec 16, 2026, 12:00:00 AM' and nothing about CISA or an earlier 2026-11-23 reading. The CISA listing date is true (KEV added 2026-12-16, CISA alert of that day) but sits on the CISA alert cited elsewhere in the entry, so the clause that ends on the EUVD link does not carry it. Add the CISA alert citation after 'the day CISA added it'."
```

## Retro

Reading a claim's page from the scope passages was cheap; the DrayTek claims that rest on the removed repository could not be re-read (cache holds the 404 page, web.archive.org was unreachable), so they are rated unreadable rather than ok.
The review view collapses an older section when the fire rewrote it in place only by showing the diff; a note in the scope header naming sections rewritten in place (not only sections added) would have pointed straight at the nginx 2026-12-13 section.

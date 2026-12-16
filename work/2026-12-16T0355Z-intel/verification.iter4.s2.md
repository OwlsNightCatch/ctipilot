**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:48:36Z · ended_at=2026-12-16T05:52:46Z · duration_seconds=250

## Verification report: 2026-12-16T0355Z-intel (iter4.s2, role post-fix)

### Deltas

- 7 (TYPO3 Detection names the placeholder form and the TYPO3-Context header): confirmed fixed. SA-2026-035 carries `{request.serverParams}` and SA-2026-040 says the variable is populated from the `TYPO3-Context` HTTP request header; both clauses cite the right advisory.
- 8 (TYPO3 sourcing_note process statement): fixed. The note now says what the entry does not cover; 037 to 039 and 041 to 044 exist and are dated 2026-12-15 (read fresh, 045 is a 404). One residual F11: it says 'this finding'.
- 11 (wastewater hedge): confirmed fixed. Body reads 'the operator's current understanding is that it was not through a browser', matching 'Nach aktuellem Kenntnisstand des Betriebs'.
- 15 (wastewater 'no second source'): confirmed fixed. 'so no second source was found' is a provenance statement; the sentence before it matches the article's closing line on police, fedpol and the national cybersecurity office.
- Brief verify_in_this_iteration: TYPO3 sourcing_note reads as provenance only (apart from the F11 wording); the new TYPO3 Detection tokens hold on their pages. The Bedag ransom clause and the DrayTek and FortiWeb notes belong to other shards.

### F4 Unsupported / hallucinated facts

#1 · 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long · claim e6a70e94f7 · "the plant, its canton and the entry route are withheld, so no product or version is known."
  The Exposure line says the entry route is withheld, but 20 Minuten (https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542) says 'Wie sich die Hacker Zugang zum Büronetzwerk verschafften, ist weiterhin unklar.' (still unclear) and withholds only the plant's location ('Den Standort der Kläranlage dürfe er aber nicht öffentlich machen'). The body's own sentence says 'How the attackers got in is unclear', so the labelled line contradicts it. Write 'the plant and its canton are not named and the entry route is unknown'.
  class: scope

### F8 Needs more research

#2 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 89a9c28825 · "TYPO3-CORE-SA-2026-040 (CVE-2026-149849, High) says a client could switch any request to the Development context unless TYPO3_CONTEXT is set explicitly on the server"
  SA-2026-040 (https://news.typo3.com/security/advisory/typo3-core-sa-2026-040) gives the prerequisite and the impact the body drops: 'In this context, all backend administrators are treated as system maintainers, and the sudo mode verification for sensitive backend actions is skipped. Exploiting the privilege escalation to system maintainer requires a valid backend user account with administrator privileges.' The 036 clause states its account requirement, but the 040 clause gives neither the administrator-account prerequisite (only cves[].auth carries it) nor what the Development context grants, so a Tier 2 reader cannot tell how much the header detection matters. Add one clause with both, cited to 040.
  class: scope

#3 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim e35dc1ae47 · "PHP code inside the cache files the extension generates, in typo3temp/assets/tx_staticfilecache/, which the update does not clean up"
  (low confidence) SA-2026-054 (https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054) says the PHP file generator 'writes the request URI, response header values and the page content into the generated PHP cache files', so every cache file on an affected site is PHP by design and 'PHP code inside the cache files' does not separate an injected file from a normal one. Name the discriminator the advisory supports (request-URI, header or body content that sits outside the template's string literals, or a cache file whose URI-derived part holds PHP syntax) or drop the clause to the directory-flush action.
  class: uncited

#4 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 7d6f20b3f1 · "No source reports exploitation or a public proof of concept."
  (low confidence) The store holds 2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain, whose summary says 'TYPO3 states that SA-029, a Medium information disclosure in the Form Framework ... is known to be actively exploited' (CVE-2026-125160, cisa-kev read here: added 2026-11-30). The new entry has references: [] and says nothing of it. A Form Framework flaw in the same product was exploited four weeks earlier, which bears on how a reader weighs an unauthenticated Form Framework disclosure rated Critical with `notable` priority. Add that entry to references[] and, if the main agent agrees, one clause naming the earlier exploited flaw as a different CVE.
  class: scope

### F11 Editorial / less-is-more flags

#5 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 88b3a07095 · "are outside this finding."
  The reader-facing sourcing_note refers to 'this finding', the same self-reference as 'this entry' (workflow wording). Prefer 'The same release carries further core advisories (SA-2026-037 to 039 and 041 to 044) on other components.'

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 3)

Coverage: no missed angle found
Claims: 34 in scope, 34 with a verdict row (F4 1, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long
  claim_id: "e6a70e94f7"
  url_or_quote: "the plant, its canton and the entry route are withheld, so no product or version is known."
  summary: "The Exposure line says the entry route is withheld, but 20 Minuten (https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542) says 'Wie sich die Hacker Zugang zum Büronetzwerk verschafften, ist weiterhin unklar.' (still unclear) and withholds only the plant's location ('Den Standort der Kläranlage dürfe er aber nicht öffentlich machen'). The body's own sentence says 'How the attackers got in is unclear', so the labelled line contradicts it. Write 'the plant and its canton are not named and the entry route is unknown'."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure
  claim_id: "89a9c28825"
  url_or_quote: "TYPO3-CORE-SA-2026-040 (CVE-2026-149849, High) says a client could switch any request to the Development context unless TYPO3_CONTEXT is set explicitly on the server"
  summary: "SA-2026-040 (https://news.typo3.com/security/advisory/typo3-core-sa-2026-040) gives the prerequisite and the impact the body drops: 'In this context, all backend administrators are treated as system maintainers, and the sudo mode verification for sensitive backend actions is skipped. Exploiting the privilege escalation to system maintainer requires a valid backend user account with administrator privileges.' The 036 clause states its account requirement, but the 040 clause gives neither the administrator-account prerequisite (only cves[].auth carries it) nor what the Development context grants, so a Tier 2 reader cannot tell how much the header detection matters. Add one clause with both, cited to 040."
- code: F8
  category: needs-more-research
  class: uncited
  entry: 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure
  claim_id: "e35dc1ae47"
  url_or_quote: "PHP code inside the cache files the extension generates, in typo3temp/assets/tx_staticfilecache/, which the update does not clean up"
  summary: "(low confidence) SA-2026-054 (https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054) says the PHP file generator 'writes the request URI, response header values and the page content into the generated PHP cache files', so every cache file on an affected site is PHP by design and 'PHP code inside the cache files' does not separate an injected file from a normal one. Name the discriminator the advisory supports (request-URI, header or body content that sits outside the template's string literals, or a cache file whose URI-derived part holds PHP syntax) or drop the clause to the directory-flush action."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure
  claim_id: "7d6f20b3f1"
  url_or_quote: "No source reports exploitation or a public proof of concept."
  summary: "(low confidence) The store holds 2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain, whose summary says 'TYPO3 states that SA-029, a Medium information disclosure in the Form Framework ... is known to be actively exploited' (CVE-2026-125160, cisa-kev read here: added 2026-11-30). The new entry has references: [] and says nothing of it. A Form Framework flaw in the same product was exploited four weeks earlier, which bears on how a reader weighs an unauthenticated Form Framework disclosure rated Critical with `notable` priority. Add that entry to references[] and, if the main agent agrees, one clause naming the earlier exploited flaw as a different CVE."
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure
  claim_id: "88b3a07095"
  url_or_quote: "are outside this finding."
  summary: "The reader-facing sourcing_note refers to 'this finding', the same self-reference as 'this entry' (workflow wording). Prefer 'The same release carries further core advisories (SA-2026-037 to 039 and 041 to 044) on other components.'"
```

## Retro

The scope listed all four TYPO3 pages and the 20 Minuten page with cache bodies under 8 KB each, so one read per page was enough; the passages column pointed at the right sentences.
The wastewater Exposure line was never flagged in three earlier passes because the ledger treats it as a derived claim with no passage: a derived claim's page could carry a pointer.

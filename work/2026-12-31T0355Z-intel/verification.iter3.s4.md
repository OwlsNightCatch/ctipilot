**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T06:03:19Z · ended_at=2026-12-31T06:12:06Z · duration_seconds=527

## Verification report: 2026-12-31T0355Z-intel (iter3.s4, role post-fix)

### Deltas

- SCOPE/BRIEF MISMATCH (main agent: act on this): scope.iter3.s4.yaml (rewritten 06:03:05, after the 06:01:14 briefs) holds darksword, Lausanne, PaperCut 12-25 and UniFi; this brief lists geoserver, NetScaler, PaperCut 94182 and SOGo (their claim rows are in the s5 and s6 scopes). Other shards' briefs and scopes differ too. This pass gave rows for its scope and checked the deltas and entries of its brief; check that every delta was walked by some shard.
- #9 SOGo record summary: confirmed, the OpenID clause is in; the SAML2/CAS test advice stays section-only, no defect.
- #24 PaperCut 94182 fixed field: confirmed against the 10 December bulletin ('The Release Station configuration changes in Steps to resolve are also required').
- #28 PaperCut 94182 reliability A: confirmed, and classification is in the record's fields.
- #29 GeoServer poc-public: confirmed in cves[].status and tags; Previdian carries 'Public proof-of-concept code is available' and a 23 December Nuclei template.
- #31 GeoServer detection: confirmed, 'or file reads' is gone.
- #52 NetScaler first-fixed builds: confirmed, CERT-EU lists both flaws before 14.1-73.32, 13.1-63.21, 14.1-73.32 FIPS and 13.1-37.277.
- #53 NetScaler RelayState: confirmed against SOCRadar ('decoded text starts with ctx=', 'leads, not proof').
- #54 NetScaler 14 August clause: confirmed cut.
- #55 NetScaler 13.1-37.296 marked FIPS/NDcPP only: confirmed against SOCRadar's build table.
- #60 NetScaler record summary: confirmed, carries the session and build step.
- Scope entries, earlier fixes read on the pages: Lausanne (services wording, watson named, T1657, record summary), PaperCut 12-25 (Detection citation order, version 24 condition, multi-source), darksword ('can attack', 'viewing the site', takeaway dates) and UniFi ('as above' gone) all hold; the darksword citation move left the new F3.

### F3 Citation does not support the claim

#1 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · claim 12a06cb3d2 · "One hiding place ReconX found, a re-registered expired script tag, is the route of the [Deadtag campaign](2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits) ([ReconX, 2026-12-30](https://reconx.io/research/darksword-iphone-hack-infected-websites))"
  ReconX never names Deadtag (0 matches in its cached extract and raw HTML). It carries only the first half: 'A forgotten tag | The web address in an old script tag ran out, and somebody registered it again | A radio station in the United States'. Nextgov/FCW names it: 'one previous campaign dubbed DeadTag, criminal hackers took over expired web addresses for thousands of sites'. The iteration 2 citation fix put the link under ReconX. Fix: add the Nextgov/FCW citation and word it as the same method, e.g. '..., is also the method of the Deadtag campaign (ReconX; Nextgov/FCW)', since neither page says that station's tag was Deadtag's.
  class: attribution

### F8 Needs more research

#2 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · "**Detection:** hidden off-screen frames in served pages, file-integrity monitoring of every script a page loads, own or third-party, and mobile device management reports of iOS versions below the fixed releases."
  No network-side sign, so a SOC cannot tell whether a staff iPhone already reached a kit. ReconX, under 'If your company manages its employees' iPhones': 'Block the addresses under Identifiers and search your web logs for them since July.' Fix: add 'web proxy and DNS logs since July for the attack addresses ReconX lists' (no indicator needed in the entry); it can replace the MDM clause, which actions[0] already covers.
  class: scope

### F11 Editorial / less-is-more flags

#3 · 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox · "Its statement names no actor; the Wasp attribution is press reporting"
  The attribution's basis, the group's own leak-site claim, left the text with this update. Le Matin, still cited: 'Dimanche soir, le groupe cybercriminel WASP a publie sur son site une fiche au nom de la Ville de Lausanne, assortie d'un compte a rebours'. 'Press reporting' reads as a journalist's inference. Fix: replace that clause with 'Wasp claimed the city on its leak site on 27 December, with a countdown (Le Matin, 2026-12-28)'.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 1)

Coverage: no missed angle found (shard scope; the whole-run checks belong to s1)
Claims: 36 in scope, 36 with a verdict row (F3 1, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  claim_id: "12a06cb3d2"
  url_or_quote: "One hiding place ReconX found, a re-registered expired script tag, is the route of the [Deadtag campaign](2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits) ([ReconX, 2026-12-30](https://reconx.io/research/darksword-iphone-hack-infected-websites))"
  summary: "ReconX never names Deadtag (0 matches in its cached extract and raw HTML). It carries only the first half: 'A forgotten tag | The web address in an old script tag ran out, and somebody registered it again | A radio station in the United States'. Nextgov/FCW names it: 'one previous campaign dubbed DeadTag, criminal hackers took over expired web addresses for thousands of sites'. The iteration 2 citation fix put the link under ReconX. Fix: add the Nextgov/FCW citation and word it as the same method, e.g. '..., is also the method of the Deadtag campaign (ReconX; Nextgov/FCW)', since neither page says that station's tag was Deadtag's."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  url_or_quote: "**Detection:** hidden off-screen frames in served pages, file-integrity monitoring of every script a page loads, own or third-party, and mobile device management reports of iOS versions below the fixed releases."
  summary: "No network-side sign, so a SOC cannot tell whether a staff iPhone already reached a kit. ReconX, under 'If your company manages its employees' iPhones': 'Block the addresses under Identifiers and search your web logs for them since July.' Fix: add 'web proxy and DNS logs since July for the attack addresses ReconX lists' (no indicator needed in the entry); it can replace the MDM clause, which actions[0] already covers."
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox
  url_or_quote: "Its statement names no actor; the Wasp attribution is press reporting"
  summary: "The attribution's basis, the group's own leak-site claim, left the text with this update. Le Matin, still cited: 'Dimanche soir, le groupe cybercriminel WASP a publie sur son site une fiche au nom de la Ville de Lausanne, assortie d'un compte a rebours'. 'Press reporting' reads as a journalist's inference. Fix: replace that clause with 'Wasp claimed the city on its leak site on 27 December, with a countdown (Le Matin, 2026-12-28)'."
```

## Retro

The scope file was regenerated with a different shard split after the briefs were written, so the pass had to cover two entry sets (about double the reading).
Fix: when claim_ledger re-splits a pass whose briefs exist, keep the earlier entry-to-shard assignment or rewrite the briefs' entry lists.

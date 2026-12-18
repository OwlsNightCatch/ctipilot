**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:08:27Z · ended_at=2026-12-18T05:14:25Z · duration_seconds=358

## Verification report: 2026-12-18T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 1 confirmed fixed: sourcing_note names only CERT-FR, whose page says 'sans identifiants CVE'; sources[] lists Mitel and CERT-FR
- 2 confirmed fixed: CVE-2026-146879 reads 'could give an unauthenticated remote attacker unauthorized access to conferencing functionality', matching the advisory
- 3 confirmed fixed: Detection line keeps 'could allow' for the conference creation and scheduling impact
- 4 confirmed fixed: first-revision sentence cites CERT-FR; record summary 'where the page had said updates were in development' rests on the removed rev 2.0 evidence quote and CERT-FR's 'correctifs en attente'
- 5 confirmed fixed: 'conferencing web components', the three unauthenticated confirmed flaws are all AWV
- 6 confirmed fixed: web-server process list names AWV and the MiCollab Client Service only; CVE-2026-146868, -155111 and -155104 say 'within the context of the web server'
- 7 confirmed fixed: actions and takeaway window read 'before or after' and 'including before 2026-12-02'
- 8 confirmed fixed: summary states one of the 15 also affects MiVB SVI R2.1.0.9-5 and earlier
- 9 confirmed fixed: MiVB SVI limited to CVE-2026-146868, the only row the advisory's severity table lists it against
- 10 confirmed fixed: kev-window.txt and cisa-kev show PingAM, Barracuda, Drupal added 2026-12-17 and FileMaker 2026-12-16
- 11 declined by the main agent; probe.json counts 7 failed plus stale-feed calif-codex, the Probe note and the 8-source frontmatter list agree, not re-raised
- 12 confirmed fixed: PHP note matches Aikido (non-default or uncommon setups), NCSC-CH (exploitation UNKNOWN) and OpenSec (legacy Asian charsets); drop stands

### F9 Surface contradiction

#1 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · "the MiCollab hardening script is now stated as supported on v10.2 SP1 FP2 and v9.8 SP3 FP2"
  (low confidence) The retained 2026-12-11 section says revision 2.0 stated the hardening script as supported on v10.2 SP1 FP2 and v9.8 SP3 FP2. The cached revision 3.0 page (Last Updated 2026-12-17) no longer mentions v10.2, v9.8, SP1, SP3 or FP2 anywhere (grep of the cached body), and the 2026-12-18 section and its record say only "updated affected products and solution information" without stating that removal. The page is silent, it does not say support was withdrawn, so whether this is a removal is unconfirmed. If kept, one neutral sentence in the section and record would do: the revised page no longer names the hardening script for v10.2 SP1 FP2 and v9.8 SP3 FP2.
  class: revision

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks not run on a post-fix pass)
Claims: 41 in scope, 41 with a verdict row (ok 41)

### Findings summary (machine-readable)

```yaml
- code: F9
  category: surface-contradiction
  class: revision
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  url_or_quote: "the MiCollab hardening script is now stated as supported on v10.2 SP1 FP2 and v9.8 SP3 FP2"
  summary: >-
    (low confidence) The retained 2026-12-11 section says revision 2.0 stated the hardening script as supported
    on v10.2 SP1 FP2 and v9.8 SP3 FP2. The cached revision 3.0 page (Last Updated 2026-12-17) no longer mentions
    v10.2, v9.8, SP1, SP3 or FP2 anywhere (grep of the cached body), and the 2026-12-18 section and its record
    say only "updated affected products and solution information" without stating that removal. The page is
    silent, it does not say support was withdrawn, so whether this is a removal is unconfirmed. If kept, one
    neutral sentence in the section and record would do: the revised page no longer names the hardening script
    for v10.2 SP1 FP2 and v9.8 SP3 FP2.
```

## Retro

The scope held 41 claims on one entry and one advisory page, so the whole page read (19 KB) was cheaper than 41 greps.
none

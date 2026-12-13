**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T05:03:16Z · ended_at=2026-12-13T05:05:18Z · duration_seconds=122

## Verification report: 2026-12-13T0356Z-intel (iter5, role fix-check)

### Deltas

- 1. Booba first paragraph: confirmed fixed. 'found no evidence that water operations were disrupted' is gone; the sentence now reads 'ThreatDown had no forensic access to the plant's systems and says no indicator points to a nation-state actor', which the ThreatDown page carries verbatim ('Our team has no forensic access to the plant's systems. No indicators point to a nation-state actor'). Page has no 'disrupt', 'supply' or 'outage'. Nothing new introduced.
- 2. NemesIIS SOCRadar counts: confirmed fixed. Clause now says 'updated on 2026-12-12 with files written through 2026-12-11, now counts 150 webshells on 92 hosts at 78 organisations'; cached page has date_modified 2026-12-12, visible 'Updated Dec 12, 2026', 'files written through December 11', '150 webshells on 92 hosts at 78 organizations, up from 83 hosts at 65 organizations'. Citation label 2026-12-11 equals datePublished. 'Different operator' agrees with SOCRadar's global-campaign post ('This operator is separate from the one in our earlier research').
- 3. Treasury Exposure line: the claim is true (neither the communiqué nor Challenges names a product or CVE) and the unsupported 'any administration running Microsoft applications' inference is gone, but the line still restates headline, summary and sourcing_note; recorded as an advisory F11 (an absent Exposure line is never a defect).

### F11 Editorial / less-is-more flags

#1 · 2026-12-13/french-treasury-directorate-breached-through-a-recent · claim f0a89ecac8 · "**Exposure:** the communiqué names neither product nor CVE, so exposure cannot be narrowed to a product from it."
  The reduced Exposure line is true to the communiqué but still restates the title, headline ('product and CVE not named'), summary ('names neither the product nor a CVE') and sourcing_note, and gives a reader no way to tell whether they are exposed; the line adds nothing the headline lacks. An absent Exposure line is never a defect, so dropping it (or stating a real discriminator the sources support) is the cleaner fix. Advisory only.

### Verdict

CLEAN

Coverage: fix-check, no whole-run checks; no missed angle assessed
Claims: 9 in scope, 9 with a verdict row (ok 9)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-13/french-treasury-directorate-breached-through-a-recent
  claim_id: f0a89ecac8
  url_or_quote: "**Exposure:** the communiqué names neither product nor CVE, so exposure cannot be narrowed to a product from it."
  summary: "The reduced Exposure line is true to the communiqué but still restates the title, headline ('product and CVE not named'), summary ('names neither the product nor a CVE') and sourcing_note, and gives a reader no way to tell whether they are exposed; the line adds nothing the headline lacks. An absent Exposure line is never a defect, so dropping it (or stating a real discriminator the sources support) is the cleaner fix. Advisory only."
```

## Retro

Scope file and passages were enough; the only extra reads were the entry bodies for the sentences around changed clauses and the Booba summary's other clauses.

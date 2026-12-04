**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-04T05:06:47Z · ended_at=2026-12-04T05:12:16Z · duration_seconds=329

## Verification report: 2026-12-04T0355Z-intel (iter4.s1, role confirmation)

### F11 Editorial / less-is-more flags

#1 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · "Red Hat's record for CVE-2026-99362 now lists Red Hat Enterprise Linux 6 (kernel) as "Not affected""
  the Correction section states a current-state clause about a living Red Hat record with 'now' and no read date in its own prose (the main paragraph carries 're-read on 2026-12-04', the section does not); reading 'as read on 2026-12-04, Red Hat's record lists ...' would follow the canonical as-of phrasing. Advisory only: the page confirms the content (RHEL 6 'Not affected', OpenShift CoreOS 'Affected').
  class: revision

### Verdict

CLEAN

Coverage: no missed angle found (Veeam KB4948 batch, Zimbra tracker remainder, Netfilter and Jira drops reviewed against the run-record reasons: none clears the beyond-regular-cycle bar; run-record notes verified against kev-window, registry, cves_seen, sources.json, check_run.py diff and entry frontmatter)
Claims: 35 in scope, 35 with a verdict row (ok 35)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  url_or_quote: "Red Hat's record for CVE-2026-99362 now lists Red Hat Enterprise Linux 6 (kernel) as \"Not affected\""
  summary: "the Correction section states a current-state clause about a living Red Hat record with 'now' and no read date in its own prose (the main paragraph carries 're-read on 2026-12-04', the section does not); reading 'as read on 2026-12-04, Red Hat's record lists ...' would follow the canonical as-of phrasing. Advisory only: the page confirms the content (RHEL 6 'Not affected', OpenShift CoreOS 'Affected')."
```

## Retro

Scope header gave 104 claims with 35 in shard s1: the three updated entries' review views plus one page grep per source covered everything in about 20 calls.
The Huntress cached body made the first grep truncate at head -8 and hide the Adobe-lure line; a --grep flag that prints only the match lines (no front matter per copy) would save a re-read.
none otherwise

---
name: Pointers that save research calls (v4.69 to v4.73)
description: Why the covered-story marks, the re-dated news flag and the revision-note passage are pointers and never filters, and why the six-call lead bound spares critical/high leads
type: project
---

v4.69 and v4.70 (2026-12-06) cut research and verifier calls without hiding anything. Keep them as pointers when editing.

**Covered-story marks** (`coverage_lookup.title_matcher`, shown in slices as `[covered? <term> → <entry>]`). A mark never hides a probe item, because a covered story can carry a development the entry lacks. A single word counts only when at most six registry records carry it (a product family, never a vendor every record names) and the entry store writes it capitalized nearly every time (a product name, never an alias word like "government" or "fuite"). Raising the six to twelve let "apple", "github" and "azure" through on the 12-06 slices.

v4.71 tightened it after a cold review found "Super" (from the Danfoss incident alias "Super U") marking Super League headlines. Keep these three rules: descriptive names (actor, campaign, incident, report, trend, policy) lend only coined tokens (pCloud, CyberAv3ngers) that no product name carries, a single word must appear in at most about one entry in a hundred (keeps Kubernetes and macOS out), and a product, tool, malware or actor term points at an entry only when that entry's title or headline names it (otherwise every RHEL advisory pointed at NFS2ROOT). v4.73 (second cold review) refined two of them: the one-in-a-hundred entry cap counts only entries older than the coverage window (counting the window dropped ARTEX, a story eight window entries carry), and a coined token a product also carries (pCloud, SoftwareOK) is title-gated, not dropped. Measure any change over the unseen probe items of several fires (`work/*/probe.json`, an item is unseen when it has neither `seen_in` nor `triaged_in`), not one fire's slices: the 4.69 figure came from one fire and missed the noise, and the first 4.71 count took in seen items. A good check is that a tightening only removes marks the previous version made. v4.72 put the same marks on the press sweep and on `news-search --run`.

**Re-dated news flag** (`fetch_source._likely_redated`). It needs a readable publisher news sitemap. It fires only when the lead's Google date falls inside the sitemap's own span (36 h where the span is unknown). heise's sitemaps do not read from the container, so heise leads never get the mark. It is a hint to check the page date and never drops a lead.

**Revision-note passage** (`claim_ledger.revision_notes`). At most one per claim, scored with the lead of its table row. Notes are ranked by how many of the claim's terms they share before weight, because on the 12-06 page a note naming only the claim's date outweighed the right row.

**Six-call lead bound** (cti-research.md, v4.70). It is a guide for leads below the critical/high bar only. A critical/high lead keeps its full effort (the completeness duty). The lead closes as borderline with a reopen condition, which is how a later fire picks it up.

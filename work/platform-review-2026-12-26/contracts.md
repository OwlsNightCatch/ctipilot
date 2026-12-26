# Contracts of the second wave (commander, 2026-12-26 17:40Z)

The operator answered four questions in the question dialog at 17:28Z. Three sets build on them in parallel, so the shapes are fixed here. The release is **v4.163**.

## C1. The CVE record may be cited for fix data (operator: yes)

- Only the page `https://www.cve.org/CVERecord?id=CVE-…`. NVD pages, `cve.mitre.org`, and the two API endpoints stay refused as before.
- It is allowed in `sources[]` only when all of these hold: its role is the corroborating one of the source vocabulary (never primary), the entry has at least one other source that is primary, and the CVE id in the URL is one of the entry's `cves[]`.
- It never counts toward the two-source rule or toward `multi-source`. A finding still needs its own sources as before.
- What it may support: fixed versions and workarounds only. The gate cannot read that, so the verifier checks it (a claim that cites the CVE record for anything else is a finding).
- Applies to entries of runs from v4.163 on. Old entries are untouched.

## C2. A guess about the estate never decides the drop of an exploited flaw (operator: confirmed)

- `QUESTION_ESTATE_GUESS_DROPS` in `tools/check_run.py` is `True`.
- Prompt sentence (PD-11 or Phase 2): "For a flaw with reported exploitation, 'no known use here' is never the deciding reason: an unlisted product is unknown, never excluded. A configured scope rule (`scope:<rule-id>`) still is one."

## C3. A correction that moves a task or the priority of a critical or high entry returns to the brief (operator: yes, critical and high only)

- Record shape: unchanged. A `correction` record may carry the same `change: {kind, line}` block an `update` carries.
- Condition: the record is not `internal`, the entry's priority is critical or high before or after the record, and the record's `fields` name a task field (`actions`, `immediate_action`) or `priority`.
- Under the condition the change line is **required** (the entry tool refuses the record without one, with the same kind of message it gives for an update today). Outside the condition a correction carries no change line (the entry tool refuses it, the gate FAILs it).
- `updated_at` does not move: the rule "only a non-internal `update` moves `updated_at`" stays. The site returns an entry to the feed from the record's `change` and its `at`, for `update` and `correction` alike.
- The feed text and the entry page say that it is a correction (the reader must see that the earlier task or priority was wrong, not that the threat developed).
- Applies to records written from v4.163 on. Old corrections are untouched and no check asks them for a change line.

## C4. The analytics script is served by the site, with an integrity hash (operator: self-host)

- The script file is committed under `site/assets/`, with its licence notice and a note that names the upstream version and the date it was taken.
- Every page loads it from the site's own origin with `integrity` and `crossorigin`. The beacon still goes to the configured `beacon_host`.
- Values stay in `config/branding.yaml` (no site-identity literal in `site/build.py`). A fork that configures another provider or no local file keeps working as before.
- The build fails when the committed file does not match the hash it prints into the pages.

## C3a. Age limit of C3 (operator, 2026-12-26 18:30Z, after the commander corrected a number)

The commander had told the operator "22 of 73 corrections since October". That count runs from 2026-10-26. Replayed from 2026-10-01 the rule would have returned 80 entries, 59 of them on two review days that re-rated old entries. The operator then chose a limit:

- A correction returns an entry to the brief only if the entry's `discovered_at` lies at most 30 days before the record's `at`.
- For an older entry nothing changes against v4.162: the correction carries no change line (the entry tool refuses one, the gate FAILs one), and the reader finds it on the entry page, in the closed list and in the feeds as before.
- Inside the 30 days the rest of C3 holds: required under the condition, refused outside it.
- The 30 days are one named constant in one place that the entry tool and the gate share.

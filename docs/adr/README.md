# Architecture decision records

A record says what was decided, why, what was rejected and what would reopen the question. Read [the goals](../goals.md) first, then the records that touch your change.

**Where things live.** A record holds a decision and its reasons. `prompts/CHANGELOG.md` holds what changed in each version. `memory/` holds working knowledge: traps, recipes, how to apply a rule ([0091](0091-project-memory-is-one-structured-folder-for-every-harness.md)). The prompts, `docs/pipeline.md` and `AGENTS.md` hold the rule in force. Where a record and a rule in force disagree, stop: either the rule drifted, or somebody forgot the new record.

## When a record is required

Write one in the same commit when a change creates, reverses or reshapes one of these:

- a hard invariant or a quality bar
- the data model (entries, registry, run records, the threat model)
- the publish chain
- the verification loop or the mechanical gate
- the cost model (what is read, by whom, how often)
- the agent setup (models, effort, sub-agents, memory, hooks)
- a scope or relevance rule
- an operator directive that binds future sessions

A bug fix, a new source, a tool flag or a clearer sentence needs none. A rejected proposal gets a record only when it is likely to come back. Otherwise the ledger or the retrospective decision is enough.

## Status

| Status | Meaning |
|---|---|
| `proposed` | Written, waits for the operator or the next review |
| `accepted` | In force |
| `accepted, amended by NNNN` | In force, except what the later record changes |
| `superseded by NNNN` | Replaced by a later record |
| `retired` | No longer applies, and nothing replaced it |

**A record is never rewritten after acceptance, except its status line.** A changed decision is a new record that names the old one. Paths and names in an old record are those of its date.

Agents may write and accept records inside their authority (`CLAUDE.md` § Self-evolution). A record that weakens a hard invariant or reverses an operator decision stays `proposed` until the operator accepts it.

## How to add one

1. `python3 tools/adr.py new "<the decision as a statement>"`, with `--supersedes NNNN` when it replaces one, or `--amends NNNN` when it changes a part and the rest stays in force.
2. Fill every section in half a page to one page. State numbers with their source. Where a reason is unknown, write that it is not on record. Never invent one.
3. Set the status to `accepted`, or leave it `proposed`.
4. `python3 tools/adr.py index`, then `python3 tools/adr.py check`. The gate runs the check through `tools/test_adr.py`.

## Decisions of one deployment

This directory belongs to the platform and flows to every fork. A fork writes its own decisions under `docs/decisions/`, with the same template and its own numbers from 0001:

```
python3 tools/adr.py new "<the decision as a statement>" --dir docs/decisions
python3 tools/adr.py index --dir docs/decisions
python3 tools/adr.py check --dir docs/decisions
```

The first `new` creates the directory. Where a fork departs from a platform decision, its own record names and links the platform's record and says why. The platform's record stays as it is.

## The backfilled records

Records 0001 to 0033 were written on 2026-12-25 from the changelog, the memory notes, the audits and the platform review. Their dates are those of the decision in its present form. The conversations behind the early ones are not in the repository, so a reason that nobody wrote down is marked "not on record". A reopen condition marked "Proposed at backfill" is the author's suggestion, not an operator decision.

## Index

<!-- adr-index:start -->
| No. | Decision | Status | Date |
|---|---|---|---|
| [0001](0001-no-iocs.md) | Entries carry no indicators of compromise | accepted, amended by 0083 | 2026-05-05 |
| [0002](0002-two-source-verification.md) | A finding needs two independent sources, with two carve-outs | accepted | 2026-05-05 |
| [0003](0003-feature-branch-and-auto-merge.md) | Everything reaches main through a feature branch and the auto-merge workflow | accepted, amended by 0088 | 2026-05-09 |
| [0004](0004-memory-in-the-repository.md) | Project memory is committed to the repository | accepted, amended by 0091 | 2026-05-09 |
| [0005](0005-organization-profile-composed-into-prompts.md) | The organization is configuration, composed into the prompts | accepted | 2026-07-02 |
| [0006](0006-the-brief-is-rendered.md) | The brief is rendered from entries and is never a file | accepted | 2026-07-03 |
| [0007](0007-no-tlp-gate.md) | No TLP gate and no public or private switch | accepted | 2026-07-05 |
| [0008](0008-triage-ready-vendor-neutral-entries.md) | Entries serve responders and triage agents, in vendor-neutral terms | accepted, amended by 0083 | 2026-07-09 |
| [0009](0009-attack-in-metadata-from-a-pinned-dataset.md) | ATT&CK lives in metadata, from a pinned dataset | accepted | 2026-07-09 |
| [0010](0010-exactly-one-rating-per-entry.md) | Every entry carries exactly one rating | accepted | 2026-07-10 |
| [0011](0011-one-entity-registry-with-typed-relations.md) | One entity registry with permanent keys and typed, sourced relations | accepted, amended by 0093 | 2026-07-11 |
| [0012](0012-the-audit-builds-on-the-intel-run-prompt.md) | A weekly audit is the second routine, and it builds on the intel-run prompt | accepted | 2026-07-12 |
| [0013](0013-mechanical-gate-and-zero-warnings.md) | A mechanical gate before every commit, with zero standing warnings | accepted | 2026-07-18 |
| [0014](0014-notify-only-for-critical-and-broken.md) | Push notifications only for critical vulnerabilities and a broken pipeline | accepted | 2026-08-24 |
| [0015](0015-weekly-strategic-routine-retired.md) | The weekly strategic routine is retired and its entries are deleted | accepted | 2026-08-27 |
| [0016](0016-one-entry-per-finding.md) | A finding has one entry for life, changed through its changelog | accepted | 2026-08-28 |
| [0017](0017-volume-follows-relevance.md) | Volume follows relevance, and no number sets it | accepted | 2026-08-28 |
| [0018](0018-models-by-alias-at-high-effort.md) | Sub-agents pin the sonnet alias, and effort is not lowered to save tokens | accepted | 2026-08-28 |
| [0019](0019-no-time-limits-structural-termination.md) | No time limits, and structure ends every run | accepted | 2026-09-29 |
| [0020](0020-extract-first-reading.md) | Read pages with extract first, and WebFetch only where the container is walled out | accepted | 2026-09-30 |
| [0021](0021-one-audit-at-a-time-over-the-trailing-week.md) | One audit at a time, over the trailing week, inside a budget | superseded by 0037 | 2026-10-19 |
| [0022](0022-commit-the-reasoning-not-the-page-bodies.md) | Commit each fire's reasoning, and keep raw page bodies out of git | accepted, amended by 0077 | 2026-12-02 |
| [0023](0023-a-retrospective-per-fire.md) | Every fire writes a retrospective, and the audit decides its suggestions | accepted | 2026-12-02 |
| [0024](0024-tools-set-the-verifier-scope.md) | A tool sets each verifier pass's scope, and passes read cached pages | accepted | 2026-12-02 |
| [0025](0025-verifier-loop-with-double-clean.md) | An independent verifier loop, two CLEAN verdicts, at most eight iterations | accepted | 2026-12-03 |
| [0026](0026-legacy-entries-stay-labelled.md) | Unverified legacy entries stay, with a label | accepted | 2026-12-04 |
| [0027](0027-exploited-edge-flaws-are-critical.md) | An exploited, unauthenticated flaw in edge or management products is critical | accepted | 2026-12-07 |
| [0028](0028-a-drop-names-its-precondition.md) | Dropping a flaw that gives control needs a reason from its mechanics | accepted | 2026-12-25 |
| [0029](0029-scope-exclusions-one-dimension.md) | Scope exclusions name technology only, and never hide a critical or an exploited high | accepted | 2026-12-25 |
| [0030](0030-attack-surface-from-configuration-only.md) | The attack surface comes from configuration, and nothing scans | accepted | 2026-12-25 |
| [0031](0031-the-threat-map-ranks-and-never-excludes.md) | The threat map ranks and explains, and never admits or excludes an item | superseded by 0034 | 2026-12-25 |
| [0032](0032-restating-sheet-on-trial.md) | The restating sheet replaces the hedge list, on a five-fire trial | accepted | 2026-12-25 |
| [0033](0033-double-clean-stays-whole.md) | The confirmation pass stays whole, on measured evidence | accepted | 2026-12-25 |
| [0034](0034-threat-model-directs-collection.md) | The threat model directs collection, and never admits or excludes an item | accepted | 2026-12-25 |
| [0035](0035-work-is-due-by-elapsed-time.md) | Work is due by elapsed time, and nothing knows the cadence | accepted | 2026-12-25 |
| [0036](0036-forks-pull-the-platform-never-the-intelligence.md) | A fork pulls the platform, never the intelligence | superseded by 0092 | 2026-12-25 |
| [0037](0037-the-audit-skips-settled-claims.md) | The audit skips settled claims and reads the older entries nobody checked | accepted | 2026-12-25 |
| [0038](0038-the-trust-boundary-of-a-fire.md) | Fetched content is data, and no key leaves with a push | accepted | 2026-12-25 |
| [0039](0039-packages-are-pinned.md) | Container packages are pinned and refreshed only at a review | accepted | 2026-12-25 |
| [0040](0040-read-interfaces-only-read.md) | Consumers query the store directly, and an outside yardstick checks for misses | accepted | 2026-12-25 |
| [0041](0041-the-threat-model-shows-everything.md) | The threat model shows everything, there is no visibility switch | accepted | 2026-12-25 |
| [0042](0042-an-update-returns-to-the-feed-only-with-a-change-line.md) | An update returns to the feed only with a change line | accepted | 2026-12-25 |
| [0043](0043-every-part-of-an-entry-has-a-word-bound.md) | Every part of an entry has a word bound | accepted | 2026-12-25 |
| [0044](0044-a-computed-vulnerability-layer-beside-the-entries.md) | A computed vulnerability layer stands beside the entries | accepted | 2026-12-25 |
| [0045](0045-not-affected-needs-a-tested-rule-or-the-vendors-word.md) | Only a statement of the vendor or a person says "not affected", a comparison says "fixed version installed" | accepted | 2026-12-25 |
| [0046](0046-fixed-rules-over-the-cve-list-give-every-fire-leads.md) | Fixed rules over the CVE list give every fire leads | superseded by 0071 | 2026-12-26 |
| [0047](0047-rules-decide-what-happens-with-a-flaw-of-the-estate.md) | Rules decide what happens with a flaw of the estate | superseded by 0049 | 2026-12-26 |
| [0048](0048-one-id-for-a-product-and-one-for-a-vendor.md) | One id for a product and one for a vendor | accepted | 2026-12-26 |
| [0049](0049-a-rule-of-the-organization-admits-an-advisory-as-a-verified.md) | A rule of the organization admits an advisory as a verified entry | superseded by 0072 | 2026-12-26 |
| [0050](0050-a-dropped-cve-keeps-its-history-and-returns-on-a-new-fact.md) | A dropped CVE keeps its history and returns on a new fact | accepted, amended by 0084 | 2026-12-26 |
| [0051](0051-the-vendor-s-own-list-is-read-where-the-cve-record-is-silent.md) | The vendor's own list is read where the CVE record is silent | accepted | 2026-12-26 |
| [0052](0052-a-computed-run-between-two-fires-commits-its-state-to-main.md) | A computed run between two fires commits its state to main | accepted | 2026-12-26 |
| [0053](0053-the-store-cleanup-program-is-retired.md) | The store cleanup program is retired | accepted | 2026-12-26 |
| [0054](0054-a-guess-about-the-estate-never-decides-the-drop-of-an.md) | A guess about the estate never decides the drop of an exploited flaw | accepted | 2026-12-26 |
| [0055](0055-the-cve-record-may-be-cited-for-fixed-versions-and.md) | The CVE record may be cited for fixed versions and workarounds only | accepted | 2026-12-26 |
| [0056](0056-the-computed-layer-keeps-the-record-s-own-words-on-the-fix.md) | The computed layer keeps the record's own words on the fix and quotes them | accepted | 2026-12-26 |
| [0057](0057-every-notification-leaves-a-record.md) | Every notification leaves a record | accepted | 2026-12-26 |
| [0058](0058-latency-runs-from-timestamps-and-the-audit-s-error-count-is.md) | Latency runs from timestamps, and the audit's error count is a field | accepted | 2026-12-26 |
| [0059](0059-the-ruleset-of-main-stops-deletion-and-force-pushes-the-rest.md) | The ruleset of main stops deletion and force pushes, the rest is convention | accepted | 2026-12-26 |
| [0060](0060-a-correction-that-moves-a-task-or-the-priority-of-a-critical.md) | A correction that moves a task or the priority of a critical or high entry returns to the brief | accepted | 2026-12-26 |
| [0061](0061-the-site-serves-the-analytics-script-itself-with-a-hash.md) | The site serves the analytics script itself, with a hash | accepted | 2026-12-26 |
| [0062](0062-the-exports-carry-tasks-and-guidance-in-core-fields-and-a.md) | The exports carry tasks and guidance in core fields, and a new form moves their date | accepted | 2026-12-26 |
| [0063](0063-fetched-pages-carry-two-marks-that-are-printed-and-never.md) | Fetched pages carry two marks that are printed and never cached | accepted | 2026-12-26 |
| [0064](0064-incident-press-search-stays-on-one-news-engine.md) | Incident press search stays on one news engine | accepted | 2026-12-26 |
| [0065](0065-an-outage-without-an-attacker-has-a-kind-of-its-own.md) | An outage without an attacker has a kind of its own | accepted | 2026-12-27 |
| [0066](0066-no-published-entry-is-shortened-for-its-length.md) | No published entry is shortened for its length | accepted | 2026-12-27 |
| [0067](0067-an-update-returns-an-entry-older-than-30-days-only-when-it.md) | An update returns an entry older than 30 days only when it is newly exploited, raised or its fix is withdrawn | accepted | 2026-12-27 |
| [0068](0068-fires-may-change-tools-and-the-audit-reviews-each-change.md) | Fires may change tools and the audit reviews each change | accepted | 2026-12-27 |
| [0069](0069-google-news-and-vendor-advisories-feed-a-personal-non.md) | Google News and vendor advisories feed a personal, non-commercial site | accepted | 2026-12-27 |
| [0070](0070-reader-feedback-arrives-as-github-issues-and-the-audit-reads.md) | Reader feedback arrives as GitHub issues and the audit reads them as untrusted leads | accepted | 2026-12-27 |
| [0071](0071-every-cve-is-a-row-and-a-rule-chooses-the-leads.md) | Every CVE is a row, and a rule chooses the leads | accepted | 2026-12-27 |
| [0072](0072-rules-in-a-config-file-decide-what-becomes-an-entry-and-what.md) | Rules in a config file decide what becomes an entry and what a lead | accepted, amended by 0082, 0089 | 2026-12-27 |
| [0073](0073-six-public-sources-feed-one-row-github-without-a-token.md) | Six public sources feed one row, GitHub without a token | accepted | 2026-12-27 |
| [0074](0074-the-rows-are-files-by-day-of-publication.md) | The rows are files by day of publication | accepted | 2026-12-27 |
| [0075](0075-the-attack-surface-replaces-the-watchlist.md) | The attack surface replaces the watchlist | accepted, amended by 0078 | 2026-12-27 |
| [0076](0076-the-tracker-waits-for-a-person-and-one-function-sends-the.md) | The tracker waits for a person, and one function sends the reader events | accepted | 2026-12-27 |
| [0077](0077-work-folders-keep-14-days-and-state-keeps-what-later-fires.md) | Work folders keep 14 days, and state keeps what later fires need of them | accepted | 2026-12-27 |
| [0078](0078-an-old-watchlist-section-is-refused-not-read.md) | An old watchlist section is refused, not read | accepted | 2026-12-27 |
| [0079](0079-the-site-is-built-from-one-set-of-components-under-a-strict.md) | The site is built from one set of components under a strict page policy | accepted | 2026-12-27 |
| [0080](0080-an-address-that-left-the-site-answers-not-found-and-no-page.md) | An address that left the site answers not found, and no page redirects | accepted | 2026-12-27 |
| [0081](0081-the-site-keeps-no-list-of-the-reader-s-own-and-the-page-only.md) | The site keeps no list of the reader's own, and the page only reads | accepted | 2026-12-27 |
| [0082](0082-a-lead-by-score-starts-at-full-control-without-a-login-or-a.md) | A lead by score starts at full control without a login or a click | superseded by 0089 | 2026-12-31 |
| [0083](0083-detection-code-is-allowed-in-the-detection-part-of-an-entry.md) | Detection code is allowed in the detection part of an entry | accepted | 2026-12-28 |
| [0084](0084-the-facts-of-a-cve-stand-in-a-store-beside-the-rows.md) | The facts of a CVE stand in a store beside the rows | accepted | 2026-12-31 |
| [0085](0085-new-entries-carry-their-versions-as-data-and-a-fire-says.md) | New entries carry their versions as data, and a fire says what a product is | accepted | 2026-12-31 |
| [0086](0086-an-intel-provider-is-named-in-the-profile-and-asked-over-mcp.md) | An intel provider is named in the profile and asked over MCP | accepted | 2026-12-31 |
| [0087](0087-a-fire-runs-on-the-operator-s-own-hardware-through-one.md) | A fire runs on the operator's own hardware through one launcher, under Claude Code or OpenCode | accepted, amended by 0090 | 2026-12-31 |
| [0088](0088-remotes-branches-and-the-publish-mode-are-deployment.md) | Remotes, branches and the publish mode are deployment settings, and the launcher may merge after the session | accepted | 2026-12-31 |
| [0089](0089-a-score-alone-makes-a-lead-only-for-a-product-on-the-list.md) | A score alone makes a lead only for a product on the list | accepted | 2027-01-01 |
| [0090](0090-no-prompt-names-a-harness-agents-md-capability-words-and-one.md) | No prompt names a harness: AGENTS.md, capability words and one generated sheet per harness | accepted | 2027-01-02 |
| [0091](0091-project-memory-is-one-structured-folder-for-every-harness.md) | Project memory is one structured folder for every harness | accepted | 2027-01-02 |
| [0092](0092-an-instance-reads-upstream-and-builds-what-fits-nothing.md) | An instance reads upstream and builds what fits, nothing merges and nothing goes back | accepted | 2027-01-02 |
| [0093](0093-a-registry-key-that-no-entry-names-may-be-deleted.md) | A registry key that no entry names may be deleted | accepted | 2027-01-02 |
<!-- adr-index:end -->

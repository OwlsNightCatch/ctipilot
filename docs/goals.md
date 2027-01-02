# Goals

What ctipilot is for, for whom, and what it will not do. The reasons behind the design are in the [decision records](adr/README.md). The rules in force are in `AGENTS.md`, `prompts/` and [pipeline.md](pipeline.md).

## Purpose

ctipilot watches the public threat landscape for one organization, checks what it finds against the sources, and publishes each finding as knowledge that a defender or a triage agent can act on.

## Readers

Two kinds of reader rank equally ([0008](adr/0008-triage-ready-vendor-neutral-entries.md)):

- **People:** Tier 2/3 incident responders, threat hunters and detection engineers. They know ATT&CK and want facts without executive hedging.
- **Machines:** SOC and triage agents that match live alerts against entry metadata and behaviour descriptions.

## Goals

1. **Relevant.** Every entry matters to the constituency in `config/org-profile.yaml`. The threat model directs what a fire looks for ([0034](adr/0034-threat-model-directs-collection.md)).
2. **Complete where it counts.** No critical or high finding is missed. The rules of `config/vulnerability-rules.yaml` over the public CVE records give every fire due findings and leads, so that finding a flaw does not depend on news and vendor pages alone. Below that bar, quality wins over coverage.
3. **True.** Every claim is supported by a source that the reader can open. What is uncertain is shown as uncertain.
4. **Actionable.** An entry says who is exposed, what the behaviour looks like in telemetry, and which decision changes. It is short enough to decide from in a minute ([0043](adr/0043-every-part-of-an-entry-has-a-word-bound.md)).
5. **Early.** The time from the first public report to an entry is short. The operator sets the cadence, and the pipeline works at any cadence and fills gaps by itself ([0035](adr/0035-work-is-due-by-elapsed-time.md)).
6. **Current.** A finding has one entry that shows today's state and its history. It returns to the feed only when an update changes what a defender does ([0042](adr/0042-an-update-returns-to-the-feed-only-with-a-change-line.md)), or when a correction does so on a recent critical or high entry ([0060](adr/0060-a-correction-that-moves-a-task-or-the-priority-of-a-critical.md)).
7. **Adaptable.** An organization changes the focus in configuration, without editing prompts or code. An organization's own copy learns from the improvements made here and never receives this repository's intelligence: its audit reads this repository, builds what fits, and sends nothing back ([0092](adr/0092-an-instance-reads-upstream-and-builds-what-fits-nothing.md)).
8. **Learning at a bounded cost.** Each fire leaves its lessons, the audit decides them, and a change is measured before and after.

## Non-goals

- **An indicator feed.** Hashes, addresses and domains belong in a platform such as MISP ([0001](adr/0001-no-iocs.md)).
- **A tested rule set.** Entries describe behaviour. A Detection item may carry a rule or the commands of a manual check where its sources support one, checked for structure and never run on live data ([0083](adr/0083-detection-code-is-allowed-in-the-detection-part-of-an-entry.md)). Tuning and running it stay with the reader's team.
- **Volume.** No target and no ceiling. A run without entries is healthy ([0017](adr/0017-volume-follows-relevance.md)).
- **Security news in general.** An item that changes no defender's decision is left out.
- **Management reports and vanity metrics.** Counts of attacks or views do not appear.
- **Looking into an organization.** Nothing scans, probes or enumerates. Facts about an organization come from its own configuration ([0030](adr/0030-attack-surface-from-configuration-only.md)).

## Quality bars

- **Inclusion:** relevant to the constituency, and one of the four tests of PD-11 in `prompts/cti-run.md`.
- **Critical:** stop reading and act now. Rare because the bar is extreme ([0027](adr/0027-exploited-edge-flaws-are-critical.md)).
- **Actions:** only concrete work that starts now. An empty list is normal.
- **Rating:** exactly one per entry ([0010](adr/0010-exactly-one-rating-per-entry.md)).
- **ATT&CK:** only what the sources support, with active ids ([0009](adr/0009-attack-in-metadata-from-a-pinned-dataset.md)).
- **Warnings:** none left standing after an audit ([0013](adr/0013-mechanical-gate-and-zero-warnings.md)).

## Hard invariants

These may get cheaper or sharper, never weaker. Only the operator changes them. `AGENTS.md` § Self-evolution holds the binding list.

- Every run states openly that AI wrote the content, in its run record.
- No indicators of compromise ([0001](adr/0001-no-iocs.md)).
- Two independent sources, with two carve-outs ([0002](adr/0002-two-source-verification.md)).
- Output in English.
- Publishing only through a feature branch ([0003](adr/0003-feature-branch-and-auto-merge.md)).
- The mechanical gate exits 0 before a commit ([0013](adr/0013-mechanical-gate-and-zero-warnings.md)).
- An independent verifier checks every run ([0025](adr/0025-verifier-loop-with-double-clean.md)).
- One entry per finding, and no silent edit ([0016](adr/0016-one-entry-per-finding.md)).
- One entity registry ([0011](adr/0011-one-entity-registry-with-typed-relations.md)).
- Relevance decides, never a count ([0017](adr/0017-volume-follows-relevance.md)).
- A run record and a retrospective for every fire ([0023](adr/0023-a-retrospective-per-fire.md)).
- Memory is committed ([0004](adr/0004-memory-in-the-repository.md)).

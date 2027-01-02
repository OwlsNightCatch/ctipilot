# Project memory

What sessions learned and what the operator ordered, for every harness. This index is loaded into every main session. Open a note when its line names what you are about to do.

- A decision and its reasons go to `docs/adr/`. A rule every session needs goes to `AGENTS.md`, a rule of one phase to its prompt. A note keeps what stands nowhere else: a trap, a recipe, how to apply an order.
- Write a note with `python3 tools/memory.py new <name> "<when to open it>" --type feedback --area pipeline`. With `--operator` in place of `--area` it is an order or a fact of this deployment, which stays out of another organization's copy.
- After every change run `python3 tools/memory.py index` and commit `memory/`. Memory that does not reach the main branch did not happen.
- Remove a note, or a line of one, when it is recorded elsewhere or no longer holds.

This file is generated from the notes. Never edit it.

## Index

Orders and decisions of the operator (this deployment only):

- [Autonomous publishing of routine fixes](operator/auto-publish-routine-fixes.md): Open when a routine in-repo fix is ready to commit, when you wonder whether to ask before pushing, or when a push gets no merge run
- [The Broadcom listing recipe is allowed](operator/broadcom-listing-recipe.md): Open before changing or removing the broadcom recipe of tools/fetch_source.py, or when its request is denied or returns nothing
- [Settled: old entries stay labelled, the shipped attack surface stays empty](operator/legacy-and-attack-surface.md): Open before a report, retro suggestion or review proposes repairs of the old entries or names for the shipped attack surface
- [Working next to the migrated entries](operator/legacy-corpus.md): Open when linking an entry to one from the old brief migration, or when looking for duplicates among the old entries
- [Audits come first and stay inside the session limit](operator/operator-directive-2026-10-19-audit-budget.md): Open before running a quality audit in an interactive session, or before taking up other work while an audit is not yet live
- [Threat model records of the public example](operator/operator-directive-2026-12-25-threat-model.md): Open before an interactive session adds or changes a record under threat-model/ of the public repository
- [The order of 2027-01-01 on CVE leads: one reading is not confirmed](operator/operator-directive-2027-01-01-lead-rules.md): Open before building on the operator's order of 2027-01-01 about CVE leads, above all its word "searches"
- [The order of 2027-01-02: an instance reads upstream, and nothing goes back](operator/operator-directive-2027-01-02-upstream-review.md): Open before touching fork_sync, upstream_review or a rule for an instance: it only reads upstream, nothing merges, nothing goes back
- [Prompt text for Opus 5.6](operator/opus-5-6-prompting.md): Open before adding prompt text meant for Opus 5.6, and when a quality audit on Opus 5.6 judges how much its agents read
- [No real organization in this public repository](operator/public-repo-names-no-organization.md): Open before writing the name, the estate or the affiliation of a real organization into config, a README, a prompt or memory
- [Repository settings are the operator's](operator/repository-settings.md): Open before changing a setting of the GitHub repository, such as a ruleset, a permission or a security switch
- [What old run records do not say truly](operator/run-record-history.md): Open before reading run records older than late August 2026 for durations, end times or the models of the sub-agents
- [How the site should look, and what stays private from its analytics](operator/site-look-and-analytics.md): Open before changing how the site looks or reads, adding a page, or writing anything that draws on the site's visitor analytics
- [One usage limit for fires, audits and interactive sessions](operator/usage-limit-shared-budget.md): Open before heavy work in an interactive session, before scheduling a look at a fire, and when an audit's cost is judged

Pipeline and verification:

- [Changelog hygiene](changelog-hygiene.md): Open before writing or rewording a rule in a prompt, agent definition, AGENTS.md, doc, config comment or tool message
- [Composing entries](composition-lessons.md): Open before you compose or update an entry from recap posts, copied sentences, informal prose, domain names, status pages or a newer fact.
- [Constituency incidents with no stated behavior stay at the floor](constituency-incident-floor.md): Open before changing the empty techniques[] gate (_constituency_incident, incident-floor) or the incident floor of the intel prompt
- [Tuning the covered-story marks](covered-story-marks.md): Open before changing title_matcher in tools/coverage_lookup.py, which marks probe and news items as already covered
- [Reading vulnerability records](csaf-msrc-transcription.md): Open when you transcribe patch timing, scores, EPSS or an affected verdict from MSRC, Red Hat, OSV, EUVD or a CVE record.
- [Editing the entity registry](entity-registry-edits.md): Open before changing entities/registry.yaml by hand or by script, fixing a mistyped key, or adding a key to product records
- [KEV additions](kev-additions-read-the-cve-record.md): Open before you drop a KEV addition as borderline or as already covered.
- [Prompt style that works](prompt-style.md): Open before writing or rewriting a prompt under prompts/ or an agent definition under agents/
- [Pages that change after we cite them](revised-pages.md): Open when a cited page no longer says what an entry says, when you update an entry that cites living pages, or before you rely on a page date.
- [Verifier findings](verification-lessons.md): Open when you decide on verifier findings in a fire or an audit, to see which to check harder and how far to trust them.
- [A verification loop that does not converge](verifier-loop-convergence.md): Open when the verification loop does not converge, before adding passes or raising the cap
- [Judging the vulnerability rules and dropping leads](vulnerability-rules-and-leads.md): Open before changing a lead or entry rule or the product list, running the rule replay, or writing why a CVE lead was dropped

Sources and research:

- [Vendor pages and reads that mislead](source-fetch-blocks.md): Open when a vendor page reads without its decisive text, a status page or news date misleads, or before changing the PDF extractor
- [Settings of source records and their probes](source-records.md): Open before adding or changing a record in sources/sources.json, its health_cmd or content_scope, or when a source goes on answering but brings nothing

Operations:

- [Traps of a build session](build-session-traps.md): Open before an interactive build session that uses sub-agents, parallel branches, merges or browser tests
- [Classifier trips on spawns](classifier-trips-on-spawns.md): Open when a sub-agent spawn dies with a safeguards or refusal message, or before starting a recovery spawn
- [Compaction window of the fires](compaction-window.md): Open before changing a compaction window in .claude/settings.json, or to measure a cloud fire's calls and cost from outside its container
- [Two sessions on one tree, and runs that were overtaken](concurrent-sessions-and-overtaken-runs.md): Open when another session shares your working tree, when files seem to be gone, or when a later fire published while yours was running
- [Permission rules for files (Claude Code)](permission-rules-edit-covers-write.md): Open before adding or changing a file permission rule in the Claude Code settings
- [Writing state files](state-file-serialization.md): Open before writing a JSON file with a script or editing a file under state/ by hand

Site:

- [Design system](design-system.md): Open before changing a page, a component, a script or the stylesheet of the site
- [Analyst surfaces](site-analyst-surfaces.md): Open before changing the source change panel on /ops/
- [Landing page](site-landing-live-brief.md): Open before changing the layout of the landing page, adding a block above its findings, or bringing back a part the page once had
- [STIX export layer](stix-export-layer.md): Open before changing what the STIX or MISP exports say or how their ids are made, or when a pinned uuid vector test fails

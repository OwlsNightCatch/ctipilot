# Fix set E: prompts, agent definitions and memory

Read `work/platform-review-2026-12-25/common-impl.md` first. It carries the rules, working style and output contract that bind you. Then read `.claude/rules/prompt-editing.md`. Your report file is `impl/E.md`.

**Goal.** The prompt-side fixes of this review. The aim is fewer, clearer rules: where you add a sentence, look for the sentence it replaces. Every fire re-reads this text on every turn, and long lists of "never" rules make a model over-cautious. Write rules the way you would brief a capable colleague: say what to do and why, in plain prose.

**Your files.** `prompts/cti-run.md`, `prompts/quality-audit.md`, `prompts/verification.md`, `prompts/check-run-fixes.md`, `prompts/research-missions.md`, `prompts/entry-template.md`, `.claude/agents/cti-research.md`, `.claude/agents/cti-verification.md` (never inside an `ORG-PROFILE` managed block), `.claude/memory/*.md`, `.claude/rules/prompt-editing.md`, `docs/routines.md`, `docs/operating.md`. Not the version banners, not `prompts/CHANGELOG.md`, not `prompts/platform-review.md`, not `CLAUDE.md`.

**Wave 1, start now.** Evidence, line numbers and draft text are in the lane reports. Read the finding section per item. L4's drafts are in `scratch/L4/`.
1. Triage line (`lanes/L6.md` F1). `cti-verification.md:176` says an absent Triage line is never a defect, and the share of entries with one fell from about 38% to 12%. New rule in the composer's actionability contract and the verifier: a Detection line that leans on "unexpected", "unfamiliar" or "unusual" names the baseline that makes it so, or drops the word. A missing Triage line is a finding when the entry's own cited facts hold the discriminator. It stays omitted where the sources support none.
2. `immediate_action` (`L6` F4): at most 60 words and two sentences, and the Defender takeaway adds only what `actions[]` lacks. The gate warns on the cap (set C).
3. Routine incidents (`L6` F7): summary at most 50 words, the body does not repeat it, the takeaway speaks to peer defenders, not to the victim's customers.
4. `actions[]` (`L6` F6): an authority's general advice belongs in the takeaway, never in `actions[]`.
5. Relevance (`L6` F8): the verifier's relevance check asks for the entry's inclusion clause. No new composer rule.
6. Correction wording (`lanes/L4.md` finding 2): five places contradict each other. One sentence in `cti-run.md`, pointers elsewhere.
7. Stale memory (`L4` finding 4 and 10): fix or delete the named notes, cap `MEMORY.md` index lines.
8. `cti-run.md` low-risk cuts only (`L4` finding 5, the "low risk" list). Leave the medium-risk list alone.
9. `prompt-editing.md` (`L4` finding 6): a new rule names the text it replaces. One sentence.
10. Bare version tags (`L4` finding 7): strip tags such as "(v4.88)" from the five files the finding names where the tag carries no meaning for the agent. Keep the dated incident stories. Set C ships a lint in `tools/test_prompt_commands.py` switched off behind a constant: leave it off unless your strip is complete, and say in your report whether it can go on.
11. `cti-verification.md:83` (`L4` finding 8): move the audit-only paragraph out of the definition into the audit's spawn brief text in `quality-audit.md`. Leave the recipe catalogue in `cti-research.md` alone.
12. `verification.md:74-110` (`L4` finding 9): delete the duplicate, keep the `org-certs` block.
13. Smaller contradictions (`L4` finding 10) in your files: `cti-run.md:572` against `:827,852`, and `cti-research.md:131` against `:82`.
14. Research claim rows (`lanes/L2.md` finding 1): the `claims:` schema comment in `cti-research.md` gains the kinds detection, exposure, post-compromise check and interim mitigation, with one sentence on why (56 of 74 "missing responder fact" findings quoted passages no findings file carried).
15. Titles (`L2` finding 2, fix A): a vulnerability title names the weakness class, never the effect the source does not state.
16. `sourcing_note` (`L2` finding 3, `cti-run.md:402` against PD-5 at `:58`): null unless the sources disagree or a score's owner needs naming.
17. Record summary (`lanes/L1.md` finding 1): a changelog record's `summary` is its section's first sentence. Set C makes `entry_record.py add` derive it when no summary file is given. Say so in § Updating an existing entry in one sentence and delete what it replaces.
18. Supplier incidents (`lanes/L10.md` finding 4): one sentence in PD-11 (c). An incident at a supplier that serves public-sector bodies in the home region counts as touching the constituency even when no customer is named yet.
19. Audit retro handling (`lanes/L3.md` findings 4 and 5) in `quality-audit.md`: the audit decides every deferral older than 14 days (set C marks them in `retro.py digest --status deferred`), and a suggestion that repeats is judged on the defect counts since the last decision, not on "already the rule".
20. Audit watch list for item 16: first-pass modality findings per fire after this version (they were 18 on 12-24 and 10 on 12-25), the share of entries with a Triage line, and restating-field defect rates. One short paragraph.

**Measure.** Characters before and after per file (`wc -c`), and `python3 tools/test_prompt_commands.py` passing. Run `python3 tools/compose_prompts.py --check` at the end.

**Wave 2, later.** The commander will message you when sets A, B and C have reported, with the tool commands for scope exclusions, the threat map and a restating sheet. End your wave 1 report with the sections where that text will go, and keep your context for it.

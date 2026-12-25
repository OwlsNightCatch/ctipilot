from pathlib import Path
R = Path("/home/user/ctipilot")
buf = {}
def rep(f, a, b):
    t = buf.get(f) or (R/f).read_text(); assert t.count(a) == 1, (f, t.count(a), a[:80]); buf[f] = t.replace(a, b)
C="prompts/cti-run.md"; A="prompts/quality-audit.md"; RS=".claude/agents/cti-research.md"; V=".claude/agents/cti-verification.md"; M="prompts/research-missions.md"; O="docs/operating.md"; D="docs/routines.md"

# 1 scope, 2 map: PD-11
rep(C, "conference recaps, product launches, statistics without a defender takeaway.\n", """conference recaps, product launches, statistics without a defender takeaway.

    **Scope marks.** The profile may name technology the organization does not run. A `[scope? <rule>]` mark in a slice and a `SCOPE <rule-id>: …` line from `coverage_lookup.py check` say that an item names such a technology. The tool marks, you decide. A rule never applies to a critical item, to a high item whose exploitation is confirmed or suspected, to a supply-chain compromise that reaches a component the organization runs, or to a campaign by an actor that also targets the constituency. A drop that rests on a rule is logged as `borderline-drop: <title> — scope:<rule-id>, <what you checked for exploitation>. Reopen on <the fact>.`, so the audit can sample it.

    **The threat map** (`work/<run-id>/threat-map.md`) shows what the entry store says presses on this organization. It explains and ranks, and it works in one direction only: where you doubt whether an item is relevant and it matches a row, include it and name the row in the include reason. A match changes no severity, priority, verification or other gate. Never drop, shorten or lower an item because the map lacks it or ranks it low, and never cite the map in a drop reason (the gate warns): most actors that hit next were not on it.
""")
rep(C, "Every borderline drop gets its `borderline-drop:` line.\n", "Every borderline drop gets its `borderline-drop:` line, a drop for scope with its rule id (PD-11 § Scope marks).\n")
rep(C, "(or outside a slice record's longer `lookback_hours`)", "(or outside a longer lookback: a slice record's `lookback_hours`, or the date printed beside a name in the threat watch that closes `slice.S3.md`, the day that name was last searched)")
rep(C, "so what it published between sweeps was never in front of a fire)", "so what it published between sweeps was never in front of a fire, and a threat-watch name is searched in turns the same way)")
rep(C, "the revision watch at the end of S1, the home press sweep", "the revision watch at the end of S1, the threat watch at the end of S3, the home press sweep")
rep(C, "Read the printed plan (one line per domain, one for the watch), never the slice files.", "Read the printed plan (one line per domain, one for each watch) and the threat map digest it writes, `work/<run-id>/threat-map.md` (under ten lines, PD-11 says how to use it), never the slice files.")

# 3 sheet
rep(C, """**Two advisory lists print before the spawn.** `numbers not on the cited page`: cite each number to the page that states it, or cut it. `hedges a restating field drops`: carry the source's hedge into the title, headline, summary, action or registry summary. A sentence that states a different fact, or a page that writes the number another way, needs no change. The whole lists are `work/<run-id>/unplaced.iter<N>.txt` and `hedges.iter<N>.txt`.""",
"""**Before the first spawn, compare every restating field with its source once.** The first pass finds more defects in titles, headlines, summaries, actions and labelled lines than in the body, mostly a dropped hedge or a claim wider than the source's. Run `python3 tools/claim_ledger.py "$RUN_ID" --sheet > work/<run-id>/sheet.txt` before the first scope and `Read` the file: per entry it prints each such field over the source words closest to it. Fix every field that says more than its source (a lost "may", a bound or condition left out, one member's property given to the set) in one round, then re-run the full gate.

**One advisory list prints before the spawn.** `numbers not on the cited page` (whole in `work/<run-id>/unplaced.iter<N>.txt`): cite each number to the page that states it, or cut it. A page that writes the number another way needs no change.""")

# 5 updating
rep(C, "The record's `summary`, which the timeline row and the feed item show, is that section's first sentence: open the section with one that stands alone, and `add` takes it from there. An internal record", "The section's first sentence states the change itself (what is new, or what is right), not that a page was revised, and it stands alone: `add`, `apply` and `amend` take the record's `summary` from it, which the timeline row and the feed item show. An internal record")
rep(C, "(frontmatter or body), `--- summary` and, for a reader-facing record, `--- section`.", "(frontmatter or body), and last `--- section`, or `--- summary` for an internal record.")
rep(C, "(8) Restatements are written last: the round's record summaries (`entry_record.py amend --summary-file`), the registry summaries and the run record's per-entry note lines are written or refreshed after the round's last entry edit, each from the section and fields as they now read (`entry_record.py outline <id>` prints them), and a note states only what the entry says. On 2026-12-21 the confirmation pass found a note naming a date conflict the entry never carried and two record summaries stronger than their sections.",
"(8) Restatements are written last. After the round's last entry edit, `entry_record.py amend <id> --run-id \"$RUN_ID\"` takes the record summary from its section again, and you write the registry summaries and the run record's per-entry note lines from the section and fields as they now read (`entry_record.py outline <id>` prints them). A note states only what the entry says: on 2026-12-21 the confirmation pass found one naming a date conflict the entry never carried.")
# push now builds the site
rep(C, "It runs `retro.py check` and the full gate first:", "Give the call `timeout: 600000`: it builds the site beside the gate, which alone takes about two minutes. It runs `retro.py check`, the full gate and that build first:")

# research definition
rep(RS, "Doubt about relevance resolves toward drop, doubt about a relevant item's severity toward returning it.", "Doubt about relevance resolves toward drop, doubt about a relevant item's severity toward returning it. A `[scope? <rule>]` mark in your slice, or a `SCOPE <rule-id>: …` line from `coverage_lookup.py check`, says the item names technology the organization declares it does not run. It is a question: the note closing your slice lists what a rule never covers. Give a drop for scope the reason `scope:<rule-id>` in the ledger note, so the main agent can log it.")
rep(RS, "Essential records use `window_hours`.", "Essential records use `window_hours`. In the threat watch that closes `slice.S3.md`, the date printed beside a name is that name's lookback, so an older headline on it is not out of window.")
# verifier
rep(V, "\nThe file closes with `pages:`, every page your claims rest on, once:", "\nTo keep the file short, `entry` stands only on the first claim of each entry, and a passage already printed reads `<url> :: same passage as claim <id>`: read it at that claim.\n\nThe file closes with `pages:`, every page your claims rest on, once:")

# missions
rep(M, "The revision watch at the end of your slice answers it mechanically:", "The revision watch at the end of your slice, when it ran, answers it mechanically:")
rep(M, "about the actors, campaigns, malware and tools the brief carries most (the planner's active-threat press watch closing `slice.S3.md`)", "about the names on the organization's threat map (the threat watch closing `slice.S3.md`, where a date beside a name is its lookback)")
rep(M, "What changed in the obligations landscape", "Which high-profile events does Switzerland host in the next seven days (a summit, an international council, the WEF each January), and did BACS or the host canton publish a threat advisory for one? The advisory is the item, never the event alone. What changed in the obligations landscape")

# audit
rep(A, "decide every deferral it marks as due (older than 14 days):", "decide every deferral it marks `DECISION DUE` (older than 14 days):")
rep(A, "findings of the list's own class it missed), and every finding", "findings of the list's own class it missed), what the later passes found by the reason a claim was in their scope, and every finding")
rep(A, "A number that has not moved means the rule did not work: replace it, never add a second one beside it.\n", """A number that has not moved means the rule did not work: replace it, never add a second one beside it. The restating sheet (`cti-run.md` Phase 5.7) is a five-fire trial: if the restating fields' rate is still above 10% after five fires with the sheet, take the sheet out of the prompt.

17. **Threat map.** The map ranks what the entry store says presses on the organization, and only this audit writes its state. Run `python3 tools/threat_map.py review` (default: since the last snapshot) and answer two questions in the report from its lists and the window's home incidents: which assumption of the map was wrong, and what did we miss and why. The KEV comparison is an outside check and no target, because KEV is US-driven. Three kinds of fix follow. A product class the map lacks gets its term in `site/product_classes.yaml`. A threat the store cannot show yet is pinned, `python3 tools/threat_map.py pin <actor|technique|vector|product_class> <key> --reason "<why, with a URL or entry id>" --until YYYY-MM-DD --run-id "$RUN_ID"`, at most five pins at a time. A pin whose reason is gone is taken out with `unpin <kind> <key> --run-id "$RUN_ID"`. Then run `python3 tools/threat_map.py snapshot --run-id "$RUN_ID"` last, because it drops expired pins and the next audit measures from it. **Exit rule:** after four audits, if neither the off-map share nor the threat watch's yield (watch headlines in the fires' `slice.S3.md` that became an entry or a record) has improved, propose in § Recommendations to take the digest out of the prompts.

18. **Scope drops.** `python3 tools/scope_rules.py check` lists the profile's scope rules. With no rule, this item is done. Otherwise sample the week's `borderline-drop:` lines that carry `scope:<rule-id>`, every one that names an exploited or high item first, and test each against the limits in `cti-run.md` PD-11 § Scope marks. A drop that should have shipped is a miss of Phase 2 and a reason to narrow the rule. A rule the tool marks expired or due for review is one operator recommendation, because the organization alone knows what it runs.
""")

rep("README.md", "for the full checklist and the `verification` frontmatter enum", "for the sourcing rules and the `verification` frontmatter enum")

# docs
rep(O, "3a. **Retired routines**", "   `fire_review.py` also prints what the later verifier passes found, by the reason a claim was in their scope, and names the fires it left out for lack of a remediation file.\n3a. **Retired routines**")
rep(O, "**Closed-source feeds:** point your", """**Scope exclusions and attack surface.** `scope_exclusions` names technology the organization does not run, `attack_surface` what it does run. Both ship empty. A scope rule marks an item for the agent, it never drops one by itself, and it never covers a critical item or a high one that is exploited. After an edit, compose as above and test the rules:

- `python3 tools/scope_rules.py check` validates both blocks and lists every rule, expired ones included.
- `python3 tools/scope_rules.py match "<product>"` says which rule covers a product.
- `python3 tools/scope_rules.py replay --since YYYY-MM-DD` shows what the rules would have marked in past fires.

The weekly audit samples the drops made under a rule and recommends a review when one is due.

**Closed-source feeds:** point your""")
rep(O, "## Updating the MITRE ATT&CK pin\n", """## The threat map

The map ranks the actors, techniques, access vectors and product classes that the entry store says press on this organization. Agents use it to raise attention, never to drop an item. Each fire's `plan_sweep.py` writes the digest to `work/<run-id>/threat-map.md`. The weekly audit reviews it, pins expected threats and freezes a snapshot in `state/threat_map.json`.

- `python3 tools/threat_map.py digest` prints what a fire reads.
- `python3 tools/threat_map.py names` prints the names the headline watch searches, each with its reason.
- `python3 tools/threat_map.py review --since YYYY-MM-DD` compares the map with what then hit.

Leave `snapshot`, `pin` and `unpin` to the audit: they change its baseline.

---

## Updating the MITRE ATT&CK pin
""")
rep(O, "- **Measured cost per fire (v4.45).**", """- **What a fire checks before it publishes.** `publish_run.py push` builds the site beside the gate (about two minutes). A failing build stops the push with exit 1 and its warnings stop it with exit 4, nothing committed in either case. Before the first verifier pass the fire reads `python3 tools/claim_ledger.py <run-id> --sheet`, which prints every title, headline, summary, action and labelled line over the source words closest to it. The sheet is a five-fire trial that the audit judges. `entry_record.py add`, `apply` and `amend` take a reader-facing record's summary from its section's first sentence, so only an internal record needs one.
- **Measured cost per fire (v4.45).**""")
rep(D, "previous audit's watch items, an effectiveness check on its shipped fixes, and the ATT&CK-pin\nfreshness check (`tools/attack_data.py --check`).", "previous audit's watch items, an effectiveness check on its shipped fixes, the threat map review and\nsnapshot (`tools/threat_map.py`), a sample of the drops made under a scope rule\n(`tools/scope_rules.py`), and the ATT&CK-pin freshness check (`tools/attack_data.py --check`).")
for f, t in buf.items(): (R/f).write_text(t)

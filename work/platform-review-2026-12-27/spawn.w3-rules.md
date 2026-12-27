# Lane w3-rules: what becomes an entry and what becomes a lead is a rule in the config (operator decision D23)

Read `spawn.common.md` first (rules, the scratch rule, return format). Then `decisions.md` D17, D19, D22 and D23 (the operator's words: D23 replaces the marks of the earlier three), amendment 1c at the head of `contracts.md`, `lanes/w3-c.md` (the list and the two rules as built), `lanes/w3-a.md` (the stream core that calls them), `lanes/w3-fix.md` (the last changes to the same files), and the comments of `vulnerability_layer` in `config/org-profile.yaml` (the rule language the profile already has: `outcome: word + word`, read by `compose_prompts.layer_rule`, judged by `tools/vuln_rules.py` `holds` and `decide`).

**Your files:** `tools/vuln_known.py`, `tools/vuln_rules.py`, `tools/vuln_stream.py`, `tools/vuln_rows.py`, `tools/vuln.py`, `tools/vuln_engine.py`, `tools/compose_prompts.py` (only the parser and defaults of the layer's rules), their tests and fixtures, `config/well-known-products.yaml`, the new `config/vulnerability-rules.yaml`, `config/fork-manifest.yaml`, the comments of `vulnerability_layer` in `config/org-profile.yaml`. Another lane rewrites the watchlist out of the profile and the prompts at the same time: it owns the rest of `config/org-profile.yaml` and `tools/compose_prompts.py`. Edit your parts of those two files with small, exact replacements, and re-read before each edit. NOT yours: `prompts/`, `docs/`, `site/`, `.claude/agents/`, `CLAUDE.md`. A text lane follows you and writes those from your lane report, so the report must be complete.

**Skills you must invoke and name in your return:** `engineering:system-design` (the file's schema, before you code), `engineering:testing-strategy`, `engineering:debug` on any failing test.

## The operator's words, in short

Rules for what becomes an entry and what becomes a lead are a configurable query in the config: over CVSS, exploitation, products, the attack surface, and how new a flaw is ("if it is older than 90 days we would expect to be patched"). Several rules, like OpenCVE, each leading to an action. Nothing of it hardcoded in a script. No special treatment for any product (SharePoint included). Clearly documented, with the possible actions, so that further actions can be added later.

## Design (the commander's, adjust the detail to the code and say where you did)

**One file, `config/vulnerability-rules.yaml`,** read by one loader. It holds:

```yaml
schema: 1
limits:              # what one fire is shown
  due_per_fire: 8
  leads_per_fire: 30
rules:
  - name: exploited-in-a-well-known-product
    when: "known-product + exploited + age <= 90 + not group = vendor-run + not no-action"
    then: entry
  - name: severe-in-a-well-known-product
    when: "known-product + cvss >= 9.0 + not group = vendor-run + not no-action"
    then: lead
  - name: exploited-anywhere
    when: "exploited"
    then: lead
  - name: public-exploit-for-a-well-known-product
    when: "known-product + poc"
    then: lead
  - name: severe-over-the-network-without-a-login
    when: "cvss >= 9.0 + network + no-privileges"
    then: lead
  - name: came-back
    when: "returned"
    then: lead
  # rules over the organization's own attack surface (they hold nothing until the profile names a product)
  - name: ...
```

- **The shipped rules say what D22 decided and nothing else:** an exploited flaw in a well-known product, at most 90 days after its publication, gets an entry. Everything else severe is a lead. The lead rules are today's `LEAD_CLAUSES`, one rule each. The profile's default rules (`compose_prompts.LAYER_RULES_DEFAULT` and the `urgent` default) move into the same file as rules that name the attack surface. No default stands in a script: a missing or empty rules file is an error of `vuln.py check` and makes no entry and no lead by rule (it does not fall back to hidden defaults).
- **`when`** is the profile's rule language, widened to every row: words joined with ` + `, each also with `not ` in front. Words: `cvss >= N` (also `>`, `<=`, `<`), `epss >= N`, `exploited`, `kev`, `poc`, `network`, `no-privileges`, `no-user`, `automatable`, `total`, `age <= N` (days since the CVE was published), `exploited-age <= N` (days since exploitation was first reported, unknown when the row holds no such day), `known-product` (the row's product is in any group of the product list except the group `vendor-run`), `group = <key>`, `vendor = <slug>`, `product = <slug>`, `no-action`, `returned`, and for the organization's own products `surface` (the CVE names a component of `attack_surface`), `affected`, `cannot-tell`, `open`, `exposed`, `high-criticality`, `self-updating`. A word whose value nobody knows is false, and `not` of it is false as well (as `holds` does today). Keep one table in the code that maps each word to how it is read from a row, with one line of plain text per word: the documentation and `vuln.py rules` print that table, so it cannot drift.
- **`then`** is the action. Today: `entry` (the next fire publishes an entry without triage: an agent researches and composes it, and it is verified like every entry), `lead` (a pointer that the next fire's research agent judges by the relevance gate), `ignore` (never a lead by a weaker rule, and it never hides an exploited flaw). The strongest action of all rules that hold wins (`entry`, then `lead`, then `ignore`), and the row records the NAME of the rule that won. The profile's old outcome words `advisory` and `analyse` are read as `entry` and `lead` for rules that name the attack surface, with their present meaning for the computed advisories (`tools/vuln_rules.py` `decide`: an advisory says the version is affected, a row that cannot tell goes to `lead`). Keep one table of actions in the code (name, what it does, which function carries it out), so that a further action is one row and one function: say in your report exactly what a developer adds.
- **`config/well-known-products.yaml` holds only named groups of products.** The key `admits` goes, on families and on lines. `vendor_run` becomes the group `vendor-run`, and the self-updating products (browsers, Microsoft 365 Apps, Apple's systems, the mobile Office apps) form a group `self-updating` a rule can name. No rule names it in the shipped file: D22 already asks for exploitation everywhere. A product may be in several groups. No product has a treatment of its own.
- **`vulnerability_layer.rules` and `urgent` in the profile:** the keys stay readable for an instance that filled them (they are added to the rules of the file, with one warning that names the file as the place), their comments say that rules live in `config/vulnerability-rules.yaml`, and the shipped values stay empty.
- **No rule, threshold or product name in a script:** `NINE`, `ENTRY_RULE_ON`, `ADMITS`, `LEAD_CLAUSES`, `entry_rule`, `lead_rule`, `texts`, `LEAD_TEXT`, `ENTRY_TEXT`, `LAYER_RULES_DEFAULT` and the caps of 8 and 30 go or become readers of the file. The texts the site prints come from the file: each rule's name, its `when` put into plain words from the word table, and its action. Keep `LEAD_TEXT` and `ENTRY_TEXT` as functions of the loaded rules if the site imports them (`grep -rn "LEAD_TEXT\|ENTRY_TEXT\|entry_rule\|lead_rule\|ENTRY_RULE_ON" site tools`), and list every importer you had to change or that the text lane must change.
- **Commands:** `python3 tools/vuln.py rules` prints the rules as read, the word table and the actions. `python3 tools/vuln.py check` refuses an unknown word, group, action or a rule without a name, and names the line. `python3 tools/vuln.py replay --days N [--rules <file>] [--list <file>]` runs a changed file before it ships. `status <CVE>` and `explain <CVE>` name the rule that decided. A due finding and a lead carry the rule's name where they carried `exploited`, `score` or a clause name (the block `rule_admission` in an entry holds it: check `site/content_model.py` `RULE_ADMISSION_KEYS` and the gate's check `rule-admissions` accept a free rule name, and say what the gate owner must change).
- **The seed admits nothing** (D22): no change, but a test holds it.
- **`config/fork-manifest.yaml`:** the new file flows to an instance, and an instance may change it. Follow how `config/well-known-products.yaml` is listed.

## Look at one thing in the replay

On 2026-12-16 fourteen findings of old flaws (CVE years 2022 to 2025) come due in one day as "exploited". Find out from the rows which source marked them and with which day. With `age <= 90` they are leads, not entries. Say what you found, and whether `exploited-age` reads a sound day for them.

## Checks

Keys blanked, no `GITHUB_TOKEN` or `GH_TOKEN`: `python3 tools/test_vuln_known.py`, `test_vuln.py`, `test_vuln_rows.py`, `test_vuln_feeds.py`, `test_check_run.py`, `test_merge_state.py`, `test_findings_close.py`, `test_run_record.py`, `test_filled_profile.py`, `test_fork_sync.py`, `test_prompt_commands.py`, `python3 tools/compose_prompts.py --check`, `python3 tools/vuln.py check`, `python3 site/test_cve_pages.py`, `python3 site/test_build.py`. Tests that must exist: each word once true and once false on a row, `not`, an unknown value, the strongest action winning, a rules file with an unknown word refused with its line, a missing file making no entry, the shipped file giving an entry for an exploited flaw 30 days old in a well-known product and a lead for the same flaw 120 days old, a 9.8 not exploited in any well-known product (SharePoint Server included) giving a lead, a vendor-run service and a `no-action` record never an entry, a changed file (`age <= 30`, or `then: entry` on a score) changing the outcome with no code change.

`python3 tools/vuln.py replay --days 30` and `--end 2026-11-27` (hosts: `www.cisa.gov`, `raw.githubusercontent.com`, `epss.empiricalsecurity.com`, `euvd.enisa.europa.eu`, `euvdservices.enisa.europa.eu`, `api.msrc.microsoft.com`, `api.github.com`, with `SSL_CERT_FILE=/etc/ssl/cert.pem`): findings, distinct findings, new entries and leads a day for both windows. The commander's replay of "exploited only" without the age bound gave 34 findings and 7 new entries in the later window: say what the age bound takes off.

## Return

At most 25 lines: the file's schema as built, the word table, the actions and how one is added, where you left the commander's design and why, the replay numbers, what you found on 2026-12-16, every importer and every sentence outside your files that is now wrong (file and line), what the gate and the site must change. Confidence. Skills used.

## Added by the commander after the fix lane and the watchlist lane returned

- Both lanes are done and nobody else edits the tree now. `config/org-profile.yaml` has no `watchlist` section any more, and `tools/compose_prompts.py` composes the attack surface (`lanes/w3-watch.md`). The whole of both files is yours for this change.
- `lanes/w3-fix.md` names one open line: `tools/merge_state.py` `join_sources` loses the older side's `cursor.unread`. Apply it with a test in `tools/test_merge_state.py`.
- The fix lane added the disposition `rule-no-longer-met` (a waiting finding that no longer meets the rule ends, and goes on as a lead when a lead rule holds). Under rules from a file this is the normal case after an operator changes a rule or a flaw passes the age bound: keep it, test it with `age <= 90` (a finding that waits past day 90 ends), and name the rule in the event.
- The fix lane's backlog file `seed-backlog.md` counted under the marks. Do not rewrite it. Give the count under the shipped rules in your return instead.
- The seed must be run again after you (the commander does it, with `state/cves/` removed first). Say in your return whether anything in the rows' format changed, and whether a row stores a rule's outcome (it must not: status is computed).

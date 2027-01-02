# Brief: bring tests, docs and the decision record in line with the new lead rules

Repo `/Users/galdor/Local/ctipilot`, branch `claude/keen-otter-v3q9` (stay on it).
Do not commit, push, stash, reset or switch branches. Run no command that writes
pipeline state (`vuln.py stream`, `watch`, `update`, `seed`). Scratch goes into one
folder from `mktemp -d "$TMPDIR/ctipilot-XXXXXX"`. Git cannot replace files under
`.claude/agents/`, and you do not need to touch them.

## What was decided, and is already in the working tree

The operator's order of 2027-01-01, verbatim: "Ensure that the CVE watch leads and
searches only highlight relevant CVEs, check that these are relevant and maybe
tighten the rules and loose them for known products or attack surface. Ensure this
is all in config."

`config/vulnerability-rules.yaml` and `config/well-known-products.yaml` are changed
(read `git diff -- config`), and `tools/fixtures/vulnerability-rules.yaml` is a copy
of the new rules. **Do not change what the rules or the list say.** If you think a
rule is wrong, say so in your report.

- Removed: `most-severe-over-the-network-without-a-login-or-a-click` (a score alone
  made a lead in any product).
- New leads: `high-over-the-network-in-a-well-known-product`
  (`known-product + cvss >= 7.0 + network + not group = vendor-run + not no-action`)
  and `most-severe-and-likely-exploited`
  (`cvss >= 9.3 + network + no-privileges + no-user + epss >= 0.05`, any product).
- Own products: `own-exposed-and-severe` (9.0) became `own-exposed-and-high`
  (`open + exposed + cvss >= 7.0`), `own-severe-automatable-with-full-control`
  became `own-severe` (`open + cvss >= 9.0`), `own-exposed-with-a-public-exploit`
  became `own-with-a-public-exploit` (`open + poc`). Entry rules and the ignore
  rule are unchanged.
- The list gains Oracle Managed File Transfer, Oracle Internet Directory, Oracle
  Forms, Evidian Web Access Manager, authentik, SOGo, Pexip Infinity and OTRS.

## The evidence (replay of 2026-12-02 to 2027-01-01, one fire a day)

Measured with `python3 tools/vuln.py replay --days 30` and a wrapper that kept every
lead, against the CVEs of the store's entries. The GitHub advisory feed could not be
read in either run (call limit), so both lack about 2 leads.

| | Rules before | Rules now |
|---|---|---|
| Leads a day | 24.4 (733) | 10.1 (302) |
| Most that wait with 30 a fire, and at the end | 51, 19 | 14, 0 |
| Leads one of whose CVEs has an entry in the store | 86 (12%) | 87 (29%) |
| CVEs of entries that a lead names | 108 | 135 |
| of them in a high or critical entry | 66 | 90 |
| Entries by rule | 40 CVEs in 26 findings | the same |

By rule, now: `severe-in-a-well-known-product` 93 leads, 43 with an entry (46%);
`high-over-the-network-in-a-well-known-product` 148, 19 (13%), 16 of them high or
critical; `exploited-anywhere` 34, 18 (53%); `most-severe-and-likely-exploited` 18,
6 (33%); `public-exploit-for-a-well-known-product` 9, 1.

The removed rule: 630 of 733 leads. 578 of them named a flaw that no other rule
raised, and 23 of those (4%) have an entry, 10 in a high or critical one. What the
store's fires did with the leads of this rule and its predecessor
(`state/cve_history.jsonl`): 111 dropped at the gate, 65 ended when the bar moved to
9.3, 4 duplicates, 1 admitted (it was exploited).

Other conditions tried on the removed rule, same window: with `automatable + total`
22.8 leads a day; with `poc` 144 leads and 4 with an entry (3%); with
`epss >= 0.05` 29 leads and 14 with an entry (48%, kept as the new rule, which gives
18 once the listed products go to their own rules). The replay knows only today's
EPSS values, so the new rule's count is an upper estimate of its precision.

Looser bars for listed products: `cvss >= 8.0 + network + no-privileges` 61 leads,
6 with an entry; `cvss >= 7.0 + network` 142 to 148 leads, 18 to 19 with an entry,
15 to 16 high or critical that no rule named before (chosen).

What is given up: 15 CVEs of entries that a lead named before and none names now.
Two are in high entries (LibVNCServer, YOOtheme Pro for Joomla), the rest in notable
ones (XWiki, vBulletin, Xen Orchestra, Hitachi HCP, DrayTek Vigor, Chef Infra
Server, LemonLDAP::NG). OTRS shows as lost in the window only because its CVE is
older than the window: the list matches it.

## Your work

1. **Tests.** `tools/test_vuln.py`, `tools/test_vuln_known.py`,
   `tools/test_vuln_rows.py` fail in about twenty places (run them first). Most use
   the removed rule as the plain way to make a lead in an unlisted product. Bring
   each in line with the new rules and keep what it proves: where a test needs "a
   lead that is not exploited in an unlisted product", give its record an EPSS value
   (or use what the test helpers offer), and where it needs "a lead by score", use a
   listed product. A test whose statement is now false (for example "a score alone
   is a lead in every product") is rewritten to the new statement (a score alone is
   no lead in an unlisted product, a listed one gets a lead from 7.0 over the
   network and from 9.0 at all), never deleted. Do not weaken an assertion to make
   it pass. `tools/test_vuln_rows.py` also counts the rules ("14 in
   config/vulnerability-rules.yaml": now 15, 3 entry, 1 ignore, 11 lead).
2. **The list test.** `test_the_shipped_list` wants every vendor of the list in
   `config/product-names.yaml` or in a record seen: read the test and give the new
   vendors what it asks for, in the form the file already uses (Alinto, Evidian,
   Pexip, goauthentik, and OTRS in its two spellings "EasyVista-OTRS GmbH (former
   OTRS AG)" and "OTRS AG"). `test_no_rule_threshold_or_product_stands_in_a_script`
   finds the list's word `infinity` in `site/cve_stream.py` (the number, not the
   product): read how the test treats such a collision for other short names and
   solve it the same way, in the list or in the test's own allowance, not by
   changing `site/cve_stream.py`. Check with `vuln_known.load_list().match(vendor,
   product)` that each of the eight products still matches the names in the
   records: ("Pexip", "Infinity"), ("Alinto", "SOGo"), ("goauthentik", "authentik"),
   ("Evidian", "Web Access Manager"), ("EasyVista-OTRS GmbH (former OTRS AG)",
   "OTRS"), ("Oracle", "Oracle Internet Directory"), ("Oracle", "Oracle Forms"),
   ("Oracle", "Oracle Managed File Transfer").
3. **Docs.** `docs/vulnerability-rules.md`, `docs/vulnerability-layer.md`,
   `docs/operating.md` name the removed and the renamed rules (`git grep` the old
   names outside `work/`, `runs/`, `retros/`, `state/`, `entries/`, `docs/adr/` and
   `docs/audits/`). Bring every place in line, with the numbers above where the
   text gives numbers. Also the header comment of the two config files if a
   sentence there is no longer true.
4. **Decision record.** `docs/adr/0082-…` decided the bar of 9.3 for the score rule
   yesterday and rejected "a well-known product as a condition" because "alone it
   would hide every product that is missing on the list". This change takes that
   road with new evidence (the table above), so it needs a record:
   `python3 tools/adr.py new "<title>" --supersedes 0082`, in the form of 0082 and
   0072 (read both). Deciders: the operator (the order above, verbatim) and the
   interactive session of 2027-01-01 that measured and chose the rules. It states
   the decision, the evidence, what is given up (the list above, and that an
   unlisted product now gets a lead only when its flaw is exploited, likely to be,
   or found by a fire's research), the alternatives rejected with their numbers,
   and when to reopen (a high or critical entry on an unlisted product whose flaw
   no rule named and that research found late: then the product goes on the list;
   or the new 7.0 rule fills the queue). It also records the list additions and
   why these eight: each had an unauthenticated flaw of 9.3 or more in the window
   that ended in a high entry, and all are server products an organization runs
   itself. Say too that a product on the list also falls under the entry rule
   (exploited, at most 90 days old). 0082 gets its status line changed as
   `adr.py` does it, nothing else. Then `python3 tools/adr.py index` and `check`.
   No prompt changes, so no banner and no `prompts/CHANGELOG.md` entry, as in the
   commit `078f00af8` that made 0082 (look at it for the form).
5. **Waiting leads.** Say in the record what happens to the about 150 leads that
   wait under the removed rules at the next read (read `tools/vuln_stream.py` for
   how a lead ends when its rule is gone; the history has 65 such drops with the
   reason `rule-no-longer-met`), and confirm it with an existing or a new test.

## Commands that must pass

```
python3 tools/test_vuln.py; python3 tools/test_vuln_known.py; python3 tools/test_vuln_rows.py
python3 tools/test_vuln_feeds.py; python3 tools/test_filled_profile.py; python3 tools/test_fork_sync.py
python3 site/test_cve_pages.py; python3 tools/test_prompt_commands.py
python3 tools/vuln.py check; python3 tools/vuln.py rules
python3 tools/adr.py check
python3 tools/check_run.py --all        # one warning on the audit run 2026-12-27T1406Z is main's own
git status --short -- state entries runs retros entities     # prints nothing
```

Style of this repo: plain words, no em dash in any text a reader sees, no
commercial tool named as a tool.

## Report

Write `work/lead-rules-2027-01-01/done.lead-rules.md`: what you changed per file,
each test you rewrote with its old and new statement, anything you could not keep,
and the last line of each command. Return at most 200 words.

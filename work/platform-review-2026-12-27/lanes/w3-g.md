# Lane w3-g: the vulnerability stream, set G docs

Built on v4.165 for v4.166 against contracts § 9 and § 11, amendments 1 and 1a, decisions D1, D17 and D19, and the code as sets A to D built it.

## Files

- New: `docs/adr/0071` (rows and leads, supersedes 0046), `0072` (entry rule and the profile's rules, supersedes 0049), `0073` (six sources), `0074` (files by day). All accepted.
- Changed: `docs/adr/README.md` (index), the status line of 0046 and of 0049 and nothing else in them, `docs/pipeline.md`, `docs/vulnerability-layer.md`, `docs/architecture.md`, `docs/operating.md`, `docs/operator-patches.md`, `docs/private-deployment.md`, `README.md`, `site/README.md`.

## Tests

- `python3 tools/adr.py check`: 74 records, 0 problems. `tools/test_adr.py`: 12 of 12. `tools/test_prompt_commands.py`: 8/8.
- Every relative link and anchor in the edited documents resolves (scratch script, deleted).
- Site build in a scratch copy with HEAD's site code plus set D's `content_model.py` and these documents: built, no warning. The new page of set F was not part of it.
- No link to 0046 or 0049 is left outside `docs/adr/`, `docs/audits/` and `work/`, except `CLAUDE.md` line 63, which the commander changes.
- Not run: `check_run.py --all`, `site/test_build.py`.

## Where the text follows the code and not the contract

1. The marks are `entry` and `exploited` (D17, D19), not `entry` and `lead`.
2. A due finding also ends as `scope` or `withdrawn`, set by the tool.
3. The history has the event `admitted` and ids of the form `GHSA-…`.
4. `data/cve-history.json` and `triage.state` in `data/cves.json` keep the state `named`. The page and `vuln.py status` say `tracked`. `docs/pipeline.md` says so.
5. `rule_admission` gives an update on an entry older than 30 days no right to a change line of kind `action`, unlike `rule_advisory`. That is how `tools/entry_record.py` line 277 works. An exploited flaw has its own required line.

## Written ahead of set F

These statements follow contracts § 8. Set F's unfinished `site/cve_stream.py` agrees on the module, `data/vulns/` and the deprecated file. The finished page was not compared: the filters in the address, the files under `data/vulns/`, the deprecated `data/cve-stream.json`, both redirects, `site/cve_stream.py` as the module of the page. Places: `site/README.md`, `docs/architecture.md` (the site), `docs/vulnerability-layer.md` "On the site", `docs/operating.md`, `README.md`.

## Settled by the commander after the first return

- The product list is the operator's. The audit corrects only a spelling. Record 0072, `docs/vulnerability-layer.md` and `docs/operating.md` say so.
- GitHub is read by the watch only, because the proxy of the cloud container blocks it by policy. Record 0073, the layer guide, `docs/operating.md` and item 8 of `docs/operator-patches.md` say so. Item 8 holds the diff for `cve-watch.yml` (`git apply --check` passes).
- `docs/customization.md` has its row for the product list, `site/README.md` its line for `vulns.js`.
- These texts describe set B's token header and the words "not reachable from this place". Neither was in `tools/vuln_feeds.py` or `tools/vuln_stream.py` when this was written.

## Skills

`engineering:documentation`, `engineering:architecture`. The repository's record format won over the skill's template.

**Confidence:** high on records, commands, data model and numbers. Medium on the statements about the page.

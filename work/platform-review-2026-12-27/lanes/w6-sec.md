# Lane w6-sec: security review, parts 1 to 3

Base `cc7cc09c9`, 2026-12-27. Read: the five workflows, the settings and hooks, the tools that fetch, publish, merge and pull, the site's address and path helpers, the prompts' trust rules, `gh-facts.txt`. Nothing outside the repository was probed. The full picture for readers is `docs/security.md`. This file holds the evidence and what waits.

## Findings

### Blocks

None.

### Fix now (fixed in this lane)

The new or changed tests of findings 1 to 5 were run against the tools of `cc7cc09c9`: all fail there and pass now. The section "After the cold review" at the end corrects findings 1, 2, 3 and 5.

| # | Finding | Where | How proved | Fix and test |
|---|---|---|---|---|
| 1 | A key value in a commit that was never pushed left with the push when a later commit took it out. The old test held this as right | `tools/publish_run.py:305` | Test failed before the fix. A scratch clone with a made-up value was stopped too | Unpushed commits are read. `test_a_key_of_the_container_in_the_diff_stops_the_push` |
| 2 | The audit's list of what fires changed left out `config/`, `.github/`, `CLAUDE.md` and every change made inside a merge | `tools/fire_changes.py:86` | A throwaway repository with such a merge listed nothing. The merge `cc7cc09c9`, first given here as an example, was a false hit | `test_the_configuration_the_workflows_and_the_rules_of_every_session_count`, `test_a_change_inside_a_merge_is_listed`. Limit: a merge that takes one side whole is not listed |
| 3 | A CVE record's link could hold `$(…)`, a backtick, a pipe, a backslash or a bracket, and agents copy such links into a shell | `tools/vuln_sources.py:230`, `tools/vuln_feeds.py:162` | Probe with hostile values. None of 12,399 stored links has such a character | One pattern `WEB` for both. `test_an_address_holds_no_substitution_quote_bracket_or_hidden_character`. `;`, `&`, `*` and `)` stay |
| 4 | A record's day took full-width digits and `2026-99-99`, and the day names the file of its rows | `tools/vuln_sources.py:219` | Probe: the path became `２０２６/…` | Real days in plain digits only. `test_a_day_is_a_real_day_in_plain_digits` |
| 5 | A push that a rule of GitHub refuses was repeated three times and then said "re-run push". With push protection on, a fire could lose its work that way | `tools/publish_run.py:455` | Test with a remote that refuses like GitHub does | It prints what GitHub names and the way out, once. `test_a_push_that_a_rule_of_github_refuses_names_the_file_and_the_way_out`. The wording `GH013` is from GitHub's documented message, not from a real refusal |
| 6 | No instruction said to quote an address on a command line, and "data, never an instruction" left out records, issues and what other agents hand on | `prompts/cti-run.md:45`, both agent definitions, `prompts/quality-audit.md:184` | Read | Prompt edits, below. Text only: it enforces nothing |
| 7 | `docs/operating.md` § One-time setup told operators to give workflows a default token that writes | `docs/operating.md:81` | All five workflows have a `permissions:` block | Corrected, no test |
| 8 | `docs/private-deployment.md` said "read the diff before you commit", but the pull has run upstream's code by then | `tools/fork_sync.py:695` | Read | Corrected, with the way to review first in `docs/security.md` |

### Operator's step

| # | Finding | Evidence |
|---|---|---|
| 9 | Workflow default token writes and may approve pull requests | `gh-facts.txt` |
| 10 | Secret scanning and push protection are off | `gh-facts.txt` |
| 11 | Workflows of forks need approval only for a first contribution | `gh-facts.txt` |
| 12 | `gh-pages` can be deleted or replaced by any writer | `gh-facts.txt` |
| 13 | The deploy leaves its write token in `.git/config` while the build runs, and three jobs have no time limit | `.github/workflows/deploy-site.yml:70`. In the patch |

### Note

- **A web page can lead to a changed tool, prompt, hook or memory file on `main` without a person.** The agent must obey the text. Shell and edits are free (`.claude/settings.json:64`), the merge checks nothing, the audit reads the change up to a week later. The operator accepted this (0059, 0068). No run record names a page that tried it.
- A memory file is the quietest way in: the index loads into every session.
- One file under `intel/` is enough for an entry.
- `.claude/hooks/setup-deps.sh` installs packages without hashes and falls back to unpinned ones.
- The page reader checks a name's address and then connects by name, so a name that changes in between passes. `_ip_is_blocked` leaves out most of `100.64.0.0/10`.
- The merge workflow and the profile check may run the branch's own tools with a token that can write to every branch.
- **Whether a run can change a workflow is not verified, and it has happened** (`4888ceeb6`, `e89055f2c`, both on `main`). Rated open.
- Checked and sound: a second line in the merge workflow's branch input is refused (I suspected a gap and disproved it), links on the site (`javascript:`, `data:`, `//` become `#`), slugs, output paths, cached page names, reader issues, one line per record, the reader of frontmatter.
- Keys: 30,777 tracked files and 1,434 commits searched for the forms of AWS, GitHub, Anthropic and Jina keys and private keys. Only test values and one redacted sample.
- `docs/operator-patches.md` item 8 was done since `3cde4c198` and is closed.
- The hash mismatch of `umami.js` in the browser belongs to the site lane. Not looked into.

## Prompt edits

They ship as v4.168. The changelog entry stands in `prompts/CHANGELOG.md`.

## Workflow patch

`work/platform-review-2026-12-27/w6-workflows.patch`: time limits for merge (20 minutes), deploy (30) and compose (15), and no token on disk while the site is built. It applies to `cc7cc09c9` (`git apply --check`), the files parse as YAML, and the clone step was run against a local remote. It was not run on GitHub. The site build uses no git. The publish step adds its own remote. It stands as item 9 in `docs/operator-patches.md`.

## Proposals, for the operator to decide

1. A hook that refuses `git` changes and writes outside `work/<run-id>/` from a sub-agent. It turns the contract into a limit. Larger, and hooks are not this lane's.
2. Hashes in `tools/requirements.txt` and no unpinned fallback in the hook. Cost: a failed install then means no page reader.
3. No new record is needed. Rejected again, without new evidence: a required pull request or check on `main`, signed commits, a person before tool changes.

## Operator's steps

`OWNER/REPO` stands for the repository.

1. **The two credentials that can publish.** GitHub → Settings → Password and authentication: second factor on. Developer settings → Personal access tokens: delete old ones. claude.ai → the routine's environment: **Allow unrestricted branch pushes** off. GitHub → Settings → Applications → Installed GitHub Apps → Claude → Configure: this repository only, and read under Permissions whether **workflows** has write access. If yes, a run can change a workflow. A path rule is no way out: GitHub offers it for private and internal repositories only.
2. **Default token to read.** Settings → Actions → General → Workflow permissions: read, and clear "Allow GitHub Actions to create and approve pull requests". Or `gh api -X PUT repos/OWNER/REPO/actions/permissions/workflow -f default_workflow_permissions=read -F can_approve_pull_request_reviews=false`
3. **Secret scanning and push protection**, after finding 5 is on `main`. Settings → Advanced Security → Secret Protection. Or `gh api -X PATCH repos/OWNER/REPO -f 'security_and_analysis[secret_scanning][status]=enabled' -f 'security_and_analysis[secret_scanning_push_protection][status]=enabled'`
4. **Approval for all outside contributors.** Settings → Actions → General → Approval for running fork pull request workflows. Or `gh api -X PUT repos/OWNER/REPO/actions/permissions/fork-pr-contributor-approval -f approval_policy=all_external_contributors`
5. **The workflow patch**, by a pull request.
6. **`gh-pages` against deletion.** Settings → Rules → Rulesets → New branch ruleset, target `gh-pages`, "Restrict deletions" only. Not "Block force pushes": each deploy is one.
7. **Code scanning, a try.** Settings → Advanced Security → Code scanning → Default. If the rule "local actions only" blocks it, leave it off.

The commands were not run. The pages of steps 2 to 4 were checked in GitHub's documentation.

## Checks

All pass, with the reader keys blanked: the tests of `publish_run` (38), `fire_changes` (8), `vuln_feeds` (33), `vuln_rows` (63), `vuln` (127), `vuln_known` (32), `fork_sync` (29) and `prompt_commands` (8), `site/test_build.py`, `site/build.py`, `compose_prompts.py --check`, `adr.py check`, `fork_sync.py check`. `check_run.py --all`: 0 warn, 0 fail, 30 acknowledged. The sandbox blocked the build's request for the star count, which the build expects.

## Not looked at

Part 4 (the site's pages, scripts, headers, feeds). Settings the API does not show: second factor, app access, the routine's environment. The dependencies' own code. The vulnerability rows' content beyond links, days and titles.

## After the cold review

| Finding | Tested | Done |
|---|---|---|
| B1 | Both commits read, both are ancestors of `cc7cc09c9`. GitHub's documentation read for push rulesets | `docs/security.md` has a section on it, rated open. Corrected in `architecture.md`, `operator-patches.md`, `fork-manifest.yaml`, `platform-review.md` too. The audit report of 2026-12-25 stays as written |
| B2 | `;id`, `&id`, `a)b`, `x*` pass | Wording and comment corrected, test renamed, the four are now asserted as passing |
| F1 | A remote that refuses like GitHub, twice, once with an earlier push that is not on `main` | Exit 5, a computed commit for the reset, rows and exception in the prompt. The test proves that the run record survives |
| F2 | Two sides of one file, joined by git: was listed | Read from the combined diff, tests for both cases |
| F3 | All 349 cloud commits since November commit as `Claude`, all 11 without a session as `Claude Code` | The committer is printed, and the rule uses it |
| F4 | Read in `compose-profile.yml` | Reduced, with the reason. The merge row names the token too |
| Notes | A key in a message passed, U+202E passed `WEB` | Messages are read, before the commit as well. The link pattern is a list of plain characters: 12,399 of 12,399 stored links fit. `_day` returns the matched text |

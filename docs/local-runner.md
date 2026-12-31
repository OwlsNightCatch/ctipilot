# Local runner, another host, another CI

This page is for an operator who runs a fire on hardware of their own, keeps the repository on a git host that is not GitHub, or starts the pipeline steps from another scheduler. It says what to set, which command each job runs and what each command needs.

What this page does not claim:

- **No quality claim for a local model.** Nobody has measured what a fire on a local model finds, misses or gets wrong. The cloud routine on Claude Code is the only setup with a record of published runs.
- **The quality audit on a local model is not tested and not supported.**
- **Nothing is easier for a local run.** The prompts are the same, and so is the gate: `tools/check_run.py` must exit 0 and the verification loop runs, whatever harness and model do the work.

The decisions behind it: [0086](adr/0086-a-fire-runs-on-the-operator-s-own-hardware-through-one.md) for the local runner, [0087](adr/0087-remotes-branches-and-the-publish-mode-are-deployment.md) for the git settings and the pipeline commands. What is not proven stands in [one list](#not-proven) at the end.

## The launcher

<!-- LAUNCHER: written after the launcher and OpenCode streams report -->

## Claude Code with a local endpoint

<!-- LAUNCHER: written after the launcher and OpenCode streams report -->

## OpenCode

<!-- LAUNCHER: written after the launcher and OpenCode streams report -->

## What a sub-agent can do in each harness

<!-- LAUNCHER: written after the launcher and OpenCode streams report -->

## Slow inference and how every run still ends

<!-- LAUNCHER: written after the launcher and OpenCode streams report -->

## The container and the egress allowlist

<!-- LAUNCHER: written after the launcher and OpenCode streams report -->

## Model names on the run record and the site

A local model that is asked for its name may say anything, also "Claude". So on a local run the record takes the model from the launcher and never from an agent.

| Variable | Goes into |
|---|---|
| `CTIPILOT_HARNESS` | `harness` of the run record (`claude-code` or `opencode`). The value is not checked, so a new harness never stops a fire |
| `CTIPILOT_MODEL_NAME`, `CTIPILOT_MODEL_ID` | `model` and `model_id` of the main agent |
| `CTIPILOT_SUBAGENT_MODEL_NAME`, `CTIPILOT_SUBAGENT_MODEL_ID` | `model` and `model_id` of every sub-agent and verifier pass. Without them the main agent's pair is used |

Rules of `tools/run_record.py`:

- The cloud routine sets none of these. Its records carry no `harness` key, and the model is what the agent read from its own system prompt, as before.
- With the variables set, they win over whatever an agent typed. An id without a name is used as the name. A name without an id gives `model_id: unknown`: the id is never filled from what an agent said.
- When an agent typed another model, the tool prints one line that names both, and the record keeps the launcher's value. The agent's own words stay in its files under `work/<run-id>/`.

**The record trusts the launcher, so the launcher has to name the model that really ran.**

On the site:

- An id of the form `claude-<family>-<n>`, also behind a provider name, is shown as the Claude model it names.
- Any other id is another model, and the model keeps its own name. On a record with `harness` every id counts. Without `harness` the id needs a digit.
- A name that contains "Claude" beside another model's id is not believed. The id is shown.
- The page of a local run reads "The main agent ran on Qwen3 Coder 30B in OpenCode." A record without `harness` has the sentence without the last two words.

**Cost.** A local model has no price. Its calls and tokens are counted as far as the inference server reports them, the cost is unknown and never zero, and `/ops/` shows the run as "Not priced" and leaves it out of the median. OpenCode writes no transcripts that `tools/session_usage.py` reads, so under `CTIPILOT_HARNESS=opencode` there is nothing to measure.

## Web search without the harness

The web search of Claude Code runs on Anthropic's side. A harness on a local inference server has none. One command stands in for it and asks a search backend that you run:

```sh
python3 tools/fetch_source.py --run <run-id> search "<query>" --count 10 --days 7 --lang de
```

| Option | Meaning |
|---|---|
| `--count N` | results to print, 10 by default. One result page is read, so there may be fewer |
| `--days D` | ask for the last D days, rounded up to a day, a week, a month or a year. Only engines with a time filter apply it, and the output says so |
| `--lang CODE` | language of the results. Left out, the instance's own default applies |
| `--json` | the structured form |
| `--run <run-id>` | a global option, before `search`. It marks a result whose story a published entry of the window already carries. Never needed |

The backend comes from the environment and never from an argument: a text an agent read must not be able to send its queries elsewhere.

| Variable | Meaning |
|---|---|
| `CTIPILOT_SEARCH_BACKEND` | `searxng`. Empty or `none`: no backend |
| `CTIPILOT_SEARCH_URL` | the address of the instance, `http(s)://host[:port][/path]`. A private address is allowed here, because you named it. A user, a password, a query or a fragment in it is refused |
| `CTIPILOT_SEARCH_KEY` | optional, for a proxy in front of the instance. Sent as `Authorization: Bearer <key>`, or as it stands when it names its scheme (`Basic …`). SearXNG itself has no key |

| Exit | Meaning |
|---|---|
| 0 | the backend answered, also when it found nothing |
| 1 | the configured backend failed. One line on stderr |
| 2 | wrong arguments |
| 4 | no usable backend: none is set, or a setting does not read. The line names the variable and never its value |

What to know:

- **Results are leads, never a source.** The agent reads a result with `extract` and cites that page. Reading goes through the fetch tool's own checks as always.
- **No secret in the output.** Neither the key nor the host name of the instance is printed, errors included, because an agent's return and the run record are published. No redirect is followed, because it would carry the key to another address.
- **Dead engines are a failure.** No result while engines did not answer is exit 1 and not an empty result. With results, the silent engines are named in one line.
- **Three tries.** The socket timeout is 20 seconds. A call is tried three times when nothing answers or the backend says 429 or 5xx. Another 4xx is not tried again.

**What the SearXNG instance needs:**

- `json` in `search.formats` of its `settings.yml`. Only `html` is on by default, and the instance answers 403 without it.
- Its limiter off (`server.limiter`, off by default), or the runner's address in `pass_ip` of `limiter.toml`. With the limiter on, an address gets four such calls an hour.
- Where the container reaches the network through a proxy, name the instance in `NO_PROXY`. A private certificate authority goes in through `SSL_CERT_FILE`.
- Queries reach whatever engines the instance has switched on. Choose them with that in mind.

**Without a backend.** On exit 4 or 1 the agent goes on without search and works its slice, the structured recipes and `news-search`. It leaves one coverage gap for the whole sweep, and the run record then says so once, in the `Coverage gaps:` line of its notes, as `web-search (<reason>)`. A run without a backend is therefore visible as such and is not a failed run.

To try an instance:

```sh
CTIPILOT_SEARCH_BACKEND=searxng CTIPILOT_SEARCH_URL=http://<host>:<port> \
  python3 tools/fetch_source.py search "CVE-2026-20182 Cisco" --days 7; echo "exit $?"
```

## Another host or CI

Where a fire reads and pushes is a setting. Each pipeline step is one command of `tools/ci.py` that reads `CTIPILOT_*` names and nothing of a host, so the same call works in a GitHub workflow, a GitLab job, a cron line and the launcher. A pipeline file only maps its host's variables to these and calls one command. With every setting empty, the tools behave as they did when `origin`, `main` and `claude/` stood in the code.

```sh
python3 tools/ci.py config     # every setting in force and where it came from. Exit 2 names a bad one
```

[docs/deploy-examples/](deploy-examples/README.md) has two pipeline files to copy.

### Settings of `deployment`

In `config/org-profile.yaml`. A variable of the environment wins over its key. A value of the environment that cannot be used is an error (exit 2, the variable is named).

| Key | Variable | Empty means | Takes |
|---|---|---|---|
| `pull_remote` | `CTIPILOT_PULL_REMOTE` | `origin` | the name of a remote, or an address. The fire reads the main branch from it |
| `push_remote` | `CTIPILOT_PUSH_REMOTE` | the pull remote | the same. The fire pushes its branch there, and a merge pushes the main branch there |
| `main_branch` | `CTIPILOT_MAIN_BRANCH` | `main` | a branch name that does not lie under the prefix |
| `branch_prefix` | `CTIPILOT_BRANCH_PREFIX` | `claude/` | letters, digits, `.`, `_`, `-` and `/`. It ends with `/` |
| `commit_name` | `CTIPILOT_COMMIT_NAME` | what git is configured with | one line |
| `commit_email` | `CTIPILOT_COMMIT_EMAIL` | what git is configured with | a mail address |
| `publish` | `CTIPILOT_PUBLISH` | `branch` | `branch` or `merge`, see [Publish mode](#publish-mode-branch-or-merge) |
| `site_url` | none | no site is polled | the address of the site. The key must be there, also when empty |
| `confirm` | none | `site` with a `site_url`, else `main` | `site`, `main` or `none`, see [Without a site or without GitHub](#without-a-site-or-without-github) |
| `notify` | none | no channel, a fire sends nothing | the name of a channel |

An http(s) address carries no user and no password. One that does is refused, and the message does not repeat it. An ssh address keeps its `git@`.

### Variables of the environment only

| Variable | Read by | Meaning |
|---|---|---|
| `CTIPILOT_GIT_TOKEN` | every tool that calls git on a remote | the token for http(s) remotes. See [Credentials](#credentials) |
| `CTIPILOT_GIT_USER` | the same | the user that goes with the token. Default `x-access-token` |
| `CTIPILOT_OUTPUT` | `tools/ci.py` | a file the `key=value` result lines are appended to (on GitHub: `$GITHUB_OUTPUT`) |
| `CTIPILOT_FIRE_MAX_AGE_HOURS` | `ci.py fire-watch` | the threshold in hours. Default 36 |
| `CTIPILOT_SITE_OUT` | `ci.py site`, `site/build.py` | where the site is written. Default `site/_site/` |
| `CTIPILOT_GITHUB_REPO` | the site build, `tools/reader_issues.py`, the token lookup of the CVE sources | `owner/name`, wins over `site.github_repo` of `config/branding.yaml`. `none` means no repository on GitHub. Empty is "not set" |
| `CTIPILOT_GITHUB_TOKEN` | the CVE sources (`tools/vuln_feeds.py`) | a token for GitHub's advisory feed. Sent to `api.github.com` and to no other host |
| `CTIPILOT_GITHUB_ANNOTATIONS` | the CVE watch | any value: a failure to read the rules is also printed as a `::warning` line, which the page of a GitHub job shows |
| `CTIPILOT_SEARCH_BACKEND`, `CTIPILOT_SEARCH_URL`, `CTIPILOT_SEARCH_KEY` | `fetch_source.py search` | see [Web search without the harness](#web-search-without-the-harness) |
| `CTIPILOT_HARNESS`, `CTIPILOT_MODEL_NAME`, `CTIPILOT_MODEL_ID`, `CTIPILOT_SUBAGENT_MODEL_NAME`, `CTIPILOT_SUBAGENT_MODEL_ID` | `tools/run_record.py` | see [Model names on the run record and the site](#model-names-on-the-run-record-and-the-site) |

<!-- LAUNCHER: the launcher's own variables (endpoint, limits, state directory) join this table -->

### The jobs and their commands

Exit codes are the same for every step of `tools/ci.py`:

| Exit | Meaning |
|---|---|
| 0 | done |
| 1 | the step ran and the answer is no: a conflict that could not be merged, a red gate, a fire that is too old or missing, a watch or a build that failed. Nothing was pushed |
| 2 | usage, a setting or the state of the checkout. The message names the setting to change |
| 3 | the remote: a fetch or a push did not go through, or a push lost its race three times |

Every step prints plain lines and ends its stdout with `key=value` lines. The same lines are appended to the file that `CTIPILOT_OUTPUT` names. A step that can change the main branch (`merge`, `cve-watch`) prints `main_changed=true` or `main_changed=false` as its last line. That is what the pipeline reads to decide whether the site build runs next.

**The fire.** The job that runs the agent:

```sh
tools/fire.sh <claude|opencode> <cti-run|quality-audit>
```

<!-- LAUNCHER: exit codes and result lines of the fire job, written after the launcher stream reports -->

**Merge one fire branch.** Start it on every push of a branch under the prefix:

```sh
python3 tools/ci.py merge --sha "$SHA" -- "$BRANCH"
```

It brings the branch to the main branch of the push remote and deletes the branch there, only while it still points at the commit that was merged. `--sha` is the commit of the push that started the job: when the branch is gone and that commit is in the main branch already, an earlier job took it, and the step ends with 0. The `--` keeps a name that begins with a dash from being read as an option. A name that is not under the prefix, or holds another character than letters, digits and `._/-`, is refused with exit 2.

| Case | `merged=` |
|---|---|
| The branch holds everything the main branch holds | `fast-forward` |
| The main branch holds the branch already | `already-merged` |
| Both moved, and git merges them cleanly | `merge-commit` |
| Both moved and changed a shared state file. `tools/merge_state.py` merges it by its records, and a whole side is never taken | `state-merge` |

Result lines: `branch=`, `merged=`, `main_sha=`, `runs=` (the run ids the merge brought, comma separated), `branch_deleted=`, `main_changed=`. Exit 1 is a conflict nobody could merge, or a red gate: nothing was pushed and the branch stays for a person. A push that loses a race against another push starts again from the new main branch, three times at most. `--gate` runs the store gate on the merged tree before the push. It is off by default ([0087](adr/0087-remotes-branches-and-the-publish-mode-are-deployment.md) says why). The step needs the whole history and completes a shallow clone itself. Two merges at once have no lock of their own, so let your CI run one at a time.

**CVE watch.** On a timer, between two fires:

```sh
python3 tools/ci.py cve-watch
```

It runs `python3 tools/vuln.py watch`, commits what the watch wrote and pushes it to the main branch. When the push loses a race, it drops its commit, moves to the new main branch and reads again, three times at most. It never merges. The checkout must stand on the main branch, or on no branch, without changes of its own. Result lines: `pushed=`, `attempts=`, `main_sha=`, `main_changed=`. Exit 1: the watch itself failed. Exit 2: the checkout is on another branch or has changes or commits of its own. Exit 3: the fetch failed, or the push failed three times. It starts no site build: the pipeline reads `main_changed`.

**Fire watch.** On a timer:

```sh
python3 tools/ci.py fire-watch --max-age-hours 36
```

It reads the names of the run records under `runs/` on the main branch and nothing else. Exit 1 means that the newest intel fire is older than the threshold, or that there is none: let the job fail, and let your CI tell you. The threshold is the option, else `CTIPILOT_FIRE_MAX_AGE_HOURS`, else 36. `--no-fetch` reads what the checkout holds and does not ask the remote. Result lines: `newest=`, `age_hours=`, `max_age_hours=`, `fire_ok=`. Exit 2: the threshold is no whole number of hours from 1 to 9999. Exit 3: the main branch could not be read.

**Site build into a directory.** After every change of the main branch:

```sh
python3 tools/ci.py site --out <directory>
```

It runs `python3 site/build.py` into the directory, else into what `CTIPILOT_SITE_OUT` names, else into `site/_site/`. It reads no remote and needs no token. The build removes every file of the directory that it did not write, so the directory must be new, empty or an earlier build of this site. Anything else is refused with exit 2. Result line: `site_out=`. Exit 1: the build failed. Copying the directory to a web server is your pipeline's step.

### Minimum rights per job

Give each job its own token where your host allows it.

| Job | Reads | Writes | Note |
|---|---|---|---|
| The fire (`publish_run.py push`, `live`, `notified` inside the session) | pull remote, push remote | fire branches on the push remote | never the main branch |
| Merge (`ci.py merge`) | push remote | the main branch, and the deletion of fire branches | no force push. The delete alone carries a lease |
| CVE watch (`ci.py cve-watch`) | push remote | the main branch | plus the network of the CVE sources |
| Fire watch (`ci.py fire-watch`), `ci.py sync` | pull remote | nothing | |
| `ci.py prepare` | pull remote, and the push remote where it is another | nothing on a remote | |
| Site build (`ci.py site`), `ci.py config` | nothing of a remote | nothing | the build needs no token at all |

In publish mode `merge` the launcher runs the merge after the session, so the fire job's token must also be allowed to push the main branch. The agent's session has ended by then.

### A runner's checkout

A CI runner hands over a checkout that a fire cannot use as it is: no branch is checked out, the clone is shallow, and the remote is the runner's own address. One command repairs it:

```sh
python3 tools/ci.py prepare --branch <name>
```

- It fetches the main branch into its remote-tracking ref. Every fetch names its refspec, so a single-branch clone moves that ref too.
- It deepens a shallow clone until the checkout and the main branch share a commit. `--full` fetches the whole history, which an audit reads.
- It checks that git knows who commits.
- It puts the checkout on a fire branch: the one it is on, `--branch <name>` under the configured prefix, or `<prefix>run-<UTC time>`. `--keep` with `--branch` stays on a fire branch that is checked out already.
- It merges nothing. `python3 tools/ci.py sync` does: it fetches the main branch and merges it, and a conflict in a shared state file is merged by its records.

Result lines: `shallow=`, `main_ref=`, `head=`, `branch=` (last). On a normal clone that stands on a fire branch it changes nothing.

It stops with exit 2, and the message names the setting to change, when:

- the checkout has no remote of the configured name (add it, or set the variable to an address),
- the checkout and the main branch share no commit (give the job a full clone: the clone depth in the settings of your CI),
- git knows no name and mail address for a commit (`CTIPILOT_COMMIT_NAME`, `CTIPILOT_COMMIT_EMAIL`),
- the branch name is no name for a fire branch, or a branch of that name exists at another commit.

It stops with exit 3 when the remote could not be read.

A remote may be an address without `git remote add`: `CTIPILOT_PUSH_REMOTE=https://git.example.org/cti.git` is enough. For a clone a script makes itself, `python3 tools/ci.py git -- clone <address> <directory>` hands git the token without writing it anywhere.

### Credentials

- **A credential comes from the environment only and never stands in a file.** `CTIPILOT_GIT_TOKEN` is handed to git for the hosts of the two configured remotes and for no other host. It is not written to `.git/config`, and no tool prints it. What git prints is shown without the token and without what stands before the `@` of an address.
- With a token set, the machine's own credential helpers are not asked for those hosts, and git never prompts. Without a token nothing is added: git behaves as it is configured, which is how the cloud routine and an ssh remote work.
- `CTIPILOT_GIT_USER` is the user that goes with the token. The default `x-access-token` is the form GitHub takes. GitLab's documentation says that a project access token takes any non-blank user name. For another host, read its documentation.
- The key scan of `publish_run.py push` knows the token and stops a push whose staged diff holds it.
- Store the token as a masked secret of your CI. Never put it into a remote address, the profile or a pipeline file.

### Publish mode: `branch` or `merge`

`deployment.publish` says who brings a fire's branch to the main branch.

| | `branch` (default) | `merge` |
|---|---|---|
| Who merges | a merge job, started by the push of the fire branch | the launcher, after the agent's session has ended |
| For | a host with a pipeline (GitHub with the shipped workflow, any CI that runs `ci.py merge`) | a host without a merge job: a timer on one machine |
| `publish_run.py <run-id> live` in the session | polls what `confirm` names: the main branch, then the site | looks once, prints `publish: pending` with the reason, writes nothing and exits 0 |
| Who may push the main branch | the merge job only | the launcher's process too |

In both modes the agent's session works on a fire branch and never pushes the main branch. In mode `merge` the fire still pushes its branch, so its work is on the remote if the launcher dies after the session.

The sequence the launcher runs after the agent's process has ended, in the fire's clone, on the fire branch:

```sh
BRANCH="$(git branch --show-current)"
python3 tools/ci.py merge --local -- "$BRANCH"   # 0: merged, prints runs=<run-id> and main_changed=
                                                 # 1: conflict or red gate, nothing pushed, the branch stays for a person
                                                 # 3: the remote. Try again later, nothing is lost
RUN_ID="..."                                     # the runs= value, from stdout or the CTIPILOT_OUTPUT file
python3 tools/publish_run.py "$RUN_ID" live      # exit 3: call it a second time, which is final
python3 tools/ci.py merge --local -- "$BRANCH"   # carries the publish-status amendment, a fast-forward
```

`--local` takes the branch from the clone and not from the remote, so a fire whose last push failed is still merged. When `runs=` is empty, the session wrote no run record, and the last two steps are skipped. With `confirm: site` the `live` call waits for the site, which only changes once your pipeline has built and deployed it. Either run the site build and its deploy between the first merge and `live`, or set `confirm: main`, which is the simpler choice for this mode.

### Without a site or without GitHub

`deployment.confirm` says what a fire polls before it reports `ok`:

| `confirm` | The fire reports `ok` when | Use it when |
|---|---|---|
| `site` | the run record is on the main branch and the run shows at `site_url` | the fire can reach the site. Default with a `site_url` |
| `main` | the run record is on the main branch | there is no site, the site is internal, or another system builds it. Default without a `site_url` |
| `none` | the branch is pushed. Nothing is polled | a person or another system merges later. Merge before the next fire, or it researches the same stories again |

### GitHub-only extras and how each switches off

One setting says whether this deployment's repository is on GitHub: `site.github_repo` in `config/branding.yaml`, or `CTIPILOT_GITHUB_REPO`, which wins. Empty the key, or set the variable to `none`, and nothing ties the instance to GitHub as its host. Anything else that is no `owner/name` stops the build with one error.

| Extra | With a repository | Without one |
|---|---|---|
| Links from the site to its own repository (header, footer, files, the 404 page) | shown | left out, words without a link, or a link to `/about/` |
| Feedback links on each finding and in the footer | open an issue form | none |
| The number of stars | one call to `api.github.com` per build | no call |
| `security.txt` | names GitHub's private reporting | `Contact:` names `/about/` |
| `data/site.json`, key `github` | filled | `{}` |
| The platform's own address in the documents on the site | shown | replaced by `<address of the upstream repository>` |
| `python3 tools/reader_issues.py list` | reads the open issues | says that reader issues are off, exit 0, no call |
| `GITHUB_TOKEN` and `GH_TOKEN` in the CVE sources | used when `CTIPILOT_GITHUB_TOKEN` is empty | not read |

Two switches work alone:

- `site.github_stars: "off"` leaves out the number and the build's one call to GitHub, and keeps the links. Use it for a build on a network without a way out.
- `CTIPILOT_GITHUB_TOKEN` is read first and whatever the repository setting says. An instance that reads GitHub's advisory feed from another host passes its token under this name.

The variable `GITHUB_REPO` is no longer read. A pipeline that set it sets `CTIPILOT_GITHUB_REPO`. An empty `GITHUB_REPO` used to mean "no repository": that is `none` now.

Links to github.com in findings and sources stay. They are public sources of others and have nothing to do with where the instance lives.

Three things stay and harm nothing on another host: the build writes `.nojekyll`, copies `CNAME`, and warns when the site passes 700 MiB with a reason that names GitHub Pages.

On GitHub itself nothing has to change: the shipped workflows run as before. The patch that reduces them to these commands waits for the operator in [operator-patches.md](operator-patches.md).

## Not proven

The platform has run only as Claude Code routines on GitHub. Everything on this page was tested against local repositories, fixtures and a stub server. What that leaves open:

- **A real git server.** A fetch and a push over https with `CTIPILOT_GIT_TOKEN` are untested. Proven without a server: git gets the token for the configured hosts and for no other, and nothing is written to `.git/config`.
- **Token users of other hosts.** Only the default is in use, on GitHub. The line on GitLab above is from its documentation and was not tried.
- **The reduced workflows on GitHub.** The commands were compared with the bash of the workflows on identical local repositories. Nobody has run the reduced workflows in a GitHub job.
- **A large shallow clone.** `merge` and `prepare --full` complete the history. One fetch may take 900 seconds at most. The time on the real repository was not measured.
- **Two merges at once.** There is no lock. A lost push race is retried three times, and that is tested.
- **A live SearXNG instance.** The search was built from SearXNG's documentation and source and tested on fixtures. Whether a self-hosted instance finds what a fire needs, and whether its engines survive the queries of several agents at once without a CAPTCHA, is unknown.
- **An agent that uses the search command.** No fire has run with it.
- **Usage of a local model.** No transcript of Claude Code against a local server was available. That such a server leaves out token counts is handled and tested on fixtures, not observed.
- **OpenCode and the variables.** That the shell calls of OpenCode inherit the launcher's variables is assumed.
- **The model line of Claude Code for an unknown model.** What Claude Code tells an agent about a model id it does not know was not checked. The record does not depend on it.
- **The star count and the advisory feed against GitHub.** Both ran against canned answers only.
- **Links to the platform's repository inside an entry.** Only documents and run records pass through the address rewrite. No entry links the repository today.

<!-- LAUNCHER: what the launcher and OpenCode streams could not prove joins this list -->

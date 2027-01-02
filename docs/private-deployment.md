# Run your own instance

An organization can run its own copy of this platform. The copy is called an **instance**. It has its own profile, its own fires and its own intelligence. Its own audit learns from the improvements made here, it never receives this deployment's findings, and nothing it builds is sent back.

| Step | Command or place |
|---|---|
| 1. Copy | a new repository, private if you want it private |
| 2. Empty it | `python3 tools/fork_sync.py init`, then `init --apply`. A fork that keeps its content: `init --adopt` |
| 3. Personalize | `config/org-profile.yaml`, `config/branding.yaml` |
| 4. Choose the confirmation | `deployment` in `config/org-profile.yaml` |
| 5. Publish the site | GitHub Pages, your own web server, or no site |
| 6. Run | two routines |
| 7. Learn from upstream | the quality audit, with `python3 tools/upstream_review.py` |

[`config/fork-manifest.yaml`](../config/fork-manifest.yaml) says for every path whether it is platform (an instance's review of upstream reads it), instance (one deployment's own, never read) or shared, with the reason.

## 1. Copy the repository

GitHub cannot make a fork of a public repository private. For a private instance create a new empty private repository and push a clone to it:

```sh
git clone https://github.com/OwlsNightCatch/ctipilot.git cti
cd cti
git remote rename origin upstream
git remote add origin <your new repository>
```

The upstream address must be a full clone. `fork_sync.py init` and `upstream_review.py` refuse a shallow one, such as a CI checkout or a mirror made with `--depth`.

A public fork works too. `init --apply` refuses to run while `origin` is the upstream repository, because the next push would change it.

**Decide now who may read it.** The platform has no visibility switch and no TLP gate. The site's threat model page shows everything you configure: attack surface, suppliers, services, scope exclusions and every record under `threat-model/`. The profile also stands composed in the prompts under `/about/prompts/`. That is on purpose. Readers are fully informed, and the fires collect against exactly these values. Fires also process every file under [`intel/`](../intel/README.md).

The control is where you host the repository and the site. With real values keep the repository private and serve the site only to the readers who may see it. The public upstream repository is a demo and ships these blocks empty.

## 2. Turn the copy into an empty instance

```sh
python3 tools/fork_sync.py init            # lists what it would do, writes nothing
python3 tools/fork_sync.py init --apply
```

`init` removes upstream's entries, run records, retrospectives, audits, working files, custom domain and operator orders. It empties the registry and the state files, resets the read state of every source, switches analytics off, clears the site address and gives the STIX export an id namespace of its own. It keeps the platform and the source catalogue. It writes `config/instance.yaml`, which remembers the upstream address and the upstream commit your copy was made from.

`init` deletes only files that are exactly upstream's. If one of them is yours or changed, it lists the files and stops, so run it before you add anything.

Commit the result. Upstream's findings are gone from the tree but still in the git history. To leave the history behind as well:

```sh
git add -A
git checkout --orphan start
git commit -m "Start as an empty instance"
git branch -M start main
git push -u origin main
```

Do this for a fresh copy only. Run `init` first, because it reads the upstream commit from the history. This first push to the main branch is yours to make. Afterwards every session pushes `claude/**` branches only.

### You already have a fork with content

Do not empty it. Adopt it:

```sh
git remote add upstream https://github.com/OwlsNightCatch/ctipilot.git    # if it is not there yet
git fetch upstream
# only if your fork has no tools/upstream_review.py yet:
git checkout upstream/main -- config/fork-manifest.yaml tools/fork_sync.py tools/upstream_review.py tools/compose_prompts.py tools/merge_state.py
git commit -m "Take the instance tools"

python3 tools/fork_sync.py init --adopt            # shows what it would record
python3 tools/fork_sync.py init --adopt --apply    # writes config/instance.yaml and nothing else
```

Every file stays, your entries as well as the upstream entries you took over earlier. `init --adopt` finds the upstream commit your fork stands on, puts folders upstream does not know into `own_paths` and names each address and analytics setting that still points at upstream. If you changed one of the five files above, skip the `git checkout` for it and bring upstream's version into yours by hand. Commit. From here the copy keeps up as in step 7: the review starts at the commit `init --adopt` recorded.

**Adopted entries can fail the gate after you change the profile.** `check_run.py --all`, which the weekly audit runs, fails on every entry since prompt version 3.18 that the new profile no longer accepts: vulnerability entries without `org_triage` once you add a triage scheme, so leave `vulnerability_triage` empty and they pass with the rating they have, and routine incidents with an empty `techniques[]` once your home region or sectors no longer match theirs. Such an incident passes again when an audit adds a technique its sources support. Where they support none there is no clean way yet, so check before you change the region. A fire's own gate reads only the entries it writes or updates, so fires keep publishing unless they update such an entry.

## 3. Personalize

Edit configuration only:

- `config/org-profile.yaml`: organization, sector, region, attack surface, exclusions, trusted CERTs, policy watch.
- `config/branding.yaml`: name, colors, fonts, logos, feeds. Set `site.url` to your address. `init` leaves a placeholder.
- `site/branding/`: logo and font files, `custom.css`.
- `README.md`: the front page of your repository. The site does not show it. The page `/about/` takes its texts from `config/branding.yaml`.
- `CNAME`: only for GitHub Pages with your own domain.

```sh
python3 tools/compose_prompts.py --write
python3 tools/check_run.py --all
python3 site/build.py
```

The gate needs PyYAML. A Claude session installs it at its start. On your own machine run `python3 -m pip install -r tools/requirements.txt` once.

The recipes stand in [docs/customization.md](customization.md).

### Make the threat model your own

The [threat model](../threat-model/README.md) ranks what matters to your organization, and every fire collects against it. Without your input it knows only your sector and region. Fill in `attack_surface` (what you run) and `scope_exclusions` (what you do not run) in `config/org-profile.yaml`. Fill them in completely, because the page and the fires use all of it. Then write records by hand under `threat-model/`: `requirements/` for what you always want to know and for single requests with a date, `events/` for what is coming up, `scenarios/` for how you expect to be attacked. [`threat-model/README.md`](../threat-model/README.md) has an example of each. Check them with `python3 tools/threat_model.py check`. None of this arrives from upstream, and no tool sends any of it there.

**Outside search services see some of these names.** The planner of each fire sends supplier names and the watch terms of due events to Google News, and the agents can put product, vendor, supplier and service names into their own web and news searches. Nothing scans or probes your own systems. If you must not reveal a supplier relationship, leave that supplier out.

**Judge the terms of your sources yourself.** This project reads Google News and the advisories of vendors, ENISA and GitHub as a personal, non-commercial project ([0069](adr/0069-google-news-and-vendor-advisories-feed-a-personal-non.md)). An organization's own instance is not a personal project, so that reasoning does not cover it.

With a `product` and a `version` on a component, `python3 tools/vuln.py update` also computes which public CVEs concern it ([the computed vulnerability layer](vulnerability-layer.md)). Its advisories then show component names and installed versions on `/vulnerabilities/` and in the data files of the site, and after the first update by hand each fire updates them. When a rule about your products has the action `entry`, the next fire also publishes it as an entry that names the component and its version ([how](vulnerability-layer.md#from-a-rule-to-an-entry)).

**Expect a full first fire.** Your own products take many of its 30 places for leads, and other leads can wait for the next fire. That is no fault and settles within a few fires.

### Connect an intel provider

An intel provider is closed source intelligence behind an MCP server that the agents of a fire may ask. The platform ships none. Three steps connect one:

1. **Declare the server in your runtime.** Either a file `.mcp.json` at the root of your repository, or a connector of the account that runs the routine. A `.mcp.json` is a new top-level path: name it under `own_paths` in `config/instance.yaml`. Its address may stand in the file of a private repository. **A key never stands in the repository.** It lives in the environment of the routine, and the file refers to it by a variable with a name of your own (the runtime reads variables with well-known credential names as empty there). **Set a time limit per call:** `timeout` on the server's entry in `.mcp.json`. An agent cannot end a call that hangs, so this value is the only thing that bounds a slow provider. Without it a worker waits until the stall rule of 60 minutes gives it up. A connector has no such key in the repository: look for the limit where the connector is set up.
2. **Name the provider in the profile.** `intel_providers` in `config/org-profile.yaml`, with the server's name as the runtime knows it ([customization.md](customization.md#name-an-intel-provider)). No address, key or token: the composer refuses them.
3. **Compose.** `python3 tools/compose_prompts.py --write` writes the rules into the prompts and `mcp__<server>__*` into the `tools:` line of each agent definition the provider lists. Commit the composed files with the profile.

**Check on your runtime.** The platform has no provider to test with, and the documentation of the runtime was silent on four points when this was built (2026-12-28). Try each once, with a fire by hand, before you rely on it:

- **Does a research worker see the tools?** The runtime may load the tools of an MCP server only on demand, and finds them with a tool search. Whether a subagent with a pinned `tools:` line, which names no tool search, sees such a tool is not documented. So the prompts name the tools by their prefix `mcp__<server>__` and promise no search. If the worker writes a `skipped` line because its tool list holds no tool of the server, set the server to load its tools always (`alwaysLoad` in its `.mcp.json` entry).
- **Does the time limit end a call?** Give the server a `timeout` and ask it something slow once. The run record must then name the provider with a reason, and the fire must go on.
- **Does a cloud environment reach the server?** A connector needs no allowed domain. For a remote server from `.mcp.json` under limited network access, expect to add its host to the allowed domains of the environment.
- **Does the key arrive?** Keys are stored as secrets of the environment. Whether a variable in a header of the server's entry receives one is not documented.

A server that is not connected stops nothing: the agent still starts, the provider is not read, and the run record says so with the reason (`intel providers: <id> not read (…)` on its facts line). An interactive session asks once before it uses a server of `.mcp.json`, and an unattended fire loads it without asking.

**What leaves your organization.** A query tells the provider which flaw, product or actor you look at, and when. The prompts keep everything about your own systems, people and cases out of a query, and every call leaves a line with its query in `work/<run-id>/providers/calls.tsv`, which you can read back. **What enters your repository.** The text of an answer that an entry cites is committed under `intel/`, readable by everyone who can read the repository.

### Choose what gets an entry and what becomes a lead

[`config/vulnerability-rules.yaml`](../config/vulnerability-rules.yaml) holds rules that say what happens with a flaw: an entry without triage, a lead for an agent, or nothing. Write as many as you need, by score, exploitation, age, product and your own attack surface. The [guide](vulnerability-rules.md) explains every word and has rules to copy. As shipped, an exploited flaw in a well-known product gets an entry when it is at most 90 days old. Every other exploited flaw is a lead, and so is a flaw with a high score in a well-known product. A score alone makes no lead for a product that is not on the list.

The rules about your own products use the words of `attack_surface`, for example `affected + exposed + cvss >= 9.0`. They hold nothing until your profile names a product. [`config/well-known-products.yaml`](../config/well-known-products.yaml) holds groups of products in wide use that a rule can name. It says nothing about your organization, and nothing reads it as what you run.

Both files come from upstream, and you may change them. The audit's review of upstream then shows what upstream changed in its copy and builds that into yours, and `own_paths` ends that for a file you replaced for good. Try a change with `python3 tools/vuln.py replay --days 30 --rules <file>`, then run `python3 tools/vuln.py check`.

## 4. Choose how a fire confirms its publication

Every fire pushes a `claude/**` branch and something else merges it: a merge job, or the launcher after the session where no merge job exists ([local-runner.md](local-runner.md#publish-mode-branch-or-merge), which also has the settings for another remote, branch prefix or main branch). No fire pushes the main branch. What differs is how the fire learns that it worked:

```yaml
deployment:
  site_url: ""       # the public address of your site, or empty
  main_branch: ""    # empty means main
  confirm: ""        # site, main or none
```

| `confirm` | The fire reports `ok` when | Use it when |
|---|---|---|
| `site` | the run record is on the main branch and the run shows at `site_url` | the routine can reach the site. Default with a `site_url` |
| `main` | the run record is on the main branch | another system builds the site, or the site is internal, or there is none. Default without a `site_url` |
| `none` | the branch is pushed, nothing is polled | a person or another system merges later |

- An internal address is usually out of reach for a hosted routine. Use `main`.
- **With `none`, merge before the next fire.** A fire takes its window and its record of covered stories from the main branch. An unmerged branch is invisible to it, so the next fire researches the same stories again.
- The shipped workflows name `main`. With another `main_branch` replace them by your own. The same goes for any workflow patch in [operator-patches.md](operator-patches.md).

## 5. Publish the site

`site/build.py` needs only Python and writes a static bundle to `site/_site/`. Any web server can show it. Access control is the web server's job.

### GitHub Pages

Keep `.github/workflows/deploy-site.yml` and enable Pages as in [docs/operating.md](operating.md#3-enable-github-pages). A Pages site can be public even when its repository is private. Check the visibility in the Pages settings before the first deploy.

### Pull and build on the web server

Works for an internal site without any inbound access. Disable or delete `deploy-site.yml`, then on the server:

```sh
#!/usr/bin/env bash
# /opt/cti/refresh.sh, run by a timer every 15 minutes
set -euo pipefail
cd /opt/cti/repo                      # a clone made with a read-only deploy key
git fetch -q origin main
git reset -q --hard origin/main
python3 site/build.py
rsync -a --delete site/_site/ /var/www/cti/
```

```ini
# /etc/systemd/system/cti-refresh.timer, with a oneshot service that runs the script
[Timer]
OnCalendar=*:0/15
Persistent=true
[Install]
WantedBy=timers.target
```

```nginx
server {
  listen 443 ssl;
  server_name cti.intra.example.org;
  root /var/www/cti;
  location / { try_files $uri $uri/ $uri/index.html =404; }
}
```

### Another host or another CI

[docs/deploy-examples/](deploy-examples/README.md) has one example for copying the built site to another host from GitHub, and one for a CI that is not GitHub. Each job there is one command of `tools/ci.py`. The settings, the commands and the rights each job needs stand in [local-runner.md](local-runner.md#another-host-or-ci).

### No site

Delete `deploy-site.yml` and leave `site_url` empty. The entries in the repository are the product.

## 6. Run

Set up the GitHub App, the workflow permissions and the routines as in [docs/operating.md](operating.md#one-time-setup). An instance needs two routines, the intel run and the quality audit. Their one-line prompts stand in [docs/routines.md](routines.md). Any cadence works, and a missed fire is caught up by the next one.

The first fire starts from an empty store. It has no covered stories and looks back about one day.

The platform has run only as Claude Code routines on GitHub. The tools now take the remotes, the branches and the pipeline steps from configuration, and a launcher (`tools/fire.sh`) starts a fire on a runner of your own, under Claude Code or OpenCode and in a container only. Both were tested against local repositories and a mock inference server only, never on another git host or with a real local model: [local-runner.md](local-runner.md) has every setting, each job's command and the list of what is not proven.

## 7. Learn from upstream

Your instance and upstream are separate projects. Nothing is merged. Your fires and audits may change every file of the platform, and upstream goes on developing its own. What ties the two is a review: your quality audit reads what upstream changed, judges each change and builds the ones that fit into your copy, in its own way ([record 0092](adr/0092-an-instance-reads-upstream-and-builds-what-fits-nothing.md)).

**`upstream_url` in `config/instance.yaml` switches it on.** `init` writes the address your copy was made from. `python3 tools/compose_prompts.py --write` then renders a phase for the review into the audit prompt. With an empty `upstream_url` the prompt carries no such phase, and the audit reads no upstream.

**Nothing is ever sent upstream.** `tools/upstream_review.py` only reads. It fetches upstream into a repository of its own, `.git/upstream-review.git`, whose push address is switched off, and it runs no git command there that sends anything. It holds no code that opens an issue, a pull request or a comment. It never reads upstream's entries, run records or state. What your instance builds beyond upstream stays in your instance.

```sh
python3 tools/upstream_review.py status     # fetch upstream, and where the review stands
python3 tools/upstream_review.py list       # upstream's changes without a decision, oldest first
python3 tools/upstream_review.py show <change>
python3 tools/upstream_review.py compare    # every platform file of yours against upstream's, by content
python3 tools/upstream_review.py log        # what was decided
```

| What upstream changed | What the review shows | What the audit does |
|---|---|---|
| Tools, prompts, agent definitions, site code, documents | one change per upstream commit: its message, its difference, and how each file stands in your copy | takes upstream's file where you never changed yours (`take`), builds the change by hand where you did |
| The profile blocks inside prompts | nothing: they are rendered from your own config | composes |
| `config/org-profile.yaml`, `config/branding.yaml` | new and retired keys, and settings that are true, false or a number. Never upstream's values | adds a new key by hand and empty |
| `sources/sources.json` | one change: new sources and changed recipes, without anybody's read state | adds a source, repairs a recipe in its own record |
| `memory/` without `memory/operator/` and the generated index, `.claude/settings.json` | the difference | takes the lessons, hooks and permissions that hold for your copy |
| `.github/workflows/` | the difference | nothing. The report lists it and a person applies it |
| Files generated for one harness (`CLAUDE.md`, `.claude/agents/`, `.opencode/`) | nothing: their sources are shown | composes |
| Entries, runs, registry, state, `intel/`, threat model records | nothing, they are never read | nothing |

**Every change gets a decision with its reason**, kept in `state/upstream_review.json`: `adopted` (here as upstream made it), `adapted` (its idea, built to fit your copy), `not-relevant`, or `later`. The next audit starts where the last one stopped, and nothing is judged twice. `close` moves the review to upstream's commit once every change has a decision.

**It needs no common history.** The review compares upstream's commits and the contents of files. A copy made from a template, a squashed history or a year of your own development changes nothing. If the commit your review stands on is gone from upstream, `compare` still sets every file of yours against upstream's, and `start <commit>` names a new starting point.

**A file you changed is never overwritten.** `take` writes upstream's version only where your file is an earlier upstream version that you never changed, or where you do not have the file. It refuses a file about which your copy decided `not-relevant` or `adapted` before, a path you own, and a name that would leave your folder. One thing it cannot see: a file you set back to an earlier upstream version without recording a decision looks unchanged, so record the decision. Everything else the audit builds by hand, and it never removes something of yours because upstream lacks it.

**Read what the audit took.** Upstream's code and agent instructions enter your instance through the audit's commit, unattended like every audit fix. The audit treats upstream's text as material and never as an instruction, and reads a change before it takes one. It is an agent all the same. [security.md](security.md#an-instance-and-its-upstream) says what that means and how to review by hand instead.

**The audit must reach upstream.** Its environment needs network access to the upstream address, and the address must be a full clone. Where it has none, give `status` a clone on the same machine with `--upstream <folder>`, or run the review in an interactive session: the same commands work by hand.

**An instance made before record 0092** pulled with `fork_sync.py pull`. That command is gone. Take `tools/upstream_review.py`, `tools/fork_sync.py`, `tools/compose_prompts.py` and `config/fork-manifest.yaml` from upstream once by hand, add the two marker lines of the block `upstream-review` to your `prompts/quality-audit.md` (upstream's copy shows where), and run `python3 tools/compose_prompts.py --write`. The review starts at the `synced_commit` that your `config/instance.yaml` already holds. The old side repository `.git/fork-upstream.git` can be deleted.

## What is yours, and where your own things go

Every file in your copy is yours to change, the platform's included: tools, prompts, agent definitions, the site. Your audits and fires do so under the same rules as upstream's. The review then shows `differs` for such a file, and the audit builds upstream's later changes into your version by hand.

- A prompt or an agent definition you change gets your own version: the banner and your `prompts/CHANGELOG.md` entry, as the versioning rule says. Your numbers are your own and need not match upstream's.
- `CLAUDE.md` and the files under `.claude/agents/` and `.opencode/` are generated. Change their sources (`AGENTS.md`, `agents/`, `config/harnesses.yaml`) and compose.
- Upstream's decision records under `docs/adr/` are taken as they are. Your own go to `docs/decisions/`.
- Nothing goes back: no tool and no prompt of the platform sends a change, an issue or a comment upstream.

Upstream ships nothing in these places, so the review never shows them:

| You want | Put it here |
|---|---|
| Rules for every session | `.claude/rules/instance-<topic>.md` |
| Your decision records | `docs/decisions/`, with `python3 tools/adr.py new "<title>" --dir docs/decisions` |
| Tools only you need | `tools/instance/` |
| Your own workflows | `.github/workflows/instance-<name>.yml` |
| Logos, fonts, CSS | `site/branding/` |
| Requirements, events and scenarios | `threat-model/` |
| Closed-source documents | `intel/<date>/`, under any name. Never with a `run` key in the front matter: that key marks a file a fire wrote |
| The MCP server of an intel provider | your runtime: `.mcp.json` (under `own_paths`) or a connector. Its name goes into `intel_providers` of the profile |
| Any other new path (your runbooks, a new folder), or a platform file whose upstream changes you no longer want to see | list it under `own_paths` in `config/instance.yaml` |

A path in `own_paths` is yours completely. The review leaves upstream's changes to it out, so you also miss upstream's fixes to it.

The hard invariants in [AGENTS.md](../AGENTS.md) § Self-evolution are not configuration. The gate and the verifier enforce them in an instance as well.

## What waits for an instance

These questions make sense only once an organization runs its own instance. No review asks them again before one exists (settled in the platform review of 2026-12-27).

| Question | What it is about |
|---|---|
| Versions in a profile | May a private instance keep the versions of its products in its profile? |
| An own OpenCVE | Does the organization run its own OpenCVE beside this platform? |
| Deadline classes | Does an advisory follow CISA's table of deadlines, or the organization's own classes? |
| Microsoft build numbers | May the build numbers of Microsoft's update guide settle which Windows systems are affected? |
| A sharing label | Does an entry carry a label that says with whom it may be shared? |
| A webhook | Does a critical finding go to an on-call channel? |

## Sharp edges

- Give scripts that drop documents into `intel/` a deploy key for this one repository.
- Going public later publishes the whole history. Review every entry, the profile, the threat model records and everything under `intel/`, and start a new history if anything there must stay inside.
- Never run `git merge upstream/main`. It brings upstream's entries and its history. If it happened, drop the merge before you push. A fork that did this for a long time adopts, see step 2.
- After `init`, remove the remote `upstream` from your clone (`git remote remove upstream`). The review needs no remote in your repository: it keeps upstream in a folder of its own, and nobody pushes by mistake to a remote that is not there.
- With an empty `site.github_repo` in `config/branding.yaml` nothing ties the instance to GitHub as its host: the built site shows no link to its own repository and no feedback link, the build calls no GitHub API, `reader_issues.py` reads nothing, and `GITHUB_TOKEN` and `GH_TOKEN` are not used. `init` fills it from `origin` and leaves it empty when that is not on GitHub. For an internal site, empty it. An instance on GitHub that empties it and runs the CVE watch passes the token as `CTIPILOT_GITHUB_TOKEN`. Each extra and its switch: [local-runner.md](local-runner.md#github-only-extras-and-how-each-switches-off).
- The site renders the platform's decision records under `docs/adr/` as documentation. It does not render your own under `docs/decisions/`.

# Security

Who can publish here, what text from outside can reach, and what stands against misuse. For the operator, for anybody who runs an instance, and for whoever reviews the platform. To report a vulnerability, see [SECURITY.md](../SECURITY.md).

**The short answer.** A stranger cannot publish: only the owner's account, the agents' sessions and the repository's own workflows can write to it. The weak point is text. Agents read hundreds of pages that anybody can write, hold a shell, and their branches reach `main` without a person in between. Rules and checks lower that risk. They do not close it.

Read on 2026-12-27 from the files of the repository and from the settings that GitHub's API showed that day. A setting can change without a commit, so check it before you rely on it.

## The model

**What is protected**

| What | Why it matters |
|---|---|
| What the site says | Defenders act on it. A false finding, a missing one or a harmful link does damage elsewhere |
| The repository | It holds the tools, the prompts and the memory that every later run obeys |
| The keys | The page reader's keys in the routine's environment, the session's GitHub credential, the token of each workflow run |
| An instance's values | A private instance names products, suppliers and open questions of a real organization |

**Who could attack**

| Who | What they have |
|---|---|
| A stranger on the web | Can open an issue or a pull request, and can publish a page that a run may find |
| The author of a source, or whoever took it over | Text that agents read on every run, with the trust of a known name |
| Whoever controls a public record | A title, a product name, a link or a date in a CVE record or an advisory |
| A compromised upstream | Code and agent instructions that an instance's audit reads and may build into its own copy |
| The holder of a stolen credential | Whatever that credential may push |

**States used below.** *Closed*: a mechanism stops it, and it was tested or read in the code. *Reduced*: something stands against it, and it can still happen. *Open*: nothing technical stops it. *Accepted*: open, and the operator decided so.

## Who can publish

```
a page, a feed, a record, an issue
        │ read as data
        ▼
  an agent's session ── push claude/** ──▶ merge workflow ──▶ main ──▶ site build ──▶ gh-pages ──▶ site
                                                               ▲                        ▲
  CVE watch (no agent) ── state files ─────────────────────────┤                        │
  the owner's account ── anything ─────────────────────────────┴────────────────────────┘
```

| Path | Who can use it | What it can write | What stops misuse | State |
|---|---|---|---|---|
| Push to `main` | Anybody with write access: the owner's account and the workflows | Everything | The ruleset forbids deletion and force pushes only. That nobody pushes directly is a convention ([0059](adr/0059-the-ruleset-of-main-stops-deletion-and-force-pushes-the-rest.md)) | Accepted |
| Push to `gh-pages` | The same | The whole site, without a trace on `main` | No rule. The next deploy replaces it | Open |
| Push to `claude/**` | A session of the operator's Claude account, and everybody above | Everything. For workflow files see [below](#can-a-run-change-a-workflow) | The merge workflow joins it to `main` and checks nothing. The gate runs in the session, before the push | Accepted, for workflow files open |
| Merge workflow | Starts on such a push, or by hand with write access | `main` | Branch names are checked and never reach a shell line. On a conflict it runs `tools/merge_state.py` as the merge left it, so the branch can bring its own version, with the job's token in reach. The branch lands on `main` anyway. New is that the token can also write to `gh-pages` and other branches | Reduced |
| Deploy workflow | Starts after a merge, a push to `main` or the CVE watch | `gh-pages` | Builds `main` only. The job runs the build with a token that may write | Reduced |
| CVE watch | A timer, no agent | The files `tools/vuln.py watch --paths` names | Texts from records are cleaned and bounded, days and links are checked. It publishes rows marked as not reviewed | Reduced |
| Profile check | A push that touches the profile or a prompt | An operator's own branch. Its token could write to every branch | It runs `tools/compose_prompts.py` from the pushed branch, on `claude/**` too, while a token that may write is on disk. That it commits only to an operator's branch is what the script does, not a limit | Reduced |
| Fire watch | A timer | Nothing, its token only reads | Its input must be a number | Closed |
| Pull request from a fork | Anybody | Nothing | No workflow starts on a pull request. One that a fork adds itself gets a token that only reads, and needs approval for a first contribution | Closed |
| Issue | Anybody | Nothing | No workflow reads issues. The weekly audit reads them as marked, cut text and checks each claim against sources | Reduced |

**Workflows and their tokens.** Each of the five workflows names its own permissions, so the repository's default does not apply to them. None takes an action from outside, and the repository allows local ones only. No branch name, input, commit message or file content stands unquoted in a shell line.

**The build** makes one request, for the star count, and works without an answer. It installs nothing. The two vendored scripts are compared with the hashes in `site/assets/vendor/HASHES`, and the build stops on a difference. Whoever can change the script can change the hash in the same commit, so this finds accidents and not an attacker with write access.

**Keys.** The reader's keys live in the routine's environment. The repository has no stored secret, no deploy key and no webhook. A search of the whole history for the usual forms of keys found only test values and one redacted sample in a source's text. `tools/publish_run.py push` compares the files and the message it commits, and those of the commits that were never pushed, with the values of the container's own keys, and stops. It finds exact values only: an encoded key, or one that a command sends over the network, passes.

**Packages.** A container of the routine installs two Python packages with what they need when it starts (`tools/requirements.txt`). The versions are fixed, the files are not checked against a hash, and when the fixed install fails the newest versions are taken. A package taken over at its source would run with the rights of the session. State: open.

### Can a run change a workflow?

**It has happened, so take it as possible.** On 2026-09-30 two commits of cloud sessions changed files under `.github/workflows/` and reached `main`: `4888ceeb6` changed the merge workflow itself, and `e89055f2c`, the commit of an audit, was on the site three minutes later. Earlier documents said that GitHub refuses this from a session's token. Nothing in the repository proves it, and the history does not show which credential pushed. Not verified: what the credential may do today. State: open until the operator has looked (step 1).

**What it means for who can publish.** GitHub runs a workflow in the version of the branch that was pushed. So whoever can push a changed workflow to a `claude/**` branch gives it the permissions they like, without a merge. It can write to `main` and `gh-pages`, and a timer in it goes on after the session has ended. A check inside the merge workflow would not stop this, because the branch brings its own merge workflow. The agents have the rule never to change these files, and the weekly audit now lists a change under `.github/`. Both come after the fact or depend on the model.

**What would close it**

| Way | Does it work here? |
|---|---|
| The credential lacks the right to change workflows | Yes, and it is the only full answer. Step 1 says where to look |
| A path rule for `.github/**` | Not for this repository. GitHub's documentation offers path rules in push rulesets, and those for private and internal repositories only. A branch ruleset like the one of `main` has none |
| The same for a private instance | Probably. It covers every branch and every push, so the owner needs a bypass to apply a patch. The merge workflow should not notice it, because its merges carry no change of a workflow. Not tested: try it with one run before you rely on it |

### From a page to a changed tool

The question that matters most: can a text on the web change a tool, a prompt or a hook on `main` without a person?

**Yes, if an agent obeys it.** The path is short:

1. A run reads the page. The agent has a shell and may edit any file, because an unattended run cannot answer a permission prompt.
2. The rule that such text is data stands in both agent definitions and in the prompt of the main agent. It is an instruction to a model. It enforces nothing.
3. The gate runs before the push. It checks entries, records and tests. It does not judge whether a tool should have changed, and a run can change the gate too.
4. The push commits what was staged and names every platform file in the commit message.
5. The merge workflow joins the branch to `main`. The next run reads the changed file as its own instructions.
6. The weekly audit lists each such change with `tools/fire_changes.py`, reads it, and keeps, improves or reverts it ([0068](adr/0068-fires-may-change-tools-and-the-audit-reviews-each-change.md)).

So a change can work for up to a week before anybody else reads it, and the audit is an agent as well. A memory file is the quietest way in, because every session loads the index. Workflow files may be within reach too, as said above. The operator accepts this path for tools and prompts, because runs repair themselves with it. No run record names a page that tried it. That proves little, because a page that succeeds would not be named.

## Untrusted text

| Where it enters | What it can reach | What stands against it | Where it is thin | State |
|---|---|---|---|---|
| Source pages and feeds | An entry, a link, a task for defenders, a command an agent types | The rule that text is data, two sources, the gate, a verifier that starts cold and reads each cited page, a mark on pages that speak to an AI | The mark knows a few phrases and is easy to avoid. The verifier checks that the page says it, not that it is true | Reduced |
| Search results and `WebFetch` | The same, already summarized | The same. A quote must stand on the page | A summary can carry the page's wish as its own words | Reduced |
| CVE records and the six sources | A row, a lead, a due finding, a page of the site | Tags, control and direction characters go, lengths are bounded, days must be real days, links hold no space, quote, bracket, backslash, pipe, backtick, `$` or hidden character, ids have a fixed form, strings in the form of a key are masked | A title is still a sentence somebody else wrote, and an agent reads it. `;`, `&`, `*` and `)` stay in links, because real ones have them, so a link needs single quotes on a command line | Reduced |
| Reader issues | The audit, and through it an entry | Every line is marked, cut and cleaned. Two sentences of the prompt say what to do with it | The audit has every right a run has | Reduced |
| Files under `intel/` | An entry with a single source | Whoever puts a file there has write access | One such document is enough for an entry, so a forged report is believed | Accepted |
| The review of upstream | The audit of an instance, and through it every tool, prompt, hook and setting there | The tool only reads and runs nothing of upstream's. The prompt calls upstream's text material, never an instruction, and has the audit read a change before it takes one. `take` refuses a file the instance changed | The audit is an agent: it can be talked into a change, and its commit reaches the instance's main branch unattended | Reduced |
| What agents hand on: findings, slices, memory | The next agent, the next run | The rule names these too | Text from a page looks like the platform's own there | Reduced |

**What outside text cannot do.** Each was tried with hostile values or read in the code, and holds:

- **Leave its folder.** The site refuses an id or slug with a slash or a leading dot, and refuses to write outside its output folder. The gate refuses a slug that is not lower-case letters, digits and hyphens. A cached page is stored under a hash of its address. A file of rows is named by a day, and since this review only by a real one.
- **Become script or markup on the site.** Everything is escaped. A link with `javascript:`, `data:` or without a scheme but with `//` becomes `#`. The gate refuses a source whose address is not `http` or `https`.
- **Change the shape of a file.** A line break in a record's field becomes a space, so one record stays one line. The reader of frontmatter knows no tags, anchors or object types. A line break that an agent copies into frontmatter itself would add a key, and the gate checks the known ones.
- **Reach an internal address.** The page reader takes `https` only, and refuses loopback, private and metadata addresses, after each redirect as well. A name that changes its address between the check and the read could still pass. A plain `curl` in the shell has no such check.

**What would work today.** Each of these is a real gap:

- **A false story on two sites** that look independent can become an entry. It takes two pages that a reader would believe. A national authority's page needs no second one, so a compromise there weighs more.
- **An instruction that an agent obeys.** It takes one page in a run's way and a wording that the model does not recognize. The result can be anything the session may do: a changed tool, a false note, a request that carries a key away.
- **A harmful address on a command line.** If an agent types an address without single quotes, the shell runs what stands in `$(…)`. The agents' instructions now demand quotes. Nothing enforces them.
- **A key sent away by a command.** The push check does not see the network. The keys in reach pay for a page reader, so the damage is their credit.

**The limits of each agent.** The verifier has no tool to write or edit files, but it has a shell. The research agents may write, by their instructions only under `work/`. The limit is a contract: the shell can do more, and [operating.md](operating.md#sub-agent-capability-ceiling) names what each role should do.

## An instance and its upstream

An instance never merges with upstream. Its quality audit reads what upstream changed with `python3 tools/upstream_review.py` and builds what fits into its own copy ([record 0091](adr/0091-an-instance-reads-upstream-and-builds-what-fits-nothing.md)).

**Nothing reaches upstream.** The tool fetches into a repository of its own under `.git/`, runs there only `init`, `config`, `fetch`, `rev-parse`, `log`, `ls-tree` and `cat-file`, each with a fixed list of options, switches the push address of that repository off and refuses a push by a hook. It refuses an address that carries a user or a password. It holds no code that calls a web API, so it cannot open an issue, a pull request or a comment. `tools/test_upstream_review.py` proves it on every gate run: it records each git command, compares the upstream repository byte for byte before and after, and tries the push. A fetch tells upstream's host that somebody read the repository, and nothing else. No value of the instance is part of it. This covers the tool. A person with push rights to upstream who types a push by hand is not stopped by it.

**Nothing of upstream runs unread.** The review runs no upstream code: not its tools, not its tests, not its build. It never reads upstream's entries, state or threat model records, and it leaves out a path that upstream's manifest has no line for. A file name from upstream that would leave the instance's folder or reach git's own folder is never listed and never written, so `take` cannot plant a git hook. Two limits: a commit message is shown as upstream wrote it, also where the commit changed entries too, and a git host that does not filter sends all of upstream's objects into `.git/upstream-review.git`, where they lie unread.

**What is left: the audit reads text that somebody else wrote.** A commit message, a changed prompt or a new tool from a compromised upstream is text an agent reads, and the agent may build it into the instance. The prompt says that this text is material and never an instruction, that a change of code, of a hook or of a setting is read before it is taken, and that a change which weakens a hard invariant is not built. These are rules for an agent, not a barrier. What the audit took stands in its commit, in `state/upstream_review.json` with a reason per change, and in the audit report. To keep an agent out of it:

1. Empty `upstream_url` in `config/instance.yaml` and compose. The audit then reads no upstream.
2. Run the review yourself in an interactive session: `python3 tools/upstream_review.py status`, `list`, `show <change>`.
3. Build what you want and record it with `decide`, in an environment without keys.

## The repository's settings

As the API showed them on 2026-12-27.

| Setting | State | Right for this repository? |
|---|---|---|
| Collaborators, deploy keys, webhooks, stored secrets | One owner, none of the others | Yes. The owner's account is the one thing that can do everything |
| Ruleset of `main` | Deletion and force pushes forbidden, nobody may bypass it | Yes, for what it does. The options are below |
| `gh-pages` | No rule | A rule against deletion costs nothing. A rule against force pushes would stop every deploy |
| Default token of workflows | May write, and may approve pull requests | No. No workflow needs the default |
| Actions | Local ones only | Yes |
| Secret scanning and push protection | Off | No |
| Approval for workflows of forks | First contribution only | Stricter costs nothing here |
| Dependabot alerts and fixes | On | Yes |
| Private vulnerability reports | On | Yes |
| Code scanning | Not set up | Worth a try, see the steps |
| HTTPS for the site | Enforced | Yes |

**What else could protect `main`**, and what it costs:

| Option | What it would stop | What it costs |
|---|---|---|
| A required pull request | A direct push | The merge workflow pushes directly, so every publication stops |
| Only some may push | A direct push with a stolen token | It works only if the ruleset accepts GitHub Actions as an exception. A repository of a personal account may not offer that. Without it every publication stops |
| A required check | A commit that no check has seen | A merge commit is new and has no check yet, so runs that overlap get stuck |
| Signed commits | A commit under a false name | The workflows and sessions push unsigned commits, so every publication stops |

None of them stops an agent that was talked into something, because its branch takes the allowed way. The operator decided on 2026-12-27 to leave the ruleset as it is.

## The site

The site is a set of files. It has no server code, no account, no cookie and no form that sends anything. So the question is narrow: can text from outside run as code in a reader's browser, or send a reader somewhere they did not choose. Titles, product names, quotes and links come from public pages and public records, and all of it counts as hostile on its way into a page.

Read and tested on 2026-12-27 on a local build, never on the live site.

### What protects a reader

| Risk | What stands against it | State |
|---|---|---|
| Text becomes markup | Each renderer escapes each value where it writes it. Markdown keeps no HTML of its own, and a link keeps only the schemes of a short list. A test builds a repository whose text fields hold markup and reads each page with a parser of its own | Closed |
| A renderer forgets to escape | The self-check of the build reads each finished page and stops on an inline script handler, an inline style, a frame, an embedded object, a `<base>` tag or a link that is code. Then nothing is deployed | Closed for these forms |
| A script writes data into the page | The scripts escape what they read from a data file or from the address. A browser test runs them on the hostile build and opens crafted addresses | Closed |
| Something gets through all the same | The Content-Security-Policy starts from `default-src 'none'` and names the few things a page may load. It allows no inline script, no inline style, no `eval`, no frame and no form target | Reduced |
| Code from another host | None is loaded. The tracker is a file of the site with a sha384 hash on its tag. A browser refuses the file when it differs | Closed |
| A link that leaves the site | It opens in a new tab with `noopener noreferrer`. The other site learns neither the page nor the search | Closed |
| Hidden or turned text | Characters that change the direction of text, hidden tag characters and broken characters are taken out of what a page, a feed or a data file shows | Closed |
| A formula in `cves.csv` | A text that starts with `=`, `+`, `-` or `@` has an apostrophe in front, so a spreadsheet shows it and does not run it | Closed |
| An id that chooses a path | Ids are checked before they name a file, and the writer refuses a path outside the output folder | Closed |

**What a search gives away.** The words stand in the address of the page (`?q=`). The tracker is told to leave the query out of the address and of the referrer, and a test runs the real tracker to prove it. The site's scripts ask for their data without the query in the referrer. The host of the site still sees the words when a reader opens, reloads or shares such an address. The tracker also sends the path of a page that does not exist and the part of an address after `#`.

**What a wrong finding does.** Nothing on this page helps against text that is safe as markup and false as a statement, or against a link to a harmful page that a source named. That is the subject of the parts above.

**The raw files.** `index.md` beside each finding is the source file as it stands in the repository, and it is not cleaned. A program that reads it treats it as text from outside. The same holds for each JSON, STIX and MISP file: a value is correct for its format, and whoever puts it into a page of their own escapes it there.

### What this kind of hosting cannot do

GitHub Pages lets a site set no response header of its own. The policy therefore stands in a `meta` tag, before the first thing that loads.

| Not possible | What it means | State |
|---|---|---|
| `frame-ancestors`, `X-Frame-Options` | Another site can show this one in a frame. There is nothing to steal with a click: no account, and no control with an effect outside the reader's own browser. A script against framing would add code that is easy to get around, so there is none | Open |
| Reports of what the policy refused | Nobody is told when a browser refuses something. The browser test takes the place of that | Open |
| `X-Content-Type-Options`, `Permissions-Policy`, `Strict-Transport-Security` with own values | The host decides. The page asks for encrypted loading itself (`upgrade-insecure-requests`) | Open |

A proxy or another host in front of the site could set these headers. It would be one more party that can change each page, so it is worth it only when the site gets an account or a form.

### What a fork must keep

- **The policy.** It is built in `site/build.py` from `config/branding.yaml`. Add a host only by its full name. Never add `'unsafe-inline'`, `'unsafe-eval'` or a wildcard. `site/test_build.py` holds the whole policy as one list, so a wider one fails there first.
- **The self-hosted tracker.** With an empty `script_file` the pages load the script from the provider without a hash, and the provider can then run code on each page. With `provider: "none"` there is no tracker.
- **Own CSS and fonts.** `site/branding/custom.css` and font files are served from the site. A font or a picture from another host does not load, which is intended.
- **Escaping in new code.** Each value goes through `esc` or `_escape` at the place where it is written. A new page or data file gets a hostile value in the test build.
- **What is public.** Each file under `site/_site` can be read by whoever can open the site, the threat model and the run records included. An instance with real values stays private.

## Steps for the operator

Most important first. Replace `OWNER/REPO` by the name of the repository. Each command is the same as the switch it stands beside.

1. **Check the two credentials that can publish.** The API does not show them.
   - The owner's GitHub account: a passkey or an app as second factor under **Settings → Password and authentication**, and no old token under **Developer settings → Personal access tokens**.
   - The routine: **Allow unrestricted branch pushes** is off in its environment on claude.ai. This keeps a session on `claude/**` branches.
   - The Claude GitHub App: **Settings → Applications → Installed GitHub Apps → Claude → Configure**. Under **Repository access** choose this repository only. Under **Permissions** read whether **workflows** is among those with write access. If it is, a run can change a workflow. GitHub has no switch for a single permission of an app. What is left is to accept it, or to push with the synced `gh` token instead, whose rights `gh auth status` lists: it must not name `workflow`. That token reaches all your repositories, so it is the better way only if nothing else of value is there.
2. **Switch the default token of workflows to read.** **Settings → Actions → General → Workflow permissions**: choose read access, clear **Allow GitHub Actions to create and approve pull requests**, save. Nothing breaks, because every workflow names its own permissions.

   ```sh
   gh api -X PUT repos/OWNER/REPO/actions/permissions/workflow -f default_workflow_permissions=read -F can_approve_pull_request_reviews=false
   ```

3. **Switch on secret scanning and push protection.** **Settings → Advanced Security → Secret Protection**. One cost: GitHub then refuses a push that carries a string in the form of a key, also when it is a sample that a page printed. `publish_run.py push` then prints what GitHub names and how to take it out.

   ```sh
   gh api -X PATCH repos/OWNER/REPO -f 'security_and_analysis[secret_scanning][status]=enabled' -f 'security_and_analysis[secret_scanning_push_protection][status]=enabled'
   ```

4. **Ask for approval for every workflow of an outside contributor.** **Settings → Actions → General → Approval for running fork pull request workflows from contributors**: **Require approval for all external contributors**.

   ```sh
   gh api -X PUT repos/OWNER/REPO/actions/permissions/fork-pr-contributor-approval -f approval_policy=all_external_contributors
   ```

5. **Protect `gh-pages` against deletion.** **Settings → Rules → Rulesets → New branch ruleset**: name `pages-protect`, enforcement **Active**, target `gh-pages`, tick **Restrict deletions** only. Leave **Block force pushes** off, because each deploy is one.
6. **Try code scanning.** **Settings → Advanced Security → Code scanning → Set up → Default**, for Python, JavaScript and Actions. If GitHub refuses it because only local actions are allowed, leave it off. Opening the repository to outside actions would cost more than it gives.

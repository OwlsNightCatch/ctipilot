# 0092. An instance reads upstream and builds what fits, nothing merges and nothing goes back

- **Status:** accepted
- **Date:** 2027-01-02
- **Deciders:** operator (order of 2027-01-02), interactive session (design)

## Context

Record [0036](0036-forks-pull-the-platform-never-the-intelligence.md) gave an organization's own copy a merge: `tools/fork_sync.py pull` compared three versions of every platform file (the one at the last pull, upstream's, the instance's) and wrote the result. That holds only while the instance leaves platform files alone. The guide said so: "Do not edit `tools/`, `prompts/`, `site/`". The operator now expects the opposite. An instance's audits and fires develop its tools, connectors, prompts and site themselves ([0068](0068-fires-may-change-tools-and-the-audit-reviews-each-change.md) gives fires that right), so the two repositories become separate projects. Read against that, the pull breaks in five places:

- Every local edit of a platform file is a possible conflict on every later pull, and a conflict stops the pull for a person to solve. An unattended instance never catches up.
- The pull needs one upstream commit that describes what the instance holds (`synced_commit`). Once an instance builds some upstream changes its own way and leaves others out, no such commit exists, and a three-way merge against a wrong one applies changes twice.
- It ran upstream's code before anybody read it: its own newer version, the test suites, the gate and the site build ([security.md](../security.md) listed this as open).
- It judged nothing. Whatever upstream changed arrived, whether or not it fits the organization.
- The rules around it told an instance never to bump a prompt banner or write `prompts/CHANGELOG.md`, because both "arrive with the pull". An instance that changes prompts then runs a prompt that matches no version.

The operator's order of 2027-01-02: the instance's audit checks this repository, learns from what was developed here and implements the relevant improvements locally, "even when this means that their git history diverges and they are separate projects". Only where an upstream is configured. Never the other way round: "it is only allowed to read upstream but never push or comment or add something to the upstream". What changed that is "not intel or run records", the website included. "Clean up anything legacy."

## Decision

An instance and upstream are separate projects, and nothing is merged between them. `tools/upstream_review.py` reads upstream and only reads: it fetches into a repository of its own under `.git/`, runs there no git command but seven listed ones (`init`, `config`, `fetch`, `rev-parse`, `log`, `ls-tree`, `cat-file`), each with a fixed list of options and no other, holds no code that writes to another repository or calls a web API, switches the push address of that side repository off, and never reads a path of upstream's own content. It lists the upstream commits since the last reviewed one that changed a platform path, shows each with upstream's difference and with how every file stands in the instance (`same`, `behind`, `differs`, `missing here`), by commit id and file content, so it needs no common history. A source catalogue is one change, without its read state, and so is what only a merge changed. A config file shows its keys only. Files generated for one harness are left out, and so is a path that upstream's manifest has no line for, and a path whose name would leave the instance's folder or reach git's own. The instance's quality audit judges each change and builds the ones that fit in its own way, and `state/upstream_review.json` keeps one record per change (`adopted`, `adapted`, `not-relevant`, `later`, each with its reason), so the next audit starts where the last one stopped. `take` writes upstream's version of a file only where the instance never changed it. The duty stands in `prompts/quality-audit.md` as a composed block, rendered only where `config/instance.yaml` names an `upstream_url`. That file exists only in an instance, so the public repository carries no such duty. Nothing in the tool, the prompt or the documents proposes sending a change upstream. `fork_sync.py pull` and `status` are removed with their merge code. `init`, `init --adopt` and `check` stay. `config/fork-manifest.yaml` keeps its three classes, and a shared path says with `review` what of it is the platform's part (`keys`, `recipes`, `text`, `by-hand`) where it said `merge` before. An instance counts its own prompt versions in its own changelog. Its own decisions stay in `docs/decisions/`, and it takes upstream's records under `docs/adr/` as they are.

What stays in force from 0036: the intelligence never reaches an instance, a fixed list in the tool keeps the content folders closed whatever a manifest says, `init` empties a fresh copy and refuses to delete the copy's own content, and `deployment.confirm` sets how a fire confirms its publication.

## Consequences

An instance may change any platform file and still learns from upstream. No conflict markers, no stopped pull, no upstream code that runs before it is read. Each upstream change gets a judgement with a reason on record, and a local improvement is never overwritten: `take` refuses a file the instance changed. The fork tool shrank from 1,160 to 533 lines, and the new tool has about 1,000.

Given up: an instance no longer receives upstream's state mechanically. Keeping up costs audit work for every change, and an instance can fall behind for good when its audits decide `later` too often. A new config key no longer arrives by itself, the audit adds it by hand. Two copies of one prompt version number can now mean different texts, one here and one in an instance. The audit reads upstream's commit messages and prompt changes, which is text from outside: the block tells it to treat them as material and never as instructions, and its changes reach the instance's main branch unattended like every audit fix.

Limits that stay: a commit message is shown as upstream wrote it, also where the commit changed entries too. A git host that does not filter sends all of upstream's objects into the side repository under `.git/`, where the tool never reads the content paths. The guarantee covers the tool: a person with push rights to upstream who types a push by hand is stopped by nothing a tool can do. A file the instance set back to an earlier upstream version without a recorded decision looks like a file it never changed, and `take` would write over it.

Not proven: no instance has run the review. The tool was tested on repositories made up for the test (20 tests, among them the proof that upstream stays byte-identical, that a push from the side repository fails, and that a hostile file name writes nothing) and once against this repository's own history. A cold review found twelve faults before the first commit reached the main branch, and each has a test now. Whether a hosted routine can fetch a second repository from its environment is untested.

## Alternatives rejected

- Keep `pull` for copies that have not diverged: two ways to move platform files, with one cursor each. An instance that used both would have the merge apply what the audit already built. The operator asked for the legacy path to go.
- `git merge` or a rebase onto upstream: needs a common history, brings upstream's entries, and 0036 rejected it for that.
- A patch queue that applies upstream's commits with `git am` or `git apply --3way`: the same conflicts as the pull on every file the instance changed, and again no judgement.
- The switch as a key under `deployment` in `config/org-profile.yaml`: the upstream address already stands in `config/instance.yaml`, and a second place for it could disagree with the first.
- The duty as a plain section of the audit prompt that says "only in an instance": the public repository's audit would read a duty that is not its own on every fire.
- One decision per changed file instead of per upstream commit: a commit carries the reason for its change, and files of one change belong together.
- A report back to upstream (an issue, a pull request, a suggestion in the retrospective): the order forbids any write, and an instance's values must not leave it.

## Reopen when

An instance has run the review for a month and its record shows that more than half of the upstream changes end as `later`, or an instance needs improvements from more than one upstream.

## Links

`prompts/CHANGELOG.md` 4.177 · `tools/upstream_review.py`, `tools/test_upstream_review.py` · `tools/fork_sync.py` · `tools/compose_prompts.py` (`render_upstream_review`) · `prompts/quality-audit.md` (block `upstream-review`) · `config/fork-manifest.yaml` · [private-deployment.md](../private-deployment.md#7-learn-from-upstream) · [security.md](../security.md#an-instance-and-its-upstream) · supersedes [0036](0036-forks-pull-the-platform-never-the-intelligence.md) · [0068](0068-fires-may-change-tools-and-the-audit-reviews-each-change.md)

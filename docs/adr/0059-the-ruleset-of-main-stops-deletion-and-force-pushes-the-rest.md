# 0059. The ruleset of main stops deletion and force pushes, the rest is convention

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (order to build the findings of the architecture challenge, 2026-12-26), session_01L6RbRRbWAfC8x5A71Fd9eU (design)

## Context

`docs/operating.md` and `docs/operator-patches.md` said that the `main-protect` ruleset refuses a direct push to `main`. It does not. The GitHub API returns two rules for `main`: `deletion` and `non_fast_forward` (read on 2026-12-26). A normal push by any token that may write content goes through.

Two records leaned on the same picture. [0003](0003-feature-branch-and-auto-merge.md) calls the merge workflow the only thing that writes to `main`, while the weekly `source-health.yml` also pushes there (commit `ccc202ad`, 2026-12-20) and [0052](0052-a-computed-run-between-two-fires-commits-its-state-to-main.md) allows one more. [0038](0038-the-trust-boundary-of-a-fire.md) names the feature branch among the things that narrow ways in. A fire's branch merges on its own and the merge workflow runs no gate, so the branch is a trace and not a barrier. 11 of 83 intel runs since 10-01 changed a tool or a hook and merged unattended. No bad merge without a gate is on file.

## Decision

The documents say what is true. The ruleset stops the deletion of `main` and a force push. That nobody pushes to `main` directly is a convention that every session follows, and it stays a hard rule of this repository (`CLAUDE.md`). GitHub does not enforce it. A document claims a protection only when the API shows it. Whether to add a rule is the operator's choice. [operator-patches.md](../operator-patches.md) holds the steps, and when the rule changes the documents change in the same step.

## Consequences

The operator knows what protects `main`. Nothing becomes safer by this record alone. A rule would stop a slip and a direct push with a stolen token. It would not stop a fire that was taken over, because the merge workflow would still carry its branch to `main`. A rule without an exception for the workflows would stop every publication.

## Alternatives rejected

- A gate in the merge workflow, run with the tools of `main`: in a trial the released trees v4.159 and v4.161 failed the gate of their parent, because of a new prompt command and a new config key. A red gate at the merge also brings back the orphan branch of 2026-05-09, the reason for 0003.
- Hold changes to tools or prompts for a person: rejected in 0038, because fires may change them legitimately.
- Stop a push with undeclared changes to tools or prompts: an agent that was taken over can declare them too.
- Leave the documents: an operator who trusts them believes in a protection that does not exist.

## Reopen when

The operator adds the rule, the API shows other rules than the documents, or a commit reaches `main` by a direct push that no workflow made.

## Links

Amends [0003](0003-feature-branch-and-auto-merge.md) (what enforces its rule, and who else writes to `main`) and [0038](0038-the-trust-boundary-of-a-fire.md) (what the feature branch is worth) · [0052](0052-a-computed-run-between-two-fires-commits-its-state-to-main.md) · CHANGELOG 4.163 · `docs/operating.md` "Publishing chain" · `docs/operator-patches.md` · `.github/workflows/` · `docs/audits/2026-12-26-architecture-challenge.md` F5

# NNNN. `main` is protected as the documents say, or the documents say what is true

- **Status:** proposed
- **Date:** 2026-12-26
- **Deciders:** operator (pending), architecture challenge 2026-12-26

## Context

`docs/operating.md:45` and `docs/operator-patches.md:23` say that the `main-protect` ruleset refuses a direct push to `main`. The GitHub API returns two rules for `main`: `deletion` and `non_fast_forward` (lane I, repeated by the cold review and for this draft). Neither refuses a normal push. The weekly source health job pushes to `main` directly (commit `ccc202ad`, 2026-12-20). Any token that may write content can publish (lane I, question 4).

[0003](0003-feature-branch-and-auto-merge.md) describes the rule correctly. Its sentence that the merge workflow is "the only thing that writes to `main`" is not true for that job, and [0052](0052-a-computed-run-between-two-fires-commits-its-state-to-main.md) names the exception. [0038](0038-the-trust-boundary-of-a-fire.md) says that its rule on hostile pages "enforces nothing". The merge workflow runs no gate, and 11 of 83 intel runs since 10-01 changed a tool or hook and merged unattended (lane I). No page has addressed an agent in any run record, and no bad merge without a gate is on file (cold review, R13).

**Open question to the operator, not decided here.** Should `main` accept updates only from the workflows? The rule would need a bypass for the Actions token, because the source health job, the merge workflow and, once applied, the CVE watch push with it (lane I, P2).

## Decision

The two documents are corrected now. They say that a direct push to `main` is against the platform's policy, that the ruleset blocks only deletion and force pushes, and that GitHub does not refuse a normal push. The policy of 0003 stays: a session pushes only its feature branch. A document claims a protection only when the API shows it. If the operator adds the rule, the documents change in the same step.

## Consequences

The operator knows what protects `main` and can decide on the rule. Nothing becomes safer by this record alone. A hostile page that takes over a fire could still reach `main`, as 0038 says. What limits a fire's token is a routine setting outside the repository, which lane I did not test.

## Alternatives rejected

- A gate in the merge workflow, run with the tools of `main`: the cold review ran the parent's tools over two released trees, v4.159 and v4.161. Both pass their own gate and both fail the old one, because of a new prompt command and a new config key. The trial covers two platform releases and no intel fire. A red gate at the merge also rebuilds the orphan branch of 2026-05-09, the reason for 0003.
- Hold changes to tools or prompts for a person: rejected in 0038, because fires may change them legitimately. The 11 runs support that reason, and the reopen condition of 0038 is not met.
- Stop the push on undeclared changes to tools or prompts: an agent that was taken over can declare them too (lane J).
- Leave the documents: an operator who trusts them believes in a protection that does not exist.

## Reopen when

The operator decides on the rule, the API shows other rules than the documents, or a commit reaches `main` by a direct push that no workflow made.

## Links

Amends [0003](0003-feature-branch-and-auto-merge.md) and [0038](0038-the-trust-boundary-of-a-fire.md) · [0052](0052-a-computed-run-between-two-fires-commits-its-state-to-main.md) · `.github/workflows/auto-merge-claude.yml` · `.github/workflows/source-health.yml` · `work/architecture-challenge-2026-12-26/findings.ranked.md` R13 · `lanes/cold.md` R13

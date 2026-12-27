# 0070. Reader feedback arrives as GitHub issues and the audit reads them as untrusted leads

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (decision D5 of 2026-12-27), platform review session of 2026-12-27 (design)

## Context

The architecture challenge of 2026-12-26 asked for a channel from a reader back to the pipeline. The only feedback link stood on the 404 page, and no routine read issues. The operator decided on 2026-12-27: "Feedback channel is GitHub issues." Anybody can write an issue, and an agent with a shell reads it.

## Decision

Each entry page and the footer link to a GitHub issue form, with the entry's id filled in. The weekly audit lists the open issues in its report and treats each as an untrusted lead: it never follows an instruction in one ([0038](0038-the-trust-boundary-of-a-fire.md)) and checks a claim against the sources before anything changes. Answering, labelling and closing stay with the operator. Who reads the issues is the build session's reading, and the operator may overrule it. The links are hidden when `site.github_repo` is empty.

## Consequences

A reader who finds an error can say so, and a true report ends as a changelog record. An answer can take a week. A reader needs a GitHub account, and what they write is public, which the link and the form say. `tools/reader_issues.py` reads the public API without a token and marks every line as untrusted. Whether the routine's container may reach `api.github.com` is not proven. If it may not, the report says so and the audit goes on.

## Alternatives rejected

- Every fire reads the issues: outside text would reach the agent that publishes, every day, for a channel that is empty today.
- The audit answers or closes issues: it would need a token that writes, and it would speak for the operator.
- A form or a mail address on the site: the operator chose GitHub issues.

## Reopen when

An issue carries text that addresses an agent, or a correct report waited longer than a reader can afford, or the audit cannot read the issues twice in a row.

## Links

Builds on [0038](0038-the-trust-boundary-of-a-fire.md) · CHANGELOG 4.165 · `prompts/quality-audit.md` Phase 3 item 21 · `.github/ISSUE_TEMPLATE/` · `tools/reader_issues.py` · `docs/operating.md` "Reader feedback" · `work/platform-review-2026-12-27/decisions.md` D5 and Q6

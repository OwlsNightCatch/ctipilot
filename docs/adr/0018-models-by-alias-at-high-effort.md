# 0018. Sub-agents pin the sonnet alias, and effort is not lowered to save tokens

- **Status:** accepted
- **Date:** 2026-08-28
- **Deciders:** operator

## Context

On 2026-05-09 research and verification became named sub-agents with their own context, so that raw pages do not fill the main agent's context and the verifier cannot edit what it checks. A dated pin (`claude-sonnet-5`, v4.1) lasted one day, because it would have frozen the sub-agents on one generation. In December a cost review asked whether less reasoning would help: thinking was about 16% of one fire's Sonnet bill.

## Decision

`cti-research` and `cti-verification` pin the family alias `sonnet` and effort `xhigh`. The intel fire runs on the Sonnet family and the audit on the Opus family, both set in the routine and not in the repository. No text names a dated model id as a pin. Reasoning effort is never lowered to save tokens (operator, 2026-12-03), and no audit or retro proposes it again.

## Consequences

Sub-agents follow a new generation without a commit. Behaviour can therefore change overnight, so the audit runs a baseline when `model_id` changes. Settings keyed to exact ids fall behind: on 2026-12-23 a new id had no compaction window, and the main agent ran to 755K tokens.

## Alternatives rejected

- Dated model ids: they freeze the generation.
- `general-purpose` sub-agents: they carried the main agent's model, reloaded a long template each time and had write access.
- A lower effort level: the operator chose to keep the current effort.
- One model family for everything: the operator set Opus for the audit and Sonnet for the rest. The reason is not on record.

## Reopen when

The operator raises it. The measure is the audit's generation baseline (`prompts/quality-audit.md` Phase 3 item 9).

## Links

CHANGELOG 2.38, 4.1, 4.2, 4.13, 4.152, 4.155 · `.claude/agents/` · `.claude/memory/routine-model-assignment.md` · `.claude/memory/operator-directive-2026-12-03-effort.md`

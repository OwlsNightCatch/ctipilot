# Context-cost anatomy of fire 2026-12-02T1611Z-intel

The validation fire's session, 1,803 user/assistant transcript events read through `list_events` (23 pages). Read-only analysis.

## Method and what is measured

- **Measured** (exact, from the transcript): API calls per agent (unique `message.id`), tool calls, tool_use blocks per call, every tool result's size in characters, the order in which results arrived, and each call's `usage` (cache_read + cache_creation + input = the context the call processed).
- **Measured total, estimated split**: each agent's summed context tokens over all its calls is exact. It is split into (a) the fixed prefix present at call 1 (system prompt, tool schemas, CLAUDE.md/memory, agent definition) times the number of calls (measured), and (b) every later addition times the number of calls that re-read it. The token size of each addition is estimated as characters / 2.27 (a regression of measured per-call token growth on visible characters over the calls that followed a call with no thinking block: tokens = 0.44 x chars + 365). Where a call's measured growth exceeds the visible characters, the remainder is booked as *unseen* (thinking blocks that stay in context, per-turn framing, injected reminders), thinking text is redacted in the stream, so it cannot be split further.
- **Weighted cost** of a tool result = its size x the number of the agent's API calls after it arrived (each re-reads it from cache). Reported both in character-turns (measured) and in estimated token-reads (char-turns / 2.27).
- Cache reads in the result event (main 34.6M, all Sonnet 115.75M) match the sums of `cache_read_input_tokens` here exactly (main 34,605,083, the six sub-agents 81,147,961). The result event's "129 turns" counts something else: the main agent made **101** API calls.

## 1. Agents and their context

Sub-agent messages do appear in the stream: every sub-agent event carries `agent_id`, `subagent_type`, `task_description` and `parent_tool_use_id`. All analysis below is per agent.

| agent | type | API calls | tool calls | prefix at call 1 (tok) | final context (tok) | sum cache_read (tok) | sum context processed (tok) | prefix x calls | share of sum | tool-result chars | unseen tokens added (est.) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| main | main | 101 | 128 | 81,460 | 479,036 | 34,605,083 | 35,084,319 | 8,227,460 | 23.5% | 525,601 | 97,737 |
| S1 | cti-research | 120 | 135 | 37,771 | 322,756 | 24,212,832 | 24,535,826 | 4,532,520 | 18.5% | 402,190 | 64,709 |
| S2 | cti-research | 76 | 87 | 37,771 | 267,343 | 12,898,690 | 13,166,183 | 2,870,596 | 21.8% | 347,477 | 44,841 |
| S3 | cti-research | 63 | 85 | 37,771 | 264,397 | 10,189,383 | 10,453,904 | 2,379,573 | 22.8% | 386,135 | 27,531 |
| S4 | cti-research | 69 | 97 | 37,771 | 231,957 | 10,246,752 | 10,478,845 | 2,606,199 | 24.9% | 318,249 | 32,435 |
| verify.iter1 | cti-verification | 63 | 71 | 34,265 | 284,460 | 11,652,500 | 11,937,084 | 2,158,695 | 18.1% | 391,680 | 56,893 |
| verify.iter2 | cti-verification | 70 | 72 | 34,265 | 271,473 | 11,947,804 | 12,200,236 | 2,398,550 | 19.7% | 369,123 | 57,430 |
| **all** | | 562 | 675 | | | 115,753,044 | 117,856,397 | 25,173,593 | 21.4% | | |

The main agent's prefix at call 1 is 81,460 tokens for a 39-character prompt ("Read prompts/cti-run.md and execute it."): system prompt, tool schemas (built-in plus MCP servers), CLAUDE.md and memory. The research sub-agents start at 37,771 tokens and the verifiers at 34,265 tokens before their 104/124-character spawn prompt. These prefixes are not visible in the stream, their size is measured from `usage`.

## 2. Batching: tool_use blocks per API call

| agent | 0 tools | 1 | 2 | 3 | 4 | 5+ | calls with >=2 | mean per call |
|---|---|---|---|---|---|---|---|---|
| main | 1 | 85 | 9 | 2 | 1 | 3 | 15 (14.9%) | 1.27 |
| S1 | 0 | 106 | 13 | 1 | 0 | 0 | 14 (11.7%) | 1.12 |
| S2 | 0 | 65 | 11 | 0 | 0 | 0 | 11 (14.5%) | 1.14 |
| S3 | 0 | 46 | 12 | 5 | 0 | 0 | 17 (27.0%) | 1.35 |
| S4 | 0 | 41 | 28 | 0 | 0 | 0 | 28 (40.6%) | 1.41 |
| verify.iter1 | 0 | 55 | 8 | 0 | 0 | 0 | 8 (12.7%) | 1.13 |
| verify.iter2 | 0 | 68 | 2 | 0 | 0 | 0 | 2 (2.9%) | 1.03 |

Most multi-call batching is inside one Bash call (several commands chained with `;`/`&&` or a `for` loop), which this table does not see: it counts tool_use blocks only.

## 3. Where each agent's summed context comes from (est. token-reads, totals measured)

### main (101 calls, sum context 35,084,319 tokens)

| rank | source | n | chars | est. token-reads | share |
|---|---|---|---|---|---|
| 1 | fixed prefix (system prompt, tools, CLAUDE.md, measured) | 1 | 0 | 8,227,460 | 23.5% |
| 2 | unseen: thinking kept in context, framing, injected reminders (residual) | 100 | 0 | 5,127,292 | 14.6% |
| 3 | Read: prompts/cti-run.md | 3 | 130,347 | 5,088,779 | 14.5% |
| 4 | Read: work/*/prior_coverage_brief.md | 1 | 53,789 | 2,298,473 | 6.6% |
| 5 | assistant: tool_use input (Bash) | 90 | 119,044 | 2,291,323 | 6.5% |
| 6 | Bash: python inline: findings.*.yaml dump | 4 | 56,746 | 1,864,973 | 5.3% |
| 7 | Read: entries/** | 2 | 34,064 | 1,136,697 | 3.2% |
| 8 | user: sub-agent hand-back (agent-message) | 6 | 27,213 | 997,220 | 2.8% |
| 9 | Bash: tools/fetch_source.py extract | 5 | 28,092 | 811,984 | 2.3% |
| 10 | Read: work/*/dedup.txt | 1 | 22,942 | 783,897 | 2.2% |
| 11 | Bash: tools/entry_record.py outline | 15 | 23,741 | 677,858 | 1.9% |
| 12 | Bash: cat/sed/head/tail: work/*/slice.S*.md (after ls) | 1 | 15,824 | 662,238 | 1.9% |
| 13 | Bash: tools/fetch_source.py cached | 4 | 20,699 | 649,033 | 1.8% |
| 14 | assistant: tool_use input (Edit) | 21 | 19,415 | 539,718 | 1.5% |
| 15 | Bash: python inline: cached page-body slice | 1 | 15,500 | 443,919 | 1.3% |
| 16 | Bash: python inline: run-record parse | 1 | 9,529 | 390,395 | 1.1% |
| 17 | Bash: tools/entry_record.py path | 1 | 8,424 | 293,170 | 0.8% |
| 18 | Bash: tools/check_run.py | 5 | 10,615 | 260,133 | 0.7% |
| 19 | Read: site/taxonomy.yaml | 1 | 5,587 | 236,278 | 0.7% |
| 20 | assistant: tool_use input (Write) | 1 | 9,499 | 227,438 | 0.6% |
| 21 | Agent | 6 | 6,252 | 190,957 | 0.5% |
| 22 | user: task-notification | 6 | 5,053 | 146,727 | 0.4% |
| 23 | Bash: tools/run_record.py restamp | 1 | 8,032 | 141,533 | 0.4% |
| 24 | Bash: tools/source_health.py | 2 | 6,417 | 133,297 | 0.4% |
| 25 | Bash: cat/sed/head/tail: work/*/verification.* | 1 | 10,215 | 129,837 | 0.4% |
| 26 | Bash: tools/entry_record.py add | 2 | 4,728 | 123,822 | 0.4% |
| 27 | Bash: cat/sed/head/tail: work/*/spawn.* | 1 | 2,981 | 123,442 | 0.4% |
| 28 | Edit | 21 | 3,165 | 86,282 | 0.2% |
| 29 | Bash: tools/fetch_source.py cisa-kev | 1 | 2,514 | 77,524 | 0.2% |
| 30 | Bash: grep prompts/entry-template.md | 1 | 1,730 | 72,401 | 0.2% |

### S1 (120 calls, sum context 24,535,826 tokens)

| rank | source | n | chars | est. token-reads | share |
|---|---|---|---|---|---|
| 1 | fixed prefix (system prompt, tools, CLAUDE.md, measured) | 1 | 0 | 4,532,520 | 18.5% |
| 2 | unseen: thinking kept in context, framing, injected reminders (residual) | 119 | 0 | 3,479,141 | 14.2% |
| 3 | Bash: tools/fetch_source.py extract | 20 | 70,486 | 2,423,580 | 9.9% |
| 4 | Read: work/*/prior_coverage_brief.research.md | 1 | 39,883 | 2,073,213 | 8.4% |
| 5 | assistant: tool_use input (Bash) | 121 | 60,176 | 1,605,267 | 6.5% |
| 6 | Read: work/*/slice.S*.md | 1 | 26,171 | 1,360,431 | 5.5% |
| 7 | Bash: tools/fetch_source.py url | 8 | 29,477 | 1,125,903 | 4.6% |
| 8 | Bash: tools/coverage_lookup.py check | 14 | 36,165 | 1,058,816 | 4.3% |
| 9 | Bash: tools/claim.py | 7 | 19,671 | 733,107 | 3.0% |
| 10 | Bash: tools/fetch_source.py bsi-csaf | 2 | 14,808 | 677,171 | 2.8% |
| 11 | Bash: tools/fetch_source.py cached | 9 | 18,756 | 676,688 | 2.8% |
| 12 | Bash: tools/fetch_source.py ncsc-csh | 2 | 13,009 | 654,210 | 2.7% |
| 13 | WebSearch | 4 | 19,104 | 469,819 | 1.9% |
| 14 | Bash: tools/fetch_source.py cisa-kev | 3 | 9,553 | 446,478 | 1.8% |
| 15 | Bash: tools/fetch_source.py enisa-euvd | 4 | 9,304 | 427,871 | 1.7% |
| 16 | Bash: tools/fetch_source.py news-search | 11 | 14,360 | 379,483 | 1.5% |
| 17 | Bash: python inline: probe.json query | 2 | 8,164 | 374,773 | 1.5% |
| 18 | Bash: tools/fetch_source.py feed | 6 | 12,629 | 316,428 | 1.3% |

### S2 (76 calls, sum context 13,166,183 tokens)

| rank | source | n | chars | est. token-reads | share |
|---|---|---|---|---|---|
| 1 | fixed prefix (system prompt, tools, CLAUDE.md, measured) | 1 | 0 | 2,870,596 | 21.8% |
| 2 | unseen: thinking kept in context, framing, injected reminders (residual) | 75 | 0 | 1,792,089 | 13.6% |
| 3 | Bash: tools/fetch_source.py extract | 20 | 67,118 | 1,396,828 | 10.6% |
| 4 | Read: work/*/prior_coverage_brief.research.md | 1 | 39,883 | 1,300,151 | 9.9% |
| 5 | Read: work/*/slice.S*.md | 1 | 39,199 | 1,277,853 | 9.7% |
| 6 | Bash: tools/fetch_source.py url | 9 | 32,396 | 640,493 | 4.9% |
| 7 | assistant: tool_use input (Bash) | 71 | 37,226 | 582,728 | 4.4% |
| 8 | Bash: tools/fetch_source.py feed | 2 | 17,861 | 555,641 | 4.2% |
| 9 | Bash: tools/coverage_lookup.py check | 7 | 21,327 | 493,332 | 3.7% |
| 10 | Bash: grep prompts/cti-run.md | 2 | 11,234 | 310,268 | 2.4% |
| 11 | Bash: tools/fetch_source.py cached | 4 | 11,243 | 280,478 | 2.1% |
| 12 | WebSearch | 7 | 28,584 | 269,528 | 2.0% |
| 13 | Read: background-task output file (/tmp/.../tasks/*.output) | 1 | 9,237 | 219,735 | 1.7% |
| 14 | Bash: tools/fetch_source.py news-search | 9 | 11,985 | 210,155 | 1.6% |
| 15 | WebFetch | 3 | 12,708 | 201,009 | 1.5% |
| 16 | Bash: python inline: probe.json query | 2 | 11,241 | 193,341 | 1.5% |
| 17 | Bash: grep work/*/findings.*.yaml | 1 | 4,053 | 82,131 | 0.6% |
| 18 | Bash: cat/sed/head/tail: work/*/findings.*.yaml | 1 | 8,068 | 77,121 | 0.6% |

### S3 (63 calls, sum context 10,453,904 tokens)

| rank | source | n | chars | est. token-reads | share |
|---|---|---|---|---|---|
| 1 | fixed prefix (system prompt, tools, CLAUDE.md, measured) | 1 | 0 | 2,379,573 | 22.8% |
| 2 | Bash: tools/fetch_source.py extract | 25 | 136,943 | 2,273,663 | 21.7% |
| 3 | Read: work/*/prior_coverage_brief.research.md | 1 | 39,883 | 1,071,746 | 10.3% |
| 4 | Read: work/*/slice.S*.md | 1 | 28,242 | 758,926 | 7.3% |
| 5 | unseen: thinking kept in context, framing, injected reminders (residual) | 62 | 0 | 676,757 | 6.5% |
| 6 | Bash: tools/coverage_lookup.py check | 6 | 45,495 | 652,148 | 6.2% |
| 7 | assistant: tool_use input (Bash) | 72 | 37,337 | 427,835 | 4.1% |
| 8 | Bash: python inline: cached page-body slice | 4 | 22,400 | 303,810 | 2.9% |
| 9 | Bash: python inline: probe.json query | 2 | 12,061 | 301,919 | 2.9% |
| 10 | Bash: tools/fetch_source.py cached | 4 | 15,492 | 271,630 | 2.6% |
| 11 | WebFetch | 3 | 17,358 | 270,710 | 2.6% |
| 12 | WebSearch | 5 | 17,557 | 226,149 | 2.2% |
| 13 | Bash: tools/fetch_source.py url | 6 | 10,299 | 160,764 | 1.5% |
| 14 | Bash: tools/claim.py | 4 | 7,588 | 155,395 | 1.5% |
| 15 | assistant: tool_use input (Write) | 1 | 58,516 | 106,884 | 1.0% |
| 16 | Bash: grep: entries/** | 3 | 7,922 | 85,670 | 0.8% |
| 17 | Bash: python inline: other | 2 | 4,927 | 84,960 | 0.8% |
| 18 | Bash: cat/sed/head/tail: (other/scratch) | 2 | 2,556 | 47,073 | 0.5% |

### S4 (69 calls, sum context 10,478,845 tokens)

| rank | source | n | chars | est. token-reads | share |
|---|---|---|---|---|---|
| 1 | fixed prefix (system prompt, tools, CLAUDE.md, measured) | 1 | 0 | 2,606,199 | 24.9% |
| 2 | Bash: tools/fetch_source.py extract | 27 | 77,353 | 1,228,621 | 11.7% |
| 3 | Read: work/*/prior_coverage_brief.research.md | 1 | 39,883 | 1,177,163 | 11.2% |
| 4 | unseen: thinking kept in context, framing, injected reminders (residual) | 68 | 0 | 1,048,628 | 10.0% |
| 5 | Bash: tools/fetch_source.py news-search | 20 | 38,283 | 658,813 | 6.3% |
| 6 | WebSearch | 7 | 28,901 | 609,257 | 5.8% |
| 7 | Bash: python inline: sources.json query | 1 | 24,025 | 572,377 | 5.5% |
| 8 | assistant: tool_use input (Bash) | 83 | 33,369 | 534,267 | 5.1% |
| 9 | Bash: tools/coverage_lookup.py check | 7 | 27,112 | 515,428 | 4.9% |
| 10 | Read: work/*/slice.S*.md | 1 | 15,787 | 465,960 | 4.4% |
| 11 | Bash: tools/fetch_source.py url | 6 | 16,639 | 403,179 | 3.8% |
| 12 | Bash: tools/fetch_source.py cached | 5 | 15,234 | 193,051 | 1.8% |
| 13 | Bash: tools/fetch_source.py feed | 2 | 6,254 | 104,524 | 1.0% |
| 14 | Bash: grep (other) | 3 | 4,076 | 67,135 | 0.6% |
| 15 | Read: work/*/spawn.* | 1 | 2,211 | 66,233 | 0.6% |
| 16 | Read: background-task output file (/tmp/.../tasks/*.output) | 2 | 5,384 | 61,796 | 0.6% |
| 17 | Bash: grep work/*/findings.*.yaml | 2 | 3,437 | 28,989 | 0.3% |
| 18 | Bash: tools/fetch_source.py news-resolve | 2 | 1,597 | 28,167 | 0.3% |

### verify.iter1 (63 calls, sum context 11,937,084 tokens)

| rank | source | n | chars | est. token-reads | share |
|---|---|---|---|---|---|
| 1 | fixed prefix (system prompt, tools, CLAUDE.md, measured) | 1 | 0 | 2,158,695 | 18.1% |
| 2 | Read: entries/** | 3 | 77,397 | 1,975,790 | 16.6% |
| 3 | unseen: thinking kept in context, framing, injected reminders (residual) | 62 | 0 | 1,712,014 | 14.3% |
| 4 | Read: work/*/scope.iter*.yaml | 2 | 61,525 | 1,628,037 | 13.6% |
| 5 | Read: work/*/quote-bodies/* (cached page bodies) | 1 | 41,507 | 904,402 | 7.6% |
| 6 | Bash: git diff | 2 | 30,431 | 760,275 | 6.4% |
| 7 | Bash: cat/sed/head/tail: work/*/quote-bodies/* (cached page bodies) | 8 | 39,666 | 724,221 | 6.1% |
| 8 | Bash: python inline: cached page-body slice | 7 | 21,131 | 436,841 | 3.7% |
| 9 | assistant: tool_use input (Bash) | 61 | 56,100 | 362,092 | 3.0% |
| 10 | Bash: cat/sed/head/tail: work/*/dedup.txt | 1 | 23,207 | 259,850 | 2.2% |
| 11 | Bash: cat/sed/head/tail: (other/scratch) | 3 | 10,816 | 177,293 | 1.5% |
| 12 | Bash: grep (other) | 7 | 9,640 | 145,779 | 1.2% |
| 13 | Read: runs/** | 1 | 17,782 | 133,169 | 1.1% |
| 14 | Bash: tools/fetch_source.py extract | 7 | 13,547 | 129,425 | 1.1% |
| 15 | Bash: tools/fetch_source.py cached | 6 | 5,903 | 122,872 | 1.0% |
| 16 | Bash: tools/fetch_source.py cisa-kev | 2 | 3,166 | 68,285 | 0.6% |
| 17 | Bash: tools/coverage_lookup.py brief | 1 | 12,808 | 56,423 | 0.5% |
| 18 | Read: work/*/spawn.* | 1 | 1,703 | 46,514 | 0.4% |

### verify.iter2 (70 calls, sum context 12,200,236 tokens)

| rank | source | n | chars | est. token-reads | share |
|---|---|---|---|---|---|
| 1 | fixed prefix (system prompt, tools, CLAUDE.md, measured) | 1 | 0 | 2,398,550 | 19.7% |
| 2 | Read: persisted oversize tool output (tool-results/*.txt) | 2 | 96,042 | 2,390,865 | 19.6% |
| 3 | unseen: thinking kept in context, framing, injected reminders (residual) | 69 | 0 | 1,802,568 | 14.8% |
| 4 | Bash: tools/fetch_source.py cached | 15 | 48,176 | 891,324 | 7.3% |
| 5 | Bash: git diff | 2 | 33,099 | 796,334 | 6.5% |
| 6 | Bash: python inline: verifier scope query | 3 | 30,702 | 650,158 | 5.3% |
| 7 | Bash: cat/sed/head/tail: ? (after ls) | 2 | 21,131 | 570,935 | 4.7% |
| 8 | Bash: shell misc | 8 | 33,147 | 483,623 | 4.0% |
| 9 | Bash: tools/fetch_source.py extract | 12 | 27,097 | 477,391 | 3.9% |
| 10 | Bash: cat/sed/head/tail: entries/** | 3 | 17,741 | 413,093 | 3.4% |
| 11 | Bash: cat/sed/head/tail: work/*/quote-bodies/* (cached page bodies) | 4 | 16,968 | 411,469 | 3.4% |
| 12 | assistant: tool_use input (Bash) | 66 | 50,218 | 380,802 | 3.1% |
| 13 | Bash: python inline: other | 1 | 9,684 | 153,579 | 1.3% |
| 14 | Bash: tools/coverage_lookup.py check | 2 | 13,526 | 105,936 | 0.9% |
| 15 | Read: work/*/spawn.* | 1 | 2,476 | 75,262 | 0.6% |
| 16 | Bash: cat/sed/head/tail: work/*/verification.* | 2 | 3,304 | 64,024 | 0.5% |
| 17 | Bash: grep (other) | 3 | 5,374 | 59,381 | 0.5% |
| 18 | WebSearch | 1 | 4,290 | 26,458 | 0.2% |

## 4. Main agent: tool results

### By tool

| tool | results | chars | char-turns (weighted) | est. token-reads |
|---|---|---|---|---|
| Read | 10 | 254,982 | 23,331,865 | 9,610,485 |
| Bash | 90 | 261,005 | 17,995,349 | 7,537,053 |
| Agent | 6 | 6,252 | 433,472 | 190,957 |
| Edit | 21 | 3,165 | 195,860 | 86,282 |
| Write | 1 | 197 | 10,835 | 4,717 |

### By command class (ranked by weighted cost)

| class | results | chars | char-turns | est. token-reads | share of main sum context |
|---|---|---|---|---|---|
| Read: prompts/cti-run.md | 3 | 130,347 | 12,938,342 | 5,088,779 | 14.5% |
| Read: work/*/prior_coverage_brief.md | 1 | 53,789 | 5,217,533 | 2,298,473 | 6.6% |
| Bash: python inline: findings.*.yaml dump | 4 | 56,746 | 4,539,447 | 1,864,973 | 5.3% |
| Read: entries/** | 2 | 34,064 | 2,580,303 | 1,136,697 | 3.2% |
| Bash: tools/fetch_source.py extract | 5 | 28,092 | 2,086,283 | 811,984 | 2.3% |
| Read: work/*/dedup.txt | 1 | 22,942 | 1,904,186 | 783,897 | 2.2% |
| Bash: tools/entry_record.py outline | 15 | 23,741 | 1,538,738 | 677,858 | 1.9% |
| Bash: cat/sed/head/tail: work/*/slice.S*.md (after ls) | 1 | 15,824 | 1,503,280 | 662,238 | 1.9% |
| Bash: tools/fetch_source.py cached | 4 | 20,699 | 1,473,304 | 649,033 | 1.8% |
| Bash: python inline: cached page-body slice | 1 | 15,500 | 1,240,000 | 443,919 | 1.3% |
| Bash: python inline: run-record parse | 1 | 9,529 | 886,197 | 390,395 | 1.1% |
| Bash: tools/entry_record.py path | 1 | 8,424 | 665,496 | 293,170 | 0.8% |
| Bash: tools/check_run.py | 5 | 10,615 | 664,163 | 260,133 | 0.7% |
| Read: site/taxonomy.yaml | 1 | 5,587 | 536,352 | 236,278 | 0.7% |
| Agent | 6 | 6,252 | 433,472 | 190,957 | 0.5% |
| Bash: tools/run_record.py restamp | 1 | 8,032 | 321,280 | 141,533 | 0.4% |
| Bash: tools/source_health.py | 2 | 6,417 | 302,585 | 133,297 | 0.4% |
| Bash: cat/sed/head/tail: work/*/verification.* | 1 | 10,215 | 296,235 | 129,837 | 0.4% |
| Bash: tools/entry_record.py add | 2 | 4,728 | 281,077 | 123,822 | 0.4% |
| Bash: cat/sed/head/tail: work/*/spawn.* | 1 | 2,981 | 280,214 | 123,442 | 0.4% |
| Edit | 21 | 3,165 | 195,860 | 86,282 | 0.2% |
| Bash: tools/fetch_source.py cisa-kev | 1 | 2,514 | 175,980 | 77,524 | 0.2% |
| Bash: grep prompts/entry-template.md | 1 | 1,730 | 164,350 | 72,401 | 0.2% |
| Bash: shell misc | 4 | 3,663 | 163,635 | 68,647 | 0.2% |
| Bash: tools/fetch_source.py manifest | 1 | 1,904 | 156,128 | 68,779 | 0.2% |
| Bash: tools/build_prior_coverage.py | 1 | 1,535 | 150,430 | 60,758 | 0.2% |
| Bash: cat/sed/head/tail: prompts/entry-template.md | 1 | 1,323 | 124,362 | 54,785 | 0.2% |
| Bash: tools/wait_agents.py | 6 | 1,942 | 123,460 | 54,388 | 0.2% |
| Bash: tools/state_edit.py | 1 | 2,326 | 113,974 | 50,209 | 0.1% |
| Bash: tools/coverage_lookup.py check | 3 | 1,920 | 106,030 | 46,709 | 0.1% |
| Bash: cat/sed/head/tail: work/*/verification.* (after ls) | 1 | 5,766 | 92,256 | 38,040 | 0.1% |
| Read: work/*/state-brief.md | 1 | 919 | 89,143 | 39,270 | 0.1% |
| Bash: tools/attack_data.py | 1 | 1,099 | 85,722 | 37,763 | 0.1% |
| Bash: tools/plan_sweep.py | 1 | 778 | 74,688 | 32,902 | 0.1% |
| Bash: tools/kev_window_diff.py | 2 | 1,541 | 74,016 | 31,059 | 0.1% |
| Read: retros/** | 1 | 7,334 | 66,006 | 27,091 | 0.1% |
| Bash: tools/state_edit.py cve | 1 | 1,161 | 55,728 | 24,550 | 0.1% |
| Bash: tools/entry_record.py diff | 2 | 760 | 47,227 | 20,805 | 0.1% |
| Bash: tools/coverage_lookup.py entity | 1 | 745 | 41,720 | 18,379 | 0.1% |
| Bash: tools/run_record.py subagent | 1 | 305 | 26,840 | 11,824 | 0.0% |
| Bash: tools/state_edit.py source | 1 | 564 | 26,508 | 11,678 | 0.0% |
| Bash: tools/run_record.py verification | 2 | 1,655 | 24,665 | 10,866 | 0.0% |
| Bash: cat/sed/head/tail: work/*/verify.* (after ls) | 1 | 612 | 18,360 | 8,088 | 0.0% |
| Bash: tools/run_record.py facts | 2 | 1,158 | 15,162 | 6,679 | 0.0% |
| Bash: python inline: entry parse | 2 | 201 | 10,961 | 4,829 | 0.0% |
| Write | 1 | 197 | 10,835 | 4,717 | 0.0% |
| Bash: tools/run_record.py fill | 1 | 927 | 9,270 | 4,084 | 0.0% |
| Bash: tools/entry_record.py amend | 1 | 374 | 8,228 | 3,625 | 0.0% |
| Bash: grep (other) | 1 | 533 | 7,995 | 3,522 | 0.0% |
| Bash: tools/claim_ledger.py | 1 | 385 | 7,700 | 3,392 | 0.0% |
| Bash: tools/merge_state.py | 1 | 1,353 | 6,765 | 2,980 | 0.0% |
| Bash: tools/retro.py refresh | 1 | 532 | 3,192 | 1,406 | 0.0% |
| Bash: cat/sed/head/tail: work/*/records/zammad.newbody.md | 1 | 18 | 1,134 | 500 | 0.0% |
| Bash: tools/revision_watch.py | 1 | 48 | 384 | 169 | 0.0% |
| Bash: tools/run_record.py publish | 1 | 90 | 180 | 79 | 0.0% |

### 40 largest single tool results (main agent)

| # | arrived after call | calls after | tool | chars | char-turns | label |
|---|---|---|---|---|---|---|
| 1 | 1 | 100 | Read | 59,538 | 5,953,800 | `prompts/cti-run.md` |
| 2 | 4 | 97 | Read | 53,789 | 5,217,533 | `work/2026-12-02T1611Z-intel/prior_coverage_brief.md` |
| 3 | 2 | 99 | Read | 45,260 | 4,480,740 | `prompts/cti-run.md [off=393 lim=230]` |
| 4 | 25 | 76 | Read | 32,841 | 2,495,916 | `entries/2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach.md [off=None lim=330]` |
| 5 | 3 | 98 | Read | 25,549 | 2,503,802 | `prompts/cti-run.md [off=623 lim=240]` |
| 6 | 15 | 86 | Bash | 24,164 | 2,078,104 | `python3 - <<'EOF' import yaml,json d=yaml.safe_load(open('work/2026-12-02T1611Z-intel/findings.S1.ya` |
| 7 | 16 | 85 | Bash | 23,445 | 1,992,825 | `R=2026-12-02T1611Z-intel python3 tools/run_record.py subagent "$R" S1 --model-line "**Model:** Sonne` |
| 8 | 18 | 83 | Read | 22,942 | 1,904,186 | `work/2026-12-02T1611Z-intel/dedup.txt` |
| 9 | 20 | 81 | Bash | 16,265 | 1,317,465 | `R=2026-12-02T1611Z-intel && python3 tools/fetch_source.py --run "$R" --max-chars 16000 extract https` |
| 10 | 6 | 95 | Bash | 15,824 | 1,503,280 | `RUN_ID=2026-12-02T1611Z-intel && ls work/$RUN_ID; echo ---; head -40 work/$RUN_ID/slice.S1.md; echo ` |
| 11 | 21 | 80 | Bash | 15,500 | 1,240,000 | `R=2026-12-02T1611Z-intel && F=work/$R/quote-bodies/95ec67011d9ef705.extract.txt && python3 - <<'EOF'` |
| 12 | 28 | 73 | Bash | 13,159 | 960,607 | `python3 tools/entry_record.py outline 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-over` |
| 13 | 23 | 78 | Bash | 10,403 | 811,434 | `R=2026-12-02T1611Z-intel && python3 - <<'EOF' import re,subprocess,glob,os R='2026-12-02T1611Z-intel` |
| 14 | 72 | 29 | Bash | 10,215 | 296,235 | `cat work/2026-12-02T1611Z-intel/verification.iter1.findings.yaml` |
| 15 | 8 | 93 | Bash | 9,529 | 886,197 | `python3 - <<'EOF' import re t=open('runs/2026-12-02/2026-12-02T1507Z-intel.md').read() fm,body=t.spl` |
| 16 | 22 | 79 | Bash | 8,424 | 665,496 | `cat entries/2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial.md; python3 tools/entry_re` |
| 17 | 61 | 40 | Bash | 8,032 | 321,280 | `R=2026-12-02T1611Z-intel && python3 tools/run_record.py restamp "$R" 2>&1 \| tail -2; python3 tools/` |
| 18 | 55 | 46 | Bash | 7,961 | 366,206 | `python3 - <<'EOF' import yaml,json for s in ('S1','S2','S3','S4'):     d=yaml.safe_load(open(f'work/` |
| 19 | 20 | 81 | Bash | 7,434 | 602,154 | `R=2026-12-02T1611Z-intel && for u in https://zammad.com/en/product/releases/7-3-1 https://github.com` |
| 20 | 92 | 9 | Read | 7,334 | 66,006 | `retros/2026-12-02/2026-12-02T1611Z-intel.md` |
| 21 | 27 | 74 | Bash | 5,974 | 442,076 | `sed -n 5240,5290p tools/check_run.py; sed -n 5330,5346p tools/check_run.py; sed -n 5005,5025p tools/` |
| 22 | 85 | 16 | Bash | 5,766 | 92,256 | `R=2026-12-02T1611Z-intel && ls work/$R \| grep "verification.iter2"; cat work/$R/verification.iter2.` |
| 23 | 5 | 96 | Read | 5,587 | 536,352 | `site/taxonomy.yaml` |
| 24 | 47 | 54 | Bash | 4,374 | 236,196 | `R=2026-12-02T1611Z-intel && python3 tools/entry_record.py outline 2026-12-02/sophos-ctu-an-exposed-a` |
| 25 | 30 | 71 | Bash | 4,334 | 307,714 | `R=2026-12-02T1611Z-intel && F=$(python3 tools/fetch_source.py --run $R cached https://access.redhat.` |
| 26 | 29 | 72 | Bash | 4,255 | 306,360 | `R=2026-12-02T1611Z-intel && python3 - <<'EOF' import subprocess,re,json R='2026-12-02T1611Z-intel' d` |
| 27 | 43 | 58 | Bash | 3,749 | 217,442 | `R=2026-12-02T1611Z-intel && E=2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach && pyth` |
| 28 | 56 | 45 | Bash | 3,653 | 164,385 | `R=2026-12-02T1611Z-intel && python3 tools/source_health.py --only zammad-github-advisories,vates-sec` |
| 29 | 24 | 77 | Bash | 3,348 | 257,796 | `python3 tools/entry_record.py outline 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach` |
| 30 | 7 | 94 | Bash | 2,981 | 280,214 | `cat work/2026-12-02T1507Z-intel/spawn.S1.md 2>/dev/null \| head -60; ls work/2026-12-02T1507Z-intel ` |
| 31 | 63 | 38 | Bash | 2,941 | 111,758 | `R=2026-12-02T1611Z-intel && S=<harness temp>` |
| 32 | 51 | 50 | Bash | 2,764 | 138,200 | `python3 - <<'EOF' import json d=json.load(open('sources/sources.json')) srcs=d['sources'] if isinsta` |
| 33 | 31 | 70 | Bash | 2,514 | 175,980 | `R=2026-12-02T1611Z-intel && python3 tools/fetch_source.py --run $R --max-chars 0 cisa-kev 2>&1 \| gr` |
| 34 | 57 | 44 | Bash | 2,452 | 107,888 | `for f in entries/2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach.md entries/2026-11-2` |
| 35 | 52 | 49 | Bash | 2,326 | 113,974 | `python3 - <<'EOF' import json d=json.load(open('sources/sources.json')) srcs=d['sources'] if isinsta` |
| 36 | 37 | 64 | Bash | 2,248 | 143,872 | `sed -n 5296,5330p tools/check_run.py` |
| 37 | 19 | 82 | Bash | 1,904 | 156,128 | `R=2026-12-02T1611Z-intel && python3 - <<'EOF' import json R='2026-12-02T1611Z-intel' t={"run_id":R,"` |
| 38 | 6 | 95 | Bash | 1,730 | 164,350 | `grep -n '^## ' prompts/entry-template.md \| head -30; echo ---; sed -n 1,70p runs/2026-12-02/2026-12` |
| 39 | 73 | 28 | Bash | 1,707 | 47,796 | `R=2026-12-02T1611Z-intel && F=$(python3 tools/fetch_source.py --run $R cached https://access.redhat.` |
| 40 | 3 | 98 | Bash | 1,535 | 150,430 | `RUN_ID=2026-12-02T1611Z-intel && STARTED=$(cat work/$RUN_ID/main.started_at) && python3 tools/build_` |

### Assistant-side and injected content in the main context

| item | n | chars | est. token-reads |
|---|---|---|---|
| assistant: text | 11 | 2,645 | 27,063 |
| assistant: tool_use input (Agent) | 6 | 1,383 | 41,468 |
| assistant: tool_use input (Bash) | 90 | 119,044 | 2,291,323 |
| assistant: tool_use input (Edit) | 21 | 19,415 | 539,718 |
| assistant: tool_use input (Read) | 10 | 855 | 29,117 |
| assistant: tool_use input (Write) | 1 | 9,499 | 227,438 |
| user: first prompt | 1 | 39 | 1,735 |
| user: sub-agent hand-back (agent-message) | 6 | 27,213 | 997,220 |
| user: task-notification | 6 | 5,053 | 146,727 |

## 5. Sub-agents: tool results

### S1 (cti-research, 120 calls)

| class | results | chars | char-turns | est. token-reads | share of agent sum context |
|---|---|---|---|---|---|
| Bash: tools/fetch_source.py extract | 20 | 70,486 | 5,591,557 | 2,423,580 | 9.9% |
| Read: work/*/prior_coverage_brief.research.md | 1 | 39,883 | 4,706,194 | 2,073,213 | 8.4% |
| Read: work/*/slice.S*.md | 1 | 26,171 | 3,088,178 | 1,360,431 | 5.5% |
| Bash: tools/fetch_source.py url | 8 | 29,477 | 2,555,799 | 1,125,903 | 4.6% |
| Bash: tools/coverage_lookup.py check | 14 | 36,165 | 2,406,060 | 1,058,816 | 4.3% |
| Bash: tools/claim.py | 7 | 19,671 | 1,665,850 | 733,107 | 3.0% |
| Bash: tools/fetch_source.py cached | 9 | 18,756 | 1,550,651 | 676,688 | 2.8% |
| Bash: tools/fetch_source.py bsi-csaf | 2 | 14,808 | 1,537,178 | 677,171 | 2.8% |
| Bash: tools/fetch_source.py ncsc-csh | 2 | 13,009 | 1,519,407 | 654,210 | 2.7% |
| WebSearch | 4 | 19,104 | 1,099,342 | 469,819 | 1.9% |
| Bash: tools/fetch_source.py cisa-kev | 3 | 9,553 | 1,042,129 | 446,478 | 1.8% |
| Bash: tools/fetch_source.py enisa-euvd | 4 | 9,304 | 971,268 | 427,871 | 1.7% |
| Bash: tools/fetch_source.py news-search | 11 | 14,360 | 862,371 | 379,483 | 1.5% |
| Bash: python inline: probe.json query | 2 | 8,164 | 850,734 | 374,773 | 1.5% |
| Bash: tools/fetch_source.py feed | 6 | 12,629 | 718,291 | 316,428 | 1.3% |
| Bash: tools/fetch_source.py cert-eu | 1 | 7,234 | 629,358 | 277,250 | 1.1% |

Largest results by weighted cost:

| arrived after call | calls after | tool | chars | char-turns | label |
|---|---|---|---|---|---|
| 2 | 118 | Read | 39,883 | 4,706,194 | `work/2026-12-02T1611Z-intel/prior_coverage_brief.research.md` |
| 2 | 118 | Read | 26,171 | 3,088,178 | `work/2026-12-02T1611Z-intel/slice.S1.md` |
| 6 | 114 | Bash | 14,597 | 1,664,058 | `python3 tools/fetch_source.py --run 2026-12-02T1611Z-intel --max-chars 0 url --direct 'https://euvds` |
| 16 | 104 | Bash | 11,954 | 1,243,216 | `R=2026-12-02T1611Z-intel; for w in 4932 4934 4933 4916 4919 4925 4920 4926; do echo "=== WID-SEC-202` |
| 3 | 117 | Bash | 10,363 | 1,212,471 | `cat work/2026-12-02T1611Z-intel/kev-window.txt \| head -40; python3 tools/fetch_source.py --run 2026` |
| 3 | 117 | Bash | 8,636 | 1,010,412 | `python3 tools/fetch_source.py --run 2026-12-02T1611Z-intel --max-chars 4000 cisa-kev 2>&1 \| head -8` |
| 18 | 102 | Bash | 9,238 | 942,276 | `R=2026-12-02T1611Z-intel; python3 tools/claim.py $R S1 "saltproject.io advisory-3006-31-3007-18-3008` |
| 22 | 98 | Bash | 7,452 | 730,296 | `R=2026-12-02T1611Z-intel; for g in GHSA-825g-fp4p-9rf5 GHSA-58gc-x37j-xv3x GHSA-c35r-vv88-685j GHSA-` |
| 11 | 109 | Bash | 6,470 | 705,230 | `R=2026-12-02T1611Z-intel; for u in CERTFR-2026-AVI-1650 CERTFR-2026-AVI-1649 CERTFR-2026-AVI-1651 CE` |
| 13 | 107 | Bash | 6,090 | 651,630 | `python3 - <<'EOF' import json d=json.load(open('work/2026-12-02T1611Z-intel/probe.json')) print(type` |

### S2 (cti-research, 76 calls)

| class | results | chars | char-turns | est. token-reads | share of agent sum context |
|---|---|---|---|---|---|
| Bash: tools/fetch_source.py extract | 20 | 67,118 | 3,183,711 | 1,396,828 | 10.6% |
| Read: work/*/prior_coverage_brief.research.md | 1 | 39,883 | 2,951,342 | 1,300,151 | 9.9% |
| Read: work/*/slice.S*.md | 1 | 39,199 | 2,900,726 | 1,277,853 | 9.7% |
| Bash: tools/fetch_source.py url | 9 | 32,396 | 1,453,918 | 640,493 | 4.9% |
| Bash: tools/fetch_source.py feed | 2 | 17,861 | 1,261,306 | 555,641 | 4.2% |
| Bash: tools/coverage_lookup.py check | 7 | 21,327 | 1,119,863 | 493,332 | 3.7% |
| Bash: grep prompts/cti-run.md | 2 | 11,234 | 809,660 | 310,268 | 2.4% |
| Bash: tools/fetch_source.py cached | 4 | 11,243 | 636,685 | 280,478 | 2.1% |
| WebSearch | 7 | 28,584 | 616,050 | 269,528 | 2.0% |
| Read: background-task output file (/tmp/.../tasks/*.output) | 1 | 9,237 | 498,798 | 219,735 | 1.7% |
| Bash: tools/fetch_source.py news-search | 9 | 11,985 | 477,051 | 210,155 | 1.6% |
| WebFetch | 3 | 12,708 | 456,290 | 201,009 | 1.5% |
| Bash: python inline: probe.json query | 2 | 11,241 | 438,883 | 193,341 | 1.5% |
| Bash: grep work/*/findings.*.yaml | 1 | 4,053 | 186,438 | 82,131 | 0.6% |
| Bash: cat/sed/head/tail: work/*/findings.*.yaml | 1 | 8,068 | 177,496 | 77,121 | 0.6% |
| Read: work/*/spawn.* | 1 | 2,144 | 160,800 | 70,837 | 0.5% |

Largest results by weighted cost:

| arrived after call | calls after | tool | chars | char-turns | label |
|---|---|---|---|---|---|
| 2 | 74 | Read | 39,883 | 2,951,342 | `work/2026-12-02T1611Z-intel/prior_coverage_brief.research.md` |
| 2 | 74 | Read | 39,199 | 2,900,726 | `work/2026-12-02T1611Z-intel/slice.S2.md` |
| 5 | 71 | Bash | 17,686 | 1,255,706 | `R=2026-12-02T1611Z-intel; python3 tools/fetch_source.py --run $R --max-chars 3000 feed https://www.c` |
| 4 | 72 | Bash | 10,422 | 750,384 | `grep -n -i "standing policy watch" prompts/cti-run.md; sed -n 339,400p prompts/cti-run.md \| cut -c1` |
| 6 | 70 | Bash | 9,017 | 631,190 | `R=2026-12-02T1611Z-intel; python3 tools/coverage_lookup.py check $R https://www.bacs.admin.ch/de/26w` |
| 22 | 54 | Read | 9,237 | 498,798 | `<harness temp>` |
| 8 | 68 | Bash | 7,181 | 488,308 | `R=2026-12-02T1611Z-intel; python3 tools/fetch_source.py --run $R --max-chars 7000 extract "https://w` |
| 13 | 63 | Bash | 7,591 | 478,233 | `R=2026-12-02T1611Z-intel; F=$(python3 tools/fetch_source.py --run $R cached https://www.bacs.admin.c` |
| 37 | 39 | Bash | 10,757 | 419,523 | `python3 - <<'EOF' import json p=json.load(open('work/2026-12-02T1611Z-intel/probe.json')) for k in (` |
| 9 | 67 | Bash | 6,169 | 413,323 | `R=2026-12-02T1611Z-intel; python3 tools/fetch_source.py --run $R --max-chars 9000 extract https://ww` |

### S3 (cti-research, 63 calls)

| class | results | chars | char-turns | est. token-reads | share of agent sum context |
|---|---|---|---|---|---|
| Bash: tools/fetch_source.py extract | 25 | 136,943 | 5,688,543 | 2,273,663 | 21.7% |
| Read: work/*/prior_coverage_brief.research.md | 1 | 39,883 | 2,432,863 | 1,071,746 | 10.3% |
| Read: work/*/slice.S*.md | 1 | 28,242 | 1,722,762 | 758,926 | 7.3% |
| Bash: tools/coverage_lookup.py check | 6 | 45,495 | 1,579,204 | 652,148 | 6.2% |
| Bash: python inline: cached page-body slice | 4 | 22,400 | 818,212 | 303,810 | 2.9% |
| Bash: python inline: probe.json query | 2 | 12,061 | 711,688 | 301,919 | 2.9% |
| Bash: tools/fetch_source.py cached | 4 | 15,492 | 680,361 | 271,630 | 2.6% |
| WebFetch | 3 | 17,358 | 624,888 | 270,710 | 2.6% |
| WebSearch | 5 | 17,557 | 527,372 | 226,149 | 2.2% |
| Bash: tools/fetch_source.py url | 6 | 10,299 | 364,934 | 160,764 | 1.5% |
| Bash: tools/claim.py | 4 | 7,588 | 361,532 | 155,395 | 1.5% |
| Bash: grep: entries/** | 3 | 7,922 | 221,373 | 85,670 | 0.8% |
| Bash: python inline: other | 2 | 4,927 | 204,894 | 84,960 | 0.8% |
| Bash: cat/sed/head/tail: (other/scratch) | 2 | 2,556 | 106,856 | 47,073 | 0.5% |
| Read: work/*/spawn.* | 1 | 1,628 | 100,936 | 44,465 | 0.4% |
| Bash: tools/coverage_lookup.py entity | 2 | 4,441 | 67,318 | 29,656 | 0.3% |

Largest results by weighted cost:

| arrived after call | calls after | tool | chars | char-turns | label |
|---|---|---|---|---|---|
| 2 | 61 | Read | 39,883 | 2,432,863 | `work/2026-12-02T1611Z-intel/prior_coverage_brief.research.md` |
| 2 | 61 | Read | 28,242 | 1,722,762 | `work/2026-12-02T1611Z-intel/slice.S3.md` |
| 4 | 59 | Bash | 11,972 | 706,348 | `python3 - <<'EOF' import json p=json.load(open('work/2026-12-02T1611Z-intel/probe.json')) pr=p['prob` |
| 10 | 53 | Bash | 12,490 | 661,970 | `R=2026-12-02T1611Z-intel && python3 tools/fetch_source.py --run $R --max-chars 16000 extract https:/` |
| 13 | 50 | Bash | 11,249 | 562,450 | `R=2026-12-02T1611Z-intel && python3 tools/fetch_source.py --run $R --max-chars 14000 extract https:/` |
| 11 | 52 | Bash | 10,456 | 543,712 | `R=2026-12-02T1611Z-intel && f=$(python3 tools/fetch_source.py --run $R cached https://www.island.io/` |
| 13 | 50 | Bash | 10,183 | 509,150 | `R=2026-12-02T1611Z-intel && python3 tools/fetch_source.py --run $R --max-chars 10000 extract https:/` |
| 28 | 35 | Bash | 14,509 | 507,815 | `R=2026-12-02T1611Z-intel && python3 tools/coverage_lookup.py check $R "Sophos ARTEX" https://www.sop` |
| 14 | 49 | Bash | 9,759 | 478,191 | `R=2026-12-02T1611Z-intel && python3 tools/coverage_lookup.py check $R "Zero Energy" "AISI" "GPT-6 As` |
| 29 | 34 | Bash | 14,000 | 476,000 | `python3 - <<'EOF' t=open('/home/user/ctipilot/work/2026-12-02T1611Z-intel/quote-bodies/95ec67011d9ef` |

### S4 (cti-research, 69 calls)

| class | results | chars | char-turns | est. token-reads | share of agent sum context |
|---|---|---|---|---|---|
| Bash: tools/fetch_source.py extract | 27 | 77,353 | 2,835,265 | 1,228,621 | 11.7% |
| Read: work/*/prior_coverage_brief.research.md | 1 | 39,883 | 2,672,161 | 1,177,163 | 11.2% |
| Bash: tools/fetch_source.py news-search | 20 | 38,283 | 1,495,505 | 658,813 | 6.3% |
| WebSearch | 7 | 28,901 | 1,389,662 | 609,257 | 5.8% |
| Bash: python inline: sources.json query | 1 | 24,025 | 1,321,375 | 572,377 | 5.5% |
| Bash: tools/coverage_lookup.py check | 7 | 27,112 | 1,195,514 | 515,428 | 4.9% |
| Read: work/*/slice.S*.md | 1 | 15,787 | 1,057,729 | 465,960 | 4.4% |
| Bash: tools/fetch_source.py url | 6 | 16,639 | 915,217 | 403,179 | 3.8% |
| Bash: tools/fetch_source.py cached | 5 | 15,234 | 438,225 | 193,051 | 1.8% |
| Bash: tools/fetch_source.py feed | 2 | 6,254 | 237,270 | 104,524 | 1.0% |
| Bash: grep (other) | 3 | 4,076 | 152,396 | 67,135 | 0.6% |
| Read: work/*/spawn.* | 1 | 2,211 | 150,348 | 66,233 | 0.6% |
| Read: background-task output file (/tmp/.../tasks/*.output) | 2 | 5,384 | 140,278 | 61,796 | 0.6% |
| Bash: grep work/*/findings.*.yaml | 2 | 3,437 | 65,804 | 28,989 | 0.3% |
| Bash: tools/fetch_source.py news-resolve | 2 | 1,597 | 63,939 | 28,167 | 0.3% |
| Bash: tools/fetch_source.py ico-uk | 1 | 1,156 | 58,956 | 25,972 | 0.2% |

Largest results by weighted cost:

| arrived after call | calls after | tool | chars | char-turns | label |
|---|---|---|---|---|---|
| 2 | 67 | Read | 39,883 | 2,672,161 | `work/2026-12-02T1611Z-intel/prior_coverage_brief.research.md` |
| 14 | 55 | Bash | 24,025 | 1,321,375 | `python3 - <<'EOF' import json d=json.load(open('sources/sources.json')) src=d['sources'] if isinstan` |
| 2 | 67 | Read | 15,787 | 1,057,729 | `work/2026-12-02T1611Z-intel/slice.S4.md` |
| 11 | 58 | Bash | 8,353 | 484,474 | `python3 tools/coverage_lookup.py check 2026-12-02T1611Z-intel "Accenture" "INC Ransom" https://www.c` |
| 5 | 64 | Bash | 6,727 | 430,528 | `python3 tools/fetch_source.py --run 2026-12-02T1611Z-intel --max-chars 6000 url --direct https://api` |
| 31 | 38 | Bash | 10,719 | 407,322 | `python3 tools/coverage_lookup.py check 2026-12-02T1611Z-intel "BACS" "AI-Agent" 2>&1 \| head -30; se` |
| 10 | 59 | Bash | 5,256 | 310,104 | `python3 tools/fetch_source.py --run 2026-12-02T1611Z-intel --max-chars 7000 extract https://www.blee` |
| 7 | 62 | WebSearch | 4,331 | 268,522 | `AIM Consulting SA Davesco Soragno attacco informatico banche clienti dati rubati` |
| 5 | 64 | WebSearch | 3,937 | 251,968 | `"AIM Consulting" Canobbio Aurora ransomware` |
| 20 | 49 | Bash | 4,794 | 234,906 | `f=$(python3 tools/fetch_source.py --run 2026-12-02T1611Z-intel cached https://ico.org.uk/action-weve` |

### verify.iter1 (cti-verification, 63 calls)

| class | results | chars | char-turns | est. token-reads | share of agent sum context |
|---|---|---|---|---|---|
| Read: entries/** | 3 | 77,397 | 4,485,044 | 1,975,790 | 16.6% |
| Read: work/*/scope.iter*.yaml | 2 | 61,525 | 3,740,047 | 1,628,037 | 13.6% |
| Read: work/*/quote-bodies/* (cached page bodies) | 1 | 41,507 | 2,448,913 | 904,402 | 7.6% |
| Bash: git diff | 2 | 30,431 | 1,725,824 | 760,275 | 6.4% |
| Bash: cat/sed/head/tail: work/*/quote-bodies/* (cached page bodies) | 8 | 39,666 | 1,643,981 | 724,221 | 6.1% |
| Bash: python inline: cached page-body slice | 7 | 21,131 | 991,628 | 436,841 | 3.7% |
| Bash: cat/sed/head/tail: work/*/dedup.txt | 1 | 23,207 | 626,589 | 259,850 | 2.2% |
| Bash: cat/sed/head/tail: (other/scratch) | 3 | 10,816 | 402,456 | 177,293 | 1.5% |
| Bash: grep (other) | 7 | 9,640 | 337,061 | 145,779 | 1.2% |
| Read: runs/** | 1 | 17,782 | 302,294 | 133,169 | 1.1% |
| Bash: tools/fetch_source.py extract | 7 | 13,547 | 293,794 | 129,425 | 1.1% |
| Bash: tools/fetch_source.py cached | 6 | 5,903 | 283,963 | 122,872 | 1.0% |
| Bash: tools/fetch_source.py cisa-kev | 2 | 3,166 | 155,006 | 68,285 | 0.6% |
| Bash: tools/coverage_lookup.py brief | 1 | 12,808 | 128,080 | 56,423 | 0.5% |
| Read: work/*/spawn.* | 1 | 1,703 | 105,586 | 46,514 | 0.4% |
| Bash: tools/coverage_lookup.py entity | 1 | 1,774 | 46,124 | 20,319 | 0.2% |

Largest results by weighted cost:

| arrived after call | calls after | tool | chars | char-turns | label |
|---|---|---|---|---|---|
| 5 | 58 | Read | 53,881 | 3,125,098 | `entries/2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach.md` |
| 2 | 61 | Read | 48,547 | 2,961,367 | `work/2026-12-02T1611Z-intel/scope.iter1.yaml` |
| 4 | 59 | Read | 41,507 | 2,448,913 | `work/2026-12-02T1611Z-intel/quote-bodies/95ec67011d9ef705.extract.txt` |
| 6 | 57 | Bash | 21,688 | 1,236,216 | `git diff -U0 --word-diff=plain HEAD -- entries/2026-10-02/zammad-cve-2026-102489-102490-exploited-di` |
| 7 | 56 | Read | 14,906 | 834,736 | `entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md` |
| 3 | 60 | Read | 12,978 | 778,680 | `work/2026-12-02T1611Z-intel/scope.iter1.yaml [off=500 lim=120]` |
| 36 | 27 | Bash | 23,207 | 626,589 | `cat work/2026-12-02T1611Z-intel/dedup.txt \| head -120; for e in 2026-10-22/artex-storm-0940-agentic` |
| 2 | 61 | Read | 8,610 | 525,210 | `entries/2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100.md` |
| 7 | 56 | Bash | 8,743 | 489,608 | `git diff -U0 --word-diff=plain HEAD -- entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-` |
| 13 | 50 | Bash | 9,000 | 450,000 | `cd /home/user/ctipilot/work/2026-12-02T1611Z-intel/quote-bodies && python3 - <<'EOF' t=open('c4ec591` |

### verify.iter2 (cti-verification, 70 calls)

| class | results | chars | char-turns | est. token-reads | share of agent sum context |
|---|---|---|---|---|---|
| Read: persisted oversize tool output (tool-results/*.txt) | 2 | 96,042 | 6,037,798 | 2,390,865 | 19.6% |
| Bash: tools/fetch_source.py cached | 15 | 48,176 | 2,051,567 | 891,324 | 7.3% |
| Bash: git diff | 2 | 33,099 | 1,807,679 | 796,334 | 6.5% |
| Bash: python inline: verifier scope query | 3 | 30,702 | 1,475,858 | 650,158 | 5.3% |
| Bash: cat/sed/head/tail: ? (after ls) | 2 | 21,131 | 1,328,478 | 570,935 | 4.7% |
| Bash: shell misc | 8 | 33,147 | 1,097,825 | 483,623 | 4.0% |
| Bash: tools/fetch_source.py extract | 12 | 27,097 | 1,083,677 | 477,391 | 3.9% |
| Bash: cat/sed/head/tail: entries/** | 3 | 17,741 | 993,389 | 413,093 | 3.4% |
| Bash: cat/sed/head/tail: work/*/quote-bodies/* (cached page bodies) | 4 | 16,968 | 948,028 | 411,469 | 3.4% |
| Bash: python inline: other | 1 | 9,684 | 348,624 | 153,579 | 1.3% |
| Bash: tools/coverage_lookup.py check | 2 | 13,526 | 240,907 | 105,936 | 0.9% |
| Read: work/*/spawn.* | 1 | 2,476 | 170,844 | 75,262 | 0.6% |
| Bash: cat/sed/head/tail: work/*/verification.* | 2 | 3,304 | 145,335 | 64,024 | 0.5% |
| Bash: grep (other) | 3 | 5,374 | 134,795 | 59,381 | 0.5% |
| WebSearch | 1 | 4,290 | 60,060 | 26,458 | 0.2% |
| Bash: tools/check_run.py | 1 | 1,508 | 18,096 | 7,972 | 0.1% |

Largest results by weighted cost:

| arrived after call | calls after | tool | chars | char-turns | label |
|---|---|---|---|---|---|
| 8 | 62 | Read | 54,445 | 3,375,590 | `<harness tool-results file>` |
| 6 | 64 | Read | 41,597 | 2,662,208 | `<harness tool-results file>` |
| 10 | 60 | Bash | 23,377 | 1,402,620 | `cd /home/user/ctipilot/work/2026-12-02T1611Z-intel && python3 - <<'EOF' import yaml d=yaml.safe_load` |
| 9 | 61 | Bash | 22,531 | 1,374,391 | `git diff -U0 --word-diff=plain HEAD -- entries/2026-10-02/zammad-cve-2026-102489-102490-exploited-di` |
| 2 | 68 | Bash | 18,033 | 1,226,244 | `cd /home/user/ctipilot/work/2026-12-02T1611Z-intel && ls; head -50 scope.iter2.yaml; cat remediation` |
| 3 | 67 | Bash | 8,356 | 559,852 | `cat entries/2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100.md` |
| 15 | 55 | Bash | 8,863 | 487,465 | `cd /home/user/ctipilot/work/2026-12-02T1611Z-intel/quote-bodies && sed -n 1,200p 3449ea6b5597f2ea.ex` |
| 29 | 41 | Bash | 10,568 | 433,288 | `git diff -U0 --word-diff=plain HEAD -- entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-` |
| 34 | 36 | Bash | 9,684 | 348,624 | `python3 - <<'EOF' import json,re s=open('work/2026-12-02T1611Z-intel/verify.iter2.rh_api.txt').read(` |
| 49 | 21 | Bash | 16,264 | 341,544 | `echo "$(date -u +%FT%TZ) nfs2root done; start sophos/runrecord" >> work/2026-12-02T1611Z-intel/verif` |

## 6. All agents together: command classes ranked by est. token-reads

Sum context processed by all seven agents (measured): 117,856,397 tokens.

| rank | class | results | chars | est. token-reads | share of all | agents |
|---|---|---|---|---|---|---|
| 1 | fixed prefix (system prompt, tools, CLAUDE.md, measured) | 7 | 0 | 25,173,593 | 21.4% | S1, S2, S3, S4, main, verify.iter1, verify.iter2 |
| 2 | unseen: thinking kept in context, framing, injected reminders (residual) | 0 | 0 | 15,638,489 | 13.3% | S1, S2, S3, S4, main, verify.iter1, verify.iter2 |
| 3 | Bash: tools/fetch_source.py extract | 116 | 420,636 | 8,741,491 | 7.4% | S1, S2, S3, S4, main, verify.iter1, verify.iter2 |
| 4 | assistant: tool_use input (Bash) | 564 | 393,470 | 6,184,316 | 5.2% | S1, S2, S3, S4, main, verify.iter1, verify.iter2 |
| 5 | Read: work/*/prior_coverage_brief.research.md | 4 | 159,532 | 5,622,273 | 4.8% | S1, S2, S3, S4 |
| 6 | Read: prompts/cti-run.md | 3 | 130,347 | 5,088,779 | 4.3% | main |
| 7 | Read: work/*/slice.S*.md | 4 | 109,399 | 3,863,170 | 3.3% | S1, S2, S3, S4 |
| 8 | Read: entries/** | 5 | 111,461 | 3,112,488 | 2.6% | main, verify.iter1 |
| 9 | Bash: tools/fetch_source.py cached | 47 | 135,503 | 3,085,076 | 2.6% | S1, S2, S3, S4, main, verify.iter1, verify.iter2 |
| 10 | Bash: tools/coverage_lookup.py check | 39 | 145,545 | 2,872,369 | 2.4% | S1, S2, S3, S4, main, verify.iter2 |
| 11 | Read: persisted oversize tool output (tool-results/*.txt) | 2 | 96,042 | 2,390,865 | 2.0% | verify.iter2 |
| 12 | Bash: tools/fetch_source.py url | 30 | 89,162 | 2,334,049 | 2.0% | S1, S2, S3, S4, verify.iter1 |
| 13 | Read: work/*/prior_coverage_brief.md | 1 | 53,789 | 2,298,473 | 2.0% | main |
| 14 | Bash: python inline: findings.*.yaml dump | 11 | 57,842 | 1,865,663 | 1.6% | S1, S2, S3, S4, main, verify.iter1, verify.iter2 |
| 15 | Read: work/*/scope.iter*.yaml | 2 | 61,525 | 1,628,037 | 1.4% | verify.iter1 |
| 16 | WebSearch | 25 | 102,913 | 1,620,934 | 1.4% | S1, S2, S3, S4, verify.iter1, verify.iter2 |
| 17 | Bash: git diff | 4 | 63,530 | 1,556,609 | 1.3% | verify.iter1, verify.iter2 |
| 18 | Bash: tools/fetch_source.py news-search | 42 | 66,647 | 1,263,891 | 1.1% | S1, S2, S3, S4 |
| 19 | Bash: python inline: cached page-body slice | 14 | 59,789 | 1,190,994 | 1.0% | S3, main, verify.iter1, verify.iter2 |
| 20 | Bash: cat/sed/head/tail: work/*/quote-bodies/* (cached page bodies) | 12 | 56,634 | 1,135,690 | 1.0% | verify.iter1, verify.iter2 |
| 21 | Bash: tools/fetch_source.py feed | 11 | 38,531 | 1,005,721 | 0.9% | S1, S2, S3, S4 |
| 22 | user: sub-agent hand-back (agent-message) | 6 | 27,213 | 997,220 | 0.8% | main |
| 23 | Read: work/*/quote-bodies/* (cached page bodies) | 1 | 41,507 | 904,402 | 0.8% | verify.iter1 |
| 24 | Bash: tools/claim.py | 12 | 27,519 | 896,404 | 0.8% | S1, S2, S3 |
| 25 | Bash: python inline: probe.json query | 6 | 31,466 | 870,032 | 0.7% | S1, S2, S3 |
| 26 | Read: work/*/dedup.txt | 1 | 22,942 | 783,897 | 0.7% | main |
| 27 | Bash: tools/entry_record.py outline | 17 | 26,064 | 683,458 | 0.6% | main, verify.iter2 |
| 28 | Bash: tools/fetch_source.py bsi-csaf | 2 | 14,808 | 677,171 | 0.6% | S1 |
| 29 | Bash: python inline: verifier scope query | 5 | 35,908 | 666,207 | 0.6% | verify.iter1, verify.iter2 |
| 30 | Bash: cat/sed/head/tail: work/*/slice.S*.md (after ls) | 1 | 15,824 | 662,238 | 0.6% | main |
| 31 | Bash: tools/fetch_source.py ncsc-csh | 2 | 13,009 | 654,210 | 0.6% | S1 |
| 32 | WebFetch | 9 | 38,781 | 610,373 | 0.5% | S1, S2, S3, verify.iter2 |
| 33 | Bash: tools/fetch_source.py cisa-kev | 6 | 15,233 | 592,286 | 0.5% | S1, main, verify.iter1 |
| 34 | Bash: python inline: sources.json query | 4 | 26,528 | 589,618 | 0.5% | S3, S4, verify.iter1 |
| 35 | Bash: shell misc | 25 | 40,697 | 581,572 | 0.5% | S1, S2, S3, S4, main, verify.iter1, verify.iter2 |

## 7. Prefix, first message, injected messages, and when the main agent spends

- First user message: 39 characters ("Read prompts/cti-run.md and execute it."). No system or attachment content is visible in the stream, the prefix is measured only through `usage`: **81,460 tokens** at the main agent's first call, 37,771 for each `cti-research` sub-agent (spawn prompt 104 chars), 34,265 for each `cti-verification` (124 chars).
- Repo text known to ride in those prefixes, sizes at the fire's commit (993df8cf): CLAUDE.md 36,446 chars,`.claude/memory/MEMORY.md` 7,494 chars (main),`.claude/agents/cti-research.md` 45,983 chars,`.claude/agents/cti-verification.md` 38,436 chars. At the 2.2-2.5 chars/token these files show, CLAUDE.md is about 15-17K tokens, so (estimate) roughly 8-9M of the 117.9M tokens processed are CLAUDE.md re-read on 562 calls. The research prefix (37.8K) is almost entirely agent definition + CLAUDE.md, the main prefix carries roughly 60K tokens beyond CLAUDE.md and memory, which is harness system prompt plus tool schemas (built-in and whatever MCP connectors the routine environment attaches): not visible here, so the split is an inference.
- `prompts/cti-run.md` (127,305 bytes) was read whole in three Read calls at calls 1-3 (130,347 chars with line numbers). Measured context growth over those three calls: 23,893 + 18,155 + 11,204 = **53,252 tokens**, which then sit in 98-100 later calls: about 5.1-5.3M token-reads, 14.5-15% of the main agent's total.
- Sub-agent hand-backs arrive in the main context twice per agent: an `<agent-message>` with the final report (4,079-7,936 chars for researchers, 1,037 for verifiers, 27,213 chars total) and a `<task-notification>` (~840 chars each). The main agent also dumped the same agents' findings YAML with ad hoc Python (56,746 chars over four calls).

| main-agent calls | what | calls | context at first/last call (tok) | sum context (tok) | share |
|---|---|---|---|---|---|
| 1-10 | Phase 0-1 setup (prompt, coverage brief, planning, spawn) | 10 | 81,460 / 182,894 | 1,479,282 | 4.2% |
| 11-15 | waiting on research (wait_agents polls) | 5 | 185,555 / 201,166 | 969,611 | 2.8% |
| 16-59 | triage, dedup, entry writing | 44 | 215,866 / 391,322 | 14,176,438 | 40.4% |
| 60-101 | gate, verifier loop, fixes, run record, retro, commit, publish | 42 | 392,940 / 479,036 | 18,458,988 | 52.6% |

Each main-agent call after call 60 re-reads on average 439,500 tokens (measured), so one avoided call in the closing phase saves about 0.44M cache-read tokens, the seven `wait_agents.py` polls alone cost 2.28M (6.5% of the main agent).

## 8. Redundant or oversized reads

### Same file reached by several tool calls (all agents, chars of the calls whose command touched only that path / all calls touching it)

| path | calls | chars (single-path calls) | chars (all calls) | agents |
|---|---|---|---|---|
| `work/2026-12-02T1611Z-intel/prior_coverage_brief.research.md` | 4 | 159,532 | 159,532 | S1, S2, S3, S4 |
| `entries/2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach.md` | 19 | 138,832 | 146,569 | S1, main, verify.iter1, verify.iter2 |
| `prompts/cti-run.md` | 7 | 130,347 | 141,829 | S2, main |
| `entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md` | 22 | 56,474 | 76,591 | S1, main, verify.iter1, verify.iter2 |
| `quote-bodies/95ec67011d9ef705` | 6 | 73,264 | 73,599 | S3, main, verify.iter1, verify.iter2 |
| `work/2026-12-02T1611Z-intel/scope.iter1.yaml` | 4 | 66,722 | 67,859 | main, verify.iter1 |
| `work/2026-12-02T1611Z-intel/dedup.txt` | 4 | 22,942 | 47,869 | main, verify.iter1 |
| `runs/2026-12-02/2026-12-02T1611Z-intel.md` | 11 | 23,143 | 42,597 | main, verify.iter1, verify.iter2 |
| `sources/sources.json` | 9 | 27,952 | 35,755 | S3, S4, main, verify.iter1, verify.iter2 |
| `work/2026-12-02T1611Z-intel/probe.json` | 10 | 31,924 | 34,695 | S1, S2, S3, verify.iter1 |
| `work/2026-12-02T1611Z-intel/findings.{s}.yaml` | 2 | 23,445 | 31,406 | main |
| `work/2026-12-02T1611Z-intel/slice.S1.md` | 2 | 26,171 | 26,200 | S1 |
| `work/2026-12-02T1611Z-intel/findings.S1.yaml` | 5 | 24,164 | 25,741 | S1, main |
| `work/2026-12-02T1611Z-intel/claimed.tsv` | 5 | 15,218 | 25,640 | S2, S3, S4 |
| `entries/2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100.md` | 18 | 18,121 | 24,097 | main, verify.iter1, verify.iter2 |
| `entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md` | 3 | 12,534 | 14,701 | S2, S4, verify.iter1 |

Notes on the largest:

- `prior_coverage_brief.research.md` (39,883 chars) was read whole by each of the four researchers at their call 2 and stayed for 61-118 calls: 5.6M est. token-reads, 4.8% of everything. The same researchers then ran 39 `coverage_lookup.py check` calls (145,545 chars, full matching records) for the candidates they cared about, so the whole brief and the lookups cover the same ground twice. The main agent read its own 53,789-char `prior_coverage_brief.md` whole at call 4 (2.3M, 6.6% of main) and the 22,942-char `dedup.txt` at call 18 (0.78M).
- The Zammad entry `entries/2026-10-02/zammad-…divd-breach.md` is about 52 KB (eight changelog records, main analysis 1,021 words against a 550-word bound). It was read by the main agent (32,841 chars, `limit 330`), whole by verify.iter1 (53,881), whole again by verify.iter2 through a persisted-output re-read (54,445), plus a `git diff --word-diff` of it in each verifier (21,688 and 22,531). 19 tool calls touched it, about 147K chars in context.
- The Sophos page body `quote-bodies/95ec67011d9ef705.extract.txt` (40,366 bytes) was printed by the main agent (15,500), S3 (14,000), whole by verify.iter1 (41,507) and whole by verify.iter2 (41,597, again via a persisted-output re-read).
- `scope.iter1.yaml` was read whole by verify.iter1 (48,547 + 12,978 chars). The verifier scope file is the largest single input either verifier received.

### Persisted-output re-reads (a Bash output over the 30K cap is saved to a file, then Read whole)

- verify.iter2 call 6: Read of a persisted Bash output, 41,597 chars, preceded by the 2 KB preview of the same output. The 30K Bash cap was the guard, reading the file whole defeated it.
- verify.iter2 call 8: Read of a persisted Bash output, 54,445 chars, preceded by the 2 KB preview of the same output. The 30K Bash cap was the guard, reading the file whole defeated it.
- S3 call 15: output persisted (Output too large (36.2KB). Full output s), preview only was kept (good).
- S3 call 17: output persisted (Output too large (36.4KB). Full output s), preview only was kept (good).

### URLs fetched more than once

196 distinct URLs were fetched by `fetch_source.py extract/url/cached/pdf` or WebFetch, 67 of them more than once, carrying 561,981 chars in all their reads. Most cross-agent repeats are the verifier re-reading what researchers read (expected), but within one agent the repeats were (chars of second and later reads):

| agent | repeat-fetch chars | est. token-reads |
|---|---|---|
| main | 1,344 | 22,728 |
| S1 | 14,896 | 635,509 |
| S2 | 12,209 | 312,868 |
| S3 | 16,851 | 287,741 |
| S4 | 15,203 | 192,764 |
| verify.iter1 | 0 | 0 |
| verify.iter2 | 1,440 | 12,773 |

Examples: S3 read the Island DevGating post by `extract` (12,490) then `cached` (10,456) two calls later and again at call 48, S3 read the SANS NewsBites issue by `extract` twice and `url` once, S1 re-read the Zammad 7.3.1 release page and the GHSA advisories it had already read.

### Gate output

Not a driver. Every `check_run.py` run in this fire was redirected to a log and only the summary/FAIL/WARN lines printed (largest gate-bearing result 8,032 chars, which also carried `run_record.py restamp/facts` output). The main agent did spend 8,222 chars (calls 26-37) reading `tools/check_run.py` source with `sed -n` to understand one rule, about 0.6M est. token-reads: a gate message that names the rule's threshold and fix would make that unnecessary.

### Background-timeout churn

Two `news-search` loops (S1 call 96, S4 call 28) exceeded the 120 s Bash timeout and moved to the background, the agents then polled the output file with Read (two empty reads in S1, one partial in S4) and one `sleep 45; cat` was blocked by the harness. Small in tokens (about 15K chars) but four extra calls each.

## 9. Levers, ranked by estimated saving (all savings are estimates, the baselines are measured)

Total context processed by all seven agents: 117.9M tokens (115.75M cache reads). Main 35.1M, researchers 58.6M, verifiers 24.1M.

1. **Close-out on a smaller context.** Main calls 60-101 (gate, two verifier rounds, fixes, run record, retro, commit, publish) are 42 calls averaging 439,500 tokens each: 18.5M, 52.6% of the main agent (measured). The post-verifier fixes took 12 calls (73-79, 86-90), each a separate Python heredoc on one entry, and the record/retro/commit/publish steps 10 more. (a) Applying all of one pass's fixes in one call and folding restamp/facts/fill, retro refresh/check, the final gate, commit/push and the publish poll into one script would remove roughly 14 calls: about 6M. (b) Running Phase 5.5-7 in a fresh sub-agent seeded with a short state file (entries touched, verifier scope, run-record path) instead of the 400K-token main context: about 10-12M, but it changes the architecture.
2. **Verifier input packets.** Each verifier's six results over 15K chars (383K chars together: whole Zammad entry, whole Sophos body, whole scope file, `git diff --word-diff`, two persisted-output re-reads) account for 8.8M, 37% of the verifiers' 24.1M. Let `claim_ledger.py` emit, per claim, the claim text, its cited URL and the cited passage with a few lines around it from the cached body, use `entry_record.py diff` rather than `git diff --word-diff`, and tell the verifier never to Read a `tool-results/*.txt` persisted output whole (grep or slice it). About 4-6M.
3. **Coverage brief as an index, not a document.** The four researchers each read the 39,883-char research brief whole (5.6M) and then still ran 39 `coverage_lookup.py check` calls (145,545 chars, 2.9M), the main agent read the 53,789-char brief whole (2.3M) and `dedup.txt` whole (0.8M). A key-only brief (entry id, CVEs, entity keys, one short line each, at most ~10K chars) plus a one-verdict-line default for `check` (records behind `--full`) would save about 5-7M. Correction (re-measured after v4.43): only 53,151 of the 145,545 characters those 39 calls returned are the lookup's own lines (about 1.4K a call). The rest is output of page reads the agents chained into the same `Bash` call. A one-line `check` default would therefore save about 0.6M, not a share of the 5-7M, which rests on the whole-brief reads.
4. **Smaller fixed prefixes.** 25.2M (21.4%) is prefix re-read on every call (measured). CLAUDE.md (36,446 chars, an estimated 15-17K tokens) is in all seven agents' prefixes, about 8-9M over 562 calls, and much of it restates `prompts/cti-run.md` and the agent definitions, which the same agents read anyway. Cutting CLAUDE.md to about a third saves about 5M, the agent definitions (45,983 / 38,436 chars) are the next block. The main agent's prefix also holds roughly 60K tokens that are neither CLAUDE.md nor memory (harness prompt and tool schemas): worth checking which connectors the routine environment attaches, since each unused MCP server's schemas ride in every main-agent call (inference: this content is not visible in the stream). Separately, reading `cti-run.md` Phases 5-7 + META (34.7K of its 127K chars) only when the close-out starts would save about 0.8M.
5. **Page reads with a smaller head and in-cache search.** Page reads (`extract`, `url`, `cached`, `feed`, `pdf`, WebFetch) are 724K chars and 15.8M (13.4%). Agents raised `--max-chars` to 10,000-16,000 on several reads. A 6,000-char default head plus a `--grep TERM` / `--around N` option that returns matching paragraphs from the cached body would save about 2.4M (computed by capping every page read at 6,000 chars, an upper bound if some of the cut text would have been fetched later anyway), and repeat fetches of the same URL inside one researcher (about 59K chars, 1.4M) would mostly disappear if `extract` printed "already read: N chars cached at PATH" on a second call.

Also measured: the main agent's findings intake (four ad hoc YAML dumps, 56,746 chars, about 1.9M) plus the hand-back messages (27,213 chars, 1.0M) overlap. Commit b8d4592b ("findings digest for Phase 2 triage"), which landed after this fire, targets this, the next fire will show whether it worked.

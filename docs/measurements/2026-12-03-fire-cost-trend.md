# Fire cost trend, v4.44 to v4.61 (billed totals)

Measured 2026-12-03 from the harness's own `result` event of each fire session (`modelUsage`, list prices), not from estimates. Every fire swept a 24 h window.

## Prices, solved

The Sonnet rates solve exactly from the billed totals of three fires (four equations, four unknowns, the 23:29Z fire's last turn alone as the fourth):

| Token class | USD per million |
|---|---|
| cache write, five-minute TTL (sub-agents) | 2.50 |
| cache write, one-hour TTL (a routine's main agent) | 4.00 |
| cache read | 0.10 |
| output, thinking included | 10.00 |

`tools/session_usage.py` uses these since 2026-12-03. Before, it priced every write at 2.50 and put the 03:56Z fire at 11.04 USD against 11.78 billed for Sonnet.

## Trend

| Fire | Prompt | New / updated | Verifier passes | Billed USD | Sonnet cache reads | Cache writes 5 min / 1 h | Output (thinking) |
|---|---|---|---|---|---|---|---|
| 2026-12-02 18:23Z | v4.44 | 2 / 2 | 5 | 31.46 | 149.3M | 2.19M / 0.45M | 875K (443K) |
| 2026-12-02 20:49Z | v4.48 | 0 / 3 | 3 | 19.95 | 78.8M | 1.56M / 0.43M | 612K (300K) |
| 2026-12-02 23:29Z | v4.55 | 1 / 0 | 2 | 10.04 | 26.3M | 0.80M / 0.61M | 276K (132K) |
| 2026-12-03 03:56Z | v4.61 | 0 / 3 | 2 | 12.04 | 40.8M | 1.04M / 0.33M | 380K (191K) |

The billed total includes Haiku, which serves WebFetch's summariser and web search: 0.20 to 0.50 USD a fire.

## Where the 03:56Z fire's 11.78 USD of Sonnet went

| Class | USD | Share | Driver |
|---|---|---|---|
| cache reads | 4.08 | 35% | every call re-reads its agent's whole context: main about 60 calls at about 250K, research 171 calls at about 116K |
| cache writes | 3.89 | 33% | each sub-agent writes about its peak context once (the 5-minute TTL never lapsed), the main agent its 326K at the one-hour rate |
| output | 3.80 | 32% | half of it thinking (191K tokens), the rest findings files, entries, records and tool calls |

By agent: main about 3.71, the four research agents about 5.9, the two verifier passes about 2.2.

## Levers taken

- v4.43 to v4.55: lookups instead of whole-file reads, the shared body cache, one-call close tools, batched reads. Research calls fell from 91 to 56 for S1 and main calls from 92 to 61.
- v4.39 and v4.53: verifier passes read the fire's cached bodies and a page-grouped scope with the candidate passages, so a pass fetches only living advisories and uncached pages.
- v4.62: the fix-check pass reads only the changed claims (it cost 0.93 USD for 11 claims at 03:56Z, more than the first pass's per-claim rate).
- v4.64: a truncated page read lists the section headings after the cut, so an agent greps the missing section instead of re-reading the page whole.

## Levers measured and left

- Lowering the page print cap from 20,000 to 12,000 characters cuts about 22% of printed page text (67 of 275 bodies ran past 20,000, 21 more past 12,000). The saving, about 0.2 to 0.3 USD a fire after the extra grep calls, does not justify the risk of an agent missing a fact in the cut part.
- The full coverage brief in the main context costs about 0.07 USD a fire, the master prompt about 0.40. Splitting either saves cents against the risk of a rule read too late.
- Thinking is 16% of the bill. A lower reasoning effort for research agents is the largest lever left, and the one most likely to cost discovery quality. The operator decided on 2026-12-03 to keep the current effort (`.claude/memory/operator-directive-2026-12-03-effort.md`).
- The main agent's one-hour cache TTL is the harness's choice for routine sessions, not the repository's.

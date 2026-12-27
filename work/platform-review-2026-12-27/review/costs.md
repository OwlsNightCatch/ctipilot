# What the fires cost: the app's reports against the recorded figures

The operator pasted the usage report of the Claude app for eight fires and one audit on 2026-12-27. The recorded figure is `facts.usage.cost_usd_est` in the fire's retrospective, which `tools/session_usage.py` measures when the fire closes.

| Run | App, USD | Recorded, USD | Difference | App: API and wall minutes |
|---|---|---|---|---|
| 2026-12-20T0355Z-intel | 28.98 | 27.81 | -4 % | 134 and 98 |
| 2026-12-20T1406Z-audit | 209.78 | 202.29 | -4 % | 678 and 27 |
| 2026-12-21T0355Z-intel | 17.48 | 16.83 | -4 % | 85 and 64 |
| 2026-12-22T0355Z-intel | 29.51 | 27.91 | -5 % | 123 and 73 |
| 2026-12-23T0355Z-intel | 59.01 | 57.87 | -2 % | 187 and 96 |
| 2026-12-24T0355Z-intel | 53.10 | 50.84 | -4 % | 182 and 106 |
| 2026-12-25T0355Z-intel | 38.83 | 36.70 | -5 % | 146 and 103 |
| 2026-12-26T0355Z-intel | 62.77 | none in the facts | | 248 and 146 |
| 2026-12-27T0355Z-intel | 25.46 | 24.10 | -5 % | 109 and 103 |

## What this shows

1. **The recorded costs are right to within 5 %, and always a little low.** The tokens are low by the same share (12-27: 761,550 output tokens recorded, 807,700 in the app. 79.8 M cache reads recorded, 82.1 M in the app).
2. **Two likely causes, neither proven.** The figure is taken when the fire closes, and the fire goes on after that (publish, the live check). And the Haiku calls are not priced: `tools/session_usage.py` has prices for the Opus and Sonnet families only, and the app shows 0.4 to 1.4 M Haiku input tokens a run. Those calls are the summaries that `WebFetch` makes.
3. **The fire of 12-26 recorded no usage in its facts.** `work/2026-12-26T0355Z-intel/usage.json` exists (measured 06:15Z) and the retrospective's text names 60.75 USD, but `facts.usage` is missing, so `tools/retro.py digest` has no cost line for the costliest fire of the week.
4. **`python3 tools/retro.py usage` drops the cost of today's report format.** Its pattern looks for "Cost:" with a capital C, and the app writes "Estimated cost: $25.46". Tested on 2026-12-27: the parser returned the minutes and the model rows and no `cost_usd`.
5. **The audit's wall time of 27 minutes** in the app is not the audit's length. The audit ran for hours. The app's figure is not usable for that.

## The reports, for `python3 tools/retro.py usage`

The session blocks as pasted, without the client line and the plan limits.

```
2026-12-27T0355Z-intel
- Sonnet 5.6: 10.5K in / 807.7K out / 82.1M cache read / 3M cache write
- Haiku 5.5: 818.1K in / 191.6K out / 0 cache read / 0 cache write
- Estimated cost: $25.46 | API 109m | Wall 103m

2026-12-26T0355Z-intel
- Sonnet 5.6: 41.7K in / 2.2M out / 192.7M cache read / 7.4M cache write
- Haiku 5.5: 1.2M in / 445.4K out / 0 cache read / 0 cache write
- Estimated cost: $62.77 | API 248m | Wall 146m

2026-12-25T0355Z-intel
- Sonnet 5.6: 21.1K in / 1.3M out / 125.7M cache read / 4.5M cache write
- Haiku 5.5: 1M in / 247K out / 0 cache read / 0 cache write
- Estimated cost: $38.83 | API 146m | Wall 103m

2026-12-24T0355Z-intel
- Sonnet 5.6: 35.3K in / 1.7M out / 175.4M cache read / 6.2M cache write
- Haiku 5.5: 877.9K in / 194.6K out / 0 cache read / 0 cache write
- Estimated cost: $53.10 | API 182m | Wall 106m

2026-12-23T0355Z-intel
- Sonnet 5.6: 2.4K in / 1.8M out / 241.6M cache read / 6.1M cache write
- Haiku 5.5: 647.2K in / 131.8K out / 0 cache read / 0 cache write
- Estimated cost: $59.01 | API 187m | Wall 96m

2026-12-22T0355Z-intel
- Sonnet 5.5: 10.8K in / 975.2K out / 99.8M cache read / 3.1M cache write
- Haiku 5.5: 640.4K in / 189.4K out / 0 cache read / 0 cache write
- Estimated cost: $29.51 | API 123m | Wall 73m

2026-12-21T0355Z-intel
- Sonnet 5.5: 4.1K in / 600.3K out / 51.9M cache read / 2.1M cache write
- Haiku 5.5: 382.6K in / 119.8K out / 0 cache read / 0 cache write
- Estimated cost: $17.48 | API 85m | Wall 64m

2026-12-20T0355Z-intel
- Sonnet 5.5: 10.9K in / 995.1K out / 92.7M cache read / 3.2M cache write
- Haiku 5.5: 807.4K in / 222.2K out / 0 cache read / 0 cache write
- Estimated cost: $28.98 | API 134m | Wall 98m

2026-12-20T1406Z-audit
- Opus 5.5: 29.5K in / 897.3K out / 223.1M cache read / 2.7M cache write
- Haiku 5.5: 1.4M in / 373.2K out / 0 cache read / 0 cache write
- Sonnet 5.5: 110.9K in / 4.2M out / 476.5M cache read / 13.5M cache write
- Estimated cost: $209.78 | API 678m | Wall 27m
```

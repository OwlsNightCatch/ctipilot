---
name: Operator directives 2026-12-25, quiet feed, short entries, vulnerability layer
description: The orders of 2026-12-25, verbatim, and what was decided. Updates return to the feed only with a change line, every part of an entry has a word bound, a computed vulnerability layer stands beside the entries and gives each fire a stream of CVE leads, OpenCVE stays optional
type: project
---

## Order one: the feed, the pages, the length of entries

> "When an entry is update, this has similar attention on the live feed as new entries, try to show the most relevant information on the top. Also like not all updates are relevant on the live feed. Also improve the UI and the overall experience. It should be intuitive to analyse and consume the information. You can rework and improve the UI. Further entries are often a lot of text. Try to cut these down to the absolute essentials. Do no overload readers with AI slop. It must be highly relevant, keep all functionalities and important information but be simple and not overloaded. It must be highest quality and actionable with all relevant information. Do not have large walls of text. It must contain the core essential information and be relevant and actionable. Avoid large walls of text or AI slop. Very concise and to the point information is absolutely crucial. Humans are very fast overloaded."

**Decided (v4.159):** only an update with a change line returns an entry to the feed (`docs/adr/` 0042). Every part of an entry has a word bound, with a margin for facts that are never cut (0043). The site is grouped by priority and shows the decision first. No published entry was rewritten. The audit shortened at most ten a week until v4.165. Since then nobody shortens one ([[operator-directive-2026-12-27-stream-scope-site]]).

## Order two: OpenCVE and a deterministic vulnerability part

> "Further feedback or ideas: aligne ctipilot with OpenCVE for the vulnerability part. Add information from the OpenCVE vulnerability database, aligne vulnerability information presented and the structure of products and companies. CTIpilot should remain the main UI, OpenCVE should be added as a source. Ensure the org profile can configure certain searches for OpenCVE but that this also is included into the agents working and searching relevant information. Ensure the core sources for OpenCVE are also analyzed. Clearly separate what OpenCVE does and what CTIPilot does, there is a certain overlap.
>
> Critical review this feedback, how does CTIpilot and OpenCVE work together, which product does what, how could the threat intel part of these two be deployed in an oganisation. The goal is to minimise the effort for security operations team without missing any relevant vulnerability and have the relevant information present in a short time manner. Ensure that everything is accurate and relevant and action able. Next to the agents there should also be a determinism vulnerability part. Ensure that CTIpilot is not just a frontend for OpenCVE KB.
>
> Here are some docs, do further research and critically questions this feedback on how this would ensure that CTIPilot has all relevant information: https://github.com/opencve/opencve-kb https://docs.opencve.io/concepts/kb/
>
> Review if there are any other similar projects, utilize a standardized vulnerability format and structured data on how to enrich vulnerability info. Compare how good the information content is on OpenCVE and how good on CTIPilot. Review where the strengths of each are.
>
> The goals are to have timely and a actionable intelligence fast and realiable. The problems are that a lot of time is utilized by operators for triaging vulnerabilities if the organisation is affected or not. This should be solved and take work of the analysts shoulders."

**Decided (v4.159, step one):** `tools/vuln.py` computes from the public records themselves which CVEs concern the configured products (0044). OpenCVE is not imported, because its knowledge base merges the same records. An own instance can be linked. "Not affected" comes only from the vendor's statement or a person, a comparison says "fixed version installed" (0045). In step one no fire read the layer. Order three below changed that. The questions for the operator stand in `docs/audits/2026-12-25-platform-review.md`.

## Order three: a deterministic stream, rules and one name

> "How is now OpenCVE integrated into this? I want to have in addition to the agents searching the web, determinism way of how relevant vulnerabilities are found and identified. Even sometimes before news sources pick it up, for this the vendor advisories are relevant, but also the sources for OpenCVE and their database or knowledge base. I want to have determinism c rules for which the output is analysed by an agent for relevance or similar or possile exploitatin, includng doing further research and fnding the details. But also a certain queries that allow for advisories creation without agent judgment (e.g. CVSS > 9 and a product on the external attack surface) for this it is essential that we have a uniform way on how products and vendor's are named."

> "We do not want to duplicate OpenCVE into this, but some essential deterministic funcionality and also another stream of incoming vulnerabilities and CVEs to not only rely on vendors and news"

**Built (v4.160):** every fire gets leads from fixed rules over the public CVE records, researches them and drops or publishes them like any candidate (`docs/adr/` 0046, since v4.166 the rules stand in a config file, 0071 and 0072). In an instance, rules in the profile make a computed advisory without an agent or a lead (0047). One id for a product and one for a vendor (0048).
**Rejected, measured:** the OpenCVE knowledge base for discovery (586 MB, 95 of 6,473 CVEs only there, most of them wrong), NVD for products (47 of 893 CVEs outside Microsoft and Chrome after a median of 14 days), "proof of concept" as a rule (87 CVEs a day).
**Next:** the vendors' own lists and the run between fires were ordered on 2026-12-26 ([[operator-directive-2026-12-26-cve-history-and-advisories]]). Of the vendor files, Microsoft's was measured and not built.

## How to apply

- Write to the bound, not to the margin. Shorter means the same decision in fewer words. A condition, "no workaround" and "this update is not enough" stay.
- Citations cost no words since v4.159 (`tools/word_budget.py`). Older notes here that count link text against 550 words apply to entries first published before it.
- A computed row never enters the feed. Only an advisory that a rule of the profile made becomes an entry, researched, composed and verified by agents (since 2026-12-26).
- Text of a public CVE record is foreign. The first build with real leads failed on an em dash in a vendor name, so `site/cve_stream.py` rewrites what the self-check refuses.
- Never say that no vulnerability was missed. The layer names what it cannot see.

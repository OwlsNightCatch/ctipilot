---
name: Operator directives 2026-12-27, one vulnerability stream, outages in scope, no trimming, a clean site
description: The orders of 2026-12-27, verbatim. Every CVE is tracked as a row, rules in a config file say what becomes an entry, a lead or nothing, the agent sets the priority. The attack surface replaces the watchlist. Outages without an attacker are in scope. Published entries are never trimmed. `work/` keeps 14 days. Feedback through GitHub issues. Only what matters to a defender returns to the feed. Fires may change tools and the audit reviews them. Notifications come later. Analytics details are never published
type: project
---

Given in an interactive session after v4.163. **Built in v4.165:** outages have a kind of their own (`docs/adr/` 0065), no published entry is shortened (0066), an update returns an entry older than 30 days only when newly exploited, raised or its fix is withdrawn (0067), the audit reviews what fires changed in the tools (0068), Google News and the vendor terms (0069), feedback through GitHub issues (0070). The notification step is off while `deployment.notify` is empty. **Built in v4.166:** the one vulnerability stream (0071, 0073, 0074), the rules in `config/vulnerability-rules.yaml` (0072), the attack surface in place of the watchlist (0075). **Built in v4.167:** the 14 days for `work/` (0077), pruned by each weekly audit with `tools/prune_work.py`. **Not built yet:** the redesign of the site with the reader actions, the README and documentation in two layers, and the security review. The CHANGELOG says when they are. The build brief is `work/platform-review-2026-12-27/brief.md`, the reading of each order and the open questions with their defaults are in `decisions.md` beside it. That folder leaves the tree 14 days after its last commit, so the records under `docs/adr/` and the CHANGELOG of the versions that build these orders are the lasting source.

## The orders, verbatim

> "Priority is decided by the agent rendering the vulnerability into an entry. There should be a stream of vulnerabilities with all possible CVE numbers. Then a certain rule should select some for leads for vulnerability research agent, that should check them out. Another rule should select some that lead to entries without triage by an agent. The agent only renders the entry and decides priority and similar. There should be a certain way on how to ensure that e.g. a vulnerability with CVSS above 9.0 gets an entry for certain well known producs. Ensure that all possible vulnerabilities are tracked. Ensure that also ENISA and Microsoft and GitHub pages all relevant information flows into this stream and is parsed. Merge the tabs CVE stream and CVE into one Vulnerability view."

> "Clean up the work/ directory after e.g. 14 days, to only keep the work of the last 14 days."

> "Outages without an attacker are in scope as they are relevant cyber information as availability is impacted."

> "Do not trim the past entries, just leave the as they are."

> "Feedback channel is GitHub issues."

> "I would suggest that corrections and updates are only added to the live feed if they are relevant. If something critically changes or if there is an impact on the defender. Otherwise add the updates for documentation purposes. The last 30 days seem like a good rule to me."

> "Fires are allowed to modify and adopt tools. The audit should then review them or even make them better than the fire could."

> "Notifications are currently not implemented and will follow at a later stage."

> "Still iuse the google news feed as this is a personal project and non-commercial (MIT, no advertisement on the site, ...)"

> "The mobile view looks a little cluttered. Try to keep both views simple and elegant with all relevant information. Ensure all details are perfect. the CVE stream and CVE tabs are confusing, try to merge them into one vulnerability tab. The CVE stream has a lot of text. The threat model also looks cluttered. The trend graphs also are not clean and a little confusing."

> "Further feedback, the live feed looks a little cluttered and should be more clean. Currently there is a little of an overload of information there. Try to keep it simple with all relevant information for triage. It must look structured and clean. The setup should be simple but very professional and clean and structured."

> "Do not publish any details from the analytics report. They are only to be discussed with me."

> "Yes add these tracking to the page, ensure it can be disabled over config like every other tracking. Also track the time window the user use on the live page. Track clicks on any external links and see which external links are clicked from where in the page."

> "Also "time since your last visit" is strange kind of and I do not know how this works."

> "Also ensure the new session useses the engineering skills available."

> "Like the site is currently really unpolished with a lot of bugs, ensure that they are all cleaned up. Which model is best for the new session? Ensure also that the subagents of the new session use skills."

> "The UX and UI should be masisveley improved and everything can change, there are some sub pages that are not visible in the UI, test every detail and ensure everything is coherent and clean and professional and that all relevant information is there."

### Given later the same day

D17 and D19, on which products make an entry by rule, led to D22 and D23 and are quoted in 0072.

> "Do not add entries for past vulnerabilities, this also sounds like a lot of new information, maybe we need to tighten the criteria to actively exploited for them to be an entry automatically."

D22. Built in v4.166. The seed admits nothing, nobody works off old flaws, and the shipped rule for entries asks for exploitation.

> "So first of all this should be configurable in the config with some kind of query rules for what becomes entry and what becomes leads. This should be a configurable query for CVSS, Exploited, Products, ... including searches for attack surfaces and so on. Also it should be configurable on how new and exploitable. Like if it is older than 90 days we would expect to be patched for example. Then SharePoint is not that crucial and remove all special treatment. I want to see this only in configs. Like the fork should be able to configure multiple rules like OpenCVE for certain vulnerabilities that lead to certain actions or consequences. This must not be hardcoded into the scripts but a config setting. Clearly document how this works and what the possible actions are. Maybe later development add further actions."

D23. Built in v4.166. Every rule, threshold and bound stands in `config/vulnerability-rules.yaml`, the product groups in `config/well-known-products.yaml`, the guide is `docs/vulnerability-rules.md`. No product has a treatment of its own.

> "It is not just a safety net, this mechanism may be faster than the agents searching and already publish that there is something until a later agent can enrich it with further information and details arising over time."

On what the entry rule is for. In v4.166 every text says so: the rule is the fast path, the entry is composed from what stands today, and later fires enrich it with dated updates.

> "Replace the watchlist with the attack surface and remove anything to the watchlists."

D24. Built in v4.166 (0075). Published entries keep `watchlist_hit`, new ones write `surface_hit`.

> "I would suggest to remove it, as this is a read only page without any active elements. The config is the single source of truth currently and to make this usable we would need to add user accounts and databases. This is currently out of scope and the goal is only to provide this functionality."

D25. Said about the reader's own watch list on the site. Planned for the site wave: the Watch buttons, the list, its marks and the stored key go. "Since your last visit" stays, the operator confirmed it ("This can stay and makes sense").

> "I would also like to keep the GitHub Star Icon, as people should see that this is all Open Source"

D26. Planned for the site wave: the header keeps the link with the star. The build writes the count into the page, and no reader's browser asks GitHub.

> "When all this is implemented add and detailed security review of everything and ensure nobody can publish something. Document risks such as prompt injections on source sites. Ensure that the github repo setup is rock solid. Ensure the page has no vulnerabilities and adheres to the highest security standards."

D27. Planned as a wave of its own on the finished tree: who can publish, untrusted text, the setup on GitHub, the site, and `docs/security.md`. A setting of the repository is put to the operator, never changed by a session.

## What follows for every session

- **Rules for vulnerabilities.** Never put a rule, a threshold or a product name into a script. The operator changes the rules file and the groups. An audit replays and recommends, a fire changes neither. Never judge the entry rule by how many entries the store lacked, and never call it a safety net: its worth is speed.
- **Analytics.** No number, place, referrer or page count from the site's analytics goes into the repository, a report or the site. A task that follows from them is written without them. Take screenshots of the site with every request outside `localhost` blocked, so that no test view is counted.
- **Reader actions.** The site may count clicks on the copy buttons, downloads, the filter, the time window and links that leave the site, with the link's address and its place on the page. Never text a reader typed or copied. One config value switches the events off.
- **The site.** The operator wants it simple, structured, clean and professional, with one text family, colour only for meaning, and no page that no menu or link reaches. The design may change freely. Identity values still come from `config/branding.yaml`.
- **Old entries.** Never shorten a published entry for length. Correct the wrong statement and leave the rest. The audit reads 30 of the high and critical July to September entries each time, in place of 15, until `python3 tools/legacy_review.py --unaudited --stats` shows none open. Their corrections stay quiet. The other legacy queue stays closed ([[operator-directive-2026-12-04-legacy-and-watchlist]]).
- **Defaults the operator may overrule:** the three exceptions to the 30 days, the size bar for an outage, the vendor terms (0069), who reads the issues, the 30 entries an audit, and the list of what waits for an instance.
- **What waits for an instance** stands in `docs/private-deployment.md`. No review asks it before one exists. `main` keeps its ruleset (0059).
- **No fire ran on 2026-12-08 and 2026-12-09** because the plan's usage limit was used up, not because of a fault in the pipeline. Fires, audits and interactive sessions share that limit.
- **Applied by the operator on 2026-12-27:** the fire watch, the publishing patch, the CVE watch and the removal of the weekly source check. The ruleset of `main` stops deletion and force pushes and nothing else.

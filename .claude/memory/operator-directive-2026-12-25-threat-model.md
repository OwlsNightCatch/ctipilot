---
name: Operator directives 2026-12-25, threat model, cadence, forks, decision records
description: Two sets of orders of 2026-12-25. A threat model of the organization fed by the store, agents and operators, its attack surface from configuration only. Fires independent of the cadence, forks that never receive upstream intel, organization values empty in the public example, decision records
type: project
---

## First order: know what threatens the organization

On 2026-12-25 the operator asked, alongside the platform review, for continuous threat mapping: the agents keep a threat landscape for the organization current from incidents, actor activity and vulnerabilities, the loop improves over time, and the fires use it for relevant intel.

**Hard limit from the operator:** never scan, probe or enumerate an organization to map its external attack surface. The organization provides it itself by configuration.

## Second set, the same day

1. **The name is "threat model"** (v4.157 called it the threat map). It must be accurate, precise and relevant for the organization, serve the daily fires, take custom threat models, events and actions, take intelligence formats such as requests for information (RFI), be filled by agents when they discover something and by operators by hand, and improve continuously.
2. **The fires do not depend on the cadence.** Daily or more often must both work, and a gap is filled automatically. The cadence stays daily for now and changes only in the routine.
3. **A downstream fork personalizes by profile and settings** and keeps up with upstream improvements. It never receives this repository's threat intel. It may use other workflows and another publishing mechanism than GitHub Pages.
4. **Organization values stay empty in the public example profile**, every new block included.
5. **Decision records are kept**, so that future agents know why things were decided and what the goals are.
6. **The threat model shows everything** (later the same day), in the operator's words: "The threat model should include all relevant information even attack surface and private records, this example repo is public and should not contain any sensitive information as this is currently a demo setup, any fork that is run privately and publishes a website only internally should contain all relevant infirmation so that the reader is perfectly informed and the agents and threat intel runs collect the correct information."

**Why:** relevance should follow what presses on this organization, the setup should serve other organizations without carrying this one's findings, and agents without memory of a decision reopen it.

## How to apply

- The model directs collection and explains. It never admits, lowers or excludes an item. That part is the review's reading of its evidence, not the operator's words (`docs/adr/` 0034).
- Agents add events and scenarios with a source, through `tools/threat_model.py`. Requirements are the operator's, and no tool changes an operator's record. An interactive session never fills records into the public example on its own.
- Never add a `publish` or visibility flag to the model (0041, like the TLP rule of 0007). The control is what gets committed. The supplier press watch sends configured supplier names to Google News: an operator should know that before filling `suppliers`.
- Never write a text or a tool that assumes one fire a day. Ask `tools/cadence.py` (0035).
- A new top-level path gets a line in `config/fork-manifest.yaml`. A memory file with an operator's order is named `operator-directive*` or `decision-*`, because an instance's review of upstream shows every other memory file (0036, now 0091).
- The attack surface is the only place for what the organization runs: it replaced the watchlist on 2026-12-27 (0075). Filling values stays the operator's call.
- The audit applies the exit rules of 0034 (Phase 3 item 17).

# Wave 4: OpenCVE and the deterministic vulnerability part (common brief)

Repo root `/home/user/ctipilot`. ctipilot is an autonomous threat intelligence pipeline: scheduled agent runs ("fires") research the threat landscape and publish verified entries, which a static site renders. Start with `CLAUDE.md`, `docs/goals.md`, `docs/pipeline.md` and `docs/adr/README.md` for what it is and why its rules are what they are. A large uncommitted change (v4.158) is in the working tree and other agents are editing it. You are a research and design lane: you change nothing in the repository except files under `work/platform-review-2026-12-25/wave4/` (reports) and `work/platform-review-2026-12-25/scratch/<your lane>/` (scripts, samples: keep it under 2 MB, no clones of other repositories inside this repository, use `/tmp` for large downloads and delete them).

## The operator's order, verbatim

"Further feedback or ideas: aligne ctipilot with OpenCVE for the vulnerability part. Add information from the OpenCVE vulnerability database, aligne vulnerability information presented and the structure of products and companies. CTIpilot should remain the main UI, OpenCVE should be added as a source. Ensure the org profile can configure certain searches for OpenCVE but that this also is included into the agents working and searching relevant information. Ensure the core sources for OpenCVE are also analyzed. Clearly separate what OpenCVE does and what CTIPilot does, there is a certain overlap.

Critical review this feedback, how does CTIpilot and OpenCVE work together, which product does what, how could the threat intel part of these two be deployed in an oganisation. The goal is to minimise the effort for security operations team without missing any relevant vulnerability and have the relevant information present in a short time manner. Ensure that everything is accurate and relevant and action able. Next to the agents there should also be a determinism vulnerability part. Ensure that CTIpilot is not just a frontend for OpenCVE KB.

Here are some docs, do further research and critically questions this feedback on how this would ensure that CTIPilot has all relevant information: https://github.com/opencve/opencve-kb https://docs.opencve.io/concepts/kb/

Review if there are any other similar projects, utilize a standardized vulnerability format and structured data on how to enrich vulnerability info. Compare how good the information content is on OpenCVE and how good on CTIPilot. Review where the strengths of each are.

The goals are to have timely and a actionable intelligence fast and realiable. The problems are that a lot of time is utilized by operators for triaging vulnerabilities if the organisation is affected or not. This should be solved and take work of the analysts shoulders."

What the operator pasted from the OpenCVE documentation, in short: the KB is a public git repository, one JSON file per CVE under `/<year>/CVE-….json`, with one top-level key per provider (`mitre` from cvelistv5, `vulnrichment` from CISA, `nvd` from the NVD API, `redhat` from the Red Hat security data API) and an `opencve` key with merged fields (cpes, vendors, references, weaknesses), prioritized fields (description, title, cvss: Mitre, then Vulnrichment, then NVD, then Red Hat. created is the oldest date, updated the newest. ssvc and kev come from Vulnrichment) and a `changes` list (typed change events: description, title, first_time, weaknesses, cpes, vendors, references, metrics). Vendors and products are strings like `vendor1` and `vendor1$PRODUCT$productX`. The scripts that fill the KB are not public.

## Standing limits (all binding)

- Never scan, probe or enumerate an organization or its suppliers. What an organization runs comes only from its own configuration (`config/org-profile.yaml`, block `attack_surface`, and the threat model). The public example profile ships every organization value empty.
- No visibility switch: the site shows everything the repository holds. An instance with real values stays private.
- Entries hold no indicators of compromise. Every published statement passes the verifier loop. One entry per finding, changed only through its changelog. The inclusion gate (PD-11 in `prompts/cti-run.md`) is strict: volume follows relevance, never a target.
- Readers are incident responders, threat hunters and detection engineers on shift. They are overloaded fast. Short, accurate, actionable beats complete.
- Do not send anything about the operator or a real organization to an outside service. Research queries name only public products and projects.
- English. No em dashes and no semicolons in anything you write. Blank the reader keys for every repository command: prefix with `JINA_API_KEYS= JINA_API_KEY=`.
- Be critical. The operator asked for the idea to be questioned. A finding that part of the idea is wrong, redundant or risky is as welcome as a design. Separate what you measured from what you read from what you assume, and say how you know.

## Reading the web

Use WebSearch and WebFetch. For a file in a public GitHub repository try the raw address (`https://raw.githubusercontent.com/<owner>/<repo>/<branch>/<path>`) with `curl -sS` first, then WebFetch on the github.com page. If a host is refused, say so in the report and go on with what you can read. Do not clone the OpenCVE KB (it holds every CVE with history): read single files.

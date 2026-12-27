# 0030. The attack surface comes from configuration, and nothing scans

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** operator

## Context

The operator wants relevance to follow what threatens this organization. That needs knowledge of what the organization runs. An agent with network access could try to find out by itself, and the operator ruled that out.

## Decision

The organization states its components, suppliers and services in `attack_surface` in `config/org-profile.yaml`. No tool and no agent scans, probes or enumerates an organization, and no agent fills in the block. A listed item gains weight, never less than an unlisted one. A product that is not listed is unknown, never excluded. The block ships empty. The fires, the research agents and the site's readers see all of it ([0041](0041-the-threat-model-shows-everything.md)). A term in both `attack_surface` and `scope_exclusions` is an error.

## Consequences

The facts have an owner, and the platform never touches an organization's systems. The model is only as good as the last review of the block, so it warns after 180 days. A real estate belongs in a private fork, because the repository and the site show what is configured.

## Alternatives rejected

- Discover the surface from outside: forbidden by the operator.
- A second list beside `watchlist.products`: the same facts in two places drift. The old form stays valid, but only one of the two may be filled. (Since 2026-12-27 there is only the attack surface: [0075](0075-the-attack-surface-replaces-the-watchlist.md).)

## Reopen when

Only the operator can lift the ban on scanning. The empty public example is confirmed (2026-12-25).

## Links

CHANGELOG 4.157, 4.158 · `config/org-profile.yaml` · `docs/customization.md` · `work/platform-review-2026-12-25/lanes/L10.md` · [0005](0005-organization-profile-composed-into-prompts.md) · [0041](0041-the-threat-model-shows-everything.md)

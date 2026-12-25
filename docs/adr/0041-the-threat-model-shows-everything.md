# 0041. The threat model shows everything, there is no visibility switch

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** operator

## Context

v4.157 gave the attack surface a `publish` flag. By default it kept the values off the site. The same flag was planned for the records of the threat model. The operator then ordered that a fork which runs privately and publishes only internally "should contain all relevant" information, "so that the reader is perfectly informed and the agents and threat intel runs collect the correct information". The flag also cut across [0007](0007-no-tlp-gate.md): the control is what the operator puts into the repository, not a filter behind it.

## Decision

The threat model has no `publish` flag, neither on `attack_surface` nor on a record. The site shows the whole model: components, services, suppliers, scope exclusions and every requirement, event and scenario. Nothing is hidden or counted as withheld. The fires and their research agents get the same facts, so they watch for exactly what the organization runs. A leftover `publish` key is ignored and is no error, like a leftover TLP key. The shipped public profile stays empty.

## Consequences

Readers and agents work from one complete picture, and no code decides who may see a value. A fork with real values must keep its repository private and host its site for its own readers only, because nothing downstream holds a value back. The public example is safe because it is empty. A real value committed here would be public at once. A fire also searches outside services for what it is told to watch, so those services can see the search terms.

## Alternatives rejected

- A flag per record or block (v4.157): readers would see an incomplete model and could not judge what is missing.
- One switch per site: this is the `deployment.visibility` switch that 0007 removed.

## Reopen when

Only the operator reopens it. Proposed: when one deployment has to serve two groups of readers with different rights.

## Links

CHANGELOG 4.157 (the flag), 4.158 (its removal) · `config/org-profile.yaml` · `threat-model/README.md` · `docs/private-deployment.md` · `work/platform-review-2026-12-25/wave2/rulings.md` ruling 13 · [0007](0007-no-tlp-gate.md) · [0030](0030-attack-surface-from-configuration-only.md) · [0034](0034-threat-model-directs-collection.md)

# 0005. The organization is configuration, composed into the prompts

- **Status:** accepted
- **Date:** 2026-07-02
- **Deciders:** operator

## Context

Until v2.64 the prompts were written for one reader, a Swiss public-sector team. The operator asked for a platform that any organization can use: its sector, region, products, suppliers and triage scheme in one file. In August the same phrases still stood by hand in prompts and agent definitions, and in-code defaults meant that a missing key silently brought the Swiss values back.

## Decision

`config/org-profile.yaml` is the only place for organization values. `tools/compose_prompts.py --write` renders them into marked blocks of the prompts and agent definitions. Nobody edits a block by hand, and no prompt text names the constituency outside a block. Required keys have no default in the code. Site identity works the same way through `config/branding.yaml`. The shipped profile is a generic example and names no real organization's systems.

## Consequences

A new focus is a config edit and a compose, not a prompt edit. An organization can fork the platform without touching its logic. Whoever edits the config must commit the composed files with it, and the gate checks that they match.

## Alternatives rejected

- Read the config at run time: not compared on record.
- Keep defaults in the code: a fork that forgets a key would inherit the example's values.
- Fill the public example with realistic products: a public repository would hint at a real estate. The operator confirmed on 2026-12-04 and 2026-12-25 that these values stay empty.

## Reopen when

Proposed at backfill: when a deployment needs two organizations in one instance.

## Links

CHANGELOG 2.65, 2.69, 4.4 · `docs/customization.md` · `.claude/memory/customization-framework.md` · [0030](0030-attack-surface-from-configuration-only.md)

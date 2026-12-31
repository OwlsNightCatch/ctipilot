# 0001. Entries carry no indicators of compromise

- **Status:** accepted, amended by 0083
- **Date:** 2026-05-05
- **Deciders:** operator

## Context

The rule is in the first version of the prompt (v1.0). Its original reason is not on record as a decision. The README states the intent: entries are knowledge, and indicator distribution belongs in a platform such as MISP. On 2026-12-02 composer and verifier disagreed over two dropped-file names (`lsass.dmp`, `sec.hiv`), because each side had its own definition. The same finding was raised and declined in three passes. The September review also found defanged attacker domains in seven live entries.

## Decision

An entry holds no hash, IP address, attacker domain or URL path, no attacker-chosen name (dropped file, mutex, pipe, service, scheduled task, registry value, user agent) and no detection rule code. It describes the behaviour instead. A legitimate system binary, standard path or event id that the behaviour runs through is behaviour and stays. Composer, verifier and gate use this one definition.

## Consequences

Entries age slowly, read the same in any tool stack and are safe to publish. A reader who needs indicators follows the cited source. The store cannot feed a blocklist, and an alert that carries only an indicator matches nothing here.

## Alternatives rejected

- Publish indicators next to the behaviour: the README assigns that job to MISP. No further reason is on record.
- Ban only hashes, addresses and domains: attacker-chosen file and service names are indicators too, and the split definition cost three verifier passes.

## Reopen when

Not on record. This is a hard invariant, so only the operator reopens it.

## Links

CHANGELOG 1.0, 4.17, 4.47 · `prompts/cti-run.md` PD-3 · `.claude/agents/cti-verification.md` check 18 · [0008](0008-triage-ready-vendor-neutral-entries.md)

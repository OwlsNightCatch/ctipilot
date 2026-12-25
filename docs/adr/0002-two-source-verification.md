# 0002. A finding needs two independent sources, with two carve-outs

- **Status:** accepted
- **Date:** 2026-05-05
- **Deciders:** operator

## Context

The rule is in v1.0 of the prompt without a written reason. The README names what the sourcing policy defends against: leak-site theatre, invented CVE numbers, AI-written blog posts and vendor advertising dressed as research. Counting publishers is not enough: a press article that restates one lab's report adds no observation of its own.

## Decision

The default is at least two independent, reputable sources (Admiralty C or better). Independent means that the second source observed something itself. Two carve-outs allow one source: a national CERT or government authority disclosing for its own jurisdiction or advisory, and a victim's own statement about its own incident. Any other single-source entry carries that status and a note, and contradictions are shown, never settled silently. The list of authorities comes from `config/org-profile.yaml` (`national_certs`).

## Consequences

Readers see how well a finding is supported. An advisory from a trusted authority ships at once. A true finding with one reporter ships with a visible lower rating or waits.

## Alternatives rejected

- Count same-day press write-ups as second sources: every fact in them traces back to the first source.
- Hardcode the list of trusted authorities in the prompt: another organization trusts other authorities, so the list moved to the profile in v2.69.
- Weight by reader interest: v2.15 let view counts break ties. v2.18 removed the input, because the counts measured the repository and not the site's readers.

## Reopen when

Not on record. This is a hard invariant, so only the operator reopens it.

## Links

CHANGELOG 1.0, 2.15, 2.18, 2.69, 3.7 · `prompts/cti-run.md` PD-5 · `prompts/verification.md` · `.claude/memory/classification-policy.md` · [0010](0010-exactly-one-rating-per-entry.md)

# 0010. Every entry carries exactly one rating

- **Status:** accepted
- **Date:** 2026-07-10
- **Deciders:** operator

## Context

v3.7 gave intelligence entries a NATO Admiralty rating and exempted vulnerabilities, which were to use the organization's own triage scheme. This deployment configures no such scheme, so every vulnerability entry shipped with no rating at all. That was the kind that drives most actions.

## Decision

Each entry has exactly one rating, never zero and never two. It is the Admiralty code (source reliability A to F, information credibility 1 to 6), judged on two separate axes. Vulnerability entries carry the organization's triage category instead only while the profile configures a scheme. The gate fails an unrated entry and checks the whole store again on every full run.

## Consequences

A reader or an agent always knows how far to trust an item. The code rates the reporting, not the severity, so a certain but minor item can be A1. Composers must judge independence honestly, because a restated report stays credibility 2.

## Alternatives rejected

- Leave vulnerabilities without a rating when no scheme exists: the exemption was made for a case that does not apply here.
- One HIGH, MEDIUM, LOW scale for sources: replaced by the Admiralty letters in v3.7. The comparison is not on record.

## Reopen when

Proposed at backfill: when a deployment needs its triage category and the Admiralty code side by side.

## Links

CHANGELOG 3.7, 3.18 · `config/org-profile.yaml` (`classification`) · `.claude/memory/classification-policy.md`

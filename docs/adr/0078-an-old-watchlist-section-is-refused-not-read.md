# 0078. An old watchlist section is refused, not read

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (the old forms go), platform review session of 2026-12-27 (the error)

## Context

[0075](0075-the-attack-surface-replaces-the-watchlist.md) replaced the section `watchlist` of `config/org-profile.yaml` by `attack_surface`. For an instance that still had the old section it kept a reader, which took the products and suppliers over and warned about the rest. The same day the operator ordered: "Replace the watchlist with the attack surface and remove anything to the watchlists." and "If there is old stuff that is not relevant anymore, remove and clean up. We do not want to keep legacy stuff." The shipped profile has no such section. Whether an instance still has one is not known here.

Without the reader, the section would have been one more unknown key with the warning "is ignored (typo?)". Nobody would learn from it that the products in it are watched no longer.

## Decision

This amends 0075: its reader of the old section goes, and the rest stays in force. A profile whose `watchlist` holds a row is an error. The message says that nothing in the section is watched, that products go to `attack_surface.components`, suppliers to `attack_surface.suppliers` and standing interests to `PIR-` records of the threat model, and names the guide. An empty section is an unknown key like any other and gives a warning. **An instance moves its rows before it pulls this version.**

## Consequences

The tools read one form. An instance that pulls first gets the error from `compose_prompts.py --check`, and its fires do not read the profile until somebody has moved the rows. That is a stop, and it is meant: a fire that runs without the listed products would look complete.

## Alternatives rejected

- Keep the reader until the last instance has moved, as 0075 said: the operator ordered the old forms out, and nothing here can see when that moment has come.
- Only a warning: the products and suppliers would leave the sweeps S1 and S4 with a line about a typo.
- Let the tool move the rows itself: that is the old reader again, in another place.

## Reopen when

An instance reports that it cannot move its rows by hand.

## Links

Amends [0075](0075-the-attack-surface-replaces-the-watchlist.md) · CHANGELOG 4.169 · `tools/compose_prompts.py` (`refuse_watchlist`) · [customization.md](../customization.md#say-what-you-run-and-what-you-do-not-run)

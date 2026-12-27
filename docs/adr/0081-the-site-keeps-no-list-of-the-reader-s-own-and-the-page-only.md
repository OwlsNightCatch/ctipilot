# 0081. The site keeps no list of the reader's own, and the page only reads

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator

## Context

A reader could mark names with a Watch button. The list lived in the browser's storage, marked rows on the brief, had a filter and a share link. It was a second answer to the question what an organization cares about, beside the profile and the threat model. The operator, after the feature was explained: "I would suggest to remove it, as this is a read only page without any active elements. The config is the single source of truth currently and to make this usable we would need to add user accounts and databases. This is currently out of scope and the goal is only to provide this functionality."

## Decision

The site holds no list a reader builds. What the browser still remembers is how the page is shown (the theme, the order, the view, the time window), which tasks a reader has ticked off, and the time of the last visit, which draws one divider in the list. All of it stays in the browser and nothing is sent. What a reader sees is decided by the configuration of the instance alone. The Watch buttons, the list, its marks, its filter and its share link are gone.

## Consequences

One source of truth for what matters to the organization: `config/org-profile.yaml` and the records under `threat-model/`. No state that a reader loses with the browser's storage. A reader who wants a view of their own filters the page or reads the data files and feeds.

## Alternatives rejected

- Keep the list in the browser: it could not be shared in a team or kept across devices without accounts and a database, which are out of scope.
- Build accounts: the site is a set of static files, and that is part of its security model.

## Reopen when

The platform gets a server side with accounts for another reason.

## Links

Operator decision D25 of the platform review of 2026-12-27 · `site/assets/js/app.js` · [0075](0075-the-attack-surface-replaces-the-watchlist.md) (the profile's own watch list, replaced by the attack surface) · [0079](0079-the-site-is-built-from-one-set-of-components-under-a-strict.md)

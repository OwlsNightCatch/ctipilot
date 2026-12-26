# 0061. The site serves the analytics script itself, with a hash

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (answer in the question dialog, 2026-12-26 17:28Z), session_01L6RbRRbWAfC8x5A71Fd9eU (design)

## Context

Every page of the site loaded the analytics script from `cloud.umami.is` without an integrity hash. Whoever controls that host, or breaks into it, could have run code in the browser of every reader. The readers are responders and public bodies. The operator was asked what should happen to it and chose on 2026-12-26 to serve it from the site with a hash.

## Decision

The script file is committed as `site/assets/vendor/umami.js`, with its licence beside it, and in `HASHES` there its origin, the date, the hash and the release its text matches (the file names none). Every page loads it from the site's own origin with `integrity` and `crossorigin`. The build fails when the file does not match the hash it prints. The counted views still go to the configured `beacon_host`. All values stay in `config/branding.yaml`, and an instance that names no script file, or switches analytics off, works as before.

## Consequences

No third party can change the code that runs on the pages, and each change of the script is a diff in this repository. The script does not update itself: when the analytics service changes its protocol, the counts stop until somebody takes the new file. The service still receives the page address, the referrer host and the network address of each view, as `docs/analytics.md` says.

## Alternatives rejected

- Load it from the vendor with a hash: the vendor's next release would switch the counts off without notice, and the vendor would still see each load.
- Switch analytics off (`provider: "none"`): it removes the risk and the counts. The operator chose to keep the counts.
- Leave it: one foreign host could change every page.

## Reopen when

The counts drop to zero after a change at the service, the service asks for a script that changes often, or the operator no longer reads the counts.

## Links

[0038](0038-the-trust-boundary-of-a-fire.md) · [0039](0039-packages-are-pinned.md) · CHANGELOG 4.163 · `docs/analytics.md` · `config/branding.yaml` `analytics:` · `site/README.md` · `docs/audits/2026-12-26-architecture-challenge.md` F10 · `work/platform-review-2026-12-26/contracts.md` C4

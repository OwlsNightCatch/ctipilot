# 0076. The tracker waits for a person, and one function sends the reader events

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (decisions D12 and D18 of 2026-12-27), platform review session of 2026-12-27 (design)

## Context

The tracker sent a page view as soon as a page was open, from any host that served the page: a local build and a test counted too. An automated browser that runs scripts would be counted as a reader. The site counted page views only, so nothing showed which parts of a finding help.

## Decision

The operator, on 2026-12-27, on events: "Yes add these tracking to the page, ensure it can be disabled over config like every other tracking. Also track the time window the user use on the live page. Track clicks on any external links and see which external links are clicked from where in the page." On the proposal to count a page view only after a human signal: "This sounds like a good idea, build this".

The tracker's tag carries `data-auto-track="false"` and `data-domains` with the host of `site.url`, so it sends nothing by itself. `site/assets/js/track.js` asks it to send, on that host only, never when the browser reports automation, and after the first pointer move, turn of the wheel, key press or touch. Seven events go through one function with closed lists of names, properties and values. The address of an outside link leaves without its query, fragment and login. Two switches under `analytics` in `config/branding.yaml` turn off the wait (`human_signal`) and the events (`events`). `provider: "none"` turns off everything, as before.

It ships in two steps. Now: the gate, the page view, and the event `open-external` for a click on a link that leaves the site, which reports the place `body` for every link. With the redesign of the site: the other six events, and the marks in the templates that name the place.

## Consequences

A reader who never moves, scrolls, types or touches is not counted. The counts before and after this change do not compare. The tracker's file, its hash and the security policy of the pages stay as they are ([0061](0061-the-site-serves-the-analytics-script-itself-with-a-hash.md)). If `track.js` fails, nothing is sent. A new event needs a line in `track.js`, in `TRACK_EVENTS` in `site/build.py` and in `docs/analytics.md`, and the build stops when a script sends another name or calls the tracker itself.

## Alternatives rejected

- A loader that inserts the tag after the signal: the hash would leave the page, and a first click that leaves the page could be lost while the tracker loads.
- An attribute on every link: it adds its size to every page, and one handler sees every click.
- Count a bare scroll event as a signal: a page also scrolls by itself, to an anchor or by a script.

## Reopen when

Automated browsers send these signals too, or a new release of the tracker reads its tag in another way.

## Links

[0061](0061-the-site-serves-the-analytics-script-itself-with-a-hash.md) · `docs/analytics.md` · `site/assets/js/track.js` · `site/test_track.js` · `config/branding.yaml` `analytics:` · `work/platform-review-2026-12-27/decisions.md` D12, D18

# Reader analytics: what is counted and what is not

This site uses [Umami Cloud](https://umami.is) for aggregate visitor counts. The integration is config-driven: `analytics:` in [`config/branding.yaml`](../config/branding.yaml) carries the website id, the script file, the two Umami hosts and two switches (below), and `provider: "none"` turns analytics off entirely: no tracker and no event script on any page, and no other host in the page policy. The build checks that ([customization.md](customization.md)). Umami is a privacy-by-design alternative to mainstream analytics:

- No cookies. No fingerprinting. No personal data persisted.
- Aggregates only: page URL, referrer host, country (IP discarded after lookup), and a daily-rotated hash for unique-visitor counting.
- Search-string parameters are excluded from collection.
- A view is counted only after a person shows ([When a view is counted](#when-a-view-is-counted)), and a short list of clicks beside it ([What readers do](#what-readers-do)).
- **The site serves the script itself** ([0061](adr/0061-the-site-serves-the-analytics-script-itself-with-a-hash.md)). The tracker is the file `site/assets/vendor/umami.js`, with its licence beside it and its origin, version, date and hash in `site/assets/vendor/HASHES`. Every page loads it with an `integrity` hash, so a browser refuses a changed file, and the build fails when the file and the hash differ.
- The site's strict CSP lets no third-party origin run code. A page view goes to `https://gateway.umami.is` (the beacon endpoint), the one analytics host in the policy. No page calls another host: the build writes the star count of the repository into the page.

Block at the network layer if you don't want to be counted: `gateway.umami.is` in your browser, ad-blocker, or DNS resolver. The site keeps working without them.

> **Maintainer note: the script does not update itself.** When the service changes how it receives a view, the counts stop until somebody takes the new file. Read the new file before you commit it, and update `HASHES` in the same commit. `site/README.md` holds the steps.

> **Maintainer note: two hosts, not one.** The script comes from `cloud.umami.is/script.js` (a page asks that host only when `script_file` is empty). The views go to `gateway.umami.is/api/send`. The page policy (`connect-src`) has to name the second one, or the browser blocks every view without a message. The build takes both hosts from `analytics.umami` in `config/branding.yaml` and stops when the policy does not allow the second. Before you change it, look up the address in the script itself.

## When a view is counted

The tracker on a page sends nothing by itself. A small script of this site, `site/assets/js/track.js`, asks it to, and only when all three of these hold:

1. **The page is on the production host.** That is the host of `site.url` in `config/branding.yaml`. A local build, a preview or a copy on another host counts nothing. The tracker checks the host a second time.
2. **The browser does not report automation** (`navigator.webdriver`).
3. **A person shows.** The script waits for the first pointer move, turn of the wheel, key press or touch. An automated browser that runs scripts would otherwise be counted as a reader.

Until then nothing leaves the browser, neither a page view nor an event, and nothing is kept to be sent later. A page that was opened counts once. A reader who opens a page and never moves, scrolls or touches is not counted. That is the price of the rule. A scroll counts through what caused it, the wheel, a finger, a key or the pointer, because a page also scrolls by itself: to an anchor, or by a script.

| Value under `analytics:` | `"on"` (shipped) | `"off"` |
|---|---|---|
| `human_signal` | Rule 3 holds | A view is sent as soon as the page is open. Rules 1 and 2 stay, they have no switch |
| `events` | The events below are sent | Page views only |

## What readers do

The site counts seven events, behind the same three rules. They show which parts of a finding help.

| Event | When | What it carries |
|---|---|---|
| `copy-ticket`, `copy-link`, `copy-tasks` | A copy button of a finding or of the task list | `priority` and `kind` of the finding |
| `download` | A click on a STIX, MISP, JSON or CSV file | `file`: which of the four |
| `filter` | A filter of the live page, of the vulnerabilities, of a list or of Hunt | `filter`: which one (`priority`, `kind`, `region`, `tag`, `list` for the choices of a list, `text` for the first word typed on a page), never its value or words |
| `window` | The time window chosen on the live page | `window`: its hours, or `last-visit` |
| `open-external` | A click on a link that leaves the site | `link`: its address, `place`: where it stood (`body`, `sources`, `quote`, `facts`, `record`, `menu`, `footer`) |

The tracker sends the same technical fields with an event as with a view, such as the address of the page. **No event carries text a reader typed or copied, a cookie or an identifier.** The script holds the list of names, properties and values, and drops everything else. The address of a link is one this site printed. It leaves without its query, its fragment and any login in it, always, because a query is where a search or a token stands. An address of this site is never sent.

> **Maintainer note: send an event.** Call `if (window.siteEvent) window.siteEvent('download', { file: 'stix' });` in the click handler. With analytics off the function does not exist. It returns `false` when nothing was sent. Name the event as a plain string. A new name or value goes into `EVENTS` in `track.js`, a new name also into `TRACK_EVENTS` in `site/build.py`, and both into the table above. The build stops when a script sends a name outside the list or calls the tracker itself. Links need no call: one handler on the document sees every click. It reads the place from `data-region` on the nearest element around the link, and says `body` without one.

## Per-page coverage

Every emitted HTML page on the site loads the tracker and `track.js` exactly once: the landing page (the dynamic brief at `/`), the changes page, every day page, every entry permalink, every page of a name, a source, a topic, a region and a sector, Operations with the pages of the runs, the about pages, and the 404 page. The build's self-check verifies on every page that the tag stands with its hash and its rules.

Each page a reader opens registers as one Umami pageview because every URL is a real HTML page (the site is a static-site generator, not a SPA).

## RSS feeds are not tracked

A feed is plain XML and runs no script. The site does **not** try to count feed readers through marked addresses:

- Feed `<link>` and `<guid>` URLs are plain canonical URLs. **No UTM parameters anywhere.** No query strings, no per-source variants. The build's self-check greps for `utm_` across the entire output and fails if anything appears.
- Feed click-through registers as a normal Umami pageview on the destination page (the user's RSS reader is the referrer). Nothing else shows who reads a feed. The opening of a feed is not counted, and no event is sent for it.

## What never leaves the site

- IP addresses (Umami discards after country lookup).
- Browser version, OS version, hardware fingerprinting.
- Referer header data beyond the host.
- Any cookie, ever.
- Any LLM editorial signal: visitor data does not feed back into the agent's source-selection or topic-prioritisation logic. What is read has no influence on what is written.

## Telemetry the agent emits

Distinct from the site analytics: every fire writes a run record (`runs/YYYY-MM-DD/<run-id>.md`) whose frontmatter carries the run's telemetry: models, sub-agents, pages that could not be read, counts of entries and passes of the verifier. Those files are committed to the public repo and rendered at the operations dashboard `/ops/`. They contain no visitor data, only what the agents did during the run.

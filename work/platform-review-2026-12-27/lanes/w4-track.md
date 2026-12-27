# Lane w4-track: the tracker counts people on the production host, one function sends events

## State

Built and tested without a browser. **Not run here:** the full `site/build.py` and `site/browser_check.js`. One command that held both was denied by the auto mode check (reason given: "Destructive or Unwanted Actions", without naming the part). I did not try either again. `site/_site` is therefore still the build from before this lane: **its pages carry the old tag without the gate. Rebuild before anybody opens a page.** The small repository of `site/test_build.py` did build, with the new self-check.

## How the gate works, and why this way

The tracker's tag stays in the HTML of each page with its `integrity` hash, and gets two attributes the tracker itself reads: `data-auto-track="false"` (it sends nothing by itself) and `data-domains="<host of site.url>"` (it refuses every other host). `site/assets/js/track.js`, loaded right after it, asks it to send once all rules hold.

| Way | Decision |
|---|---|
| Attributes on the tag plus a small script | Chosen. The vendored file, its hash and the pages' policy stay as they are. The build can still read hash and gate on each page. The host is checked twice, by our script and by the tracker. If `track.js` fails, nothing is sent |
| A loader that inserts the tag | Rejected. The hash would stand in a script and not in the page, and a first click that leaves the page could be lost while the tracker loads. It would save about 2 MiB |
| The tracker's `data-before-send` hook | Not needed. With automatic tracking off only `track.js` calls the tracker, and the build stops when another script names it |

Points a reader of the code should know:

- **A bare `scroll` event is no signal.** A page scrolls by itself (an anchor, a script, "back"), and browsers mark that as genuine. What causes a person's scroll counts: wheel, touch, key, pointer. `pointerdown` and `click` count too, for assistive tools. Events made by a script (`isTrusted` false) do not.
- One view per opened page. Before, a change of the address inside a page (the tab "Tasks" adds `#action-items`) could send a second one.
- The host comes from `site.url`, not from the environment's `SITE_URL`. A name with an umlaut is written in its xn-- form.
- **Rule for addresses:** the query, the fragment and a login are always cut, not only when they look like a token. D12 says "without its query", and always cutting cannot guess wrong. Cost: two pages that differ only in the query count as one.
- Properties take only values from a closed list. That makes "no typed text" a property of the code, not a promise.

## For the lane that wires the other six events

`if (window.siteEvent) window.siteEvent('download', { file: 'stix' });` in the click handler. The function does not exist with `provider: "none"`, and returns `false` when nothing was sent.

| Name | Properties and allowed values |
|---|---|
| `copy-ticket`, `copy-link`, `copy-tasks` | `priority`: critical, high, notable, routine. `kind`: threat, incident, outage, vulnerability, research, annual-report, policy. Both may be left out |
| `download` | `file`: stix, misp, json, csv |
| `filter` | `filter`: priority, kind, region, tag, text (which filter, never its value) |
| `window` | `window`: 6, 12, 24, 48, 72, 168 (hours) or last-visit |
| `open-external` | Nothing to call. Set `data-region` to body, sources, quote, facts, record, menu or footer. No mark or another word counts as body |

- The name must be a plain string in the call, or the build stops.
- A value outside the list is dropped and the event still goes. A new filter or window goes into `EVENTS` in `track.js`. A test compares priorities, kinds and `BRIEF_WINDOW_CHOICES` with it.
- Do not put `data-umami-event` on elements: with automatic tracking off the tracker ignores it.
- A click handler that opens an outside page with `window.open` is not a click on a link and is not counted. Today no script does that.
- No `data-region` mark exists yet, so until the redesign every outside link counts as `body`.

## Files

`site/assets/js/track.js` (new), `site/test_track.js` (new), `site/build.py` (the tags, the footer line, `TRACK_EVENTS`, `track_problems`, the self-check now matches the whole snippet), `site/branding_config.py`, `config/branding.yaml` (`human_signal`, `events`, both `"on"`), `site/test_build.py`, `site/browser_check.js`, `docs/analytics.md`, `docs/customization.md`, `site/README.md`.

An empty value of a switch means `"on"`. The footer says "This site counts page views and some clicks, without cookies" and links `/about/docs/analytics/`. With events off "and some clicks" goes. With `provider: "none"` the old line "no cookies · no tracking" stays.

## Tests

- `python3 site/test_build.py`: all passed, browser part skipped (no browser here).
- `node site/test_track.js`: all pass. It runs the real vendored tracker and `track.js` on a stand-in for a page, with the tags the build writes for three configs. Six deliberate breaks of `track.js` each made it fail.
- `test_cve_pages.py` 178 of 178, `test_exports_guidance.py` 46 of 46, `tools/test_fork_sync.py` 29 of 29, `tools/test_filled_profile.py` 52 of 52.
- `check_run.py --all --fast`: 0 fail, 2 warn, both only say that `--fast` skips tests.

## Size

Before: 401.2 MiB in 20,251 files (sum of `site/_site`, the build before this lane). The change adds about 1.2 MiB: 178 bytes on each of 6,907 pages (two attributes, the second script tag, the footer sentence with its link), and one file of 4.5 KB. Computed with the build's own functions, because the full build was not run.

## For the commander

1. `JINA_API_KEYS= JINA_API_KEY= python3 site/build.py`
2. `node site/browser_check.js site/_site --tracker` is the proof. It prints what each of nine kinds of visit tried to send, serves the pages from disk under the production host's name, aborts every other request, and maps every other host name to nothing. Expected: nothing for an automated browser, before a person, on `localhost`, on another host and with a changed script file. One view after a pointer move, with events off, and with the signal off. A view and `open-external` with link and place after a click. I have only checked its syntax. Without `--tracker` the same checks run with all others.
3. Pictures wanted: `home` and `entry-short` at both widths, for the footer line (it is longer, and a link now).

### CHANGELOG, entry 4.167

- The tracker sends a page view only on the production host, never from a browser that reports automation, and only after the first sign of a person (`site/assets/js/track.js`, switch `analytics.human_signal`).
- One function sends the seven reader events of D12, with closed lists of names and values, and clicks on links that leave the site are counted (switch `analytics.events`). The build stops when a script sends another name.

### Other files that need a change (not in my scope)

- `README.md`, "Reader engagement": "The site counts page views with Umami Cloud: no cookies, no fingerprinting, no personal data, totals only." becomes "The site counts page views and a few kinds of clicks with Umami Cloud: no cookies, no fingerprinting, no personal data, totals only. A view counts only after a person moves, scrolls, types or touches."
- A decision record (D12 asks for a short one, D18 changes who is counted). `python3 tools/adr.py new "The tracker waits for a person, and one function sends the reader events"`, then `index` and `check`. Text:
  - **Context:** The tracker sent a view as soon as a page was open, from any host. An automated browser that runs scripts was counted as a reader. Nothing showed which parts of a finding help.
  - **Decision:** The operator, on 2026-12-27: "Yes add these tracking to the page, ensure it can be disabled over config like every other tracking" (D12), and on counting a view only after a human signal: "This sounds like a good idea, build this" (D18). The tag carries `data-auto-track="false"` and `data-domains`. `track.js` asks the tracker to send, on the host of `site.url`, never under automation, and after the first pointer move, wheel, key or touch. Seven events go through one function with closed lists of names and values. An outside address leaves without its query. Two switches: `analytics.human_signal`, `analytics.events`.
  - **Consequences:** A reader who never moves, scrolls or touches is not counted. The vendored file, its hash and the pages' policy are unchanged. A new event needs a line in `track.js`, in `TRACK_EVENTS` and in `docs/analytics.md`.
  - **Alternatives rejected:** a loader that inserts the tag (the hash would leave the page, a first click could be lost). An attribute on every link (size). Counting a bare scroll event (pages scroll by themselves).
  - **Reopen when:** automated browsers send these signals too, or a new release of the tracker reads its tag in another way.
  - **Links:** 0061, `docs/analytics.md`, D12, D18.

## Skills

`engineering:system-design`, `engineering:testing-strategy`, `engineering:code-review` (own diff: it led to accepting an empty switch value as "on").

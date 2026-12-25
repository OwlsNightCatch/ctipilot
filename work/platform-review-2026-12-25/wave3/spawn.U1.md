# Lane U1: the live feed, which updates resurface, and the UI

Read `work/platform-review-2026-12-25/wave3/common.md`. Write your report to `wave3/U1.md`.

## Part 1: what the reader meets today

Build the site from the tree in a copy and look at it in the pre-installed Chromium (`require('playwright')` works from any directory) at 1440 and 390 pixels wide: the landing page with its default window and with a 7 day window, the action items, one short entry, one long entry, one entry with several update sections, an entity page, a product page, search, the threat model page. For each, write down what a responder with 60 seconds sees first, what they must scroll or click for, and what competes for attention. Count: words and cards above the fold, how an updated entry differs from a new one in the feed, clicks from the landing page to "what must I do now".

## Part 2: updates in the feed

From the store, for the last 30 days: how many feed positions went to new entries and how many to updated ones, per priority. For every update record: which frontmatter fields it moved and what its section says. Classify each by whether it changes what a defender does or knows to act (exploitation newly confirmed, a patch or a fix condition, a wider or narrower affected set that touches the constituency, a priority change, a new action, a new detection or compromise check) or only adds detail (another source, attribution colour, numbers, background). Report the share, with ten examples of each class.

Then design the rule. Today `updated_at` moves on every non-internal record of type `update`, and the feed orders by priority, then latest activity. Propose: how an update is marked as one that resurfaces (prefer a rule a tool derives from the fields the record moved, with the composer able to state the reason in one line, over free judgement), what a resurfaced entry shows in the feed (the change first, in one or two lines, not the whole card again), where an update that does not resurface is still visible (the entry page, a quiet "changed" list), and the order of the feed. Replay the rule on three past days and show the feed before and after as two plain lists.

## Part 3: the UI rework

Propose a design a small team could build in the existing static site, not a mock of another product. State the information hierarchy for the landing page and for the entry page (what is always visible, what is one click away, what moves to the bottom), the components (the feed row or card with its fields, the "what changed" line, the action list, the entry header with the facts a responder checks first, the labelled lines, collapsed detail), how filters and the time window work, and the phone layout. Say what you remove. Keep every existing function and URL.

Build the two most important screens as a working prototype in your copy (the landing page and the entry page, on real entries of the last week), take before and after screenshots at both widths, and keep the eight most telling ones under `work/platform-review-2026-12-25/wave3/shots/` as PNG at device scale factor 2, each under 600 KB.

## Report

`wave3/U1.md`: findings with numbers, the update rule with its replay, the design (hierarchy, components, removals), the prototype's file list in your scratch copy with a note on what an implementer can reuse, and "Requests": the exact data model, tool, gate and prompt changes the design needs, each with the reason. Return at most 25 lines.

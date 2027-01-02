---
name: covered-story-marks
description: Open before changing title_matcher in tools/coverage_lookup.py, which marks probe and news items as already covered
type: feedback
area: pipeline
---

# Tuning the covered-story marks

## Rules

- **Measure a change to `title_matcher` over the unseen probe items of several fires, not over one fire's slices.** Why: a figure taken from one fire missed the noise, and another count took in seen items (2026-12-06).
- **Check that a tightening only removes marks that the previous version made.**
- **Weigh a false mark as the costlier error.** Why: it can make an agent skip a new story.
- **Do not raise from six the number of registry records that may carry a single marking word.** Why: raising it to twelve let "apple", "github" and "azure" through on the 2026-12-06 slices.

## Facts

- An item of `work/*/probe.json` is unseen when it has neither `seen_in` nor `triaged_in`.

## Recorded elsewhere

- [tools/coverage_lookup.py](../tools/coverage_lookup.py): the docstring of `title_matcher` holds the rules the marks follow.

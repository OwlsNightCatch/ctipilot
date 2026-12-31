"""The text patterns the build's self check stops on, in one small module.

`site/build.py` looks for them in every file it wrote and refuses the build
(exit 4) on a hit, or warns. They stand here, without any import of the build,
so that the gate (`tools/check_run.py`) can look for the same in the text of an
entry before it is published, and never has to keep a copy.

Two stops are not here. The key-shaped strings: `scan_for_secrets` in
`site/build.py`. The placeholders of the Markdown renderer: three patterns in
`self_check` of `site/build.py`, which a test of the gate reads there
(`tools/test_check_run.py`), so they move together with that test.

Each pattern is applied by the build to a rendered file, not to the Markdown
of an entry. What that means for a block of detection code is said per pattern.
"""

from __future__ import annotations

import re

# No em dash anywhere the site renders text. The build spares what stands in
# `<pre>` or `<code>` of a page (CODE_SPAN_RE). The ticket text of a finding
# page carries the entry's Markdown outside such a tag, so an em dash in a code
# span or in a code block of an entry stops the build all the same.
EM_DASH = "\u2014"
CODE_SPAN_RE = re.compile(r"<(pre|code)\b[^>]*>.*?</\1>", re.DOTALL | re.IGNORECASE)

# A page that sends the reader on by itself. Read on the HTML of a page, where
# code is escaped: a quote is an entity there, so only the form without a
# quote reaches this pattern from the text of an entry.
REFRESH_RE = re.compile(r'http-equiv=["\']?refresh', re.I)

# A tracking parameter in a URL. A warning, and the build goes on.
UTM_RE = re.compile(r"[?&]utm_[a-z_]+=", re.IGNORECASE)

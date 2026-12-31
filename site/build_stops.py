"""What the build's self check looks for in a text, in one small module.

`site/build.py` looks for these in every file it wrote and refuses the build
(exit 4) on a hit, or warns. They stand here, without any import of the build,
so that the gate (`tools/check_run.py`) can look for the same in the text of an
entry before it is published, and never has to keep a copy.

`table()` is the list of them: one row per check that the text of an entry can
reach, with its name, whether it stops the build or warns, the text the build
gives it, and the function that says whether a text hits. The self check of
the build runs every text check through its row (`stop(<name>)`), and words
the finding. A new check of text is a new row here, never a test written in
the build: a test of the gate (`tools/test_check_run.py`) reads the table and
fails until the gate runs the row too, or says why it need not.

The patterns in upper case are the ones the gate runs by name. The key-shaped
strings are a row as well. Their patterns stand in `site/text_guard.py`,
which the row loads when it is first asked.

Each row is applied by the build to a written file, not to the Markdown of an
entry. What that means for a block of detection code is said per pattern.
"""

from __future__ import annotations

import functools
import re
from typing import Callable, Iterator, NamedTuple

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

# What the Markdown renderer puts in place of a code span or a link while it
# works (the byte, then `CODE0` or `LINK1`, then the byte). Left on a page, it
# shows that the substitution broke. The first two patterns only open the
# check. The build stops on the byte, or on the strict form: the word `CODE`
# with a number and no letter beside it, wherever the text comes from.
PLACEHOLDER_BYTE = "\x00"
CODE_PLACEHOLDER_RE = re.compile(r"\bCODE\d+\b")
LINK_PLACEHOLDER_RE = re.compile(r"\bLINK\d+\b(?!\.html)")
CODE_PLACEHOLDER_STRICT_RE = re.compile(r"(?<![A-Za-z])CODE\d+(?![A-Za-z])")


# --- the feed -----------------------------------------------------------
#
# Two warnings read the content of a feed item (`content:encoded`), without
# what stands in `<code>` or `<pre>`: Markdown that reached a feed reader as
# the marks it was written with. Lower case on purpose: the gate runs neither
# yet, and its test holds every upper-case name of this module to a row of its
# own table.
_feed_content_re = re.compile(r"<content:encoded><!\[CDATA\[(.+?)\]\]></content:encoded>", re.DOTALL)
_feed_code_re = re.compile(r"<code\b[^>]*>.*?</code>", re.DOTALL)
_feed_pre_re = re.compile(r"<pre\b[^>]*>.*?</pre>", re.DOTALL)
_feed_link_re = re.compile(r"\[[^\]\n]{1,80}\]\((https?://)")


def feed_prose(feed: str) -> Iterator[str]:
    """The content of each item of a feed file, in order, without what stands
    in `<code>` or `<pre>`: the text the two feed rows read."""
    for m in _feed_content_re.finditer(feed):
        yield _feed_pre_re.sub("", _feed_code_re.sub("", m.group(1)))


# --- the table ----------------------------------------------------------

class Stop(NamedTuple):
    """One check of the self check that the text of an entry can reach."""
    name: str
    effect: str                  # "stop": the build ends with exit 4. "warn": it goes on and says so
    reads: str                   # the text the build gives it: one of the forms `table` names
    patterns: tuple[str, ...]    # the upper-case names of this module it reads
    hits: Callable[[str], bool]  # whether a text of that form holds what the row looks for


def _placeholder(text: str) -> bool:
    # Two steps, as the build always took them. The loose patterns open the
    # check, the byte or the strict form decides. So `EXIT_CODE1` alone hits
    # nothing (no loose pattern opens on it), and `CODE0` does.
    # (Substring gates first: a regex that opens with `\b` scans the whole
    # page, and almost no page holds either word.)
    if (PLACEHOLDER_BYTE in text or ("CODE" in text and CODE_PLACEHOLDER_RE.search(text))
            or ("LINK" in text and LINK_PLACEHOLDER_RE.search(text))):
        # The literal word "CODE" can appear in legitimate prose. Only a number
        # beside it, in the exact shape and not as part of a word, is a hit.
        return bool(PLACEHOLDER_BYTE in text or ("CODE" in text and CODE_PLACEHOLDER_STRICT_RE.search(text)))
    return False


def _em_dash(text: str) -> bool:
    # (The strip only runs on a file that holds a dash at all.)
    return EM_DASH in text and EM_DASH in CODE_SPAN_RE.sub("", text)


def _tracking(text: str) -> bool:
    # Every case variant of `utm_` holds "m_" or "M_": a cheap gate.
    return ("m_" in text or "M_" in text) and bool(UTM_RE.search(text))


def _key(text: str) -> bool:
    import text_guard  # noqa: PLC0415  (loads content_model: only when a text is first scanned)
    return bool(text_guard.scan_for_secrets(text))


@functools.cache
def table() -> tuple[Stop, ...]:
    """Every check of the build's self check that the text of an entry can
    reach. `reads` is one of:

    - `page`: a written `.html` file, as it stands. Text of an entry is
      escaped there, and code stands in `<pre>` or `<code>`.
    - `page-or-feed`: a written `.html` or `.xml` file, as it stands.
    - `file`: every written `.html`, `.xml`, `.md`, `.json` and `.txt` file. A
      `.json` file holds a text as a JSON string, a `.md` file as written.
    - `feed-content`: the content of one item of a feed, without what stands
      in `<code>` or `<pre>` (`feed_prose`)."""
    return (
        Stop("placeholder", "stop", "page",
             ("PLACEHOLDER_BYTE", "CODE_PLACEHOLDER_RE", "LINK_PLACEHOLDER_RE", "CODE_PLACEHOLDER_STRICT_RE"), _placeholder),
        Stop("refresh", "stop", "page", ("REFRESH_RE",), lambda text: bool(REFRESH_RE.search(text))),
        Stop("em-dash", "stop", "page-or-feed", ("EM_DASH", "CODE_SPAN_RE"), _em_dash),
        Stop("tracking-parameter", "warn", "page-or-feed", ("UTM_RE",), _tracking),
        Stop("key", "stop", "file", (), _key),
        Stop("feed-emphasis", "warn", "feed-content", (), lambda text: "**" in text),
        Stop("feed-link", "warn", "feed-content", (), lambda text: bool(_feed_link_re.search(text))),
    )


def stop(name: str) -> Stop:
    """The row of that name. A name the table does not hold is a mistake in the caller."""
    return next(s for s in table() if s.name == name)

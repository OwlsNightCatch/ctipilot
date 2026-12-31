"""What the build does to a text before a page holds it, and the scan for
key-shaped strings, in one small module.

`site/build.py` strips an entry of what a reader cannot see when it loads it
(`_strip_controls`) and refuses the build when a written file holds a string
in the shape of a key (`scan_for_secrets`). Both stand here, with nothing of
the build beside them, so that the gate (`tools/check_run.py`) reads a text as
the build does without loading the build. The build imports every name from
here under the name it always had, so `build.scan_for_secrets` and
`build._strip_controls` are these same functions.

The module imports `re` and `content_model` (for what counts as unseen).
"""

from __future__ import annotations

import re

import content_model

# === INPUT SANITISATION =================================================

# ASCII control chars (excluding `\t`, `\n`, `\r`) and DEL. These never
# appear in legitimate brief / docs Markdown; they can confuse the
# renderer's `\x00`-prefixed placeholder substitution loop and should
# not survive into the output (the end-of-build self-check already
# refuses output that contains `\x00`, but stripping at the input
# boundary makes the renderer pipeline impossible to confuse in the
# first place).
_CONTROL_CHAR_RE = re.compile(r"[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]")


def _strip_controls(text: str) -> str:
    """Strip ASCII control characters that have no place in Markdown
    input, and what a reader cannot see. Tab / newline / carriage-return are
    preserved."""
    if not text:
        return text
    return content_model.UNSEEN_RE.sub("", _CONTROL_CHAR_RE.sub("", text))


# === SECRET REDACTOR (write-time) =======================================
#
# Last-line guard against the agent accidentally pasting a credential
# into a brief, the docs, or the search index. Runs at the emit boundary,
# inspecting every emitted page / feed / JSON blob for known
# secret-shaped tokens. Refuses the build (non-zero exit) if any pattern
# hits — failing the build is preferable to silently propagating a
# secret to the public site, RSS feeds, and gh-pages.
#
# This is *not* a substitute for keeping secrets out of the runner. It
# is a defence-in-depth check for the autonomous-agent failure mode where
# the agent paraphrases the runner's environment into prose.
_SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("AWS access key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("AWS secret access key (heuristic)",
     re.compile(r"(?i)\baws_secret_access_key\s*[:=]\s*[\"']?[A-Za-z0-9/+=]{40}[\"']?")),
    # GitHub fine-grained PAT format: github_pat_<22 chars>_<59 chars>.
    # `\b` is unreliable around the underscore, so we drop it and rely on
    # the surrounding non-word context being absent of word characters.
    ("GitHub fine-grained PAT",
     re.compile(r"github_pat_[A-Za-z0-9]{22}_[A-Za-z0-9_]{50,}")),
    ("GitHub classic / OAuth token",
     re.compile(r"\b(?:ghp|gho|ghs|ghr|ghu)_[A-Za-z0-9]{36,255}\b")),
    ("Anthropic API key",
     re.compile(r"\bsk-ant-(?:api|admin|sid)[A-Za-z0-9]*-[A-Za-z0-9_-]{20,}\b")),
    ("OpenAI API key",
     re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{30,255}\b")),
    ("Slack token",
     re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("Stripe live key",
     re.compile(r"\b(?:sk|pk|rk)_live_[A-Za-z0-9]{20,}\b")),
    # Google API keys are exactly 39 chars including the AIza prefix
    # (4 + 35 = 39). Match exactly that to avoid false-positives on
    # arbitrary base64 substrings starting with AIza.
    ("Google API key",
     re.compile(r"(?<![A-Za-z0-9_-])AIza[0-9A-Za-z_-]{35}(?![A-Za-z0-9_-])")),
    ("PEM private key block",
     re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED |PGP )?PRIVATE KEY-----")),
    # Real JWTs have base64url segments. Each segment is at least 6
    # chars in practice (a header alone is ~30); we accept ≥6 to keep
    # the test sample short while still excluding obvious non-JWT
    # 3-segment dotted strings.
    ("JWT (eyJ. style)",
     re.compile(r"\beyJ[A-Za-z0-9_-]{6,}\.[A-Za-z0-9_-]{6,}\.[A-Za-z0-9_-]{6,}\b")),
]


# Scan gate: the lowercase literal(s) every pattern above cannot match
# without, and whether that literal must open a word (the pattern starts
# with `\b`). A substring test runs at C speed while each regex costs a full
# scan of the text, so a clean file (all of them, normally) costs one
# `lower()` and a few substring tests instead of eleven regex passes. A
# single combined alternation was measured first and is SLOWER in CPython
# (the alternation is tried at every position), so the gate stays literal.
# A NEW PATTERN MUST ADD ITS ANCHOR HERE: site/test_build.py feeds one
# sample per pattern through scan_for_secrets and fails on a missed label.
_SECRET_ANCHORS: dict[str, tuple[tuple[str, ...], bool]] = {
    "AWS access key id": (("akia",), True),
    "AWS secret access key (heuristic)": (("aws_secret_access_key",), True),
    "GitHub fine-grained PAT": (("github_pat_",), False),
    "GitHub classic / OAuth token": (("ghp_", "gho_", "ghs_", "ghr_", "ghu_"), True),
    "Anthropic API key": (("sk-ant-",), True),
    "OpenAI API key": (("sk-",), True),
    "Slack token": (("xoxa-", "xoxb-", "xoxp-", "xoxr-", "xoxs-"), True),
    "Stripe live key": (("_live_",), False),
    "Google API key": (("aiza",), False),
    "PEM private key block": (("-----begin ",), False),
    "JWT (eyJ. style)": (("eyj",), True),
}
_ASCII_WORD = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_")


def _secret_anchor_present(lowered: str, literals: tuple[str, ...], word_start: bool) -> bool:
    """True when `lowered` holds one of `literals` where the pattern could
    match: anywhere, or (word_start) not glued to a preceding ASCII word
    character, the one case where the pattern's leading `\b` must fail."""
    for lit in literals:
        i = lowered.find(lit)
        while i >= 0:
            if not word_start or i == 0 or lowered[i - 1] not in _ASCII_WORD:
                return True
            i = lowered.find(lit, i + 1)
    return False


def scan_for_secrets(text: str) -> list[tuple[str, str]]:
    """Return [(pattern_label, matched_excerpt), …] for any hits in `text`.
    Empty list means clean. Each pattern runs only when its anchor literal
    (`_SECRET_ANCHORS`) is present; a pattern without an anchor always
    runs."""
    lowered = text.lower()
    out: list[tuple[str, str]] = []
    for label, pat in _SECRET_PATTERNS:
        anchor = _SECRET_ANCHORS.get(label)
        if anchor is not None and not _secret_anchor_present(lowered, *anchor):
            continue
        m = pat.search(text)
        if m:
            sample = m.group(0)
            # Truncate so we don't echo the secret whole into stderr.
            redacted = sample[:8] + "…" + sample[-4:] if len(sample) > 16 else "***"
            out.append((label, redacted))
    return out


_SECRET_MASKS = [re.compile(pat.pattern, pat.flags & ~re.UNICODE | re.ASCII) for _label, pat in _SECRET_PATTERNS]


def mask_secrets(text: str) -> str:
    """`text` without any string `scan_for_secrets` would report. For words
    of outside records only (cve_stream.build): there a key-shaped string is
    somebody else's and must not stop a publish. Everywhere else the scan
    refuses the build. ASCII matching, because JSON writes a letter such as
    e-acute as an escape, which then ends a word. A closing quote stays, so
    markup around a match stays whole."""
    if not any(_secret_anchor_present(text.lower(), lits, False) for lits, _w in _SECRET_ANCHORS.values()):
        return text
    for pat in _SECRET_MASKS:
        text = pat.sub(lambda m: "[removed]" + (m.group(0)[-1] if m.group(0)[-1] in "\"'" else ""), text)
    return text

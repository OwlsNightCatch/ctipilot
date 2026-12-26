#!/usr/bin/env bash
# .claude/hooks/setup-deps.sh — SessionStart hook
#
# Ensure python dependencies the fetch bridge relies on are present in this
# container. Routine fires run in a fresh, ephemeral container cloned from
# main, so anything pip-installed is gone by the next fire — this hook
# reinstalls it idempotently at session start.
#
# Currently: trafilatura (https://github.com/adbar/trafilatura) — the
# standard capture/extraction layer for `tools/fetch_source.py extract`
# (operator directive 2026-08-24: capture websites with trafilatura, keep
# the metered jina reader strictly last-resort, avoid WebFetch summaries).
#
# Also PyYAML (2026-12-07): tools/findings_digest.py and findings_close.py
# import it unconditionally and the verifier and retro tools fall back to it
# for wrapped scalars. The base image carries it only as a dependency of
# conan, so an image change would break every fire's Phase 2.
#
# Versions are pinned in tools/requirements.txt, and the pins hold for what
# this hook installs. An image that already brings both modules keeps its own
# versions (this one brings a newer PyYAML than the pin). If the pinned install fails,
# the hook falls back to the unpinned install so the container still works.
#
# Best-effort: failures are logged to stderr but never block the session —
# fetch_source.py degrades gracefully when the module is absent.

set -u

# `python3 -m pip` installs for the interpreter that the bridge actually runs as
# `python3` (2026-10-06: a bare `pip` belonged to /usr/bin/python3 while PATH resolved
# python3 to /usr/local/bin/python3, so every `extract` fell back to raw HTML).
if python3 -c "import yaml, trafilatura" 2>/dev/null; then
    exit 0
fi

requirements="$(dirname "${BASH_SOURCE[0]}")/../../tools/requirements.txt"
echo "[setup-deps] installing pinned packages (first run in this container)…" >&2
if ! python3 -m pip install --quiet --timeout 120 --retries 3 -r "$requirements" >&2; then
    echo "[setup-deps] WARNING: pinned install from tools/requirements.txt failed, falling back to unpinned packages" >&2
    if ! python3 -c "import yaml" 2>/dev/null; then
        echo "[setup-deps] installing PyYAML…" >&2
        python3 -m pip install --quiet --timeout 120 --retries 3 pyyaml >&2 \
            || echo "[setup-deps] PyYAML install failed, so findings_digest.py cannot run" >&2
    fi
    if python3 -c "import trafilatura" 2>/dev/null; then
        exit 0
    fi
    python3 -m pip install --quiet --timeout 120 --retries 3 trafilatura >&2 || {
        echo "[setup-deps] trafilatura install failed — fetch_source.py falls back to direct/jina" >&2
        exit 0
    }
fi
echo "[setup-deps] trafilatura $(python3 -c 'import trafilatura;print(trafilatura.__version__)') ready" >&2

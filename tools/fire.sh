#!/usr/bin/env bash
# tools/fire.sh <claude|opencode> <cti-run|quality-audit> [options of tools/fire.py]
#
# One fire of the pipeline on any host: a timer, a CI job, a person in a
# container. This script is the thin first step. It works before any Python
# package is installed and does four things:
#
#   1. checks that git and python3 (3.9 or newer) are there,
#   2. refuses to go on outside a container (approvals are off in both
#      harnesses, so the container is the boundary: tools/fire.py
#      --check-container says what was looked for),
#   3. installs the pinned packages of tools/requirements.txt for the
#      interpreter that runs as `python3`, the way .claude/hooks/setup-deps.sh
#      does in the cloud routine: only when an import is missing, pinned
#      first, unpinned as the fallback, and a failure is reported and never
#      stops the fire (`tools/fetch_source.py` degrades without the extractor).
#      CTIPILOT_SKIP_INSTALL=1 skips the step for an image that brings them.
#   4. hands over to `python3 tools/fire.py "$@"`, the launcher. Its --help
#      has the settings, the output lines and the exit codes.
#
# Exit codes are those of tools/fire.py. This script itself ends with 2
# (nothing started) when git, python3 or the container is missing.
#
# Runs with bash 3.2 and newer (Debian, Ubuntu, Alpine with bash, macOS).

set -u

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

say() { printf 'fire: %s\n' "$*" >&2; }

refuse() {
    say "$*"
    lines='fire=refused
run_id=
branch=
stalled=false
harness_exit=
log=
main_changed=false'
    printf '%s\n' "$lines"
    if [ -n "${CTIPILOT_OUTPUT:-}" ]; then
        printf '%s\n' "$lines" >> "$CTIPILOT_OUTPUT" 2>/dev/null || true
    fi
    exit 2
}

case " $* " in
    *" -h "*|*" --help "*)
        command -v python3 >/dev/null 2>&1 || { say "python3 is not installed"; exit 2; }
        exec python3 "$here/fire.py" "$@"
        ;;
esac

command -v git >/dev/null 2>&1 || refuse "git is not installed: the fire clones, commits and pushes with it"
command -v python3 >/dev/null 2>&1 || refuse "python3 is not installed: every tool of the pipeline is Python"
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' 2>/dev/null \
    || refuse "python3 is older than 3.9: the tools need 3.9 or newer"

# The container check comes before the install: outside a container the
# install would change the Python of the machine it was started on by mistake.
python3 "$here/fire.py" --check-container || refuse "not started: no container was found (see the line above)"

install_packages() {
    if python3 -c "import yaml, trafilatura" 2>/dev/null; then
        return 0
    fi
    say "installing the pinned packages of tools/requirements.txt (first run in this container)"
    if python3 -m pip install --quiet --timeout 120 --retries 3 -r "$here/requirements.txt" >&2; then
        return 0
    fi
    say "WARNING: the pinned install failed, falling back to unpinned packages"
    if ! python3 -c "import yaml" 2>/dev/null; then
        python3 -m pip install --quiet --timeout 120 --retries 3 pyyaml >&2 \
            || say "WARNING: PyYAML could not be installed: tools that read YAML will fail and the fire will say so"
    fi
    if ! python3 -c "import trafilatura" 2>/dev/null; then
        python3 -m pip install --quiet --timeout 120 --retries 3 trafilatura >&2 \
            || say "WARNING: trafilatura could not be installed: tools/fetch_source.py falls back to its other readers"
    fi
    return 0
}

if [ "${CTIPILOT_SKIP_INSTALL:-}" = "1" ]; then
    python3 -c "import yaml, trafilatura" 2>/dev/null \
        || say "WARNING: CTIPILOT_SKIP_INSTALL=1, and this python3 imports no yaml or no trafilatura"
else
    install_packages
fi

exec python3 "$here/fire.py" "$@"

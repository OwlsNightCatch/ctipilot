"""What the test suites share about the organization's own files.

A suite never asserts on the live config/org-profile.yaml, config/branding.yaml
or threat-model/: an organization fills them, its gate runs the same suites, and
one that expects the empty public example stops every fire of that organization.
A test brings its own values. The few tests that pin the public example itself
call `only_upstream` and skip where the repository is an instance.
tools/test_filled_profile.py runs the suites over a filled copy. The same holds for config/vulnerability-rules.yaml:
a suite that needs the shipped values calls `fixed_rules`.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def is_instance() -> bool:
    """`fork_sync.py init` wrote config/instance.yaml: an organization's own copy."""
    return (ROOT / "config" / "instance.yaml").is_file()


def fixed_rules() -> None:
    """From here on this process reads the copy of the shipped vulnerability rules in tools/fixtures/, so an organization that
    changes a limit, an age or a rule breaks no test. tools/test_vuln_known.py compares the copy with the shipped file."""
    import vuln_known as vk
    import vuln_rules as vr
    vr.RULES = ROOT / "tools" / "fixtures" / vr.RULES.name
    vr.shipped.cache_clear()
    vk.shipped_rules.cache_clear()


def only_upstream(test: str, why: str) -> bool:
    """True in the public example. In an instance it prints the skip."""
    if is_instance():
        print(f"  skip {test}: config/instance.yaml exists, {why}")
        return False
    return True

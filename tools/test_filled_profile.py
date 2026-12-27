#!/usr/bin/env python3
"""The test suites pass in an organization's filled copy.

    python3 tools/test_filled_profile.py [-v]

The gate runs every suite in every fire, in an instance as well. A suite that
expects the empty public example (no attack surface, no exclusion, the press of
Switzerland, `main`) stops each fire of an organization that filled its profile.
This one builds two filled copies in a temporary directory, without entries. The
first holds tools/fixtures/filled-profile.yaml with a triage scheme, and runs
every suite, a new one as well. The second still holds the section `watchlist`,
which the attack surface replaced, and runs the suites that read the surface.
Both have branding, threat model records and a config/instance.yaml.

In an instance this suite skips: there the gate runs all suites over the real
values.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import fork_sync as fs  # noqa: E402
import suite_profile  # noqa: E402

# Left out for their run time, about 20 seconds each. test_publish_run.py works
# in repositories it makes up. test_fork_sync.py fills the profile by itself.
SLOW = {"test_publish_run.py", "test_fork_sync.py"}
# The suites of the tools that read the attack surface.
SECOND = ("test_threat_model.py", "test_plan_sweep.py", "test_scope_rules.py", "test_run_summary.py", "test_merge_state.py")
FIXTURE = "tools/fixtures/filled-profile.yaml"
BRANDING = {("site", "name"): "Example Watch", ("site", "wordmark_strong"): "Example", ("site", "wordmark_accent"): "Watch",
            ("site", "tagline"): "Example Bank threat intelligence", ("site", "url"): "https://cti.example.org/",
            ("site", "github_repo"): "", ("site", "hero_title"): "Example brief", ("theme", "dark", "accent"): "#006699",
            ("analytics", "provider"): "none"}
WATCHLIST = '''watchlist:
  products:
    - name: "Example Server"
      vendor: "Example Vendor"
      exposure: "internal"
      criticality: "high"
  suppliers:
    - name: "Example Hosting AG"
      relationship: "managed service provider"
      criticality: "high"
'''
TRIAGE = '''vulnerability_triage:
  intro: "Example patch classes."
  default_category: "P3"
  categories:
    - id: "P1"
      name: "Emergency"
      criteria: "Exploited and internet-facing."
      response: "Patch within a day."
    - id: "P3"
      name: "Scheduled"
      criteria: "Everything else."
      response: "Next patch window."
'''


def swap(text: str, *pairs: tuple[str, str]) -> str:
    for old, new in pairs:
        assert text.count(old) == 1, f"{FIXTURE} holds {text.count(old)} times: {old[:60]!r}"
        text = text.replace(old, new)
    return text


def older_form(text: str) -> str:
    """The fixture as an instance filled it before the attack surface replaced the watchlist."""
    head, rest = text.split("\nattack_surface:\n")
    head += "\n" + rest[rest.index("scope_exclusions:\n"):]
    return swap(head, ("scope_exclusions:\n", WATCHLIST + "scope_exclusions:\n"),
                ('home_region: "dach"', 'home_region: "uk"'), ('country: "AT"', 'country: "BE"'),
                ('site_url: ""', 'site_url: "https://cti.example.org/"'), ('confirm: "main"', 'confirm: "none"'))


def build(root: Path, profile: str) -> None:
    """The platform's files, no content, and what an organization writes."""
    man = fs.load_manifest(ROOT, None)
    for rel in fs.tracked(ROOT):
        src, empty = ROOT / rel, fs.emptied(rel)
        if not src.is_file() or man.cls(rel) == "instance" and not empty and rel != "README.md":
            continue
        dst = root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if empty:
            dst.write_text(empty(src.read_text(encoding="utf-8")), encoding="utf-8")
        else:
            shutil.copy2(src, dst)
    (root / "config/org-profile.yaml").write_text(profile, encoding="utf-8")
    brand = (root / "config/branding.yaml").read_text(encoding="utf-8")
    for path, value in BRANDING.items():
        brand = fs.set_value(brand, path, value)
    (root / "config/branding.yaml").write_text(brand, encoding="utf-8")
    (root / fs.INSTANCE).write_text(fs.INSTANCE_TEXT.format(
        url="https://up.example/", branch="main", commit="0" * 40, version="4.1", today="2026-12-25"), encoding="utf-8")
    # one record of each kind, as threat-model/README.md shows them
    text = (ROOT / "threat-model/README.md").read_text(encoding="utf-8")
    kinds = {"pir": "requirements", "rfi": "requirements", "event": "events", "scenario": "scenarios"}
    for block in re.findall(r"```yaml\n(.*?)```", text, re.S):
        rid, kind = (re.search(rf"^{k}: (\S+)", block, re.M).group(1) for k in ("id", "type"))
        f = root / "threat-model" / kinds.pop(kind) / f"{rid}.md"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(block, encoding="utf-8")
    assert not kinds, f"threat-model/README.md shows no {kinds}"


def main() -> int:
    if not suite_profile.only_upstream("test_filled_profile.py", "the gate runs every suite over its own values"):
        return 0
    fixture = (ROOT / FIXTURE).read_text(encoding="utf-8")
    filled = swap(fixture, ('vulnerability_triage:\n  intro: ""\n  default_category: ""\n  categories: []\n', TRIAGE))
    every = [f"tools/{s.name}" for s in sorted((ROOT / "tools").glob("test_*.py")) if s.name not in SLOW | {Path(__file__).name}]
    every.insert(0, "site/test_build.py")  # the longest first
    copies = {"filled": (filled, every), "watchlist": (older_form(fixture), [f"tools/{s}" for s in SECOND])}
    tmp, t0 = Path(tempfile.mkdtemp(prefix="filled-profile-")), time.monotonic()
    env = {**os.environ, "TMPDIR": str(tmp), "PYTHONDONTWRITEBYTECODE": "1", "JINA_API_KEYS": "", "JINA_API_KEY": ""}

    def run(name: str, *cmd: str) -> tuple[str, int, str, float]:
        start = time.monotonic()
        p = subprocess.run([sys.executable, *cmd], cwd=tmp / name, env=env, capture_output=True, text=True, timeout=110)
        return f"{name}: {cmd[0]}", p.returncode, p.stdout + p.stderr, time.monotonic() - start
    try:
        jobs = []
        for name, (profile, suites) in copies.items():
            build(tmp / name, profile)
            _, code, out, _ = run(name, "tools/compose_prompts.py", "--write", "--quiet")
            assert code == 0, f"{name}: the made-up profile is not valid\n{out}"
            jobs += [(name, s) for s in suites]
        with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
            results = list(pool.map(lambda j: run(*j), jobs))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    bad = [r for r in results if r[1]]
    for label, code, out, took in results:
        if code or "-v" in sys.argv[1:]:
            print(f"  {'FAIL' if code else 'ok  '} {label} ({took:.1f} s)")
        if code:
            lines = out.strip().splitlines()
            shown = [ln for ln in lines if ln.startswith("  FAIL test_")] or [ln for ln in lines if "FAIL" in ln]
            print("\n".join("       " + ln[:300] for ln in shown[:6] + lines[-3:]))
    if bad:
        print("A suite reads the organization's own files. It brings its own values, or pins the public example "
              "with suite_profile.only_upstream.")
    print(f"{len(results) - len(bad)}/{len(results)} passed in {time.monotonic() - t0:.0f} s")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

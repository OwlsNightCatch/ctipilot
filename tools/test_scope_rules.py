#!/usr/bin/env python3
"""Offline self-test for `tools/scope_rules.py`.

    python3 tools/test_scope_rules.py

A scope rule that matches too much hides a finding the organization needs.
Pins: whole-word terms, the every-product rule, the severity safeguard,
expiry through the review day, the empty default, and a replay over a fixture
store that writes nothing.
"""
from __future__ import annotations

import contextlib
import io
import sys
import tempfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_prompts as cp  # noqa: E402
import scope_rules as sr  # noqa: E402
import suite_profile  # noqa: E402


def _rule(rid="no-kvm-xen", terms=("Proxmox", "Xen Orchestra"), effect="drop",
          added="2026-01-10", review_by="2026-07-10") -> dict:
    return {"id": rid, "name": f"{rid} products", "match": list(terms), "effect": effect,
            "reason": "test", "added": added, "review_by": review_by}


RULES = [_rule(), _rule("no-panels", ("cPanel", "CAREL"), "brief")]


def test_terms_match_whole_words_in_any_case():
    assert sr.match(RULES, ["PROXMOX Virtual Environment"])["id"] == "no-kvm-xen"
    assert sr.match(RULES, ["xen-orchestra"])["id"] == "no-kvm-xen"
    assert sr.match(RULES, ["careless whisper"]) is None
    assert sr.match(RULES, ["xcPanel"]) is None


def test_every_affected_product_must_be_excluded():
    assert sr.match(RULES, ["Proxmox VE", "Debian"]) is None
    assert sr.match(RULES, []) is None and sr.match(RULES, [" "]) is None
    assert sr.match([], ["Proxmox VE"]) is None
    both = sr.match(RULES, ["Proxmox VE", "cPanel"])
    assert both["id"] == "no-panels", "the milder effect goes first"


def test_no_rule_touches_a_critical_or_an_exploited_high_finding():
    p = ["Proxmox VE"]
    assert sr.match(RULES, p, exploited=True, severity="critical") is None
    assert sr.match(RULES, p, exploited=False, severity="critical") is None, "critical, exploited or not"
    assert sr.match(RULES, p, exploited=True, severity="High") is None
    assert sr.match(RULES, p, exploited=True) is None, "an unknown severity counts as high"
    assert sr.match(RULES, p, exploited=True, severity="notable")["id"] == "no-kvm-xen"
    assert sr.match(RULES, p, severity="high")["id"] == "no-kvm-xen"


def test_a_rule_is_active_through_its_review_day():
    profile = {"scope_exclusions": [_rule()]}
    assert len(sr.load_rules(profile, now="2026-07-10")) == 1
    assert sr.load_rules(profile, now=date(2026, 7, 11)) == []
    assert sr.load_rules({}, now="2026-07-10") == []


def test_mark_names_the_rule_and_every_safeguard():
    line = sr.mark(_rule())
    assert line.startswith("SCOPE no-kvm-xen: ") and "\n" not in line
    for word in ("every affected product", "critical", "high one exploited", "supply-chain", "actor"):
        assert word in line, word


def test_a_mistake_in_one_block_does_not_silence_another():
    """`deadline: "tomorrow"` once made the threat model page say that no attack surface is configured."""
    import threat_model as tm
    import vuln
    text = (Path(sr.__file__).resolve().parent / "fixtures" / "filled-profile.yaml").read_text(encoding="utf-8")
    good = cp.parse_yaml_subset(text)
    names = [c["name"] for c in sr.load_attack_surface(good)["components"]]
    rules = [r["id"] for r in sr._all_rules(good)]
    assert names and rules
    broken = {"'tomorrow'": (text.replace('  deadline: "none"', '  deadline: "tomorrow"'), 2),
              "version_as_of": (text.replace('      version_as_of: "2026-12-20"', '      version_as_of: "soon"'), 2),
              "deployment.confirm": (text.replace('  confirm: "main"', '  confirm: "never"'), 0)}
    parse = cp._parse_config
    try:
        for needle, (bad, code) in broken.items():
            assert bad != text, needle
            cp._parse_config = lambda path, bad=bad: cp.parse_yaml_subset(bad)
            assert [c["name"] for c in sr.load_attack_surface()["components"]] == names, needle
            assert [c["name"] for c in tm.attack_surface()["components"]] == names, needle
            assert [r["id"] for r in sr._all_rules()] == rules, needle
            for strict in (cp.load_profile, cp.load_warnings):  # what `compose_prompts.py --check` calls
                try:
                    strict()
                except cp.ProfileError as exc:
                    assert needle in str(exc), (needle, exc)
                else:
                    raise AssertionError(f"{needle} passed")
            out = io.StringIO()
            with contextlib.redirect_stderr(out), contextlib.redirect_stdout(out):
                got = vuln.main(["check"])
            assert (got == 2 and needle in out.getvalue()) if code else got != 2, (needle, got, out.getvalue())
    finally:
        cp._parse_config = parse


def test_a_mistake_elsewhere_keeps_the_deployment_values():
    """With the defaults instead, an instance would publish to another branch than its own."""
    text = (Path(sr.__file__).resolve().parent / "fixtures" / "filled-profile.yaml").read_text(encoding="utf-8")
    text = text.replace('  confirm: "main"', '  confirm: "none"')
    parse = cp._parse_config
    try:
        for old, new, branch in (("", "", "trunk"), ('  deadline: "none"', '  deadline: "tomorrow"', "trunk"),
                                 ('  confirm: "none"', '  confirm: "never"', "main")):
            bad = text.replace(old, new) if old else text
            assert (bad != text) == bool(old), old
            cp._parse_config = lambda path, bad=bad: cp.parse_yaml_subset(bad)
            got = cp.deployment()
            assert (got["main_branch"], got["confirm"]) == (branch, "none" if branch == "trunk" else "main"), (new, got)
    finally:
        cp._parse_config = parse


def test_a_rule_that_excludes_what_runs_here_never_loads():
    parse = cp._parse_config
    raw = {"scope_exclusions": [_rule(terms=("Example Gateway",))], "attack_surface": {"reviewed": "2026-01-05", "components": [
        {"class": "network-edge", "name": "Example Gateway", "vendor": "Example", "exposure": "internal", "criticality": "high"}]}}
    try:
        cp._parse_config = lambda path: raw
        sr._all_rules()
    except cp.ProfileError as exc:
        assert "as in use" in str(exc), exc
    else:
        raise AssertionError("the rule loaded")
    finally:
        cp._parse_config = parse


def test_attack_surface_reads_an_old_watchlist_and_ignores_a_legacy_publish_key():
    assert sr.load_attack_surface({}) == {"reviewed": "", "components": [],
                                          "suppliers": [], "services": []}
    old = sr.load_attack_surface({"watchlist": {"products": [
        {"name": "Example Server", "vendor": "Example", "exposure": "internal", "criticality": "high"}]}})
    assert old["components"][0]["name"] == "Example Server" and old["components"][0]["class"] == "" and not old["reviewed"]
    new = sr.load_attack_surface({"attack_surface": {
        "reviewed": "2026-01-10", "publish": "false",
        "suppliers": [{"name": "Example AG", "relationship": "MSP", "criticality": "low"}]}})
    assert "publish" not in new and new["suppliers"][0]["name"] == "Example AG"


def test_shipped_profile_has_no_rule_and_no_surface():
    """The public demo profile states nothing about a real estate. A fork that
    fills the blocks skips this pin, whatever name it keeps."""
    if not suite_profile.only_upstream("test_shipped_profile_has_no_rule_and_no_surface",
                                       "an organization fills its own profile"):
        return
    profile = cp.load_profile()
    if profile["organization"]["name"] != "Swiss Government Entities":
        print("  skip test_shipped_profile_has_no_rule_and_no_surface: the profile names another organization")
        return
    assert profile["scope_exclusions"] == []
    surface = sr.load_attack_surface(profile)
    assert not any(surface[k] for k in ("components", "suppliers", "services"))


ENTRY = """---
title: "{title}"
headline: "{title}"
kind: vulnerability
priority: {priority}
discovered_at: "{day}T04:00:00Z"
run_id: {run}
affected_products: [{products}]
cves:
  - id: {cve}
    status: [{status}]
---
Body.
"""


def _fixture(root: Path) -> None:
    fire = "2026-12-02T0355Z-intel"
    work = root / "work" / fire
    work.mkdir(parents=True)
    (root / "work" / "2026-11-20T0355Z-intel").mkdir()
    rows = [("2026-12-02/dropped", "Proxmox VE flaw", "notable", fire, "Proxmox VE", "CVE-2026-10001", "poc-public"),
            ("2026-12-02/guarded", "Proxmox VE zero-day", "high", fire, "Proxmox VE", "CVE-2026-10002", "exploited"),
            ("2026-12-02/critical", "Proxmox VE pre-auth RCE", "critical", fire, "Proxmox VE", "CVE-2026-10006", "none"),
            ("2026-12-02/partial", "Hypervisor escape", "high", fire, "Proxmox VE, Debian", "CVE-2026-10003", "none"),
            ("2026-11-20/older", "Xen Orchestra flaw", "notable", "2026-11-20T0355Z-intel",
             "Xen Orchestra", "CVE-2026-10004", "none"),
            ("2026-12-02/other", "Debian flaw", "notable", fire, "Debian", "CVE-2026-10005", "none")]
    for eid, title, prio, run, products, cve, status in rows:
        path = root / "entries" / f"{eid}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(ENTRY.format(title=title, priority=prio, day=eid[:10], run=run,
                                     products=products, cve=cve, status=status), encoding="utf-8")
    items = "".join(f"- title: '{t}'\n  cves: [{c}]\n  affected_products: [{p}]\n"
                    for _i, t, _pr, _r, p, c, _s in rows)
    (work / "findings.S1.yaml").write_text("domain: S1\nitems:\n" + items, encoding="utf-8")
    # one claim in two shards of a pass counts once, in two passes twice
    for name, ids in (("scope.iter1.s1.yaml", "ab"), ("scope.iter1.s2.yaml", "a"), ("scope.iter2.yaml", "a")):
        (work / name).write_text("claims:\n" + "".join(
            f"  - {{claim_id: {c}, entry: 2026-12-02/dropped}}\n" for c in ids)
            + "  - {claim_id: z, entry: 2026-11-20/older}\n", encoding="utf-8")


def test_replay_counts_what_a_rule_set_would_have_removed():
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        _fixture(root)
        before = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
        res = sr.replay([_rule()], "2026-12-01", root=root)
        assert {p: p.read_bytes() for p in root.rglob("*") if p.is_file()} == before, "read-only"
    assert res["fires"] == 1 and res["items"] == 6 and res["new_entries"] == 5, res
    assert [r[1] for r in res["items_matched"]] == ["S1#1", "S1#2", "S1#3", "S1#5"], res["items_matched"]
    assert [r[1] for r in res["items_guarded"]] == ["S1#2", "S1#3"], res["items_guarded"]
    assert [(r[0], r[3]) for r in res["dropped"]] == [("2026-12-02/dropped", 3)], res["dropped"]
    assert [r[0] for r in res["guarded"]] == ["2026-12-02/critical", "2026-12-02/guarded"]
    assert [r[0] for r in res["partial"]] == ["2026-12-02/partial"]
    assert [r[0] for r in res["existing"]] == ["2026-11-20/older"]
    assert res["claims"] == 5
    text = sr.render_replay(res)
    assert "findings items matched: 4 of 6 (66.7%)" in text and "1 of 5 (20.0%)" in text, text


def _run(argv: list[str]) -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        rc = sr.main(argv)
    return rc, buf.getvalue()


def test_commands_say_why_no_rule_applies_and_reject_a_bad_rules_file():
    saved = sr.load_rules
    sr.load_rules = lambda profile=None, now=None: RULES
    try:
        assert "SCOPE no-kvm-xen" in _run(["match", "Proxmox VE"])[1]
        assert "not excluded: Debian" in _run(["match", "Proxmox VE", "Debian"])[1]
        assert "critical, or high and exploited" in _run(["match", "Proxmox VE", "--exploited"])[1]
    finally:
        sr.load_rules = saved
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / "r.yaml"
        f.write_text("scope_exclusions: []\n", encoding="utf-8")
        rc, out = _run(["replay", "--since", "2026-12-01", "--rules-file", str(f)])
        assert rc == 2 and "INVALID" in out, out


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"  ok   {t.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL {t.__name__}: {exc!r}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

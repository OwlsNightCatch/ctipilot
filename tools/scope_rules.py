#!/usr/bin/env python3
"""The organization's scope exclusions and attack surface, as lookups.

    python3 tools/scope_rules.py check
    python3 tools/scope_rules.py match "<product>" ["<product>" ...] [--exploited] [--severity high]
    python3 tools/scope_rules.py replay --since YYYY-MM-DD [--until YYYY-MM-DD] [--rules-file F]

`scope_exclusions` in config/org-profile.yaml says "we do not run this",
`attack_surface` says "we run this". Both ship empty, and only the
organization fills them. Nothing here scans or probes anybody. A product in
neither block is unknown, never excluded.

The tool marks, the agent decides. A rule matches a finding only when every
affected product is excluded, never a critical one, and never a high one whose
exploitation is confirmed or suspected. The other safeguards need judgment,
so every mark names them.

  check   validates the profile, lists active and expired rules, conflicts and
          warnings. Exit 2 when the profile is invalid.
  match   the products of ONE finding. Prints the rule, or why none applies.
  replay  reads past fires' findings, entries and verifier claims and shows
          what a rule set would have removed. Writes nothing. Run it before a
          rule goes into the profile. `--rules-file` takes a file with a
          top-level `scope_exclusions:` list. Needs PyYAML, like every tool
          that reads findings files.

For other tools: `load_rules(profile=None)` (active rules only),
`match(rules, products, exploited=False, severity=None)`, `mark(rule)`,
`load_attack_surface(profile=None)`.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_prompts as cp  # noqa: E402


def guarded(exploited, severity: str | None) -> bool:
    """The first safeguard: `critical` always, `high` once exploitation is
    confirmed or suspected. An exploited finding of unknown severity counts."""
    severity = str(severity or "").lower()
    return severity == "critical" or bool(exploited) and severity in ("", "high")


def _day(now) -> date:
    if now is None:
        return datetime.now(timezone.utc).date()
    return now if type(now) is date else date.fromisoformat(str(now)[:10])


def _all_rules(profile: dict | None = None) -> list[dict]:
    profile = cp.load_profile() if profile is None else profile
    return cp.validate_scope_exclusions(profile.get("scope_exclusions"))


def load_rules(profile: dict | None = None, now=None) -> list[dict]:
    """The rules that are active today (or on `now`). A rule is active through
    its `review_by` day. Raises ProfileError when the profile is invalid."""
    today = _day(now)
    return [r for r in _all_rules(profile) if date.fromisoformat(r["review_by"]) >= today]


def load_attack_surface(profile: dict | None = None) -> dict:
    """`{reviewed, publish, components, suppliers, services}`. A profile that
    still fills watchlist.products or watchlist.suppliers yields those rows, a
    component then without a class. Obey `publish`: while it is false, no value
    of this block may reach the site."""
    profile = cp.load_profile() if profile is None else profile
    surface = cp.validate_attack_surface(profile.get("attack_surface"), cp.load_product_classes())
    if not any(surface[k] for k in ("components", "suppliers", "services")):
        wl = profile.get("watchlist") or {}
        surface["components"] = [{"class": "", **p} for p in wl.get("products") or []]
        surface["suppliers"] = [dict(s) for s in wl.get("suppliers") or []]
    return surface


def rule_for(rules: list[dict], product: str) -> dict | None:
    return next((r for r in rules if any(cp.term_hit(t, product) for t in r["match"])), None)


def match(rules: list[dict], products, exploited=False, severity: str | None = None) -> dict | None:
    """The rule that covers a finding, or None. None whenever one product is not
    excluded, and whenever the finding is `guarded` (critical, or high and
    exploited or suspected exploited). With several rules over one
    finding, a `brief` rule goes before a `drop` rule."""
    if guarded(exploited, severity):
        return None
    products = [products] if isinstance(products, str) else list(products or [])
    hits = [rule_for(rules, str(p)) for p in products if str(p).strip()]
    if not hits or None in hits:
        return None
    return next((r for r in hits if r["effect"] == "brief"), hits[0])


def mark(rule: dict) -> str:
    """The one line a lookup prints for a candidate that a rule matches."""
    return (f"SCOPE {rule['id']}: {rule['name']} (not in use here, effect {rule['effect']}). A hint: "
            "it applies only when every affected product is excluded, and never to a critical "
            "finding, a high one exploited or suspected exploited, a supply-chain compromise that "
            "reaches the estate, or an actor that also targets the constituency.")


# --- replay ------------------------------------------------------------------

_SUSPECTED_RE = re.compile(r"suspect\w*[^.\n]{0,60}exploit|exploit\w*[^.\n]{0,60}suspect", re.I)


def _entry_state(e: dict) -> tuple[bool, str]:
    """(exploited or suspected, priority) of an entry as it stands today."""
    status = {s for c in e.get("cves") or [] if isinstance(c, dict) for s in c.get("status") or []}
    text = " ".join(str(e.get(k) or "") for k in ("title", "headline", "summary", "body"))
    return (bool(status & {"exploited", "cisa-kev"}) or "actively-exploited" in (e.get("tags") or [])
            or e.get("kind") in ("threat", "incident") or _SUSPECTED_RE.search(text) is not None,
            str(e.get("priority") or ""))


def replay(rules: list[dict], since: str, until: str = "9999", root: Path | None = None) -> dict:
    """What `rules` would have done to the intel fires of [since, until].
    Read-only. Safeguards 2 and 3 need judgment and are not simulated."""
    import yaml
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    root = root or ROOT
    sys.path.insert(0, str(ROOT / "site"))
    import content_model as cm

    def load(path: Path) -> dict:
        try:
            doc = yaml.load(path.read_text(encoding="utf-8"), Loader=loader)
        except (OSError, yaml.YAMLError):
            return {}
        return doc if isinstance(doc, dict) else {}

    fires = [p for p in sorted((root / "work").glob("*-intel")) if since <= p.name[:10] <= until]
    names = {p.name for p in fires}
    entries = {e["id"]: e for e in cm.collect_entries(root / "entries", root)}
    by_cve: dict[str, list[str]] = defaultdict(list)
    for eid, e in entries.items():
        for c in e.get("cves") or []:
            by_cve[str(c.get("id") if isinstance(c, dict) else c)].append(eid)

    out: dict = {"fires": len(fires), "items": 0, "items_matched": [], "items_guarded": [],
                 "claims": 0, "dropped": [], "guarded": [], "partial": [], "existing": []}
    checks: Counter = Counter()
    for fire in fires:
        for path in sorted(fire.glob("findings.S*.yaml")):
            for n, it in enumerate(load(path).get("items") or [], 1):
                out["items"] += 1
                rule = match(rules, it.get("affected_products") or [])
                if rule is None:
                    continue
                row = (fire.name, f"{path.name.split('.')[1]}#{n}", rule["id"], str(it.get("title") or ""))
                out["items_matched"].append(row)
                known = [_entry_state(entries[i]) for c in it.get("cves") or []
                         for i in by_cve.get(str(c.get("id") if isinstance(c, dict) else c), [])]
                if any(guarded(expl, prio) for expl, prio in known):
                    out["items_guarded"].append(row)
        seen = set()
        for path in sorted(fire.glob("scope.iter*.yaml")):
            pass_no = path.name.split(".")[1]
            for c in load(path).get("claims") or []:
                if (pass_no, c.get("claim_id")) not in seen:
                    seen.add((pass_no, c.get("claim_id")))
                    checks[str(c.get("entry") or "-")] += 1
    out["claims"] = sum(checks.values())
    out["new_entries"] = sum(str(e.get("run_id")) in names for e in entries.values())
    for eid in sorted(set(checks) | {i for i, e in entries.items() if str(e.get("run_id")) in names}):
        e = entries.get(eid)
        if e is None:
            continue
        products = [str(p) for p in e.get("affected_products") or []]
        exploited, prio = _entry_state(e)
        rule = match(rules, products)
        row = (eid, prio, "exploited" if exploited else "not exploited", checks[eid])
        if rule is None:
            hit = next((r for r in (rule_for(rules, p) for p in products) if r), None)
            if hit:
                out["partial"].append((*row, hit["id"]))
        elif match(rules, products, exploited, prio) is None:
            out["guarded"].append((*row, rule["id"]))
        elif str(e.get("run_id")) not in names:
            out["existing"].append((*row, rule["id"]))
        else:
            out["dropped"].append((*row, f"{rule['id']}, {rule['effect']}"))
    return out


def _pct(n: int, total: int) -> str:
    return f"{n} of {total}" + (f" ({100 * n / total:.1f}%)" if total else "")


def render_replay(res: dict) -> str:
    lost = sum(r[3] for r in res["dropped"])
    out = [f"replay over {res['fires']} intel fires, read-only. Entry facts as they stand today.",
           f"findings items matched: {_pct(len(res['items_matched']), res['items'])}",
           f"new entries removed or shortened: {_pct(len(res['dropped']), res['new_entries'])}",
           f"verifier claim checks on them: {_pct(lost, res['claims'])}"]
    for key, label in (("dropped", "Removed or shortened"),
                       ("guarded", "Kept, critical, or high and exploited"),
                       ("partial", "Kept, another affected product is not excluded"),
                       ("existing", "Kept, an update to an entry published before the window")):
        rows = res[key]
        out.append(f"\n{label}: {len(rows)} ({sum(r[3] for r in rows)} checks)")
        out += [f"  {eid} · {prio}, {expl} · {n} checks · {rule}" for eid, prio, expl, n, rule in rows]
    out.append(f"\nMatched items that belong to an entry that is critical, or high and exploited, so no "
               f"rule applies: {len(res['items_guarded'])}")
    out += [f"  {fire} {ref} · {rule} · {title[:110]}" for fire, ref, rule, title in res["items_guarded"]]
    out.append("\nThe supply-chain and actor safeguards need judgment and are not simulated. Read the "
               "removed entries for them.")
    return "\n".join(out)


# --- commands ----------------------------------------------------------------

def cmd_check(args) -> int:
    warnings = cp.load_warnings()
    profile = cp.load_profile()
    rules, active = _all_rules(profile), {r["id"] for r in load_rules(profile)}
    surface = load_attack_surface(profile)
    print(f"scope rules: {len(active)} active, {len(rules) - len(active)} expired, 0 conflicts")
    for r in rules:
        print(f"  {'ACTIVE ' if r['id'] in active else 'EXPIRED'} {r['id']}: {r['name']} · "
              f"{', '.join(r['match'])} · {r['effect']} · review by {r['review_by']}")
    print("attack surface: " + ", ".join(f"{len(surface[k])} {k}" for k in
                                         ("components", "suppliers", "services"))
          + f" · reviewed {surface['reviewed'] or 'never'} · publish {str(surface['publish']).lower()}")
    for w in warnings:
        print(f"WARNING: {w}")
    return 0


def cmd_match(args) -> int:
    rules = load_rules()
    rule = match(rules, args.products, args.exploited, args.severity)
    if rule:
        print(mark(rule))
        return 0
    free = [p for p in args.products if rule_for(rules, p) is None]
    if not rules:
        why = "no active scope rule"
    elif free:
        why = "not excluded: " + ", ".join(free)
    else:
        why = "excluded, but critical, or high and exploited: the normal gate decides"
    print(f"NO RULE ({why})")
    return 0


def cmd_replay(args) -> int:
    if args.rules_file:
        path = Path(args.rules_file)
        doc = cp.parse_yaml_subset(path.read_text(encoding="utf-8"), source=str(path))
        if not doc.get("scope_exclusions"):
            raise cp.ProfileError(f"{path}: no `scope_exclusions` rules")
        rules = load_rules(doc)
    else:
        rules = load_rules()
    if not rules:
        print("no active scope rule: nothing to replay (try --rules-file)")
        return 0
    print(render_replay(replay(rules, args.since, args.until or "9999")))
    return 0


def _date_arg(text: str) -> str:
    try:
        return datetime.strptime(text, "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a date (YYYY-MM-DD)") from None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="validate the profile's rules and list them")
    m = sub.add_parser("match", help="does a rule cover a finding with these affected products")
    m.add_argument("products", nargs="+")
    m.add_argument("--exploited", action="store_true", help="exploitation confirmed or suspected")
    m.add_argument("--severity", choices=("critical", "high", "notable", "routine"))
    r = sub.add_parser("replay", help="what a rule set would have removed from past fires")
    r.add_argument("--since", required=True, type=_date_arg)
    r.add_argument("--until", type=_date_arg)
    r.add_argument("--rules-file")
    args = ap.parse_args(argv)
    try:
        return {"check": cmd_check, "match": cmd_match, "replay": cmd_replay}[args.cmd](args)
    except (cp.ProfileError, OSError) as exc:
        print(f"scope_rules: INVALID: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

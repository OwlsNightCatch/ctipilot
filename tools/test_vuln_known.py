#!/usr/bin/env python3
"""Offline self-test of the vulnerability rules and of the list of well-known products: the words and actions of
`vuln_rules.py`, the file `config/vulnerability-rules.yaml`, `vuln_known.py` with `config/well-known-products.yaml`, and the
order of the profile's advisories.

    python3 tools/test_vuln_known.py
"""
from __future__ import annotations

import re
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import compose_prompts as cp  # noqa: E402
import vuln  # noqa: E402
import vuln_known as vk  # noqa: E402
import vuln_names as vn  # noqa: E402
import vuln_rules as vr  # noqa: E402
import vuln_stream as vt  # noqa: E402
import suite_profile  # noqa: E402

LIST, OWN = vk.load_list(vk.LIST), vr.RULES  # the file of this repository. An organization changes it, so one test reads it and the others read the copy
suite_profile.fixed_rules()
SHIPPED, TODAY = vr.load_rules(groups=LIST.keys), "2026-12-27"
NAMES = vuln.load_names(vuln.load_table())
# A vendor of the list that config/product-names.yaml does not know, with a CVE whose record writes it like this.
SEEN = {
    "Alinto": "CVE-2026-160954", "AnyDesk": "CVE-2026-109390", "Argoproj": "CVE-2026-113672", "Arista Networks": "CVE-2026-136811", "BeyondTrust": "CVE-2026-102764",
    "Canonical": "CVE-2026-102371", "Cohesity": "CVE-2026-108925", "Commvault": "CVE-2026-136543", "CyberArk": "CVE-2025-49827",
    "CyberArk Software, a Palo Alto Networks Company": "CVE-2026-45178", "Debian": "CVE-2026-132147", "Delinea": "CVE-2026-115828",
    "EasyVista-OTRS GmbH (former OTRS AG)": "CVE-2026-93584", "Evidian": "CVE-2026-146670", "Exim": "CVE-2026-137702", "GitHub": "CVE-2026-0573",
    "goauthentik": "CVE-2026-160086", "HAProxy": "CVE-2026-159626", "HashiCorp": "CVE-2026-105816", "JFrog": "CVE-2026-42016",
    "Keycloak": "CVE-2026-147155", "Kubernetes": "CVE-2026-153332", "MariaDB": "CVE-2026-144662", "Mattermost": "CVE-2026-2299",
    "MikroTik": "CVE-2026-103903", "N-able": "CVE-2026-129271", "NetApp": "CVE-2026-22063", "Netgate": "CVE-2026-111214",
    "Nextcloud": "CVE-2026-155682", "Nutanix": "CVE-2026-84731", "Okta": "CVE-2026-141559", "One Identity": "CVE-2025-52924",
    "OneIdentity": "CVE-2024-56404", "Open-Xchange": "CVE-2026-27852", "OpenBSD": "CVE-2026-106552", "OpenVPN": "CVE-2026-115342",
    "OPNsense": "CVE-2026-119409", "OTRS AG": "CVE-2024-43444", "Pexip": "CVE-2026-138599", "Postfix": "CVE-2026-43964", "PostgreSQL": "CVE-2026-109448", "Proofpoint": "CVE-2025-8558",
    "Proxmox": "CVE-2026-94588", "Redis": "CVE-2026-156562", "Roundcube": "CVE-2026-137942", "RSA": "CVE-2026-103052", "Samba": "CVE-2026-109411",
    "Shibboleth": "CVE-2026-145755", "SimpleHelp": "CVE-2026-48558", "SUSE": "CVE-2026-116472", "The Document Foundation": "CVE-2026-100101",
    "Veritas": "CVE-2025-43704", "WordPress": "CVE-2026-60137", "WordPress Foundation": "CVE-2026-114570", "WordPress.org": "CVE-2023-38000",
    "Zabbix": "CVE-2026-1199",
}
UNSEEN = {"Kaseya", "Rubrik"}  # no record since 2022 names them as the vendor. The lines stay, because the first list has them


def days_ago(n: int) -> str:
    return (date.fromisoformat(TODAY) - timedelta(days=n)).isoformat()


def row(vendor="Fortinet", product="FortiOS", hot=False, score=None, way=None, old=10, **k) -> dict:
    """A row as vuln_rows.build writes it: a key without a value is left out."""
    out = {"id": "CVE-2099-10001", "pub": days_ago(old), "vendor": vendor, "product": product, **k}
    if hot:
        out["exploited"] = {"by": ["kev"], "since": TODAY}
    if score is not None:
        out["score"] = [score, "3.1", "cna"]
    return {**out, **({"way": way} if way else {})}


def write(text: str, name: str = "list.yaml") -> Path:
    path = Path(tempfile.mkdtemp()) / name
    path.write_text(text, encoding="utf-8")
    return path


def rules_of(*rules, limits="  due_per_fire: 8\n  leads_per_fire: 30\n") -> str:
    return "schema: 1\nlimits:\n" + limits + "rules:\n" + "".join(f'  - name: "{n}"\n    when: "{w}"\n    then: "{t}"\n' for n, w, t in rules)


def judge(rules=SHIPPED, products=LIST, epss=None) -> vr.Judge:
    if isinstance(rules, str):
        rules = vr.load_rules(write(rules, "rules.yaml"), products.keys)
    return vr.Judge(rules, products, TODAY, epss, NAMES)


def verdict(r: dict, j: vr.Judge | None = None, **k) -> tuple:
    won = (j or judge()).won(r, **k)
    return (won["then"], won["name"]) if won else (None, None)


def group(key="edge", *products) -> str:
    return "\n".join([f'  - key: "{key}"', f'    name: "{key}"', "    products:", *(f'      - "{p}"' for p in products or ("Fortinet | fortios",))]) + "\n"


# --- the words -----------------------------------------------------------------

ROWS = {  # a word: a row for which it is true, one for which it is false, one for which nobody knows (None: always known)
    "cvss >= 9.0": (row(score=9.0), row(score=8.9), row()), "cvss > 9.0": (row(score=9.1), row(score=9.0), row()), "cvss <= 9.0": (row(score=9.0), row(score=9.1), row()), "cvss < 9.0": (row(score=8.9), row(score=9.0), row()),
    "cvss none": (row(), row(score=1.0), None),
    "epss >= 0.5": (row(id="CVE-2099-10002"), row(id="CVE-2099-10003"), row()),
    "age <= 90": (row(old=90), row(old=91), {k: v for k, v in row().items() if k != "pub"}),
    "exploited-age <= 30": (row(exploited={"by": ["cisa"], "since": days_ago(30)}), row(exploited={"by": ["cisa"], "since": days_ago(31)}), row()),
    "exploited": (row(exploited={"by": ["msrc"], "since": TODAY}), row(), None),
    "kev": (row(hot=True), row(exploited={"by": ["euvd"], "since": TODAY}), None),
    "poc": (row(poc=["ref"]), row(), None),
    "network": (row(way="NLR"), row(way="LNN"), row(way="-NN")), "no-privileges": (row(way="LNR"), row(way="NLN"), row()), "no-user": (row(way="LLN"), row(way="NNR"), row(way="NN-")),
    "automatable": (row(auto="yes"), row(auto="no"), row()), "total": (row(impact="total"), row(impact="partial"), row()),
    "vendor = fortinet": (row(vendor="Fortinet, Inc."), row(vendor="Cisco"), row("", "Thing")), "product = fortinet-fortios": (row(), row("Cisco", "A product without an id"), row("", "")),
    "known-product": (row(), row("Microsoft", "Microsoft SharePoint Online"), row("", "")), "group = network-edge": (row(), row("Google", "Chrome"), row("", "")),
    "no-action": (row(no_action=True), row(), None),
}


def test_each_word_is_true_false_or_unknown_on_a_row():
    for word, (yes, no, dark) in ROWS.items():
        plain, turned = (judge(rules_of(("one", w, "lead")), epss={"CVE-2099-10002": 0.5, "CVE-2099-10003": 0.49}) for w in (word, f"not {word}"))
        assert plain.won(yes) and not plain.won(no), word
        assert turned.won(no) and not turned.won(yes), f"not {word}"
        if dark:
            assert not plain.won(dark) and not turned.won(dark), f"nobody knows {word}: neither it nor `not` of it holds"
    back = judge(rules_of(("one", "returned", "lead")))
    assert back.won(row(), returned=True) and not back.won(row()) and judge(rules_of(("one", "not returned", "lead"))).won(row())
    asked = {re.split(r" [<>=]| none", w)[0] for w in ROWS} | {"returned"}
    assert asked == {w for w, x in vr.WORDS.items() if x.asked != "surface"}, "a word without a test"


def test_the_spelling_and_the_meaning_of_the_words_do_not_drift(extra=""):
    assert {*cp.RULE_WORDS, *cp.RULE_NUMBERS, "group", "vendor", "product"} == set(vr.WORDS) and set(cp.LAYER_ANSWERS) == set(vr.ANSWERS)
    assert {w for w, x in vr.WORDS.items() if x.asked == "surface"} == cp.RULE_SURFACE_WORDS and {w for w, x in vr.WORDS.items() if x.asked == "cve"} == cp.RULE_CVE_WORDS | {"group"}
    assert [a.surface for a in vr.ACTIONS.values() if a.surface] == list(cp.LAYER_OUTCOMES) and all((x.row is None) == (x.asked == "surface") for x in vr.WORDS.values())
    assert [vr.plain(cp.rule_terms(w)["terms"][0]) for w in ("cvss >= 9.0", "not cvss >= 9", "age <= 90", "not age <= 90", "cvss none", "not exploited", "group = mail", "vendor = fortinet")] == [
        "its CVSS score is 9.0 or higher", "its CVSS score is below 9.0", "it was published at most 90 days ago", "it was published more than 90 days ago", "it has no CVSS score", "nobody reports exploitation",
        "the product is in the group mail", "the vendor is fortinet"]
    text = vuln.rules_text(SHIPPED)
    assert all(f"    {vr.spelled(w)} " in text for w in vr.WORDS) and all(f"    {w} " in text for w in vr.ANSWERS) and all(x.does in text for x in vr.ACTIONS.values()) and all(r["when"] in text for r in SHIPPED.all)
    comments = "\n".join(x for x in vr.RULES.read_text(encoding="utf-8").splitlines() if x.startswith("#"))
    assert not (missing := [w for w in (*vr.WORDS, *vr.ANSWERS, *vr.ACTIONS) if not re.search(rf"(?<![\w-]){w}(?![\w-])", comments) and w not in ("fixed-installed", "not-affected", extra)]), f"the head of the file does not explain {missing}"


def test_an_action_without_a_layer_word_is_refused_for_an_own_product():
    before = dict(vr.ACTIONS)
    try:
        vr.ACTIONS["tell"] = vr.Action("Somebody is told", "raise_lead", None)
        got = vr.load_rules(write(rules_of(("one", "exploited", "tell"), ("two", "kev", "lead")), "rules.yaml"), LIST.keys)
        assert verdict(row(hot=True), vr.Judge(got, LIST, TODAY, None, NAMES)) == ("lead", "two") and verdict(row(exploited={"by": ["cisa"], "since": TODAY}), vr.Judge(got, LIST, TODAY, None, NAMES)) == ("tell", "one")
        test_the_spelling_and_the_meaning_of_the_words_do_not_drift(extra="tell")
        try:
            vr.load_rules(write(rules_of(("one", "affected + exploited", "tell")), "rules.yaml"), LIST.keys)
        except ValueError as exc:
            assert "line 8: rule 'one': `tell` cannot be carried out for a product of attack_surface" in str(exc), exc
        else:
            raise AssertionError("accepted")
    finally:
        vr.ACTIONS.clear()
        vr.ACTIONS.update(before)


def test_every_action_has_the_function_that_carries_it_out():
    assert {k: f.__name__ for k, f in vt.RAISES.items()} == {k: a.cve for k, a in vr.ACTIONS.items() if a.cve}


# --- the shipped file ------------------------------------------------------------

def test_the_file_of_this_repository_loads_and_upstream_it_is_the_copy_the_tests_read():
    """What every deployment's file has to hold: it loads, its groups, vendors and products exist, and its sentences suit the page. The
    values are the organization's. Upstream they are those of the copy: one rule makes an entry about any CVE, a flaw in a well-known product
    that is exploited and at most 90 days old, a score of 9.0 in such a product is a lead, and a fire gets 8 findings and 30 leads."""
    own = vr.load_rules(OWN, LIST.keys)
    assert own.due_cap and own.lead_cap and not vuln.unknown_ids(own.all, NAMES, vuln.load_table())
    for text in (*(vr.text_of(own, then) for then in vr.ACTIONS), *(x["words"] for x in vr.described(own))):
        assert not set(text) & set(";\u2014\u2013"), text
    if suite_profile.only_upstream("the shipped rules", "its rules are its own"):
        assert OWN.read_bytes() == vr.RULES.read_bytes(), "config/vulnerability-rules.yaml changed: copy it to tools/fixtures/ and bring the tests in line"
        assert [r["name"] for r in own.cve if r["then"] == "entry"] == [EXPLOITED] and "age <= 90" in own.get(EXPLOITED)["when"] and own.get(SEVERE)["then"] == "lead" and (own.due_cap, own.lead_cap, own.drop_cvss) == (8, 30, 9.0)


EXPLOITED, SEVERE = "exploited-in-a-well-known-product", "severe-in-a-well-known-product"
HIGH, LIKELY = "high-over-the-network-in-a-well-known-product", "most-severe-and-likely-exploited"


def test_an_exploited_flaw_in_a_well_known_product_gets_an_entry_for_ninety_days():
    for old, want in ((30, ("entry", EXPLOITED)), (90, ("entry", EXPLOITED)), (91, ("lead", "exploited-anywhere")), (120, ("lead", "exploited-anywhere"))):
        assert verdict(row(hot=True, old=old)) == want, old
    assert verdict(row("Nobody", "Thing", hot=True)) == ("lead", "exploited-anywhere")


def test_a_score_alone_is_a_lead_in_a_listed_product_and_in_no_other():
    """Decisions D22 and D23: no product of the list has a treatment of its own. Record 0089: the list is what a score needs. A listed
    product gets a lead from 9.0 on however the attack comes in, and from 7.0 on over the network. Any other product gets none by its score."""
    for vendor, product in (("Fortinet", "FortiOS"), ("Microsoft", "Microsoft SharePoint Server 2019"), ("Microsoft", "Microsoft SharePoint Server Subscription Edition"), ("Microsoft", "Microsoft Exchange Server 2019"), ("Google", "Chrome"),
                            ("Apple", "iOS and iPadOS"), ("Microsoft", "Microsoft 365 Apps for Enterprise"), ("Atlassian", "Confluence Data Center")):
        assert verdict(row(vendor, product, score=9.8, way="LNN")) == verdict(row(vendor, product, score=9.0)) == ("lead", SEVERE), product
        assert verdict(row(vendor, product, score=8.9, way="NNN")) == verdict(row(vendor, product, score=7.0, way="NLR")) == ("lead", HIGH), (product, "over the network, also with a login and a click")
        for score, way in ((6.9, "NNN"), (8.9, "LNN"), (8.9, "ANN"), (8.9, None)):  # below the bar, on the machine, from the next network, no vector
            assert verdict(row(vendor, product, score=score, **({"way": way} if way else {}))) == (None, None), (product, score, way)
        assert verdict(row(vendor, product, hot=True)) == ("entry", EXPLOITED), product
    for score, way in ((10.0, "NNN"), (9.8, "NNN"), (9.8, "LNN"), (8.9, "NNN"), (7.0, "NLR")):
        for epss in (None, {"CVE-2099-10001": 0.049}):  # nobody knows the value, or it is below the bar
            assert verdict(row("Nobody", "Thing", score=score, way=way), judge(epss=epss)) == (None, None), (score, way, epss, "a score alone is no lead in a product that is not on the list")
    for r in SHIPPED.cve:  # and no rule of the copy asks for a score without the list, exploitation or the EPSS value
        words = {t[0] for t in r["terms"] if not t[3]}
        assert "cvss" not in words or words & {"known-product", "exploited", "epss"}, r["name"]


def test_the_other_leads():
    other = {"vendor": "Nobody", "product": "Thing"}
    assert verdict(row(poc=["ref"])) == ("lead", "public-exploit-for-a-well-known-product") and verdict(row(poc=["ref"], **other)) == (None, None)
    likely = judge(epss={"CVE-2099-10001": 0.05})  # the flaw is likely to be exploited: the one way to a lead for a product that is not on the list and that nobody exploits
    for score in (9.3, 9.8, 10.0):  # 9.3 in CVSS 4.0 is the case that is 9.8 in 3.1
        assert verdict(row(score=score, way="NNN", **other), likely) == ("lead", LIKELY)
        assert verdict(row(score=score, way="NNN", **other)) == verdict(row(score=score, way="NNN", **other), judge(epss={"CVE-2099-10001": 0.049})) == (None, None), "without the value, or below the bar, the score makes no lead"
    for score, way in ((9.2, "NNN"), (9.8, "NNR"), (9.8, "NLN"), (9.8, None)):  # below the bar, a click, a login, no vector
        assert verdict(row(score=score, **({"way": way} if way else {}), **other), likely) == (None, None), (score, way)
    assert verdict(row(score=9.0, way="NNR")) == ("lead", SEVERE), "a listed product keeps the lower bar"
    assert verdict(row(score=9.8, way="NNN"), likely) == ("lead", SEVERE) and verdict(row(score=8.0, way="NNN"), likely) == ("lead", HIGH), "the rule about the list stands first and names the reason"
    assert verdict(row(), returned=True) == ("lead", "came-back") and verdict(row(hot=True, **other), returned=True) == ("lead", "exploited-anywhere"), "the fact of the row names the reason first"


def test_what_nobody_can_patch_never_gets_an_entry():
    for hot in (False, True):
        for r in (row("Microsoft", "Microsoft SharePoint Online", hot=hot, score=9.8, way="LNN"), row("Cisco", "Cisco Webex App", hot=hot, score=9.8, way="LNN"), row(hot=hot, score=9.8, way="LNN", no_action=True),
                  row("Microsoft", "Microsoft SharePoint Online", hot=hot, score=8.0, way="NNN"), row("Cisco", "Cisco Webex App", hot=hot, score=8.0, way="NNN"), row(hot=hot, score=8.0, way="NNN", no_action=True)):
            assert verdict(r) == (("lead", "exploited-anywhere") if hot else (None, None)), r


def test_a_withdrawn_record_and_empty_facts_meet_no_rule():
    assert verdict(row(hot=True, score=9.8, way="NNN", gone=TODAY), returned=True) == (None, None) and judge().won(None) is None
    for r in (row(way="NNN") | {"exploited": {"by": []}, "poc": [], "score": None}, {"id": "CVE-2099-1", "known": None, "exploited": None}):
        assert verdict(r) == (None, None)


def test_the_shipped_rules_about_the_attack_surface_hold_nothing_for_a_plain_row():
    assert {r["asked"] for r in SHIPPED.surface} == {"surface"} and len(SHIPPED.surface) == 8 and judge().won(row(hot=True))["asked"] == "cve"
    assert vk.shipped_rules().all == SHIPPED.all and (SHIPPED.due_cap, SHIPPED.lead_cap) == (8, 30)


def test_the_site_gets_its_sentences_from_the_file():
    said = {then: vr.text_of(SHIPPED, then) for then in ("entry", "lead")}
    for rule in SHIPPED.cve:
        assert f"{rule['name']}: {vr.in_words(rule)}." in said[rule["then"]]
    for text in (*said.values(), *(x["words"] for x in vr.described(SHIPPED)), *(a.does for a in vr.ACTIONS.values())):
        assert not set(text) & set(";\u2014\u2013"), text
    assert vr.text_of(vr.load_rules(write(rules_of(("a", "exploited", "lead")), "r.yaml")), "entry") == "No rule is set by which a flaw gets an entry without triage."


# --- another file ------------------------------------------------------------------

def test_a_changed_file_changes_the_outcome_without_a_change_of_code():
    text = vr.RULES.read_text(encoding="utf-8")
    month = judge(text.replace("age <= 90", "age <= 30"))
    assert verdict(row(hot=True, old=31), month) == ("lead", "exploited-anywhere") and verdict(row(hot=True, old=30), month) == ("entry", EXPLOITED)
    at = text.index(f'name: "{SEVERE}"')
    severe = judge(text[:at] + text[at:].replace('then: "lead"', 'then: "entry"', 1))
    assert verdict(row(score=9.0), severe) == ("entry", SEVERE) and verdict(row(score=9.0)) == ("lead", SEVERE)
    mine = judge(rules_of(("mail", "group = mail + cvss >= 7 + epss >= 0.1", "entry"), ("no-browsers", "exploited + not group = self-updating", "lead")), epss={"CVE-2099-10001": 0.2})
    assert verdict(row("Microsoft", "Microsoft Exchange Server 2019", score=7.0), mine) == ("entry", "mail")
    assert verdict(row("Google", "Chrome", hot=True), mine) == (None, None) and verdict(row(hot=True), mine) == ("lead", "no-browsers")


def test_the_strongest_action_wins_then_the_first_in_the_file():
    """Entry, then ignore, then lead (decision D23)."""
    four = [("lead-a", "cvss >= 1", "lead"), ("lead-b", "cvss >= 1", "lead"), ("quiet", "cvss >= 2", "ignore"), ("top", "cvss >= 3", "entry")]
    for order in (four, four[::-1]):
        j = judge(rules_of(*order))
        assert [verdict(row(score=s), j)[0] for s in (0.5, 1.0, 2.0, 3.0)] == [None, "lead", "ignore", "entry"], "ignore beats a lead and loses to an entry"
        assert verdict(row(score=1.0), j)[1] == next(n for n, *_ in order if n.startswith("lead"))
        assert j.raises(row(score=2.0)) is None and not j.by_score(row(score=2.0)) and j.by_score(row(score=1.0)) and j.by_score(row(score=3.0))
        assert j.raises(row(score=2.0, hot=True))[0] == "lead", "an ignore rule is not asked about an exploited flaw"
        assert not j.new_score(row(score=2.5), 0.5) and j.new_score(row(score=1.0), 0.5)
    assert verdict(row(score=3.0), j, then="lead")[0] == "lead"


def test_a_wrong_file_is_refused_with_the_line():
    ok = ("one", "exploited", "lead")
    for text, words in ((rules_of(ok, ("two", "explioted + kev", "lead")), "line 10: rule 'two': 'explioted' is no word"), (rules_of(ok, ("two", "group = mails", "lead")), "line 10: rule 'two': 'mails' is no group"),
                        (rules_of(ok, ("two", "kev", "publish")), "line 11: rule 'two': `then` is 'publish', not one of entry, ignore, lead"), (rules_of(ok, ("", "kev", "lead")), "line 9: rule 2: has no `name`"),
                        (rules_of(ok, ("Two Words", "kev", "lead")), "small letters"), (rules_of(ok, ok), "line 9: rule 'one' stands in line 6 already"), (rules_of(("one", "", "lead")), "line 7"), (rules_of(("one", "cvss >= 90", "lead")), "the scale is"),
                        (rules_of(("one", "exposed + known-product", "lead")), "Write two rules"), (rules_of(("one", "surface", "lead")), "at least one word besides"), (rules_of(("one", "cannot-tell + exploited", "entry")), "says that the version is affected"),
                        (rules_of(), "no rule makes an entry or a lead"), (rules_of(ok, limits="  due_per_fire: 0\n"), "`due_per_fire`"), (rules_of(ok, limits="  due_per_fire: 8\n"), "`leads_per_fire`"), (rules_of(ok).replace("schema: 1", "schema: 2"), "`schema` is not 1"),
                        (rules_of(ok) + "extra: 1\n", "unknown key 'extra'"), (rules_of(ok).replace("    then:", "    that:"), "line 8: rule 'one': unknown key 'that'"), ("schema: [1\n", "no rule makes an entry or a lead"), ("", "`rules` is empty")):
        try:
            vr.load_rules(write(text, "rules.yaml"), LIST.keys)
        except ValueError as exc:
            assert words in str(exc) and "rules.yaml" in str(exc), (words, exc)
        else:
            raise AssertionError(f"accepted: {text}")
    two = rules_of(("a", "wrong", "lead"), ("b", "kev", "wrong"))
    try:
        vr.load_rules(write(two, "rules.yaml"))
    except ValueError as exc:
        assert "line 7" in str(exc) and "line 11" in str(exc), "everything wrong is said at once"


def test_the_score_of_the_drop_question_is_a_key_that_may_be_missing():
    ok, both = ("one", "exploited", "lead"), "  due_per_fire: 8\n  leads_per_fire: 30\n"
    assert SHIPPED.drop_cvss == 9.0 and "CVSS 9.0 or higher" in vuln.rules_text(SHIPPED)
    for text, want in (("", None), ("  questioned_drop_cvss: 7.5\n", 7.5), ("  questioned_drop_cvss: 10\n", 10.0)):
        assert vr.load_rules(write(rules_of(ok, limits=both + text), "rules.yaml")).drop_cvss == want
    none = vr.load_rules(write(rules_of(ok), "rules.yaml"))
    assert "`questioned_drop_cvss` is not set" in vuln.drop_question(none) and vuln.drop_question(none) in vuln.rules_text(none)
    for wrong in ("eleven", "11", "9.05", "-1"):
        try:
            vr.load_rules(write(rules_of(ok, limits=both + f'  questioned_drop_cvss: "{wrong}"\n'), "rules.yaml"))
        except ValueError as exc:
            assert "`questioned_drop_cvss`" in str(exc)
        else:
            raise AssertionError(wrong)


def test_without_a_file_there_is_no_rule_and_check_says_so():
    before, shipped = vr.RULES, vk.shipped_rules
    try:
        vr.RULES = Path(tempfile.mkdtemp()) / "vulnerability-rules.yaml"
        vk.shipped_rules = lambda: vr.load_rules(vr.RULES, LIST.keys)
        assert any("vulnerability-rules.yaml could not be read" in x for x in vuln.stream_problems())
    finally:
        vr.RULES, vk.shipped_rules = before, shipped


def test_a_rule_can_name_only_a_vendor_or_product_that_exists():
    j = judge(rules_of(("a", "vendor = fortinet + exploited", "lead"), ("b", "product = no-such-thing + exploited", "lead")))
    assert [x for x in vuln.unknown_ids(j.rules.all, NAMES, vuln.load_table()) if "'b' names 'product:no-such-thing'" in x] and len(vuln.unknown_ids(j.rules.all, NAMES, vuln.load_table())) == 1
    assert not vuln.unknown_ids(SHIPPED.all, NAMES, vuln.load_table())


SCRIPTS = [*sorted((ROOT / "tools").glob("vuln*.py")), *(ROOT / x for x in ("tools/check_run.py", "tools/run_record.py", "tools/findings_close.py", "tools/coverage_lookup.py", "tools/scope_rules.py",
                                                                            "site/cve_stream.py", "site/cve_history.py", "site/content_model.py"))]
ABOUT_A_FLAW = {"score", "scores", "cvss", "epss", "age", "ages", "severity"}
KEPT = {("check_run.py", "_never_scoped_out"): "the bar of a scope exclusion (docs/pipeline.md), which decides no entry and no lead"}

NO_RULE = {("vuln_engine.py", "scheme == 'esx'"): "how a product counts its versions", ("vuln_feeds.py", "x.get('issuingCna') == 'Microsoft'"): "who wrote the record",
           ("cve_stream.py", "'Infinity' in text"): "a number that JSON cannot write, not the product of that name on the list",
           ("vuln_stream.py", "name != 'github'"): "a source", ("vuln_vendor.py", "kind == 'atlassian'"): "the format of a vendor's list", ("vuln_history.py", "len(text) <= 90"): "the length of a line",
           ("check_run.py", "'Defender takeaway' not in seq"): "a label of an entry"}


def rules_in(code: str, name: str = "") -> list[str]:
    """The rules that a script holds itself, each with its line: a score, an EPSS value or an age compared with a number, any number that
    is a usual bound (9 and 90), the text of a query, the name of a rule, and a vendor or product compared by its name."""
    import ast
    tree, out = ast.parse(code), []
    makers = {vn.vendor_words(vk.split(x)[0]) for f in LIST.families for x in f["products"]} | {t for f in LIST.families for x in f["products"] for t in vk.split(x)[1] if t != "*"}
    docs = {id(n.body[0].value) for n in ast.walk(tree) if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body and isinstance(n.body[0], ast.Expr)}
    kept = {id(x) for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and (name, n.name) in KEPT for x in ast.walk(n)}
    number = lambda n: isinstance(n, ast.Constant) and type(n.value) in (int, float)  # noqa: E731
    for n in ast.walk(tree):
        if id(n) in docs or id(n) in kept:
            continue
        if isinstance(n, ast.Compare) and (name, ast.unparse(n)) not in NO_RULE:
            sides, said = [n.left, *n.comparators], ast.unparse(n)
            words = {w for x in sides if not isinstance(x, ast.Constant) for w in re.findall(r"[a-z]+", ast.unparse(x).lower())}
            if any(isinstance(op, (ast.GtE, ast.LtE, ast.Gt, ast.Lt)) for op in n.ops) and any(number(x) and (x.value in (9, 90) or x.value and words & ABOUT_A_FLAW) for x in sides):
                out.append(f"line {n.lineno}: {said}")
            for x in (y for side in sides for y in (side.elts if isinstance(side, (ast.Tuple, ast.List, ast.Set)) else [side])):
                if isinstance(x, ast.Constant) and isinstance(x.value, str) and any(v == m or v.startswith(m + " ") for v in {vn.vendor_words(x.value), vk.words(x.value)} for m in makers if m):
                    out.append(f"line {n.lineno}: {said}")
        elif isinstance(n, ast.Constant) and type(n.value) is float and n.value == 9.0:
            out.append(f"line {n.lineno}: {n.value}")
        elif isinstance(n, ast.Constant) and isinstance(n.value, str):
            if re.search(r"\b(cvss|epss|age) ?(>=|<=|>|<) ?\d", n.value) or n.value in {r["name"] for r in SHIPPED.all}:
                out.append(f"line {n.lineno}: {n.value[:80]!r}")
    return out


def test_no_rule_threshold_or_product_stands_in_a_script():
    for path in SCRIPTS:
        assert not (found := rules_in(path.read_text(encoding="utf-8"), path.name)), (path.name, found)
    for path in SCRIPTS:  # and the check sees each of them in a copy of the same script
        code = path.read_text(encoding="utf-8")
        for planted in ("score >= 9", "max(9.0, score)", "row['score'][0] >= 9.0", "7.5 <= f['cvss']", "days >= 90", "'known-product + age <= 90'", "epss.get(cve, 0) > 0.5", "vendor == 'Fortinet'", "row.get('vendor') in ('Cisco', 'x')",
                        "row['product'].lower() == 'sharepoint server'", f"name == {EXPLOITED!r}"):
            assert rules_in(f"{code}\n\ndef planted(row, f, epss, score, cve, days, vendor, name):\n    return {planted}\n", path.name), (path.name, planted)


# --- the list ----------------------------------------------------------------

def test_a_vendor_counts_in_every_spelling():
    for vendor in ("Fortinet", "Fortinet, Inc.", "FORTINET", "fortinet inc"):
        for product in ("FortiOS", "Fortinet FortiOS", "fortios", "FortiOS 7.4"):
            assert LIST.match(vendor, product) == ("network-edge", "fortios"), (vendor, product)
    for vendor, product, want in (("Palo Alto Networks", "PAN-OS", ("network-edge", "pan os")), ("paloaltonetworks", "Palo Alto Networks PAN-OS", ("network-edge", "pan os")),
                                  ("NetScaler", "NetScaler ADC", ("network-edge", "netscaler adc")), ("Citrix", "Citrix NetScaler Gateway", ("network-edge", "netscaler gateway")),
                                  ("Cisco", "Cisco IOS XE Software", ("network-edge", "ios xe")), ("Cisco", "IOS", ("network-edge", "ios")),
                                  ("F5", "BIG-IP", ("network-edge", "big ip")), ("Ivanti", "Connect_Secure", ("remote-access", "connect secure")),
                                  ("Microsoft", "Windows 10 Version 1809", ("operating-systems", "windows 10")), ("Microsoft", "Microsoft Exchange Server 2019 Cumulative Update 14", ("mail", "exchange server")),
                                  ("Microsoft", "Microsoft .NET Framework 4.8", ("developer-platforms", ".net framework")), ("Google", "Chrome", ("browsers", "chrome")),
                                  ("Veeam", "Veeam ONE", ("backup", "one")), ("Zohocorp", "ManageEngine ADSelfService Plus", ("management", "*")), ("SAP_SE", "S/4HANA", ("management", "s 4hana"))):
        assert LIST.match(vendor, product) == want, (vendor, product, LIST.match(vendor, product))


def test_names_as_records_of_today_write_them():
    """Each pair stands in a record of the CVE list, read on 2026-12-27. With the first spelling of the list none of them matched."""
    for vendor, product, where, cve in (("NetScaler", "ADC", "network-edge", "CVE-2026-107406"), ("NetScaler", "Gateway", "network-edge", "CVE-2026-107406"), ("Trend Micro, Inc.", "TrendAI Apex One", "management", "CVE-2026-111773"),
                                        ("Veeam", "Backup and Recovery", "backup", "CVE-2025-23120"), ("TYPO3", "typo3", "developer-platforms", "CVE-2025-47936"), ("Open-Xchange GmbH", "OX Dovecot Pro", "mail", "CVE-2026-0394"),
                                        ("The Document Foundation", "LibreOffice", "office", "CVE-2026-100101"), ("WordPress Foundation", "WordPress", "developer-platforms", "CVE-2026-114570"), ("Proxmox", "pve-manager", "virtualization", "CVE-2024-21545"),
                                        ("CyberArk Software, a Palo Alto Networks Company", "Conjur Enterprise", "identity", "CVE-2026-45178"),
                                        ("n/a", "PostgreSQL", "databases", "CVE-2026-116303"), ("n/a", "VMware ESXi", "virtualization", "CVE-2025-22225"), ("n/a", "VMware vCenter Server", "virtualization", "CVE-2024-38812")):
        assert (LIST.match(vendor, product) or [None])[0] == where, (vendor, product, cve)


def test_the_products_that_record_0089_added_match_as_their_records_write_them():
    """Each pair stands in a record of the CVE list, read on 2027-01-01. OTRS has two spellings of its vendor, the older one in records up to 2024."""
    for vendor, product, where, cve in (("Pexip", "Infinity", "office", "CVE-2026-138599"), ("Alinto", "SOGo", "mail", "CVE-2026-160954"), ("goauthentik", "authentik", "identity", "CVE-2026-160086"),
                                        ("Evidian", "Web Access Manager", "identity", "CVE-2026-146670"), ("EasyVista-OTRS GmbH (former OTRS AG)", "OTRS", "management", "CVE-2026-93584"), ("OTRS AG", "OTRS", "management", "CVE-2024-43444"),
                                        ("Oracle Corporation", "Oracle Internet Directory", "identity", "CVE-2026-127448"), ("Oracle", "Oracle Internet Directory", "identity", "CVE-2026-127448"),
                                        ("Oracle Corporation", "Oracle Forms", "management", "CVE-2026-127467"), ("Oracle", "Oracle Forms", "management", "CVE-2026-127467"), ("Oracle Corporation", "Oracle Managed File Transfer", "remote-access", "CVE-2026-127438"), ("Oracle", "Oracle Managed File Transfer", "remote-access", "CVE-2026-127438")):
        assert (LIST.match(vendor, product) or [None])[0] == where and LIST.groups(vendor, product) == (where,), (vendor, product, cve, LIST.match(vendor, product))
        assert judge(products=LIST).known(row(vendor, product)) is True, (vendor, product)
    for vendor, product in (("Alinto", "SOPE"), ("Oracle", "Oracle Formsomething"), ("Example", "Infinity"), ("n/a", "Infinity"), ("Example", "Forms"), ("n/a", "SOGo"), ("n/a", "authentik")):
        assert LIST.match(vendor, product) is None, (vendor, product, LIST.match(vendor, product))


def test_what_only_looks_like_a_listed_product_does_not_match():
    for vendor, product in (("Microsoft", "Teams SDK"), ("Microsoft", "Microsoft Teams SDK"), ("Microsoft", "Exchange Online"), ("Microsoft", "Microsoft Exchange Online"),
                            ("Google", "Android"), ("Linux", "Linux"), ("Red Hat", "Red Hat Enterprise Linux 9"), ("Google", "Chromecast"),
                            ("SonicWall", "Smart Thing"), ("Example", "FortiOS"), ("Fortinet", "Plugin for FortiOS"), ("n/a", "FortiOS"), ("n/a", "WordPress Gallery Plugin"), ("n/a", "n/a"), (None, None),
                            ("Fortinet", ""), ("Zabbix", "n/a"), ("", "composer:typo3/cms-core")):
        assert LIST.match(vendor, product) is None, (vendor, product, LIST.match(vendor, product))


def test_a_service_the_vendor_runs_itself_does_not_match():
    """Decision D17: nobody but the vendor can act. Each service stands in a record, read on 2026-12-27. What is installed beside it still matches."""
    for vendor, service, beside in (("Microsoft", "Microsoft SharePoint Online", "Microsoft SharePoint Server 2019"), ("Microsoft", "Outlook.com", "Microsoft Outlook 2016"),
                                    ("Adobe", "Adobe Experience Manager as a Cloud Service", "Adobe Experience Manager"), ("Adobe", "Adobe Experience Manager Forms Cloud Service", "Adobe Experience Manager Forms 6.5 (OSGi)"),
                                    ("Trend Micro, Inc.", "Trend Micro Apex One as a Service", "Trend Micro Apex One"), ("Trend Micro, Inc.", "TrendAI Apex One as a Service", "TrendAI Apex One (Mac)"),
                                    ("Ivanti", "Neurons for ITSM (Cloud)", "Neurons for ITSM"), ("Splunk", "Splunk Enterprise Cloud", "Splunk Enterprise"), ("Palo Alto Networks", "Cloud NGFW", "PAN-OS"),
                                    ("Cisco", "Cisco Webex Meetings", "Cisco Webex Meetings Desktop App"), ("Cisco", "Cisco Webex Contact Center", "Cisco Webex Meetings Server"),
                                    ("Atlassian", "Confluence Cloud", "Confluence Data Center"), ("Atlassian", "Jira Cloud", "Jira Software Data Center"), ("Atlassian", "Jira Service Management Cloud", "Jira Service Management Data Center"),
                                    ("Cisco", "Cisco Webex App", "Cisco Webex Meetings Desktop App"), ("Cisco", "Cisco Webex Services", "Cisco Webex Meetings Server"), ("Cisco", "Cisco Webex Teams", "Cisco Webex Meetings Server"),
                                    ("Microsoft", "Microsoft Defender for Cloud", "Microsoft Defender for Endpoint EDR sensor"), ("Adobe", "Adobe Experience Manager Cloud Service", "Adobe Experience Manager 6.5 LTS"),
                                    ("Adobe", "Adobe Experience Manager (AEM) Cloud Service", "Adobe Experience Manager 6.5"),
                                    ("CyberArk", "CyberArk Identity Management", "Privileged Access Manager"), ("One Identity", "OneLogin", "OneLogin Active Directory Connector (ADC)")):
        assert LIST.match(vendor, service) is None and LIST.groups(vendor, service) == ("vendor-run",) and LIST.match(vendor, beside), (vendor, service, beside)


def test_one_vendor_has_one_name_for_the_grouping():
    assert LIST.vendor("Fortinet, Inc.") == LIST.vendor("Fortinet") == "vendor:fortinet" and LIST.vendor("n/a", "VMware ESXi") == LIST.vendor("VMware") == LIST.vendor(None, "VMware vCenter Server")
    assert LIST.vendor("Netgate") == LIST.vendor("NETGATE") == "netgate" and LIST.vendor("", "Nobody's product") == ""


def test_the_longest_name_wins_across_groups():
    got = vk.load_list(write("schema: 1\ngroups:\n" + group("a", "Cisco | ios, *") + group("b", "Cisco Systems | ios xe")))
    assert got.match("Cisco", "IOS XE Software") == ("b", "ios xe") and got.match("Cisco", "IOS XR") == ("a", "ios") and got.match("Cisco", "Else") == ("a", "*")


def test_a_product_can_stand_in_several_groups():
    got = vk.load_list(write("schema: 1\ngroups:\n" + group("a", "Cisco | ios, asa") + group("b", "Cisco Systems | IOS") + group("vendor-run", "Cisco | ios cloud")))
    assert got.groups("Cisco", "IOS 15") == ("a", "b") and got.groups("Cisco", "ASA") == ("a",) and got.match("Cisco", "IOS 15") == ("a", "ios")
    assert got.groups("Cisco", "IOS Cloud") == ("vendor-run",) and got.match("Cisco", "IOS Cloud") is None and got.groups("Cisco", "Else") == ()
    assert LIST.groups("Google", "Chrome") == ("browsers", "self-updating") and LIST.groups("Microsoft", "Microsoft SharePoint Server 2019") == ("office",) and LIST.groups("Apple", "iOS and iPadOS") == ("operating-systems", "self-updating")


def test_a_row_is_named_by_the_product_that_stands_highest():
    apps, server, online = ("Microsoft", "Microsoft 365 Apps for Enterprise"), ("Microsoft", "Microsoft SharePoint Server 2019"), ("Microsoft", "Microsoft SharePoint Online")
    assert LIST.pick([online, apps, server]) == server and LIST.pick([online, apps]) == apps and LIST.pick([online]) == online and LIST.pick([]) is None and LIST.pick([("Example", "X")]) is None
    assert LIST.pick([("Example", "X"), ("Fortinet", "FortiProxy"), ("Fortinet", "FortiOS")]) == ("Fortinet", "FortiProxy"), "the first of the same group"


def test_a_wrong_list_says_what_is_wrong():
    good = "schema: 1\ngroups:\n"
    for text, words in ((good + group() + group(), "stands twice"), (good + group().replace("    products:", '    admits: "entry"\n    products:'), "admits"), (good + group("edge", "Fortinet | fortios | admits: entry"), "is not"),
                        (good + group("edge", "Fortinet | fortios, FortiOS"), "stands in group edge"), (good + group("edge", "Fortinet fortios"), "Fortinet fortios"), (good + group("edge", "Fortinet | "), "Fortinet"),
                        (good + group().replace("    name:", "    component:"), "component"), (good + group() + group("vendor-run", "Fortinet, Inc. | FortiOS"), "stands in group edge"), (good + group("Two Words"), "slug"),
                        ("schema: 2\ngroups:\n" + group(), "schema"), ("schema: 1\n", "groups"), ("schema: 1\nfamilies:\n" + group(), "groups")):
        try:
            vk.load_list(write(text))
        except ValueError as exc:
            assert words in str(exc), (words, exc)
        else:
            raise AssertionError(f"accepted: {text}")


def test_the_shipped_list():
    assert LIST.keys == ["network-edge", "remote-access", "identity", "mail", "virtualization", "operating-systems", "browsers", "office", "backup", "databases", "developer-platforms", "management", "self-updating", "vendor-run"]
    assert "admits" not in vk.LIST.read_text(encoding="utf-8") and LIST.groups("Nobody", "Nothing") == ()
    assert not any("group = self-updating" in r["when"] for r in SHIPPED.all), "decision D22: exploitation is asked for everywhere, so no shipped rule needs the group"
    updating = next(g for g in LIST.all if g["key"] == "self-updating")
    assert not [p for line in updating["products"] for v, ps in [vk.split(line)] for p in ps if len(LIST.groups(v, p)) < 2], "each stands in the group of its kind as well, or it would be no browser or no system"
    names = vn.Names({}, vk.vendors(), {})
    loose = {line.split(" | ")[0] for f in LIST.families for line in f["products"]} - set(SEEN) - UNSEEN
    assert not (missing := sorted(v for v in loose if not names.vendor_id(v))), f"no vendor of config/product-names.yaml and no record seen: {missing}"
    assert not (extra := sorted(v for v in {*SEEN, *UNSEEN} if names.vendor_id(v))), f"config/product-names.yaml knows them now: {extra}"


def test_the_list_says_nothing_about_an_organization():
    """The list is no attack surface (record 0030): what decides about the organization never reads it."""
    raw = vk.LIST.read_text(encoding="utf-8")
    assert "NOT what an organization runs" in raw and not {"component", "version", "exposure"} & {k for f in LIST.families for k in f}
    for name in ("threat_model.py", "scope_rules.py", "compose_prompts.py", "vuln_engine.py", "vuln_names.py", "vuln_vendor.py", "vuln_rules.py", "coverage_lookup.py"):
        text = (ROOT / "tools" / name).read_text(encoding="utf-8")
        assert "vuln_known" not in text and "well-known-products" not in text, f"tools/{name} reads the list of well-known products"
    assert "well-known-products" not in (ROOT / "config" / "org-profile.yaml").read_text(encoding="utf-8")
    manifest = cp.parse_yaml_subset((ROOT / "config" / "fork-manifest.yaml").read_text(encoding="utf-8"))
    for path in ("config/well-known-products.yaml", "config/vulnerability-rules.yaml"):
        mine = [p for p in manifest["paths"] if p["path"] == path]
        assert len(mine) == 1 and mine[0]["class"] == "platform" and mine[0]["why"], path


# --- the profile's own advisories --------------------------------------------

def test_an_advisory_of_the_profile_has_no_priority():
    """The agent sets it (decision D1). Exploited first, then the highest score."""
    assert not hasattr(vr, "priority") and '"priority"' not in Path(vr.__file__).read_text(encoding="utf-8")
    cve = lambda i, score=None, hot=None: {"id": i, "exploited": hot, "cvss": {"score": score, "vector": "", "by": "cna"} if score else None}  # noqa: E731
    adv = lambda i, *c: {"id": i, "component": i, "cves": list(c), "computed_at": "x"}  # noqa: E731
    got = vr.placed([adv("none", cve("CVE-2099-1")), adv("seven", cve("CVE-2099-2", 7.0)), adv("nine", cve("CVE-2099-3", 2.0), cve("CVE-2099-4", 9.1)), adv("hot", cve("CVE-2099-5", 5.0, {"by": ["kev"]})), adv("hotter", cve("CVE-2099-6", 8.0, {"by": ["kev"]}))], [], {})
    assert [a["id"] for a in got] == ["hotter", "hot", "nine", "seven", "none"] and all("priority" not in a for a in got)


def test_a_computed_advisory_is_written_without_a_priority():
    component = {"name": "Gateway", "key": "p", "class": "x", "versions": ["7.4.5"], "exposure": "internet-facing", "criticality": "high"}
    rule = {"name": "Product", "cve": ["Example | Product"], "registry": "", "vendor": "", "scheme": "dotted", "branch": "2"}
    estate = SimpleNamespace(policy={"rules": ["advisory: exposed + cvss >= 9.0"]}, components=[component], rules={"p": rule})
    hit = {"component": "Gateway", "cve": "CVE-2099-10001", "product": "p", "outcome": "advisory", "rule": "advisory: exposed + cvss >= 9.0", "answer": "affected", "vex_status": "known_affected", "evidence": "name",
           "match": "name", "reason": "in-range", "detail": "", "fix": "7.4.9", "versions": [], "entries": [], "severity": {"exploited": True, "exploited_by": ["kev"]}}
    fact = {"cve": "CVE-2099-10001", "title": "t", "published": "2026-12-10", "kev": "2026-12-20", "cvss": [[9.8, "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H", "cna"]], "affected": []}
    got = vr.advisories([hit], [{"component": "Gateway", "version": "7.4.5", "target": "7.4.9", "if_installed": False, "cves": ["CVE-2099-10001"]}], estate, {("CVE-2099-10001", "p"): fact}, date(2026, 12, 27).isoformat())
    assert len(got) == 1 and "priority" not in got[0] and got[0]["cves"][0]["exploited"], got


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

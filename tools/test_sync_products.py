#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/sync_products.py`.

    python3 tools/test_sync_products.py

Works on an in-memory registry and synthetic entries (no file under
entities/ is read or written): an existing product keeps every curated
field, a seed spelling and a registered alias resolve to their record, a
vendor-only string is never an entity, and the block splices in place while
the rest of the registry stays byte-identical.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("sync_products_under_test", _HERE / "sync_products.py")
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)
cm = sp.content_model

REGISTRY_HEAD = ('schema: 1\nentities:\n  - key: "actor:x"\n    type: actor\n    name: "X"\n'
                 '    aliases: []\n    nexus: null\n    summary: "An actor."\n    first_seen: 2026-07-08\n')
REGISTRY = {
    "actor:x": {"key": "actor:x", "type": "actor", "name": "X"},
    "product:acme-widget": {
        "key": "product:acme-widget", "type": "product", "name": "Acme Widget",
        "aliases": ["Acme Widget Pro"], "summary": "Curated summary.", "first_seen": "2026-08-01",
        "summary_source": "https://vendor.example/products/widget?tab=overview",
        "relations": [{"to": "actor:x", "type": "related-to", "source": "2026-08-01/a",
                       "note": "kept"}],
    },
}
ENTRIES = [
    {"id": "2026-11-01/a", "date": "2026-11-01",
     "affected_products": ["Acme Widget Pro", "Acme  Widget 3.2", "Microsoft Exchange Server 2019"]},
    {"id": "2026-07-15/b", "date": "2026-07-15", "affected_products": ["Acme Widget 3.2", "Microsoft"]},
]


def _build():
    return sp.build_records(ENTRIES, REGISTRY)


def test_curated_fields_survive_and_aliases_only_grow():
    recs, resolved = _build()
    acme = {r["key"]: r for r in recs}["product:acme-widget"]
    assert acme["summary"] == "Curated summary." and acme["name"] == "Acme Widget"
    assert acme["summary_source"] == REGISTRY["product:acme-widget"]["summary_source"]
    assert acme["relations"] == REGISTRY["product:acme-widget"]["relations"]
    assert acme["aliases"] == ["Acme Widget 3.2", "Acme Widget Pro"], acme["aliases"]
    assert acme["first_seen"] == "2026-07-15", "the earliest entry date wins"
    assert resolved["Acme Widget Pro"] == resolved["Acme Widget 3.2"] == "product:acme-widget"


def test_the_page_a_summary_rests_on_survives_a_sync():
    # The tool writes the keys it knows and no other: a key it did not know was gone after the next sync.
    recs, _ = _build()
    block = sp.render_block(recs)
    doc = cm.parse_yaml_subset(sp.splice(REGISTRY_HEAD, block))
    back = {e["key"]: e for e in doc["entities"]}
    acme = back["product:acme-widget"]
    assert acme["summary"] == "Curated summary."
    assert acme["summary_source"] == "https://vendor.example/products/widget?tab=overview", acme
    assert block.index("    summary: ") < block.index("    summary_source: ") < block.index("    first_seen: ")
    again, _ = sp.build_records(ENTRIES, back)
    assert sp.render_block(again) == block, "a second sync writes the same block"
    plain = back["product:microsoft-exchange-server"]
    assert "summary" not in plain and "summary_source" not in plain, "a record without a summary gets neither key"


def test_the_list_of_products_without_a_summary_writes_nothing():
    import contextlib
    import io
    before = sp.REGISTRY_PATH.read_bytes()
    argv, buf = sys.argv, io.StringIO()
    sys.argv = ["sync_products.py", "--no-summary", "2026-01-01T0000Z-none"]
    try:
        with contextlib.redirect_stdout(buf):
            assert sp.main() == 0
    finally:
        sys.argv = argv
    assert "0 product(s) of the new entries of 2026-01-01T0000Z-none without a summary" in buf.getvalue(), buf.getvalue()
    assert sp.REGISTRY_PATH.read_bytes() == before


def test_seed_spelling_resolves_to_its_canonical_record():
    recs, resolved = _build()
    key = resolved["Microsoft Exchange Server 2019"]
    assert key == "product:microsoft-exchange-server", key
    ex = {r["key"]: r for r in recs}[key]
    assert ex["name"] == "Microsoft Exchange Server"
    assert "Exchange Server" in ex["aliases"], "unseen seed aliases are carried too"


def test_vendor_only_string_is_never_an_entity():
    recs, resolved = _build()
    assert resolved["Microsoft"] == ""
    assert not any(r["name"] == "Microsoft" for r in recs)


def test_splice_replaces_the_block_and_keeps_the_rest():
    recs, _ = _build()
    block = sp.render_block(recs)
    first = sp.splice(REGISTRY_HEAD, block)
    assert first.startswith(REGISTRY_HEAD) and first.endswith(sp.BLOCK_END)
    again = sp.splice(first + "  # trailing comment\n", block)
    assert again == first + "  # trailing comment\n", "a second splice is a no-op"
    doc = cm.parse_yaml_subset(first)
    keys = [e["key"] for e in doc["entities"]]
    assert keys[0] == "actor:x" and "product:acme-widget" in keys and "product:microsoft-exchange-server" in keys
    acme = [e for e in doc["entities"] if e["key"] == "product:acme-widget"][0]
    assert acme["summary"] == "Curated summary." and acme["relations"][0]["note"] == "kept"


def test_a_block_without_its_end_marker_stops():
    try:
        sp.splice(REGISTRY_HEAD + sp.BLOCK_START + "  - key: x\n", "")
    except SystemExit as exc:
        assert "end marker" in str(exc)
    else:
        raise AssertionError("a truncated block must stop the tool")


def test_a_product_record_outside_the_block_moves_into_it():
    """A fire that appends a product record by hand after the block leaves
    one record for the key after the sync, inside the block (2026-12-18)."""
    recs, _ = _build()
    block = sp.render_block(recs)
    stray = ('  - key: "product:acme-widget"\n    type: product\n    name: "Acme Widget"\n'
             '    aliases: ["Acme Widget Pro"]\n    first_seen: 2026-08-01\n')
    tail = '  - key: "incident:y"\n    type: incident\n    name: "Y"\n'
    raw = REGISTRY_HEAD + block + stray + tail
    out = sp.splice(raw, block)
    assert out == REGISTRY_HEAD + block + tail, out[-400:]
    keys = [e["key"] for e in cm.parse_yaml_subset(out)["entities"]]
    assert keys.count("product:acme-widget") == 1 and keys[-1] == "incident:y"


def _prod(key, name, **kw):
    return {"key": key, "type": "product", "name": name, "aliases": [], **kw}


def test_a_name_with_or_without_its_vendor_word_is_one_product():
    reg = {"product:berriai-litellm": _prod("product:berriai-litellm", "BerriAI LiteLLM"),
           "product:macos": _prod("product:macos", "macOS"),
           "product:apple-macos": _prod("product:apple-macos", "Apple macOS"),
           "product:microsoft-visual-studio-code": _prod("product:microsoft-visual-studio-code",
                                                         "Microsoft Visual Studio Code"),
           "product:joomla": _prod("product:joomla", "Joomla"),
           "product:oracle-access-manager": _prod("product:oracle-access-manager", "Oracle Access Manager"),
           "product:netiq-access-manager": _prod("product:netiq-access-manager", "NetIQ Access Manager"),
           "product:npm": _prod("product:npm", "npm")}
    ents = [{"id": "2026-12-01/a", "date": "2026-12-01",
             "affected_products": ["LiteLLM 1.80.2", "Visual Studio Code 1.106", "RSFiles for Joomla 3.2",
                                   "Access Manager 12.4", "@injectivelabs/sdk-ts (npm)"]}]
    recs, resolved = sp.build_records(ents, reg)
    assert resolved["LiteLLM 1.80.2"] == "product:berriai-litellm", resolved
    assert resolved["Visual Studio Code 1.106"] == "product:microsoft-visual-studio-code", resolved
    assert resolved["RSFiles for Joomla 3.2"] == "product:rsfiles-for-joomla", resolved
    assert resolved["Access Manager 12.4"] == "product:access-manager", "two vendors share it: no fold"
    by = {r["key"]: r for r in recs}
    assert by["product:macos"]["merged_into"] == "product:apple-macos", by["product:macos"]
    again, _ = sp.build_records(ents, {r["key"]: r for r in recs})
    assert again == recs, "one pass settles: a second run changes nothing"
    for k in ("product:joomla", "product:npm", "product:access-manager", "product:berriai-litellm"):
        assert not by[k]["merged_into"], (k, by[k])


def test_a_curated_or_already_folded_record_is_left_alone():
    reg = {"product:windows-server": _prod("product:windows-server", "Windows Server", summary="Curated."),
           "product:microsoft-windows-server": _prod("product:microsoft-windows-server",
                                                     "Microsoft Windows Server"),
           "product:visual-studio-code": _prod("product:visual-studio-code", "Visual Studio Code",
                                               merged_into="product:vscode"),
           "product:vscode": _prod("product:vscode", "VS Code"),
           "product:microsoft-visual-studio-code": _prod("product:microsoft-visual-studio-code",
                                                         "Microsoft Visual Studio Code")}
    reg["product:nginx-plus"] = _prod("product:nginx-plus", "NGINX Plus")
    reg["product:f5-nginx-plus"] = _prod("product:f5-nginx-plus", "F5 NGINX Plus")
    reg["incident:x"] = {"key": "incident:x", "type": "incident", "name": "X",
                         "relations": [{"to": "product:nginx-plus", "type": "affects", "source": "2026-12-01/x"}]}
    recs, _ = sp.build_records([], reg)
    by = {r["key"]: r for r in recs}
    assert not by["product:windows-server"]["merged_into"], "a summary is a person's call"
    assert not by["product:nginx-plus"]["merged_into"], "an edge points at it: a person's call"
    assert by["product:visual-studio-code"]["merged_into"] == "product:vscode", "a fold is never redone"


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

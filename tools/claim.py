#!/usr/bin/env python3
"""Claim a story before drilling it, so two research agents never drill the same one.

    python3 tools/claim.py <run-id> <agent> "<key>" "<title>" [--force]
    python3 tools/claim.py <run-id> <agent> --release "<key>" "<why>"

The ledger is `work/<run-id>/claimed.tsv`, one `agent<TAB>key<TAB>title` row per
claim (the shape agents appended by hand before v4.40). `key` is the story's CVE
id, primary URL or entity key; the title says what the story is.

Exit codes and what the agent does with them:

  0  claimed (or the agent's own claim already): drill it.
  3  held: another agent's live claim shares a CVE id, a URL or the key (the key's
     words, two or more, compared without case, accents or filler words). Do not
     drill. Add `claimed_by: <agent>` to the ledger row and hand any source URL
     the holder may lack in coverage_gaps.
  2  possible: no shared identifier, but another agent's live claim reads like
     the same story (most of the shorter key's or key-and-title's words, two
     proper names and most of the shorter set of them, or a key that is one
     proper name the other claim names, v4.122). Read that claim. The same
     story: as for 3. A different one: claim it again with --force.

A claim that succeeds also prints any borderline drop of the last 14 days
that names the story, with its reason (v4.122): drill it only for what that
reason says would change.

Why a tool: on the 2026-12-02 15:07Z fire S2 and S4 both drilled the Czech
citizen-portal defacement (about eight duplicate fetches, retro R1), because
their free-text keys ("…defacement root cause", "…editorial system intrusion")
never matched under `grep -F`. The check and the append happen under one file
lock, so two agents claiming at the same moment cannot both win.

On the 2026-12-05 03:55Z fire two pairs still slipped through (retro R3): "CHU de
Bordeaux" and "CHU Bordeaux" were different strings, and a URL key for the Chrome
P-256 story shared no word with its entity-string twin because URLs were left out
of the word sets. Keys are now compared by their content words, accents folded,
and a URL's path slug counts as words.
"""
from __future__ import annotations

import argparse
import fcntl
import re
import sys
import unicodedata
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import coverage_lookup  # noqa: E402

CVE_RE = re.compile(r"CVE-\d{4}-\d{4,}", re.I)
URL_RE = re.compile(r"https?://[^\s<>\"')\]]+", re.I)
WORD_RE = re.compile(r"[0-9a-zà-ÿ]+", re.I)
# Words that say what kind of story it is, not which one.
STOP = set("""
the and for with from into over under after before about against via its their this that these those
new now still also more than not but has have had was were are been being who what when where which
advisory advisories critical high severity vulnerability vulnerabilities flaw flaws bug bugs update
updates patch patches patched fixed fix security attack attacks attacked cyberattack cyber incident
breach report reports reported says said confirms confirmed exploit exploited exploitation active
actively wild campaign campaigns threat threats actor actors group malware data access remote code
execution rce authentication bypass unauthenticated root admin user users customers released
release version versions affected product products vendor vendors server servers cloud public
""".split())
# URL path parts that say where a page sits, not which story it is.
URL_STOP = set("""
html htm php aspx asp jsp index blog blogs news post posts article articles story stories item items
page pages detail details content contents view www com org net amp feed category tag tags
""".split())
OVERLAP = 0.6
MIN_SHARED = 3
WIDE_SHARED = 4
WIDE_OVERLAP = 0.45
# v4.89: capitalised words that name no particular story (dates, the home
# country, institution kinds), left out of the name sets below.
NAME_STOP = set("""
january february march april may june july august september october november december
jan feb mar apr jun jul aug sep sept oct nov dec monday tuesday wednesday thursday friday saturday sunday
swiss switzerland schweiz suisse svizzera federal canton cantonal confederation government ministry
office agency authority department city municipality european europe union national state
""".split())
NAME_RE = re.compile(r"[0-9A-Za-zÀ-ÿ]+")


def ledger(run_id: str) -> Path:
    return ROOT / "work" / run_id / "claimed.tsv"


_TRACKING_RE = re.compile(r"[?&]utm_[a-z_]+=[^&#]*", re.I)


def _norm_url(u: str) -> str:
    """The page's identity as `coverage_lookup` keeps it, query included: an
    advisory portal names its page in `?id=`. A tracking parameter goes, so a
    link from a feed and the bare link are one page."""
    u = _TRACKING_RE.sub("", u.strip().rstrip(".,;:"))
    base, mark, frag = u.partition("#")
    if "?" not in base:
        base = base.replace("&", "?", 1)  # the tracking parameter came first
    return coverage_lookup._norm_url(base + mark + frag).replace("/?", "?", 1)


def _fold(text: str) -> str:
    """Lower case without accents, so "Genève" and "Geneve" are one word."""
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch)).lower()


def _url_words(urls) -> set:
    """The story words in a URL's path (slugs name the story: chrome-p-256-certificates)."""
    out = set()
    for u in urls:
        path = re.sub(r"\?[^#]*", "", _norm_url(u)).partition("/")[2]
        out |= {w for w in WORD_RE.findall(_fold(path)) if w not in URL_STOP}
    return out


def _stem(w: str) -> str:
    return w[:-1] if len(w) > 4 and w.endswith("s") and not w.endswith("ss") else w


def identifiers(key: str, title: str) -> dict:
    text = f"{key} {title}"
    raw_urls = URL_RE.findall(text)
    urls = {_norm_url(u) for u in raw_urls}
    words = set(WORD_RE.findall(_fold(URL_RE.sub(" ", text)))) | _url_words(raw_urls)
    key_words = set(WORD_RE.findall(_fold(URL_RE.sub(" ", key)))) | _url_words(URL_RE.findall(key))
    plain_key = _content_words(set(WORD_RE.findall(_fold(URL_RE.sub(" ", key)))))
    return {
        "cves": {c.upper() for c in CVE_RE.findall(text)},
        "urls": urls,
        "key": " ".join(key.lower().split()),
        # The key's own words, without URLs: "CHU de Bordeaux" and "CHU Bordeaux" are one key.
        "key_set": plain_key if not URL_RE.search(key) else set(),
        "words": _content_words(words),
        "key_words": _content_words(key_words),
        "names": _names(URL_RE.sub(" ", text)),
    }


def _names(text: str) -> set:
    """The proper names in a key and title: words with a capital letter, less
    dates, the home country and institution kinds (OpenAI, Anthropic, Chrome)."""
    return {w for w in _content_words({_fold(x) for x in NAME_RE.findall(text) if any(c.isupper() for c in x)})
            if w not in NAME_STOP}


def _content_words(words: set) -> set:
    return {_stem(w) for w in words if len(w) >= 3 and w not in STOP and not w.startswith("cve")
            and not w.isdigit()}


def _alike(a: set, b: set) -> set:
    """The shared words when they make up most of the shorter set, else empty. A short
    set (an entity name, a URL slug) needs two shared words, a longer one three."""
    common = a & b
    small = min(len(a), len(b)) or 1
    need = 2 if small <= 3 else MIN_SHARED
    if len(common) >= need and len(common) / small >= OVERLAP:
        return common
    # v4.154 (2026-12-25 retro R4): S1 and S2 both claimed one NCSC.ch notice
    # from its hub post and its BACS page, four of eight words shared
    return common if len(common) >= WIDE_SHARED and len(common) / small >= WIDE_OVERLAP else set()


def _lone_name(a: dict, b: dict) -> str:
    """The name a one-name key shares with the other claim's key or title."""
    if len(a["key_words"]) != 1:
        return ""
    w = next(iter(a["key_words"]))
    return w if len(w) >= 4 and w in a["names"] and (w in b["key_words"] or w in b["names"]) else ""


# v4.153: a 2026-12-10 borderline drop (US unemployment portals) came back on
# 2026-12-24, past the seven days this lookup read until then
PRIOR_DROP_DAYS = 14


# Words that name no story in a drop's subject: months, scores and the
# authorities whose bulletins half the drops cite.
DROP_STOP = {_stem(w) for w in NAME_STOP | set("""
cvss csirt cert italia acn anssi enisa europol bacs ncsc bsi cisa epss kev
""".split())}


def _names_the_drop(me: dict, subject: str) -> bool:
    """Whether a claim reads like a dropped story, by the words of the drop's
    subject (v4.157). A subject may list several stories, so each part between
    commas is judged alone: most of its words, one of them a proper name, are in
    the claim's key or title. What stands in brackets (the finding agent, the
    labs) names no story, and different CVE ids are different stories."""
    dropped = {c.upper() for c in CVE_RE.findall(subject)}
    other_cves = bool(me["cves"] and dropped and not me["cves"] & dropped)
    bare = re.sub(r"\([^)]*(?:\)|$)", " ", subject)
    for part in {bare, *re.split(r"[,;]\s+", bare)}:
        them = identifiers(part, "")
        words = them["words"] - DROP_STOP
        shared = words & me["words"]
        if not shared & them["names"] or len(shared) / len(words) < OVERLAP:
            continue
        # one word is enough only when it is most of the part and four letters long
        if not other_cves and (len(shared) >= 2 or len(next(iter(shared))) >= 4):
            return True
    return False


def prior_drops(run_id: str, key: str, title: str) -> list[str]:
    """Borderline drops of the last PRIOR_DROP_DAYS days (more after a pause)
    naming the claimed story, with their reasons (v4.122: the 2026-12-10 agents re-drilled the
    lattice-crypto thread and IONOS against reopen conditions an earlier fire
    had written, which only `coverage_lookup.py check` printed)."""
    try:
        cov = coverage_lookup
        old_root, cov.ROOT = cov.ROOT, ROOT
        try:
            drops = cov.recent_drops(run_id[:10], cov.drop_days(run_id, PRIOR_DROP_DAYS))
        finally:
            cov.ROOT = old_root
    except Exception:  # noqa: BLE001 (a claim never fails on the lookup)
        return []
    items = [key] + [c.upper() for c in CVE_RE.findall(title) if c.upper() not in key.upper()]
    out: list[str] = []
    for item in items:
        for line in cov.drop_matches(item, drops):
            if line not in out:
                out.append(line)
    # v4.157: an entity key ("incident:france-interior-hesperis-...") is in no
    # drop line as written, and no entity-key claim of 2026-12-25 printed a drop
    me = identifiers(key, title)
    for rid, text in drops:
        line = f"  DROPPED by {rid} (borderline-drop, reopen only when the reason no longer holds): {text}"
        if line not in out and _names_the_drop(me, text.split(" \u2014 ", 1)[0]):
            out.append(line)
    return out


def read_claims(path: Path) -> list[dict]:
    """Live claims, oldest first. A RELEASED row by the same agent on the same
    key ends that agent's claim."""
    rows = []
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) < 2 or not parts[0].strip():
                continue
            rows.append({"agent": parts[0].strip(), "key": parts[1].strip(),
                         "title": (parts[2] if len(parts) > 2 else "").strip(),
                         "at": (parts[3] if len(parts) > 3 else "").strip()})
    live = []
    for r in rows:
        if r["title"].upper().startswith("RELEASED"):
            norm = " ".join(r["key"].lower().split())
            live = [c for c in live if not (c["agent"] == r["agent"]
                                            and " ".join(c["key"].lower().split()) == norm)]
        else:
            live.append(r)
    return live


def match(agent: str, key: str, title: str, claims: list[dict]) -> tuple[str, list]:
    """("held" | "possible" | "own" | "free", [(claim, reason), ...])."""
    me = identifiers(key, title)
    held, possible, own = [], [], False
    for c in claims:
        them = identifiers(c["key"], c["title"])
        shared = (me["cves"] & them["cves"]) | (me["urls"] & them["urls"])
        same_key = (bool(me["key"]) and me["key"] == them["key"]) or (
            len(me["key_set"]) >= 2 and me["key_set"] == them["key_set"])
        if c["agent"] == agent:
            own = own or bool(shared) or same_key
            continue
        if shared or same_key:
            held.append((c, "shares " + ", ".join(sorted(shared)) if shared else "same key"))
            continue
        common = _alike(me["key_words"], them["key_words"]) or _alike(me["words"], them["words"])
        if common:
            possible.append((c, "same words: " + ", ".join(sorted(common))))
            continue
        # v4.89: two names in common read as one story under different keys
        # (2026-12-07: S2's "OpenAI and Anthropic find weaknesses in internet
        # encryption" and S3's "Anthropic OpenAI joint statement on
        # cryptography" shared three of twelve words and both agents drilled
        # it). Different CVEs on both sides are different stories.
        names = _alike(me["names"], them["names"])
        if len(names) >= 2 and not (me["cves"] and them["cves"]):
            possible.append((c, "same names: " + ", ".join(sorted(names))))
            continue
        # v4.122: a key that is one proper name ("IONOS cyberattack") shares one
        # word with its twin ("IONOS group compromise …"), and S2 and S4 of the
        # 2026-12-10 fire both drilled it
        lone = _lone_name(me, them) or _lone_name(them, me)
        if lone and not (me["cves"] and them["cves"]):
            possible.append((c, f"same name: {lone}"))
    if held:
        return "held", held
    if own:
        return "own", []
    if possible:
        return "possible", possible
    return "free", []


def _line(c: dict) -> str:
    return f"{c['agent']}: {c['key']} | {c['title']}"


def holder_status(run_id: str, c: dict) -> str:
    """When the holder claimed the story and whether its findings file already
    carries the key (2026-12-18 retro R8: an agent told of a clash could not see
    whether the holder had decided, so it could not hand a source over at once)."""
    bits = [f"claimed {c['at']}" if c.get("at") else "claim time not recorded"]
    f = ledger(run_id).parent / f"findings.{c['agent']}.yaml"
    if not f.is_file():
        bits.append(f"no findings.{c['agent']}.yaml yet: the holder is still drilling")
    else:
        text = f.read_text(encoding="utf-8", errors="replace").lower()
        terms = [t for t in re.split(r"[\s,;|]+", c["key"].lower()) if len(t) > 3]
        seen = any(t in text for t in terms) if terms else False
        bits.append(f"findings.{c['agent']}.yaml " + ("names it: decided, read its row with "
                    f"`findings_digest.py {run_id} --domains {c['agent']}`" if seen else "does not name it yet"))
    return "; ".join(bits)


def claim(run_id: str, agent: str, key: str, title: str, *, force: bool = False,
          release: bool = False) -> int:
    path = ledger(run_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    key = " ".join(key.split())
    title = " ".join(title.split())
    with open(path, "a+", encoding="utf-8") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            if release:
                fh.write(f"{agent}\t{key}\tRELEASED: {title}\n")
                print(f"released: {key}")
                return 0
            state, hits = match(agent, key, title, read_claims(path))
            if state == "held":
                for c, why in hits:
                    print(f"held by {c['agent']} ({why}): {_line(c)}")
                    print(f"  {holder_status(run_id, c)}")
                print(f"Do not drill. Add `claimed_by: {hits[0][0]['agent']}` to your ledger row and hand any "
                      "source URL the holder may lack in coverage_gaps.")
                return 3
            if state == "possible" and not force:
                for c, why in hits:
                    print(f"possibly the same story ({why}): {_line(c)}")
                    print(f"  {holder_status(run_id, c)}")
                print("Read the claim. The same story: do not drill (as for a held claim). "
                      "A different story: run this again with --force.")
                return 2
            if state == "own":
                print(f"already yours: {key}")
                return 0
            now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
            fh.write(f"{agent}\t{key}\t{title}\t{now}\n")
            print(f"claimed: {key}")
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)
    drops = prior_drops(run_id, key, title)
    if drops:
        print("An earlier fire dropped this story: drill it only for what its reason says would change.")
        print("\n".join(drops))
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("run_id")
    p.add_argument("agent", help="your domain name, e.g. S2")
    p.add_argument("key", help="CVE id, primary URL or entity key")
    p.add_argument("title", help="one line saying what the story is (with --release: why)")
    p.add_argument("--force", action="store_true", help="claim despite a possible same story")
    p.add_argument("--release", action="store_true", help="give up your claim on this key")
    a = p.parse_args(argv)
    return claim(a.run_id, a.agent, a.key, a.title, force=a.force, release=a.release)


if __name__ == "__main__":
    sys.exit(main())

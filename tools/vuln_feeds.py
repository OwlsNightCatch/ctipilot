#!/usr/bin/env python3
"""Three more public sources of the vulnerability stream: ENISA's EUVD, Microsoft's update guide
and the reviewed advisories of the GitHub Advisory Database.

`euvd(cursor, now)`, `msrc(cursor, now)` and `github(cursor, now)` return {id: marks}, or raise
vuln_sources.SourceError. Then nothing was read and the caller keeps its cursor. No adapter decides
anything. An id is a CVE id, or a GHSA id for an advisory without a CVE. The marks, each left out when
the source does not say it:

    exploited  who says that somebody exploits it: ["euvd"] or ["msrc"]
    since      the day the source gives for that. Microsoft gives none
    score      [number, CVSS version, by], `by` is "euvd", or "cna" when the source wrote the record
    way        three letters, see `way`
    vector     the vector of that score as the source writes it
    ref, title, vendor, product, pub, mod     as the row has them
    gone       the day GitHub withdrew an advisory without a CVE
    src        "euvd", "msrc" or "github"
    ghsa       on a CVE: GitHub's ids of it. A row that stood under one of them is the same flaw
    no_action  Microsoft says that a customer has nothing to do, because it fixed its own service

`cursor` is the time of the last good read. Each source is read from somewhat before it, because
each can show a change later than the time it gives it. The same record twice gives the same marks.

GitHub fails in two ways of its own, both a SourceError: `NotReachable`, when the proxy of a cloud
container lets nobody through to it (expected there, no alarm), and `RateLimited` with `until`, the time
the limit resets, "" when GitHub does not say.
"""
from __future__ import annotations

import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

import fetch_source as fs
import vuln_sources as vs

LIMIT = 30  # seconds for one source in one read
FIRST = timedelta(days=2)  # the first read, without a cursor
CVE = re.compile(r"CVE-\d{4}-\d{4,}")
GHSA = re.compile(r"GHSA(?:-[0-9a-z]{4}){3}")
SIZES = {"title": 120, "vendor": 60, "product": 80}
NO_NAME = {"", "n/a", "unknown", "none", "-"}

EUVD_LAG = timedelta(hours=6)
EUVD_EXPLOITED = timedelta(days=7)  # at least: ENISA sets the flag from other lists, about 5 records a day change
EUVD_SCORES = timedelta(hours=36)  # at most, a daily fire with the lag. HTTP 403 comes after some 190 pages, and 30 days are 210
EUVD_ROWS = 10000    # two days around a Patch Tuesday hold 4,500. More means that the service ignored the dates
MSRC_LAG = timedelta(days=2)  # every revision carries 08:00 in Redmond, whatever the hour it appears
MSRC_PAGES = 20      # 30 days with one Patch Tuesday need 3
GITHUB_LAG = timedelta(hours=1)
GITHUB_PAGES = 40    # 30 days need 11, an address without a token has 60 calls an hour


class NotReachable(vs.SourceError):
    """The network of this place does not allow the source. Trying again here changes nothing."""


class RateLimited(vs.SourceError):
    """The calls of this address or token are used up."""

    def __init__(self, text: str, until: str = ""):
        super().__init__(text)
        self.until = until


# --- one reading --------------------------------------------------------------

def _start(cursor, now: datetime) -> datetime:
    if not cursor:
        return now - FIRST
    try:
        at = cursor if isinstance(cursor, datetime) else datetime.fromisoformat(str(cursor).replace("Z", "+00:00"))
    except ValueError:
        raise vs.SourceError(f"the cursor {str(cursor)[:40]!r} is no time") from None
    return min(at if at.tzinfo else at.replace(tzinfo=timezone.utc), now)


class _Reading:
    """The pages of one source within `limit` seconds in all."""

    def __init__(self, name: str, limit: int, accept: str = "application/json", get=None):
        self.name, self.limit, self.end, self.accept = name, limit, time.monotonic() + limit, accept
        self.get = get or vs.fetch

    def error(self, text: str) -> vs.SourceError:
        return vs.SourceError(f"{self.name}: {text}")

    def page(self, url: str) -> tuple[object, dict[str, str]]:
        for wait in (2, 4, 0):
            left = int(self.end - time.monotonic())
            if left < 1:
                raise self.error(f"not read to the end within {self.limit} seconds")
            try:
                status, said, body = self.get(url, left, {"Accept": self.accept})
                break
            except vs.SourceError as exc:
                if not wait or "HTTP 429" not in str(exc) or self.end - time.monotonic() < wait + 1:
                    raise
                time.sleep(wait)
        if status != 200:
            raise self.error(f"HTTP {status}")
        try:
            return json.loads(body), said
        except (ValueError, RecursionError) as exc:
            raise self.error(f"no JSON: {str(exc)[:80]}") from None

    def marks(self, items: list, one) -> dict[str, dict]:
        """`one(item)` gives (id, marks) pairs. A record that cannot be read is left out, more than one in twenty is another shape."""
        out, bad = {}, 0
        for item in items:
            try:
                rows = list(one(item))
            except (KeyError, TypeError, ValueError, AttributeError, IndexError):
                bad += 1
                continue
            for key, marks in rows:
                _join(out, key, {k: v for k, v in marks.items() if v not in (None, "", [])})
        if bad * 20 > len(items):
            raise self.error(f"{bad} of {len(items)} records have another shape")
        return vs.safe(out)


def _join(out: dict, key: str, marks: dict) -> None:
    """Two records of one flaw. The first one's word stands, what it does not say comes from the other."""
    had = out.setdefault(key, marks)
    if had is marks:
        return
    for k, v in marks.items():
        if k in ("exploited", "ghsa"):
            had[k] = sorted({*had.get(k, []), *v})
        elif k in ("since", "pub"):
            had[k] = min(had.get(k, v), v)
        elif k == "mod":
            had[k] = max(had.get(k, v), v)
        elif k == "no_action" or k in ("score", "way") and "score" in had:
            continue  # the way belongs to its score
        else:
            had.setdefault(k, v)


def _need(day: str) -> str:
    if not day:
        raise ValueError("no day")
    return day


def _text(value, key: str) -> str:
    """A name or a title as a row holds it: one line, no markup, bounded. A title keeps its signs and says where it was cut."""
    if key == "title":
        text = vs.headline(value, SIZES[key])
        return "" if text.lower() in NO_NAME else text
    text = re.sub(r"</?[a-z!][^<>]*>", " ", vs.plain(value, 2000), flags=re.I)
    text = " ".join(text.split())[:SIZES[key]].strip()
    return "" if text.lower() in NO_NAME else text


def _url(value) -> str:
    return value if isinstance(value, str) and re.fullmatch(vs.WEB + "{4,192}", value) else ""


def way(vector) -> str:
    """How an attacker gets in, by a CVSS vector of any version: network, login, a user's action. "NNN" is
    over the network, without a login and without a user. CVSS 2.0 says nothing about the user: "NN-"."""
    v = dict(p.split(":", 1) for p in str(vector or "").split("/") if ":" in p)
    login = v.get("PR") or {"N": "N", "S": "L", "M": "L"}.get(v.get("Au", ""), "")
    got = (v.get("AV", "")[:1] + login[:1] + (v.get("UI") or "-")[:1])
    return got if re.fullmatch(r"[NALP][NLH][NRPA-]", got) else ""


def _score(number, vector, by: str) -> dict:
    """{score, way, vector}, empty without a real score. 0.0 stands for none at all three sources. The vector is the source's own
    string, for the facts of the CVE (tools/vuln_facts.py), "" when it is none."""
    vector = vector if isinstance(vector, str) else ""
    try:
        n = 0.0 if isinstance(number, bool) else float(number or 0)
    except (TypeError, ValueError):
        n = 0.0
    if not 0 < n <= 10:
        return {}
    m = re.match(r"CVSS:(\d\.\d)/", vector)
    return {"score": [n, m[1] if m else "2.0" if "Au:" in vector else "", by], "way": way(vector), "vector": vs.fits(vector, vs.VECTOR)}


# --- ENISA EUVD ---------------------------------------------------------------

def _euvd_marks(it: dict):
    row = fs._euvd_row(it)
    if not re.fullmatch(r"EUVD-\d{4}-\d+", str(it["id"])):
        raise ValueError("no EUVD id")
    names = [str(((p or {}).get("product") or {}).get("name") or "") for p in it.get("enisaIdProduct") or []]
    vendor = _text(row["vendor"], "vendor")
    word = next(iter(re.findall(r"[a-z0-9]{2,}", vendor.lower())), "")  # as in vuln_sources.trim: the vendor's own site
    refs = [u for u in re.findall(r"https?://\S+", str(it.get("references") or "")) if word and word in u.split("/")[2].lower()]
    marks = {"src": "euvd", "since": row["exploited_since"], "exploited": ["euvd"] if row["exploited_since"] else [],
             **_score(it["baseScore"], it.get("baseScoreVector"), "euvd"), "vendor": vendor, "product": _text(next(iter(names), ""), "product"),
             "title": _text(it.get("description"), "title"), "ref": next(filter(None, map(_url, refs)), ""),
             "pub": _need(row["published"][:10]), "mod": _need(row["updated"][:10])}
    return [(cve, dict(marks)) for cve in dict.fromkeys(CVE.findall(it["aliases"]))]


def _euvd_search(r: _Reading, since: datetime, **query) -> list[dict]:
    """Every record of one search that changed since `since`. The service gives the newest change first,
    so the reading ends at the first page that is older as a whole."""
    items, floor, last = [], since.strftime("%Y-%m-%dT%H:%M"), "9"
    for page in range(EUVD_ROWS // 100):
        doc, _ = r.page(f"{fs.ENISA_EUVD_API_BASE}/api/search?" + urllib.parse.urlencode({**query, "page": page, "size": 100}))
        got, total = (doc.get("items"), doc.get("total")) if isinstance(doc, dict) else (None, None)
        if not isinstance(got, list) or not isinstance(total, int) or not all(isinstance(i, dict) for i in got):
            raise r.error("the search has another shape")
        if not got:
            raise r.error(f"an empty page {page + 1} of a search with {total} records")
        if total > EUVD_ROWS:
            raise r.error(f"{total} records in one search, the dates were not heeded")
        items += got
        times = [fs._euvd_time(i.get("dateUpdated")) for i in got]
        ordered = all(times) and times == sorted(times, reverse=True) and times[0] <= last
        last = times[-1] if ordered else ""  # once out of order, no page ends the reading early
        if len(items) >= total or ordered and times[-1] < floor:
            return [i for i in items if (fs._euvd_time(i.get("dateUpdated")) or floor) >= floor]
    raise r.error(f"more than {EUVD_ROWS // 100} pages")


def euvd(cursor, now: datetime, limit: int = LIMIT) -> dict[str, dict]:
    """What ENISA calls exploited since the last read, by the day of the change: an old flaw that is attacked now
    has an old day of publication. And what it published, with every score, for the last 36 hours at most: a score
    of ENISA counts only where the CVE list has none, and a longer gap would never be read to its end."""
    r, since = _Reading("EUVD", limit), _start(cursor, now) - EUVD_LAG
    week, since = min(since, now - EUVD_EXPLOITED), max(since, now - EUVD_SCORES)
    hit = _euvd_search(r, week.replace(hour=0, minute=0), exploited="true", fromUpdatedDate=week.strftime("%Y-%m-%d"))
    if sum(not i.get("exploitedSince") for i in hit) * 20 > len(hit):
        raise r.error("the search for exploited flaws returned others")
    return r.marks(hit + _euvd_search(r, since, fromDate=since.strftime("%Y-%m-%d"), toDate=now.strftime("%Y-%m-%d")), _euvd_marks)


# --- Microsoft ----------------------------------------------------------------

def _msrc_marks(x: dict):
    cve, day = x["cveNumber"], _need(vs._day(x["latestRevisionDate"]))
    if x["exploited"] not in ("Yes", "No"):
        raise ValueError("exploited is neither Yes nor No")
    if not CVE.fullmatch(cve):  # an advisory of Microsoft without a CVE, "ADV…"
        return []
    marks = {"src": "msrc", "exploited": ["msrc"] if fs.msrc_rank(x) == 0 else [], "mod": day, "no_action": True if x.get("customerActionRequired") is False else None}
    if x.get("issuingCna") == "Microsoft":  # else the flaw of another author that a Microsoft product takes over
        marks.update({**_score(x.get("baseScore"), x.get("vectorString"), "cna"), "vendor": "Microsoft", "product": _text(x.get("tag"), "product"),
                      "title": _text(x.get("cveTitle"), "title"), "pub": vs._day(x.get("releaseDate")), "ref": fs.MSRC_CVE_PAGE + cve})
    return [(cve, marks)]


def msrc(cursor, now: datetime, limit: int = LIMIT) -> dict[str, dict]:
    """Microsoft's own CVEs that it published or revised since the last read."""
    r, rows = _Reading("Microsoft", limit), []
    since = (_start(cursor, now) - MSRC_LAG).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for _ in range(MSRC_PAGES):
        query = {"$filter": f"latestRevisionDate gt {since} and {fs.MSRC_OWN}", "$top": fs.MSRC_PAGE_ROWS, "$skip": len(rows)}
        doc, _ = r.page(f"{fs.MSRC_SUG_BASE}/vulnerability?" + urllib.parse.urlencode(query, quote_via=urllib.parse.quote))
        got, count = (doc.get("value"), doc.get("@odata.count")) if isinstance(doc, dict) else (None, None)
        if not isinstance(got, list) or not isinstance(count, int):
            raise r.error("the answer has no rows or no count")
        rows += got
        if len(rows) >= count:
            return r.marks(rows, _msrc_marks)
        if not got:
            break
    raise r.error(f"{len(rows)} of {count} rows")


# --- GitHub -------------------------------------------------------------------

def _github_marks(x: dict):
    x["cve_id"], x["withdrawn_at"], x["summary"][:0]  # must be there, may be null: without them a withdrawn advisory would look alive
    row = fs.ghsa_rows([x], withdrawn=True)[0]
    if not GHSA.fullmatch(row["id"]):
        raise ValueError("no GHSA id")
    named = {row["cve"]} if row["cve"] else set(CVE.findall(" ".join([row["summary"], *(str(i.get("value")) for i in x.get("identifiers") or [])])))
    cve = named.pop() if len(named) == 1 else ""
    gone = vs._day(row["withdrawn"])
    if cve and gone:
        return []  # mostly a duplicate. What it says about the CVE no longer counts
    if cve and not CVE.fullmatch(cve):
        raise ValueError("no CVE id")
    marks = {"src": "github", "product": _text(next(iter(row["packages"]), ""), "product"), "title": _text(row["summary"], "title"),
             "ref": _url(row["url"]), "pub": _need(vs._day(row["date"])), "mod": _need(vs._day(row["updated"]))}
    if cve:  # its score is that of the CVE's own record, or of nobody who counts there
        return [(cve, {**marks, "ghsa": [row["id"]]})]
    return [(row["id"], {**marks, **_score(row["cvss"], row["vector"], "cna"), "gone": gone})]


def _on_github() -> bool:
    """Whether this deployment's repository is on GitHub (`site.github_repo` in config/branding.yaml). A config
    that cannot be read is no yes: the source works without a token."""
    if (site := str(Path(__file__).resolve().parents[1] / "site")) not in sys.path:
        sys.path.append(site)
    try:
        import branding_config
        return bool(branding_config.github_repo())
    except Exception:  # noqa: BLE001, the build says what is wrong with the config
        return False


def _token(url: str) -> str:
    """The token of the environment, for api.github.com and no other host: CTIPILOT_GITHUB_TOKEN, else what GitHub's
    own runner and tools call it, GITHUB_TOKEN and GH_TOKEN, only where this deployment is on GitHub. On another host
    a variable of that name was given to somebody else. One that is no header value is none: the error about it would
    print it."""
    at = urllib.parse.urlsplit(url)
    if at.scheme != "https" or at.netloc != "api.github.com":
        return ""
    said = lambda name: os.environ.get(name, "").strip()  # noqa: E731
    token = said("CTIPILOT_GITHUB_TOKEN")
    if not token and (theirs := said("GITHUB_TOKEN") or said("GH_TOKEN")) and _on_github():
        token = theirs
    return token if re.fullmatch(r"[\w.\-]+", token, re.A) else ""


def _refusal(code: int, said: dict[str, str], body: bytes) -> vs.SourceError:
    """What a failed call to GitHub means."""
    text = " ".join(body.decode("utf-8", "replace").split()).lower()
    if code == 403 and "sessions are bound to their configured repositories" in text:
        return NotReachable("GitHub: not reachable from this place, its proxy allows only the session's own repositories")
    after, reset = said.get("retry-after", ""), said.get("x-ratelimit-reset", "")
    if code == 429 or code == 403 and (after or said.get("x-ratelimit-remaining") == "0" or "rate limit" in text):
        try:
            at = time.time() + int(after) if after else int(reset) if said.get("x-ratelimit-remaining") == "0" else None
            until = datetime.fromtimestamp(at, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if at else ""
        except (ValueError, OverflowError, OSError):
            until = ""
        return RateLimited("GitHub: the limit of calls is used up" + (f" until {until}" if until else ", GitHub does not say until when"), until)
    return vs.SourceError(f"GitHub: HTTP {code}")


def _github_get(url: str, limit: int, headers: dict[str, str]) -> tuple[int, dict[str, str], bytes]:
    """`vuln_sources.fetch` for GitHub: with the token, and with a look at why a call was refused."""
    end, token, got = time.monotonic() + limit, _token(url), []
    req = urllib.request.Request(url, headers={"User-Agent": vs.AGENT, **headers})
    if token:
        req.add_unredirected_header("Authorization", f"Bearer {token}")  # no redirect takes it along

    def work() -> None:
        try:
            with urllib.request.urlopen(req, timeout=min(30, limit)) as r:
                out = bytearray()
                while chunk := r.read1(1 << 16):
                    out += chunk
                    if len(out) > vs.BYTES_MAX or time.monotonic() > end:
                        raise vs.SourceError("GitHub: too large or too slow")
                said = {k.lower(): v for k, v in r.headers.items()}
            if said.get("content-length", "").isdigit() and int(said["content-length"]) != len(out):
                raise vs.SourceError(f"GitHub: cut off after {len(out)} of {said['content-length']} bytes")
            got.append((200, said, bytes(out)))
        except urllib.error.HTTPError as exc:
            try:
                body = exc.read(4096)
            except Exception:  # noqa: BLE001, the code and the headers still say something
                body = b""
            got.append(_refusal(exc.code, {k.lower(): v for k, v in (exc.headers or {}).items()}, body))
        except vs.SourceError as exc:
            got.append(exc)
        except Exception as exc:  # noqa: BLE001, raised below, in the thread that asked
            text = str(exc)
            got.append(vs.SourceError(f"GitHub: {text.replace(token, '[masked]') if token else text}"[:300]))
    worker = threading.Thread(target=work, daemon=True)  # as in vuln_sources: only the caller's clock ends a slow answer
    worker.start()
    worker.join(limit)
    if not got:
        raise vs.SourceError(f"GitHub: too slow, no answer in {limit} seconds")
    if isinstance(got[0], Exception):
        raise got[0]
    return got[0]


def github(cursor, now: datetime, limit: int = LIMIT) -> dict[str, dict]:
    """The reviewed advisories that changed since the last read, withdrawn ones among them. Without a token
    60 calls an hour are shared with everybody behind the same address. The next read catches up."""
    r, rows = _Reading("GitHub", limit, "application/vnd.github+json", _github_get), []
    since = (_start(cursor, now) - GITHUB_LAG).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    url = f"{fs.GHSA_API}?" + urllib.parse.urlencode({"type": "reviewed", "sort": "updated", "direction": "asc", "modified": f">={since}", "per_page": 100})
    for page in range(GITHUB_PAGES):
        got, said = r.page(url)
        if not isinstance(got, list):
            raise r.error("the answer is no list")
        if page and not got:
            raise r.error(f"page {page + 1} is empty")
        rows += got
        links = re.findall(r'<([^<>]+)>;\s*rel="next"', said.get("link", ""))
        if not links:
            return r.marks(rows[::-1], _github_marks)
        url = links[0]
        if not url.startswith(f"{fs.GHSA_API}?"):
            raise r.error("the next page is at another address")
    raise r.error(f"more than {GITHUB_PAGES} pages")

#!/usr/bin/env python3
"""What the computed vulnerability layer reads: the CVE list, CISA KEV, EPSS, Red Hat.

Every call has a time limit and fails closed: it raises SourceError, and the caller turns
what depends on it into "cannot tell". No model, no key, no name of a product or an
organization in a request. The CVE list, KEV and EPSS are taken whole, so nobody learns
what is looked up. Red Hat is asked by CVE id.

git runs in a process group of its own with GIT_NO_LAZY_FETCH=1. Without it a clone without
contents fetches every missing object by itself, one process each.
"""
from __future__ import annotations

import functools
import gzip
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Iterator

import vuln_engine as ve

CVE_LIST = "https://github.com/CVEProject/cvelistV5"
KEV_URLS = ("https://raw.githubusercontent.com/cisagov/kev-data/main/known_exploited_vulnerabilities.json",
            "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json")
EPSS_URL = "https://epss.empiricalsecurity.com/epss_scores-current.csv.gz"
REDHAT_URL = "https://access.redhat.com/hydra/rest/securitydata/cve/{}.json"

AGENT = "vulnerability-records-reader/1"  # says what it is, not whose it is
GIT_MAX, FETCH_MAX, WHOLE_MAX, HTTP_MAX = 120, 300, 900, 60  # seconds for one call
REDHAT_MAX = 600     # seconds for all Red Hat statements of one update
BLOBS_PER_FETCH = 5000
BLOBS_PER_READ = 2000
BYTES_MAX = 64 << 20
CLONE_KEEP = 100 << 20  # a larger copy is dropped and fetched again, about 10 MB
RECORD_PATH = re.compile(r"cves/\d{4}/\d+xxx/(CVE-\d{4}-\d{4,})\.json")
CVE_ID = re.compile(r"CVE-\d{4}-\d{4,}")


class SourceError(RuntimeError):
    """A source could not be read. Never an empty answer."""


# --- one call ----------------------------------------------------------------

def run_git(cwd: Path, args: tuple[str, ...], data: bytes | None = None, limit: int = GIT_MAX) -> bytes:
    """One git command. Whatever ends the wait early ends the whole process group."""
    env = {**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0", "LC_ALL": "C"}
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY"):
        env.pop(name, None)  # a hook's variables would point git at another repository
    p = subprocess.Popen(["git", "-c", "gc.auto=0", "-c", "maintenance.auto=false", *args], cwd=cwd, env=env,
                         stdin=subprocess.PIPE if data is not None else subprocess.DEVNULL,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
    name = next((a for a in args if a[0] != "-" and "=" not in a), args[0])
    try:
        out, err = p.communicate(data, timeout=limit)
    except BaseException as exc:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        p.communicate()
        if isinstance(exc, subprocess.TimeoutExpired):
            raise SourceError(f"git {name} did not end within {limit} s and was stopped") from None
        raise
    if p.returncode:
        raise SourceError(f"git {name} failed: {err.decode('utf-8', 'replace').strip()[-200:]}")
    return out


def fetch(url: str, limit: int = HTTP_MAX, headers: dict[str, str] | None = None) -> tuple[int, dict[str, str], bytes]:
    """(status, headers in lower case, body) of one page within `limit` seconds in all, not per read.
    A 304 and a 404 are answers, everything else that is no 200 raises. A transfer that broke off is tried again, twice at most."""
    end = time.monotonic() + limit
    for last in (False, False, True):
        try:
            return _fetch_once(url, max(1, int(end - time.monotonic())), headers)
        except SourceError as exc:
            if last or "cut off after" not in str(exc) or end - time.monotonic() < 5:
                raise


def _fetch_once(url: str, limit: int, headers: dict[str, str] | None) -> tuple[int, dict[str, str], bytes]:
    end, got = time.monotonic() + limit, []

    def work() -> None:
        out = bytearray()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT, **(headers or {})}), timeout=min(30, limit)) as r:
                while chunk := r.read1(1 << 16):  # what has arrived. `read` would wait for a full block and never look at the clock
                    out += chunk
                    if len(out) > BYTES_MAX or time.monotonic() > end:
                        raise SourceError(f"{url}: too large or too slow")
                said = {k.lower(): v for k, v in r.headers.items()}
                if said.get("content-length", "").isdigit() and int(said["content-length"]) != len(out):
                    raise SourceError(f"{url}: cut off after {len(out)} of {said['content-length']} bytes")
            got.append((200, said, bytes(out)))
        except Exception as exc:  # noqa: BLE001, raised again below, in the thread that asked
            got.append(exc)
    # The name lookup and the headers have no limit of their own: a header that drips resets the timeout
    # with each byte. So the caller waits for the clock. A thread left behind ends with the program.
    worker = threading.Thread(target=work, daemon=True)
    worker.start()
    worker.join(limit)
    try:
        if not got:
            raise SourceError(f"{url}: too slow, no answer in {limit} seconds")
        if isinstance(got[0], Exception):
            raise got[0]
        return got[0]
    except urllib.error.HTTPError as exc:
        if exc.code in (304, 404):
            return exc.code, {}, b""
        raise SourceError(f"{url}: HTTP {exc.code}") from None
    except (OSError, ValueError, urllib.error.URLError) as exc:
        raise SourceError(f"{url}: {exc}") from None


def get(url: str, limit: int = HTTP_MAX, missing_ok: bool = False) -> bytes | None:
    """One page. None for a 404 with `missing_ok`."""
    status, _, body = fetch(url, limit)
    if status == 200:
        return body
    if status == 404 and missing_ok:
        return None
    raise SourceError(f"{url}: HTTP {status}")


# --- the CVE list ------------------------------------------------------------

# Control, direction and invisible characters and lone surrogates. The last make a file unwritable.
UNSAFE = re.compile(r"[\x00-\x1f\x7f-\x9f\u200b-\u200f\u2028-\u202e\u2060-\u2069\ufeff\ud800-\udfff\U000e0000-\U000e007f]+")


def plain(text, limit: int = 200) -> str:
    """A string from outside before it is stored or shown: one line, no unsafe characters, a bound."""
    return UNSAFE.sub(" ", str(text or "")).strip()[:limit]


# A browser opens a tag where "<" stands directly before a letter, "/", "!" or "?". "<=", "< 2.0" and "<2.0" open none.
_TAG = re.compile(r"<([a-z/!?][^<>]*)>(?!=)", re.I)
_OPENS = re.compile(r"<(?=[a-z/!?])", re.I)
TITLE_MAX = 160


def headline(text, limit: int = TITLE_MAX) -> str:
    """A title from outside: as `plain`, without tags, with its comparison signs. A closing tag, a comment, a tag with an attribute and a
    pair such as <b>…</b> go. Of a single <id> or <title> only the brackets go, there it is a word of the sentence. What is left never
    has a "<" that a browser would read as a tag, but whoever writes HTML escapes it all the same. A title over `limit` ends after a
    whole word with "…"."""
    text = re.sub(r"<(?=v\d)", "< ", plain(text, 4000).replace("`", " "), flags=re.I)  # "<v2.0" is a version
    paired = {name.lower() for name in re.findall(r"</\s*([a-z][\w:-]*)", text, flags=re.I)}

    def bare(m) -> str:
        body = m[1].strip()
        return " " if body[0] in "/!?" or "=" in body or body[-1] == "/" or body.lower() in paired else f" {body} "
    while (less := _TAG.sub(bare, text)) != text:  # again, because a tag can stand inside another one
        text = less
    text = " ".join(_OPENS.sub(" ", text).split())
    if len(text) <= limit:
        return text
    head = text[:limit - 1]
    if text[limit - 1] != " " and (at := head.rfind(" ")) >= limit // 2:  # without a space near the end it is one endless word, or a language without spaces
        head = head[:at]
    return head.rstrip(" ,;:(-/<>=") + "…"


@functools.cache
def _guards():
    """The two checks that would stop a push: key-shaped strings (site/build.py) and the values of this
    container's own keys (tools/publish_run.py). Read when first needed, a broken site must not stop a fire."""
    root = str(Path(__file__).resolve().parents[1])
    sys.path[:0] = [p for p in (f"{root}/tools", f"{root}/site") if p not in sys.path]
    try:
        import build
        import publish_run
    except Exception:  # noqa: BLE001, the push builds the site and stops there anyway
        return (lambda text: []), (), (lambda text: text)
    return build.scan_for_secrets, tuple(p for _, p in build._SECRET_PATTERNS), publish_run.mask_keys


def masked(text: str) -> str:
    """`text` without strings in the shape of a key. A CVE record can hold one, and it would stop the next push."""
    scan, patterns, _ = _guards()
    if scan(text):
        for p in patterns:
            text = p.sub("[masked]", text)
    return text


def carries_a_key(text: str) -> bool:
    return masked(text) != text or _guards()[2](text) != text


def _each(doc, change):
    if isinstance(doc, dict):
        return {change(k) if isinstance(k, str) else k: _each(v, change) for k, v in doc.items()}
    if isinstance(doc, (list, tuple)):
        return [_each(v, change) for v in doc]
    return change(doc) if isinstance(doc, str) else doc


def safe(doc, limit: int = 2000):
    """`doc` as it may be written to a file that git keeps: every string plain, bounded and without a key."""
    doc = _each(doc, lambda t: masked(plain(t, limit)))
    text, own = json.dumps(doc, ensure_ascii=False, default=str), _guards()[2]
    return _each(doc, own) if own(text) != text else doc


def _day(text) -> str:
    """The day a text from outside starts with, "" when it is none. A day names a file, so only a real one in plain digits counts."""
    m = re.match(r"\d{4}-\d{2}-\d{2}(?!\d)", str(text or ""), re.A)
    try:
        return m[0] if m and datetime.fromisoformat(m[0]) else ""
    except ValueError:
        return ""


# The characters an address from outside may have: the plain ones of a URL without the quote, the bracket and `$`. So it holds no
# space, backtick, pipe, backslash or direction character, and no `$(...)`. `;`, `&`, `*` and `)` stay, because real addresses have
# them, and a shell or Markdown still reads them: an address stands in single quotes on a command line. Each of the 12,399 on file fits.
WEB = r"https?://[A-Za-z0-9._~:/?#@!&()*+,;=%-]"

# What a record states for a matcher of another project (state/cve_facts/, tools/vuln_facts.py). Each string is text from outside:
# it fits its pattern and its length, or it is left out. None is corrected, converted or completed. A CPE name stands in either form,
# 2.3 or the older URI, with the escapes of the standard except those of a quote, a bracket, a backtick, a pipe and `$`.
CPE_NAME = re.compile(r"cpe:2\.3:[aho*-](?::(?:[A-Za-z0-9._*?-]|\\[!#%&()+,/:;=@^~_*?\\-])+){10}|cpe:/[aho](?::[A-Za-z0-9._~%-]*){1,6}", re.A)
PACKAGE = re.compile(r"[A-Za-z0-9@][A-Za-z0-9@/._:+~-]*(?: [A-Za-z0-9@/._:+~-]+)*", re.A)  # some authors write a name in words
PURL = re.compile(r"pkg:[A-Za-z][A-Za-z0-9.+-]*/[A-Za-z0-9._~%+@/:=&?#-]+", re.A)
SEVERITY = re.compile(r"none|low|medium|high|critical", re.I | re.A)
VECTOR = re.compile(r"[A-Za-z0-9.:/]{1,200}", re.A)
NAME_MAX, ADDRESS_MAX = 200, 200       # characters of a CPE name, a package name or a package URL, and of an address
PRODUCTS_MAX, CPES_MAX, EXPLOIT_REFS = 50, 50, 3  # products of one record, CPE names of one product, addresses tagged `exploit`


def name(text, limit: int) -> str:
    """A name of a vendor or a product. It is compared with other names, so it gets no "…" where it is cut."""
    return plain(" ".join(re.sub(r"[<>`]+", " ", plain(text, 4000)).split()), limit).strip()


def fits(text, pattern: re.Pattern, limit: int = NAME_MAX) -> str:
    """`text` when it is a string that fits `pattern` whole and is no longer than `limit`, else ""."""
    return text if isinstance(text, str) and len(text) <= limit and pattern.fullmatch(text) else ""


def address(text, limit: int = ADDRESS_MAX) -> str:
    return fits(text, _ADDRESS, limit)


_ADDRESS = re.compile(WEB + "{4,}")


def _product(a: dict) -> dict:
    """One `affected` row of a record as the facts keep it, without ids. A key without a value is left out, `ranges_complete` never.
    `cpe_cut` counts the CPE names that the cut at CPES_MAX left out, and stands only where it did."""
    cpes = list(dict.fromkeys(c for c in a.get("cpes") if fits(c, CPE_NAME))) if isinstance(a.get("cpes"), list) else []
    said = ve.stated(a)
    out = {"vendor": name(a.get("vendor"), 60), "product": name(a.get("product"), 80), "cpe": cpes[:CPES_MAX], "cpe_cut": max(0, len(cpes) - CPES_MAX) or None, "package": fits(a.get("packageName"), PACKAGE),
           "purl": fits(a.get("packageURL"), PURL, 300), "collection": address(a.get("collectionURL")),
           "default": a.get("defaultStatus") if a.get("defaultStatus") in ("affected", "unaffected", "unknown") else "", **said}
    return {k: v for k, v in out.items() if v not in (None, "", [])}


def _stated(raw: dict, metrics: list, kev_ref) -> dict | None:
    """What `trim` keeps for the facts beside `cvss` and `affected`, whose shape other code relies on: every score with its vector and
    what else its author states of it, the address of CISA's listing, the addresses tagged `exploit`, and the products. None when
    the record has a shape nobody foresaw: then the flaw gets no facts line, and its row is written all the same."""
    try:
        return _stated_of(raw, metrics, kev_ref)
    except Exception:  # noqa: BLE001, the row never waits for the facts
        return None


def _stated_of(raw: dict, metrics: list, kev_ref) -> dict:
    cna = raw["containers"].get("cna") or {}
    scores = []
    for by, m in metrics:
        for k, v in m.items() if isinstance(m, dict) else ():
            if k.startswith("cvss") and isinstance(v, dict) and isinstance(v.get("baseScore"), (int, float)) and not isinstance(v["baseScore"], bool) and 0 <= v["baseScore"] <= 10:
                vector, key = fits(v.get("vectorString"), VECTOR), re.fullmatch(r"cvssV(\d)_(\d)", k)
                scores.append({"score": float(v["baseScore"]), "version": ve.version_of(vector) or (f"{key[1]}.{key[2]}" if key else ""),
                               "severity": fits(v.get("baseSeverity"), SEVERITY, 10), "vector": vector, "by": by})
    boxes = [b for b in (cna, *(raw["containers"].get("adp") or [])) if isinstance(b, dict)]
    each = lambda b, key: [x for x in (b.get(key) if isinstance(b.get(key), list) else []) if isinstance(x, dict)]  # noqa: E731
    tagged = [u for b in boxes for r in each(b, "references") if isinstance(r.get("tags"), list) and "exploit" in r["tags"] and (u := address(r.get("url")))]
    rows = each(cna, "affected")
    return {"cvss": [{k: v for k, v in s.items() if v != ""} for s in scores], "kev_ref": address(kev_ref), "exploit": list(dict.fromkeys(tagged))[:EXPLOIT_REFS],
            "affected": [_product(a) for a in rows[:PRODUCTS_MAX]], "cut": max(0, len(rows) - PRODUCTS_MAX)}


def _ssvc(content: dict) -> dict:
    """CISA's assessment. A value outside its vocabulary counts as none."""
    o = {str(k).lower(): str(v).lower() for d in content.get("options") or [] for k, v in d.items()}
    pick = lambda k, *known: o.get(k, "") if o.get(k) in known else ""  # noqa: E731
    return {"exploitation": pick("exploitation", "none", "poc", "active"), "automatable": pick("automatable", "yes", "no"),
            "impact": pick("technical impact", "total", "partial"), "at": _day(content.get("timestamp"))}


TEXT_FIELDS = ("solutions", "workarounds", "configurations")  # what the author of a record says in words beside its version ranges
TEXT_MAX = 1500  # 90% of the texts are shorter than 450 characters
_NO_TEXT = re.compile(r"[\W_]*(none|n/?a|null|tb[ad]|unknown|not (applicable|available|provided))?[\W_]*", re.I)


def said(rows) -> str:
    """One text field of a record as one line, the English text when there is one. "" when it says nothing, such as "none".
    A line break becomes " / ", because many authors write one product or branch on each line."""
    rows = [r for r in rows if isinstance(r, dict) and isinstance(r.get("value"), str)] if isinstance(rows, list) else []
    rows = [r for r in rows if str(r.get("lang", "")).lower().startswith("en")] or rows
    text = " / ".join(re.sub(r"</?[a-z][^<>]*>", " ", r["value"].replace("\\n", "\n"), flags=re.I) for r in rows)
    text = re.sub(r"(?: / )+", " / ", re.sub(r"\s*\n\s*", " / ", text))
    text = " ".join(UNSAFE.sub(" ", text).split()).strip(" /")
    return "" if _NO_TEXT.fullmatch(text) else text if len(text) <= TEXT_MAX else text[:TEXT_MAX - 1].rstrip() + "…"


# What an author's text about exploits must say to name a public one. Most say that the author knows of none, and
# "aware of active exploitation" is an attack, not an exploit that anybody can take.
_EXPLOIT = re.compile(r"proofs?[- ]of[- ]concept|\bpocs?\b|\bpublic(?:ly)?\b[^.]{0,40}\bexploit|\bexploits?\b(?: code)?[^.]{0,40}\b(?:public|published|available)|"
                      r"\bweaponi[sz]ed\b|\bmetasploit\b|exploit-db\.com|packetstorm", re.I)
_NOT = re.compile(r"\b(?:no|not|none|never|without|unaware|neither|cannot)\b|n't\b", re.I)


def exploit_said(rows) -> bool:
    """True when the author's own text names a public exploit. A sentence with a "no" in it never does."""
    return any(_EXPLOIT.search(s) and not _NOT.search(s) for s in re.split(r"(?<=[.!?])\s+| / ", said(rows)))


def _poc(raw: dict, ssvc: dict | None) -> list[str]:
    """Who names a public exploit: `cisa` in its assessment, `cna` in the author's text, `ref` by a reference tagged so."""
    boxes = [raw["containers"].get("cna") or {}, *(raw["containers"].get("adp") or [])]
    tagged = any("exploit" in (r.get("tags") or []) for b in boxes for r in b.get("references") or [])
    return [w for w, yes in (("cisa", (ssvc or {}).get("exploitation") == "poc"), ("cna", exploit_said(boxes[0].get("exploits"))), ("ref", tagged)) if yes]


def trim(raw: dict) -> dict:
    """The fields of a CVE record the layer uses, `affected` as its author wrote it. The text
    fields are data from outside: they are shown shortened and never acted on. `stated` holds what
    the facts of the CVE keep (`_stated`), `cvss` and `affected` keep their shape."""
    meta = raw["cveMetadata"]
    cna, ssvc, kev, kev_ref = raw["containers"].get("cna") or {}, None, "", ""
    metrics = [("cna", m) for m in cna.get("metrics") or []]
    for adp in raw["containers"].get("adp") or []:
        by = "cisa" if str((adp.get("providerMetadata") or {}).get("shortName") or "").upper().startswith("CISA") else "other"
        for m in adp.get("metrics") or []:
            other = m.get("other") or {}
            content = other.get("content") or {}
            if other.get("type") == "ssvc":
                ssvc = _ssvc(content)
            elif other.get("type") == "kev":
                kev, kev_ref = _day(content.get("dateAdded")), content.get("reference")
            metrics.append((by, m))
    if ssvc is None and re.match(r"cisa|icscert$", str(meta.get("assignerShortName") or "").lower()):  # CISA wrote the record itself, so its word stands there
        ssvc = next((_ssvc(m["other"].get("content") or {}) for m in cna.get("metrics") or [] if (m.get("other") or {}).get("type") == "ssvc"), None)
    vector = lambda t: t if re.fullmatch(r"[A-Za-z0-9.:/]{1,200}", str(t or "")) else ""  # noqa: E731
    cvss = [[v.get("baseScore"), vector(v.get("vectorString")), by] for by, m in metrics for k, v in m.items()
            if k.startswith("cvss") and isinstance(v, dict) and isinstance(v.get("baseScore"), (int, float)) and 0 <= v["baseScore"] <= 10]
    text = next((d.get("value") for d in cna.get("descriptions") or [] if str(d.get("lang", "")).startswith("en")), "")
    keep = ("vendor", "product", "packageName", "platforms", "defaultStatus", "versions")
    affected = [{k: a[k] for k in keep if a.get(k)} for a in cna.get("affected") or []]
    affected = json.loads(re.sub("[\ud800-\udfff]+", " ", json.dumps(affected, ensure_ascii=False)))
    refs = [(str(r.get("url")), r.get("tags") or []) for r in cna.get("references") or [] if re.fullmatch(WEB + "{4,400}", str(r.get("url")))]
    firm = [w for a in affected for w in re.findall(r"[a-z0-9]{2,}", str(a.get("vendor") or "").lower())[:1]]  # "cisco" in sec.cloudapps.cisco.com
    ref = next((u for u, tags in refs if "vendor-advisory" in tags), "") or next((u for u, _ in refs if any(w in u.split("/")[2].lower() for w in firm)), "")
    return {"cve": meta["cveId"], "state": meta["state"], "published": _day(meta.get("datePublished")),
            "updated": _day(meta.get("dateUpdated")), "assigner": meta.get("assignerShortName") or "",
            "title": headline(cna.get("title")) or headline(text), "text": plain(text, 1500), "ssvc": ssvc, "kev": kev, "cvss": cvss, "ref": ref, "affected": affected,
            "stated": _stated(raw, metrics, kev_ref),
            **({"poc": poc} if (poc := _poc(raw, ssvc)) else {}), **{k: text for k in TEXT_FIELDS if (text := said(cna.get(k)))}}


class CveList:
    """The public CVE list as a git repository without contents, plus the contents of what changed."""

    def __init__(self, cache: Path, url: str = CVE_LIST, branch: str = "main"):
        self.dir, self.url, self.branch = cache / "cvelist.git", url, branch
        self.commit = self.date = ""
        self.whole = False

    def _size(self) -> int:
        return sum(f.stat().st_size for f in self.dir.rglob("*") if f.is_file())

    def _git(self, *args: str, data: bytes | None = None, limit: int = GIT_MAX) -> bytes:
        """One git command on the copy. It is a bare repository, which git enters only by name where
        `safe.bareRepository=explicit` is set."""
        return run_git(self.dir, ("--git-dir=.", *args), data, limit)

    def _fetch(self, *args: str, data: bytes | None = None, limit: int = FETCH_MAX) -> None:
        self._git("fetch", "-q", "--no-tags", "--no-write-fetch-head", "--no-auto-gc", *args, data=data, limit=limit)

    def refresh(self, whole: bool = False) -> None:
        """The newest state of the list, one commit without its history. File names and object ids
        only, or with `whole` every record in one transfer."""
        if whole or self.dir.exists() and self._size() > CLONE_KEEP:
            self.drop()
        self.whole = whole
        for last in (False, True):
            if not self.dir.exists():
                self.dir.mkdir(parents=True)
                self._git("init", "-q", "--bare")
            try:
                self._fetch("--depth=1", *(() if whole else ("--filter=blob:none",)), self.url,
                            f"+refs/heads/{self.branch}:refs/heads/{self.branch}", limit=WHOLE_MAX if whole else FETCH_MAX)
                self.commit, self.date = self._git("log", "-1", "--format=%H %cI", self.branch).decode().split()
                return
            except SourceError:
                self.drop()  # a damaged copy: once more from nothing
                if last or whole:
                    raise

    def drop(self) -> None:
        shutil.rmtree(self.dir, ignore_errors=True)

    def tidy(self) -> None:
        """After an update: the contents of a backfill are not needed again."""
        if self.dir.exists() and self._size() > CLONE_KEEP:
            self.drop()

    def state_of(self, day: str) -> str:
        """The list as it stood on a day. The project tags every midnight."""
        for back in range(8):
            tag = (datetime.fromisoformat(day) - timedelta(days=back)).strftime("cve_%Y-%m-%d_0000Z")
            try:
                self._fetch("--depth=1", "--filter=blob:none", self.url, f"+refs/tags/{tag}:refs/tags/{tag}")
                return f"refs/tags/{tag}"
            except SourceError as exc:
                if "couldn't find remote ref" not in str(exc):
                    raise
        raise SourceError(f"the CVE list has no daily tag for the week before {day}")

    def base(self, commit: str, day: str) -> str:
        """The commit a diff starts from: the last one read, else the list as it stood on `day`."""
        for fetch in (False, True):
            try:
                if fetch:
                    self._fetch("--depth=1", "--filter=blob:none", self.url, commit)
                self._git("cat-file", "-e", f"{commit}^{{commit}}")
                return commit
            except SourceError:
                pass
        return self.state_of(day)

    def all(self) -> dict[str, str]:
        """{CVE id: blob} of every record."""
        rows = (line.partition("\t") for line in self._git("ls-tree", "-r", self.branch, "--", "cves").decode().splitlines())
        return {m[1]: meta.split()[2] for meta, _, path in rows if (m := RECORD_PATH.fullmatch(path))}

    def changed(self, base: str, added: bool = False) -> dict[str, str]:
        """{CVE id: blob} of every record added or changed since `base`, or only the added."""
        out = {}
        for line in self._git("diff-tree", "-r", "--raw", "--no-renames", "--no-abbrev", base, self.branch, "--", "cves").decode().splitlines():
            meta, _, path = line.partition("\t")
            m = RECORD_PATH.fullmatch(path)  # not delta.json and deltaLog.json, 27 MB
            if m and meta.split()[4] in ("A" if added else "AMT"):
                out[m[1]] = meta.split()[3]
        return out

    def blobs(self, cves: list[str], at: str = "") -> dict[str, str]:
        """{CVE id: blob} of single records, whenever they changed, as they stand now or stood `at` a commit."""
        out = {}
        paths = [f"cves/{c.split('-')[1]}/{c.split('-')[2][:-3] or '0'}xxx/{c}.json" for c in cves]
        for i in range(0, len(paths), 1000):
            for line in self._git("ls-tree", at or self.branch, "--", *paths[i:i + 1000]).decode().splitlines():
                meta, _, path = line.partition("\t")
                out[RECORD_PATH.fullmatch(path)[1]] = meta.split()[2]
        return out

    def records(self, blobs: dict[str, str]) -> Iterator[tuple[str, dict | None]]:
        """(CVE id, trimmed record), the record None when it could not be read."""
        ids: dict[str, list[str]] = {}
        for cve, oid in blobs.items():
            ids.setdefault(oid, []).append(cve)
        oids = list(ids)
        for i in range(0, 0 if self.whole else len(oids), BLOBS_PER_FETCH):
            data = "\n".join(oids[i:i + BLOBS_PER_FETCH]).encode() + b"\n"
            for last in (False, True):  # a dropped connection costs one part, not the whole reading
                try:
                    # Without "noop" the server hears that we have the commit and leaves its contents out.
                    self._git("-c", "fetch.negotiationAlgorithm=noop", "fetch", "-q", "--no-tags", "--no-write-fetch-head", "--no-auto-gc",
                              "--filter=blob:none", "--stdin", self.url, data=data, limit=FETCH_MAX)
                    break
                except SourceError:
                    if last:
                        raise
        for i in range(0, len(oids), BLOBS_PER_READ):
            part = oids[i:i + BLOBS_PER_READ]
            raw, at = self._git("cat-file", "--batch", data="\n".join(part).encode() + b"\n"), 0
            for oid in part:
                end = raw.index(b"\n", at)
                head, at = raw[at:end].split(), end + 1
                if len(head) != 3 or head[1] != b"blob":
                    yield from ((cve, None) for cve in ids[oid])
                    continue
                body, at = raw[at:at + int(head[2])], at + int(head[2]) + 1
                try:
                    record = trim(json.loads(body))
                except (ValueError, KeyError, TypeError, AttributeError):
                    record = None
                yield from ((cve, record if record and record["cve"] == cve else None) for cve in ids[oid])


# --- KEV, EPSS, Red Hat ------------------------------------------------------

def read_kev(urls: tuple[str, ...] = KEV_URLS) -> dict[str, str]:
    """{CVE id: date added}."""
    return {cve: row["added"] for cve, row in read_kev_rows(urls).items()}


def kev_row(v: dict) -> dict:
    """One listing of the catalogue: {added, vendor, product, title}, and {due, ransomware} when the listing states them. `ransomware`
    is the catalogue's own word, today `Known` or `Unknown`."""
    word = v.get("knownRansomwareCampaignUse")
    more = {"due": _day(v.get("dueDate")), "ransomware": word if isinstance(word, str) and re.fullmatch(r"[A-Za-z][A-Za-z ]{0,19}", word) else ""}
    return {"added": v["dateAdded"][:10], "vendor": plain(v.get("vendorProject"), 120), "product": plain(v.get("product"), 120),
            "title": plain(v.get("vulnerabilityName"), 160), **{k: x for k, x in more.items() if x}}


def read_kev_rows(urls: tuple[str, ...] = KEV_URLS) -> dict[str, dict]:
    """{CVE id: {added, vendor, product, title, due, ransomware}}, the last two where the listing states them. A catalogue that shrank
    to nothing is an error, not good news."""
    errors = []
    for url in urls:
        try:
            out = {v["cveID"]: kev_row(v) for v in json.loads(get(url))["vulnerabilities"]}
            if len(out) < 1000:
                raise SourceError(f"{url}: only {len(out)} rows")
            return out
        except (SourceError, ValueError, KeyError, TypeError) as exc:
            errors.append(str(exc)[:160])
    raise SourceError("; ".join(errors))


def read_epss(url: str = EPSS_URL) -> tuple[str, dict[str, float]]:
    """(date of the scores, {CVE id: probability})."""
    try:
        lines = gzip.decompress(get(url)).decode("utf-8").splitlines()
        day = re.search(r"score_date:(\d{4}-\d{2}-\d{2})", lines[0])
        out = {c: float(s) for c, s, *_ in (ln.split(",") for ln in lines if ln.startswith("CVE-"))}
    except (OSError, EOFError, ValueError, IndexError) as exc:
        raise SourceError(f"EPSS: {exc}") from None
    if not day or not out:
        raise SourceError("EPSS: no scores in the file")
    return day[1], out


def redhat_statement(doc, product: str) -> dict:
    """Red Hat's word on one product: {state, packages, last, advisory}. States: open (affected,
    no fix), fixed, not-affected, investigating, none. When one package is open and another has an
    erratum, `also` has the erratum."""
    doc = json.loads(doc) if isinstance(doc, str) else doc  # some answers arrive encoded twice
    rows = lambda k: [r for r in ([doc[k]] if isinstance(doc.get(k), dict) else doc.get(k) or [])  # noqa: E731
                      if fold_same(r.get("product_name"), product)]
    said, fixed = rows("package_state"), rows("affected_release")
    states = {s.get("fix_state") for s in said}
    name = lambda r: re.sub(r"-(?:\d+:)?\d[^/]*$", "", r.get("package") or r.get("package_name") or "?")  # noqa: E731
    out = {"state": "none", "packages": sorted({name(r) for r in said + fixed}), "last": "", "advisory": ""}
    errata = newest_errata([((r.get("release_date") or "9999-12-31")[:10], r.get("advisory") or "", [name(r)]) for r in fixed])
    if states - {"Not affected"}:  # any other word means there is something without a fix
        out.update(state="investigating" if "Under investigation" in states else "open", packages=sorted({name(s) for s in said if s.get("fix_state") != "Not affected"}))
        out.update({"also": errata} if fixed else {})
    elif fixed:
        out.update(state="fixed", **errata)
    elif states:
        out["state"] = "not-affected"
    return out


def newest_errata(rows: list[tuple]) -> dict:
    """{last, advisory, packages} of (day, erratum, packages) rows. A package whose own newest erratum is another
    one than the last stands in `older`, so that nobody reads its fix under the wrong number."""
    if not rows:
        return {}
    own: dict[str, list] = {}
    for day, advisory, packages in sorted(rows, key=lambda r: r[:2]):
        own.update({p: [day, advisory] for p in packages})
    last = max(r[:2] for r in rows)
    older = {p: v for p, v in sorted(own.items()) if v != [*last]}
    return {"last": last[0], "advisory": last[1], "packages": sorted(own), **({"older": older} if older else {})}


def fold_same(a, b) -> bool:
    return " ".join(str(a or "").lower().split()) == " ".join(str(b or "").lower().split())


def read_redhat(cves: list[str], product: str, url: str = REDHAT_URL, workers: int = 6, limit: int = REDHAT_MAX) -> dict[str, dict]:
    """{CVE id: statement} for every id asked for. One that could not be read says so."""
    end, failed, lock = time.monotonic() + limit, 0, threading.Lock()
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    def one(cve: str) -> tuple[str, dict]:
        nonlocal failed
        if time.monotonic() > end or failed >= 10:  # the service is down: do not wait for every row
            return cve, {"state": "unread", "error": "Red Hat security data did not answer", "read": today}
        for wait in (0, 2):
            time.sleep(wait)
            try:
                raw = get(url.format(cve), 30, missing_ok=True)
                got = {"state": "none", "packages": [], "last": "", "advisory": ""} if raw is None else redhat_statement(json.loads(raw), product)
                with lock:
                    failed = 0
                return cve, {**got, "read": today}
            except (SourceError, ValueError, AttributeError, TypeError):
                continue
        with lock:
            failed += 1
        return cve, {"state": "unread", "error": "Red Hat security data did not answer", "read": today}

    with ThreadPoolExecutor(workers) as pool:
        return dict(pool.map(one, cves))

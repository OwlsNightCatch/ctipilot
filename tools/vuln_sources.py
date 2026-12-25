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

import gzip
import json
import os
import re
import shutil
import signal
import subprocess
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Iterator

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


def get(url: str, limit: int = HTTP_MAX, missing_ok: bool = False) -> bytes | None:
    """One page within `limit` seconds in all, not per read. None for a 404 with `missing_ok`."""
    end, got = time.monotonic() + limit, []

    def fetch() -> None:
        out = bytearray()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=min(30, limit)) as r:
                while chunk := r.read1(1 << 16):  # what has arrived. `read` would wait for a full block and never look at the clock
                    out += chunk
                    if len(out) > BYTES_MAX or time.monotonic() > end:
                        raise SourceError(f"{url}: too large or too slow")
            got.append(bytes(out))
        except Exception as exc:  # noqa: BLE001, raised again below, in the thread that asked
            got.append(exc)
    # The name lookup and the headers have no limit of their own: a header that drips resets the timeout
    # with each byte. So the caller waits for the clock. A thread left behind ends with the program.
    worker = threading.Thread(target=fetch, daemon=True)
    worker.start()
    worker.join(limit)
    try:
        if not got:
            raise SourceError(f"{url}: too slow, no answer in {limit} seconds")
        if isinstance(got[0], Exception):
            raise got[0]
        return got[0]
    except urllib.error.HTTPError as exc:
        if exc.code == 404 and missing_ok:
            return None
        raise SourceError(f"{url}: HTTP {exc.code}") from None
    except (OSError, ValueError, urllib.error.URLError) as exc:
        raise SourceError(f"{url}: {exc}") from None


# --- the CVE list ------------------------------------------------------------

def trim(raw: dict) -> dict:
    """The fields of a CVE record the layer uses, `affected` as its author wrote it. The text
    fields are data from outside: they are shown shortened and never acted on."""
    meta = raw["cveMetadata"]
    cna, ssvc, kev = raw["containers"].get("cna") or {}, None, ""
    metrics = list(cna.get("metrics") or [])
    for adp in raw["containers"].get("adp") or []:
        for m in adp.get("metrics") or []:
            other = m.get("other") or {}
            content = other.get("content") or {}
            if other.get("type") == "ssvc":
                o = {k.lower(): str(v).lower() for d in content.get("options") or [] for k, v in d.items()}
                ssvc = {"exploitation": o.get("exploitation", ""), "automatable": o.get("automatable", ""),
                        "impact": o.get("technical impact", ""), "at": str(content.get("timestamp") or "")[:10]}
            elif other.get("type") == "kev":
                kev = str(content.get("dateAdded") or "")[:10]
            metrics.append(m)
    cvss = [[v.get("baseScore"), v.get("vectorString")] for m in metrics for k, v in m.items() if k.startswith("cvss") and isinstance(v, dict)]
    clean = lambda t: re.sub(r"[\x00-\x1f\x7f-\x9f\u200b-\u200f\u202a-\u202e\u2060-\u2069]+", " ", str(t or ""))  # noqa: E731
    text = next((d.get("value") for d in cna.get("descriptions") or [] if str(d.get("lang", "")).startswith("en")), "")
    keep = ("vendor", "product", "packageName", "platforms", "defaultStatus", "versions")
    affected = [{k: a[k] for k in keep if a.get(k)} for a in cna.get("affected") or []]
    return {"cve": meta["cveId"], "state": meta["state"], "published": str(meta.get("datePublished") or "")[:10],
            "updated": str(meta.get("dateUpdated") or "")[:10], "assigner": meta.get("assignerShortName") or "",
            "title": clean(cna.get("title") or text)[:160], "text": clean(text)[:1500], "ssvc": ssvc, "kev": kev, "cvss": cvss, "affected": affected}


class CveList:
    """The public CVE list as a git repository without contents, plus the contents of what changed."""

    def __init__(self, cache: Path, url: str = CVE_LIST, branch: str = "main"):
        self.dir, self.url, self.branch = cache / "cvelist.git", url, branch
        self.commit = self.date = ""
        self.whole = False

    def _size(self) -> int:
        return sum(f.stat().st_size for f in self.dir.rglob("*") if f.is_file())

    def _git(self, *args: str, data: bytes | None = None, limit: int = GIT_MAX) -> bytes:
        return run_git(self.dir, args, data, limit)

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
        for line in run_git(self.dir, ("diff-tree", "-r", "--raw", "--no-renames", "--no-abbrev", base, self.branch, "--", "cves")).decode().splitlines():
            meta, _, path = line.partition("\t")
            m = RECORD_PATH.fullmatch(path)  # not delta.json and deltaLog.json, 27 MB
            if m and meta.split()[4] in ("A" if added else "AMT"):
                out[m[1]] = meta.split()[3]
        return out

    def blobs(self, cves: list[str]) -> dict[str, str]:
        """{CVE id: blob} of single records, whenever they changed."""
        out = {}
        paths = [f"cves/{c.split('-')[1]}/{c.split('-')[2][:-3] or '0'}xxx/{c}.json" for c in cves]
        for i in range(0, len(paths), 1000):
            for line in run_git(self.dir, ("ls-tree", self.branch, "--", *paths[i:i + 1000])).decode().splitlines():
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
            raw, at = run_git(self.dir, ("cat-file", "--batch"), "\n".join(part).encode() + b"\n"), 0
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
    """{CVE id: date added}. A catalogue that shrank to nothing is an error, not good news."""
    errors = []
    for url in urls:
        try:
            out = {v["cveID"]: v["dateAdded"][:10] for v in json.loads(get(url))["vulnerabilities"]}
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
    no fix), fixed, not-affected, investigating, none."""
    doc = json.loads(doc) if isinstance(doc, str) else doc  # some answers arrive encoded twice
    rows = lambda k: [r for r in ([doc[k]] if isinstance(doc.get(k), dict) else doc.get(k) or [])  # noqa: E731
                      if fold_same(r.get("product_name"), product)]
    said, fixed = rows("package_state"), rows("affected_release")
    states = {s.get("fix_state") for s in said}
    name = lambda r: re.sub(r"-(?:\d+:)?\d[^/]*$", "", r.get("package") or r.get("package_name") or "?")  # noqa: E731
    out = {"state": "none", "packages": sorted({name(r) for r in said + fixed}), "last": "", "advisory": ""}
    if fixed:
        newest = max(fixed, key=lambda r: r.get("release_date") or "9999")
        out.update(state="fixed", last=(newest.get("release_date") or "9999-12-31")[:10], advisory=newest.get("advisory") or "")
    if "Under investigation" in states:
        out["state"] = "investigating"
    elif states - {"Not affected"}:  # any other word means there is something without a fix
        out.update(state="open", packages=sorted({name(s) for s in said if s.get("fix_state") != "Not affected"}))
    elif states and not fixed:
        out["state"] = "not-affected"
    return out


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

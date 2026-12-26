/* search.js: search over data/search.json, without a server.

   Every word must stand in the row: its id, name, tags or text, a hit in
   the id or the name counts most. Then the kind decides (a finding before
   a CVE, a product, a name, a technique, a day and a source), and a row
   that is new, critical or exploited rises a little. When no row has all
   words, the rows with the most of them come back, one wrong letter in a
   long word allowed, and the result carries `near`.
*/

(function () {
  'use strict';

  /** Normalize text for indexing/matching. Lowercase + collapse separators. */
  function norm(s) {
    return (s || '').toLowerCase().replace(/[ \s]+/g, ' ').trim();
  }

  /** Split a query into tokens. CVE ids stay intact, a half typed one too; everything else splits on whitespace + punctuation. */
  function tokens(q) {
    const out = [];
    const cveRe = /cve-\d{4}(?:-\d{0,7})?/gi;
    let s = q;
    let m;
    while ((m = cveRe.exec(q)) !== null) {
      out.push(m[0].toLowerCase());
    }
    s = q.replace(cveRe, ' ').toLowerCase();
    s.split(/[^a-z0-9]+/).forEach((t) => {
      if (t && t.length >= 2) out.push(t);
    });
    return out;
  }

  const KIND = { entry: 70, technique: 20, day: 10, source: -60 };
  const TYPE = { cve: 55, product: 50, actor: 45, campaign: 45, malware: 45 };

  /** The row, normalized once per page load. */
  function prep(e) {
    if (!e._n) {
      const title = norm(e.title);
      e._n = {
        id: norm(e.id), title: title, words: title.split(/[^a-z0-9]+/),
        tags: (e.tags || []).map(norm),
        more: norm((e.hint || '') + ' ' + (e.text || '')),
      };
    }
    return e._n;
  }

  /** Score one row against one word. 0 is no match. */
  function scoreEntry(entry, token) {
    const n = prep(entry);
    let score = 0;
    if (n.id === token) score += 150;
    else if (n.id.startsWith(token)) score += 40;
    else if (n.id.includes(token)) score += 25;

    if (n.title === token) score += 80;
    else if (n.title.startsWith(token)) score += 40;
    else if (n.words.some((w) => w.startsWith(token))) score += 25;
    else if (n.title.includes(token)) score += 10;

    if (n.tags.includes(token)) score += 12;
    else if (n.tags.some((t) => t.startsWith(token))) score += 6;
    if (n.more.includes(token)) score += 4;
    return score;
  }

  /** One wrong, missing, extra or swapped letter between two words. */
  function oneOff(a, b) {
    if (Math.abs(a.length - b.length) > 1) return false;
    let i = 0;
    while (i < a.length && a[i] === b[i]) i++;
    let j = 0;
    while (j < a.length - i && j < b.length - i && a[a.length - 1 - j] === b[b.length - 1 - j]) j++;
    const x = a.slice(i, a.length - j), y = b.slice(i, b.length - j);
    return (x.length <= 1 && y.length <= 1) || (x.length === 2 && x[0] === y[1] && x[1] === y[0]);
  }

  function bonus(entry, since) {
    const kind = entry.kind === 'entity' ? (TYPE[(entry.tags || [])[0]] || 35) : (KIND[entry.kind] || 0);
    return kind + ((entry.at || '') >= since ? 12 : 0) + (entry.hot ? 12 : 0);
  }

  /** Run a query against an index. */
  function query(index, q, opts) {
    const limit = (opts || {}).limit || 50;
    const toks = tokens(q || '');
    if (!toks.length) return [];
    const since = new Date(Date.now() - 30 * 864e5).toISOString().slice(0, 10);

    function run(near) {
      const out = [];
      for (const entry of index) {
        let total = 0, hits = 0;
        for (const t of toks) {
          let s = scoreEntry(entry, t);
          if (!s && near && t.length >= 6 && prep(entry).words.some((w) => w.length >= 5 && oneOff(w, t))) s = 20;
          if (s) { hits++; total += s; } else if (!near) break;
        }
        if (near ? hits && hits * 2 >= toks.length : hits === toks.length) {
          out.push({ entry, hits, score: total + bonus(entry, since) });
        }
      }
      out.sort((a, b) => b.hits - a.hits || b.score - a.score
        || (b.entry.at || '').localeCompare(a.entry.at || '') || a.entry.title.localeCompare(b.entry.title));
      return out.slice(0, limit).map((r) => r.entry);
    }

    const exact = run(false);
    if (exact.length) return exact;
    const near = run(true);
    near.near = true;
    return near;
  }

  /** Highlight all token occurrences in text with <mark> tags. Plain-text in, HTML out.
   *  One pass over the RAW text with a single alternation (longest token
   *  first), escaping each piece as it is emitted: a token can never match
   *  inside markup a previous token inserted, or inside an HTML entity. */
  function highlight(text, q) {
    const raw = String(text == null ? '' : text);
    if (!q) return escapeHtml(raw);
    const toks = tokens(q).filter((t) => t.length >= 2);
    if (!toks.length) return escapeHtml(raw);
    toks.sort((a, b) => b.length - a.length);
    const re = new RegExp(toks.map(escapeRegex).join('|'), 'gi');
    let out = '', last = 0, m;
    while ((m = re.exec(raw)) !== null) {
      if (!m[0]) { re.lastIndex++; continue; }
      out += escapeHtml(raw.slice(last, m.index)) + '<mark>' + escapeHtml(m[0]) + '</mark>';
      last = m.index + m[0].length;
    }
    return out + escapeHtml(raw.slice(last));
  }

  function escapeHtml(s) {
    return String(s)
      .replaceAll('&', '&amp;')
      .replaceAll('<', '&lt;')
      .replaceAll('>', '&gt;')
      .replaceAll('"', '&quot;')
      .replaceAll("'", '&#39;');
  }
  function escapeRegex(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }

  window.Search = { query, highlight, escapeHtml, tokens };
})();

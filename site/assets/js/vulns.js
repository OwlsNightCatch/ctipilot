/* /vulnerabilities/: filters the rows and loads the parts of data/vulns/.
 *
 * The page opens on HTML that site/cve_stream.py wrote: what was decided in
 * the last 7 days. This script does nothing until a filter, an address with a
 * filter or "Show more" asks for more. Then it reads data/vulns/index.json,
 * which names the parts and carries every word a row uses, and only the parts
 * the filter needs. rowNode() builds the elements of cve_stream.row_cells, a
 * row of `components.table`:
 * change both, site/browser_check.js compares them.
 *
 * When the search holds one CVE id that has a row, the facts of that CVE are
 * shown under the rows: every score with its vector, the KEV listing, the
 * addresses behind a claim, the products with their ranges. They stand in
 * parts of their own (index.facts_parts, data/vulns/facts/), and the part of
 * the CVE's day is loaded only then (every part of a day that was cut). A
 * row without a line says so, and a line that could not be read is never
 * shown as no line.
 *
 * The filters stand in the address (status, exploited, score, days, family,
 * q). Nothing is stored in the browser, no request leaves this site, and a
 * record's words only ever become text, never markup.
 */
(function () {
  'use strict';

  function ready(fn) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fn); else fn();
  }

  ready(function () {
    var box = document.querySelector('[data-vn-rows]');
    var list = box && box.querySelector('tbody');
    var form = document.querySelector('[data-vn-form]');
    if (!list || !form) return;
    var base = box.getAttribute('data-vn-base');
    var root = base.replace(/data\/vulns\/$/, '');
    var SIZE = +box.getAttribute('data-vn-size') || 50;
    var count = document.querySelector('[data-vn-count]');
    var empty = document.querySelector('[data-vn-empty]');
    var note = document.querySelector('[data-vn-note]');
    var more = document.querySelector('[data-vn-more]');
    var badge = document.querySelector('[data-filter-on]');
    var factsBox = document.querySelector('[data-vn-facts]');
    var chips = [].slice.call(form.querySelectorAll('[data-vn-status]'));
    var opened = { html: [].slice.call(list.childNodes), count: count.textContent, empty: empty.textContent };
    var SELECTS = ['days', 'exploited', 'score', 'family'];
    var DAYS = '7';
    var MANY = 60 * 1024 * 1024;  // of parts kept in memory at most, far above 90 days of today
    var SHOWN = 8;                // products, ranges or CPE names of one CVE before the rest folds

    var index = null, parts = {}, run = 0, shown = 0, found = [], status = '';
    var held = { key: '', lines: {}, unread: {} };  // the facts of one day, the last one asked for

    // ── the address ──────────────────────────────────────────────────
    function setSelect(name, value) {
      var s = form.elements[name];
      s.value = value;
      if (s.selectedIndex < 0) s.value = name === 'days' ? DAYS : '';
    }
    function readAddress() {
      var p = new URLSearchParams(location.search);
      form.elements.q.value = p.get('q') || '';
      status = chips.some(function (c) { return c.getAttribute('data-vn-status') === p.get('status'); }) ? p.get('status') : '';
      SELECTS.forEach(function (n) { setSelect(n, p.get(n) || (n === 'days' ? DAYS : '')); });
    }
    function writeAddress() {
      var p = new URLSearchParams(location.search);
      var put = function (k, v) { if (v) p.set(k, v); else p.delete(k); };
      put('q', form.elements.q.value.trim());
      put('status', status);
      SELECTS.forEach(function (n) { var v = form.elements[n].value; put(n, n === 'days' && v === DAYS ? '' : v); });
      var qs = p.toString();
      history.replaceState(history.state, '', location.pathname + (qs ? '?' + qs : '') + location.hash);
    }

    /** What the controls ask for. A search without a status looks at every
     *  row: decided ones of any day, the others in the chosen window. */
    function wanted() {
      var q = form.elements.q.value.trim();
      var w = { q: q, words: q.toLowerCase().split(/\s+/).filter(Boolean), days: form.elements.days.value,
        exploited: form.elements.exploited.value, score: form.elements.score.value, family: form.elements.family.value };
      w.status = status || (q ? 'all' : 'decided');
      w.wide = !status && !!q;
      w.plain = !q && !status && w.days === DAYS && !w.exploited && !w.score && !w.family;
      return w;
    }
    function firstDay(days) {
      if (days === 'all') return '';
      var d = new Date(index.today + 'T00:00:00Z');
      d.setUTCDate(d.getUTCDate() - (+days - 1));
      return d.toISOString().slice(0, 10);
    }

    // ── loading ──────────────────────────────────────────────────────
    function get(name) {
      // The address holds what was typed, so it does not go along as the referrer.
      return fetch(base + name, { credentials: 'omit', referrerPolicy: 'strict-origin' }).then(function (r) {
        if (!r.ok) throw new Error(name + ' ' + r.status);
        return r.json();
      });
    }
    function needed(w) {
      var first = firstDay(w.days);
      return index.parts.filter(function (p) {
        if (p.kind === 'decided') return w.status !== 'tracked';
        if (p.kind === 'on-file') return w.wide || w.days === 'all';  // also CVEs that an entry only names
        if (w.status !== 'tracked' && w.status !== 'all') return false;
        return p.kind === 'older' || p.day >= first;
      });
    }
    /** Loads what is missing, six files at a time, and calls `done` with the
     *  names that could not be loaded. */
    function load(files, mine, done) {
      var todo = files.filter(function (p) { return !parts[p.file]; }), lost = [], busy = 0;
      var held = Object.keys(parts).reduce(function (n, k) { return n + parts[k].bytes; }, 0);
      if (held > MANY) { parts = {}; todo = files.slice(); }
      if (todo.length) {
        var size = todo.reduce(function (n, p) { return n + p.bytes; }, 0);
        count.textContent = 'Loading ' + plural(todo.length, 'file') + (size > 1e6 ? ', ' + Math.round(size / 1e6) + ' MB' : '');
      }
      (function step() {
        if (mine !== run) return;
        if (!todo.length && !busy) { done(lost); return; }
        while (todo.length && busy < 6) {
          busy += 1;
          (function (p) {
            get(p.file).then(function (doc) { parts[p.file] = { rows: doc.rows, bytes: p.bytes }; }, function () { lost.push(p); })
              .then(function () { busy -= 1; step(); });
          })(todo.shift());
        }
      })();
    }

    // ── choosing ─────────────────────────────────────────────────────
    function matches(x, w, first) {
      if (w.status === 'decided' ? x.status === 'tracked' : w.status !== 'all' && x.status !== w.status) return false;
      if (first && x.day < first && !(w.wide && x.status !== 'tracked')) return false;
      var by = x.exploited ? x.exploited.by : [];
      if (w.exploited === 'poc') { if (!x.poc) return false; }
      else if (w.exploited && (w.exploited === 'any' ? !x.exploited : by.indexOf(w.exploited) < 0)) return false;
      if (w.score === 'none' ? x.score : w.score && !(x.score && x.score[0] >= +w.score)) return false;
      if (w.family && x.known !== w.family) return false;
      if (!w.words.length) return true;
      var text = [x.id, x.vendor, x.product, x.listed, x.title, x.entry && x.entry[1], (x.also || []).join(' ')].join(' ').toLowerCase();
      return w.words.every(function (t) { return text.indexOf(t) >= 0; });
    }
    /** Exploited first, then the newest, then the highest score (cve_stream.order). */
    function order(a, b) {
      return (b.exploited ? 1 : 0) - (a.exploited ? 1 : 0)
        || (a.day < b.day ? 1 : a.day > b.day ? -1 : 0)
        || (b.score ? b.score[0] : 0) - (a.score ? a.score[0] : 0)
        || (a.id < b.id ? -1 : a.id > b.id ? 1 : 0);
    }

    // ── one row (cve_stream.row_cells) ───────────────────────────────
    // Marks of direction, characters without a width and separators of lines: no word of a public record needs one.
    var MARKS = /[\u061c\u200b-\u200f\u2028\u2029\u202a-\u202e\u2066-\u2069\ufeff]/g;
    function clean(s) { return String(s).replace(MARKS, '').replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, ' ').replace(/\u2014/g, '-'); }
    function put(n, kids) {
      [].concat(kids === undefined ? [] : kids).forEach(function (k) {
        if (k !== null && k !== '') n.appendChild(typeof k === 'string' ? document.createTextNode(clean(k)) : k);
      });
      return n;
    }
    function el(tag, cls, kids) {
      var n = document.createElement(tag);
      if (cls) n.className = cls;
      return put(n, kids);
    }
    function link(href, text, out, cls) {
      var a = el('a', cls, text);
      a.href = href;
      if (out) { a.target = '_blank'; a.rel = 'noopener noreferrer'; }
      return a;
    }
    function words(map, keys) {
      var w = keys.map(function (k) { return map[k] || k; });
      return w.length > 1 ? w.slice(0, -1).join(', ') + ' and ' + w[w.length - 1] : w.join('');
    }
    function record(id) {
      return id.indexOf('GHSA-') === 0 ? 'https://github.com/advisories/' + id : 'https://www.cve.org/CVERecord?id=' + id;
    }
    function nameOf(x) {
      var v = String(x.vendor || '').split(/\s+/).filter(Boolean).join(' '), p = String(x.product || '').split(/\s+/).filter(Boolean).join(' ');
      return p.toLowerCase().indexOf(v.toLowerCase()) === 0 ? p : (v + ' ' + p).trim();
    }
    var MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
    /** components.time_tag of a day: "26 Dec 2026". */
    function dayTag(day) {
      var p = String(day).slice(0, 10).split('-'), t = el('time', '', p.length === 3 ? +p[2] + ' ' + MONTHS[+p[1] - 1] + ' ' + p[0] : String(day));
      t.setAttribute('datetime', String(day).slice(0, 10));
      return t;
    }
    /** components.cell: a value, and the small lines under it. */
    function cell(kids, cls, label, subs) {
      var td = document.createElement('td');
      td.setAttribute('role', 'cell');
      if (cls) td.className = cls;
      if (label) td.setAttribute('data-l', label);
      put(td, kids);
      (subs || []).forEach(function (k) { if ([].concat(k).some(Boolean)) td.appendChild(el('div', 'sub', k)); });
      return td;
    }
    /** cve_stream.record_line: who says what about a CVE without a page here. */
    function recordOf(x, W, S) {
      var kids = [], say = function (k) { if (kids.length) kids.push('. '); kids = kids.concat(k); };
      if (x.exploited) say([S.says + ' ' + words(W.says, x.exploited.by)].concat(x.exploited.since ? [', ' + S.since + ' ', dayTag(x.exploited.since)] : []));
      if (x.score) {
        var by = x.score[2], whose = by === 'cna' && x.id.indexOf('GHSA-') === 0 ? 'GitHub' : W.score[by] || by;
        say(S.score + ' ' + whose + (x.score[1] ? ', CVSS ' + x.score[1] : ''));
      }
      if (x.poc) say(S.poc + ' ' + words(W.poc, x.poc));
      if (x.src) say(S.src + ' ' + words(W.src, x.src));
      if (kids.length) kids.push('.');
      if (/^https?:\/\//.test(x.ref || '')) kids.push(kids.length ? ' ' : '', link(x.ref, S.advisory, true));
      return kids;
    }
    function rowNode(x) {
      var W = index.words, S = W.sentence;
      var head = [link(x.page ? root + 'entities/' + x.id + '/' : record(x.id), x.id, !x.page, 'id')];
      if (x.vendor || x.product) head.push(' ' + nameOf(x));
      if (x.more) head.push(' ', el('span', 'muted', S.more.replace('{}', x.more)));
      var title = String(x.title || '').split(/\s+/).filter(Boolean).join(' ');
      var used = x.exploited ? S[x.exploited.by.indexOf('kev') >= 0 ? 'kev' : 'exploited'] : '';
      var fix = x.fix ? W.fix[x.fix[0]] : null;
      var entry = function (e) { return link(root + 'entries/' + e[0] + '/', e[1]); };
      var why = [];
      if (x.entry) why.push(entry(x.entry));
      if (x.why) why.push(x.why);
      if (x.named_in) why.push([S.named + ' ', entry(x.named_in)]);
      if (x.back) why.push([S.back + ' ', dayTag(x.back)]);
      if (x.gone) why.push([S.gone + ' ', dayTag(x.gone)]);
      if (x.rule) why.push(S.by + ' ' + (Object.prototype.hasOwnProperty.call(W.rule, x.rule) ? W.rule[x.rule] : S.gone_rule));
      else if (x.status === 'tracked') why.push(S.none);
      var word = W.day[x.what], row = document.createElement('tr');
      row.setAttribute('role', 'row');
      row.setAttribute('data-id', x.id);
      return put(row, [
        cell(head, '', '', [title, x.page ? '' : recordOf(x, W, S)]),
        cell(used || (x.poc ? S.exploit : ''), used ? 'crit' : '', '', [used && x.poc ? S.exploit : '']),
        cell(fix ? (x.fix[1] ? S.fixed + ' ' + x.fix[1] : fix[0]) : x.no_action ? S.no_action : '', fix ? fix[1] : ''),
        cell(x.score ? x.score[0].toFixed(1) : '', 'num', x.score ? 'CVSS' : ''),
        cell([el('b', '', W.status[x.status])].concat(x.day ? [' ' + (word ? word + ' ' : ''), dayTag(x.day)] : []), 'said', '', why)
      ]);
    }

    // ── the facts of one CVE (index.facts_parts) ─────────────────────
    // Every value is text from a public record. It becomes a text node, and an
    // address a link only when it starts with http or https.
    function listOf(v) { return Array.isArray(v) ? v : []; }
    function mapOf(v) { return v && typeof v === 'object' && !Array.isArray(v) ? v : {}; }
    function said(v) { return typeof v === 'string' || typeof v === 'number' ? String(v).replace(MARKS, '') : ''; }
    function code(v) { return el('code', '', said(v)); }
    /** `text` with `kid` where {} stands. */
    function fill(text, kid) {
      var at = String(text).indexOf('{}');
      return at < 0 ? [String(text)] : [String(text).slice(0, at)].concat(kid, String(text).slice(at + 2));
    }
    function address(v) {
      var url = said(v);
      return /^https?:\/\//i.test(url) ? link(url, url, true) : url;
    }
    /** Each of `items` on a line of its own, the ones after SHOWN behind one line (components.closed_block). */
    function rowsOf(items, W) {
      var rows = items.map(function (k) { return el('div', '', k); });
      if (rows.length <= SHOWN + 1) return rows;
      return rows.slice(0, SHOWN).concat(el('details', '', [el('summary', '', fill(W.fold, number(rows.length - SHOWN)))].concat(rows.slice(SHOWN))));
    }
    function inline(items) {
      var out = [];
      items.forEach(function (k, i) { if (i) out.push(', '); out.push(k); });
      return out;
    }
    /** components.pairs: name and value, a pair without a value is left out. */
    function pairs(items) {
      var dl = el('dl', 'pairs');
      items.forEach(function (it) {
        var kids = [].concat(it[1]).filter(function (k) { return k !== null && k !== '' && k !== undefined; });
        if (kids.length) put(dl, [el('dt', '', it[0]), el('dd', '', kids)]);
      });
      return dl.childNodes.length ? dl : null;
    }
    function howMany(n) { return typeof n === 'number' && n > 0 && n === Math.floor(n) ? number(n) : ''; }
    function leftOut(n, W) { return howMany(n) ? [el('div', 'muted', fill(W.more, howMany(n)))] : []; }
    function rangeOf(r, W) {
      var from = r.introduced === '0' ? [W.first] : fill(W.from, code(r.introduced));
      var to = said(r.fixed) ? fill(W.fixed, code(r.fixed)) : said(r.last_affected) ? fill(W.last, code(r.last_affected)) : [W.open];
      return from.concat(' ', to, said(r.scheme) ? [' ('].concat(fill(W.scheme, said(r.scheme)), ')') : []);
    }
    function productOf(p, W) {
      var ranges = listOf(p.ranges).map(mapOf).filter(function (r) { return said(r.introduced); }).map(function (r) { return rangeOf(r, W); });
      var ids = [p.vendor_id, p.product_id].filter(said).map(code);
      var where = said(p.collection);
      return [el('p', '', el('b', '', nameOf({ vendor: said(p.vendor), product: said(p.product) }) || W.unnamed)), pairs([
        [W.ranges, rowsOf(ranges, W).concat(leftOut(p.ranges_cut, W))],
        [W.versions, inline(listOf(p.versions).filter(said).map(code)).concat(leftOut(p.versions_cut, W))],
        [W.fixed_in, inline(listOf(p.fixed_versions).filter(said).map(code))],
        [W.rest, said(p['default']) ? fill(W.record_word, said(p['default'])) : []],
        [W.stated, p.ranges_complete === true ? W.complete : W.incomplete],
        [W.package, said(p['package']) ? code(p['package']) : []],
        [W.purl, said(p.purl) ? code(p.purl) : []],
        [W.collection, where ? address(where) : []],
        [W.cpe, rowsOf(listOf(p.cpe).filter(said).map(code), W).concat(leftOut(p.cpe_cut, W))],
        [W.ids, inline(ids)]
      ])];
    }
    /** What a facts line says, as the nodes of the block. */
    function factsOf(x, line, W) {
      var top = [], kev = mapOf(line.kev), links = mapOf(line.links), unstated = listOf(line.unstated);
      listOf(line.cvss).forEach(function (s) {
        s = mapOf(s);
        var by = said(s.by), whose = by === 'cna' && x.id.indexOf('GHSA-') === 0 ? 'GitHub' : Object.prototype.hasOwnProperty.call(W.who, by) ? W.who[by] : by;
        var words = [typeof s.score === 'number' ? s.score.toFixed(1) : said(s.score), said(s.version) && 'CVSS ' + said(s.version), said(s.severity), whose && W.by + ' ' + whose];
        top.push([W.score, [words.filter(Boolean).join(', ')].concat(said(s.vector) ? el('div', '', code(s.vector)) : [])]);
      });
      if (unstated.indexOf('cvss') >= 0) top.push([W.score, W.no_score]);
      if (line.kev) {
        top.push([W.kev, said(kev.added) ? fill(W.added, dayTag(said(kev.added))) : W.listed]);
        top.push([W.due, said(kev.due) ? dayTag(said(kev.due)) : []]);
        top.push([W.ransomware, said(kev.ransomware) ? fill(W.own_word, said(kev.ransomware)) : []]);
      }
      top.push([W.kev_link, rowsOf(listOf(links.kev).filter(said).map(address), W)]);
      top.push([W.ref, rowsOf(listOf(links.ref).filter(said).map(address), W)]);
      var out = [pairs(top)], products = listOf(line.affected).map(mapOf);
      var head = [el('b', '', W.products + (products.length ? ', ' + number(products.length) : ''))];
      if (!products.length || unstated.indexOf('affected') >= 0) head.push(' ', W.no_products);
      if (howMany(line.cut)) head = head.concat(' ', fill(W.cut, howMany(line.cut)));
      out.push(el('p', '', head));
      var blocks = products.map(function (p) { return productOf(p, W); });
      blocks.slice(0, SHOWN).forEach(function (b) { out = out.concat(b); });
      if (blocks.length > SHOWN) {
        var rest = el('details', 'more-text', el('summary', '', fill(W.more_products, number(blocks.length - SHOWN))));
        blocks.slice(SHOWN).forEach(function (b) { put(rest, b); });
        out.push(rest);
      }
      return out;
    }
    /** The facts of the CVE whose id was entered, under its row. Their part is loaded here and nowhere else. */
    function showFacts(id, mine) {
      if (!factsBox) return;
      var W = index && index.words.facts;
      var x = id && W ? found.filter(function (r) { return r.id === id || (r.also || []).indexOf(id) >= 0; })[0] : null;
      factsBox.textContent = '';
      factsBox.hidden = !x;
      if (!x) return;
      var head = [el('h3', '', fill(W.title, x.id)), el('p', 'muted', W.label)];
      var show = function (line, lost) {
        if (mine !== run) return;
        var none = [W.none + ' '].concat(index.facts_since ? fill(W.since, dayTag(index.facts_since)) : W.never, ' ' + W.nothing);
        // A line that is on file and could not be read is not "no facts".
        var broken = held.unread[x.id] === true && W.unread || spoiled && W.damaged;
        factsBox.textContent = '';
        put(factsBox, head.concat(lost ? [el('p', 'warn', W.lost), el('p', 'btns', button(W.again, function () { showFacts(id, mine); }))]
          : line ? factsOf(x, mapOf(line), W) : broken ? el('p', 'warn', broken + ' ' + W.nothing) : el('p', '', none)));
      };
      // The file of a CVE follows from its day of publication: the day, or the month of a CVE from before the rows.
      var pub = said(x.pub), old = pub < said(mapOf(index.coverage).rows_from), key = old ? pub.slice(0, 7) : pub;
      var files = pub ? listOf(index.facts_parts).filter(function (p) { return p.kind === (old ? 'older' : 'day') && p.pub === key; }) : [];
      var name = files.map(function (p) { return p.file; }).join(' ');
      var spoiled = files.some(function (p) { return p.damaged === true; });
      if (!files.length) { held = { key: '', lines: {}, unread: {} }; show(null); return; }
      if (held.key === name) { show(held.lines[x.id]); return; }
      put(factsBox, head.concat(el('p', 'muted', W.loading)));
      Promise.all(files.map(function (p) { return get(p.file); })).then(function (docs) {
        var lines = Object.create(null), unread = Object.create(null);
        docs.forEach(function (doc) {
          listOf(mapOf(doc).lines).forEach(function (l) { if (mapOf(l).id) lines[said(l.id)] = l; });
          listOf(mapOf(doc).unread).forEach(function (i) { if (said(i)) unread[said(i)] = true; });
        });
        held = { key: name, lines: lines, unread: unread };
        show(lines[x.id]);
      }, function () { show(null, true); });
    }

    // ── the list ─────────────────────────────────────────────────────
    function number(n) { return String(n).replace(/\B(?=(\d{3})+$)/g, ','); }
    function plural(n, one) { return number(n) + ' ' + one + (n === 1 ? '' : 's'); }
    function button(text, fn) {
      var b = el('button', 'btn', text);
      b.type = 'button';
      b.addEventListener('click', fn);
      return b;
    }
    function say(kids) {
      note.textContent = '';
      kids.forEach(function (k) { note.appendChild(k); });
      note.hidden = !kids.length;
    }
    function showMore() {
      var some = document.createDocumentFragment(), from = shown;
      found.slice(from, from + SIZE).forEach(function (x) { some.appendChild(rowNode(x)); });
      shown = Math.min(found.length, from + SIZE);
      var firstNew = some.firstChild;
      list.appendChild(some);
      foot();
      return firstNew;
    }
    function foot() {
      var left = found.length - shown;
      more.hidden = left <= 0;
      more.textContent = 'Show ' + number(Math.min(SIZE, left)) + ' more of ' + number(left);
    }
    function span(w) {
      var days = w.days === 'all' ? '' : w.days === '1' ? 'in the last day' : 'in the last ' + w.days + ' days';
      if (w.wide) return w.days === 'all' ? '' : '. Searched: the decisions of all time and the public records of ' + days.replace('in ', '') + '.';
      return days && ' ' + ({ tracked: 'published or changed', all: 'decided, published or changed' }[w.status] || 'decided') + ' ' + days;
    }
    function draw(w, lost) {
      var seen = {}, first = firstDay(w.days);
      found = [];
      needed(w).forEach(function (p) {
        ((parts[p.file] || {}).rows || []).forEach(function (x) {
          if (seen[x.id]) return;
          seen[x.id] = true;
          if (matches(x, w, first)) found.push(x);
        });
      });
      found.sort(order);
      list.textContent = '';
      box.hidden = !found.length;
      shown = 0;
      showMore();
      count.textContent = plural(found.length, 'CVE') + span(w);
      var kids = [], id = /^(CVE-\d{4}-\d{4,}|GHSA(-[0-9a-z]{4}){3})$/i.test(w.q) ? w.q.replace(/^cve/i, 'CVE').replace(/^ghsa/i, 'GHSA') : '';
      var none = !found.length;
      empty.hidden = !none;
      if (none) {
        empty.textContent = id ? id + ' has no row in what was searched. That is not an all-clear.' : 'No CVE matches these filters.';
        if (id) kids.push(link(record(id), 'Open the public record', true));
        kids.push(button('Clear filters', clear));
      }
      // A search over tracked rows covers a window. Say so, and offer the rest.
      if (w.wide && w.days !== 'all') {
        var rest = needed({ status: 'all', days: 'all', wide: true }).filter(function (p) { return !parts[p.file]; });
        var size = rest.reduce(function (n, p) { return n + p.bytes; }, 0);
        kids.push(button('Search all ' + index.days + ' days' + (size > 1e6 ? ' (' + Math.round(size / 1e6) + ' MB)' : ''), function () { setSelect('days', 'all'); change(); }));
      }
      if (lost.length) {
        kids.unshift(el('p', 'warn', plural(lost.length, 'file') + ' could not be loaded, so rows are missing here.'), button('Try again', function () { apply(); }));
      } else if (needed(w).some(function (p) { return p.damaged; })) {
        kids.unshift(el('p', 'warn', 'A file of these days is damaged, so rows are missing here.'));
      }
      say(kids);
      showFacts(id, run);
    }
    function reset() {
      list.textContent = '';
      opened.html.forEach(function (n) { list.appendChild(n); });
      count.textContent = opened.count;
      empty.textContent = opened.empty;
      empty.hidden = opened.html.length > 0;
      box.hidden = !opened.html.length;
      say([]);
      if (factsBox) { factsBox.hidden = true; factsBox.textContent = ''; }
      // Rows beyond the ones in the HTML come from the data.
      more.hidden = +box.getAttribute('data-vn-all') <= opened.html.length;
      more.textContent = 'Show more';
      found = [];
      shown = 0;
    }
    function apply(then) {
      var w = wanted(), mine = (run += 1);
      chips.forEach(function (c) {
        var on = c.getAttribute('data-vn-status') === w.status;
        c.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      // The phone closes the panel: the word Filter says how many are on.
      var on = SELECTS.filter(function (n) { return form.elements[n].value !== (n === 'days' ? DAYS : ''); }).length + (status ? 1 : 0);
      if (badge) { badge.hidden = !on; badge.textContent = on || ''; }
      if (w.plain && !then) { reset(); return; }
      box.setAttribute('aria-busy', 'true');
      var fail = function () {
        if (mine !== run) return;
        box.removeAttribute('aria-busy');
        count.textContent = 'The rows could not be loaded.';
        say([el('p', 'warn', 'Check your connection. The rows below are the ones this page came with, not filtered.'), button('Try again', function () { apply(then); })]);
      };
      (index ? Promise.resolve(index) : get('index.json')).then(function (doc) {
        if (mine !== run) return;
        index = doc;
        load(needed(w), mine, function (lost) {
          if (lost.length && lost.length === needed(w).length) { fail(); return; }
          box.removeAttribute('aria-busy');
          draw(w, lost);
          if (then) then();
        });
      }).catch(fail);
    }
    function change() { writeAddress(); apply(); }
    function clear() {
      form.elements.q.value = '';
      status = '';
      SELECTS.forEach(function (n) { setSelect(n, n === 'days' ? DAYS : ''); });
      change();
      form.elements.q.focus();
    }

    // ── wiring ───────────────────────────────────────────────────────
    // What is counted: that a filter was used, never its value or a word.
    var typed = false;
    function countTyped() {
      if (typed || !window.siteEvent) return;
      typed = true;
      window.siteEvent('filter', { filter: 'text' });
    }
    function countChoice() { if (window.siteEvent) window.siteEvent('filter', { filter: 'list' }); }
    var timer = 0;
    form.addEventListener('submit', function (e) { e.preventDefault(); clearTimeout(timer); change(); });
    form.elements.q.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(function () { change(); countTyped(); }, 250); });
    SELECTS.forEach(function (n) { form.elements[n].addEventListener('change', function () { change(); countChoice(); }); });
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        var v = c.getAttribute('data-vn-status');
        status = v === 'decided' && !form.elements.q.value.trim() ? '' : v;
        change();
        countChoice();
      });
    });
    more.addEventListener('click', function () {
      var go = function (node) { var a = node && node.querySelector('a'); if (a) a.focus({ preventScroll: true }); };
      if (found.length) { go(showMore()); return; }
      var at = opened.html.length;
      apply(function () { while (shown < at + 1 && shown < found.length) showMore(); go(list.children[at]); });
    });
    window.addEventListener('popstate', function () { readAddress(); apply(); });

    readAddress();
    apply();
  });
})();

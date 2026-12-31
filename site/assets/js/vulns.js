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
    var chips = [].slice.call(form.querySelectorAll('[data-vn-status]'));
    var opened = { html: [].slice.call(list.childNodes), count: count.textContent, empty: empty.textContent };
    var SELECTS = ['days', 'exploited', 'score', 'family'];
    var DAYS = '7';
    var MANY = 60 * 1024 * 1024;  // of parts kept in memory at most, far above 90 days of today

    var index = null, parts = {}, run = 0, shown = 0, found = [], status = '';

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
    function clean(s) { return String(s).replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, ' ').replace(/\u2014/g, '-'); }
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
    }
    function reset() {
      list.textContent = '';
      opened.html.forEach(function (n) { list.appendChild(n); });
      count.textContent = opened.count;
      empty.textContent = opened.empty;
      empty.hidden = opened.html.length > 0;
      box.hidden = !opened.html.length;
      say([]);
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

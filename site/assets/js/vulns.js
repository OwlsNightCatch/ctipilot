/* /vulnerabilities/: filters the rows and loads the parts of data/vulns/.
 *
 * The page opens on HTML that site/cve_stream.py wrote: what was decided in
 * the last 7 days. This script does nothing until a filter, an address with a
 * filter or "Show more" asks for more. Then it reads data/vulns/index.json,
 * which names the parts and carries every word a row uses, and only the parts
 * the filter needs. rowNode() builds the elements of cve_stream.row_html:
 * change both, site/browser_check.js compares them.
 *
 * The filters stand in the address (status, exploited, score, days, family,
 * q). Nothing is stored in the browser, no request leaves this site, and a
 * record's words only ever become text, never markup.
 *
 * The same file runs on the stubs of /cves/ and /stream/ (data-moved): a meta
 * refresh loses the query and the fragment, this script takes both along.
 */
(function () {
  'use strict';

  // ── the two old addresses ──────────────────────────────────────────
  var self = document.currentScript;
  var moved = self && self.getAttribute('data-moved');
  if (moved) {
    var old = new URLSearchParams(location.search), next = new URLSearchParams();
    old.forEach(function (v, k) { if (k !== 'state' && k !== 'exploited') next.set(k, v); });
    var state = old.get('state');
    if (/^(entry|lead|dropped)$/.test(state || '')) next.set('status', state);
    else if (state) next.set('status', 'all');
    if (old.get('exploited')) next.set('exploited', old.get('exploited') === '1' ? 'any' : old.get('exploited'));
    // The old list had no window, so its filters mean every day.
    if ((state || old.get('exploited')) && !next.has('days')) next.set('days', 'all');
    var qs = next.toString();
    location.replace(new URL('../' + moved, location.href).pathname + (qs ? '?' + qs : '') + location.hash);
    return;
  }

  function ready(fn) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fn); else fn();
  }

  ready(function () {
    var list = document.querySelector('[data-vn-rows]');
    var form = document.querySelector('[data-vn-form]');
    if (!list || !form) return;
    var base = list.getAttribute('data-vn-base');
    var root = base.replace(/data\/vulns\/$/, '');
    var SIZE = +list.getAttribute('data-vn-size') || 50;
    var count = document.querySelector('[data-vn-count]');
    var empty = document.querySelector('[data-vn-empty]');
    var note = document.querySelector('[data-vn-note]');
    var more = document.querySelector('[data-vn-more]');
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
      return fetch(base + name, { credentials: 'omit' }).then(function (r) {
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
      var text = [x.id, x.vendor, x.product, x.title, x.entry && x.entry[1], (x.also || []).join(' ')].join(' ').toLowerCase();
      return w.words.every(function (t) { return text.indexOf(t) >= 0; });
    }
    /** Exploited first, then the newest, then the highest score (cve_stream.order). */
    function order(a, b) {
      return (b.exploited ? 1 : 0) - (a.exploited ? 1 : 0)
        || (a.day < b.day ? 1 : a.day > b.day ? -1 : 0)
        || (b.score ? b.score[0] : 0) - (a.score ? a.score[0] : 0)
        || (a.id < b.id ? -1 : a.id > b.id ? 1 : 0);
    }

    // ── one row (cve_stream.row_html) ────────────────────────────────
    function clean(s) { return String(s).replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, ' ').replace(/\u2014/g, '-'); }
    function el(tag, cls, kids) {
      var n = document.createElement(tag);
      if (cls) n.className = cls;
      [].concat(kids === undefined ? [] : kids).forEach(function (k) {
        if (k !== null && k !== '') n.appendChild(typeof k === 'string' ? document.createTextNode(clean(k)) : k);
      });
      return n;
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
    function scoreOf(x, W) {
      var by = x.score[2], whose = by === 'cna' && x.id.indexOf('GHSA-') === 0 ? 'GitHub' : W.score[by] || by;
      var said = [x.score[1] ? 'CVSS ' + x.score[1] : '', whose].filter(Boolean).join(', ');
      return x.score[0].toFixed(1) + (said ? ' (' + said + ')' : '');
    }
    function rowNode(x) {
      var W = index.words, S = W.sentence, kids;
      var head = [link(x.page ? root + 'entities/' + x.id + '/' : record(x.id), x.id, !x.page, 'fx--cve')];
      if (x.vendor || x.product) head.push(' ' + nameOf(x));
      if (x.more) head.push(' ', el('span', 'muted', S.more.replace('{}', x.more)));
      var what = el('div', 'st-what', el('h3', 'row-t', head));
      var title = String(x.title || '').split(/\s+/).filter(Boolean).join(' ');
      if (title) what.appendChild(el('p', 'row-s', x.src ? el('q', '', title) : title));

      kids = [];
      if (x.exploited) kids.push(el('span', 'fx--bad', S.exploited + ' ' + words(W.says, x.exploited.by) + (x.exploited.since ? ', ' + S.since + ' ' + x.exploited.since : '')));
      kids.push(x.score ? el('span', 'vn-n', scoreOf(x, W)) : el('span', '', S.no_score));
      if (x.poc) kids.push(el('span', '', S.poc + ' ' + words(W.poc, x.poc)));
      if (x.no_action) kids.push(el('span', '', S.no_action));
      if (x.gone) kids.push(el('span', '', S.gone + ' ' + x.gone));
      what.appendChild(el('p', 'fx-line', kids));

      kids = [];
      if (x.src) kids.push(S.src + ' ' + words(W.src, x.src) + '.');
      if (/^https?:\/\//.test(x.ref || '')) kids.push(kids.length ? ' ' : '', link(x.ref, S.advisory, true));
      if (kids.length) what.appendChild(el('p', 'st-why', kids));

      var entry = function (e) { return link(root + 'entries/' + e[0] + '/', e[1]); };
      var right = [el('b', '', [W.status[x.status], x.day ? ' ' : '', x.day ? el('time', '', W.day[x.what] + ' ' + x.day) : ''])];
      if (x.entry) right.push(entry(x.entry));
      if (x.why) right.push(el('span', '', x.why));
      if (x.named_in) right.push(el('span', '', [S.named + ' ', entry(x.named_in)]));
      if (x.back) right.push(el('span', '', S.back + ' ' + x.back));
      if (x.rule) right.push(el('span', '', S.by + ': ' + (W.rule[x.rule] || x.rule)));
      else if (x.status === 'tracked') right.push(el('span', '', S.none));
      var row = el('article', 'row st-row vn-row', [what, el('div', 'st-out vn-out--' + x.status, right)]);
      row.setAttribute('data-id', x.id);
      return row;
    }

    // ── the list ─────────────────────────────────────────────────────
    function number(n) { return String(n).replace(/\B(?=(\d{3})+$)/g, ','); }
    function plural(n, one) { return number(n) + ' ' + one + (n === 1 ? '' : 's'); }
    function button(text, fn) {
      var b = el('button', 'chip', text);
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
      if (w.wide) return w.days === 'all' ? '' : ', decided at any time or tracked ' + days;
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
        kids.unshift(el('p', 'st-warn', plural(lost.length, 'file') + ' could not be loaded, so rows are missing here.'), button('Try again', function () { apply(); }));
      } else if (needed(w).some(function (p) { return p.damaged; })) {
        kids.unshift(el('p', 'st-warn', 'A file of these days is damaged, so rows are missing here.'));
      }
      say(kids);
    }
    function reset() {
      list.textContent = '';
      opened.html.forEach(function (n) { list.appendChild(n); });
      count.textContent = opened.count;
      empty.textContent = opened.empty;
      empty.hidden = opened.html.length > 0;
      say([]);
      // Rows beyond the ones in the HTML come from the data.
      more.hidden = +list.getAttribute('data-vn-all') <= opened.html.length;
      more.textContent = 'Show more';
      found = [];
      shown = 0;
    }
    function apply(then) {
      var w = wanted(), mine = (run += 1);
      chips.forEach(function (c) {
        var on = c.getAttribute('data-vn-status') === w.status;
        c.classList.toggle('active', on);
        c.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      if (w.plain && !then) { reset(); return; }
      list.setAttribute('aria-busy', 'true');
      var fail = function () {
        if (mine !== run) return;
        list.removeAttribute('aria-busy');
        count.textContent = 'The rows could not be loaded.';
        say([el('p', 'st-warn', 'Check your connection. The rows below are the ones this page came with, not filtered.'), button('Try again', function () { apply(then); })]);
      };
      (index ? Promise.resolve(index) : get('index.json')).then(function (doc) {
        if (mine !== run) return;
        index = doc;
        load(needed(w), mine, function (lost) {
          if (lost.length && lost.length === needed(w).length) { fail(); return; }
          list.removeAttribute('aria-busy');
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
    var timer = 0;
    form.addEventListener('submit', function (e) { e.preventDefault(); clearTimeout(timer); change(); });
    form.elements.q.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(change, 250); });
    SELECTS.forEach(function (n) { form.elements[n].addEventListener('change', change); });
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        var v = c.getAttribute('data-vn-status');
        status = v === 'decided' && !form.elements.q.value.trim() ? '' : v;
        change();
      });
    });
    more.addEventListener('click', function () {
      var go = function (node) { var a = node && node.querySelector('a'); if (a) a.focus({ preventScroll: true }); };
      if (found.length) { go(showMore()); return; }
      var at = opened.html.length;
      apply(function () { while (shown < at + 1 && shown < found.length) showMore(); go(list.children[at]); });
    });
    window.addEventListener('popstate', function () { readAddress(); apply(); });

    /* A link to a closed block opens it. */
    function openTarget() {
      var id = '';
      try { id = decodeURIComponent(location.hash.slice(1)); } catch (e) { return; }
      var at = id && document.getElementById(id), fold = at && at.closest('details');
      if (fold) { fold.open = true; fold.scrollIntoView(); }
    }
    window.addEventListener('hashchange', openTarget);
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]');
      if (a && a.hash === location.hash) openTarget();  // no hashchange comes for the same fragment
    });

    readAddress();
    apply();
    openTarget();
  });
})();

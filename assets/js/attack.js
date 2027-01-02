/* attack.js: what the /attack/ page does beyond being read.
 *
 * The build writes the whole matrix (one row for each tactic, a cell for each
 * technique with its number of findings) and one closed block for each
 * technique. This script
 *   - switches the numbers between the last 30 days and all findings,
 *   - opens a technique in a dialog, so the reader keeps the place,
 *   - compares up to eight names from data/attack.json: the matrix then shows
 *     the techniques they use, and each cell says by which of them,
 *   - saves that selection as an ATT&CK Navigator layer.
 *
 * Without it the numbers of the last 30 days, the links and the blocks of all
 * techniques still work.
 */
(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', init);

  function sitePrefix() {
    var m = document.querySelector('meta[name="cti-site-prefix"]');
    return (m && m.getAttribute('content')) || '';
  }
  function esc(s) {
    return String(s == null ? '' : s)
      .replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
      .replaceAll('"', '&quot;').replaceAll("'", '&#39;');
  }
  function find(q) { return document.querySelector(q); }
  function each(q, fn) { document.querySelectorAll(q).forEach(fn); }

  var MAX = 8, STEPS = [1, 2, 8, 32, 128];
  var data = null, byKey = Object.create(null);   // an address can ask for "constructor"
  var selected = [];        // keys in the order they were picked, their place is their number
  var mode = 'any';         // any | overlap | all
  var span = 'n';           // n (last 30 days) | all: which number a cell shows
  var cells = [];           // {el, li, tid, subs}

  function init() {
    var island = document.getElementById('attack-config');
    if (!island) return;
    var cfg = JSON.parse(island.textContent);
    MAX = cfg.max_selection;
    STEPS = cfg.steps;
    each('.tech', function (el) {
      cells.push({ el: el, li: el.parentElement, tid: el.dataset.tid, subs: (el.dataset.subs || '').split(',').filter(Boolean) });
    });
    wireSpan();
    wireSheet();
    fetch(sitePrefix() + cfg.data_url, { credentials: 'omit' })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then(function (payload) {
        data = payload;
        data.entities.forEach(function (e) { byKey[e.key] = e; });
        wireCompare();
        restore();
      })
      .catch(function () {
        var box = find('[data-attack-compare]');
        box.querySelector('[data-picker]').hidden = true;
        box.hidden = false;
        say('The names to compare could not be loaded. Reload the page to try again.');
      });
  }

  function say(text) { find('[data-atk-status]').textContent = text; }

  // ── the matrix: which cells stand there and what they say ──────────
  function press(attr, value) {
    each('[' + attr + ']', function (b) { b.setAttribute('aria-pressed', String(b.getAttribute(attr) === value)); });
  }

  /* The one answer to "what does the matrix show": each technique that passes
     the mode, with the picked names that use it or one of its sub-techniques.
     The line of text and the saved layer read it too. A technique of several
     tactics is one technique in several cells. */
  function passing() {
    var least = mode === 'all' ? selected.length : mode === 'overlap' ? Math.min(2, selected.length) : 1, out = {};
    cells.forEach(function (c) {
      if (out[c.tid]) return;
      var by = selected.filter(function (k) {
        var own = byKey[k].techniques;
        return [c.tid].concat(c.subs).some(function (t) { return own[t]; });
      });
      if (by.length && by.length >= least) out[c.tid] = { subs: c.subs, by: by };
    });
    return out;
  }

  /** The main techniques of a name, as the cells count them: a sub-technique counts into its main one. */
  function mains(e) {
    var out = {};
    Object.keys(e.techniques).forEach(function (t) { out[(data.techniques[t] || {}).parent || t] = 1; });
    return Object.keys(out).length;
  }

  function paint() {
    var hits = selected.length ? passing() : null;
    cells.forEach(function (c) {
      var n = Number(c.el.getAttribute('data-' + span)), hit = hits && hits[c.tid];
      var step = hits ? (hit ? 1 : 0) : STEPS.filter(function (x) { return n >= x; }).length;
      c.el.className = 'tech heat-' + step;
      c.li.hidden = hits ? !hit : !n;
      c.el.querySelector('b .sr').textContent = hits ? 'Names: ' : 'Findings: ';
      c.el.querySelector('[data-hits]').textContent = hits
        ? (hit ? hit.by.map(function (k) { return selected.indexOf(k) + 1; }).join(' ') : '') : n;
    });
    each('[data-tactic]', function (sec) {
      var shown = sec.querySelectorAll('.matrix > li:not([hidden])').length;
      sec.querySelector('[data-seen]').textContent = shown;
      var rest = sec.querySelectorAll('.matrix > li').length - shown;
      sec.querySelector('[data-earlier]').textContent = !hits && rest ? ', ' + rest + ' more seen earlier' : '';
      sec.hidden = !!hits && !shown;
      sec.querySelector('[data-none]').hidden = shown > 0;
      var never = sec.querySelector('details');
      if (never) never.hidden = !!hits;
    });
    find('[data-atk-legend]').hidden = !!hits;
    find('[data-atk-span]').hidden = !!hits;
    find('[data-atk-modes]').hidden = selected.length < 2;
    find('[data-atk-actions]').hidden = !hits;
    if (data) say(hits ? words(Object.keys(hits).length) : '');
    keepAddress();
  }

  function modeWords() {
    var n = selected.length;
    if (n === 1) return 'of ' + byKey[selected[0]].title;
    if (mode === 'all') return n === 2 ? 'that both names share' : 'that all ' + n + ' names share';
    if (mode === 'overlap') return n === 2 ? 'that both names share' : 'that two or more of the ' + n + ' names share';
    return 'of at least one of the ' + n + ' names';
  }
  function words(n) {
    return n + (n === 1 ? ' main technique ' : ' main techniques ') + modeWords() + '.'
      + (selected.length > 1 && n && mode !== 'all' ? ' The numbers in a cell say of which one.' : '');
  }

  function wireSpan() {
    each('[data-span]', function (b) {
      b.addEventListener('click', function () { span = b.dataset.span; press('data-span', span); paint(); });
    });
    if (new URLSearchParams(location.search).get('span') === 'all') { span = 'all'; press('data-span', span); }
    if (span === 'all') paint();
  }

  // ── a technique in a dialog ────────────────────────────────────────
  function wireSheet() {
    var sheet = null, body;
    document.addEventListener('click', function (ev) {
      var cell = ev.target.closest && ev.target.closest('a.tech');
      var row = cell && document.getElementById(cell.dataset.tid);
      if (!row || !window.siteDialog || ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
      ev.preventDefault();
      if (!sheet) {
        sheet = window.siteDialog('technique', '');
        body = document.createElement('div');
        body.className = 'body';
        sheet.appendChild(body);
        // A link to another technique in there closes the dialog and goes to its block.
        body.addEventListener('click', function (e) { if (e.target.closest('a[href^="#"]')) sheet.close(); });
        sheet.addEventListener('close', function () { if (sheet._from) sheet._from.focus(); });
      }
      sheet._from = cell;
      sheet.querySelector('#technique-h').textContent = row.querySelector('summary').textContent;
      body.innerHTML = row.querySelector('[data-about]').innerHTML;
      sheet.showModal();
      sheet.scrollTop = 0;
    });
  }

  // ── compare names ──────────────────────────────────────────────────
  function wireCompare() {
    var box = find('[data-attack-compare]'), pick;
    box.hidden = false;
    pick = window.sitePicker(box.querySelector('[data-picker]'), {
      none: 'No name with a technique fits. Try another spelling.',
      search: function (terms) {
        return data.entities.filter(function (e) {
          var hay = (e.title + ' ' + e.key).toLowerCase();
          return selected.indexOf(e.key) < 0 && terms.every(function (t) { return hay.indexOf(t) >= 0; });
        }).map(function (e) {
          var n = mains(e);
          return { id: e.key, name: e.type === 'cve' ? e.key : e.title, note: typeWord(e.type) + ', ' + n + (n === 1 ? ' main technique' : ' main techniques') };
        });
      },
      choose: function (key) {
        if (selected.length >= MAX) { say(full()); return; }
        selected.push(key);
        renderPicks();
        paint();
        pick.focus();
      }
    });
    each('[data-atk-mode]', function (b) {
      b.addEventListener('click', function () { mode = b.dataset.atkMode; press('data-atk-mode', mode); paint(); });
    });
    find('[data-atk-clear]').addEventListener('click', function () { selected = []; renderPicks(); paint(); pick.focus(); });
    find('[data-atk-export]').addEventListener('click', save);
    box.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-remove]');
      if (!b) return;
      selected = selected.filter(function (k) { return k !== b.dataset.remove; });
      renderPicks();
      paint();
      pick.focus();
    });
  }
  function typeWord(t) { return t === 'cve' ? 'CVE' : t.charAt(0).toUpperCase() + t.slice(1).replace(/-/g, ' '); }
  function full() { return 'You can compare ' + MAX + ' names at most. Remove one to add another.'; }

  function renderPicks() {
    var list = find('[data-attack-compare] [data-picks]');
    list.hidden = !selected.length;
    list.innerHTML = selected.map(function (k, i) {
      var name = esc(byKey[k].type === 'cve' ? k : byKey[k].title);
      return '<li class="pick"><b>' + (i + 1) + '</b> <a href="' + sitePrefix() + 'entities/' + encodeURIComponent(k) + '/">' + name + '</a>'
        + '<button class="icon i-close" type="button" data-remove="' + esc(k) + '" aria-label="Remove ' + name + '"></button></li>';
    }).join('');
  }

  // ── the address holds the view ─────────────────────────────────────
  function keepAddress() {
    if (!data) return;
    var p = new URLSearchParams(location.search);
    function set(k, v) { if (v) p.set(k, v); else p.delete(k); }
    set('sel', selected.join(','));
    set('mode', mode !== 'any' && mode);
    set('span', span === 'all' && 'all');
    var qs = p.toString();
    history.replaceState(history.state, '', location.pathname + (qs ? '?' + qs : '') + location.hash);
  }
  function restore() {
    var p = new URLSearchParams(location.search), m = p.get('mode'), wanted = [];
    if (m === 'overlap' || m === 'all') { mode = m; press('data-atk-mode', m); }
    (p.get('sel') || '').split(',').forEach(function (k) { if (byKey[k] && wanted.indexOf(k) < 0) wanted.push(k); });
    selected = wanted.slice(0, MAX);
    renderPicks();
    paint();
    if (wanted.length > MAX) say('The link names ' + wanted.length + ' names. ' + MAX + ' can be compared, so the first ' + MAX + ' are shown.');
  }

  // ── the selection as a Navigator layer ─────────────────────────────
  /* One record for each technique the matrix shows, its score the number of
     picked names that use it. The comment gives the exact ids of each, so an
     overlap in a sub-technique alone can still be told after the import. */
  function save() {
    var hits = passing(), ids = Object.keys(hits).sort(), titles = selected.map(function (k) { return byKey[k].title; });
    var layer = {
      name: 'Overlap: ' + titles.join(' + '),
      versions: { attack: String(data.attack_version || '').split('.')[0], layer: '4.5', navigator: '5.1.0' },
      domain: 'enterprise-attack',
      description: ids.length + ' main techniques ' + modeWords() + '. Score = number of picked names that use the technique or one of its '
        + 'sub-techniques. Pinned dataset: ATT&CK v' + data.attack_version + '.',
      sorting: 3,
      layout: { layout: 'side', showID: true, showName: true },
      techniques: ids.map(function (tid) {
        return { techniqueID: tid, score: hits[tid].by.length, comment: hits[tid].by.map(function (k) {
          return byKey[k].title + ' (' + [tid].concat(hits[tid].subs).filter(function (t) { return byKey[k].techniques[t]; }).join(', ') + ')';
        }).join('; ') };
      }),
      gradient: { colors: ['#ffe766', '#ff6666'], minValue: 0, maxValue: selected.length },
      metadata: [{ name: 'entities', value: selected.join(', ') }, { name: 'mode', value: mode },
        { name: 'attack_version', value: String(data.attack_version || '') }]
    };
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([JSON.stringify(layer, null, 1)], { type: 'application/json' }));
    a.download = 'attack-layer-overlap.json';
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
})();

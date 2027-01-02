/* app.js: what a page does beyond being read.
 *
 * Every page reads fully without this script. It adds the search dialog, the
 * copy buttons, the tabs of the brief, the filters of the brief and of the
 * list pages, and it closes long blocks on a small screen. The bar, its menu
 * and "More" are popovers and need nothing from here.
 *
 * No SPA: every page is a real HTML document. The search reads
 * `data/search.json` when it is first used.
 */
(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', init);

  function sitePrefix() {
    var m = document.querySelector('meta[name="cti-site-prefix"]');
    return (m && m.getAttribute('content')) || '';
  }

  function init() {
    foldOnPhone();
    try { localStorage.removeItem('cti-watch'); } catch (_) { /* a list this site kept until 2026-12-27 */ }
    wireSearch();
    wireCopyButtons();
    wireDownloads();
    wireBackLink();
    wireHuntFilter();
    wireTabs();
    wireFindingFilters();
    wireListFilters();
    wireLists();
    wireFoldedUpdates();
    wireMissingCve();
  }

  // ── entry back link ────────────────────────────────────────────────
  // The server links an entry back to its discovery day. A reader who came
  // from the live brief (an update floats an old entry into it) goes back
  // there instead, to the place they left (site review 2026-12-06).
  function wireBackLink() {
    var back = document.querySelector('[data-back-link]');
    if (!back || !document.referrer) return;
    var ref;
    try { ref = new URL(document.referrer); } catch (_) { return; }
    if (ref.origin !== location.origin) return;
    var root = new URL(sitePrefix() || './', location.href).pathname;
    if (ref.pathname.indexOf(root) !== 0) return;
    var MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
    var path = ref.pathname.slice(root.length), day = path.match(/^daily\/(?:(\d{4})-(\d{2})-(\d{2})\/)?$/);
    if (path === '') { back.textContent = 'Back to the live brief'; }
    else if (day) { back.textContent = 'Back to ' + (day[1] ? 'the brief of ' + Number(day[3]) + ' ' + MONTHS[day[2] - 1] + ' ' + day[1] : 'the day archive'); }
    else if (path === 'changes/') { back.textContent = 'Back to the changes'; }
    else return;
    back.href = document.referrer;
  }

  // ── Findings | Tasks (live brief and day pages) ────────────────────
  // Without JS both parts show, one under the other.
  function wireTabs() {
    var tabs = document.querySelector('[data-tabs]'), tasks = document.getElementById('action-items');
    if (!tabs || !tasks) return;
    function show(t, push) {
      document.body.classList.toggle('show-tasks', t === 'tasks');
      tabs.querySelectorAll('[data-tab]').forEach(function (b) {
        var on = b.getAttribute('data-tab') === t;
        b.setAttribute('aria-selected', String(on));
        b.tabIndex = on ? 0 : -1;
      });
      if (push) history.replaceState(history.state, '', t === 'tasks' ? '#action-items' : location.pathname + location.search);
    }
    document.body.classList.add('has-tabs');
    tabs.querySelectorAll('[data-tab]').forEach(function (b) {
      document.getElementById(b.getAttribute('aria-controls')).setAttribute('role', 'tabpanel');
    });
    tasks.setAttribute('aria-labelledby', 'tab-tasks');
    show(location.hash === '#action-items' ? 'tasks' : 'findings', false);
    tabs.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-tab]');
      if (b) show(b.getAttribute('data-tab'), true);
    });
    tabs.addEventListener('keydown', function (ev) {
      if (!ev.target.closest('[data-tab]') || (ev.key !== 'ArrowRight' && ev.key !== 'ArrowLeft')) return;
      var next = document.body.classList.contains('show-tasks') ? 'findings' : 'tasks';
      show(next, true);
      tabs.querySelector('[data-tab="' + next + '"]').focus();
    });
    window.addEventListener('hashchange', function () { if (location.hash === '#action-items') show('tasks', false); });
  }

  // ── search: a dialog over every page, "/" opens it ─────────────────
  // It is built when it is first opened, so no page carries its markup.
  function wireSearch() {
    var dialog = null;
    function openSearch() {
      if (!dialog) {
        dialog = window.siteDialog('search', 'Search');
        var box = document.createElement('div');
        box.innerHTML = '<div class="dlg-h"><input id="q" type="search" autocomplete="off" spellcheck="false" maxlength="120"'
          + ' aria-label="Search findings, CVEs, products, actors and techniques" placeholder="CVE, product, actor or word"></div>'
          + '<ul class="hits" id="suggestions" role="listbox" aria-label="Results" hidden></ul>'
          + '<p class="dlg-note">Findings, CVEs, products, actors and techniques.</p>';
        while (box.firstChild) dialog.appendChild(box.firstChild);
        wireResults(dialog.querySelector('#q'), dialog.querySelector('#suggestions'));
      }
      if (!dialog.open) dialog.showModal();
      var input = dialog.querySelector('#q');
      input.focus();
      input.select();
    }
    document.querySelectorAll('[data-search-open]').forEach(function (b) { b.addEventListener('click', openSearch); });
    document.addEventListener('keydown', function (e) {
      if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey) return;
      if (document.querySelector('dialog[open]')) return;
      if (/^(input|textarea|select)$/i.test(e.target.tagName) || e.target.isContentEditable) return;
      e.preventDefault();
      openSearch();
    });
  }

  // ── copy buttons ───────────────────────────────────────────────────
  // The button says "Copied" for two seconds, and the line beside it says so
  // to a screen reader. Where the browser does not let a page copy, the text
  // stands there to be copied by hand. brief.js uses this for the task list.
  window.siteCopy = function (btn, text, status, area) {
    var word = btn.getAttribute('data-word') || btn.textContent;
    btn.setAttribute('data-word', word);
    function say(t) { if (status) status.textContent = t; }
    function done() {
      btn.textContent = 'Copied';
      say('Copied');
      if (status) status.classList.add('sr');
      if (area) area.hidden = true;
      clearTimeout(btn._t);
      btn._t = setTimeout(function () { btn.textContent = word; say(''); }, 2000);
    }
    function failed() {
      if (status) status.classList.remove('sr');
      say('Copying failed. Select the text and copy it.');
      if (!area) return;
      area.value = text;
      area.hidden = false;
      area.focus();
      area.select();
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, failed);
    else failed();
  };
  function wireCopyButtons() {
    document.querySelectorAll('[data-copy-ticket], [data-copy-link]').forEach(function (btn) {
      var ticket = btn.hasAttribute('data-copy-ticket');
      var box = btn.closest('.body') || document;
      var area = box.querySelector('textarea[data-ticket]'), text = area && area.value;
      btn.addEventListener('click', function () {
        window.siteCopy(btn, ticket ? text : location.href.split('#')[0], box.querySelector('[data-copy-status]'), area);
        if (!window.siteEvent) return;
        var who = { priority: btn.getAttribute('data-priority'), kind: btn.getAttribute('data-kind') };
        if (ticket) window.siteEvent('copy-ticket', who); else window.siteEvent('copy-link', who);
      });
    });
  }

  /** Counts a click on a data file: which of the four kinds, nothing else. */
  function wireDownloads() {
    document.addEventListener('click', function (ev) {
      var a = ev.target.closest && ev.target.closest('a[href]');
      if (!a || !window.siteEvent || a.origin !== location.origin) return;
      var path = a.pathname, kind = /(?:^|\/)stix(?:\/|\.json$)/.test(path) && /\.json$/.test(path) ? 'stix' : /\/misp\/.*\.json$/.test(path) ? 'misp'
        : /\.csv$/.test(path) ? 'csv' : /\.json$/.test(path) ? 'json' : '';
      if (kind) window.siteEvent('download', { file: kind });
    });
  }

  // ── a view in the address ──────────────────────────────────────────
  // Filters stand in the address, so a reload, "back" and a shared link show
  // the same list. An empty value leaves it. `state` goes with this step of
  // the browser's history and is never part of the link.
  function writeAddress(values, state) {
    var p = new URLSearchParams(location.search);
    Object.keys(values).forEach(function (k) { if (values[k]) p.set(k, values[k]); else p.delete(k); });
    var qs = p.toString().replace(/%2C/g, ',');
    history.replaceState(Object.assign({}, history.state, state), '', location.pathname + (qs ? '?' + qs : '') + location.hash);
  }
  function readAddress(key) { return new URLSearchParams(location.search).get(key) || ''; }
  /** Counts once per page that a field was used, never with what was typed. */
  var typed = false;
  function countTyped() {
    if (typed || !window.siteEvent) return;
    typed = true;
    window.siteEvent('filter', { filter: 'text' });
  }
  /** 2004 as "2,004", the way the build writes it. */
  function number(n) { return String(n).replace(/\B(?=(\d{3})+$)/g, ','); }
  /** Runs `fn` once typing pauses, and at the latest when the page is left. */
  function whenIdle(fn) {
    var t = 0;
    window.addEventListener('pagehide', function () { if (t) { clearTimeout(t); t = 0; fn(); } });
    return function () { clearTimeout(t); t = setTimeout(function () { t = 0; fn(); }, 250); };
  }

  // ── /hunt/: a filter by words over each finding's text and keys. A
  // priority without a match hides, the counts follow, and a match behind a
  // closed line is opened.
  function wireHuntFilter() {
    var q = document.querySelector('[data-hunt-q]');
    if (!q) return;
    var items = Array.prototype.slice.call(document.querySelectorAll('.hunt-item'));
    var countEl = document.querySelector('[data-hunt-count]'), none = document.querySelector('[data-hunt-empty]');
    var hay = items.map(function (el) {
      return (el.textContent + ' ' + (el.getAttribute('data-entities') || '')).toLowerCase();
    });
    function apply() {
      var terms = q.value.toLowerCase().split(/\s+/).filter(Boolean), narrow = terms.length > 0, shown = 0;
      items.forEach(function (el, i) {
        el.hidden = !terms.every(function (t) { return hay[i].indexOf(t) >= 0; });
        if (!el.hidden) shown++;
      });
      document.querySelectorAll('[data-hunt-group]').forEach(function (g) {
        var n = g.querySelectorAll('.hunt-item:not([hidden])').length, more = g.querySelector('[data-hunt-more]');
        g.hidden = n === 0;
        g.querySelector('[data-hunt-n]').textContent = n;
        if (!more) return;
        more.hidden = !more.querySelector('.hunt-item:not([hidden])');
        if (narrow && !more.hasAttribute('data-was')) more.setAttribute('data-was', more.open ? 'open' : '');
        // Its line counts all of them, so it stands back while words narrow the list.
        more.querySelector('summary').hidden = narrow;
        if (narrow) more.open = true;
        else if (more.hasAttribute('data-was')) { more.open = more.getAttribute('data-was') === 'open'; more.removeAttribute('data-was'); }
      });
      countEl.textContent = narrow ? shown + ' of ' + items.length + ' findings' : items.length + (items.length === 1 ? ' finding' : ' findings');
      none.hidden = shown > 0;
    }
    var later = whenIdle(function () { writeAddress({ q: q.value.trim() }); countTyped(); });
    q.addEventListener('input', function () { apply(); later(); });
    q.value = readAddress('q');
    if (q.value) apply();
  }

  // ── the chips of a brief: live page, day pages, /changes/ ──────────
  // They hold one shared state, which goes out as `cti:filterchange`:
  // brief.js builds the live list with it, and the listener further down hides
  // the rows of a day.
  function wireFindingFilters() {
    var chips = Array.prototype.slice.call(document.querySelectorAll('[data-fk]'));
    if (!chips.length) return;
    function pressed(c) { return c.getAttribute('aria-pressed') === 'true'; }
    function press(c, on) { c.setAttribute('aria-pressed', on ? 'true' : 'false'); }

    function activeSets() {
      var sets = { priority: [], kind: [], tag: [], region: [] };
      chips.forEach(function (c) {
        if (pressed(c)) sets[c.getAttribute('data-fk')].push(c.getAttribute('data-fv'));
      });
      return sets;
    }

    // Every page keeps its filters in the address. The live brief keeps them
    // for this tab too, like its window.
    var KEEP = document.getElementById('brief-config') ? 'cti-brief-filters' : null;
    var PARAM = { priority: 'p', kind: 'k', tag: 't', region: 'r' };
    function remember(sets) {
      if (KEEP) try { sessionStorage.setItem(KEEP, JSON.stringify(sets)); } catch (_) { /* storage blocked */ }
      var values = {};
      Object.keys(PARAM).forEach(function (k) { values[PARAM[k]] = sets[k].join(','); });
      writeAddress(values);
    }
    function recall() {
      var sets = {}, any = false;
      Object.keys(PARAM).forEach(function (k) {
        sets[k] = readAddress(PARAM[k]).split(',').filter(Boolean);
        any = any || sets[k].length > 0;
      });
      if (any || !KEEP) return any ? sets : null;
      try { return JSON.parse(sessionStorage.getItem(KEEP) || 'null'); } catch (_) { return null; }
    }

    function refresh() {
      var sets = activeSets();
      remember(sets);
      var count = sets.priority.length + sets.kind.length + sets.tag.length + sets.region.length;
      var badge = document.querySelector('[data-filter-count]');
      if (badge) { badge.textContent = String(count); badge.hidden = count === 0; }
      var clear = document.querySelector('[data-filter-clear]');
      if (clear) clear.hidden = count === 0;
      document.dispatchEvent(new CustomEvent('cti:filterchange', { detail: { sets: sets } }));
    }

    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        press(c, !pressed(c));
        refresh();
        if (window.siteEvent) window.siteEvent('filter', { filter: c.getAttribute('data-fk') });
      });
    });
    var before = recall();
    if (before) {
      var hit = false;
      chips.forEach(function (c) {
        if ((before[c.getAttribute('data-fk')] || []).indexOf(c.getAttribute('data-fv')) < 0) return;
        press(c, true);
        hit = true;
      });
      if (hit) refresh();
    }
    var clear = document.querySelector('[data-filter-clear]');
    if (clear) clear.addEventListener('click', function () {
      chips.forEach(function (c) { press(c, false); });
      refresh();
      var panel = clear.closest('details');
      if (panel) panel.querySelector('summary').focus({ preventScroll: true });
    });
    document.addEventListener('click', function (e) {
      var t = e.target.closest && e.target.closest('[data-filter-reset]');
      if (t && clear) { e.preventDefault(); clear.click(); }
    });
  }

  function findingMatches(el, sets) {
    var pr = el.getAttribute('data-priority') || '';
    var kind = el.getAttribute('data-kind') || '';
    var tags = (el.getAttribute('data-tags') || '').split(/\s+/).filter(Boolean);
    var regions = (el.getAttribute('data-regions') || '').split(/\s+/).filter(Boolean);
    if (sets.priority.length && sets.priority.indexOf(pr) < 0) return false;
    if (sets.kind.length && sets.kind.indexOf(kind) < 0) return false;
    if (sets.tag.length && !sets.tag.some(function (t) { return tags.indexOf(t) >= 0; })) return false;
    if (sets.region.length && !sets.region.some(function (r) { return regions.indexOf(r) >= 0; })) return false;
    return true;
  }

  /* The 404 page of an unknown CVE says so and names the public record. */
  function wireMissingCve() {
    var p = document.querySelector('[data-404-cve]');
    var m = p && location.pathname.match(/CVE-\d{4}-\d{4,7}/i);
    if (!m) return;
    var id = m[0].toUpperCase();
    p.innerHTML = 'No finding here names ' + id + '. That is not an all-clear. Look it up in <a href="'
      + escapeAttr(sitePrefix()) + 'vulnerabilities/?q=' + id + '">Vulnerabilities</a>, or read the '
      + '<a href="https://www.cve.org/CVERecord?id=' + id + '" target="_blank" rel="noopener noreferrer">public CVE record</a>.';
  }

  // ── the results of the search dialog ───────────────────────────────
  function wireResults(input, ul) {
    // Combobox semantics, so a screen reader hears the highlighted result.
    input.setAttribute('role', 'combobox');
    input.setAttribute('aria-autocomplete', 'list');
    input.setAttribute('aria-controls', 'suggestions');
    input.setAttribute('aria-expanded', 'false');
    var emptyEl = document.createElement('p');
    emptyEl.className = 'dlg-note';
    emptyEl.setAttribute('role', 'status');
    emptyEl.hidden = true;
    ul.parentNode.insertBefore(emptyEl, ul);

    var index = null, loading = null;
    function ensureIndex() {
      if (index) return Promise.resolve(index);
      if (loading) return loading;
      loading = fetch(sitePrefix() + 'data/search.json', { referrerPolicy: 'strict-origin' }) // not the words in the address
        .then(function (r) { return r.ok ? r.json() : []; })
        .then(function (j) { index = j || []; return index; })
        .catch(function () { index = []; return index; });
      return loading;
    }

    var active = -1, current = [];
    function close() {
      ul.hidden = true; ul.innerHTML = ''; active = -1; current = [];
      input.setAttribute('aria-expanded', 'false');
      input.removeAttribute('aria-activedescendant');
    }
    var KIND = { entry: 'Finding', day: 'Day' };
    function open(results, q) {
      current = results; active = -1;
      emptyEl.hidden = results.length > 0 && !results.near;
      if (!results.length) {
        emptyEl.textContent = 'Nothing here matches “' + q + '”. No match is not an all-clear.';
        close();
        return;
      }
      if (results.near) emptyEl.textContent = 'No exact match. Closest:';
      ul.innerHTML = results.map(function (r, i) {
        // A real link, so a middle click opens a new tab.
        return '<li role="option" id="sugg-' + i + '" aria-selected="false">'
          + '<a tabindex="-1" href="' + escapeAttr(sitePrefix() + r.route) + '">' + window.Search.highlight(r.title, q)
          + '<small>' + escapeHtml((KIND[r.kind] ? KIND[r.kind] + (r.meta ? ', ' : '') : '') + (r.meta || '')) + '</small></a></li>';
      }).join('');
      ul.hidden = false;
      input.setAttribute('aria-expanded', 'true');
    }
    function setActive(i) {
      var items = ul.querySelectorAll('li');
      items.forEach(function (el, idx) { el.setAttribute('aria-selected', idx === i ? 'true' : 'false'); });
      active = i;
      if (i >= 0 && items[i]) {
        items[i].scrollIntoView({ block: 'nearest' });
        input.setAttribute('aria-activedescendant', items[i].id);
      }
    }
    function navigate(route) { window.location.href = sitePrefix() + route; }

    input.addEventListener('input', async function () {
      var q = input.value.trim();
      if (!q) { close(); emptyEl.hidden = true; return; }
      var idx = await ensureIndex();
      if (!window.Search) { close(); return; }
      if (input.value.trim() !== q) return;
      open(window.Search.query(idx, q, { limit: 12 }), q);
    });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); if (current.length) setActive(Math.min(active + 1, current.length - 1)); return; }
      if (e.key === 'ArrowUp') { e.preventDefault(); if (current.length) setActive(Math.max(active - 1, 0)); return; }
      if (e.key === 'Enter') {
        e.preventDefault();
        if (active >= 0 && current[active]) navigate(current[active].route);
        else if (current[0]) navigate(current[0].route);
      }
    });
  }

  // ── the lists of names: /sources/ and /entities/ ───────────────────
  // Chips are buttons with aria-pressed. A list says so when a filter leaves
  // it empty. The filter stands in the address: `q` for the text, and
  // each chip row under its own name (`?state=dropped&q=plex`).
  var chipKey = function (c) { return c.dataset.filterChip.replace(/^[a-z]+-/, ''); };
  var chipWord = function (c) { return c.dataset.value === 'all' ? '' : c.dataset.value; };
  var chipOn = function (c) { return c.getAttribute('aria-pressed') === 'true'; };
  function pressChip(c, on) { c.setAttribute('aria-pressed', on ? 'true' : 'false'); }
  function rememberList() {
    var values = {}, input = document.querySelector('[data-filter-input]');
    if (input) values.q = input.value.trim();
    document.querySelectorAll('[data-filter-chip]').forEach(function (c) {
      values[chipKey(c)] = values[chipKey(c)] || (chipOn(c) ? chipWord(c) : '');
    });
    writeAddress(values, { shown: 0 });
  }
  function recallList(chips) {
    var input = document.querySelector('[data-filter-input]');
    if (input) input.value = readAddress('q');
    chips.forEach(function (c) {
      var want = readAddress(chipKey(c));
      if (!want || chipWord(c) !== want) return;
      document.querySelectorAll('[data-filter-chip="' + c.dataset.filterChip + '"]').forEach(function (x) { pressChip(x, false); });
      pressChip(c, true);
    });
  }
  function wireListFilters() {
    var later = whenIdle(function () { rememberList(); countTyped(); });
    document.querySelectorAll('[data-filter-input]').forEach(function (input) {
      input.addEventListener('input', function () { applyListFilters(input.dataset.filterInput); later(); });
    });
    var chips = document.querySelectorAll('[data-filter-chip]');
    recallList(chips);
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        var facet = chip.dataset.filterChip;
        var siblings = document.querySelectorAll('[data-filter-chip="' + facet + '"]');
        var hasAllCompanion = false;
        siblings.forEach(function (c) { if (c.dataset.value === 'all') hasAllCompanion = true; });
        if (!hasAllCompanion) { pressChip(chip, !chipOn(chip)); }
        else { siblings.forEach(function (c) { pressChip(c, c === chip); }); }
        applyListFilters(facet.startsWith('source-') ? 'sources' : 'entities');
        rememberList();
        if (window.siteEvent) window.siteEvent('filter', { filter: 'list' });
      });
    });
  }

  // The rows of one list. A row matches or not. Of the matching ones the
  // list shows the first `data-page-size`, a button adds the next portion,
  // and the count line says "N of M". Without JS every row shows.
  function listOf(scope) {
    var box = document.querySelector('[data-filter-table="' + scope + '"]');
    return box && { box: box, rows: Array.prototype.slice.call(box.tBodies[0].rows) };
  }
  function paintList(list, scope, matches) {
    var size = Number(list.box.getAttribute('data-page-size')) || Infinity;
    var limit = Number(list.box.getAttribute('data-shown')) || size;
    list.rows.forEach(function (r) { r.style.display = 'none'; });
    matches.slice(0, limit).forEach(function (r) { r.style.display = ''; });
    var next = list.box.nextElementSibling;
    if (!next || !next.matches('[data-list-end]')) {
      // The empty line and the button of site/components.py.
      next = document.createElement('div');
      next.setAttribute('data-list-end', '');
      next.innerHTML = '<p class="muted" role="status" hidden>Nothing here matches.</p>'
        + '<button class="btn" type="button" hidden></button>';
      list.box.parentNode.insertBefore(next, list.box.nextSibling);
      next.lastChild.addEventListener('click', function () {
        var from = Number(list.box.getAttribute('data-shown')) || size, all = list.matches;
        list.box.setAttribute('data-shown', from + size);
        paintList(list, scope, all);
        writeAddress({}, { shown: from + size });
        var link = all[from] && all[from].querySelector('a');
        if (link) link.focus({ preventScroll: true });
      });
    }
    list.matches = matches;
    var left = matches.length - limit;
    next.firstChild.hidden = matches.length > 0;
    next.lastChild.hidden = !(left > 0);
    next.lastChild.textContent = 'Show ' + number(Math.min(left, size)) + ' more';
    var count = document.querySelector('[data-list-count="' + scope + '"]');
    if (count) {
      count.textContent = (limit < matches.length ? 'First ' + number(limit) + ' of ' : '') + number(matches.length)
        + (matches.length < list.rows.length ? ' that match, of ' + number(list.rows.length) : '');
    }
  }
  var LISTS = {};
  function wireLists() {
    // "Back" and a reload also find the portions that were open.
    var shown = (history.state || {}).shown;
    ['sources', 'entities'].forEach(function (scope) {
      applyListFilters(scope);
      if (!shown || !LISTS[scope]) return;
      LISTS[scope].box.setAttribute('data-shown', shown);
      paintList(LISTS[scope], scope, LISTS[scope].matches);
    });
  }

  function applyListFilters(scope) {
    var list = LISTS[scope] || (LISTS[scope] = listOf(scope));
    if (!list) return;
    var input = document.querySelector('[data-filter-input="' + scope + '"]');
    var terms = ((input && input.value) || '').toLowerCase().split(/\s+/).filter(Boolean);
    function chip(facet) {
      var c = document.querySelector('[data-filter-chip="' + facet + '"][aria-pressed="true"]');
      return c && c.dataset.value !== 'all' ? c.dataset.value : '';
    }
    // [chip facet, dataset key of the row]. The value of a row can be a list.
    var facets = {
      sources: [['source-cat', 'sourceCats'], ['source-status', 'sourceStatus'], ['source-rel', 'sourceRel'], ['source-stale', 'sourceStale']],
      entities: [['entity-type', 'entityType']],
    }[scope];
    var on = facets.map(function (f) { return [chip(f[0]), f[1]]; }).filter(function (f) { return f[0]; });
    var matches = list.rows.filter(function (r) {
      if (!on.every(function (f) { return (r.dataset[f[1]] || '').split(',').indexOf(f[0]) >= 0; })) return false;
      if (!terms.length) return true;
      if (!r._hay) r._hay = [r.textContent, r.dataset.aliases, r.dataset.sourceId].join(' ').toLowerCase();
      return terms.every(function (t) { return r._hay.indexOf(t) >= 0; });
    });
    list.box.removeAttribute('data-shown');
    paintList(list, scope, matches);
  }

  // ── closed parts of a page ─────────────────────────────────────────
  // A jump to an anchor inside a closed block (the history of a finding,
  // /changes/, a feed link to #update-<at>) opens the blocks around it first,
  // and a printout carries everything.
  function wireFoldedUpdates() {
    if (!document.querySelector('details')) return;
    function openHash() {
      var id;
      try { id = decodeURIComponent((location.hash || '').slice(1)); } catch (_) { return; } // "#%" names nothing
      var el = id && document.getElementById(id), opened = false;
      for (var d = el && el.closest('details'); d; d = d.parentElement && d.parentElement.closest('details')) {
        if (!d.open) { d.open = true; opened = true; }
      }
      if (opened) el.scrollIntoView();
    }
    window.addEventListener('hashchange', openHash);
    // A click on the address the page is at already changes no hash.
    document.addEventListener('click', function (ev) {
      var a = ev.target.closest && ev.target.closest('a[href^="#"]');
      if (a && a.getAttribute('href') === location.hash) openHash();
    });
    window.addEventListener('beforeprint', function () {
      document.querySelectorAll('main details:not([data-filter])').forEach(function (d) { d.open = true; });
    });
    openHash();
  }

  // ── blocks that are open on a wide screen only ─────────────────────
  // `data-fold` closes under 1,040 px: the reference part of an entry, the
  // filter of a table page.
  function foldOnPhone() {
    if (!window.matchMedia || !window.matchMedia('(max-width: 1039px)').matches) return;
    document.querySelectorAll('details[data-fold]').forEach(function (d) { d.open = false; });
  }

  // ── the lists of a day, of /changes/ and of the archive ────────────
  // The chips of a day page and of /changes/ narrow its rows. What holds rows
  // carries `data-rows`: it goes when none is left, and with the value "count"
  // its number says "2 of 7". The live page builds its own rows (brief.js) and has none of these.
  // This listener stands before init, so it also hears the chips that the
  // address switches on.
  document.addEventListener('cti:filterchange', function (ev) {
    var sets = ev.detail.sets, rows = document.querySelectorAll('[data-card][data-priority]'), seen = {}, left = 0;
    if (!rows.length) return;
    var on = Object.keys(sets).some(function (k) { return sets[k].length; });
    function visible(box, what) { return box ? box.querySelectorAll(what + ':not([hidden])').length : 0; }
    function count(box, n) {
      var all = box.getAttribute('data-all') || box.textContent;
      box.setAttribute('data-all', all);
      box.textContent = on ? n + ' of ' + all : all;
    }
    rows.forEach(function (r) {
      r.hidden = !findingMatches(r, sets);
      if (!r.hidden) { seen[r.getAttribute('data-entry-id')] = true; left++; }
    });
    document.querySelectorAll('[data-rows]').forEach(function (box) {
      var n = visible(box, '[data-card]');
      box.hidden = !n;
      if (box.getAttribute('data-rows') === 'count') count(box.querySelector(box.tagName === 'DETAILS' ? 'summary' : 'h2 .muted'), n);
    });
    var none = document.querySelector('[data-rows-empty]');
    if (none) none.hidden = left > 0;
    // The tasks follow their finding, and the two tabs say what they hold now.
    var tasks = document.getElementById('action-items');
    if (!tasks) return;
    tasks.querySelectorAll('.group').forEach(function (g) { g.hidden = !seen[g.getAttribute('data-entry-id')]; });
    var tab = document.querySelector('[data-count="findings"]'), todo = document.querySelector('[data-count="tasks"]');
    if (tab) tab.textContent = visible(document.getElementById('findings'), '.row');
    if (todo) todo.textContent = tasks.querySelectorAll('.group:not([hidden]) li').length;
  });

  // The field of the archive: a day stays when its date, a headline or a CVE
  // holds every word. A day and its month ("26 Dec") are one word, or the 26
  // of 2026 would match. A month with a match opens, and closes again after.
  document.addEventListener('DOMContentLoaded', function () {
    var q = document.querySelector('[data-day-q]');
    if (!q) return;
    var rows = document.querySelectorAll('[data-day]'), count = document.querySelector('[data-day-count]');
    function apply() {
      var terms = q.value.toLowerCase().match(/\b\d{1,2}\.? (?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*|\S+/g) || [], left = 0;
      rows.forEach(function (r) {
        var hay = r.getAttribute('data-day');
        r.hidden = !terms.every(function (t) { return hay.indexOf(/ /.test(t) ? ' ' + t.replace('.', '') : t) >= 0; });
        if (!r.hidden) left++;
      });
      document.querySelectorAll('[data-month]').forEach(function (m) {
        var fold = m.querySelector('details');
        m.hidden = !m.querySelector('[data-day]:not([hidden])');
        if (!fold) return;
        if (!fold.hasAttribute('data-was')) fold.setAttribute('data-was', fold.open ? 'open' : 'closed');
        fold.open = terms.length > 0 || fold.getAttribute('data-was') === 'open';
        if (!terms.length) fold.removeAttribute('data-was');
      });
      count.textContent = terms.length ? left + ' of ' + rows.length + ' days' : rows.length + (rows.length === 1 ? ' day' : ' days');
      document.querySelector('[data-day-empty]').hidden = left > 0;
    }
    var later = whenIdle(function () { writeAddress({ q: q.value.trim() }); countTyped(); });
    q.addEventListener('input', function () { apply(); later(); });
    q.value = readAddress('q');
    if (q.value) apply();
  });

  // ── helpers ─────────────────────────────────────────────────────────
  function escapeHtml(s) {
    return String(s == null ? '' : s)
      .replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
      .replaceAll('"', '&quot;').replaceAll("'", '&#39;');
  }
  function escapeAttr(s) { return escapeHtml(s); }
})();

/* app.js — topbar wiring + per-page light interactivity.
 *
 * The site is fully readable without this script. Everything below is
 * progressive enhancement: the More / display menus, the mobile drawer,
 * the search modal + autocomplete, the AI-provenance bar dismiss, the
 * copy-link and copy-for-ticket buttons, the reader's watch list (Watch buttons,
 * watched badges and filter, the watch-list panel), the finding chip filters,
 * list-page filters, and the
 * Ops dashboard pagers / run picker.
 *
 * No SPA: every page is a real HTML document. The script reads
 * `data/search.json` for autocomplete and `data/site.json` for the
 * GitHub-stars badge.
 */
(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', init);

  function sitePrefix() {
    var m = document.querySelector('meta[name="cti-site-prefix"]');
    return (m && m.getAttribute('content')) || '';
  }

  async function init() {
    foldOnPhone();
    wireMenus();
    wireDrawer();
    wireSearchModal();
    wireKeyboardShortcuts();
    wireAiBar();
    wireCopyLink();
    wireBackLink();
    wireWatch();
    wireHuntFilter();
    wireTabs();
    wireFindingFilters();
    wireOpsRunPicker();
    wireOpsPagers();
    wireListFilters();
    wirePagedLists();
    wireTableOverflow();
    wireFoldedUpdates();
    wireMissingCve();
    await Promise.all([wireGlobalSearch(), wireGithubBadge()]);
  }

  // ── entry back link ────────────────────────────────────────────────
  // The server links an entry back to its discovery day. A reader who came
  // from the live brief (an update floats an old entry into it) goes back
  // there instead, to the place they left (site review 2026-12-06).
  // The menu marks the view the reader came from by the same rule.
  function wireBackLink() {
    var back = document.querySelector('[data-back-link]');
    if (!back || !document.referrer) return;
    var ref;
    try { ref = new URL(document.referrer); } catch (_) { return; }
    if (ref.origin !== location.origin) return;
    var root = new URL(sitePrefix() || './', location.href).pathname;
    if (ref.pathname.indexOf(root) !== 0) return;
    var path = ref.pathname.slice(root.length), day = path.match(/^daily\/(?:(\d{4}-\d{2}-\d{2})\/)?$/), view = -1;
    if (path === '' || path === 'live/') { view = 0; back.textContent = '\u2190 Back to the live brief'; }
    else if (day) { view = 1; back.textContent = '\u2190 Back to ' + (day[1] ? 'the brief of ' + day[1] : 'the day archive'); }
    else if (path === 'changes/') { view = 2; back.textContent = '\u2190 Back to the changes'; }
    if (view < 0) return;
    back.href = document.referrer;
    document.querySelectorAll('.topbar .seg').forEach(function (s) {
      var a = s.querySelectorAll('.seg-btn')[view];
      if (a) a.classList.add('active');
    });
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

  // ── topbar dropdown menus (More + display/accessibility) ───────────
  // Escape closes and hands focus back to the button that opened the
  // menu; clicking or tabbing out of it closes it too.
  function wireMenus() {
    var pairs = [
      ['[data-more-toggle]', '[data-more-menu]'],
      ['[data-display-toggle]', '[data-display-menu]'],
    ];
    var open = [];
    function closeAll(restoreFocus) {
      open.forEach(function (p) {
        p.btn.setAttribute('aria-expanded', 'false');
        p.btn.classList.remove('open');
        p.menu.hidden = true;
        if (restoreFocus) p.btn.focus();
      });
      open = [];
    }
    pairs.forEach(function (sel) {
      var btn = document.querySelector(sel[0]);
      var menu = document.querySelector(sel[1]);
      if (!btn || !menu) return;
      btn.addEventListener('click', function (e) {
        e.stopPropagation();
        var isOpen = !menu.hidden;
        closeAll(false);
        if (!isOpen) {
          menu.hidden = false;
          btn.setAttribute('aria-expanded', 'true');
          btn.classList.add('open');
          open.push({ btn: btn, menu: menu });
        }
      });
      menu.addEventListener('focusout', function (e) {
        var to = e.relatedTarget;
        if (to && !menu.contains(to) && !btn.contains(to)) closeAll(false);
      });
    });
    document.addEventListener('click', function (e) {
      if (!open.length) return;
      var inside = open.some(function (p) { return p.menu.contains(e.target) || p.btn.contains(e.target); });
      if (!inside) closeAll(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && open.length) closeAll(true);
    });
  }

  // ── mobile drawer ──────────────────────────────────────────────────
  var drawerApi = { close: function () {} };
  function wireDrawer() {
    var btn = document.querySelector('[data-drawer-toggle]');
    var drawer = document.querySelector('[data-drawer]');
    if (!btn || !drawer) return;
    function set(openIt, restoreFocus) {
      drawer.hidden = !openIt;
      btn.setAttribute('aria-expanded', openIt ? 'true' : 'false');
      btn.setAttribute('aria-label', openIt ? 'Close menu' : 'Open menu');
      btn.classList.toggle('open', openIt);
      if (!openIt && restoreFocus) btn.focus();
    }
    drawerApi.close = function () { if (!drawer.hidden) set(false, false); };
    btn.addEventListener('click', function (e) { e.stopPropagation(); set(drawer.hidden, false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !drawer.hidden) set(false, true);
    });
    document.addEventListener('click', function (e) {
      if (drawer.hidden) return;
      if (drawer.contains(e.target) || btn.contains(e.target)) return;
      set(false, false);
    });
  }

  // ── search modal ───────────────────────────────────────────────────
  // A real dialog: focus moves in and is trapped there, the page behind
  // stops scrolling, and closing returns focus to whatever opened it.
  var searchModal = null, searchOpener = null;
  function searchOpen() { return !!(searchModal && searchModal.classList.contains('open')); }
  function openSearch(opener) {
    if (!searchModal) return;
    drawerApi.close();
    searchOpener = opener || document.activeElement;
    searchModal.classList.add('open');
    document.body.classList.add('modal-open');
    var input = document.getElementById('q');
    if (input) setTimeout(function () { input.focus(); input.select(); }, 20);
  }
  function closeSearch() {
    if (!searchOpen()) return;
    searchModal.classList.remove('open');
    document.body.classList.remove('modal-open');
    if (searchOpener && typeof searchOpener.focus === 'function' && document.contains(searchOpener)) {
      searchOpener.focus();
    }
    searchOpener = null;
  }
  function wireSearchModal() {
    searchModal = document.querySelector('[data-search-modal]');
    document.querySelectorAll('[data-search-open]').forEach(function (btn) {
      btn.addEventListener('click', function (e) { e.preventDefault(); openSearch(btn); });
    });
    if (!searchModal) return;
    searchModal.querySelectorAll('[data-search-close]').forEach(function (el) {
      el.addEventListener('click', closeSearch);
    });
    searchModal.addEventListener('keydown', function (e) {
      if (e.key !== 'Tab') return;
      var f = Array.prototype.filter.call(
        searchModal.querySelectorAll('input, button, [href], [tabindex]:not([tabindex="-1"])'),
        function (el) { return !el.disabled && el.offsetParent !== null; });
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  }

  function wireKeyboardShortcuts() {
    document.addEventListener('keydown', function (e) {
      var tag = (e.target.tagName || '').toUpperCase();
      var editable = tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || e.target.isContentEditable;
      if (e.key === '/' && !editable && !e.metaKey && !e.ctrlKey && !e.altKey) { e.preventDefault(); openSearch(null); }
      if (e.key === 'Escape' && searchOpen()) closeSearch();
    });
  }

  // ── AI-provenance bar ──────────────────────────────────────────────
  // The bar is in the page for every reader (no-JS included); theme.js
  // marks <html data-ai-ack> before first paint once it was dismissed.
  var AI_KEY = 'ctipilot_ai_ack';
  function wireAiBar() {
    var bar = document.querySelector('[data-aibar]');
    if (!bar) return;
    var close = bar.querySelector('[data-ai-dismiss]');
    if (close) close.addEventListener('click', function () {
      try { localStorage.setItem(AI_KEY, '1'); } catch (_) {}
      document.documentElement.setAttribute('data-ai-ack', '');
    });
  }

  // ── copy-link (entry detail share button) ──────────────────────────
  function wireCopyLink() {
    document.querySelectorAll('[data-copy-link]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var url = window.location.href.split('#')[0];
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(url).then(function () { toast('Link copied'); });
        } else {
          toast(url);
        }
      });
    });
    // "Copy for ticket": the build writes a case-ready Markdown summary of
    // the finding into a hidden textarea beside the button.
    document.querySelectorAll('[data-copy-ticket]').forEach(function (btn) {
      var src = btn.parentNode && btn.parentNode.querySelector('textarea[data-ticket]');
      if (!src) { btn.hidden = true; return; }
      btn.addEventListener('click', function () {
        var text = src.value;
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(
            function () { toast('Ticket text copied (Markdown)'); },
            function () { toast('Copy failed: clipboard blocked'); });
        } else {
          toast('Copy failed: clipboard unavailable');
        }
      });
    });
  }

  var toastEl = null;
  function toast(msg) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.className = 'toast';
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { toastEl.classList.remove('show'); }, 1800);
  }

  // ── reader watch list (this browser only) ──────────────────────────
  // Every product, actor, CVE and other entity page offers a Watch button.
  // The list lives in localStorage under `cti-watch` as [{key, label}].
  // The brief (brief.js) marks every finding on a watched key and its
  // filter can show those alone; day pages do the same here, and the
  // entities index lists the watch list with a remove button per item.
  // Nothing leaves the browser.
  var WATCH_KEY = 'cti-watch';
  function readWatch() {
    try {
      var v = JSON.parse(localStorage.getItem(WATCH_KEY) || '[]');
      return Array.isArray(v) ? v.filter(function (w) { return w && typeof w.key === 'string' && w.key; }) : [];
    } catch (_) { return []; }
  }
  function writeWatch(list) {
    try { localStorage.setItem(WATCH_KEY, JSON.stringify(list)); return true; } catch (_) { return false; }
  }
  function watchKeySet() {
    var s = {};
    readWatch().forEach(function (w) { s[w.key] = w.label || w.key; });
    return s;
  }
  function watchedLabels(el, keys) {
    var out = [];
    (el.getAttribute('data-entities') || '').split(/\s+/).forEach(function (k) {
      if (k && keys[k] && out.indexOf(keys[k]) < 0) out.push(keys[k]);
    });
    return out;
  }

  function wireWatch() {
    try { localStorage.setItem('cti-watch-probe', '1'); localStorage.removeItem('cti-watch-probe'); }
    catch (_) { return; }  // storage blocked: the buttons stay hidden
    document.querySelectorAll('[data-watch-key]').forEach(function (btn) {
      var key = btn.getAttribute('data-watch-key');
      var label = btn.getAttribute('data-watch-label') || key;
      function sync() {
        var on = readWatch().some(function (w) { return w.key === key; });
        btn.setAttribute('aria-pressed', on ? 'true' : 'false');
        btn.textContent = on ? 'Watching ✓' : 'Watch';
        btn.title = on ? 'Remove from your watch list'
          : 'Add to your watch list: the brief marks every finding on it and can show those alone';
      }
      btn.hidden = false;
      sync();
      btn.addEventListener('click', function () {
        var list = readWatch();
        var on = list.some(function (w) { return w.key === key; });
        list = on ? list.filter(function (w) { return w.key !== key; }) : list.concat([{ key: key, label: label }]);
        if (!writeWatch(list)) { toast('This browser blocks local storage'); return; }
        sync();
        toast(on ? 'Removed from your watch list' : 'Watching ' + label + ': the brief marks its findings');
      });
    });
    markWatched();
    renderWatchPanel();
    offerSharedWatch();
  }

  // Day pages and entity pages: a "watched" badge on every finding card
  // that carries a watched key (the live timeline is brief.js's).
  function markWatched() {
    var keys = watchKeySet();
    // A card has a badge strip. A feed row and a /hunt/ item have none, so
    // the badge joins their facts, change or meta line.
    document.querySelectorAll('.finding[data-entities], .hunt-item[data-entities]').forEach(function (el) {
      var old = el.querySelector('.b.watch');
      if (old) old.remove();
      var labels = watchedLabels(el, keys);
      var badges = el.querySelector('.badges, .insight__meta, .fx-line') || el.querySelector('.row-c, .q-l');
      if (!labels.length || !badges) return;
      var b = document.createElement('span');
      b.className = 'b watch';
      b.title = 'On your watch list: ' + labels.join(', ');
      b.textContent = 'watched';
      badges.appendChild(b);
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
  /** Runs `fn` once typing pauses, and at the latest when the page is left. */
  function whenIdle(fn) {
    var t = 0;
    window.addEventListener('pagehide', function () { if (t) { clearTimeout(t); t = 0; fn(); } });
    return function () { clearTimeout(t); t = setTimeout(function () { t = 0; fn(); }, 250); };
  }

  // ── /hunt/ filter: a text filter over each item's text and keys, and a
  // watched-only toggle when the reader has a watch list. Groups that
  // empty out hide with their heading, and their counts follow.
  function wireHuntFilter() {
    var bar = document.querySelector('[data-hunt-filter]');
    if (!bar) return;
    var items = Array.prototype.slice.call(document.querySelectorAll('.hunt-item'));
    if (!items.length) return;
    var q = bar.querySelector('[data-hunt-q]');
    var wbtn = bar.querySelector('[data-hunt-watched]');
    var countEl = bar.querySelector('[data-hunt-count]');
    var keys = watchKeySet();
    var watchedOnly = false;
    var hay = items.map(function (el) {
      return (el.textContent + ' ' + (el.getAttribute('data-entities') || '')).toLowerCase();
    });
    function remember() { writeAddress({ q: q.value.trim(), only: watchedOnly ? 'watched' : '' }); }
    function setWatched(on) {
      watchedOnly = on;
      wbtn.classList.toggle('on', on);
      wbtn.setAttribute('aria-pressed', on ? 'true' : 'false');
    }
    if (wbtn && Object.keys(keys).length) {
      wbtn.hidden = false;
      wbtn.addEventListener('click', function () { setWatched(!watchedOnly); apply(); remember(); });
    }
    function apply() {
      var terms = (q.value || '').toLowerCase().split(/\s+/).filter(Boolean);
      var shown = 0, narrow = terms.length > 0 || watchedOnly;
      items.forEach(function (el, i) {
        var ok = terms.every(function (t) { return hay[i].indexOf(t) >= 0; });
        if (ok && watchedOnly) ok = watchedLabels(el, keys).length > 0;
        el.hidden = !ok;
        if (ok) shown++;
      });
      document.querySelectorAll('.hunt-group').forEach(function (g) {
        var n = g.querySelectorAll('.hunt-item:not([hidden])').length;
        g.hidden = n === 0;
        var c = g.querySelector('.tier-n');
        if (c) c.textContent = n;
        // A match inside a closed group must be seen.
        if (narrow) { if (!g.hasAttribute('data-was')) g.setAttribute('data-was', g.open ? 'open' : ''); g.open = true; }
        else if (g.hasAttribute('data-was')) { g.open = g.getAttribute('data-was') === 'open'; g.removeAttribute('data-was'); }
      });
      countEl.textContent = narrow ? shown + ' of ' + items.length : '';
      var none = document.querySelector('[data-hunt-empty]');
      if (none) none.hidden = shown > 0;
    }
    function openHash() {
      var g = document.getElementById(location.hash.slice(1));
      if (g && g.matches('.hunt-group')) g.open = true;
    }
    window.addEventListener('hashchange', openHash);
    openHash();
    var later = whenIdle(remember);
    q.addEventListener('input', function () { apply(); later(); });
    q.value = readAddress('q');
    if (wbtn && !wbtn.hidden && readAddress('only') === 'watched') setWatched(true);
    if (q.value || watchedOnly) apply();
    bar.hidden = false;
  }

  function renderWatchPanel() {
    var panel = document.querySelector('[data-watch-panel]');
    var ul = panel && panel.querySelector('[data-watch-list]');
    if (!ul) return;
    var list = readWatch();
    panel.hidden = !list.length;
    ul.innerHTML = '';
    list.forEach(function (w) {
      var li = document.createElement('li');
      li.className = 'watch-list__item';
      var a = document.createElement('a');
      a.href = sitePrefix() + 'entities/' + encodeURI(w.key) + '/';
      a.textContent = w.label || w.key;
      var k = document.createElement('span');
      k.className = 'mono watch-list__key';
      k.textContent = w.key;
      var rm = document.createElement('button');
      rm.type = 'button';
      rm.className = 'watch-list__rm';
      rm.setAttribute('aria-label', 'Stop watching ' + (w.label || w.key));
      rm.textContent = 'Remove';
      rm.addEventListener('click', function () {
        writeWatch(readWatch().filter(function (x) { return x.key !== w.key; }));
        renderWatchPanel();
      });
      li.appendChild(a); li.appendChild(k); li.appendChild(rm);
      ul.appendChild(li);
    });
    var share = panel.querySelector('[data-watch-share]');
    if (share && !share.hasAttribute('data-wired')) {
      share.setAttribute('data-wired', '');
      share.addEventListener('click', function () {
        var keys = readWatch().map(function (w) { return w.key; });
        var url = location.origin + location.pathname + '?watch=' + keys.map(encodeURIComponent).join(',');
        if (!navigator.clipboard || !navigator.clipboard.writeText) { toast(url); return; }
        navigator.clipboard.writeText(url).then(function () {
          toast('Share link copied: opening it offers the ' + keys.length + ' item' + (keys.length === 1 ? '' : 's') + ' to add');
        }, function () { toast(url); });
      });
    }
  }

  // A shared watch list (/entities/?watch=key,key) is offered, never
  // applied silently: only keys this index carries, minus those already
  // watched, each labelled with the entity's own title.
  function offerSharedWatch() {
    var box = document.querySelector('[data-watch-import]');
    if (!box) return;
    var raw = new URLSearchParams(location.search).get('watch');
    if (!raw) return;
    var have = watchKeySet();
    var offer = [];
    raw.split(',').forEach(function (k) {
      k = k.trim();
      if (!k || have[k] || offer.some(function (o) { return o.key === k; })) return;
      var li = Array.prototype.find.call(document.querySelectorAll('[data-entity-key]'),
        function (x) { return x.getAttribute('data-entity-key') === k; });
      var t = li && li.querySelector('.e-title');
      if (t) offer.push({ key: k, label: t.textContent.trim() });
    });
    function done() {
      box.hidden = true;
      writeAddress({ watch: '' });
    }
    if (!offer.length) { done(); toast('Everything in that shared watch list is already on yours'); return; }
    box.querySelector('[data-watch-import-text]').textContent = 'A shared watch list adds ' + offer.length
      + ' item' + (offer.length === 1 ? '' : 's') + ': ' + offer.map(function (o) { return o.label; }).join(', ') + '.';
    box.hidden = false;
    box.querySelector('[data-watch-import-add]').addEventListener('click', function () {
      if (!writeWatch(readWatch().concat(offer))) { toast('This browser blocks local storage'); return; }
      done();
      renderWatchPanel();
      toast('Added ' + offer.length + ' item' + (offer.length === 1 ? '' : 's') + ' to your watch list');
    });
    box.querySelector('[data-watch-import-dismiss]').addEventListener('click', done);
  }

  // ── finding chip filters (live / day pages) ────────────────────────
  // The chip bar toggles a shared filter state; app.js applies it to
  // any `.finding[data-*]` on the page AND fires `cti:filterchange` so
  // brief.js can re-render the live timeline with the same state.
  function wireFindingFilters() {
    var toggle = document.querySelector('[data-filter-toggle]');
    var bar = document.querySelector('[data-filterbar]');
    var chips = Array.prototype.slice.call(document.querySelectorAll('.fchip[data-fk]'));
    if (!toggle && !chips.length) return;

    if (toggle && bar) {
      if (!bar.id) bar.id = 'filterbar';
      toggle.setAttribute('aria-controls', bar.id);
      var setOpen = function (isOpen) {
        bar.classList.toggle('open', isOpen);
        toggle.classList.toggle('active', isOpen);
        toggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
      };
      toggle.addEventListener('click', function () { setOpen(!bar.classList.contains('open')); });
      // Esc closes an open panel and hands focus back to its toggle.
      document.addEventListener('keydown', function (ev) {
        if (ev.key !== 'Escape' || !bar.classList.contains('open')) return;
        setOpen(false);
        toggle.focus();
      });
    }
    chips.forEach(function (c) { c.setAttribute('aria-pressed', 'false'); });
    var watchGroup = document.querySelector('[data-watch-group]');
    var nWatch = readWatch().length;
    if (watchGroup && nWatch) {
      watchGroup.hidden = false;
      var wchip = watchGroup.querySelector('.fchip');
      if (wchip) wchip.textContent = 'Watched only (' + nWatch + ' on list)';
    }

    function activeSets() {
      var sets = { priority: [], kind: [], tag: [], region: [], watch: [] };
      chips.forEach(function (c) {
        if (c.classList.contains('on')) sets[c.getAttribute('data-fk')].push(c.getAttribute('data-fv'));
      });
      return sets;
    }

    // Every page keeps its filters in the address. The live brief keeps them
    // for this tab too, like its window.
    var KEEP = document.getElementById('brief-config') ? 'cti-brief-filters' : null;
    var PARAM = { priority: 'p', kind: 'k', tag: 't', region: 'r', watch: 'only' };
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
      var count = sets.priority.length + sets.kind.length + sets.tag.length + sets.region.length + sets.watch.length;
      var badge = document.querySelector('[data-filter-count]');
      if (badge) { badge.textContent = String(count); badge.hidden = count === 0; }
      var clear = document.querySelector('[data-filter-clear]');
      if (clear) clear.hidden = count === 0;
      applyToFindings(sets, count);
      document.dispatchEvent(new CustomEvent('cti:filterchange', { detail: { sets: sets } }));
    }

    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        var on = c.classList.toggle('on');
        c.setAttribute('aria-pressed', on ? 'true' : 'false');
        refresh();
      });
    });
    var before = recall();
    if (before) {
      var hit = false;
      chips.forEach(function (c) {
        if ((before[c.getAttribute('data-fk')] || []).indexOf(c.getAttribute('data-fv')) < 0 || c.closest('[data-watch-group][hidden]')) return;
        c.classList.add('on');
        c.setAttribute('aria-pressed', 'true');
        hit = true;
      });
      if (hit) refresh();
    }
    var clear = document.querySelector('[data-filter-clear]');
    if (clear) clear.addEventListener('click', function () {
      chips.forEach(function (c) { c.classList.remove('on'); c.setAttribute('aria-pressed', 'false'); });
      refresh();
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
    if (sets.watch && sets.watch.length && !watchedLabels(el, watchKeySet()).length) return false;
    return true;
  }

  // Day pages: the filter applies to the whole page, not just the cards.
  // Everything that points at a finding (a task group) follows that
  // finding, a group with nothing left disappears, and a filter that
  // matches nothing says so instead of leaving a blank page.
  function applyToFindings(sets, activeCount) {
    var findings = document.querySelectorAll('.finding[data-entry-id]');
    if (!findings.length) return;
    var shown = {};
    var nShown = 0;
    findings.forEach(function (el) {
      var ok = findingMatches(el, sets);
      el.style.display = ok ? '' : 'none';
      var id = el.getAttribute('data-entry-id');
      if (ok) { shown[id] = true; nShown++; } else if (!(id in shown)) { shown[id] = false; }
    });
    document.querySelectorAll('[data-entry-id]:not(.finding)').forEach(function (el) {
      if (el.closest('[data-brief-timeline]')) return;
      var id = el.getAttribute('data-entry-id');
      if (id in shown) el.style.display = shown[id] ? '' : 'none';
    });
    // A group, a day or a fold with nothing left goes with its findings.
    document.querySelectorAll('.tier, .quiet, .chg-day').forEach(function (g) {
      var own = Array.prototype.slice.call(g.querySelectorAll('.finding[data-entry-id]'));
      var left = own.filter(function (x) { return x.style.display !== 'none'; }).length;
      g.style.display = !own.length || left ? '' : 'none';
      var c = g.matches('.tier') && g.querySelector('.tier-n');
      if (!c) return;
      if (!c.hasAttribute('data-total')) c.setAttribute('data-total', c.textContent);
      c.textContent = (activeCount ? left + ' of ' : '') + c.getAttribute('data-total');
    });
    var empty = document.querySelector('[data-filter-empty-findings]');
    if (!empty) {
      var bar = document.querySelector('[data-filterbar]');
      if (!bar) return;
      empty = document.createElement('p');
      empty.className = 'filter-empty';
      empty.setAttribute('data-filter-empty-findings', '');
      empty.setAttribute('role', 'status');
      empty.innerHTML = 'No finding on this page matches the active filters. <a href="#" data-filter-reset>Clear filters</a>';
      bar.parentNode.insertBefore(empty, bar.nextSibling);
    }
    empty.hidden = nShown > 0;
  }

  /* The 404 page of an unknown CVE says so and names the public record. */
  function wireMissingCve() {
    var p = document.querySelector('[data-404-cve]');
    var m = p && location.pathname.match(/CVE-\d{4}-\d{4,7}/i);
    if (!m) return;
    var id = m[0].toUpperCase();
    p.innerHTML = 'No finding here names ' + id + '. That is not an all-clear. '
      + '<a href="https://www.cve.org/CVERecord?id=' + id + '" target="_blank" rel="noopener noreferrer">Public CVE record</a>';
    // Most CVEs have a row and no page of their own.
    var all = document.querySelector('[data-404-list]');
    if (!all) return;
    var row = document.createElement('a');
    row.href = all.href + '?q=' + id;
    row.textContent = 'Look for its row';
    p.append(' · ', row);
  }

  // ── search autocomplete (inside the modal) ─────────────────────────
  async function wireGlobalSearch() {
    var input = document.getElementById('q');
    var ul = document.getElementById('suggestions');
    if (!input || !ul) return;
    var form = input.form;
    if (form) form.addEventListener('submit', function (e) { e.preventDefault(); });
    // Combobox semantics, so a screen reader hears the highlighted result.
    input.setAttribute('role', 'combobox');
    input.setAttribute('aria-autocomplete', 'list');
    input.setAttribute('aria-controls', 'suggestions');
    input.setAttribute('aria-expanded', 'false');
    var emptyEl = document.createElement('p');
    emptyEl.className = 'search-empty';
    emptyEl.setAttribute('role', 'status');
    emptyEl.hidden = true;
    ul.parentNode.insertBefore(emptyEl, ul);

    var index = null, loading = null;
    function ensureIndex() {
      if (index) return Promise.resolve(index);
      if (loading) return loading;
      loading = fetch(sitePrefix() + 'data/search.json')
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
          + '<a tabindex="-1" href="' + escapeAttr(sitePrefix() + r.route) + '"><span class="s-title">' + Search.highlight(r.title, q) + '</span>'
          + '<span class="s-hint">' + escapeHtml((KIND[r.kind] ? KIND[r.kind] + (r.meta ? ', ' : '') : '') + (r.meta || '')) + '</span></a></li>';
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

  // ── github badge ────────────────────────────────────────────────────
  async function wireGithubBadge() {
    var link = document.getElementById('github-link');
    var stars = document.getElementById('github-stars');
    var starsMenu = document.getElementById('github-stars-menu');
    function show(n) {
      var txt = formatStars(n);
      [stars, starsMenu].forEach(function (el) { if (el) { el.textContent = txt; el.hidden = false; } });
      if (link) link.title = 'View source on GitHub · ' + n + ' stars';
    }
    var repoUrl = null;
    try {
      var r = await fetch(sitePrefix() + 'data/site.json');
      if (r.ok) {
        var gh = (await r.json()).github || {};
        if (gh.url) { repoUrl = gh.url; if (link) link.setAttribute('href', gh.url); }
        if (typeof gh.stars === 'number') { show(gh.stars); return; }
      }
    } catch (_) { /* fall through to the live API */ }
    // No build-time star count (offline build): fetch it live from GitHub.
    var repo = null;
    var m = (repoUrl || (link && link.getAttribute('href')) || '').match(/github\.com\/([^/]+\/[^/?#]+)/);
    if (m) repo = m[1].replace(/\.git$/, '');
    if (!repo) return;
    try {
      var gr = await fetch('https://api.github.com/repos/' + repo);
      if (!gr.ok) return;
      var gj = await gr.json();
      if (typeof gj.stargazers_count === 'number') show(gj.stargazers_count);
    } catch (_) { /* fail open: icon-only is fine */ }
  }
  function formatStars(n) {
    if (n < 1000) return String(n);
    if (n < 10000) return (n / 1000).toFixed(1).replace(/\.0$/, '') + 'k';
    return Math.round(n / 1000) + 'k';
  }

  // ── Ops dashboard: generic table pager ─────────────────────────────
  function wireOpsPagers() {
    var pagers = document.querySelectorAll('[data-ops-pager]');
    if (!pagers.length) return;
    pagers.forEach(function (pager) {
      var tbody = pager.querySelector('[data-pager-rows]');
      if (!tbody) return;
      var rows = Array.prototype.slice.call(tbody.rows);
      var total = rows.length;
      var sizeSel = pager.querySelector('[data-pager-size]');
      var prev = pager.querySelector('[data-pager-prev]');
      var next = pager.querySelector('[data-pager-next]');
      var status = pager.querySelector('[data-pager-status]');
      var bar = pager.querySelector('[data-pager-bar]');
      function curSize() {
        var v = parseInt((sizeSel && sizeSel.value) || pager.getAttribute('data-pagesize') || '10', 10);
        return (v > 0) ? v : 10;
      }
      var page = 1;
      function render() {
        var pageSize = curSize();
        var pages = Math.max(1, Math.ceil(total / pageSize));
        if (page > pages) page = pages;
        if (page < 1) page = 1;
        var start = (page - 1) * pageSize, end = Math.min(start + pageSize, total);
        for (var i = 0; i < rows.length; i++) rows[i].style.display = (i >= start && i < end) ? '' : 'none';
        if (status) status.textContent = total === 0 ? '0 of 0'
          : (start + 1) + '–' + end + ' of ' + total + ' · page ' + page + '/' + pages;
        if (prev) prev.disabled = (page <= 1);
        if (next) next.disabled = (page >= pages);
      }
      if (bar) bar.hidden = false;
      if (sizeSel) sizeSel.addEventListener('change', function () { page = 1; render(); });
      if (prev) prev.addEventListener('click', function () { if (page > 1) { page--; render(); } });
      if (next) next.addEventListener('click', function () {
        var pages = Math.max(1, Math.ceil(total / curSize()));
        if (page < pages) { page++; render(); }
      });
      render();
    });
  }

  // ── Ops dashboard: legacy #run=<id> deep links ─────────────────────
  // The in-page run picker is gone — every run lives on its own page at
  // /runs/<run-id>/, and the Run log table's run ids link there. Old
  // bookmarked /ops/#run=<id> links redirect to the run's page.
  function wireOpsRunPicker() {
    var marker = document.querySelector('[data-runs-base]');
    if (!marker) return;
    var m = (window.location.hash || '').match(/run=([^&]+)/);
    if (m) {
      window.location.replace(
        marker.getAttribute('data-runs-base') + encodeURIComponent(decodeURIComponent(m[1])) + '/'
      );
    }
  }

  // ── list-page filters (briefs / cves / sources / entities) ─
  // Chips are buttons with aria-pressed. Every list says so when a filter
  // leaves it empty. The filter stands in the address: `q` for the text, and
  // each chip row under its own name (`?state=dropped&q=plex`).
  var chipKey = function (c) { return c.dataset.filterChip.replace(/^[a-z]+-/, ''); };
  var chipWord = function (c) {  // "2021 2020 ... 1999" is written 2021-1999
    var v = c.dataset.value.split(' ');
    return v[0] === 'all' ? '' : v.length > 1 ? v[0] + '-' + v[v.length - 1] : v[0];
  };
  function rememberList() {
    var values = {}, input = document.querySelector('[data-filter-input]');
    if (input) values.q = input.value.trim();
    document.querySelectorAll('[data-filter-chip]').forEach(function (c) {
      values[chipKey(c)] = values[chipKey(c)] || (c.classList.contains('active') ? chipWord(c) : '');
    });
    writeAddress(values, { shown: 0 });
  }
  function recallList(chips) {
    var input = document.querySelector('[data-filter-input]');
    if (input) input.value = readAddress('q');
    chips.forEach(function (c) {
      var want = readAddress(chipKey(c));
      if (!want || chipWord(c) !== want) return;
      document.querySelectorAll('[data-filter-chip="' + c.dataset.filterChip + '"]').forEach(function (x) { x.classList.remove('active'); });
      c.classList.add('active');
    });
  }
  function wireListFilters() {
    var later = whenIdle(rememberList);
    document.querySelectorAll('[data-filter-input]').forEach(function (input) {
      input.addEventListener('input', function () { applyListFilters(input.dataset.filterInput); later(); });
    });
    var chips = document.querySelectorAll('[data-filter-chip]');
    function syncPressed() {
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c.classList.contains('active') ? 'true' : 'false'); });
    }
    recallList(chips);
    syncPressed();
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        var facet = chip.dataset.filterChip;
        var siblings = document.querySelectorAll('[data-filter-chip="' + facet + '"]');
        var hasAllCompanion = false;
        siblings.forEach(function (c) { if (c.dataset.value === 'all') hasAllCompanion = true; });
        if (!hasAllCompanion) { chip.classList.toggle('active'); }
        else { siblings.forEach(function (c) { c.classList.remove('active'); }); chip.classList.add('active'); }
        syncPressed();
        var scope = facet.startsWith('brief-') ? 'briefs'
          : facet.startsWith('source-') ? 'sources'
          : facet.startsWith('cve-') ? 'cves'
          : facet.startsWith('entity-') ? 'entities' : null;
        if (scope) applyListFilters(scope);
        rememberList();
      });
    });
  }

  // The rows of one list. A row matches or not. Of the matching ones the
  // list shows the first `data-page-size`, a button adds the next portion,
  // and the count line says "N of M". Without JS every row shows.
  function listOf(scope) {
    var box = document.querySelector('[data-filter-table="' + scope + '"], [data-filter-list="' + scope + '"]');
    return box && {
      box: box,
      after: box.closest('.data-wrap') || box,
      rows: Array.prototype.slice.call(box.matches('table') ? box.tBodies[0].rows : box.children),
    };
  }
  function paintList(list, scope, matches) {
    var size = Number(list.box.getAttribute('data-page-size')) || Infinity;
    var limit = Number(list.box.getAttribute('data-shown')) || size;
    list.rows.forEach(function (r) { r.style.display = 'none'; });
    matches.slice(0, limit).forEach(function (r) { r.style.display = ''; });
    var next = list.after.nextElementSibling;
    if (!next || !next.matches('.list-end')) {
      next = document.createElement('div');
      next.className = 'list-end';
      next.innerHTML = '<p class="filter-empty" role="status" hidden>Nothing here matches.</p>'
        + '<button type="button" class="loadbtn" hidden></button>';
      list.after.parentNode.insertBefore(next, list.after.nextSibling);
      next.lastChild.addEventListener('click', function () {
        var from = Number(list.box.getAttribute('data-shown')) || size, all = list.matches;
        list.box.setAttribute('data-shown', from + size);
        paintList(list, scope, all);
        if (scope) writeAddress({}, { shown: from + size });
        var link = all[from] && all[from].querySelector('a');
        if (link) link.focus({ preventScroll: true });
      });
    }
    list.matches = matches;
    var left = matches.length - limit;
    next.firstChild.hidden = matches.length > 0;
    next.lastChild.hidden = !(left > 0);
    next.lastChild.textContent = 'Show ' + Math.min(left, size) + ' more';
    var count = scope && document.querySelector('[data-list-count="' + scope + '"]');
    if (count) {
      count.textContent = (limit < matches.length ? 'First ' + limit + ' of ' : '') + matches.length
        + (matches.length < list.rows.length ? ' that match, of ' + list.rows.length : '');
    }
  }
  var LISTS = {};
  // Lists that only need portions (tag, region, sector pages).
  function wirePagedLists() {
    // "Back" and a reload also find the portions that were open.
    var shown = (history.state || {}).shown;
    ['cves', 'sources', 'entities', 'briefs'].forEach(function (scope) {
      applyListFilters(scope);
      if (!shown || !LISTS[scope]) return;
      LISTS[scope].box.setAttribute('data-shown', shown);
      paintList(LISTS[scope], scope, LISTS[scope].matches);
    });
    document.querySelectorAll('[data-paged]').forEach(function (box) {
      box.setAttribute('data-page-size', box.getAttribute('data-paged'));
      var rows = Array.prototype.slice.call(box.children);
      paintList({ box: box, after: box, rows: rows }, '', rows);
    });
  }

  function applyListFilters(scope) {
    var list = LISTS[scope] || (LISTS[scope] = listOf(scope));
    if (!list) return;
    var input = document.querySelector('[data-filter-input="' + scope + '"]');
    var terms = ((input && input.value) || '').toLowerCase().split(/\s+/).filter(Boolean);
    function chip(facet) {
      var c = document.querySelector('[data-filter-chip="' + facet + '"].active');
      return c && c.dataset.value !== 'all' ? c.dataset.value : '';
    }
    // [chip facet, dataset key of the row]. A chip value or a row value can be a list.
    var facets = {
      cves: [['cve-year', 'cveYear'], ['cve-exploited', 'cveExploited'], ['cve-state', 'cveState']],
      sources: [['source-cat', 'sourceCats'], ['source-status', 'sourceStatus'], ['source-rel', 'sourceRel'], ['source-stale', 'sourceStale']],
      entities: [['entity-type', 'entityType']],
      briefs: [],
    }[scope] || [];
    var on = facets.map(function (f) { return [chip(f[0]).split(' '), f[1]]; }).filter(function (f) { return f[0][0]; });
    var matches = list.rows.filter(function (r) {
      if (!on.every(function (f) {
        var own = (r.dataset[f[1]] || '').split(',');
        return f[0].some(function (v) { return own.indexOf(v) >= 0; });
      })) return false;
      if (!terms.length) return true;
      if (!r._hay) {
        r._hay = [r.textContent, r.dataset.cveHaystack, r.dataset.aliases, r.dataset.sourceId, r.dataset.briefHaystack].join(' ').toLowerCase();
      }
      return terms.every(function (t) { return r._hay.indexOf(t) >= 0; });
    });
    list.box.removeAttribute('data-shown');
    paintList(list, scope, matches);
  }

  // ── folded reference parts of a long-lived entry ───────────────────
  // The build folds an entry's full analysis, its changelog records, its
  // quotes and its sources into <details class="fold">. A jump to an anchor inside one (the revision
  // history, /changes/, a feed link to #update-<at>) opens it first, and
  // a printout carries everything.
  function wireFoldedUpdates() {
    var folds = document.querySelectorAll('details.fold');
    if (!folds.length) return;
    function openHash() {
      var id = decodeURIComponent((location.hash || '').slice(1));
      var el = id && document.getElementById(id);
      if (!el) return;
      var fold = el.closest && el.closest('details.fold');
      var opened = false;
      while (fold) {  // a record can sit in a fold inside a fold
        if (!fold.open) { fold.open = true; opened = true; }
        fold = fold.parentElement && fold.parentElement.closest('details.fold');
      }
      if (opened) el.scrollIntoView();
    }
    window.addEventListener('hashchange', openHash);
    window.addEventListener('beforeprint', function () {
      folds.forEach(function (d) { d.open = true; });
    });
    openHash();
  }

  // ── list-page statistics fold away on a phone ──────────────────────
  function foldOnPhone() {
    if (!window.matchMedia || !window.matchMedia('(max-width: 639px)').matches) return;
    document.querySelectorAll('details[data-fold-on-phone]').forEach(function (d) { d.open = false; });
  }

  // ── wide tables: flag the edge that has more to scroll ─────────────
  function wireTableOverflow() {
    var wraps = document.querySelectorAll('.data-wrap');
    if (!wraps.length) return;
    function flag(w) {
      var more = w.scrollWidth - w.clientWidth;
      w.toggleAttribute('data-more-right', more > 2 && w.scrollLeft < more - 2);
      w.toggleAttribute('data-more-left', more > 2 && w.scrollLeft > 2);
    }
    wraps.forEach(function (w) {
      flag(w);
      w.addEventListener('scroll', function () { flag(w); }, { passive: true });
    });
    window.addEventListener('resize', function () { wraps.forEach(flag); });
  }

  // ── helpers ─────────────────────────────────────────────────────────
  function escapeHtml(s) {
    return String(s == null ? '' : s)
      .replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
      .replaceAll('"', '&quot;').replaceAll("'", '&#39;');
  }
  function escapeAttr(s) { return escapeHtml(s); }
})();

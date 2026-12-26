/* brief.js · the live brief's window, order and tabs, in the browser.
 *
 * The page is server-rendered for the default 24 h window. For any other
 * window this script picks rows from data/timeline.json: each entry carries
 * its rows as HTML (`feed`, from feed_payload in site/build.py), so the
 * client never builds one, it only chooses, orders and concatenates. Which
 * rows a window holds (feedWindow) mirrors feed_window in build.py: a
 * finding first published in the window is new, one with an update that
 * `returns` it is changed, one with only smaller updates goes to the closed
 * list under the feed.
 *
 * The data loads when the reader asks for something the page does not hold:
 * another window, a filter, the order by run, a watch list to match. The
 * default view needs no request.
 *
 * It also keeps the Tasks tab in step with the window and the chip filters
 * (`cti:filterchange` from app.js), remembers done marks, order (priority or
 * by run) and density in this browser, opens a row on click (text stays
 * selectable, inner links keep working) and moves with the keys j / k / o.
 *
 * Since your last visit: the browser remembers the brief's reference time
 * (localStorage only, nothing leaves the browser). When newer content has
 * arrived since the previous visit, the window control offers "since your
 * last visit" and every newer row says so. A reload with no new content
 * keeps the same marks.
 *
 * Watch list: a finding on a key the reader watches (localStorage
 * `cti-watch`, kept by app.js) is marked "watched", matched on its
 * entities[], `product_keys` and CVE ids.
 *
 * Without JS the page shows the 24 h feed with the tasks under it, and
 * every link works.
 */
(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', init);

  function sitePrefix() {
    var m = document.querySelector('meta[name="cti-site-prefix"]');
    return (m && m.getAttribute('content')) || '';
  }

  function stamp(d) { return d.toISOString().slice(0, 16).replace('T', ' ') + ' UTC'; }
  function esc(s) {
    return String(s == null ? '' : s)
      .replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
      .replaceAll('"', '&quot;').replaceAll("'", '&#39;');
  }
  function init() {
    var cfgEl = document.getElementById('brief-config');
    var container = document.querySelector('[data-brief-timeline]');
    if (!cfgEl || !container) return;
    var cfg;
    try { cfg = JSON.parse(cfgEl.textContent); } catch (_) { return; }

    var refTs = new Date(cfg.reference_ts);
    var defaultHours = cfg.default_hours || 24;
    var hours = defaultHours;

    // A brief whose newest run is older than stale_hours is not live: the
    // badge says how old it is, and the windows still count back from it.
    var ageH = (Date.now() - refTs.getTime()) / 3600000;
    if (cfg.stale_hours && ageH > cfg.stale_hours) {
      var badge = document.querySelector('.briefstat .streaming');
      if (badge) {
        badge.textContent = 'No new run for ' + Math.floor(ageH) + ' h';
        badge.classList.add('is-stale');
        badge.title = 'The windows count back from the newest run, ' + stamp(refTs) + '.';
      }
      var dot = document.querySelector('.briefstat .livedot');
      if (dot) dot.classList.add('is-stale');
    }

    // The reference time the reader saw before the newest content arrived.
    var SEEN_KEY = 'cti-brief-seen-ref', PREV_KEY = 'cti-brief-prev-ref';
    var lastVisit = null;
    try {
      var seenRef = localStorage.getItem(SEEN_KEY), prevRef = localStorage.getItem(PREV_KEY);
      if (seenRef && seenRef !== cfg.reference_ts) {
        prevRef = seenRef;
        localStorage.setItem(PREV_KEY, seenRef);
      }
      localStorage.setItem(SEEN_KEY, cfg.reference_ts);
      if (prevRef) {
        var pv = new Date(prevRef);
        if (!isNaN(pv.getTime()) && pv < refTs) lastVisit = pv;
      }
    } catch (_) { /* storage blocked: no marks */ }
    var watchKeys = {};
    try {
      var wl = JSON.parse(localStorage.getItem('cti-watch') || '[]');
      if (Array.isArray(wl)) wl.forEach(function (w) { if (w && typeof w.key === 'string' && w.key) watchKeys[w.key] = w.label || w.key; });
    } catch (_) { /* storage blocked: no watch list */ }
    function watchedLabels(e) {
      var out = [];
      (e.entities || []).concat(e.product_keys || [], e.cve_ids || []).forEach(function (k) {
        var l = watchKeys[k];
        if (l && out.indexOf(l) < 0) out.push(l);
      });
      return out;
    }
    var filterSets = { priority: [], kind: [], tag: [], region: [], watch: [] };
    var data = null, loading = null;

    var select = document.querySelector('[data-window-select]');
    var more = document.querySelector('[data-window-more]');
    var endMsg = document.querySelector('[data-window-end]');
    var actionsEl = document.querySelector('[data-action-items]');
    var copyActs = actionsEl && actionsEl.querySelector('[data-copy-actions]');
    var canCopy = !!(navigator.clipboard && navigator.clipboard.writeText);
    var ORDER_KEY = 'cti-brief-order', order = 'priority', retained = new Date(0);
    try { if (localStorage.getItem(ORDER_KEY) === 'run') order = 'run'; } catch (_) { /* storage blocked */ }

    function passesFilter(e) {
      var s = filterSets;
      if (s.priority.length && s.priority.indexOf(e.priority) < 0) return false;
      if (s.kind.length && s.kind.indexOf(e.kind) < 0) return false;
      if (s.tag.length && !s.tag.some(function (t) { return (e.tags || []).indexOf(t) >= 0; })) return false;
      if (s.region.length && !s.region.some(function (r) { return (e.regions || []).indexOf(r) >= 0; })) return false;
      if (s.watch && s.watch.length && !watchedLabels(e).length) return false;
      return true;
    }

    // The rows carry links relative to data/. They re-base onto this page.
    function rebase(h) {
      return String(h || '').replace(/(\shref=")(?:\.\.\/)+/g, '$1' + esc(sitePrefix()));
    }
    // Done marks on the tasks, kept in this browser only (a static
    // site has no shared state): {task key: ISO time}. The key is the
    // finding's id and a hash of the task's text, so a task a later fire
    // rewrites shows as open again. Marks older than 45 days are pruned.
    var DONE_KEY = 'cti-actions-done';
    function taskKey(id, h) {
      var t = String(h || '').replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();
      var n = 5381;
      for (var i = 0; i < t.length; i++) n = ((n * 33) ^ t.charCodeAt(i)) >>> 0;
      return id + '#' + n.toString(36);
    }
    var done = {};
    try {
      var stored = JSON.parse(localStorage.getItem(DONE_KEY) || '{}');
      if (stored && typeof stored === 'object') done = stored;
    } catch (_) { done = {}; }
    (function () {
      var cut = Date.now() - 45 * 864e5, pruned = false;
      Object.keys(done).forEach(function (k) {
        if (!(Date.parse(done[k]) >= cut)) { delete done[k]; pruned = true; }
      });
      if (pruned) { try { localStorage.setItem(DONE_KEY, JSON.stringify(done)); } catch (_) {} }
    })();
    // The list is the server's own markup. Each task gets its tick here.
    function wireTasks() {
      if (!actionsEl) return;
      Array.prototype.forEach.call(actionsEl.querySelectorAll('.action-list__item'), function (li) {
        var body = li.querySelector('.action-list__body');
        var id = li.closest('[data-entry-id]').getAttribute('data-entry-id');
        var k = taskKey(id, body.innerHTML), isDone = !!done[k];
        li.setAttribute('data-task-key', k);
        li.classList.toggle('action-list__item--done', isDone);
        if (li.querySelector('.action-done')) return;
        var b = document.createElement('button');
        b.className = 'action-done';
        b.type = 'button';
        b.title = 'Mark done (kept in this browser only)';
        b.setAttribute('aria-pressed', String(isDone));
        b.innerHTML = '<span class="visually-hidden">Done</span>';
        li.insertBefore(b, body);
      });
      actionCount();
    }

    var lens = cfg.lens_regions || [];
    var rank = cfg.priority_rank || {};
    function rankOf(e) { return rank[e.priority] == null ? 2 : rank[e.priority]; }
    function lensOf(e) {
      return (e.regions || []).some(function (r) { return lens.indexOf(r) >= 0; }) ? 0 : 1;
    }

    // Mirrors feed_state (site/reader_view.py): the entry's row in a window.
    function feedState(e, since) {
      var pub = new Date(e.discovered_at);
      var ups = ((e.feed || {}).updates || []).filter(function (u) { var t = new Date(u.at); return t >= since && t <= refTs; });
      var hot = ups.filter(function (u) { return u.returns; });
      var last = (hot.length ? hot : ups)[(hot.length ? hot : ups).length - 1];
      if (pub >= since && pub <= refTs) {
        var line = hot.length && last.html.match(/<p class="row-c">.*?<\/p>/), when = /<div class="row-w">.*?<\/div>/;
        // The run that last changed it, as the 24 hour view counts it.
        return { state: 'new', at: pub, seen: hot.length ? new Date(last.at) : pub, run: hot.length ? last.run_id : e.run_id,
          html: line ? e.feed.new.replace('</h3>', '</h3>' + line[0]).replace(when, last.html.match(when)[0]) : e.feed.new };
      }
      if (!last) return null;
      return { state: hot.length ? 'changed' : 'quiet', at: new Date(last.at), seen: new Date(last.at), run: last.run_id, html: last.html };
    }
    function feedWindow(since) {
      var w = { rows: [], quiet: [], hiddenCrit: 0, hidden: 0 };
      (data.entries || []).forEach(function (e) {
        var st = feedState(e, since);
        if (!st) return;
        if (!passesFilter(e)) {
          if (st.state !== 'quiet') { w.hidden++; if (e.priority === 'critical') w.hiddenCrit++; }
          return;
        }
        w[st.state === 'quiet' ? 'quiet' : 'rows'].push({ e: e, st: st });
      });
      function id(a, b) { return a.e.id < b.e.id ? -1 : 1; }
      w.rows.sort(function (a, b) {
        return rankOf(a.e) - rankOf(b.e) || (a.st.state !== 'new') - (b.st.state !== 'new')
          || (a.st.state === 'new' ? lensOf(a.e) - lensOf(b.e) : 0) || b.st.at - a.st.at || id(a, b);
      });
      w.quiet.sort(function (a, b) { return rankOf(a.e) - rankOf(b.e) || id(a, b); });
      return w;
    }

    // The reader's own marks go in front of the row's time.
    function rowHtml(x) {
      var m = '';
      if (lastVisit && x.st.seen > lastVisit) m += '<span class="mk">since your last visit</span>';
      var wl = watchedLabels(x.e);
      if (wl.length) m += '<span class="mk" title="' + esc('On your watch list: ' + wl.join(', ')) + '">watched</span>';
      var h = rebase(x.st.html);
      return m ? h.replace('<div class="row-w"', '<span class="mks">' + m + '</span><div class="row-w"') : h;
    }
    // The same mark on the server's own rows, before any data is loaded.
    function markServerRows() {
      if (!lastVisit) return;
      Array.prototype.forEach.call(container.querySelectorAll('[data-card]'), function (row) {
        var w = row.querySelector('.row-w'), t = w && w.querySelector('time');
        if (!t || !(new Date(t.getAttribute('datetime')) > lastVisit)) return;
        w.insertAdjacentHTML('beforebegin', '<span class="mks"><span class="mk">since your last visit</span></span>');
      });
    }
    function plural(n, one) { return n + ' ' + one + (n === 1 ? '' : 's'); }

    var TIERS = ['critical', 'high', 'notable', 'routine'];
    function tiersHtml(rows) {
      return TIERS.map(function (t) {
        var own = rows.filter(function (x) { return x.e.priority === t; });
        var home = own.filter(function (x) { return x.st.state === 'new' && !lensOf(x.e); }).length;
        return own.length ? '<section class="tier tier--' + t + '"><h2 class="tier-h">' + t.charAt(0).toUpperCase() + t.slice(1)
          + ' <span class="tier-n">' + own.length + '</span>' + (home && home < own.length ? ' <span class="tier-o">' + esc(cfg.lens_label) + ' first</span>' : '')
          + '</h2>' + own.map(rowHtml).join('') + '</section>' : '';
      }).join('');
    }
    // By run: the same rows under the run that published or changed them.
    // Every run of the window has its line, also one that published nothing.
    function runsHtml(rows, since) {
      var by = {}, at = {}, known = {};
      (data.runs || []).forEach(function (r) {
        var t = new Date(r.completed || r.started);
        known[r.run_id] = 1;
        if (new Date(r.started) >= since && t <= refTs) { by[r.run_id] = []; at[r.run_id] = t; }
      });
      rows.forEach(function (x) {
        (by[x.st.run] = by[x.st.run] || []).push(x);
        if (!at[x.st.run]) at[x.st.run] = x.st.at;
      });
      return Object.keys(by).sort(function (a, b) { return at[b] - at[a]; }).map(function (rid) {
        var label = stamp(at[rid]);
        return '<section class="tier tier--run"><h2 class="tier-h">Run '
          + (known[rid] ? '<a href="' + esc(sitePrefix() + 'runs/' + rid + '/') + '">' + label + '</a>' : label)
          + ' <span class="tier-n">' + (by[rid].length ? plural(by[rid].length, 'finding') : 'nothing new') + '</span></h2>'
          + by[rid].map(function (x) {
            // No group names the priority here, so the row does.
            var p = x.e.priority;
            return rowHtml(x).replace(/(<h3 class="row-t[^>]*>)/, '$1<span class="pri pri--' + esc(p) + '">'
              + esc(p.charAt(0).toUpperCase() + p.slice(1)) + '</span> ');
          }).join('') + '</section>';
      }).join('');
    }

    var SINCE = 'since-last-visit';
    var sinceOpt = null;
    if (select && lastVisit) {
      sinceOpt = document.createElement('option');
      sinceOpt.value = SINCE;
      sinceOpt.textContent = 'time since your last visit (' + stamp(lastVisit) + ')';
      select.insertBefore(sinceOpt, select.firstChild);
    }

    function filtersOn() {
      return Object.keys(filterSets).some(function (k) { return filterSets[k].length; });
    }

    // The chips say how many findings of the window carry them. One without
    // any goes away, except when it is switched on.
    function countChips(since) {
      var chips = document.querySelectorAll('.fchip[data-fk]:not([data-fk="watch"])'), n = {};
      var key = { priority: 'priority', kind: 'kind', tag: 'tags', region: 'regions' };
      data.entries.forEach(function (e) {
        var st = feedState(e, since);
        if (!st || st.state === 'quiet') return;
        Object.keys(key).forEach(function (k) {
          [].concat(e[key[k]] || []).forEach(function (v) { n[k + ' ' + v] = (n[k + ' ' + v] || 0) + 1; });
        });
      });
      Array.prototype.forEach.call(chips, function (c) {
        var m = n[c.getAttribute('data-fk') + ' ' + c.getAttribute('data-fv')] || 0;
        c.querySelector('[data-fn]').textContent = m ? String(m) : '';
        c.hidden = !m && !c.classList.contains('on');
      });
    }

    function render() {
      if (!data) return;
      countChips(new Date(refTs.getTime() - hours * 3600000));
      var since = new Date(refTs.getTime() - hours * 3600000);
      if (sinceOpt) {
        var nSeen = (data.entries || []).filter(function (e) {
          var st = feedState(e, lastVisit);
          return st && st.state !== 'quiet' && st.seen > lastVisit;
        }).length;
        sinceOpt.textContent = 'time since your last visit (' + stamp(lastVisit) + ', ' + nSeen + ' new or changed)';
      }
      var w = feedWindow(since);
      // A critical finding never disappears behind a filter without a word.
      var html = w.hiddenCrit ? '<p class="crit-hidden">The filters hide ' + plural(w.hiddenCrit, 'critical finding') + '. <a href="#" data-filter-reset>Clear filters</a></p>' : '';
      html += order === 'run' ? runsHtml(w.rows, since) : tiersHtml(w.rows);
      if (!w.rows.length) {
        html += '<p class="feed-empty">' + (w.hidden ? 'No finding in this window matches the filters (' + w.hidden + ' hidden). <a href="#" data-filter-reset>Clear filters</a>'
          : filtersOn() ? 'Nothing in this window matches the filters.' : 'Nothing in this window met the bar. Widen the window to look further back.') + '</p>';
      }
      if (w.quiet.length) {
        // Mirrors _quiet_html in site/build.py.
        html += '<details class="quiet" data-quiet' + (container.querySelector('[data-quiet][open]') ? ' open' : '') + '><summary>'
          + plural(w.quiet.length, 'smaller update') + '</summary><ul>'
          + w.quiet.map(rowHtml).join('') + '</ul><p class="quiet-all"><a href="' + esc(sitePrefix()) + 'changes/">All changes</a></p></details>';
      }
      container.innerHTML = html;

      // The tasks follow the window and the chip filters, like the feed.
      if (actionsEl) {
        actionsEl.querySelector('[data-action-list]').innerHTML = w.rows.map(function (x) { return rebase(x.e.feed.tasks); }).join('');
        wireTasks();
      }
      var nNew = w.rows.filter(function (x) { return x.st.state === 'new'; }).length;
      var counts = { new: nNew, chg: w.rows.length - nNew, total: w.rows.length };
      Object.keys(counts).forEach(function (k) {
        var el = document.querySelector('[data-window-' + k + ']');
        if (el) el.textContent = String(counts[k]);
      });
      // The filters do not move the end of the retained window.
      var hasOlder = (data.entries || []).some(function (e) {
        return new Date(e.discovered_at) < since && new Date(e.discovered_at) >= retained
          || e.feed.updates.some(function (u) { return new Date(u.at) < since; });
      });
      if (endMsg) endMsg.hidden = hasOlder;
      if (more) more.hidden = !hasOlder;
    }

    // Shift handover: the action items as shown (window and chip filters
    // applied) become a Markdown checklist, each item linking its finding.
    function toMd(node) {
      var out = '';
      node.childNodes.forEach(function (c) {
        if (c.nodeType === 3) { out += c.nodeValue; return; }
        if (c.nodeType !== 1) return;
        var tag = c.tagName.toLowerCase();
        if (tag === 'a' && c.href) out += '[' + c.textContent.trim() + '](' + c.href + ')';
        else if (tag === 'code') out += '`' + c.textContent + '`';
        else out += toMd(c);
      });
      return out;
    }
    // The tab counts the open tasks, the heading says how many are done.
    function actionCount() {
      var all = actionsEl.querySelectorAll('.action-list__item').length;
      var nd = actionsEl.querySelectorAll('.action-list__item--done').length;
      actionsEl.querySelector('[data-action-count]').textContent = nd ? (all - nd) + ' open, ' + nd + ' done' : String(all);
      var tab = document.querySelector('[data-window-act]');
      if (tab) tab.textContent = String(all - nd);
      var none = actionsEl.querySelector('[data-action-empty]');
      if (none) none.hidden = all > 0;
      if (copyActs) copyActs.hidden = !canCopy || !all;
    }
    if (actionsEl) actionsEl.addEventListener('click', function (ev) {
      var b = ev.target && ev.target.closest ? ev.target.closest('.action-done') : null;
      var li = b && b.closest('.action-list__item');
      var k = li && li.getAttribute('data-task-key');
      if (!k) return;
      if (done[k]) delete done[k]; else done[k] = new Date().toISOString();
      try { localStorage.setItem(DONE_KEY, JSON.stringify(done)); } catch (_) {}
      li.classList.toggle('action-list__item--done', !!done[k]);
      b.setAttribute('aria-pressed', done[k] ? 'true' : 'false');
      actionCount();
    });
    if (copyActs && canCopy) {
      copyActs.addEventListener('click', function () {
        var items = actionsEl.querySelectorAll('[data-action-list] .action-list__item');
        var label = select && select.selectedIndex >= 0 ? select.options[select.selectedIndex].textContent : '';
        var lines = ['Tasks, ' + (document.title || 'live brief').split('·')[0].trim()
          + (label ? ', last ' + label : '') + ', as of ' + stamp(refTs), ''];
        Array.prototype.forEach.call(items, function (li) {
          var body = li.querySelector('.action-list__body');
          var ref = li.closest('.task-group').querySelector('.task-ref a');
          var text = body ? toMd(body).replace(/\s+/g, ' ').trim() : '';
          if (!text) return;
          lines.push((li.classList.contains('action-list__item--done') ? '- [x] ' : '- [ ] ') + text + (ref ? ' (finding: [' + ref.textContent.trim() + '](' + ref.href + '))' : ''));
        });
        var original = copyActs.textContent;
        navigator.clipboard.writeText(lines.join('\n') + '\n').then(function () {
          copyActs.textContent = 'Copied ' + plural(lines.length - 2, 'task');
          setTimeout(function () { copyActs.textContent = original; }, 1800);
        });
      });
    }

    // One request, made when a view needs it or the reader reaches for a
    // control that will. A failure says so: a wider window must not stand
    // above the rows of the last 24 hours.
    function load() {
      if (!loading) {
        loading = fetch(sitePrefix() + (cfg.briefbook_url || 'data/timeline.json'))
          .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
          .then(function (j) {
            data = j;
            retained = new Date(new Date(j.generated_at).getTime() - (j.window_days || 35) * 864e5);
          });
        loading.catch(function () { loading = null; });
      }
      return loading;
    }
    function show() {
      if (data) { render(); return Promise.resolve(); }
      container.setAttribute('aria-busy', 'true');
      return load().then(render, function () {
        if (container.querySelector('[data-load-failed]')) return;
        container.insertAdjacentHTML('afterbegin', '<p class="feed-empty" role="status" data-load-failed>'
          + 'This view did not load. Below are the last ' + defaultHours + ' hours without filters. <a href="">Try again</a></p>');
      }).then(function () { container.removeAttribute('aria-busy'); });
    }
    // The page as the server sent it answers the default window.
    function needsData() {
      return hours !== defaultHours || filtersOn() || order === 'run' || Object.keys(watchKeys).length > 0;
    }

    // The window belongs to this tab: "back" from a finding shows the window
    // the reader left, at the place they left. The control and the list are
    // both set from one stored value, never from what the browser refills.
    var WIN_KEY = 'cti-brief-window', POS_KEY = 'cti-brief-pos', OPEN_KEY = 'cti-brief-open';
    var ROW_LINK = '.row-t a, a.row-t';
    function keep(k, v) { try { sessionStorage.setItem(k, v); } catch (_) { /* storage blocked */ } }
    function kept(k) { try { return sessionStorage.getItem(k); } catch (_) { return null; } }
    function setWindow(v) {
      if (v === SINCE && lastVisit) hours = (refTs.getTime() - lastVisit.getTime()) / 3600000;
      else { hours = parseInt(v, 10) || defaultHours; v = String(hours); }
      if (select) {
        if (!Array.prototype.some.call(select.options, function (o) { return o.value === v; })) {
          // Keep the control honest: the window it shows is the window the
          // timeline renders, even past the preset choices.
          var opt = document.createElement('option');
          opt.value = v;
          opt.textContent = hours % 24 ? hours + ' hours' : (hours / 24) + ' days';
          opt.setAttribute('data-extended', '');
          select.appendChild(opt);
        }
        select.value = v;
      }
      keep(WIN_KEY, v);
      // In the address too, so a view can be shared. The time since a visit
      // means nothing in another browser and stays out.
      var p = new URLSearchParams(location.search);
      if (v === SINCE || hours === defaultHours) p.delete('w'); else p.set('w', String(hours));
      var qs = p.toString().replace(/%2C/g, ',');
      history.replaceState(history.state, '', location.pathname + (qs ? '?' + qs : '') + location.hash);
    }
    var asked = parseInt(new URLSearchParams(location.search).get('w'), 10);
    setWindow(asked > 0 && asked <= 24 * 35 ? String(asked) : kept(WIN_KEY) || String(defaultHours));
    // Browsers refill a form after DOMContentLoaded.
    window.addEventListener('pageshow', function () { setWindow(kept(WIN_KEY) || String(hours)); });
    window.addEventListener('pagehide', function () { keep(POS_KEY, String(Math.round(window.scrollY))); });
    function restoreScroll() {
      var nav = performance.getEntriesByType && performance.getEntriesByType('navigation')[0];
      var y = nav && (nav.type === 'back_forward' || nav.type === 'reload') && !location.hash ? parseInt(kept(POS_KEY), 10) : 0;
      if (y) window.scrollTo({ top: y, behavior: 'instant' });
      // The keys go on from the finding the reader opened, not from the top.
      var id = nav && nav.type === 'back_forward' && !location.hash && kept(OPEN_KEY);
      var row = id && Array.prototype.filter.call(container.querySelectorAll('[data-card]'), function (r) { return r.getAttribute('data-entry-id') === id; })[0];
      var a = row && row.querySelector(ROW_LINK);
      if (a) a.focus({ preventScroll: true });
    }
    container.addEventListener('click', function (ev) {
      var row = ev.target.closest && ev.target.closest('[data-card]');
      if (row) keep(OPEN_KEY, row.getAttribute('data-entry-id'));
    }, true);
    if (select) {
      select.addEventListener('change', function () { setWindow(select.value); show(); });
      ['pointerenter', 'focus'].forEach(function (n) { select.addEventListener(n, load); });
    }
    if (more) more.addEventListener('click', function () {
      // From "since your last visit" the window can be fractional: extend
      // from the next whole hour so the control shows a plain value.
      setWindow(String(Math.ceil(hours) + 24));
      show();
    });

    // A row opens its permalink from anywhere on the row. Inner
    // links (CVE badge, title, sources) keep their own targets, a text
    // selection is never hijacked into a navigation, and modifier / middle
    // clicks open a new tab like a real link would.
    function rowLink(ev) {
      var row = ev.target.closest && ev.target.closest('[data-card]');
      if (!row || !container.contains(row)) return null;
      if (ev.target.closest('a, button, input, select, summary, label')) return null;
      var sel = window.getSelection ? String(window.getSelection()) : '';
      if (sel.trim()) return null;
      return row.querySelector(ROW_LINK);
    }
    // A click on summary prose waits one double-click interval before it
    // navigates, so double-clicking a word (a CVE id, a product name) to
    // copy it selects the word instead of leaving the page.
    var pending = null;
    container.addEventListener('click', function (ev) {
      if (pending) { clearTimeout(pending); pending = null; }
      if (ev.defaultPrevented || ev.button !== 0 || ev.detail > 1) return;
      var a = rowLink(ev);
      if (!a) return;
      if (ev.metaKey || ev.ctrlKey || ev.shiftKey) { window.open(a.href, '_blank', 'noopener'); return; }
      var go = function () {
        pending = null;
        var sel = window.getSelection ? String(window.getSelection()) : '';
        if (!sel.trim()) window.location.href = a.href;
      };
      if (ev.target.closest('.row-s, .row-c, .q-l')) pending = setTimeout(go, 280); else go();
    });
    // Keyboard: j / k move between findings, o opens the focused one (Enter
    // on its title works too). Focus lands on the row's title link, so the
    // row's own focus plate, the browser's focus ring and screen readers
    // follow. Typing in a field or the search modal is never intercepted.
    document.addEventListener('keydown', function (ev) {
      if (ev.metaKey || ev.ctrlKey || ev.altKey || ev.defaultPrevented) return;
      if (ev.key !== 'j' && ev.key !== 'k' && ev.key !== 'o') return;
      var tag = (ev.target.tagName || '').toUpperCase();
      if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || ev.target.isContentEditable) return;
      var rows = Array.prototype.filter.call(container.querySelectorAll('[data-card]'), function (r) { return r.getClientRects().length; });
      if (!rows.length) return;
      var act = document.activeElement;
      var cur = act && act.closest ? act.closest('[data-card]') : null;
      var i = cur ? rows.indexOf(cur) : -1;
      if (ev.key === 'o') {
        var go = cur && cur.querySelector(ROW_LINK);
        if (go) { ev.preventDefault(); window.location.href = go.href; }
        return;
      }
      var n = ev.key === 'j' ? Math.min(rows.length - 1, i + 1) : Math.max(0, i - 1);
      var link = rows[n].querySelector(ROW_LINK);
      if (!link) return;
      ev.preventDefault();
      link.focus({ preventScroll: true });
      rows[n].scrollIntoView({ block: 'nearest' });
    });
    container.addEventListener('auxclick', function (ev) {
      if (ev.button !== 1) return;
      var a = rowLink(ev);
      if (a) { ev.preventDefault(); window.open(a.href, '_blank', 'noopener'); }
    });

    // Summaries / Headlines density toggle (per-browser convenience only).
    var viewToggle = document.querySelector('[data-view-toggle]');
    var VIEW_KEY = 'cti-brief-view';
    function setView(v, persist) {
      var compact = v === 'compact';
      container.classList.toggle('feed--compact', compact);
      if (viewToggle) {
        Array.prototype.forEach.call(viewToggle.querySelectorAll('[data-view]'), function (b) {
          b.setAttribute('aria-pressed', String(b.getAttribute('data-view') === (compact ? 'compact' : 'full')));
        });
      }
      if (persist) { try { localStorage.setItem(VIEW_KEY, compact ? 'compact' : 'full'); } catch (_) { /* storage blocked */ } }
    }
    if (viewToggle) {
      var saved = null;
      try { saved = localStorage.getItem(VIEW_KEY); } catch (_) { saved = null; }
      setView(saved === 'compact' ? 'compact' : 'full', false);
      viewToggle.addEventListener('click', function (ev) {
        var b = ev.target.closest('[data-view]');
        if (b) setView(b.getAttribute('data-view'), true);
      });
    }

    document.addEventListener('cti:filterchange', function (e) {
      if (!e.detail || !e.detail.sets) return;
      filterSets = e.detail.sets;
      show();
    });
    var ftoggle = document.querySelector('[data-filter-toggle]');
    if (ftoggle) ftoggle.addEventListener('click', function () {
      if (!data) load().then(function () { countChips(new Date(refTs.getTime() - hours * 3600000)); }, function () {});
    });

    // Order, priority or by run, kept in this browser.
    var orderEl = document.querySelector('[data-order-toggle]');
    function paintOrder() {
      Array.prototype.forEach.call(orderEl.querySelectorAll('[data-order]'), function (b) {
        b.setAttribute('aria-pressed', String(b.getAttribute('data-order') === order));
      });
    }
    if (orderEl) {
      paintOrder();
      orderEl.addEventListener('click', function (ev) {
        var b = ev.target.closest('[data-order]');
        if (!b) return;
        order = b.getAttribute('data-order');
        try { localStorage.setItem(ORDER_KEY, order); } catch (_) { /* storage blocked */ }
        paintOrder();
        show();
      });
    }

    // app.js may have restored the filters already: read them off the chips.
    Array.prototype.forEach.call(document.querySelectorAll('.fchip.on[data-fk]'), function (c) {
      filterSets[c.getAttribute('data-fk')].push(c.getAttribute('data-fv'));
    });
    if (actionsEl) wireTasks();

    if (needsData()) show().then(restoreScroll);
    else { markServerRows(); restoreScroll(); }
  }
})();

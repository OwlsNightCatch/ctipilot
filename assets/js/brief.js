/* brief.js: the live brief's window, order, tasks and last visit.
 *
 * The page is server-rendered for the default window of 24 hours. For any
 * other window this script picks rows from data/timeline.json: each entry
 * carries its rows as HTML (`feed`, from feed_payload in site/build.py), so
 * the client never builds one, it only chooses, orders and puts them into
 * sections (the markup of components.section). Which rows a window holds
 * (feedWindow) mirrors feed_window in build.py: a finding first published in
 * the window is new, one with an update that `returns` it is changed, one with
 * only smaller updates goes to the closed list under the feed.
 *
 * The data loads when the reader asks for something the page does not hold:
 * another window, a filter, the order by run. The default view needs no
 * request.
 *
 * It also keeps the Tasks tab in step with the window and the filter
 * (`cti:filterchange` from app.js), remembers ticks, order and length of the
 * list in this browser, and moves with the keys j / k / o.
 *
 * Your last visit: the browser remembers the time of the newest run the
 * reader saw, which decides what is new, and the clock of that visit, which
 * the line prints (localStorage, nothing leaves the browser). Critical
 * findings stay on top, then what is new, then the line, then what the reader
 * has seen. A reload without new content keeps the line where it was.
 *
 * Without a script the page shows the last 24 hours with the tasks under
 * them, and every link works.
 */
(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', init);

  function sitePrefix() {
    var m = document.querySelector('meta[name="cti-site-prefix"]');
    return (m && m.getAttribute('content')) || '';
  }

  // "26 Dec 04:30", as components.time_tag writes it.
  var MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
  function clock(d) {
    return d.getUTCDate() + ' ' + MONTHS[d.getUTCMonth()] + ' ' + d.toISOString().slice(11, 16);
  }
  function timeTag(d) { return '<time datetime="' + d.toISOString().slice(0, 19) + 'Z">' + clock(d) + '</time>'; }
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

    // A brief whose newest run is older than stale_hours says so. The windows
    // still count back from that run.
    var ageH = (Date.now() - refTs.getTime()) / 3600000;
    var lastRun = document.querySelector('[data-last-run]');
    if (lastRun && cfg.stale_hours && ageH > cfg.stale_hours) {
      lastRun.insertAdjacentHTML('afterbegin', '<b class="warn">No new run for ' + Math.floor(ageH) + ' hours.</b> ');
    }

    // The newest run the reader had seen before, and when they saw it.
    var KEYS = { ref: 'cti-brief-seen-ref', at: 'cti-brief-seen-at', prevRef: 'cti-brief-prev-ref', prevAt: 'cti-brief-prev-at' };
    var lastVisit = null, visitAt = null;
    try {
      var seenRef = localStorage.getItem(KEYS.ref), prevRef = localStorage.getItem(KEYS.prevRef), prevAt = localStorage.getItem(KEYS.prevAt);
      if (seenRef && seenRef !== cfg.reference_ts) {
        prevRef = seenRef;
        prevAt = localStorage.getItem(KEYS.at) || seenRef;
        localStorage.setItem(KEYS.prevRef, prevRef);
        localStorage.setItem(KEYS.prevAt, prevAt);
      }
      localStorage.setItem(KEYS.ref, cfg.reference_ts);
      localStorage.setItem(KEYS.at, new Date().toISOString());
      var pv = new Date(prevRef || '');
      if (pv < refTs) {
        lastVisit = pv;
        visitAt = new Date(prevAt || prevRef);
        if (isNaN(visitAt.getTime())) visitAt = pv;
      }
    } catch (_) { /* storage blocked: no line */ }
    var filterSets = { priority: [], kind: [], tag: [], region: [] };
    var data = null, loading = null;

    var select = document.querySelector('[data-window-select]');
    var more = document.querySelector('[data-window-more]');
    var actionsEl = document.querySelector('[data-action-items]');
    var copyActs = actionsEl && actionsEl.querySelector('[data-copy-actions]');
    var ORDER_KEY = 'cti-brief-order', order = 'priority', retained = new Date(0);
    try { if (localStorage.getItem(ORDER_KEY) === 'run') order = 'run'; } catch (_) { /* storage blocked */ }

    function passesFilter(e) {
      var s = filterSets;
      if (s.priority.length && s.priority.indexOf(e.priority) < 0) return false;
      if (s.kind.length && s.kind.indexOf(e.kind) < 0) return false;
      if (s.tag.length && !s.tag.some(function (t) { return (e.tags || []).indexOf(t) >= 0; })) return false;
      if (s.region.length && !s.region.some(function (r) { return (e.regions || []).indexOf(r) >= 0; })) return false;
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
      Array.prototype.forEach.call(actionsEl.querySelectorAll('.tasks li:not([data-task-key])'), function (li) {
        var text = li.innerHTML, k = taskKey(li.closest('[data-entry-id]').getAttribute('data-entry-id'), text);
        li.setAttribute('data-task-key', k);
        li.className = 'todo';
        li.innerHTML = '<label class="tick"><input type="checkbox" aria-label="Done"></label><div>' + text + '</div>';
        li.querySelector('input').checked = !!done[k];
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
        // The run that last changed it, as the 24 hour view counts it, and
        // the row that says what changed.
        return { state: 'new', at: pub, seen: hot.length ? new Date(last.at) : pub, run: hot.length ? last.run_id : e.run_id,
          html: hot.length ? last.html : e.feed.new };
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

    function plural(n, one) { return n + ' ' + one + (n === 1 ? '' : 's'); }
    /** One section, as components.section writes it. */
    function sectionHtml(name, count, body, data) {
      return '<section class="sec"' + (data || '') + '><div class="name stick"><h2>' + name
        + (count === '' ? '' : ' <span class="muted">' + count + '</span>') + '</h2></div><div class="body">' + body + '</div></section>';
    }
    /** The priority as a word, as components.priority_word writes it. */
    function priorityWord(p) {
      var w = esc(p.charAt(0).toUpperCase() + p.slice(1));
      return p === 'critical' ? '<span class="label">' + w + '</span>' : p === 'high' ? '<span class="warn">' + w + '</span>' : w;
    }
    /** In front of a title, as components.priority_mark writes it. */
    function priorityMark(p) {
      return p === 'critical' ? priorityWord(p)
        : '<span class="mark ' + (p === 'high' ? 'warn' : 'muted') + '">' + esc(p.charAt(0).toUpperCase() + p.slice(1)) + '</span>';
    }
    var TIERS = Object.keys(rank).sort(function (a, b) { return rank[a] - rank[b]; });
    function tiersHtml(rows, tiers) {
      return tiers.map(function (t) {
        var own = rows.filter(function (x) { return x.priority === t; });
        return own.length ? sectionHtml(priorityWord(t), own.length, own.map(function (x) { return x.html; }).join(''), ' data-tier="' + t + '"') : '';
      }).join('');
    }
    function visitLine() {
      return '<div class="sec visit" data-visit><div class="name"><h2>Your last visit</h2></div><div class="body"><p class="muted">'
        + timeTag(visitAt) + '. You have seen everything below this line.</p></div></div>';
    }
    function nothingNew() {
      return '<div class="sec" data-nothing-new><div class="name"></div><div class="body"><p class="muted">Nothing new since your last visit, '
        + timeTag(visitAt) + '.</p></div></div>';
    }
    /** `rows` are {priority, seen, html}, already in their order. Critical
        findings first, then what is new, the line, what the reader has seen. */
    function layout(rows) {
      var rest = TIERS.filter(function (t) { return t !== 'critical'; });
      function fresh(x) { return x.seen > lastVisit; }
      if (!lastVisit || !rows.length) return tiersHtml(rows, TIERS);
      if (!rows.some(fresh)) return nothingNew() + tiersHtml(rows, TIERS);
      var seen = tiersHtml(rows.filter(function (x) { return !fresh(x); }), rest);
      return tiersHtml(rows, ['critical']) + tiersHtml(rows.filter(fresh), rest) + (seen ? visitLine() + seen : '');
    }
    /** The server's own rows of the default window, put into the same layout. */
    function layoutServerRows() {
      if (!lastVisit) return;
      var rows = [], sections = container.querySelectorAll('[data-tier]');
      Array.prototype.forEach.call(sections, function (s) {
        Array.prototype.forEach.call(s.querySelectorAll('[data-card]'), function (r) {
          var t = r.querySelector('.when time');
          rows.push({ priority: s.getAttribute('data-tier'), seen: new Date(t ? t.getAttribute('datetime') : 0), html: r.outerHTML });
        });
      });
      if (!rows.length) return;
      Array.prototype.forEach.call(sections, function (s) { s.remove(); });
      container.insertAdjacentHTML('afterbegin', layout(rows));
    }
    // By run: the same rows under the run that published or changed them.
    // Every run of the window has its line, also one that published nothing.
    function runsHtml(rows, since) {
      var by = {}, at = {}, known = {}, drawn = !lastVisit, out = '';
      (data.runs || []).forEach(function (r) {
        var t = new Date(r.completed || r.started);
        known[r.run_id] = 1;
        if (new Date(r.started) >= since && t <= refTs) { by[r.run_id] = []; at[r.run_id] = t; }
      });
      rows.forEach(function (x) {
        (by[x.run] = by[x.run] || []).push(x);
        if (!at[x.run]) at[x.run] = x.seen;
      });
      Object.keys(by).sort(function (a, b) { return at[b] - at[a]; }).forEach(function (rid) {
        if (!drawn && out && at[rid] <= lastVisit) { out += visitLine(); drawn = true; }
        out += sectionHtml(known[rid] ? '<a href="' + esc(sitePrefix() + 'runs/' + rid + '/') + '">' + timeTag(at[rid]) + '</a>' : timeTag(at[rid]),
          by[rid].length || '', by[rid].length ? by[rid].map(function (x) {
            // No section names the priority here, so the row does.
            return x.html.replace('<h3 class="row-t">', '<h3 class="row-t">' + priorityMark(x.priority) + ' ');
          }).join('') : '<p class="muted">Nothing new.</p>');
      });
      return out;
    }

    var SINCE = 'since-last-visit';
    if (select && lastVisit) {
      var sinceOpt = document.createElement('option');
      sinceOpt.value = SINCE;
      sinceOpt.textContent = 'Since your last visit';
      select.appendChild(sinceOpt);
    }

    function filtersOn() {
      return Object.keys(filterSets).some(function (k) { return filterSets[k].length; });
    }

    // A chip without a finding in the window goes away, except when it is on.
    function trimChips(since) {
      var n = {}, key = { priority: 'priority', kind: 'kind', tag: 'tags', region: 'regions' };
      data.entries.forEach(function (e) {
        var st = feedState(e, since);
        if (!st || st.state === 'quiet') return;
        Object.keys(key).forEach(function (k) {
          [].concat(e[key[k]] || []).forEach(function (v) { n[k + ' ' + v] = 1; });
        });
      });
      Array.prototype.forEach.call(document.querySelectorAll('.chip[data-fk]'), function (c) {
        c.hidden = !n[c.getAttribute('data-fk') + ' ' + c.getAttribute('data-fv')] && c.getAttribute('aria-pressed') !== 'true';
      });
      Array.prototype.forEach.call(document.querySelectorAll('[data-filter] fieldset'), function (f) {
        f.hidden = !f.querySelector('.chip:not([hidden])');
      });
    }

    function render() {
      if (!data) return;
      var since = new Date(refTs.getTime() - hours * 3600000);
      trimChips(since);
      var w = feedWindow(since);
      var rows = w.rows.map(function (x) { return { priority: x.e.priority, seen: x.st.seen, run: x.st.run, html: rebase(x.st.html) }; });
      // A critical finding never disappears behind a filter without a word.
      var html = w.hiddenCrit ? emptyHtml('The filter hides ' + plural(w.hiddenCrit, 'critical finding') + '.', CLEAR) : '';
      html += order === 'run' ? runsHtml(rows, since) : layout(rows);
      if (!rows.length && filtersOn()) html += emptyHtml('No finding in this window matches the filter.' + (w.hidden ? ' It hides ' + w.hidden + '.' : ''), CLEAR);
      else if (!rows.length) {
        var last = (data.entries || []).reduce(function (m, e) {
          return (e.feed.updates || []).reduce(function (n, u) { return u.returns && u.at > n ? u.at : n; }, e.discovered_at > m ? e.discovered_at : m);
        }, '');
        html += emptyHtml('No finding in this window.' + (last ? ' The last one is from ' + clock(new Date(last)).slice(0, -6) + '.' : ''),
          hours < 168 ? '<button class="btn" type="button" data-window-set="168">Show 7 days</button>' : '');
      }
      if (w.quiet.length) {
        // Mirrors quiet_section in site/build.py.
        html += sectionHtml('Also changed', '', '<details data-quiet' + (container.querySelector('[data-quiet][open]') ? ' open' : '') + '><summary>'
          + plural(w.quiet.length, 'smaller update') + '</summary><ul class="names">'
          + w.quiet.map(function (x) { return rebase(x.st.html); }).join('') + '</ul><p><a href="' + esc(sitePrefix()) + 'changes/">All changes</a></p></details>');
      }
      container.innerHTML = html;
      // The tasks follow the window and the filter, like the findings.
      if (actionsEl) {
        actionsEl.querySelector('[data-action-list]').innerHTML = w.rows.map(function (x) { return rebase(x.e.feed.tasks); }).join('');
        wireTasks();
      }
      count('findings', rows.length);
      // The filter does not move the end of the retained window.
      var hasOlder = (data.entries || []).some(function (e) {
        return new Date(e.discovered_at) < since && new Date(e.discovered_at) >= retained
          || e.feed.updates.some(function (u) { return new Date(u.at) < since; });
      });
      if (more) more.hidden = !hasOlder;
    }
    var CLEAR = '<button class="btn" type="button" data-filter-reset>Clear filters</button>';
    /** An empty state, as components.empty writes it, in its own section. */
    function emptyHtml(text, action) {
      return '<div class="sec" role="status"><div class="name"></div><div class="body"><p class="muted">' + esc(text) + '</p>'
        + (action ? '<p class="btns">' + action + '</p>' : '') + '</div></div>';
    }
    function count(tab, n) {
      var el = document.querySelector('[data-count="' + tab + '"]');
      if (el) el.textContent = String(n);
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
    // The tab counts the open tasks.
    function actionCount() {
      var all = actionsEl.querySelectorAll('[data-task-key]').length;
      count('tasks', all - actionsEl.querySelectorAll('[data-task-key] input:checked').length);
      actionsEl.querySelector('[data-action-empty]').hidden = all > 0;
      if (copyActs) copyActs.hidden = !all;
    }
    if (actionsEl) actionsEl.addEventListener('change', function (ev) {
      var li = ev.target.closest('[data-task-key]'), k = li && li.getAttribute('data-task-key');
      if (!k) return;
      if (ev.target.checked) done[k] = new Date().toISOString(); else delete done[k];
      try { localStorage.setItem(DONE_KEY, JSON.stringify(done)); } catch (_) {}
      actionCount();
    });
    if (copyActs) copyActs.addEventListener('click', function () {
      var label = select && select.selectedIndex >= 0 ? select.options[select.selectedIndex].textContent.toLowerCase() : '';
      var lines = ['Tasks' + (label ? ', ' + label : '') + ', as of ' + cfg.reference_ts.slice(0, 16).replace('T', ' ') + ' UTC', ''];
      Array.prototype.forEach.call(actionsEl.querySelectorAll('[data-task-key]'), function (li) {
        var ref = li.closest('[data-entry-id]').querySelector('h3 a');
        var text = toMd(li.querySelector('div')).replace(/\s+/g, ' ').trim();
        lines.push((li.querySelector('input').checked ? '- [x] ' : '- [ ] ') + text + ' (finding: [' + ref.textContent.trim() + '](' + ref.href + '))');
      });
      window.siteCopy(copyActs, lines.join('\n') + '\n', actionsEl.querySelector('[data-copy-status]'), actionsEl.querySelector('[data-copy-text]'));
      if (window.siteEvent) window.siteEvent('copy-tasks', {});
    });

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
        container.insertAdjacentHTML('afterbegin', '<div class="sec" role="status" data-load-failed><div class="name"></div><div class="body"><p>'
          + 'This view did not load. Below are the last ' + defaultHours + ' hours without a filter. <a href="">Try again</a></p></div></div>');
      }).then(function () { container.removeAttribute('aria-busy'); });
    }
    // The page as the server sent it answers the default window.
    function needsData() {
      return hours !== defaultHours || filtersOn() || order === 'run';
    }

    // The window belongs to this tab: "back" from a finding shows the window
    // the reader left, at the place they left. The control and the list are
    // both set from one stored value, never from what the browser refills.
    var WIN_KEY = 'cti-brief-window', POS_KEY = 'cti-brief-pos', OPEN_KEY = 'cti-brief-open';
    var ROW_LINK = '.row-a, a.row-t';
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
          opt.textContent = 'Last ' + (hours % 24 ? hours + ' hours' : (hours / 24) + ' days');
          opt.setAttribute('data-extended', '');
          select.insertBefore(opt, select.querySelector('[value="' + SINCE + '"]'));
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
    /** Which window a reader chose. Hours that are no choice of the list stay here. */
    function countWindow() {
      if (window.siteEvent) window.siteEvent('window', { window: kept(WIN_KEY) === SINCE ? 'last-visit' : String(hours) });
    }
    if (select) {
      select.addEventListener('change', function () {
        setWindow(select.value);
        show();
        countWindow();
      });
      ['pointerenter', 'focus'].forEach(function (n) { select.addEventListener(n, load); });
    }
    if (more) more.addEventListener('click', function () {
      // From "since your last visit" the window can be fractional: extend
      // from the next whole hour so the control shows a plain value.
      setWindow(String(Math.ceil(hours) + 24));
      show();
      countWindow();
    });
    container.addEventListener('click', function (ev) {
      var b = ev.target.closest && ev.target.closest('[data-window-set]');
      if (b) { setWindow(b.getAttribute('data-window-set')); show(); countWindow(); }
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
    // Titles and summaries, or titles only, kept in this browser.
    var viewToggle = document.querySelector('[data-view-toggle]');
    var VIEW_KEY = 'cti-brief-view';
    function setView(v, persist) {
      var compact = v === 'compact';
      container.classList.toggle('rows-short', compact);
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
    var panel = document.querySelector('[data-filter]');
    if (panel) panel.addEventListener('toggle', function () {
      if (panel.open && !data) load().then(function () { trimChips(new Date(refTs.getTime() - hours * 3600000)); }, function () {});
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
    Array.prototype.forEach.call(document.querySelectorAll('[data-fk][aria-pressed="true"]'), function (c) {
      filterSets[c.getAttribute('data-fk')].push(c.getAttribute('data-fv'));
    });
    if (actionsEl) wireTasks();

    if (needsData()) show().then(restoreScroll);
    else { layoutServerRows(); restoreScroll(); }
  }
})();

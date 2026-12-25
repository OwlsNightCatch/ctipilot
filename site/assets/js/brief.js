/* brief.js — the live rolling brief's client-side windowing.
 *
 * The /live/ page is server-rendered for the default 24 h window as a
 * run-grouped timeline. This script re-renders that timeline from
 * data/timeline.json (briefbook.json minus the card HTML it never reads)
 * when the reader changes the window (the range
 * <select> or the "Load older findings" button), and re-applies the
 * active chip filters (kept in sync via the `cti:filterchange` event
 * dispatched by app.js). It mirrors the server markup exactly
 * (render_timeline_item / render_run_divider in site/build.py).
 *
 * Windowing is by ACTIVITY (docs/pipeline.md § Entry lifecycle): each
 * briefbook entry carries `activity_at` (max of discovered_at and
 * updated_at), `activity_run_id` (the run that published it, or the run
 * that made its latest changelog record) and `activity_is_update`. An
 * updated entry therefore floats back into the window under the run that
 * updated it, flagged UPD with the record's type + summary.
 *
 * It also keeps the critical alarm header (render_alarm; it follows the
 * reading window), the Action Items list below the feed
 * (render_action_items) and the feed's count line in step with the
 * window, makes each timeline row open its
 * permalink on click (text stays selectable; inner links keep working),
 * and offers a Summaries / Headlines density toggle, remembered per
 * browser. The keys j / k move between findings and o opens one.
 *
 * Since your last visit: the browser remembers the brief's reference time
 * (localStorage only, nothing leaves the browser). When newer content has
 * arrived since the previous visit, the window control offers "since your
 * last visit" and every row whose activity is newer than that visit carries
 * a dot in its rail, so a shift reads exactly what changed. A reload with no new
 * content keeps the same marks.
 *
 * Watch list: every finding on a key the reader watches (localStorage
 * `cti-watch`, kept by app.js from the Watch buttons on entity pages)
 * carries a "watched" badge, matched on its entities[], the product
 * entities its affected products resolve to (`product_keys`) and its CVE
 * ids, and the "Watched only" chip filters the brief to them.
 *
 * Progressive enhancement: without JS the page shows the server-rendered
 * 24 h timeline and every link still works.
 */
(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', init);

  function sitePrefix() {
    var m = document.querySelector('meta[name="cti-site-prefix"]');
    return (m && m.getAttribute('content')) || '';
  }

  var MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  var PRI_LABEL = { critical: 'CRITICAL', high: 'HIGH', notable: 'NOTABLE', routine: 'ROUTINE' };
  var PRI_CLASS = { critical: 'crit', high: 'pri' };
  var PRI_DOT = { critical: 'var(--crit)', high: 'var(--accent)' };

  function pad(n) { return n < 10 ? '0' + n : '' + n; }
  function stamp(d) { return pad(d.getUTCDate()) + ' ' + MONTHS[d.getUTCMonth()] + ' ' + pad(d.getUTCHours()) + ':' + pad(d.getUTCMinutes()) + 'Z'; }
  // Mirrors _rail_stamp_html in site/build.py: the rail stamp breaks
  // date-over-time deliberately, not wherever the gutter runs out.
  function railStamp(d) { return '<span class="d">' + pad(d.getUTCDate()) + ' ' + MONTHS[d.getUTCMonth()] + '</span><span class="t">' + pad(d.getUTCHours()) + ':' + pad(d.getUTCMinutes()) + 'Z</span>'; }
  function esc(s) {
    return String(s == null ? '' : s)
      .replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
      .replaceAll('"', '&quot;').replaceAll("'", '&#39;');
  }
  // Mirrors _strip_md_emphasis in site/build.py: paired markers first.
  function stripEmphasis(s) {
    s = String(s == null ? '' : s)
      .replace(/\*\*([^*\n]+)\*\*/g, '$1')
      .replace(/(^|[^*])\*([^*\n]+)\*(?!\*)/g, '$1$2');
    return s.replaceAll('**', '').trim().replace(/^\*+|\*+$/g, '').trim();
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
        badge.textContent = 'NO NEW RUN FOR ' + Math.floor(ageH) + ' H';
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
    function unseen(e) { return !!lastVisit && activityDate(e) > lastVisit; }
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
    var data = null;

    var select = document.querySelector('[data-window-select]');
    var more = document.querySelector('[data-window-more]');
    var endMsg = document.querySelector('[data-window-end]');
    var alarmEl = document.querySelector('[data-alarm]');
    var actionsEl = document.querySelector('[data-action-items]');

    function passesFilter(e) {
      var s = filterSets;
      if (s.priority.length && s.priority.indexOf(e.priority) < 0) return false;
      if (s.kind.length && s.kind.indexOf(e.kind) < 0) return false;
      if (s.tag.length && !s.tag.some(function (t) { return (e.tags || []).indexOf(t) >= 0; })) return false;
      if (s.region.length && !s.region.some(function (r) { return (e.regions || []).indexOf(r) >= 0; })) return false;
      if (s.watch && s.watch.length && !watchedLabels(e).length) return false;
      return true;
    }

    function relUrl(e) {
      // briefbook url is prefixed for the /brief/ page ("../entries/…/"); strip
      // that and re-apply the live sitePrefix so it resolves anywhere.
      return (e.url || '').replace(/^(\.\.\/)+/, '');
    }

    function badgesHtml(e) {
        var b = ['<span class="b ' + (PRI_CLASS[e.priority] || '') + '">' + esc(PRI_LABEL[e.priority] || String(e.priority).toUpperCase()) + '</span>'];
        if (e.cve_label && e.cve_ids && e.cve_ids.length) {
          b.push('<a class="b cve" href="' + esc(sitePrefix() + 'entities/' + e.cve_ids[0] + '/') + '">' + esc(e.cve_label) + '</a>');
        } else if (e.cve_label) {
          b.push('<span class="b cve">' + esc(e.cve_label) + '</span>');
        }
        if (e.exploited) b.push('<span class="b exp">exploited</span>');
        var wl = watchedLabels(e);
        if (wl.length) b.push('<span class="b watch" title="' + esc('On your watch list: ' + wl.join(', ')) + '">watched</span>');
        if (e.update_count) b.push('<span class="b upd" title="' + esc(e.update_count + ' changelog record' + (e.update_count === 1 ? '' : 's')) + '">updated</span>');
        // Reliability rating — server-rendered badge HTML from briefbook.json
        // (build-time generated by render_classification_badge /
        // render_org_triage_badge, so client and server markup can't drift).
        if (e.classification_html) b.push(e.classification_html);
        if (e.org_triage_html) b.push(e.org_triage_html);
        return '<div class="badges">' + b.join('') + '</div>';
    }

    function sourceLine(e) {
        var srcs = e.sources_min || [];
        if (!srcs.length) return '';
        var bits = srcs.map(function (s) {
          return '<a href="' + esc(s.url) + '" target="_blank" rel="noopener noreferrer">' + esc(s.publisher) + '</a>';
        });
        return '<div class="f-sources"><span class="f-sources__l">Sources:</span> ' + bits.join(' · ') + '</div>';
    }

    var TYPE_LABEL = { update: 'Update', correction: 'Correction', improvement: 'Improvement' };
    var CHANGE_WORD = { update: 'updated ', correction: 'corrected ', improvement: 'improved ' };

    // Headline / summary fields may carry inline **emphasis** (migrated
    // content); render it like the server's _inline_text, drop strays.
    function inline(t) {
      return esc(t).replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>').replace(/\*\*/g, '');
    }

    // Critical alarm header: one compact row per critical entry in the
    // window. Mirrors render_alarm / _alarm_text in site/build.py. It
    // follows the window, never the chip filters: an alarm is not a view.
    function alarmText(e) {
      var ia = e.immediate_action;
      var t = (ia && ia.title && ia.title.trim()) ? ia.title.trim() : (e.headline || e.title || e.id);
      return String(t).replace(/\*\*/g, '');
    }

    function alarmHtml(crit) {
      return crit.map(function (e) {
        var meta = [];
        if (e.cve_label) meta.push(e.cve_label);
        if (e.exploited) meta.push('exploited');
        // Mirrors render_alarm: the last reader-facing change, named.
        var rec = latestRecord(e);
        var lc = e.last_changed_at ? new Date(e.last_changed_at) : activityDate(e);
        meta.push((rec ? (CHANGE_WORD[rec.type || 'update'] || '') : '') + stamp(lc));
        return '<a class="alarm-row" href="' + esc(sitePrefix() + relUrl(e)) + '" data-entry-id="' + esc(e.id) + '">'
          + '<span class="alarm-tag"><span class="adot" aria-hidden="true"></span>Critical</span>'
          + '<span class="alarm-t">' + esc(alarmText(e)) + '</span>'
          + '<span class="alarm-m">' + esc(meta.join(' · ')) + '</span>'
          + '<span class="alarm-go" aria-hidden="true">→</span></a>';
      }).join('');
    }

    // Action Items: every do-now task of the window's findings, highest
    // priority first (actionSortKey), each with a pill to its finding. Mirrors render_action_items in
    // site/build.py; the task text is the server's own rendering
    // (actions_html), its links re-based from data/ onto this page.
    function rebase(h) {
      return String(h || '').replace(/(\shref=")(?:\.\.\/)+/g, '$1' + esc(sitePrefix()));
    }
    // Done marks on the Action Items, kept in this browser only (a static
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
    function actionItemsHtml(list) {
      var rows = [];
      list.forEach(function (e) {
        var url = esc(sitePrefix() + relUrl(e));
        var label = esc(e.action_label || e.title || e.id);
        (e.actions_html || []).forEach(function (h) {
          var k = taskKey(e.id, h), isDone = !!done[k];
          rows.push('<li class="action-list__item' + (isDone ? ' action-list__item--done' : '')
            + '" data-entry-id="' + esc(e.id) + '" data-task-key="' + esc(k) + '">'
            + '<button class="action-done" type="button" aria-pressed="' + isDone + '"'
            + ' title="Mark done (kept in this browser only)"><span class="visually-hidden">Done</span></button>'
            + '<div class="action-list__body">' + rebase(h) + '</div>'
            + '<a class="action-ref" href="' + url + '" aria-label="Open finding: ' + label + '">'
            + '<span class="action-ref__tag">Finding</span>'
            + '<span class="action-ref__label">' + label + '</span>'
            + '<span class="action-ref__go" aria-hidden="true">→</span></a></li>');
        });
      });
      return rows;
    }

    // Section-body order (entry_sort_key): org-lens regions, then
    // priority, then newest first.
    var lens = cfg.lens_regions || [];
    var rank = cfg.priority_rank || {};
    function rankOf(e) { return rank[e.priority] == null ? 2 : rank[e.priority]; }
    function lensOf(e) {
      return (e.regions || []).some(function (r) { return lens.indexOf(r) >= 0; }) ? 0 : 1;
    }
    function sortKey(a, b) {
      var d = lensOf(a) - lensOf(b) || rankOf(a) - rankOf(b);
      if (d) return d;
      var da = a.discovered_at || '', db = b.discovered_at || '';
      if (da !== db) return da < db ? 1 : -1;
      return a.id < b.id ? -1 : 1;
    }
    // Action Items order (action_sort_key): priority first, then org-lens
    // regions, then latest activity.
    function actionSortKey(a, b) {
      var d = rankOf(a) - rankOf(b) || lensOf(a) - lensOf(b);
      if (d) return d;
      var da = a.activity_at || a.discovered_at || '', db = b.activity_at || b.discovered_at || '';
      if (da !== db) return da < db ? 1 : -1;
      return a.id < b.id ? -1 : 1;
    }
    // Rows inside one fire (_live_timeline_html): priority first, then
    // latest activity.
    function byPriority(a, b) {
      var d = rankOf(a) - rankOf(b);
      if (d) return d;
      var da = a.activity_at || a.discovered_at || '', db = b.activity_at || b.discovered_at || '';
      if (da !== db) return da < db ? 1 : -1;
      return a.id < b.id ? 1 : -1;
    }

    function activityDate(e) {
      var a = e.activity_at || e.discovered_at;
      return a ? new Date(a) : refTs;
    }

    function latestRecord(e) {
      var u = e.updates || [];
      return u.length ? u[u.length - 1] : null;
    }

    function runItem(e, isNew) {
      // Mirrors render_timeline_item in site/build.py.
      var isUpd = !!e.activity_is_update;
      var rec = isUpd ? latestRecord(e) : null;
      var d = isUpd ? activityDate(e) : (e.discovered_at ? new Date(e.discovered_at) : refTs);
      var flag = isUpd ? 'UPD' : (isNew ? 'NEW' : '');
      var flagCls = isUpd ? ' flag--upd' : (isNew ? ' flag--new' : '');
      var url = esc(sitePrefix() + relUrl(e));
      var meta = ['<div class="prov tl-meta">'];
      if (e.kind) meta.push('<span>' + esc(e.kind) + '</span>');
      meta.push('<span class="' + esc(e.verification_class || 'p-warn') + '">' + esc(e.verification_label || '') + '</span>');
      if (isUpd && e.discovered_at) meta.push('<span>first published ' + esc(stamp(new Date(e.discovered_at))) + '</span>');
      meta.push('<a class="refs tl-go" href="' + url + '" tabindex="-1" aria-hidden="true">Full analysis <span class="arw">→</span></a></div>');
      var line;
      if (isUpd && rec) {
        var t = rec.type || 'update';
        line = '<p class="tl-sum tl-update tl-update--' + esc(t) + '"><b>' + esc(TYPE_LABEL[t] || 'Update') + '</b> · '
          + inline(rec.summary || '') + '</p>';
      } else {
        line = '<p class="tl-sum">' + inline(e.summary || e.headline || '') + '</p>';
      }
      var isUnseen = unseen(e);
      return '<div class="tl-item' + (isUpd ? ' tl-item--updated' : '') + (isUnseen ? ' tl-item--unseen' : '')
        + '" data-card data-entry-id="' + esc(e.id) + '">'
        + '<div class="tl-rail"><span class="tl-node" style="background:' + (PRI_DOT[e.priority] || 'var(--text-muted)') + '"></span>'
        + '<span class="time">' + railStamp(d) + '</span><span class="flag' + flagCls + '">' + esc(flag) + '</span>'
        + (isUnseen ? '<span class="tl-unseen" title="New since your last visit" aria-hidden="true">●</span>'
          + '<span class="visually-hidden">New since your last visit.</span>' : '')
        + '</div>'
        + '<div class="tl-body">'
        + badgesHtml(e)
        + '<h3 class="tl-title"><a href="' + url + '" title="' + esc(e.title || '') + '">'
        + esc(stripEmphasis(e.headline || e.title || e.id)) + '</a></h3>'
        + line
        + meta.join('')
        + sourceLine(e)
        + '</div></div>';
    }

    function runDivider(label, gap, count, rid, total) {
      // Mirrors render_run_divider in site/build.py. The timestamp label
      // links to the run's detail page (/runs/<run-id>/) when the run id is
      // known, with identical markup and classes otherwise. `total` is the run's
      // in-window count before the chip filters: a run whose findings the
      // filters hide is not a quiet window.
      total = total == null ? count : total;
      var n = total === 0 ? 'quiet window'
        : count === total ? count + ' finding' + (count === 1 ? '' : 's')
        : count + ' of ' + total + ' findings match the filters';
      var g = (gap ? gap + ' · ' : '') + n;
      var cls = count === 0 ? 'tl-run tl-run--quiet' : 'tl-run';
      var lbl = rid
        ? '<a class="rl" href="' + esc(sitePrefix() + 'runs/' + rid + '/') + '" title="Open run details · verification & coverage notes">' + esc(label) + '</a>'
        : '<span class="rl">' + esc(label) + '</span>';
      return '<div class="' + cls + '"><div class="tl-rail rail-e"><span class="runnode"></span></div>'
        + '<div class="run-h">' + lbl + '<span class="rg">· run · ' + esc(g) + '</span></div></div>';
    }

    var SINCE = 'since-last-visit';
    var sinceOpt = null;
    if (select && lastVisit) {
      sinceOpt = document.createElement('option');
      sinceOpt.value = SINCE;
      sinceOpt.textContent = 'since your last visit';
      select.insertBefore(sinceOpt, select.firstChild);
    }

    function render() {
      if (!data) return;
      if (sinceOpt) {
        var nNew = (data.entries || []).filter(unseen).length;
        sinceOpt.textContent = 'since your last visit (' + stamp(lastVisit) + ', ' + nNew + ' new)';
      }
      var since = new Date(refTs.getTime() - hours * 3600000);
      var runsById = {};
      (data.runs || []).forEach(function (r) { if (r.run_id) runsById[r.run_id] = r; });

      // Window membership + ordering are by ACTIVITY: an entry updated inside
      // the window is in the window even if first published long before it.
      var ops = (data.entries || []).filter(function (e) {
        var d = (e.activity_at || e.discovered_at) ? activityDate(e) : null;
        if (!d || d < since || d > refTs) return false;
        return passesFilter(e);
      });
      ops.sort(function (a, b) {
        var da = a.activity_at || a.discovered_at || '', db = b.activity_at || b.discovered_at || '';
        if (da !== db) return da < db ? 1 : -1;
        return a.id < b.id ? 1 : -1;
      });

      // has-older ignores active filters (it's a window boundary, not a filter).
      var hasOlder = (data.entries || []).some(function (e) {
        var d = (e.activity_at || e.discovered_at) ? activityDate(e) : null;
        return d && d < since;
      });

      // Group in-window entries by the run of their latest activity (the
      // publishing run, or the run that made the latest changelog record).
      var byRun = {}, byRunAll = {};
      ops.forEach(function (e) {
        var k = e.activity_run_id || e.run_id || '';
        (byRun[k] = byRun[k] || []).push(e);
      });
      var nWindow = 0;
      (data.entries || []).forEach(function (e) {
        var d = (e.activity_at || e.discovered_at) ? activityDate(e) : null;
        if (!d || d < since || d > refTs) return;
        nWindow += 1;
        var k = e.activity_run_id || e.run_id || '';
        byRunAll[k] = (byRunAll[k] || 0) + 1;
      });

      // EVERY run in the window gets a divider (incl. 0-finding quiet runs),
      // union with any run referenced by an in-window entry.
      var runTs = function (rid) {
        var r = runsById[rid];
        if (r && (r.completed || r.started)) return new Date(r.completed || r.started);
        var es = byRun[rid] || [];
        return es.length ? activityDate(es[0]) : new Date(0);
      };
      var inWindowRuns = (data.runs || []).filter(function (r) {
        if (!r.run_id) return false;
        var t = r.completed || r.started ? new Date(r.completed || r.started) : null;
        return t && t >= since && t <= refTs;
      }).map(function (r) { return r.run_id; });
      var keyset = {};
      inWindowRuns.concat(Object.keys(byRun)).forEach(function (k) { if (k) keyset[k] = 1; });
      var keys = Object.keys(keyset).sort(function (a, b) { return runTs(b) - runTs(a); });
      var firstNonEmpty = keys.filter(function (k) { return (byRun[k] || []).length; })[0];

      var activeCount = filterSets.priority.length + filterSets.kind.length + filterSets.tag.length + filterSets.region.length
        + (filterSets.watch || []).length;
      var html = '';
      if (!keys.length) {
        html = '<div class="section-empty" style="padding:40px 0 0;">'
          + 'No runs in this window' + (activeCount ? ' matching the active filters' : '')
          + '. Load older findings to reach further back.</div>';
      } else {
        var prevTs = null;
        if (activeCount && !ops.length && nWindow) {
          html += '<div class="section-empty" style="padding:24px 0 8px;">No finding in this window matches the active filters ('
            + nWindow + ' hidden). Clear the filters or widen the window.</div>';
        }
        keys.forEach(function (rid) {
          var ts = runTs(rid);
          var gap = '';
          if (prevTs && ts.getTime() > 0) {
            var dh = (prevTs.getTime() - ts.getTime()) / 3600000;
            if (dh >= 1) gap = 'gap ' + Math.round(dh) + 'h';
          }
          if (ts.getTime() > 0) prevTs = ts;
          var items = byRun[rid] || [];
          // Only a run with a record (briefbook runs[]) has a page to link.
          html += runDivider(stamp(ts), gap, items.length, runsById[rid] ? rid : '', byRunAll[rid] || 0);
          // A copy: runTs reads the first row of the activity order.
          items.slice().sort(byPriority).forEach(function (e) { html += runItem(e, rid === firstNonEmpty && !e.activity_is_update); });
        });
      }
      container.innerHTML = html;

      // The alarm follows the reading window, never the chip filters
      // (operator directive 2026-09-29: a very short alarm). Mirrors build.py.
      if (alarmEl) {
        var alarmSince = new Date(refTs.getTime() - hours * 3600000);
        // Keyed on ACTIVITY like the timeline and render_alarm: a correction
        // never re-floats an entry (operator directive 2026-08-28), so an
        // alarm row for an entry the feed below does not carry contradicted
        // the stats line and the Critical chip (site review 2026-12-06).
        var crit = (data.entries || []).filter(function (e) {
          if (e.priority !== 'critical') return false;
          var d = (e.activity_at || e.discovered_at) ? activityDate(e) : null;
          return d && d >= alarmSince && d <= refTs;
        }).sort(sortKey);
        alarmEl.innerHTML = alarmHtml(crit);
        alarmEl.hidden = !crit.length;
      }

      // Action Items follow the window AND the chip filters, like the feed.
      var actRows = actionItemsHtml(ops.slice().sort(actionSortKey));
      if (actionsEl) {
        var actList = actionsEl.querySelector('[data-action-list]');
        var actCount = actionsEl.querySelector('[data-action-count]');
        if (actList) actList.innerHTML = actRows.join('');
        actionCount();
        actionsEl.hidden = !actRows.length;
      }

      var nCrit = 0, nHigh = 0, nUpd = 0, nExp = 0;
      ops.forEach(function (e) {
        if (e.priority === 'critical') nCrit++;
        if (e.priority === 'high') nHigh++;
        if (e.activity_is_update) nUpd++;
        if (e.exploited) nExp++;
      });
      var counts = { total: ops.length, crit: nCrit, high: nHigh, exp: nExp, upd: nUpd, act: actRows.length };
      Object.keys(counts).forEach(function (k) {
        var el = document.querySelector('[data-window-' + k + ']');
        if (!el) return;
        el.textContent = String(counts[k]);
        var chip = el.closest('.fs');
        if (chip) chip.classList.toggle('fs--zero', counts[k] === 0);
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
    // The heading counts open tasks once any is marked done.
    function actionCount() {
      var el = actionsEl && actionsEl.querySelector('[data-action-count]');
      if (!el) return;
      var all = actionsEl.querySelectorAll('[data-action-list] .action-list__item').length;
      var nd = actionsEl.querySelectorAll('[data-action-list] .action-list__item--done').length;
      el.textContent = nd ? '(' + (all - nd) + ' open, ' + nd + ' done)' : '(' + all + ')';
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
    var copyActs = actionsEl && actionsEl.querySelector('[data-copy-actions]');
    if (copyActs && navigator.clipboard && navigator.clipboard.writeText) {
      copyActs.hidden = false;
      copyActs.addEventListener('click', function () {
        var items = actionsEl.querySelectorAll('[data-action-list] .action-list__item');
        var label = select && select.selectedIndex >= 0 ? select.options[select.selectedIndex].textContent : '';
        var lines = ['Action items, ' + (document.title || 'live brief').split('·')[0].trim()
          + (label ? ', ' + label : '') + ', as of ' + stamp(refTs), ''];
        Array.prototype.forEach.call(items, function (li) {
          var body = li.querySelector('.action-list__body');
          var ref = li.querySelector('.action-ref');
          var refLabel = ref && ref.querySelector('.action-ref__label');
          var text = body ? toMd(body).replace(/\s+/g, ' ').trim() : '';
          if (!text) return;
          lines.push((li.classList.contains('action-list__item--done') ? '- [x] ' : '- [ ] ') + text + (ref ? ' (finding: [' + (refLabel ? refLabel.textContent.trim() : 'open') + '](' + ref.href + '))' : ''));
        });
        var original = copyActs.textContent;
        navigator.clipboard.writeText(lines.join('\n') + '\n').then(function () {
          copyActs.textContent = 'Copied ' + (lines.length - 2) + ' item' + (lines.length - 2 === 1 ? '' : 's');
          setTimeout(function () { copyActs.textContent = original; }, 1800);
        });
      });
    }

    function load() {
      fetch(sitePrefix() + (cfg.briefbook_url || 'data/briefbook.json'))
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (j) { if (j) { data = j; render(); } })
        .catch(function () { /* keep the server-rendered timeline */ });
    }

    if (select) select.addEventListener('change', function () {
      hours = select.value === SINCE && lastVisit
        ? (refTs.getTime() - lastVisit.getTime()) / 3600000
        : (parseInt(select.value, 10) || defaultHours);
      render();
    });
    if (more) more.addEventListener('click', function () {
      // From "since your last visit" the window can be fractional: extend
      // from the next whole hour so the control shows a plain value.
      hours = Math.ceil(hours) + 24;
      if (select) {
        var has = Array.prototype.some.call(select.options, function (o) { return parseInt(o.value, 10) === hours; });
        if (!has) {
          // Keep the control honest: the window it shows is the window the
          // timeline renders, even past the preset choices.
          var opt = document.createElement('option');
          opt.value = String(hours);
          opt.textContent = 'last ' + hours + ' h';
          opt.setAttribute('data-extended', '');
          select.appendChild(opt);
        }
        select.value = String(hours);
      }
      render();
    });

    // A timeline row opens its permalink from anywhere on the row. Inner
    // links (CVE badge, title, sources) keep their own targets, a text
    // selection is never hijacked into a navigation, and modifier / middle
    // clicks open a new tab like a real link would.
    function rowLink(ev) {
      var row = ev.target.closest && ev.target.closest('[data-card]');
      if (!row || !container.contains(row)) return null;
      if (ev.target.closest('a, button, input, select, summary, label')) return null;
      var sel = window.getSelection ? String(window.getSelection()) : '';
      if (sel.trim()) return null;
      return row.querySelector('.tl-title a');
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
      if (ev.target.closest('.tl-sum')) pending = setTimeout(go, 280); else go();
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
      var rows = Array.prototype.slice.call(container.querySelectorAll('.tl-item'));
      if (!rows.length) return;
      var act = document.activeElement;
      var cur = act && act.closest ? act.closest('.tl-item') : null;
      var i = cur ? rows.indexOf(cur) : -1;
      if (ev.key === 'o') {
        var go = cur && cur.querySelector('.tl-title a');
        if (go) { ev.preventDefault(); window.location.href = go.href; }
        return;
      }
      var n = ev.key === 'j' ? Math.min(rows.length - 1, i + 1) : Math.max(0, i - 1);
      var link = rows[n].querySelector('.tl-title a');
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
      container.classList.toggle('tl--compact', compact);
      if (viewToggle) {
        Array.prototype.forEach.call(viewToggle.querySelectorAll('[data-view]'), function (b) {
          b.setAttribute('aria-pressed', String(b.getAttribute('data-view') === (compact ? 'compact' : 'full')));
        });
      }
      if (persist) { try { localStorage.setItem(VIEW_KEY, compact ? 'compact' : 'full'); } catch (_) { /* storage blocked */ } }
    }
    if (viewToggle) {
      viewToggle.hidden = false;
      var saved = null;
      try { saved = localStorage.getItem(VIEW_KEY); } catch (_) { saved = null; }
      setView(saved === 'compact' ? 'compact' : 'full', false);
      viewToggle.addEventListener('click', function (ev) {
        var b = ev.target.closest('[data-view]');
        if (b) setView(b.getAttribute('data-view'), true);
      });
    }

    document.addEventListener('cti:filterchange', function (e) {
      if (e.detail && e.detail.sets) { filterSets = e.detail.sets; if (data) render(); }
    });

    load();
  }
})();

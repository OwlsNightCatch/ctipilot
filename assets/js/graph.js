/* graph.js: the /graph/ page.
 *
 * pick.js searches data/graph-names.json. The first pick loads
 * data/graph.json (names, CVEs, techniques and their connections). The view
 * is never everything at once: it is what connects to the starting points,
 * and it grows only when the reader asks (reach, neighbours of a name).
 *
 *   - the drawing: click a name for its facts, double-click for its
 *     neighbours, drag to move, wheel, pinch or the buttons to zoom. On touch
 *     it lets a swipe scroll the page until it is tapped
 *   - the facts and buttons of the picked name stand beside the drawing, its
 *     connections stand below as a list, so everything works by keyboard
 *   - the address holds the view: ?focus=<id>[,<id>][&hops=2|all][&to=<id>]
 *     [&show=entity,cve,technique][&lines=relation,derived]
 *
 * Without a script the page links the pages of the most connected names.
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

  // ---- state ----------------------------------------------------------
  var data = null, dataUrl = '', loading = null;
  var names = [];            // [id, label, type, connections] of every node, for the search
  var nodes = [];            // all nodes: {id,kind,type,label,...,x,y,vx,vy,deg,pinned}
  var nodeById = {};
  var edges = [];            // all edges: {s,t,kind,...} with node refs
  var adj = {};              // id -> [{other, edge}]
  var seeds = [];            // node ids the user named — the view roots
  var reach = 1;             // 1 | 2 | Infinity — BFS depth from the seeds
  var expanded = new Set();  // nodes whose direct neighbours were pulled in
  var extra = new Set();     // individually pulled-in nodes (panel jumps)
  var layers = { entity: true, cve: true, technique: false };
  var edgeClasses = { relation: true, derived: true };
  var visN = [], visE = [], visSet = new Set();   // cached visible subgraph
  var selected = null;       // node id
  var pathEnd = null;        // second node id (shift-click)
  var pathIds = null;        // Set of ids on the traced path
  var pathEdgeSet = null;
  var hovered = null;
  var view = { x: 0, y: 0, k: 1 };   // pan/zoom transform
  var canvas, ctx, panel, statusEl, noteEl, shell, seedBox, stage, listBox, picker;
  var typeWords = {};        // what the reader calls each type
  var nexusWords = {};       // and each nexus
  var autoFit = true;        // the view follows the layout until the reader moves it
  var CONN_CAP = 40, listAll = false;
  var dpr = Math.max(1, window.devicePixelRatio || 1);
  var simTimer = null, alpha = 0;
  var colors = {};
  var pathPick = false;      // "path to…" armed: the next node picked ends the path
  var engaged = false;       // touch: the canvas owns one-finger drags (see setEngaged)

  var ZOOM_MIN = 0.08, ZOOM_MAX = 6, ZOOM_STEP = 1.35;

  /* Touch screens get touch wording: there is no hover, no wheel and no
     shift key there. A hybrid laptop reports hover and keeps mouse copy. */
  function touchUI() {
    return !!(window.matchMedia && window.matchMedia('(hover: none)').matches);
  }
  function hintDefault() {
    return touchUI()
      ? 'Tap a point for its name and facts, twice for its neighbours. Tap the graph once to move and zoom it.'
      : 'Click a point for its name and facts, double-click for its neighbours. Drag to move.';
  }
  function count(n, one, many) { return n + ' ' + (n === 1 ? one : many || one + 's'); }
  function day(iso) {
    var t = new Date(String(iso).slice(0, 10) + 'T00:00:00Z');
    return isNaN(t) ? esc(iso) : '<time datetime="' + esc(String(iso).slice(0, 10)) + '">' + t.getUTCDate() + ' '
      + 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ')[t.getUTCMonth()] + ' ' + t.getUTCFullYear() + '</time>';
  }

  function init() {
    shell = document.querySelector('[data-graph-shell]');
    var cfgEl = document.getElementById('graph-config');
    if (!shell || !cfgEl) return;
    var cfg = JSON.parse(cfgEl.textContent);
    typeWords = cfg.types;
    nexusWords = cfg.nexus || {};
    canvas = shell.querySelector('[data-graph-canvas]');
    stage = shell.querySelector('[data-graph-stage]');
    panel = shell.querySelector('[data-graph-panel]');
    statusEl = shell.querySelector('[data-graph-status]');
    noteEl = document.querySelector('[data-graph-note]');
    listBox = document.querySelector('[data-graph-connections]');
    var box = document.querySelector('[data-picker]');
    seedBox = box.querySelector('[data-picks]');
    if (!canvas.getContext) return;
    ctx = canvas.getContext('2d');
    readColors();
    // The colours follow the page when the reader changes them.
    new MutationObserver(function () { readColors(); draw(); })
      .observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    var mq = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)');
    if (mq && mq.addEventListener) mq.addEventListener('change', function () { readColors(); draw(); });

    dataUrl = cfg.data_url;
    wire();
    picker = window.sitePicker(box, {
      none: 'No name fits. Try another spelling.',
      search: function (terms) {
        return names.filter(function (n) {
          var hay = (n[1] + ' ' + n[0]).toLowerCase();
          return terms.every(function (t) { return hay.indexOf(t) !== -1; });
        }).sort(function (a, b) { return b[3] - a[3]; }).map(function (n) {
          return { id: n[0], name: n[1], note: (typeWords[n[2]] || n[2]) + ', ' + count(n[3], 'connection') };
        });
      },
      choose: function (id) { whenLoaded(function () { addSeed(id); selectNode(id, true); toPanel(); }); }
    });
    getJson(cfg.names_url).then(function (p) { names = p.nodes || []; }, failed);
    if (new URLSearchParams(location.search).get('focus')) whenLoaded(restoreFromUrl);
  }

  function getJson(url) {
    return fetch(sitePrefix() + url, { credentials: 'omit' })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); });
  }
  function note(text) { noteEl.textContent = text; }
  function failed() { note('The graph could not be loaded. Reload the page to try again. The names below still work.'); }

  /* The search needs only the names. The connections (several megabytes)
     load with the first pick. */
  function whenLoaded(fn) {
    if (data) { fn(); return; }
    note('Loading the connections…');
    if (!loading) loading = getJson(dataUrl).then(function (payload) { data = payload; build(); });
    loading.then(function () { note(''); fn(); }).catch(function () { loading = null; failed(); });
  }

  /* A chip is on or off for the eye (its colour) and for a screen reader. */
  function press(attr, value, on) {
    var b = shell.querySelector('[data-graph-' + attr + '="' + value + '"]');
    if (b) b.setAttribute('aria-pressed', String(on));
  }
  function pressReach() {
    ['1', '2', 'all'].forEach(function (r) { press('reach', r, r === (reach === Infinity ? 'all' : String(reach))); });
  }

  function readColors() {
    var cs = getComputedStyle(document.documentElement);
    function token(name) { return cs.getPropertyValue(name).trim(); }
    Object.keys(typeWords).forEach(function (t) { colors[t] = token('--g-' + t); });
    colors.text = token('--text');
    colors.muted = token('--text-muted');
    colors.bg = token('--bg');
    colors.font = token('--sans');
    colors.size = parseFloat(token('--t-chart')) || 13;
  }

  function build() {
    nodes = (data.nodes || []).map(function (n) {
      return Object.assign({}, n, {
        x: 0, y: 0, vx: 0, vy: 0, deg: 0, pinned: false, placed: false
      });
    });
    nodeById = Object.create(null);   // an address can ask for "constructor"
    nodes.forEach(function (n) { nodeById[n.id] = n; });
    edges = [];
    adj = Object.create(null);
    (data.edges || []).forEach(function (e) {
      var s = nodeById[e.source], t = nodeById[e.target];
      if (!s || !t) return;
      var re = Object.assign({}, e, { s: s, t: t });
      edges.push(re);
      (adj[s.id] = adj[s.id] || []).push({ other: t, edge: re });
      (adj[t.id] = adj[t.id] || []).push({ other: s, edge: re });
      if (e.kind !== 'technique') { s.deg++; t.deg++; }
    });
  }

  // ---- visibility: seeded reachability ---------------------------------
  function layerOk(n) { return !!layers[n.kind]; }
  function edgeClassOk(e) {
    return e.kind === 'relation' ? edgeClasses.relation : edgeClasses.derived;
  }
  function traversable(e) { return edgeClassOk(e) && layerOk(e.s) && layerOk(e.t); }

  function refreshVisible() {
    var opened = shell.hidden && seeds.length > 0;
    shell.hidden = !seeds.length;
    if (opened) resize();
    visSet = new Set();
    var rooted = seeds.filter(function (id) { return nodeById[id]; });
    if (rooted.length) {
      // BFS from every seed over traversable edges, bounded by `reach`.
      var depth = {};
      var q = [];
      rooted.forEach(function (id) {
        if (!layerOk(nodeById[id])) {
          // A seed always shows, even if its layer is toggled off …
          layers[nodeById[id].kind] = true;
          press('layer', nodeById[id].kind, true);
        }
        depth[id] = 0; q.push(id); visSet.add(id);
      });
      while (q.length) {
        var cur = q.shift();
        if (depth[cur] >= reach) continue;
        var neigh = adj[cur] || [];
        for (var i = 0; i < neigh.length; i++) {
          var e = neigh[i];
          if (!traversable(e.edge)) continue;
          var o = e.other.id;
          if (visSet.has(o)) continue;
          visSet.add(o);
          depth[o] = depth[cur] + 1;
          q.push(o);
        }
      }
      // user-driven growth: nodes explicitly pulled in one by one — a
      // deliberate pick always shows, even when its layer is toggled off
      // (the layer toggles govern automatic reachability, not explicit
      // choices).
      extra.forEach(function (id) {
        if (nodeById[id]) visSet.add(id);
      });
      // … and expansions: a visible node's direct neighbours join the
      // view. Insertion order matters (each expansion may make the next
      // expandable node visible), so iterate until stable.
      var grew = true;
      while (grew) {
        grew = false;
        expanded.forEach(function (id) {
          if (!visSet.has(id)) return;
          (adj[id] || []).forEach(function (a) {
            if (!traversable(a.edge)) return;
            if (!visSet.has(a.other.id)) { visSet.add(a.other.id); grew = true; }
          });
        });
      }
    }
    visN = nodes.filter(function (n) { return visSet.has(n.id); });
    // Every edge between two visible nodes draws (visSet membership
    // already encodes the layer rules) — a visible pair must never show
    // without its connection.
    visE = edges.filter(function (e) {
      return visSet.has(e.s.id) && visSet.has(e.t.id) && edgeClassOk(e);
    });
    placeNew();
    if (selected && !visSet.has(selected)) { selected = null; showPanel(null); }
    if (pathIds) {
      var ok = true;
      pathIds.forEach(function (id) { if (!visSet.has(id)) ok = false; });
      if (!ok) { pathEnd = null; pathIds = null; pathEdgeSet = null; }
    }
    renderSeedChips();
    updateStatus();
    layout(true);
  }

  function placeNew() {
    // Deterministic spiral placement for nodes entering the view, highest
    // degree first; already-placed nodes keep their position.
    var golden = Math.PI * (3 - Math.sqrt(5));
    var fresh = visN.filter(function (n) { return !n.placed; });
    fresh.sort(function (a, b) { return b.deg - a.deg || (a.id < b.id ? -1 : 1); });
    var base = visN.length - fresh.length;
    fresh.forEach(function (n, i) {
      var k = base + i + 1;
      var r = 34 * Math.sqrt(k);
      n.x = r * Math.cos(k * golden);
      n.y = r * Math.sin(k * golden);
      n.placed = true;
    });
  }

  function updateStatus() {
    statusEl.textContent = !seeds.length ? '' : count(visN.length, 'name') + ', ' + count(visE.length, 'connection') + '. ' + hintDefault();
  }

  function renderSeedChips() {
    var start = document.querySelector('[data-graph-start]');
    if (start) start.hidden = seeds.length > 0;
    seedBox.hidden = !seeds.length;
    seedBox.innerHTML = seeds.map(function (id) {
      var label = esc((nodeById[id] || { label: id }).label);
      return '<li class="pick"><a href="' + pageOf(nodeById[id] || { id: id }) + '">' + label + '</a>'
        + '<button class="icon i-close" type="button" data-seed-remove="' + esc(id) + '" aria-label="Remove ' + label + '"></button></li>';
    }).join('');
  }
  /* A technique is known by its name, not by its number. */
  function nameOf(n) { return n.kind === 'technique' && n.title ? n.label + ' ' + n.title : n.label || n.id; }
  /* The address of a name, ready for an attribute. */
  function pageOf(n) {
    return esc(sitePrefix() + (n.at || (n.kind === 'technique' ? 'attack/#' + encodeURIComponent(n.id) : 'entities/' + encodeURIComponent(n.id) + '/')));
  }

  // ---- force layout (visible subgraph only) -----------------------------
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function layout(restart) {
    if (restart) alpha = 1;
    if (simTimer) return;
    // Reduced motion: settle first, then draw once.
    if (still) { while (alpha > 0.02 && visN.length) { tick(); alpha *= 0.94; } show(); return; }
    var step = function () {
      tick();
      show();
      alpha *= 0.97;
      if (alpha > 0.02 && visN.length) { simTimer = requestAnimationFrame(step); }
      else { simTimer = null; show(); }
    };
    simTimer = requestAnimationFrame(step);
  }

  function show() { if (autoFit) fitView(); else draw(); }

  function tick() {
    var vn = visN, ve = visE;
    var i, j, n, m, dx, dy, d2, d, f;
    var CELL = 160;
    var grid = {};
    for (i = 0; i < vn.length; i++) {
      n = vn[i];
      var gk = Math.floor(n.x / CELL) + ':' + Math.floor(n.y / CELL);
      (grid[gk] = grid[gk] || []).push(n);
    }
    var K = 2600 * alpha;
    for (i = 0; i < vn.length; i++) {
      n = vn[i];
      var gx = Math.floor(n.x / CELL), gy = Math.floor(n.y / CELL);
      for (var ox = -1; ox <= 1; ox++) {
        for (var oy = -1; oy <= 1; oy++) {
          var bucket = grid[(gx + ox) + ':' + (gy + oy)];
          if (!bucket) continue;
          for (j = 0; j < bucket.length; j++) {
            m = bucket[j];
            if (m === n) continue;
            dx = n.x - m.x; dy = n.y - m.y;
            d2 = dx * dx + dy * dy;
            if (d2 < 1) { d2 = 1; dx = (Math.random() - 0.5); dy = (Math.random() - 0.5); }
            if (d2 > CELL * CELL * 2.25) continue;
            f = K / d2;
            n.vx += dx * f; n.vy += dy * f;
          }
        }
      }
      n.vx -= n.x * 0.012 * alpha;
      n.vy -= n.y * 0.012 * alpha;
    }
    var LINK = 120;
    for (i = 0; i < ve.length; i++) {
      var e = ve[i];
      dx = e.t.x - e.s.x; dy = e.t.y - e.s.y;
      d = Math.sqrt(dx * dx + dy * dy) || 1;
      var target = e.kind === 'relation' ? LINK * 0.8 : LINK * 1.25;
      f = (d - target) / d * 0.06 * alpha * (e.kind === 'relation' ? 2 : 1);
      var fx = dx * f, fy = dy * f;
      e.s.vx += fx; e.s.vy += fy;
      e.t.vx -= fx; e.t.vy -= fy;
    }
    for (i = 0; i < vn.length; i++) {
      n = vn[i];
      if (n.pinned || n === dragNode) { n.vx = 0; n.vy = 0; continue; }
      n.x += Math.max(-30, Math.min(30, n.vx));
      n.y += Math.max(-30, Math.min(30, n.vy));
      n.vx *= 0.6; n.vy *= 0.6;
    }
  }

  // ---- rendering ------------------------------------------------------
  function nodeRadius(n) {
    var base = n.kind === 'technique' ? 3.5 : 4.5;
    return base + Math.min(14, Math.sqrt((n.entries || 0) + n.deg) * 1.6);
  }

  /* The outline of a name: a CVE is a square, a technique a triangle, all
     others are round, as in the legend. */
  function shape(n, r) {
    ctx.beginPath();
    if (n.kind === 'cve') ctx.rect(n.x - r * .9, n.y - r * .9, r * 1.8, r * 1.8);
    else if (n.kind === 'technique') {
      ctx.moveTo(n.x, n.y - r * 1.2); ctx.lineTo(n.x + r * 1.1, n.y + r * .8); ctx.lineTo(n.x - r * 1.1, n.y + r * .8); ctx.closePath();
    } else ctx.arc(n.x, n.y, r, 0, Math.PI * 2);
  }

  function draw() {
    if (!ctx) return;
    var w = canvas.width / dpr, h = canvas.height / dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);

    if (!visN.length) {
      return;
    }

    ctx.translate(w / 2 + view.x, h / 2 + view.y);
    ctx.scale(view.k, view.k);

    var focusSet = null;
    if (hovered || selected) {
      focusSet = new Set();
      var fid = hovered || selected;
      focusSet.add(fid);
      (adj[fid] || []).forEach(function (a) {
        if (visSet.has(a.other.id) && edgeClassOk(a.edge)) focusSet.add(a.other.id);
      });
      if (pathIds) pathIds.forEach(function (id) { focusSet.add(id); });
    }

    var ve = visE;
    for (var i = 0; i < ve.length; i++) {
      var e = ve[i];
      var onPath = pathIds && pathEdgeSet && pathEdgeSet.has(e);
      var dimmed = focusSet && !onPath &&
        !(focusSet.has(e.s.id) && focusSet.has(e.t.id));
      ctx.beginPath();
      ctx.moveTo(e.s.x, e.s.y);
      ctx.lineTo(e.t.x, e.t.y);
      if (e.kind === 'relation') {
        ctx.setLineDash([]);
        ctx.strokeStyle = onPath ? colors.text : colors.text;
        ctx.lineWidth = (onPath ? 2.4 : 1.4) / view.k;
      } else {
        ctx.setLineDash([4 / view.k, 4 / view.k]);
        ctx.strokeStyle = onPath ? colors.text : colors.muted;
        ctx.lineWidth = (onPath ? 2.2 : Math.min(2.5, 0.7 + (e.count || 1) * 0.25)) / view.k;
      }
      ctx.globalAlpha = dimmed ? 0.18 : (e.kind === 'relation' ? 0.9 : 0.65);
      ctx.stroke();
      ctx.setLineDash([]);
      if (e.kind === 'relation' && !e.symmetric && !dimmed && view.k > 0.35) {
        drawArrow(e, onPath ? colors.text : colors.text);
      }
    }
    ctx.globalAlpha = 1;

    var vn = visN;
    for (i = 0; i < vn.length; i++) {
      var n = vn[i];
      var r = nodeRadius(n);
      var dim = focusSet && !focusSet.has(n.id);
      shape(n, r);
      ctx.fillStyle = colors[n.type] || colors.muted;
      ctx.globalAlpha = dim ? 0.4 : 1;
      ctx.fill();
      if (n.kind === 'cve' && n.exploited) {
        shape(n, r + 3 / view.k);
        ctx.strokeStyle = colors.cve;
        ctx.lineWidth = 1.6 / view.k;
        ctx.stroke();
      }
      if (seeds.indexOf(n.id) !== -1) {
        ctx.beginPath();
        ctx.arc(n.x, n.y, r + 5 / view.k, 0, Math.PI * 2);
        ctx.strokeStyle = colors[n.type] || colors.muted;
        ctx.setLineDash([3 / view.k, 3 / view.k]);
        ctx.lineWidth = 1.4 / view.k;
        ctx.stroke();
        ctx.setLineDash([]);
      }
      if (n.id === selected || n.id === pathEnd) {
        ctx.beginPath();
        ctx.arc(n.x, n.y, r + 3.5 / view.k, 0, Math.PI * 2);
        ctx.strokeStyle = colors.text;
        ctx.lineWidth = 2 / view.k;
        ctx.stroke();
      }
      if (n.pinned && !dim) {
        ctx.beginPath();
        ctx.arc(n.x, n.y, 1.6 / view.k, 0, Math.PI * 2);
        ctx.fillStyle = colors.bg;
        ctx.fill();
      }
    }
    ctx.globalAlpha = 1;

    // The words: the chosen names always, then the most connected ones, each
    // where it covers no other word. The list below names them all.
    ctx.font = (colors.size / view.k) + 'px ' + colors.font;
    ctx.textBaseline = 'middle';
    function must(n) {
      return n.id === hovered || n.id === selected || n.id === pathEnd || seeds.indexOf(n.id) !== -1 || (pathIds && pathIds.has(n.id));
    }
    var taken = [], tall = colors.size * 1.2 / view.k;
    vn.filter(function (n) { return !focusSet || focusSet.has(n.id); })
      .sort(function (a, b) { return (must(b) ? 1 : 0) - (must(a) ? 1 : 0) || b.deg - a.deg; })
      .forEach(function (n) {
        var label = n.label || n.id;
        if (label.length > 34) label = label.slice(0, 32).trim() + '…';
        var x = n.x + nodeRadius(n) + 4 / view.k, wide = ctx.measureText(label).width;
        // At the right edge the word stands left of its name.
        if (w / 2 + view.x + (x + wide) * view.k > w) x = Math.max(n.x - nodeRadius(n) - 4 / view.k - wide, (4 - w / 2 - view.x) / view.k);
        var box = { l: x, r: x + wide, t: n.y - tall / 2, b: n.y + tall / 2 };
        if (!must(n) && taken.some(function (o) { return box.l < o.r && box.r > o.l && box.t < o.b && box.b > o.t; })) return;
        taken.push(box);
        ctx.lineWidth = 3 / view.k;
        ctx.strokeStyle = colors.bg;
        ctx.strokeText(label, x, n.y);
        ctx.fillStyle = colors.text;
        ctx.fillText(label, x, n.y);
      });
  }

  function drawArrow(e, color) {
    var dx = e.t.x - e.s.x, dy = e.t.y - e.s.y;
    var d = Math.sqrt(dx * dx + dy * dy) || 1;
    var ux = dx / d, uy = dy / d;
    var tipX = e.t.x - ux * (nodeRadius(e.t) + 2), tipY = e.t.y - uy * (nodeRadius(e.t) + 2);
    var size = 6 / view.k;
    ctx.beginPath();
    ctx.moveTo(tipX, tipY);
    ctx.lineTo(tipX - ux * size - uy * size * 0.5, tipY - uy * size + ux * size * 0.5);
    ctx.lineTo(tipX - ux * size + uy * size * 0.5, tipY - uy * size - ux * size * 0.5);
    ctx.closePath();
    ctx.fillStyle = color;
    ctx.fill();
  }

  // ---- hit testing / coordinates --------------------------------------
  function toWorld(px, py) {
    var w = canvas.width / dpr, h = canvas.height / dpr;
    return {
      x: (px - w / 2 - view.x) / view.k,
      y: (py - h / 2 - view.y) / view.k
    };
  }

  function nodeAt(px, py) {
    var p = toWorld(px, py);
    var best = null, bestD = Infinity;
    for (var i = 0; i < visN.length; i++) {
      var n = visN[i];
      var dx = n.x - p.x, dy = n.y - p.y;
      var r = nodeRadius(n) + 4 / view.k;
      var d2 = dx * dx + dy * dy;
      if (d2 < r * r && d2 < bestD) { best = n; bestD = d2; }
    }
    return best;
  }

  // ---- shortest path ---------------------------------------------------
  function tracePath(a, b) {
    var prev = {}, prevEdge = {}, seen = {}; seen[a] = true;
    var q = [a];
    var visEdgeSet = new Set(visE);
    while (q.length) {
      var cur = q.shift();
      if (cur === b) break;
      var neigh = adj[cur] || [];
      for (var i = 0; i < neigh.length; i++) {
        var o = neigh[i].other.id;
        if (seen[o] || !visEdgeSet.has(neigh[i].edge)) continue;
        seen[o] = true;
        prev[o] = cur; prevEdge[o] = neigh[i].edge;
        q.push(o);
      }
    }
    if (!seen[b]) return null;
    var ids = new Set([b]), edgeSet = new Set();
    var cur2 = b;
    while (cur2 !== a) {
      edgeSet.add(prevEdge[cur2]);
      cur2 = prev[cur2];
      ids.add(cur2);
    }
    return { ids: ids, edges: edgeSet };
  }

  // ---- the picked name: facts and buttons beside the drawing -----------
  function edgeExplain(e, fromId) {
    function finding(id) {
      return '<a href="' + sitePrefix() + 'entries/' + esc(id) + '/" title="' + esc(id.split('/')[1].replace(/-/g, ' ')) + '">finding of ' + day(id) + '</a>';
    }
    if (e.kind === 'relation') {
      return '<span>' + esc(e.symmetric || e.s.id === fromId ? e.label : e.inverse) + '</span>'
        + (e.entry ? ' <span class="muted">' + finding(e.entry) + '</span>' : '') + (e.note ? '<p class="small">' + esc(e.note) + '</p>' : '');
    }
    var all = e.entries || [], n = e.count || all.length || 1;
    return '<span class="muted">' + (e.kind === 'technique' ? 'shown in ' : 'both in ') + count(n, 'finding')
      + (all.length ? ', ' + (n > 1 ? 'such as the ' : 'the ') + finding(all[0]) : '') + '</span>';
  }

  function showPanel(n) {
    listBox.hidden = !n;
    panel.innerHTML = '';
    if (!n) return;
    var conns = (adj[n.id] || []).filter(function (a) { return edgeClassOk(a.edge); }).sort(function (a, b) {
      return (a.edge.kind === 'relation' ? 0 : 1) - (b.edge.kind === 'relation' ? 0 : 1) || (b.edge.count || 0) - (a.edge.count || 0);
    });
    // What "Add neighbours" would add: names that are not drawn yet and that
    // the chips allow.
    var more = new Set();
    conns.forEach(function (a) { if (!visSet.has(a.other.id) && traversable(a.edge)) more.add(a.other.id); });
    var facts = [typeWords[n.type] || n.type];
    if (n.nexus) facts.push(nexusWords[n.nexus] || n.nexus);
    if (n.kind === 'cve' && n.exploited) facts.push('exploited');
    if (n.entries) facts.push(count(n.entries, 'finding'));
    function btn(attr, text, on) {
      return '<button class="btn" type="button" data-' + attr + '="' + esc(n.id) + '"' + (on === undefined ? '' : ' aria-pressed="' + on + '"') + '>' + text + '</button>';
    }
    panel.innerHTML = '<h2 tabindex="-1">' + esc(n.label) + '</h2>'
      + (n.title && n.title !== n.label ? '<p>' + esc(n.title) + '</p>' : '')
      + '<p>' + esc(facts.join(', ')) + '</p>'
      + (n.first ? '<p>' + day(n.first) + (n.last && n.last !== n.first ? ' to ' + day(n.last) : '') + '</p>' : '')
      + '<div class="btns"><a class="btn" href="' + pageOf(n) + '">Open page</a>'
      + (more.size ? btn('expand', 'Add ' + count(more.size, 'neighbour')) : '')
      + btn('path-start', pathPick ? 'Cancel path' : 'Path to')
      + (seeds.length === 1 && seeds[0] === n.id ? '' : btn('reseed', 'Start here'))
      + (seeds.indexOf(n.id) === -1 ? btn('seed-add', 'Add as start') : '')
      + (n.pinned ? btn('pin', 'Let it move') : '') + '</div>';
    listBox.querySelector('[data-graph-count]').textContent = count(conns.length, 'connection') + ' of ' + n.label;
    var shown = listAll ? conns : conns.slice(0, CONN_CAP);
    listBox.querySelector('[data-graph-list]').innerHTML = shown.map(function (a) {
      return '<li><button type="button" data-jump="' + esc(a.other.id) + '">' + esc(nameOf(a.other)) + '</button> ' + edgeExplain(a.edge, n.id) + '</li>';
    }).join('') + (shown.length < conns.length
      ? '<li><button type="button" data-list-all>Show all ' + conns.length + ' connections</button></li>' : '')
      || '<li>No connection of the chosen kinds.</li>';
  }
  /* The keyboard goes on at the picked name, and the drawing is in view. */
  function toPanel() {
    var h = panel.querySelector('h2');
    if (h) h.focus({ preventScroll: true });
    var top = shell.getBoundingClientRect().top;
    if (top < 0 || top > window.innerHeight * .6) shell.scrollIntoView({ block: 'start' });
  }

  // ---- interactions ----------------------------------------------------
  var dragNode = null, panning = false, lastPos = null, moved = false, downPos = null;
  var downScrollY = 0;       // page scroll at pointerdown: a touch that scrolled the page is not a graph gesture
  var pointers = new Map();  // pointers currently down on the canvas: id -> {x, y}
  var pinch = null;          // {d, m}: finger distance + midpoint while two are down
  var gesture = false;       // a multi-finger gesture owns the pointers until all lift

  /* Zoom by `factor` about canvas point (px, py), which stays put. The
     factor is re-derived after clamping so the anchor never drifts at the
     zoom limits. */
  function zoomAt(px, py, factor) {
    var w = canvas.width / dpr, h = canvas.height / dpr;
    var k = Math.max(ZOOM_MIN, Math.min(ZOOM_MAX, view.k * factor));
    var f = k / view.k;
    var mx = px - w / 2, my = py - h / 2;
    view.x = mx - (mx - view.x) * f;
    view.y = my - (my - view.y) * f;
    view.k = k;
    autoFit = false;
  }

  function zoomBy(factor) {
    zoomAt(canvas.width / dpr / 2, canvas.height / dpr / 2, factor);
    draw();
  }

  /* Fit every drawn name into the canvas, with room for the words right of it. */
  function fitView() {
    if (!visN.length) return;
    var minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    visN.forEach(function (n) {
      var r = nodeRadius(n);
      minX = Math.min(minX, n.x - r); maxX = Math.max(maxX, n.x + r);
      minY = Math.min(minY, n.y - r); maxY = Math.max(maxY, n.y + r);
    });
    var w = canvas.width / dpr, h = canvas.height / dpr;
    // The buttons stand at the top right. On a wide drawing they lie beside the names, on a phone above them.
    var off = w < 500 ? 40 : 130, pad = 30, top = w < 500 ? stage.querySelector('.zoom').offsetTop + stage.querySelector('.zoom').offsetHeight : 0;
    var k = Math.min((w - off - 2 * pad) / Math.max(1, maxX - minX),
                     (h - top - 2 * pad) / Math.max(1, maxY - minY));
    view.k = Math.max(ZOOM_MIN, Math.min(1.4, k));
    view.x = -((minX + maxX) / 2) * view.k - off / 2;
    view.y = -((minY + maxY) / 2) * view.k + top / 2;
    draw();
  }

  /* Touch: until the reader taps the graph, the canvas lets a vertical
     one-finger swipe scroll the page (CSS touch-action: pan-y), so a graph
     filling most of a phone screen never traps the page. A tap engages it
     (touch-action: none: drag pans, pinch zooms); touching anything
     outside the stage hands the page back. Mouse input never needs this. */
  function setEngaged(on) {
    if (engaged === on || !stage) return;
    engaged = on;
    stage.classList.toggle('is-engaged', on);
  }

  function pinchState() {
    var ps = [];
    pointers.forEach(function (p) { ps.push(p); });
    var a = ps[0], b = ps[1];
    return {
      d: Math.max(1, Math.sqrt((a.x - b.x) * (a.x - b.x) + (a.y - b.y) * (a.y - b.y))),
      m: { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }
    };
  }

  function endPointerDrag() { dragNode = null; panning = false; lastPos = null; downPos = null; }

  function wire() {
    window.addEventListener('resize', function () { resize(); show(); });

    canvas.addEventListener('pointerdown', function (ev) {
      if (ev.pointerType === 'mouse' && ev.button !== 0) return;
      try { canvas.setPointerCapture(ev.pointerId); } catch (_) { /* pointer already gone */ }
      var p = { x: ev.offsetX, y: ev.offsetY };
      pointers.set(ev.pointerId, p);
      if (pointers.size >= 2) {
        // A second finger turns the gesture into a pinch: whatever the
        // first finger started (pan, node drag) stops where it is.
        endPointerDrag();
        gesture = true; moved = true;
        pinch = pointers.size === 2 ? pinchState() : null;
        return;
      }
      gesture = false;
      var n = nodeAt(p.x, p.y);
      moved = false;
      lastPos = p; downPos = p;
      downScrollY = window.scrollY;
      if (n) { dragNode = n; } else { panning = true; }
    });
    canvas.addEventListener('pointermove', function (ev) {
      var p = { x: ev.offsetX, y: ev.offsetY };
      if (pointers.has(ev.pointerId)) pointers.set(ev.pointerId, p);
      if (gesture) {
        if (pinch && pointers.size === 2) {
          var next = pinchState();
          zoomAt(next.m.x, next.m.y, next.d / pinch.d);
          view.x += next.m.x - pinch.m.x;
          view.y += next.m.y - pinch.m.y;
          pinch = next;
          draw();
        }
        return;
      }
      // The browser is scrolling the page with this finger (the canvas
      // is not engaged yet): the graph stays where it is.
      if (ev.pointerType !== 'mouse' && !engaged && (dragNode || panning) &&
          Math.abs(window.scrollY - downScrollY) > 1) {
        endPointerDrag(); moved = true;
        return;
      }
      // A tap is never a drag: a finger jitters a few pixels while it
      // rests, which used to pin the node instead of selecting it.
      // Before the canvas is engaged a touch waits past the browser's own
      // scroll slop, so a vertical swipe hands over to the page scroll
      // (pointercancel) before the graph has moved at all.
      if ((dragNode || panning) && downPos && !moved) {
        var slop = ev.pointerType === 'mouse' ? 3 : (engaged ? 8 : 18);
        if (Math.abs(p.x - downPos.x) < slop && Math.abs(p.y - downPos.y) < slop) return;
        moved = true;
        autoFit = false;
      }
      if (dragNode) {
        var wp = toWorld(p.x, p.y);
        dragNode.x = wp.x; dragNode.y = wp.y;
        alpha = Math.max(alpha, 0.12);
        layout(false);
        return;
      }
      if (panning && lastPos) {
        view.x += p.x - lastPos.x;
        view.y += p.y - lastPos.y;
        lastPos = p;
        draw();
        return;
      }
      if (ev.pointerType === 'touch') return;   // a finger has no hover
      var h = nodeAt(p.x, p.y);
      var hid = h ? h.id : null;
      if (hid !== hovered) {
        hovered = hid;
        canvas.style.cursor = h ? 'pointer' : 'grab';
        draw();
      }
    });
    canvas.addEventListener('pointerup', function (ev) {
      pointers.delete(ev.pointerId);
      if (gesture) {
        pinch = pointers.size === 2 ? pinchState() : null;
        if (!pointers.size) gesture = false;
        return;
      }
      if (ev.pointerType !== 'mouse') {
        // A touch that scrolled the page was a page scroll, not a tap on
        // the graph: it neither engages the canvas nor selects anything.
        if (Math.abs(window.scrollY - downScrollY) > 1) { endPointerDrag(); return; }
        setEngaged(true);
      }
      if (dragNode && moved) { dragNode.pinned = true; }
      var wasDrag = moved;
      var n = dragNode || (wasDrag ? null : nodeAt(ev.offsetX, ev.offsetY));
      endPointerDrag();
      if (wasDrag || !n) { if (!n && !wasDrag && (pathPick || pathIds)) { dropPath(); } return; }
      if ((ev.shiftKey || pathPick) && selected && selected !== n.id) {
        setPath(selected, n.id);
      } else {
        selectNode(n.id);
      }
    });
    // The browser took the touch over (page scroll): drop the gesture
    // without treating it as a click or a drag.
    canvas.addEventListener('pointercancel', function (ev) {
      pointers.delete(ev.pointerId);
      pinch = pointers.size === 2 ? pinchState() : null;
      if (!pointers.size) gesture = false;
      endPointerDrag();
      moved = false;
    });
    canvas.addEventListener('pointerleave', function (ev) {
      if (ev.pointerType === 'mouse' && hovered && !dragNode && !panning) { hovered = null; draw(); }
    });
    canvas.addEventListener('dblclick', function (ev) {
      var n = nodeAt(ev.offsetX, ev.offsetY);
      if (n) expandNode(n.id);
    });
    canvas.addEventListener('wheel', function (ev) {
      ev.preventDefault();
      zoomAt(ev.offsetX, ev.offsetY, Math.exp(-ev.deltaY * 0.0012));
      draw();
    }, { passive: false });
    document.addEventListener('pointerdown', function (ev) {
      if (engaged && stage && !stage.contains(ev.target)) setEngaged(false);
    });

    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && (pathPick || pathIds)) dropPath();
    });

    document.querySelector('main').addEventListener('click', function (ev) {
      var z = ev.target.closest('[data-graph-zoom]');
      if (z) {
        var how = z.getAttribute('data-graph-zoom');
        if (how === 'fit') { autoFit = true; fitView(); }
        else zoomBy(how === 'in' ? ZOOM_STEP : 1 / ZOOM_STEP);
        return;
      }
      z = ev.target.closest('[data-path-start]');
      if (z) {
        var from = z.getAttribute('data-path-start');
        if (selected !== from) selectNode(from);
        pathPick = !pathPick;
        if (pathPick) { pathEnd = null; pathIds = null; pathEdgeSet = null; }
        showPanel(nodeById[from]);
        if (pathPick) {
          statusEl.textContent = 'Now pick the second name, in the graph or in the list of connections.';
        } else updateStatus();
        toPanel();
        draw();
        return;
      }
      var t = ev.target.closest('[data-graph-layer]');
      if (t) {
        var l = t.getAttribute('data-graph-layer');
        layers[l] = !layers[l];
        press('layer', l, layers[l]);
        chipsChanged();
        return;
      }
      t = ev.target.closest('[data-graph-edges]');
      if (t) {
        var c = t.getAttribute('data-graph-edges');
        edgeClasses[c] = !edgeClasses[c];
        press('edges', c, edgeClasses[c]);
        chipsChanged();
        return;
      }
      t = ev.target.closest('[data-graph-reach]');
      if (t) {
        var r = t.getAttribute('data-graph-reach');
        reach = r === 'all' ? Infinity : parseInt(r, 10);
        pressReach();
        chipsChanged();
        return;
      }
      if (ev.target.closest('[data-graph-reset]')) { resetAll(); return; }
      if (ev.target.closest('[data-list-all]')) { listAll = true; showPanel(nodeById[selected]); return; }
      t = ev.target.closest('[data-jump]');
      if (t) { jumpTo(t.getAttribute('data-jump')); toPanel(); return; }
      t = ev.target.closest('[data-expand]');
      if (t) { expandNode(t.getAttribute('data-expand')); toPanel(); return; }
      t = ev.target.closest('[data-reseed]');
      if (t) { reseed(t.getAttribute('data-reseed')); toPanel(); return; }
      t = ev.target.closest('[data-seed-add]');
      if (t) { addSeed(t.getAttribute('data-seed-add')); toPanel(); return; }
      t = ev.target.closest('[data-seed-remove]');
      if (t) { removeSeed(t.getAttribute('data-seed-remove')); picker.focus(); return; }
      t = ev.target.closest('[data-pin]');
      if (t) {
        var n = nodeById[t.getAttribute('data-pin')];
        if (n) { n.pinned = !n.pinned; showPanel(n); draw(); }
        return;
      }
    });
  }

  /* A chip changed what the view holds. */
  function chipsChanged() {
    autoFit = true;
    refreshVisible();
    if (selected) showPanel(nodeById[selected]);
    syncUrl();
  }

  // ---- actions ---------------------------------------------------------
  function addSeed(id) {
    if (!nodeById[id]) return;
    if (seeds.indexOf(id) === -1) seeds.push(id);
    autoFit = true;
    refreshVisible();
    syncUrl();
  }

  function removeSeed(id) {
    seeds = seeds.filter(function (s) { return s !== id; });
    if (!seeds.length) { resetAll(); return; }
    autoFit = true;
    refreshVisible();
    syncUrl();
    if (selected) showPanel(nodeById[selected]);
  }

  function reseed(id) {
    if (!nodeById[id]) return;
    seeds = [id];
    autoFit = true;
    expanded.clear();
    extra.clear();
    refreshVisible();
    selectNode(id, true);
  }

  function expandNode(id) {
    if (!nodeById[id]) return;
    expanded.add(id);
    autoFit = true;
    refreshVisible();
    selectNode(id);
  }

  function jumpTo(id) {
    // Neighbour click in the panel: select it; if it is not drawn yet,
    // pull exactly this one node into the view (never its whole
    // neighbourhood — growth stays user-driven, node by node).
    if (!visSet.has(id)) { extra.add(id); refreshVisible(); }
    if (pathPick && selected && selected !== id && nodeById[selected]) { setPath(selected, id); return; }
    selectNode(id, true);
  }

  function selectNode(id, center) {
    var n = nodeById[id];
    if (!n) return;
    if (!visSet.has(id)) { extra.add(id); refreshVisible(); }
    if (selected !== id) listAll = false;
    selected = id;
    pathPick = false;
    pathEnd = null; pathIds = null; pathEdgeSet = null;
    showPanel(n);
    if (center && !autoFit) {
      view.x = -n.x * view.k;
      view.y = -n.y * view.k;
      if (view.k < 0.6) view.k = 0.9;
    }
    syncUrl();
    draw();
  }

  function setPath(a, b) {
    var res = tracePath(a, b);
    pathPick = false;
    pathEnd = b;
    pathIds = res && res.ids;
    pathEdgeSet = res && res.edges;
    var from = nodeById[a].label, to = nodeById[b].label;
    statusEl.textContent = res
      ? 'From ' + from + ' to ' + to + ' in ' + count(res.ids.size - 1, 'step') + ': '
        + Array.from(res.ids).reverse().map(function (id) { return nodeById[id].label; }).join(', ') + '.'
      : 'Nothing in this view connects ' + from + ' and ' + to + '. Widen the reach and try again.';
    showPanel(nodeById[selected]);
    syncUrl();
    draw();
  }

  function dropPath() {
    pathPick = false;
    pathEnd = null; pathIds = null; pathEdgeSet = null;
    if (selected) showPanel(nodeById[selected]);
    updateStatus();
    syncUrl();
    draw();
  }

  function resetAll() {
    seeds = [];
    expanded.clear();
    extra.clear();
    selected = null; pathPick = false; pathEnd = null; pathIds = null; pathEdgeSet = null;
    view = { x: 0, y: 0, k: 1 };
    autoFit = true;
    nodes.forEach(function (n) { n.pinned = false; n.placed = false; });
    showPanel(null);
    refreshVisible();
    syncUrl();
  }

  // ---- URL state -------------------------------------------------------
  function syncUrl() {
    var p = new URLSearchParams();
    if (seeds.length) p.set('focus', seeds.join(','));
    if (selected && pathEnd) p.set('to', pathEnd);
    if (reach !== 1) p.set('hops', reach === Infinity ? 'all' : String(reach));
    function on(set) { return Object.keys(set).filter(function (k) { return set[k]; }).join(',') || 'none'; }
    if (seeds.length && on(layers) !== 'entity,cve') p.set('show', on(layers));
    if (seeds.length && on(edgeClasses) !== 'relation,derived') p.set('lines', on(edgeClasses));
    var qs = p.toString().replace(/%2C/g, ',');
    history.replaceState(null, '', location.pathname + (qs ? '?' + qs : '') + location.hash);
  }

  function restoreFromUrl() {
    var p = new URLSearchParams(location.search);
    var hops = p.get('hops');
    if (hops && /^([12]|all)$/.test(hops)) {
      reach = hops === 'all' ? Infinity : parseInt(hops, 10);
      pressReach();
    }
    [['show', layers, 'layer'], ['lines', edgeClasses, 'edges']].forEach(function (x) {
      if (!p.has(x[0])) return;
      Object.keys(x[1]).forEach(function (k) { x[1][k] = p.get(x[0]).split(',').indexOf(k) !== -1; press(x[2], k, x[1][k]); });
    });
    var focus = (p.get('focus') || '').split(',').filter(function (id) { return nodeById[id]; });
    var to = p.get('to');
    if (!focus.length) { note('The name in this link is not in the graph. Pick another one.'); return; }
    seeds = focus;
    refreshVisible();
    selectNode(focus[0], true);
    if (to && nodeById[to]) setPath(focus[0], to);
  }

  var lastW = 0;
  function resize() {
    if (shell.hidden) return;
    var w = Math.max(200, stage.clientWidth);
    var vh = window.innerHeight;
    // Phones get a shorter canvas: the page above and below it must stay
    // reachable with a thumb.
    var h = w < 700
      ? Math.round(Math.max(300, Math.min(360, vh * 0.45)))
      : Math.max(420, Math.min(600, vh - 260));
    // Mobile browsers fire resize while the URL bar slides in and out; a
    // height-only jitter must not re-flow the page under the reader.
    var curH = parseFloat(canvas.style.height) || 0;
    if (Math.round(w) === lastW && curH && Math.abs(h - curH) < 120) h = curH;
    lastW = Math.round(w);
    canvas.style.width = w + 'px';
    canvas.style.height = h + 'px';
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
  }
})();

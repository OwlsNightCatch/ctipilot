/* What a person would see at once and a test of the HTML does not: measured in
   a page that is open in a browser. site/browser_check.js runs it on each kind
   of page that is built from site/components.py, at every width of the design.

   window.pageAudit() returns {name of the rule: [what breaks it]}. It changes
   nothing on the page and is no part of the site. */
window.pageAudit = function () {
  'use strict';
  var SIZES = [14, 16, 18, 22, 28], WEIGHTS = ['400', '600'], out = { wide: [], type: [], tap: [], over: [], broken: [], watch: [] };
  var root = document.documentElement, phone = root.clientWidth < 720;
  function name(el) { return el.tagName.toLowerCase() + (el.className && el.className.baseVal === undefined ? '.' + String(el.className).trim().split(/\s+/).join('.') : ''); }
  function add(rule, text) { if (out[rule].length < 8 && out[rule].indexOf(text) < 0) out[rule].push(text); }
  // What a closed block holds has a size and is not drawn: checkVisibility knows.
  /** Out of sight on purpose: words for a screen reader, the skip links, on the phone the head of a table. */
  function aside(el) { return !!el.closest('.sr, .skip, svg, [hidden], option, textarea, .star' + (phone ? ', .stack thead' : '')); }

  /** A link with words of the same paragraph around it. */
  function inSentence(el) {
    return !!el.closest('p, .prose') || Array.prototype.some.call(el.parentElement.childNodes, function (n) { return n.nodeType === 3 && /\w{3}/.test(n.nodeValue); });
  }

  // Nothing is wider than the page, except inside a box that scrolls.
  if (root.scrollWidth > root.clientWidth + 1) {
    document.querySelectorAll('body *').forEach(function (el) {
      if (el.closest('.scroll, pre') || !el.offsetWidth) return;
      if (el.getBoundingClientRect().right > root.clientWidth + 1) add('wide', name(el) + ' ends at ' + Math.round(el.getBoundingClientRect().right));
    });
    add('wide', 'the page is ' + root.scrollWidth + ' of ' + root.clientWidth + ' px');
  }

  var walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), lines = [], node;
  while ((node = walk.nextNode())) {
    var el = node.parentElement, text = node.nodeValue;
    if (!text.trim() || !el.checkVisibility() || aside(el) || /^(SCRIPT|STYLE)$/.test(el.tagName)) continue;
    var range = document.createRange();
    range.selectNodeContents(node);
    var rects = Array.prototype.filter.call(range.getClientRects(), function (r) { return r.width > 1 && r.height > 1; });
    if (!rects.length) continue;
    // Five sizes, two weights.
    var css = getComputedStyle(el), size = parseFloat(css.fontSize);
    if (SIZES.indexOf(size) < 0) add('type', name(el) + ' ' + size + ' px');
    if (WEIGHTS.indexOf(css.fontWeight) < 0) add('type', name(el) + ' weight ' + css.fontWeight);
    // No word breaks inside itself. A path, an id or an address may.
    if (rects.length > 1) {
      var word = /[A-Za-z\u00C0-\u024F]{2,24}/g, m;
      while ((m = word.exec(text))) {
        if (/[\w\/.@_-]/.test(text[m.index - 1] || ' ') || /[\w\/.@_]/.test(text[m.index + m[0].length] || ' ')) continue;
        range.setStart(node, m.index); range.setEnd(node, m.index + m[0].length);
        var tops = Array.prototype.map.call(range.getClientRects(), function (r) { return Math.round(r.top); });
        if (Math.max.apply(null, tops) - Math.min.apply(null, tops) > size / 2) add('broken', name(el) + ' "' + m[0] + '"');
      }
    }
    // The bar and the name of a long group stay in view above the text on purpose.
    if (!el.closest('.bar, .stick, dialog, :popover-open')) rects.forEach(function (r) { lines.push({ r: r, el: el, text: text.trim().slice(0, 40), pad: (r.height - size) / 2 }); });
  }
  // No text stands on other text: the letters, not the space around a line.
  lines.sort(function (a, b) { return a.r.top - b.r.top; });
  for (var i = 0; i < lines.length; i++) {
    for (var j = i + 1; j < lines.length && lines[j].r.top < lines[i].r.bottom; j++) {
      var a = lines[i], b = lines[j];
      if (a.r.bottom - a.pad - 2 > b.r.top + b.pad + 2 && a.r.right - 2 > b.r.left && b.r.right - 2 > a.r.left) add('over', '"' + a.text + '" and "' + b.text + '"');
    }
  }
  // A target of 44 px on the phone, the links of lists, tables and facts too. A link inside a sentence is the exception.
  if (phone) document.querySelectorAll('button, select, summary, input, .btn, .tick, nav a, .foot-links a, .brand, .names li > a, .names li > div > a, td > a:first-child, .strip dd > a:only-child, .facts > a').forEach(function (el) {
    var r = el.getBoundingClientRect();
    if (!r.width || !el.checkVisibility() || aside(el) || el.closest('.tick') && el.tagName === 'INPUT') return;
    if (el.matches('a') && inSentence(el)) return;
    // The name in a list may be three letters long. Nothing else stands beside it.
    var least = el.matches('.icon, .tick, .brand') ? 43.5 : el.closest('li, td') ? 0 : 24;
    if (r.height < 43.5 || r.width < least) add('tap', name(el) + ' "' + el.textContent.trim().slice(0, 20) + '" ' + Math.round(r.width) + ' x ' + Math.round(r.height));
  });
  document.querySelectorAll('[data-watch], [data-watch-key], [data-fk="watch"]').forEach(function (el) { add('watch', name(el)); });
  document.querySelectorAll('button').forEach(function (el) { if (/^\s*(un)?watch/i.test(el.textContent)) add('watch', el.textContent); });
  return out;
};

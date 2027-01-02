/* theme.js: how the page looks to this reader, and the dialogs.

   Three choices, each kept in localStorage and put on <html> before the first
   paint, so nothing flashes:

     data-theme     = "light" | "dark"     (absent: the system decides)
     data-font      = "dyslexic"           (absent: the normal font)
     data-density   = "comfortable"        (absent: the normal line spacing)

   It also sets data-js, which shows the controls that need a script. That is
   why this file loads in <head> without `defer`.

   [data-display-open] opens the dialog with the three choices. The dialog is
   built here when it is first opened, so no page carries its markup.
   window.siteDialog(id, heading) builds any dialog of the site: a native
   <dialog>, so the browser keeps the focus inside, closes it on Escape and
   hands the focus back.
*/
(function () {
  'use strict';

  var html = document.documentElement;
  html.setAttribute('data-js', '');

  function ls(k, d) { try { var v = localStorage.getItem(k); return v == null ? d : v; } catch (_) { return d; } }
  function save(k, v) { try { localStorage.setItem(k, v); } catch (_) {} }

  // key of the attribute, key in the storage, stored value to attribute value
  var CHOICES = {
    theme: { store: 'ctipilot_theme', attr: 'data-theme', values: { light: 'light', dark: 'dark' }, none: 'system' },
    font: { store: 'ctipilot_font', attr: 'data-font', values: { 1: 'dyslexic' }, none: '0' },
    density: { store: 'ctipilot_density', attr: 'data-density', values: { 1: 'comfortable' }, none: '0' }
  };
  var now = {};
  function apply(key) {
    var c = CHOICES[key], v = c.values[now[key]];
    if (v) html.setAttribute(c.attr, v); else html.removeAttribute(c.attr);
  }
  Object.keys(CHOICES).forEach(function (key) {
    var v = ls(CHOICES[key].store, CHOICES[key].none);
    now[key] = CHOICES[key].values[v] ? v : CHOICES[key].none;
    apply(key);
  });

  window.siteDialog = function (id, heading) {
    var d = document.createElement('dialog');
    d.className = 'dlg';
    d.id = id;
    d.setAttribute('aria-labelledby', id + '-h');
    d.innerHTML = '<div class="dlg-h"><h2 id="' + id + '-h">' + heading + '</h2>'
      + '<button class="icon i-close" type="button" aria-label="Close"></button></div>';
    d.querySelector('button').addEventListener('click', function () { d.close(); });
    // A click beside the dialog closes it. The dialog has a padding, so the
    // place of the click decides, not its target.
    d.addEventListener('click', function (e) {
      if (e.target !== d) return;
      var r = d.getBoundingClientRect();
      if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) d.close();
    });
    // The button that opened it may stand in a menu that has closed since.
    d.addEventListener('close', function () {
      if (document.activeElement && document.activeElement !== document.body && document.activeElement.offsetParent) return;
      var b = Array.prototype.find.call(document.querySelectorAll('.bar [popovertarget]'), function (x) { return x.offsetParent; });
      if (b) b.focus();
    });
    document.body.appendChild(d);
    return d;
  };

  var ROWS = [
    ['Colours', [['theme', 'system', 'System'], ['theme', 'light', 'Light'], ['theme', 'dark', 'Dark']]],
    ['Font', [['font', '0', 'Normal'], ['font', '1', 'Easier to read with dyslexia']]],
    ['Line spacing', [['density', '0', 'Normal'], ['density', '1', 'More']]]
  ];
  var dialog = null;
  function sync() {
    dialog.querySelectorAll('[data-set]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(now[b.getAttribute('data-set')] === b.value));
    });
  }
  function build() {
    dialog = window.siteDialog('display', 'Display');
    ROWS.forEach(function (row) {
      var f = document.createElement('fieldset');
      f.innerHTML = '<legend>' + row[0] + '</legend><div class="opts">' + row[1].map(function (o) {
        return '<button type="button" data-set="' + o[0] + '" value="' + o[1] + '">' + o[2] + '</button>';
      }).join('') + '</div>';
      dialog.appendChild(f);
    });
    var p = document.createElement('p');
    p.className = 'dlg-note';
    p.textContent = 'Kept in this browser only.';
    dialog.appendChild(p);
    dialog.addEventListener('click', function (e) {
      var b = e.target.closest('[data-set]');
      if (!b) return;
      var key = b.getAttribute('data-set');
      now[key] = b.value;
      save(CHOICES[key].store, b.value);
      apply(key);
      sync();
    });
  }

  document.addEventListener('click', function (e) {
    if (!e.target.closest || !e.target.closest('[data-display-open]')) return;
    if (!dialog) build();
    sync();
    dialog.showModal();
  });
})();

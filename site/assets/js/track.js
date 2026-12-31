/* track.js · what the site counts, and when (docs/analytics.md).
 *
 * The tracker (assets/vendor/umami.js) sends nothing by itself: its tag says
 * data-auto-track="false". This script asks it to send, and only when all of
 * these hold:
 *   - the page is on the production host (data-domains on the tracker's tag,
 *     which the tracker checks a second time),
 *   - the browser does not report automation (navigator.webdriver),
 *   - a person moved a pointer, turned a wheel, pressed a key or touched the
 *     page. data-human-signal="off" on the tag switches this one off.
 * Until then neither a page view nor an event leaves, and nothing is kept to
 * be sent later. A scroll counts through what caused it: a page also scrolls
 * by itself, to an anchor or by a script.
 *
 * window.siteEvent sends one event, by name and properties. It takes the names
 * below and nothing else, and a property only with a value named here, so no text a
 * reader typed or copied can leave. data-events="off" switches events off.
 * TRACK_EVENTS in site/build.py holds the same names, and the build stops
 * when a script sends another. */
(function () {
  'use strict';
  var tag = document.querySelector('script[data-website-id]');
  if (!tag) return;
  var host = tag.getAttribute('data-domains');
  var allowed = !!host && location.hostname === host && !navigator.webdriver;
  var eventsOn = tag.getAttribute('data-events') !== 'off';
  var open = false;

  var FINDING = {
    priority: ['critical', 'high', 'notable', 'routine'],
    kind: ['threat', 'incident', 'outage', 'vulnerability', 'research', 'annual-report', 'policy']
  };
  var EVENTS = {
    'copy-ticket': FINDING,
    'copy-link': FINDING,
    'copy-tasks': FINDING,
    'download': { file: ['stix', 'misp', 'json', 'csv'] },
    'filter': { filter: ['priority', 'kind', 'region', 'tag', 'list', 'text'] },
    'window': { window: ['6', '12', '24', '48', '72', '168', 'last-visit'] },
    'open-external': { link: outside, place: ['body', 'sources', 'quote', 'facts', 'record', 'menu', 'footer'] }
  };

  // The address of a link that leaves the site, '' for every other. The query,
  // the fragment and a login in the address never leave, whatever they hold.
  function outside(href) {
    var u;
    try { u = new URL(href, document.baseURI); } catch (_) { return ''; }
    if (!/^https?:$/.test(u.protocol) || u.hostname === location.hostname) return '';
    return (u.origin + u.pathname).slice(0, 500);
  }

  function send(name, data) {
    if (!allowed || !open || !window.umami || typeof window.umami.track !== 'function') return false;
    if (name) window.umami.track(name, data); else window.umami.track();
    return true;
  }

  window.siteEvent = function (name, props) {
    if (!eventsOn || !Object.prototype.hasOwnProperty.call(EVENTS, name)) return false;
    var data = {};
    Object.keys(EVENTS[name]).forEach(function (key) {
      var rule = EVENTS[name][key], value = String((props || {})[key]);
      if (typeof rule === 'function') value = rule(value);
      else if (rule.indexOf(value) < 0) value = '';
      if (value) data[key] = value;
    });
    if (name === 'open-external' && !data.link) return false;
    return send(name, data);
  };
  if (!allowed) return;

  var SIGNALS = ['pointermove', 'pointerdown', 'touchstart', 'wheel', 'keydown', 'click'];
  function start(ev) {
    if (open || (ev && !ev.isTrusted)) return;
    open = true;
    SIGNALS.forEach(function (s) { window.removeEventListener(s, start, true); });
    send();
  }
  if (tag.getAttribute('data-human-signal') === 'off') start();
  else SIGNALS.forEach(function (s) { window.addEventListener(s, start, { capture: true, passive: true }); });

  // One handler for every link that leaves the site. The place is the nearest
  // data-region around the link. The capture phase sees a click that another
  // script stops, and window hears it before this does, so the view goes first.
  function clicked(ev) {
    if (!ev.isTrusted || (ev.type === 'auxclick' && ev.button !== 1)) return;
    var a = ev.target && ev.target.closest && ev.target.closest('a[href]');
    if (!a) return;
    var at = a.closest('[data-region]'), place = at && at.getAttribute('data-region');
    window.siteEvent('open-external', {
      link: a.getAttribute('href'),
      place: EVENTS['open-external'].place.indexOf(place) < 0 ? 'body' : place
    });
  }
  document.addEventListener('click', clicked, true);
  document.addEventListener('auxclick', clicked, true);
})();

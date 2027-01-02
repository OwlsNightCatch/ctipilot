/* pick.js: a field that finds names, on /attack/ and /graph/.
 *
 * The markup is `components.picker`. The arrow keys walk through the names
 * found, Enter takes the marked one or the first, Escape closes the list.
 * What a name means and what happens with it belongs to the page's script:
 *
 *   sitePicker(box, { search: function (words) { return [{ id, name, note }] },
 *                     choose: function (id) {}, none: 'No name here fits.' })
 */
(function () {
  'use strict';

  var MAX = 12;

  window.sitePicker = function (box, page) {
    var input = box.querySelector('input'), list = box.querySelector('[role="listbox"]'), at = -1, found = [];

    function close() {
      list.hidden = true;
      list.textContent = '';
      found = [];
      at = -1;
      input.setAttribute('aria-expanded', 'false');
      input.removeAttribute('aria-activedescendant');
    }
    function mark(i) {
      at = i;
      Array.prototype.forEach.call(list.children, function (li, n) {
        li.setAttribute('aria-selected', String(n === i));
        if (n === i) { input.setAttribute('aria-activedescendant', li.id); li.scrollIntoView({ block: 'nearest' }); }
      });
    }
    function take(i) {
      var one = found[i];
      if (!one) return;
      input.value = '';
      close();
      page.choose(one.id);
    }
    function show() {
      var words = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
      close();
      if (words.join('').length < 2) return;
      found = page.search(words).slice(0, MAX);
      if (!found.length) {
        var none = document.createElement('li');
        none.setAttribute('role', 'option');
        none.setAttribute('aria-disabled', 'true');
        none.textContent = page.none;
        list.appendChild(none);
      }
      found.forEach(function (one, i) {
        var li = document.createElement('li'), note = document.createElement('small');
        li.id = list.id + '-' + i;
        li.setAttribute('role', 'option');
        li.textContent = one.name;
        note.textContent = one.note;
        li.appendChild(note);
        li.addEventListener('click', function () { take(i); });
        list.appendChild(li);
      });
      list.hidden = false;
      input.setAttribute('aria-expanded', 'true');
    }

    input.addEventListener('input', show);
    input.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowDown' || ev.key === 'ArrowUp') {
        if (!found.length) return;
        ev.preventDefault();
        mark((at + (ev.key === 'ArrowDown' ? 1 : -1) + found.length) % found.length);
      } else if (ev.key === 'Enter') {
        ev.preventDefault();
        take(Math.max(at, 0));
      } else if (ev.key === 'Escape' && !list.hidden) {
        ev.stopPropagation();
        close();
      }
    });
    // The list keeps the focus in the field, so a click on a name is not lost.
    list.addEventListener('mousedown', function (ev) { ev.preventDefault(); });
    input.addEventListener('blur', close);
    return { close: close, focus: function () { input.focus(); } };
  };
})();

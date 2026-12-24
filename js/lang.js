/* ARCHÈ — dark mode: the moon / sun button in the header remembers your choice;
   with no choice yet, the page follows the system setting. */
(function () {
  'use strict';
  var KEY = 'arche-theme', html = document.documentElement, mq = window.matchMedia && matchMedia('(prefers-color-scheme: dark)');
  function saved() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function apply(t) {
    if (t === 'dark') html.setAttribute('data-theme', 'dark'); else html.removeAttribute('data-theme');
    var fr = html.lang === 'fr', on = t === 'dark';
    [].forEach.call(document.querySelectorAll('[data-theme-toggle]'), function (b) {
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      var l = on ? (fr ? 'Mode clair' : 'Light mode') : (fr ? 'Mode sombre' : 'Dark mode');
      b.setAttribute('aria-label', l); b.title = l;
    });
  }
  function current() { var s = saved(); return s || (mq && mq.matches ? 'dark' : 'light'); }
  apply(current());
  document.addEventListener('DOMContentLoaded', function () { apply(current()); });
  if (mq && mq.addEventListener) mq.addEventListener('change', function () { if (!saved()) apply(current()); });
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-theme-toggle]');
    if (!b) return;
    var t = html.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem(KEY, t); } catch (_) {}
    // gentle 0.6 s crossfade of the whole page (as on steevebenoit.fr); instant if unsupported or reduced motion
    if (!document.startViewTransition || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) return apply(t);
    html.classList.add('fondu');
    var v = document.startViewTransition(function () { apply(t); });
    if (v.ready) v.ready.catch(function () {});
    b.v = v;
    v.finished.finally(function () { if (b.v === v) html.classList.remove('fondu'); });
  });
})();

/* ==========================================================================
   ARCHÈ — language (English / French)
   - The EN / FR switch in the menu remembers your choice.
   - With no choice yet, a browser set to French goes to the French page.
   - A French page is never redirected; a link with ?skip or ?intro is left alone.
   ========================================================================== */
(function () {
  'use strict';
  var KEY = 'arche-lang';
  var html = document.documentElement;
  var pref = null;
  try { pref = localStorage.getItem(KEY); } catch (e) {}

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-lang]');
    if (a) { try { localStorage.setItem(KEY, a.getAttribute('data-lang')); } catch (_) {} }
  });

  if (html.lang === 'fr') return;
  var wanted = pref || (/^fr\b/i.test((navigator.languages && navigator.languages[0]) || navigator.language || '') ? 'fr' : 'en');
  if (wanted !== 'fr' || /[?&](skip|intro|lang=en)\b/.test(location.search)) return;
  var alt = document.querySelector('link[rel="alternate"][hreflang="fr"]');
  if (!alt) return;
  var href = alt.getAttribute('href').replace(/^https:\/\/archepedia\.eu/, location.origin);
  location.replace(href + location.hash);
})();

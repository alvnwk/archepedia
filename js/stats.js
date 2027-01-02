/* Archè — mesure d'audience (GoatCounter) : sans cookie, sans donnée personnelle, sans suivi d'un site à l'autre.
   Compte les pages vues et les clics sur les éléments portant data-goatcounter-click.
   Tableau de bord : https://archepedia.goatcounter.com */
(function () {
  'use strict';
  if (/^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname)) return; // jamais les tests en local
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', 'https://archepedia.goatcounter.com/count');
  document.head.appendChild(s);
})();

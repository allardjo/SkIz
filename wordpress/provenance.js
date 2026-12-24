/* Provenance marketing des demandes (UTM, clic Google Ads, page d'arrivée).
   Rien n'est lu ni gardé sans l'accord « Cookies tiers » du bandeau GDPR Cookie Compliance.
   Conservé dans sessionStorage : effacé à la fermeture de l'onglet, ou si l'accord est retiré. */
(function () {
  'use strict';
  var CLE = 'bpt_provenance';
  var UTM = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid'];
  var CHAMPS = UTM.concat(['page_arrivee', 'referent']);

  function accord() {
    var m = document.cookie.match(/(?:^|; )moove_gdpr_popup=([^;]*)/);
    if (!m) return false;
    try { return String(JSON.parse(decodeURIComponent(m[1])).thirdparty) === '1'; } catch (e) { return false; }
  }
  function lire() { try { return JSON.parse(sessionStorage.getItem(CLE)); } catch (e) { return null; } }
  function noter() {
    if (!accord()) { try { sessionStorage.removeItem(CLE); } catch (e) {} return; }
    var q = new URLSearchParams(location.search), d = {}, campagne = false, hote = '';
    UTM.forEach(function (k) { var v = q.get(k); if (v) { d[k] = v.slice(0, 150); campagne = true; } });
    try { hote = document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) {}
    if (!campagne) {
      if (lire()) return;                      // la première page de la visite reste la référence
      if (hote === location.hostname) return;  // accord donné en cours de visite : page d'arrivée inconnue
    }
    d.page_arrivee = location.pathname.slice(0, 200);          // sans paramètres : aucune donnée personnelle
    if (hote && hote !== location.hostname) d.referent = hote; // le domaine seulement
    try { sessionStorage.setItem(CLE, JSON.stringify(d)); } catch (e) {}
  }
  function remplir() {
    noter();
    var d = lire() || {};
    CHAMPS.forEach(function (k) {
      document.querySelectorAll('form input[type="hidden"][name="' + k + '"]').forEach(function (i) { i.value = d[k] || ''; });
    });
    document.querySelectorAll('form input[type="hidden"][name="page_formulaire"]').forEach(function (i) { i.value = location.pathname; });
  }
  // Le bandeau écrit son témoin juste après le clic.
  document.addEventListener('click', function () { setTimeout(remplir, 400); });
  document.addEventListener('submit', remplir, true);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', remplir); else remplir();
})();

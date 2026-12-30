// Formulaires, carrières et bouton « Soumission » du mobile.
(function(){

  document.querySelectorAll('[data-repli]').forEach(function(a){if(!document.getElementById('soumission'))a.href=document.getElementById('soum')?'#soum':a.dataset.repli});

  // Suivi : un événement par demande réellement envoyée (rien si l'envoi échoue).
  document.addEventListener('wpcf7mailsent',function(e){
    var f=e.target.querySelector('form')||e.target,nom=f.id==='soum'?'soumission':f.classList.contains('cand')?'carrieres':f.classList.contains('form-contact')?'contact':'rappel';
    window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'form_submit',form_name:nom,page_path:location.pathname});
    // Tag Manager compte la demande à l'arrivée sur /merci/ (GA4, Google Ads, Floodlight). Le message sur place reste affiché si la page tarde.
    if(window.bptMerci)setTimeout(function(){location.assign(window.bptMerci)},150);
  });

  // La carte « Votre soumission gratuite » : à comparer avec form_submit pour mesurer les abandons.
  document.addEventListener('submit',function(e){if(!e.target.matches('[data-depart]'))return;
    window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'soumission_debut',page_path:location.pathname})});

  // Soumission en trois étapes
  var f=document.getElementById('soum');
  if(f){
    var etapes=f.querySelectorAll('.etape-f'),prog=f.querySelectorAll('.progres div');
    var champ=function(n){return f.querySelector('[name="'+n+'"]')};
    var va=function(n,sans){etapes.forEach(function(e){e.classList.toggle('actif',e.dataset.e==n)});prog.forEach(function(p){var k=+p.dataset.p;p.classList.toggle('actif',k==n);p.classList.toggle('fait-p',k<n)});if(!sans)f.scrollIntoView({behavior:'smooth',block:'start'})};
    var ok={1:function(){return f.querySelector('[name="your-produit"]:checked')&&champ('your-ville').value.trim()},
            2:function(){return champ('your-name').value.trim()&&champ('your-tel').value.replace(/\D/g,'').length>=10&&/.+@.+\..+/.test(champ('your-email').value)}};
    var verifie=function(n){for(var i=1;i<=n;i++){var bon=!!ok[i]();document.getElementById('err'+i).style.display=bon?'none':'block';if(!bon){va(i);return false}}return true};
    f.addEventListener('click',function(e){
      var b=e.target.closest('[data-next]');
      if(b){var n=+b.dataset.next;if(verifie(Math.min(n-1,2)))va(n)}
      if(e.target.closest('[data-envoyer]')){e.preventDefault();if(verifie(2))f.requestSubmit(f.querySelector('[type=submit]'))}
    });
    f.addEventListener('keydown',function(e){   // Entrée passe à l'étape suivante au lieu d'envoyer
      if(e.key!=='Enter'||e.target.tagName!=='INPUT'||e.target.type==='submit')return;
      var n=+e.target.closest('.etape-f').dataset.e;if(n<3){e.preventDefault();if(verifie(n))va(n+1)}});
    document.addEventListener('submit',function(e){if(e.target===f&&!verifie(2)){e.preventDefault();e.stopImmediatePropagation()}},true);
    // Arrivée depuis la carte : projet et ville déjà remplis, on ouvre l'étape 2. Les paramètres sont ensuite retirés de l'adresse.
    var q=new URLSearchParams(location.search),v=(q.get('bp_projet')||'').split('|');
    if(q.has('bp_projet')){
      var PROJETS={mural:/mural/i,central:/centralis/i,echangeur:/changeur/i,electrique:/lectrique/i,bois:/bois/i,geothermie:/othermie/i,radiant:/radiant/i,commercial:/commercial/i},mot=PROJETS[v[0]];
      if(mot)[].some.call(f.querySelectorAll('[name="your-produit"]'),function(r){return mot.test(r.value)&&(r.checked=true)});
      champ('your-ville').value=(q.get('bp_ville')||'').slice(0,80);
      if(v[1]&&champ('your-commentaires'))champ('your-commentaires').value='Projet : '+v[1].slice(0,100);
      if(ok[1]())va(2);
      q.delete('bp_projet');q.delete('bp_ville');q=q.toString();history.replaceState(null,'',location.pathname+(q?'?'+q:'')+location.hash);
    }
    document.addEventListener('wpcf7mailsent',function(e){if(!e.target.contains(f)&&e.target!==f)return;
      etapes.forEach(function(x){x.classList.remove('actif')});f.querySelector('.progres').style.display='none';document.getElementById('merci').classList.add('actif');f.scrollIntoView({behavior:'smooth',block:'start'})});
    document.addEventListener('wpcf7invalid',function(e){if(!e.target.contains(f)&&e.target!==f)return;
      setTimeout(function(){var x=f.querySelector('.wpcf7-not-valid'),z=x&&x.closest('.etape-f');if(z)va(+z.dataset.e)},50)});
  }

  // Carrières : le lien « Postuler » choisit le poste, l'ancre ouvre sa description.
  var sel=document.getElementById('c-poste');
  if(sel)document.querySelectorAll('[data-poste]').forEach(function(a){a.addEventListener('click',function(){
    var v=a.getAttribute('data-poste').slice(0,6).toLowerCase();[].forEach.call(sel.options,function(o){if(o.value.toLowerCase().indexOf(v)===0)sel.value=o.value})})});
  function ouvre(){var h=decodeURIComponent(location.hash.slice(1)),d=h&&document.getElementById(h);if(d&&d.tagName==='DETAILS')d.open=true}
  window.addEventListener('hashchange',ouvre);ouvre();
})();

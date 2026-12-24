(()=>{
 const header=document.getElementById('entete'), button=header.querySelector('.burger');
 const nav=document.getElementById('bn-nav'), groups=[...nav.querySelectorAll('details')];
 const mobile=matchMedia('(max-width:1100px)');
 function close(){
   groups.forEach(g=>g.open=false);
   header.classList.remove('open');
   button.setAttribute('aria-expanded','false');
 }
 // Le gabarit v2.1 bascule déjà le bouton et aria-expanded.
 button.addEventListener('click',()=>{
   if(!header.classList.contains('open'))return close();
   nav.scrollTop=0;
   groups[0].querySelector('summary').focus({preventScroll:true});
 });
 groups.forEach(g=>g.addEventListener('toggle',()=>{
   if(!g.open)return;
   groups.forEach(other=>{if(g!==other)other.open=false});
   if(header.classList.contains('bn-small')) nav.scrollTop+=g.getBoundingClientRect().top-nav.getBoundingClientRect().top;
 }));
 document.addEventListener('click',e=>{if(!header.contains(e.target)||e.target.closest('a'))close()});
 document.addEventListener('focusin',e=>{if(!header.contains(e.target))close()});
 document.addEventListener('keydown',e=>{
   if(e.key!=='Escape')return;
   const group=groups.find(g=>g.open);
   if(group){group.open=false;group.querySelector('summary').focus()}
   else if(header.classList.contains('open')){close();button.focus()}
 });
 const bar=header.querySelector('.barre');
 const actions=bar.querySelector('.actions');
 function fit(){
   const wasSmall=header.classList.contains('bn-small');
   header.classList.remove('bn-tight','bn-icon','bn-small');
   if(mobile.matches)header.classList.add('bn-small');
   else {
     // Mesure des trois blocs réels, sans se fier à la police de repli ni au zoom.
     for(const mode of ['bn-tight','bn-icon','bn-small']){
       if(actions.getBoundingClientRect().right<=bar.getBoundingClientRect().right+0.5)break;
       header.classList.add(mode);
     }
   }
   if(wasSmall!==header.classList.contains('bn-small'))close();
 }
 fit();
 window.addEventListener('resize',fit);
 if(document.fonts){
   document.fonts.ready.then(fit);
   document.fonts.addEventListener('loadingdone',fit);
 }
 if(window.ResizeObserver)new ResizeObserver(fit).observe(bar);
 window.addEventListener('pageshow',close);
})();

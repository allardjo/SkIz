(()=>{
 const header=document.getElementById('entete'), button=document.getElementById('bn-toggle');
 const nav=document.getElementById('bn-nav'), groups=[...nav.querySelectorAll('details')];
 const mobile=matchMedia('(max-width:1160px)');
 function close(){
   groups.forEach(g=>g.open=false);
   button.setAttribute('aria-expanded','false');
 }
 button.onclick=()=>{
   if(button.getAttribute('aria-expanded')==='true') close();
   else {button.setAttribute('aria-expanded','true');nav.scrollTop=0}
 };
 groups.forEach(g=>g.addEventListener('toggle',()=>{
   if(!g.open)return;
   groups.forEach(other=>{if(g!==other)other.open=false});
   if(mobile.matches) nav.scrollTop+=g.getBoundingClientRect().top-nav.getBoundingClientRect().top;
 }));
 document.addEventListener('click',e=>{if(!header.contains(e.target)||e.target.closest('a'))close()});
 document.addEventListener('focusin',e=>{if(!header.contains(e.target))close()});
 document.addEventListener('keydown',e=>{
   if(e.key!=='Escape')return;
   const group=groups.find(g=>g.open);
   if(group){group.open=false;group.querySelector('summary').focus()}
   else if(button.getAttribute('aria-expanded')==='true'){close();button.focus()}
 });
 mobile.addEventListener('change',close);
 window.addEventListener('pageshow',close);
})();

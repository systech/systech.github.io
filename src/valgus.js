/* Valgus, millega saab rääkida: laused muudavad pildil valgust */
(function(){
  var rahu=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,en=document.documentElement.lang==='en',
      SONA=en?{hele:'Brighter!',soe:'Warmer!',kesk:'Dimmer!'}:{hele:'Heledamaks!',soe:'Soojemaks!',kesk:'Hämaramaks!'},JADA=['hele','soe','kesk'];
  [].forEach.call(document.querySelectorAll('.saal.vaike'),function(s){
    var i=0,t=s.querySelector('text');function n(){s.dataset.v=JADA[i];t.textContent=SONA[JADA[i]]}
    n();if(!rahu)setInterval(function(){if(document.hidden)return;i=(i+1)%3;n()},3000)});
  var s=document.querySelector('.saal.suur');if(!s)return;
  var t=s.querySelector('text'),L=[].slice.call(document.querySelectorAll('.lause')),i=0,ise=true;
  function n(j){i=j;s.dataset.v=L[j].dataset.v;t.textContent=L[j].textContent;L.forEach(function(b,q){b.setAttribute('aria-pressed',q===j)})}
  L.forEach(function(b,j){b.addEventListener('click',function(){ise=false;n(j)})});
  n(0);if(!rahu)setInterval(function(){if(ise&&!document.hidden)n((i+1)%L.length)},3200);
})();

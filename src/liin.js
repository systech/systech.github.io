/* Uudiste liin: rippkonveier, samm iga mõne sekundi järel, paneelid jäävad pidurdades õõtsuma */
(function(){
  var liin=document.querySelector('.liin');if(!liin||!liin.querySelector('.pesa'))return;
  liin.classList.add('on');
  var lood=[].slice.call(liin.querySelectorAll('.pesa')),n=lood.length,kett=liin.querySelector('.kett'),hammas=document.getElementById('hammas'),
      nupp=liin.querySelector('.stopp'),rahu=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,
      PAUS=6500,P,L,W,S,off=0,k=0,theta=0,om=0,liik=null,kaib=false,viimane=0,seis=rahu,yle=false,fook=false,vedu=null,nahtav=true,viimaneSamm=performance.now();
  function pesad(){
    W=liin.clientWidth;P=(lood[0].offsetWidth||400)+34;
    var vaja=Math.max(n,Math.ceil(W/P)+2);
    while(lood.length>vaja&&lood.length>n)lood.pop().remove();
    while(lood.length<vaja){var t=document.createElement('div');t.className='pesa tyhi';t.setAttribute('aria-hidden','true');t.appendChild(lood[0].querySelector('.ratas').cloneNode(true));liin.insertBefore(t,liin.querySelector('.ajam'));lood.push(t)}
    S=lood.length;L=S*P;off=k*P;joonista();
  }
  function mod(a,b){return((a%b)+b)%b}
  function joonista(){
    for(var i=0;i<S;i++){var x=mod(i*P-off+L/2,L)-L/2+W/2;lood[i].style.transform='translateX('+x.toFixed(2)+'px) rotate('+(theta*57.3).toFixed(3)+'deg)'}
    kett.style.backgroundPositionX=(-off%13).toFixed(2)+'px';
    hammas.setAttribute('transform','translate(16 28) rotate('+(-off/13*57.3%360).toFixed(1)+')');
  }
  function kesk(){var i=mod(k,S),r=lood[i].getBoundingClientRect();return[r.left+r.width/2,r.top+r.height*.7]}
  function samm(t){
    var dt=Math.min(.03,(t-viimane)/1000||.016),a=0;viimane=t;
    if(liik){
      var u=Math.min(1,(t-liik.t0)/liik.T),e=u*u*u*(10-15*u+6*u*u);off=liik.a+(liik.b-liik.a)*e;
      a=(liik.b-liik.a)*(60*u-180*u*u+120*u*u*u)/Math.pow(liik.T/1000,2);
      if(window.silmVaata&&!vedu){var c=kesk();window.silmVaata(Math.max(0,Math.min(W,c[0])),c[1])}
      if(u>=1){liik=null;off=k*P;viimaneSamm=t}
    }
    om+=(-46*theta-2.1*om+a/9500)*dt;theta+=om*dt;joonista();
    if(!liik&&!vedu&&Math.abs(theta)<.0004&&Math.abs(om)<.002){theta=om=0;joonista();kaib=false;return}
    requestAnimationFrame(samm);
  }
  function kaivita(){if(!kaib){kaib=true;viimane=performance.now();requestAnimationFrame(samm)}}
  function mine(kk){var d=Math.abs(kk*P-off);k=kk;if(rahu){off=k*P;joonista();return}liik={a:off,b:k*P,t0:performance.now(),T:1300+Math.sqrt(d/P)*500};kaivita()}
  function jargmine(suund){var j=k+suund;while(mod(j,S)>=n)j+=suund;mine(j)}
  function lahim(x){var j=Math.round(x/P),d;for(d=0;d<=S;d++){if(mod(j-d,S)<n)return j-d;if(mod(j+d,S)<n)return j+d}return j}

  pesad();addEventListener('resize',pesad);
  if(window.IntersectionObserver)new IntersectionObserver(function(e){nahtav=e[0].isIntersecting}).observe(liin);
  setInterval(function(){
    if(seis||yle||fook||vedu||liik||n<2||!nahtav||document.hidden){if(yle||fook||vedu)viimaneSamm=performance.now();return}
    if(performance.now()-viimaneSamm>PAUS)jargmine(1);
  },250);

  liin.addEventListener('mouseover',function(){yle=true});liin.addEventListener('mouseleave',function(){yle=false});
  liin.addEventListener('focusin',function(e){var p=e.target.closest('.pesa');liin.scrollLeft=0;if(p&&e.target.matches(':focus-visible')){fook=true;var i=lood.indexOf(p),j=k-mod(k,S)+i;if(j-k>S/2)j-=S;if(k-j>S/2)j+=S;mine(j)}});
  liin.addEventListener('focusout',function(){fook=false});
  function silt(){var t=nupp.getAttribute('aria-label');nupp.setAttribute('aria-label',nupp.dataset.teine);nupp.dataset.teine=t;liin.classList.toggle('seis',seis)}
  nupp.addEventListener('click',function(){seis=!seis;silt();if(!seis)viimaneSamm=performance.now()-PAUS+400});
  if(rahu)silt();

  /* lohistamine */
  liin.addEventListener('pointerdown',function(e){if(e.target.closest('.ajam')||e.button)return;vedu={x:e.clientX,off:off,liigub:false};liik=null});
  addEventListener('pointermove',function(e){if(!vedu)return;var d=e.clientX-vedu.x;if(!vedu.liigub&&Math.abs(d)<7)return;vedu.liigub=true;var u=vedu.off-d;om+=(off-u)*.00012;off=u;kaivita()});
  function lahti(){if(!vedu)return;var v=vedu;vedu=null;if(v.liigub){liin.dataset.lohises=1;setTimeout(function(){delete liin.dataset.lohises},60);var d=off-v.off;if(Math.abs(d)>50&&n>1){k+=(d>0?1:-1)*Math.max(0,Math.round(Math.abs(d)/P)-1);jargmine(d>0?1:-1)}else mine(lahim(off))}else if(off!==k*P)mine(lahim(off))}
  addEventListener('pointerup',lahti);addEventListener('pointercancel',lahti);
  liin.addEventListener('dragstart',function(e){e.preventDefault()});
  liin.addEventListener('click',function(e){if(liin.dataset.lohises)e.preventDefault()},true);
})();

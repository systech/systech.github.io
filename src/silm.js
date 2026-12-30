/* Silm: kaks telge, irisdiafragma ja lihtne järgimisprogramm */
(function(){
  var s=document.getElementById('silm'); if(!s) return;
  var NS='http://www.w3.org/2000/svg',PI=Math.PI,R=113,ZI=84,RI=66,N=12;
  function el(n,a,p){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);(p||s).appendChild(e);return e}
  function pol(r,d){return (r*Math.cos(d)).toFixed(2)+' '+(r*Math.sin(d)).toFixed(2)}
  function rong(a,b){return 'M'+a+' 0A'+a+' '+a+' 0 1 1 '+(-a)+' 0A'+a+' '+a+' 0 1 1 '+a+' 0ZM'+b+' 0A'+b+' '+b+' 0 1 0 '+(-b)+' 0A'+b+' '+b+' 0 1 0 '+b+' 0Z'}
  s.textContent='';

  /* korpus: vasak pool mehaanika, parem pool elektroonika */
  el('path',{'class':'telg',d:'M0 -199V199M-199 0H199'});
  el('path',{'class':'t2',d:'M0 -177A177 177 0 0 0 0 177V150A150 150 0 0 1 0 -150Z'});
  el('path',{'class':'m',d:'M0 -177A177 177 0 0 1 0 177V150A150 150 0 0 0 0 -150Z'});
  var i,d='',led=[];
  for(i=-15;i<=15;i++){var g=PI+i*5*PI/180;d+='M'+pol(177,g)+'L'+pol(i%3?168:162,g)}
  el('path',{'class':'n p',d:d});
  for(i=5;i>=-5;i--){var q=i*14*PI/180,c=el('circle',{'class':'led',cx:163.5*Math.cos(q),cy:163.5*Math.sin(q),r:5.2});led.push(c)}
  el('circle',{'class':'m',r:150});
  el('path',{'class':'t3',d:'M-6 -152h12v14h-12zM-6 138h12v14h-12z'});
  el('rect',{'class':'k1',x:-23,y:-184,width:46,height:31,rx:4});
  el('path',{'class':'n p',d:'M-13 -177v17M-6.500 -177v17M0 -177v17M6.500 -177v17M13 -177v17'});
  el('rect',{'class':'t3',x:-19,y:153,width:38,height:24,rx:4});
  el('circle',{'class':'t2 p',cx:0,cy:165,r:5});

  /* pöördrõngas (vertikaaltelg) */
  var kihid=[];
  for(i=0;i<7;i++)kihid.push([el('path',{d:rong(143,123),'fill-rule':'evenodd','class':i<6?'t3 kiht':'t1'}),-9+3*i]);
  var tapp=el('g',{});
  el('rect',{'class':'t3',x:-148,y:-13,width:34,height:26,rx:3},tapp);el('circle',{'class':'t2 p',cx:-133,cy:0,r:5},tapp);
  el('rect',{'class':'k1',x:114,y:-15,width:34,height:30,rx:3},tapp);el('path',{'class':'n p',d:'M121 -9v18M127.500 -9v18M134 -9v18M140.500 -9v18'},tapp);

  /* kuul */
  el('circle',{'class':'t1',r:R});
  var parem=el('path',{'class':'k1'});
  el('path',{'class':'vari',d:'M-79.900 79.900A113 113 0 1 0 79.900 -79.900A130 130 0 0 1 -79.900 79.900Z'});
  var kruvid=[],kr=[[1,-62],[1,-46],[1,46],[1,62],[-1,-62],[-1,-46],[-1,46],[-1,62]];
  kr.forEach(function(k){kruvid.push(el('circle',{'class':'v p',r:3.4}))});

  /* iiris */
  var alus=el('circle',{'class':'m',r:80}),vor=el('circle',{'class':'t2',r:77}),salk=el('path',{'class':'n p'}),
      sisu=el('g',{});
  el('circle',{'class':'must',r:RI},sisu);
  var laats=el('g',{});el('circle',{'class':'klaas',r:45},laats);el('circle',{'class':'klaas2',r:27},laats);
  var iiris=el('g',{}),labad=[];
  for(i=0;i<N;i++)labad.push(el('path',{},iiris));
  el('circle',{'class':'n',r:RI},iiris);
  var l1=el('circle',{'class':'lk',r:8.500}),l2=el('circle',{'class':'lk',r:3.500});

  var V=['#cfdde4','#9fb8c5'],K=['#fbe690','#f3c300'];
  function joonista(y,p,a){
    var sy=Math.sin(y),cy=Math.cos(y),sp=Math.sin(p),cp=Math.cos(p);
    function tasand(e,z){e.setAttribute('transform','matrix('+[cy,0,-sp*sy,cp,z*cp*sy,z*sp].map(function(v){return v.toFixed(4)}).join(' ')+')')}
    kihid.forEach(function(k){k[0].setAttribute('transform','matrix('+cy.toFixed(4)+' 0 0 1 '+(k[1]*sy).toFixed(2)+' 0)')});
    tapp.setAttribute('transform','matrix('+cy.toFixed(4)+' 0 0 1 '+(11*sy).toFixed(2)+' 0)');
    parem.setAttribute('d','M0 '+(-R)+'A'+R+' '+R+' 0 0 1 0 '+R+'A'+Math.abs(R*sy).toFixed(2)+' '+R+' 0 0 '+(sy>0?0:1)+' 0 '+(-R)+'Z');
    kr.forEach(function(k,j){
      var t=k[1]*PI/180,o=k[0]*.105,x=R*Math.sin(o),yy=R*Math.cos(o)*Math.sin(t),z=R*Math.cos(o)*Math.cos(t),
          y1=yy*cp+z*sp,z1=-yy*sp+z*cp,x2=x*cy+z1*sy,z2=-x*sy+z1*cy;
      kruvid[j].setAttribute('cx',x2.toFixed(2));kruvid[j].setAttribute('cy',y1.toFixed(2));kruvid[j].style.display=z2>18?'':'none'});
    tasand(alus,ZI-4);tasand(vor,ZI+5);tasand(salk,ZI+5);tasand(sisu,ZI);tasand(laats,ZI-34);tasand(iiris,ZI);
    var f=-.6+(1-a/RI)*1.500,w=2*PI/N,P=[],Q=[],j,dd='';
    for(j=0;j<N;j++){P.push([a*Math.cos(f+j*w),a*Math.sin(f+j*w)]);var h=f+(j+.500)*w;dd+='M'+pol(70,h)+'L'+pol(74,h)}
    salk.setAttribute('d',dd);
    for(j=0;j<N;j++){var A=P[j],B=P[(j+1)%N],ux=B[0]-A[0],uy=B[1]-A[1],aa=ux*ux+uy*uy,bb=A[0]*ux+A[1]*uy,cc=A[0]*A[0]+A[1]*A[1]-RI*RI,
      t=(-bb+Math.sqrt(bb*bb-aa*cc))/aa;Q.push([A[0]+t*ux,A[1]+t*uy])}
    for(j=0;j<N;j++){var b=P[(j+1)%N],q0=Q[j],q1=Q[(j+1)%N];
      labad[j].setAttribute('d','M'+b[0].toFixed(2)+' '+b[1].toFixed(2)+'L'+q0[0].toFixed(2)+' '+q0[1].toFixed(2)+'A'+RI+' '+RI+' 0 0 1 '+q1[0].toFixed(2)+' '+q1[1].toFixed(2)+'Z');
      labad[j].setAttribute('fill',(j>5?K:V)[j%2])}
    var hx=.86*R*cp*sy,hy=.86*R*sp;
    l1.setAttribute('cx',(hx-17).toFixed(2));l1.setAttribute('cy',(hy-19).toFixed(2));l2.setAttribute('cx',(hx-4).toFixed(2));l2.setAttribute('cy',(hy-29).toFixed(2));
  }

  /* järgimine: siht -> vedru -> joonis */
  var olek={y:0,p:0,a:34,vy:0,vp:0,va:0},siht={y:0,p:0,a:34,l:4},viimane=0,kaib=false,hiir=0,
      rahu=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function samm(nyyd){
    var dt=Math.min(.033,(nyyd-viimane)/1000||.016);viimane=nyyd;
    [['y','vy',70,13],['p','vp',70,13],['a','va',90,17]].forEach(function(m){
      olek[m[1]]+=((siht[m[0]]-olek[m[0]])*m[2]-olek[m[1]]*m[3])*dt;olek[m[0]]+=olek[m[1]]*dt});
    joonista(olek.y,olek.p,Math.max(4,Math.min(56,olek.a)));
    if(Math.abs(siht.y-olek.y)+Math.abs(siht.p-olek.p)+Math.abs(olek.vy)+Math.abs(olek.vp)<.002&&Math.abs(siht.a-olek.a)+Math.abs(olek.va)<.1){kaib=false;return}
    requestAnimationFrame(samm);
  }
  function liigu(){for(var j=0;j<led.length;j++)led[j].classList.toggle('sees',j<siht.l);if(!kaib){kaib=true;viimane=performance.now();requestAnimationFrame(samm)}}
  function vaata(x,y){
    var b=s.getBoundingClientRect(),cx=b.left+b.width/2,cy=b.top+b.height/2,r=b.width/2,
        dx=(x-cx)/r,dy=(y-cy)/r,k=Math.sqrt(dx*dx+dy*dy);
    siht.y=Math.atan(dx*.62)*.72;siht.p=Math.atan(dy*.62)*.6;
    var l=Math.max(0,Math.min(1,1-(k-.15)/2.600));
    siht.a=48-32*l;siht.l=Math.max(1,Math.round(l*led.length));liigu();
  }
  window.__silm=function(y,p,a,l){olek={y:y,p:p,a:a,vy:0,vp:0,va:0};siht={y:y,p:p,a:a,l:l};joonista(y,p,a);for(var j=0;j<led.length;j++)led[j].classList.toggle('sees',j<l)};
  joonista(0,0,34);for(i=0;i<4;i++)led[i].classList.add('sees');
  if(rahu)return;

  addEventListener('pointermove',function(e){hiir=performance.now();vaata(e.clientX,e.clientY)},{passive:true});
  addEventListener('touchmove',function(e){hiir=performance.now();vaata(e.touches[0].clientX,e.touches[0].clientY)},{passive:true});
  addEventListener('focusin',function(e){var b=e.target.getBoundingClientRect();hiir=performance.now();vaata(b.left+b.width/2,b.top+b.height/2)});
  document.documentElement.addEventListener('pointerleave',function(){hiir=0;siht.y=0;siht.p=0;siht.a=34;siht.l=4;liigu()});
  s.addEventListener('click',function(){var a=siht.a;siht.a=4;liigu();setTimeout(function(){siht.a=a;liigu()},260)});
  window.silmVaata=function(x,y){if(performance.now()-hiir<2500)return;viimaneTeade=performance.now();vaata(x,y)};
  var viimaneTeade=0;
  /* kui kedagi pole, vaatab ise ringi */
  var pilgud=[[-.34,.1,40,3],[.34,.1,40,3],[0,0,26,7],[.18,-.16,44,2],[0,.22,30,5],[-.2,-.12,38,3],[0,0,30,5]],nr=0;
  setInterval(function(){
    if(document.hidden||performance.now()-hiir<(hiir?5000:0)||performance.now()-viimaneTeade<1800)return;
    var b=s.getBoundingClientRect();if(b.bottom<0||b.top>innerHeight)return;
    var g=pilgud[nr++%pilgud.length];siht={y:g[0],p:g[1],a:g[2],l:g[3]};liigu();
  },2400);
})();

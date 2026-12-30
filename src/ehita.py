#!/usr/bin/env python3
"""Paneb systech.ee kokku. Üks lugu = üks fail kaustas lood/ ja fotod kaustas pildid/.
  python3 src/ehita.py                         avalik leht kausta _site
  python3 src/ehita.py --kohalik --mustandid   eelvaade, mida saab avada otse kettalt (kaust _eelvaade), koos mustanditega
Vajab Pythonit ja Pillow'd. Võrku ei kasuta."""
import html,json,pathlib,re,shutil,sys
from PIL import Image,ImageOps
from saal import saal,LAUSED

J=pathlib.Path(__file__).resolve().parent.parent; SRC=J/'src'
KOHALIK='--kohalik' in sys.argv; MUSTANDID='--mustandid' in sys.argv
V=J/('_eelvaade' if KOHALIK else '_site')
AADRESS='https://systech.ee/'; KEELED=('et','en')
KUUD={'et':'jaanuar veebruar märts aprill mai juuni juuli august september oktoober november detsember'.split(),
      'en':'January February March April May June July August September October November December'.split()}
loe=lambda n:(SRC/n).read_text(encoding='utf-8')
e=lambda s:html.escape(s,quote=True)
def viga(f,t): sys.exit(f'VIGA {f}: {t}')

# --- lood -------------------------------------------------------------------
def md(t):                                       # lõigud ja lingid, muud pole vaja
    t=re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)',lambda m:f'<a href="{e(m[2])}">{m[1]}</a>',html.escape(t,quote=False))
    return re.sub(r'(?<=\d) (?=\d)','&nbsp;',t)
def lugu(f):
    m=re.match(r'---\n(.*?)\n---\n(.*)',f.read_text(encoding='utf-8').replace('\r\n','\n'),re.S)
    if not m: viga(f.name,'algus peab olema kahe --- rea vahel')
    d={'lisa':[]}
    for r in m[1].split('\n'):
        if not r.strip() or r.startswith('#'): continue
        k,_,v=r.partition(':'); k=k.strip(); v=[x.strip() for x in v.split('|')]
        if k in('pilt','lisa'):
            if len(v)!=3: viga(f.name,f'{k}: fail | kirjeldus eesti keeles | kirjeldus inglise keeles')
            p=dict(fail=v[0],et=v[1],en=v[2])
            if not (J/'pildid'/v[0]).exists(): viga(f.name,f'pilti pildid/{v[0]} pole')
            if k=='lisa': d['lisa'].append(p)
            else: d[k]=p
        elif k in('meie','otsing'):
            if len(v)!=2: viga(f.name,f'{k}: eesti keeles | inglise keeles')
            d[k]=dict(et=v[0],en=v[1])
        else: d[k]=v[0]
    for k in('et','en','aeg','avaldatud','pilt'):
        if k not in d: viga(f.name,f'puudub {k}:')
    if 'paneel' in d and not (J/'pildid'/d['paneel']).exists(): viga(f.name,f'pilti pildid/{d["paneel"]} pole')
    osad=re.split(r'^# +',m[2],flags=re.M)[1:]
    if len(osad)!=2: viga(f.name,'vaja on kahte pealkirja (# ...): kõigepealt eesti, siis inglise')
    for k,o in zip(KEELED,osad):
        pealkiri,_,sisu=o.partition('\n'); loigud=[re.sub(r'\s*\n\s*',' ',x).strip() for x in re.split(r'\n\s*\n',sisu.strip())]
        if not loigud[0].startswith('>'): viga(f.name,'pealkirja järel peab olema lühike lause: > ...')
        d['t_'+k]=dict(pealkiri=pealkiri.strip(),lyhi=loigud[0].lstrip('> ').strip(),tekst=loigud[1:],rada=('' if k=='et' else 'en/')+d[k]+'/')
    y,*kk=d['aeg'].split('-')
    for k in KEELED:
        kuu=KUUD[k][int(kk[0])-1] if kk else ''; d['aeg_'+k]=f'{kuu[:1].upper()+kuu[1:]} {y}'.strip()
    d['id']=d['et']; d['mustand']=d.get('mustand','').lower() in('jah','yes','1')
    return d
LOOD=[lugu(f) for f in sorted((J/'lood').glob('*.md'))]
LOOD=sorted((l for l in LOOD if MUSTANDID or not l['mustand']),key=lambda l:l['aeg'],reverse=True)
for k in KEELED:
    if len({l[k] for l in LOOD})!=len(LOOD): viga('lood','kahel lool on sama aadress')

# --- fotod ------------------------------------------------------------------
if V.exists():
    for x in V.iterdir(): shutil.rmtree(x) if x.is_dir() else x.unlink()
(V/'pildid').mkdir(parents=True,exist_ok=True); (V/'fondid').mkdir(exist_ok=True)
MOOT={}
def foto(fail,laiused,suhe=None,fookus=(50,50),liide=''):
    """Salvestab pildist vajalikud suurused ilma metaandmeteta; tagastab [(tee, laius, kõrgus)]."""
    v=(fail,tuple(laiused),liide)
    if v in MOOT: return MOOT[v]
    im=ImageOps.exif_transpose(Image.open(J/'pildid'/fail)).convert('RGB')
    if suhe:
        w,h=(im.width,round(im.width/suhe)) if im.width/im.height<suhe else (round(im.height*suhe),im.height)
        im=ImageOps.fit(im,(w,h),centering=(fookus[0]/100,fookus[1]/100))
    r=[]
    for w in sorted({min(w,im.width) for w in laiused}):
        k=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS) if w<im.width else im
        n=f'pildid/{pathlib.Path(fail).stem}{liide}-{w}.jpg'; k.save(V/n,quality=80,optimize=True,progressive=True); r.append((n,k.width,k.height))
    MOOT[v]=r; return r
fookus=lambda l:tuple(float(x) for x in l.get('fookus','50 50').split())

# --- leht -------------------------------------------------------------------
STIIL=re.sub(r'/\*(?! Kirjatüüp).*?\*/\n?','',loe('stiil.css'),flags=re.S)
FIRMA=json.loads(loe('firma.json'))
puhas=lambda js:'\n'.join(r for r in js.split('\n') if 'window.__silm=' not in r).strip()
def keel(t,k): return re.sub(r'\[\[(.*?)\|\|(.*?)\]\]',lambda m:m[1 if k=='et' else 2],t,flags=re.S)
def link(siht,juur): return (juur+siht or './')+('index.html' if KOHALIK else '')
RATAS='<svg class="ratas" viewBox="0 0 180 70" aria-hidden="true"><g stroke="var(--tint)" stroke-width="2" stroke-linejoin="round" fill="none"><path class="tross" d="M90 45L18 60M90 45L162 60"/><path d="M73 20L83 40H97L107 20Z" fill="var(--teras-tume)"/><circle cx="76" cy="20" r="7" fill="var(--teras)"/><circle cx="104" cy="20" r="7" fill="var(--teras)"/><circle cx="90" cy="43" r="4.5" fill="var(--plaat)"/><g class="tross" fill="#b4bab6"><circle cx="18" cy="61" r="4.5"/><circle cx="162" cy="61" r="4.5"/></g></g></svg>'
def paneel(l,k,juur):
    t=l['t_'+k]; silt=('Mustand' if k=='et' else 'Draft') if l['mustand'] else l['aeg_'+k]
    if l.get('demo'): p=saal(False,'Heledamaks!' if k=='et' else 'Brighter!')
    else:
        n,w,h=foto(l.get('paneel',l['pilt']['fail']),(500,),1.3,fookus(l) if 'paneel' not in l else (50,50),'-paneel')[-1]; p=f'<img src="{juur}{n}" width="{w}" height="{h}" alt="" decoding="async">'
    return (f'  <div class="pesa"><a class="ripp" href="{link(t["rada"],juur)}"><span class="pilt" style="view-transition-name:p-{l["id"]}">{p}</span>'
            f'<span class="jutt"><small>{silt}</small><b>{e(t["pealkiri"])}</b><i>{e(t["lyhi"])}</i></span></a>{RATAS}</div>')
def firma(k): return {**FIRMA,"knowsAbout":FIRMA["knowsAbout"][k]}
def pea(rajad,k,og,tyyp,titel,kirj,ld):
    r=[f'<link rel="canonical" href="{AADRESS}{rajad[k]}">']+[f'<link rel="alternate" hreflang="{x}" href="{AADRESS}{rajad[x]}">' for x in KEELED]+[f'<link rel="alternate" hreflang="x-default" href="{AADRESS}{rajad["et"]}">',
       f'<meta property="og:type" content="{tyyp}">','<meta property="og:site_name" content="Süsteemitehnika OÜ">',f'<meta property="og:title" content="{e(titel)}">',f'<meta property="og:description" content="{e(kirj)}">',
       f'<meta property="og:url" content="{AADRESS}{rajad[k]}">',f'<meta property="og:image" content="{AADRESS}{og}">','<meta property="og:image:width" content="1200">','<meta property="og:image:height" content="630">',f'<meta property="og:locale" content="{"et_EE" if k=="et" else "en_GB"}">',
       '<meta name="twitter:card" content="summary_large_image">','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script>']
    return '\n'.join(r)
def leht(rajad,k,titel,kirj,klass,nimi,sisu,naita,og,tyyp,ld,skript):
    rada=rajad[k]; juur='../'*rada.count('/'); teine='en' if k=='et' else 'et'
    t=keel(loe('leht.html'),k)
    for a,b in {'TIITEL':e(titel),'KIRJELDUS':e(kirj),'PEA':pea(rajad,k,og,tyyp,titel,kirj,ld),'STIIL':STIIL,'KLASS':klass,'NIMI':nimi.replace('{{KODU}}',link(KODU[k],juur)),'TEINE':link(rajad[teine],juur),
                'SISU':keel(sisu,k),'PANEELID':'\n'.join(paneel(l,k,juur) for l in naita),'SKRIPT':skript}.items(): t=t.replace('{{'+a+'}}',b)
    t=t.replace('{{JUUR}}',juur); jaak=re.search(r'\{\{[A-Z]+\}\}|\[\[|\]\]',t.rsplit('<script>',1)[0].split('</style>')[-1])
    if jaak: viga(rada or 'esileht','mallist jäi midagi täitmata: '+jaak[0])
    (V/rada).mkdir(parents=True,exist_ok=True); (V/rada/'index.html').write_text(t,encoding='utf-8')

KODU={'et':'','en':'en/'}
TIITEL={'et':'Süsteemitehnika OÜ: automaatika, valgustus ja erilahendused','en':'Süsteemitehnika: automation, lighting and one-off machines, Estonia'}
KIRJ={'et':'Tööstusautomaatika, valgustus ja asjad, mida keegi teine ette ei võta. Disain, mehaanika, elektroonika ja programm ühest kohast. Tallinn.',
      'en':'Industrial automation, lighting and things nobody else will take on. Design, mechanics, electronics and software from one place. Tallinn, Estonia.'}
for k in KEELED:
    vana="if(location.hash==='#en')location.replace('%s');\n"%link('en/','') if k=='et' else ''          # esimese versiooni lingid
    for l in LOOD:
        if l.get('demo') and k=='et': vana+="if(location.hash==='#valgus')location.replace('%s');\n"%link(l['t_et']['rada'],'')
    leht(KODU,k,TIITEL[k],KIRJ[k],'','Süsteemitehnika OÜ',loe('esileht.html').replace('{{ALGSEIS}}',loe('silm_algseis.svg')),LOOD,'og.png','website',
         [firma(k),{"@type":"WebSite","@id":AADRESS+"#leht","url":AADRESS,"name":"Süsteemitehnika OÜ","inLanguage":list(KEELED),"publisher":{"@id":AADRESS+"#firma"}}],vana+'\n'.join(puhas(loe(n)) for n in('silm.js','liin.js','valgus.js')))

def figuur(p,k,juur,laiused,suurus,pohi='',laisk=True):
    r=foto(p['fail'],laiused); f=r[-1]
    return (f'<figure{pohi}><img src="{juur}{f[0]}" srcset="{", ".join(f"{juur}{a} {w}w" for a,w,_ in r)}" sizes="{suurus}" width="{f[1]}" height="{f[2]}" alt="{e(p[k])}" {"loading=lazy" if laisk else "fetchpriority=high"} decoding="async">'
            +('' if pohi else f'<figcaption>{e(p[k])}</figcaption>')+'</figure>')
for i,l in enumerate(LOOD):
    rajad={k:l['t_'+k]['rada'] for k in KEELED}; muud=LOOD[i+1:]+LOOD[:i]
    og=foto(l['pilt']['fail'],(1200,),1200/630,fookus(l),'-jagamiseks')[-1][0]
    for k in KEELED:
        t=l['t_'+k]; juur='../'*rajad[k].count('/'); pohi=f' class="suur" style="view-transition-name:p-{l["id"]}"'
        tekst=f'<p class="lyhi">{e(t["lyhi"])}</p>'+''.join(f'<p>{md(x)}</p>' for x in t['tekst'])
        osa='<div class="osa"><p>[[Meie teha oli||Our part]]</p><ul>'+''.join(f'<li>{e(x)}</li>' for x in l['meie'][k].split(', '))+'</ul></div>' if 'meie' in l else ''
        lisad=l['lisa']; yla=reas=''
        if l.get('demo'):
            laused='<p class="proovi">[[Ütle talle:||Tell it:]]</p><div class="laused">'+''.join(f'<button type="button" class="lause" data-v="{v}">{a if k=="et" else b}</button>' for v,a,b in LAUSED)+'</div>'
            keha=f'<div class="tekst">{tekst}{osa}</div><div><figure{pohi}>{saal(True,LAUSED[0][1 if k=="et" else 2])}</figure>{laused}</div>'
        else:
            yla='    '+figuur(l['pilt'],k,juur,(800,1200,2000),'(max-width:559px) 100vw, (max-width:1160px) 88vw, 968px',pohi,False)+'\n'
            if len(lisad)==1: keha=f'<div class="tekst">{tekst}{osa}</div>{figuur(lisad[0],k,juur,(480,900),"(max-width:699px) 88vw, 420px")}'       # üks lisafoto teksti kõrval
            else:
                keha=f'<div class="tekst">{tekst}</div>{osa}'
                if lisad: reas=f'    <div class="reas r{min(len(lisad),3)}">{"".join(figuur(p,k,juur,(480,900),"(max-width:699px) 88vw, 470px") for p in lisad)}</div>\n'
        sisu=(f'  <article>\n    <div class="loopais"><h1>{e(t["pealkiri"])}</h1><time datetime="{l["aeg"]}">{l["aeg_"+k]}</time></div>\n{yla}    <div class="loosisu">{keha}</div>\n{reas}{loe("kontakt.html")}  </article>\n')
        kirj=t['lyhi']+' '+re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',t['tekst'][0]); kirj=kirj if len(kirj)<=158 else kirj[:158].rsplit(' ',1)[0].rstrip(',;:')+'…'
        ld=[{"@type":"Article","@id":AADRESS+rajad[k]+"#lugu","headline":t['pealkiri'],"description":t['lyhi'],"inLanguage":k,"datePublished":l['avaldatud'],"dateModified":l.get('muudetud',l['avaldatud']),"url":AADRESS+rajad[k],"mainEntityOfPage":AADRESS+rajad[k],
             "image":[AADRESS+og],"author":{"@id":AADRESS+"#firma"},"publisher":{"@id":AADRESS+"#firma"},**({"about":l['meie'][k].split(', ')} if 'meie' in l else {})},firma(k),
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Süsteemitehnika OÜ","item":AADRESS+KODU[k]},{"@type":"ListItem","position":2,"name":t['pealkiri'],"item":AADRESS+rajad[k]}]}]
        leht(rajad,k,f'{l["otsing"][k] if "otsing" in l else t["pealkiri"]} | Süsteemitehnika',kirj,' lugu'+(' demo' if l.get('demo') else ''),'<a href="{{KODU}}">Süsteemitehnika OÜ</a>',sisu,muud,og,'article',ld,puhas(loe('liin.js'))+'\n'+puhas(loe('valgus.js')))

# --- muu --------------------------------------------------------------------
for f in [*(SRC/'fondid').iterdir()]: shutil.copy(f,V/'fondid'/f.name)
for f in (J/'avalik').iterdir(): shutil.copy(f,V/f.name)
if not KOHALIK:
    muutus=lambda l:l.get('muudetud',l['avaldatud'])
    def kirje(rajad,aeg): return ''.join(f'<url><loc>{AADRESS}{rajad[k]}</loc><lastmod>{aeg}</lastmod>'+''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{AADRESS}{rajad[x]}"/>' for x in KEELED)+'</url>\n' for k in KEELED)
    (V/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+kirje(KODU,max(map(muutus,LOOD)))+''.join(kirje({k:l['t_'+k]['rada'] for k in KEELED},muutus(l)) for l in LOOD)+'</urlset>\n',encoding='utf-8')
    (V/'404.html').write_text((V/'index.html').read_text(encoding='utf-8').replace('<head>','<head>\n<base href="/">',1).replace('<h1>Mõtleme välja ja&nbsp;paneme tööle.</h1>','<h1>Seda lehte siin&nbsp;ei&nbsp;ole.</h1>').replace(f'<link rel="canonical" href="{AADRESS}">','<meta name="robots" content="noindex">'),encoding='utf-8')
    voti=next(f.stem for f in (J/'avalik').glob('*.txt') if f.stem!='robots')
    (J/'_indexnow.json').write_text(json.dumps({"host":"systech.ee","key":voti,"keyLocation":f"{AADRESS}{voti}.txt","urlList":[AADRESS+KODU[k] for k in KEELED]+[AADRESS+l['t_'+k]['rada'] for l in LOOD for k in KEELED]}),encoding='utf-8')
mb=sum(f.stat().st_size for f in V.rglob('*') if f.is_file())/1e6
print(f'{V}: {len(LOOD)} lugu ({sum(l["mustand"] for l in LOOD)} mustandit), {len(list(V.rglob("*.html")))} lehte, {mb:.1f} MB, esileht {(V/"index.html").stat().st_size//1024} KB')

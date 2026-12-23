#!/usr/bin/env python3
"""Builds index.html and rulebook.pdf from content/*.html and tools/data.py.  Run: python3 tools/build.py [--pdf]"""
import re,sys,hashlib,glob,os,html
sys.path.insert(0,os.path.dirname(__file__)); ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import diagrams as D, icons, data
from data import FACTIONS,MERC,MDICE,EVENTS,ACTIONS,ARMY
from cards import C
def ic(n): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{icons.ICONS[n]}</svg>'
def dice(s): return ''.join(D.die(x) for x in s)
SUB={'c':'close','l':'loose','x':'flexible','s':'skirmisher','b':'bowmen'};CAT={'F':'foot','H':'horse','E':'elephants','C':'chariots','A':'artillery'}
def tgt(t):
    neg=t[0]=='!'; t=t.lstrip('!')
    if t[0].islower(): return ' or '.join({'c':'any close','l':'any loose','x':'any flexible','s':'any skirmishers'}[k] for k in t)
    if len(t)==1: return {'F':'foot','H':'horse','E':'elephants','C':'chariots'}[t]
    subs=[SUB[k] for k in t[1:]]
    if neg: return 'anything except foot skirmishers'
    if subs==['skirmisher']: return CAT[t[0]]+' skirmishers'
    if subs==['bowmen']: return 'bowmen'
    m=[s for s in subs if s not in('bowmen','skirmisher')]; o=(', '.join(m[:-1])+' or '+m[-1] if len(m)>1 else ''.join(m))+' '+CAT[t[0]] if m else ''
    ex=[x for x in(('skirmishers' if 'skirmisher' in subs else ''),('bowmen' if 'bowmen' in subs else '')) if x]
    return ', '.join([o]*bool(o)+[CAT[t[0]]+' '+x if x=='skirmishers' else x for x in ex])
def abil(sp):
    if not sp: return 'None'
    out=[]
    for tr,ef,te,t in sp:
        w=' or '.join(tr); g={'g':' in open ground','r':' in rough ground','a':''}[te]
        out.append(f'<b>{w}</b> {"destroys" if ef=="K" else "cancels"} {", ".join(tgt(x) for x in t)}{g}')
    return '. '.join(out)
def kind(c,s): return CAT[c]+(', '+SUB[s] if s else '')
def rows(f,only=None,fac=False):
    o=''
    for n,(c,s,g,r,cost,sp) in C[f].items():
        if only is not None and n not in only and n.replace('Vet ','') not in only: continue
        nm=n.replace('Vet ','Veteran '); o+=f'<tr data-f="{f}"><td><b>{nm}</b><br><span>{kind(c,s)}</span></td><td class="dc">{dice(g)}</td><td class="dc">{dice(r)}</td><td>{abil(sp)}</td><td>{cost or "<i>Upgrade only</i>"}</td></tr>'
    return o
TH='<tr><th>Troops</th><th>Open</th><th>Rough</th><th>Ability</th><th>Gold</th></tr>'
def faction(k):
    f=FACTIONS[k]; h=f'<section id="{k}" data-t="{f["name"]}" data-g="Factions" data-i="shield" style="--fc:{f["col"]}"><h1>{f["name"]}</h1><p class="lead">{f["tag"]}</p><p>{f["intro"]}</p>'
    h+='<div class="gw"><div><h3>Strong at</h3><ul>'+''.join(f'<li>{x}</li>' for x in f['good'])+'</ul></div><div><h3>Watch out for</h3><ul>'+''.join(f'<li>{x}</li>' for x in f['watch'])+'</ul></div></div>'
    h+=img('cards-'+k,CAP[k])+'<h2>Where you start</h2><p>Your home regions are worth 12 gold in total. Your capital is <b>'+f['cap']+'</b>.</p>'+img('home-'+k,'Home regions have '+dict(rome='red',carthage='gold',greece='purple',barbarians='green')[k]+' labels.'+(' Cenabum is printed white on our map scan, but it is the Barbarian capital.' if k=='barbarians' else ''))+'<p class="homes">'+''.join(f'<span class="v{v}">{n} <b>{v}</b></span>' for n,v in f['homes'])+'</p>'
    if f['rules']: h+='<h2>Special rules</h2>'+''.join(f'<h3>{a}</h3><p>{b}</p>' for a,b in f['rules'])
    h+='<h2>Starting armies</h2><table><tr><th>Army</th><th>General</th><th>Troops</th></tr>'
    for i,(st,a) in enumerate(ARMY[k]): h+=f'<tr><td>{i+1}</td><td>{GN[k][i]}</td><td>{", ".join((f"{q} " if q>1 else "")+n for n,q in a.items())}</td></tr>'
    h+='</table><h2>Developments</h2>'+img('board-'+k,'Your faction board. The same developments are drawn larger below.')+D.tree(f)+f'<p class="small">The coin shows the cost in gold. Buy left to right along the arrows.</p><h2>Troops</h2><table class="tr">{TH}{rows(k)}</table>'
    if k=='rome': h+=f'<h3>Marian deck</h3><table class="tr">{TH}{rows("marian")}</table>'
    g=f['gens']; h+=f'<p class="small">Best generals: {g[4]}, then {g[5]} (5 stars).</p>'
    if k=='carthage' or k=='greece': h+=''
    return h+'</section>'
GN={'rome':['Scipio Africanus, 4 stars','Marcus Licinius Crassus, 4 stars','Competent, 3 stars','Competent, 3 stars'],'carthage':['Mago Barca, 4 stars','Competent, 3 stars','Competent, 3 stars','Mediocre, 2 stars'],'greece':['Philip of Macedon, 4 stars','Competent, 3 stars','Competent, 3 stars','Mediocre, 2 stars'],'barbarians':['Cassivellaunus, 4 stars','Competent, 3 stars','Mediocre, 2 stars','Mediocre, 2 stars']}
CAP={'rome':'Scipio Africanus, Republican Legionaries, Italian Infantry and Allied Cavalry.','carthage':'Mago Barca, Citizen Spearmen, War Elephants and Numidian Cavalry.','greece':'Philip of Macedon, Hoplites, Phalangites and Companions.','barbarians':'Cassivellaunus, Highland Warriors, Soldurii and Chariots.'}
def merc():
    h='<section id="mercenaries" data-t="Mercenaries" data-g="Factions" data-i="coins"><h1>Mercenaries</h1><p class="lead">Conquer one of these regions, build a barracks, and hire from it the round after.</p><table class="act"><tr><th>Region</th><th>Defence dice</th><th>Who you can hire</th></tr>'
    for r,t in MERC.items(): h+=f'<tr><td><b>{r.split(" (")[0]}</b><br><span>{r.split("(")[1][:-1]}</span></td><td class="dc">{dice(MDICE[r])}</td><td>{", ".join(t)}</td></tr>'
    h+=f'</table><p>Destroyed mercenaries go back to the mercenary deck, not your reserve. Agents can also hire one card at a time with <a href="#agents">Recruit mercenaries</a>, without a barracks.</p><h2>Their cards</h2>{img('cards-mercenaries','Hispanic Scutarii, Numidian Elephants, Thracian Romphaiamen and Skythian Horse Archers.')}<table class="tr">{TH}{rows("mercenaries")}</table><h2>Four special cards</h2><p>These cost 2 gold each and count as skirmishers. In the Clash they add one die to the card in front of them. The die depends on the enemy opposite.</p>{img('special-cards','Read the card from the top: who it goes with, then the die for each kind of enemy.')}<table><tr><th>Card</th><th>Goes with</th><th>Adds</th></tr><tr><td><b>War Dogs</b> (2 cards)</td><td>Horse</td><td>{dice("G")} against foot, {dice("W")} against horse</td></tr><tr><td><b>Incendiary Pigs</b></td><td>Foot</td><td>{dice("R")} against elephants, {dice("Y")} against close, {dice("G")} against others</td></tr><tr><td><b>Flaming Logs</b></td><td>Foot, in a region with both a mountain and a tree</td><td>{dice("R")} against elephants, chariots or close, {dice("G")} against skirmishers, {dice("Y")} against others</td></tr></table></section>'
    return h
S={'vp':D.vp,'round':lambda:D.round_(ic),'tax':D.tax,'build':lambda:D.build(ic),'army':lambda:D.armyc(ic),'flow':D.flow,'assault':D.assault}
from PIL import Image
def pic(n,alt):
    w,h=Image.open(f'{ROOT}/assets/img/{n}.jpg').size; a=html.escape(re.sub('<.*?>','',alt)); return f'<a href="assets/img/{n}.jpg" class="zoom"><img src="assets/img/{n}.jpg" alt="{a}" width="{w}" height="{h}" loading="lazy"></a>'
def img(n,cap): return f'<figure class="fig ph p-{n}">{pic(n,cap)}<figcaption>{cap}</figcaption></figure>'
def guide(m):
    n,*L=m.split('|'); n,_,st=n.partition('+'); return f'<div class="guide g-{n}"><figure class="fig ph">{pic(n,n.replace("-"," ")+", with numbered labels")}</figure><ol class="steps" style="counter-reset:s {int(st or 1)-1}">'+''.join(f'<li>{x}</li>' for x in L)+'</ol></div>'
def walk(): return '<div class="walk">'+''.join(f'<div class="ws" data-s="{i+1}"><figure class="fig ph">{pic(f"walk-{i+1}",t+" step of the example battle")}</figure><div><h2><i>{i+1}</i> {t}</h2>{p}</div></div>' for i,(t,p) in enumerate(D.WALK))+'</div>'
def expand(t):
    t=re.sub(r'\{\{img ([\w-]+)\|(.*?)\}\}',lambda m:img(m[1],m[2]),t); t=re.sub(r'\{\{guide (.*?)\}\}',lambda m:guide(m[1]),t)
    t=t.replace('{{walk}}',walk()).replace('{{new}}','<b class="new">New</b>')
    t=re.sub(r'\{\{svg (\w+)\}\}',lambda m:S[m[1]](),t); t=re.sub(r'\{\{icon (\w+)\}\}',lambda m:ic(m[1]),t)
    t=re.sub(r'\{\{die (\w)\}\}',lambda m:D.die(m[1]),t); t=re.sub(r'\{\{face (\w) (\w)\}\}',lambda m:D.dface(m[1],m[2]),t)
    F={'B':'XS','W':'XXS','G':'KXXS','Y':'KXXXS','R':'KKXXXS'}
    t=t.replace('{{dicerows}}',''.join(f'<tr><td>{D.NAMES[c].title()}</td><td class="dc">'+''.join(D.dface(c,x) for x in s)+''.join(D.die(c) for _ in range(6-len(s)))+'</td></tr>' for c,s in F.items()))
    t=t.replace('{{events}}',''.join(f'<tr><td><b>{n}</b></td><td>{e}</td><td><span class="ev {l}">{l}</span> {c}</td></tr>' for n,e,l,c in EVENTS)).replace('{{actioncounts}}',', '.join(f'{a} {n}' for a,n in ACTIONS)+'.')
    t=t.replace('{{troops}}','<table class="tr" id="tt">'+TH+''.join(rows(f) for f in C)+'</table>')
    assert '{{' not in t, re.findall(r'\{\{.*?\}\}',t); return t
def sections():
    raw=''.join(open(f,encoding='utf8').read() for f in sorted(glob.glob(ROOT+'/content/0[1-3]*.html')))
    ref=open(ROOT+'/content/05-reference.html',encoding='utf8').read()
    allh=expand(raw)+''.join(faction(k) for k in FACTIONS)+merc()+expand(ref)
    d={m[1]:m[0] for m in re.finditer(r'<section id="(\w+)".*?</section>',allh,re.S)}
    order='start learn setup map cards initiative agents tax campaign spend region battle walk cities navies rome carthage greece barbarians mercenaries unplayed quick events troops terms changes about'.split()
    assert set(order)==set(d),set(order)^set(d); return [d[k] for k in order]
def meta(s): return re.search(r'id="(\w+)" data-t="(.*?)" data-g="(.*?)" data-i="(\w+)"',s).groups()
def ver(p): return hashlib.md5(open(ROOT+'/'+p,'rb').read()).hexdigest()[:8]
HERO=[('rome','Rome'),('carthage','Carthage'),('greece','Greece'),('barbarians','Barbarians')]
def src(n): return f'src="assets/img/{n}.jpg?v={ver(f"assets/img/{n}.jpg")}"'
def banner(s):
    # site only: the page title sits on a banner with art. The PDF keeps plain headings.
    i=meta(s)[0]
    if i=='start':
        h='<div class="hero"><div class="ln">'+''.join(f'<a href="#{k}" style="--fc:{FACTIONS[k]["col"]}"><picture><source media="(min-width:621px)" srcset="assets/img/one-{k}.jpg?v={ver(f"assets/img/one-{k}.jpg")}" width="507" height="620"><img {src("hero-"+k)} alt="" width="720" height="516"></picture><b>{n}</b></a>' for k,n in HERO)+'</div><div class="ht">'
        return re.sub(r'(<h1>.*?</h1>\s*<p class="lead">.*?</p>)',lambda m:h+m[1]+'</div></div>',s,count=1,flags=re.S)
    return re.sub(r'(<h1>.*?</h1>(?:<p class="lead">.*?</p>)?)',lambda m:f'<div class="bn"><img {src("bn-"+i)} alt="" width="720" height="456" loading="lazy"><div>{m[1]}</div></div>',s,count=1,flags=re.S)
def site(sec):
    nav='';g=None
    for s in sec:
        i,t,gr,k=meta(s)
        if gr!=g: nav+=('</div>' if g else '')+f'<div class="ng"><h4>{gr}</h4>'; g=gr
        nav+=f'<a href="#{i}">{ic(k)}<span>{t}</span></a>'
    nav+='</div>'; desc='An unofficial fan rulebook for Total War: ROME - The Board Game. Faster battles, clear diagrams and quick reference, free to use.'
    return f'''<!doctype html>
<!-- Generated by tools/build.py. Edit content/ and tools/, not this file. -->
<html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Line of Battle: a fan rulebook for Total War: ROME - The Board Game</title><meta name="description" content="{desc}"><meta property="og:title" content="Line of Battle"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://rtw.skirmishgames.app/assets/img/og.jpg"><meta property="og:url" content="https://rtw.skirmishgames.app/"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#5a120e"><link rel="icon" href="assets/icon.svg"><link rel="stylesheet" href="css/common.css?v={ver('css/common.css')}"><link rel="stylesheet" href="css/styles.css?v={ver('css/styles.css')}"><script>try{{document.documentElement.dataset.theme=localStorage.getItem('theme')||'light'}}catch(e){{}}document.documentElement.classList.add('js')</script></head>
<body><header><button id="menu" aria-label="Menu" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24"><path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" stroke-width="2.200" stroke-linecap="round"/></svg></button><a class="brand" href="#start">{ic("laurel")}<span>Line of Battle</span></a><div class="search"><input id="q" type="search" placeholder="Search" aria-label="Search the rules" autocomplete="off"><div id="res" role="listbox" hidden></div></div><button id="theme" aria-label="Switch between light and dark"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 3a9 9 0 1 0 9 9 7 7 0 0 1-9-9z"/></svg></button></header>
<div class="wrap"><nav id="nav">{nav}<a class="dl" href="line-of-battle-rulebook.pdf" download>Print version (PDF)</a><a class="dl" href="quick-reference.pdf" target="_blank" rel="noopener">Quick reference sheet (PDF)</a><a class="dl" href="combat-test-sheet.pdf" download>Battle test sheet (PDF)</a></nav><main id="main">{''.join(banner(x) for x in sec)}<div id="pn"></div></main></div>
<script src="js/app.js?v={ver('js/app.js')}"></script></body></html>'''
def pdf(sec):
    from weasyprint import HTML
    sec=[s for s in sec if 'id="troops"' not in s]
    toc='';g=None
    for s in sec:
        i,t,gr,k=meta(s)
        if gr!=g: toc+=f'<h4>{gr}</h4>'; g=gr
        toc+=f'<a href="#{i}">{t}</a>'
    h=f'<html lang="en-CA"><head><meta charset="utf-8"><title>Line of Battle rulebook</title><link rel="stylesheet" href="css/print.css"></head><body><div class="cover"><img class="cv" src="assets/img/cover.jpg" alt=""><div class="ci">{ic("laurel").replace("currentColor","#f1d98a")}</div><h1>Line of Battle</h1><p>A fan rulebook for<br>Total War: ROME - The Board Game</p><p class="v">Playtest version 1</p><p class="f">Unofficial. Not affiliated with CCC Games, Creative Assembly or SEGA. You need the original game to play.</p></div><div class="toc"><h1>Contents</h1><div>{toc}</div></div>{"".join(sec)}</body></html>'
    HTML(string=h.replace('currentColor','#8f1d18'),base_url=ROOT+'/').write_pdf(ROOT+'/line-of-battle-rulebook.pdf')
def quick(sec):
    # one landscape page: use the largest type that still fits
    from weasyprint import HTML,CSS
    s=[x for x in sec if 'id="quick"' in x][0]; body=re.search(r'<div class="cols">(.*)</div>\s*</section>',s,re.S)[1]
    h=f'<html lang="en-CA"><head><meta charset="utf-8"><title>Line of Battle quick reference</title><link rel="stylesheet" href="css/quick.css"></head><body><div class="top"><b>Line of Battle</b><span>Quick reference, playtest version 1</span><i>rtw.skirmishgames.app</i></div><div class="cols">{body}</div></body></html>'.replace('currentColor','#8f1d18')
    z=11.0
    while True:
        d=HTML(string=h,base_url=ROOT+'/').render(stylesheets=[CSS(string=f'body{{font-size:{z:.2f}pt}}')])
        if len(d.pages)==1: break
        z-=.1; assert z>7,'quick reference no longer fits on one page'
    d.write_pdf(ROOT+'/quick-reference.pdf'); print(f'quick reference at {z:.1f}pt')
if __name__=='__main__':
    s=sections(); open(ROOT+'/index.html','w',encoding='utf8').write(site(s)); print('index.html',os.path.getsize(ROOT+'/index.html')//1024,'KB')
    if '--pdf' in sys.argv: pdf(s); quick(s); print('pdf done')

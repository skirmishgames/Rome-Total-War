"""Original diagrams. Fixed parchment colours so they read the same in light mode, dark mode and print."""
DC={'R':'#c22a20','Y':'#e0b71c','G':'#2f9a4a','W':'#ffffff','B':'#2b2826'}
INK='#2a221b';RED='#8f1d18';GOLD='#a57b2a';MUT='#6a5d4c'
def face(x,y,c,f,s=17):
    k='#fff' if c in 'RGB' else INK; o=f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*.2:.1f}" fill="{DC[c]}" stroke="{INK}" stroke-width=".9"/>'
    q=s/17
    if f=='X': o+=f'<path d="M{x+4*q} {y+4*q}L{x+s-4*q} {y+s-4*q}M{x+s-4*q} {y+4*q}L{x+4*q} {y+s-4*q}" stroke="{k}" stroke-width="{2.2*q}"/>'
    if f=='S': o+=f'<text x="{x+s/2}" y="{y+s-4*q}" font-family="Georgia,serif" font-weight="700" font-size="{13*q}" fill="{k}" text-anchor="middle">S</text>'
    if f=='K':
        cx=x+s/2;cy=y+s/2-1; o+=f'<circle cx="{cx}" cy="{cy}" r="{4.9*q}" fill="{k}"/><rect x="{cx-2.7*q}" y="{cy+3*q}" width="{5.4*q}" height="{4*q}" fill="{k}"/><circle cx="{cx-1.9*q}" cy="{cy+.3}" r="{1.3*q}" fill="{DC[c]}"/><circle cx="{cx+1.9*q}" cy="{cy+.3}" r="{1.3*q}" fill="{DC[c]}"/>'
    return o
NAMES={'R':'RED','Y':'YELLOW','G':'GREEN','W':'WHITE','B':'BLACK'}
FN={'K':'Skull','X':'X','S':'S','':'blank'}
def die(c): return f'<span class="die"><svg viewBox="0 0 19 19" role="img" aria-label="{NAMES[c]} die">{face(1,1,c,"")}</svg></span>'
def dface(c,f): return f'<span class="die"><svg viewBox="0 0 19 19" role="img" aria-label="{FN[f]}">{face(1,1,c,f)}</svg></span>'
_n=[0]
def svg(w,h,b,alt,cls=''):
    _n[0]+=1; b=b.replace('id="ah"',f'id="ah{_n[0]}"').replace('url(#ah)',f'url(#ah{_n[0]})')
    return f'<figure class="fig {cls}"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{alt}">{b}</svg></figure>'
def T(x,y,t,s=12,a='middle',w=400,c=INK): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" font-weight="{w}" fill="{c}">{t}</text>'
W,H=96,58
def cost(x,y,t,c=INK): return f'<circle cx="{x}" cy="{y}" r="11.5" fill="{c}" stroke="#fff" stroke-width="1.5"/>'+T(x,y+4.5,t,13,'middle',700,'#fff')
DEF=f'<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.4" markerHeight="4.4" orient="auto"><path d="M0 0l10 5-10 5z" fill="{INK}"/></marker></defs>'
WALK=[('Deploy','<p>Both sides have placed three battle cards. Rome\'s Velites stand behind the Italian Infantry. Carthage\'s Slingers stand behind the Libyan Spearmen.</p>'),
('Manoeuvre','<p>Carthage has fewer stars and goes first, with one swap. Its cavalry is wasted in the rough, so positions 1 and 3 change places.</p><p>Rome has two swaps. Its cavalry faces spears that can cancel its attack, so positions 2 and 3 change places. Rome doesn\'t need the second swap.</p>'),
('Volley','<p>Velites roll their two WHITE rough dice: an X and a blank. The Citizen Spearmen are <b>wounded</b> and turn sideways. The Slingers roll one WHITE at the Legionaries and miss.</p>'),
('Clash','<p><b>Position 1.</b> Both sides roll an X. It is the second wound for the Citizen Spearmen, so they are destroyed. The Italians are wounded.</p><p><b>Position 2.</b> An X each, so both are wounded. The Spearmen\'s S does nothing, because it works only against loose horse and chariots.</p><p><b>Position 3.</b> Rome\'s S does nothing against loose horse. Carthage rolls a Skull and destroys the Allied Cavalry.</p>'),
('Pursuit','<p>The Italians have nobody opposite, but they are foot and have already fought. The Hispanic Cavalry is free to attack anyone. It picks the wounded Legionaries and rolls an X: destroyed.</p><p><b>Result.</b> Rome has one battle card left, so its army is destroyed. It started with 4 troop cards, so Carthage wins a <b>Total Victory</b>.</p>')]
def tree(f):
    cw,ch,g=146,62,16;b=DEF;rows=f['dev'];cut=f.get('cut',[])
    pos=lambda r,c:(4+c*(cw+15),24+r*(ch+g))
    for c in range(3): x=pos(0,c)[0]; b+=f'<rect x="{x+48}" y="2" width="50" height="17" rx="3" fill="#e0b71c" stroke="{INK}" stroke-width=".8"/>'+T(x+73,15,'+1 VP',11,'middle',700)
    L=[]
    for r,row in enumerate(rows):
        for c in (0,1):
            if row[c] and row[c+1] and (r,c) not in cut: L.append(((r,c),(r,c+1)))
    for a,z in L+[tuple(e) for e in f['extra']]:
        x1,y1=pos(*a);x2,y2=pos(*z);b+=f'<path d="M{x1+cw} {y1+ch/2+ (6 if a[0]!=z[0] else 0)*(1 if z[0]>a[0] else -1)}L{x2-1} {y2+ch/2-(14 if z[0]>a[0] else -14 if z[0]<a[0] else 0)}" stroke="{INK}" stroke-width="2" marker-end="url(#ah)"/>'
    for r,row in enumerate(rows):
        for c,d in enumerate(row):
            if not d: continue
            x,y=pos(r,c);b+=f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="5" fill="{f["col"]}"/>'+T(x+8,y+17,d[0],11.8 if len(d[0])<17 else 10.2,'start',700,'#fff')+f'<circle cx="{x+cw-13}" cy="{y+13}" r="8.5" fill="#f1d98a"/>'+T(x+cw-13,y+17,d[1],11.5,'middle',700)
            ws=d[2].split();ln=[''];
            for w in ws:
                if len(ln[-1])+len(w)>22: ln.append(w)
                else: ln[-1]=(ln[-1]+' '+w).strip()
            for i,t in enumerate(ln[:3]): b+=T(x+8,y+32+i*12.5,t,10.6,'start',400,'#fff')
    return svg(480,24+5*(ch+g)-g+4,b,f['name']+' development tree')
# ---- HTML blocks
def vp():
    I=[('Rich taxes','1 to 4','20 gold or more in one Taxation phase'),('Win battles','1 or 2','2 for destroying an army of 4+ troop cards'),('Take home regions','2 to 4','1 plus the value of a rival\'s home region'),('Rule the sea','1','Sink a whole navy of 2 or more ships'),('Develop','1','For each finished column on your board'),('Expand','1 and 1','First time you control 5, then 10, regions outside home')]
    return '<div class="vps">'+''.join(f'<div><b class="pt">{p}</b><b>{t}</b><span>{d}</span></div>' for t,p,d in I)+'</div>'
def round_(ic):
    I=[('initiative','hourglass','Initiative','Bid for turn order'),('agents','eye','Agents','Trade, spy, sabotage'),('tax','coins','Taxation','Collect gold and VP'),('campaign','standard','Campaign','March, conquer, fight'),('spend','temple','Spending','Troops, buildings, ideas')]
    return '<div class="rnd">'+''.join(f'<a href="#{a}">{ic(i)}<b>{n+1}. {t}</b><span>{d}</span></a>' for n,(a,i,t,d) in enumerate(I))+'</div>'
def tax():
    return '<div class="sum"><div><b>Regions</b><span>value of each, less unrest</span></div><i>+</i><div><b>Markets</b><span>1 each if joined by road</span></div><i>+</i><div><b>Wonder</b><span>2 from every rival</span></div><i>=</i><div class="hot"><b>Score VP</b><span>then pay upkeep</span></div></div>'
def build(ic):
    I=[('Market','2','Gold and trade'),('Barracks','2','Garrison and hiring'),('Walls','2','Harder to storm'),('Road','1','Speed and markets'),('Wonder','6','Drains every rival')]
    P={'Market':'<path d="M5 22h30v12H5zM2 22l5-13h26l5 13z"/>','Barracks':'<path d="M4 34V16l16-9 16 9v18h-11V24h-10v10z"/>','Walls':'<path d="M3 34V12h6v5h5v-5h12v5h5v-5h6v22h-12v-8a5 5 0 0 0-10 0v8z"/>','Road':'<path d="M15 5h10l9 30H6zM19 9v5h2V9zM18.500 18v6h3v-6zM18 28v5h4v-5z" fill-rule="evenodd"/>','Wonder':'<path d="M20 4L2 15h36zM5 17h5v14H5zM13 17h5v14h-5zM22 17h5v14h-5zM30 17h5v14h-5zM2 33h36v4H2z"/>'}
    return '<div class="bld">'+''.join(f'<div><svg viewBox="0 0 40 40" fill="currentColor">{P[n]}</svg><b>{n}</b><span class="gold">{g}</span><span>{d}</span></div>' for n,g,d in I)+'</div>'
def armyc(ic):
    return '<div class="army"><div><b>General</b><em>1</em><span>needed to enter the map</span></div><div class="hot"><b>Battle cards</b><em>2 to 6</em><span>foot, horse, chariots, elephants, bowmen</span></div><div><b>Skirmishers</b><em>0 to 2</em><span>foot or horse, marked with the drawn bow</span></div><div><b>Artillery</b><em>0 to 2</em><span>scorpios, ballistae, onagers</span></div></div>'
def flow():
    return '''<ol class="flow"><li><div class="q">Is another player's army there?</div><div class="a"><b>Yes</b> <a href="#meet">Meet it.</a> Battle, avoid or share the region with an ally. If you win, carry on below.</div><div class="n">No</div></li>
<li><div class="q">Is it a home region, or does it have a barracks?</div><div class="a"><b>Yes</b> It has a garrison. <a href="#cities">Assault it or besiege it.</a></div><div class="n">No</div></li>
<li class="end"><div class="q">It's independent.</div><div class="a"><a href="#conquer">Roll its defence dice.</a> If your army survives, the region is yours, even if another player's marker was there. That makes you enemies.</div></li></ol>'''
def assault():
    return f'<div class="vs"><div><b>The city</b><p>{die("R")} for each point of value</p><p>+1 {die("R")} always</p><p>+1 {die("R")} if it has a barracks</p><p>+1 {die("R")} if an army shelters there</p></div><i>against</i><div><b>Your army</b><p>{die("G")} or better for each foot battle card</p><p>good going dice of artillery</p><p>top die on your general</p></div></div>'

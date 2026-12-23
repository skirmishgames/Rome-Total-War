#!/usr/bin/env python3
"""Composes the annotated example pictures in assets/img from scans kept outside the repo.
Run only when an example changes: python3 tools/images.py <scan folder> <component folder>"""
import sys,os,math
from PIL import Image,ImageDraw,ImageFont,ImageOps
Image.MAX_IMAGE_PIXELS=None
T,U=sys.argv[1:3]; OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets/img/')
FP='/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf'
def font(s):
    f=ImageFont.truetype(FP,s); f.set_variation_by_axes([700]); return f
RED=(143,29,24);GOLD=(165,123,42);INK=(42,34,27);PAPER=(253,250,242);GRN=(47,112,64)
SH={}
def sheet(k): 
    if k not in SH: SH[k]=Image.open(f'{T}/{k}.full.png').convert('RGB')
    return SH[k]
def cardi(k,n,w=761,h=1033): x,y=n%10*w,n//10*h; return sheet(k).crop((x,y,x+w,y+h))
def act(r,c): return cardi('A0360B',r*10+c,802,1088)
def rounded(im,r):
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),r,fill=255);o=im.convert('RGBA');o.putalpha(m);return o
def save(im,n,w=None,q=84):
    im=im.convert('RGB')
    if w and im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(OUT+n+'.jpg',quality=q,optimize=True,progressive=True)
def badge(d,x,y,t,r=30,c=RED):
    d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline='white',width=max(3,r//8));d.text((x,y),str(t),font=font(int(r*1.25)),fill='white',anchor='mm')
def tag(d,x,y,t,s=30,bg=PAPER,fg=INK,anchor='lt'):
    f=font(s);b=d.textbbox((0,0),t,font=f);w,h=b[2]-b[0]+s*.7,s*1.35
    if 'm' in anchor[0]: x-=w/2
    if anchor[0]=='r': x-=w
    d.rounded_rectangle((x,y,x+w,y+h),s*.25,fill=bg,outline=INK,width=2);d.text((x+w/2,y+h/2),t,font=f,fill=fg,anchor='mm')
def arrow(d,p,c=RED,w=16):
    for a,b in zip(p,p[1:]): d.line((a,b),fill='white',width=w+8)
    for a in p[1:-1]: d.ellipse((a[0]-w/2-4,a[1]-w/2-4,a[0]+w/2+4,a[1]+w/2+4),fill='white')
    for a,b in zip(p,p[1:]): d.line((a,b),fill=c,width=w)
    for a in p[1:-1]: d.ellipse((a[0]-w/2,a[1]-w/2,a[0]+w/2,a[1]+w/2),fill=c)
    (x1,y1),(x2,y2)=p[-2:];g=math.atan2(y2-y1,x2-x1);k=w*2.3
    for s,col in((1.25,'white'),(1,c)):
        q=[(x2+math.cos(g)*k*.7*s,y2+math.sin(g)*k*.7*s)]+[(x2+math.cos(g+t)*k*s*.9,y2+math.sin(g+t)*k*s*.9) for t in(2.25,-2.25)];d.polygon(q,fill=col)
PC={}
def piece(im,n,x,y,h):
    if n not in PC: PC[n]=Image.open(U+'/Assets/'+{'army':'Pieces/Roman 1 - clear.png','navy':'Pieces/Piece, Navy - crop, red.png','agent':'Pieces/Roman Agent - clear.png'}[n]).convert('RGBA')
    p=PC[n].resize((round(PC[n].width*h/PC[n].height),h),Image.LANCZOS);g=Image.new('RGBA',p.size,(255,255,255,0));a=p.split()[3]
    from PIL import ImageFilter
    e=a.filter(ImageFilter.MaxFilter(7));g.paste((255,255,255,255),mask=e);im.paste(g,(round(x-p.width/2),round(y-h)),g);im.paste(p,(round(x-p.width/2),round(y-h)),p)
def mp(b,w):
    c=sheet('A73750').crop(b);s=w/c.width;c=c.resize((w,round(c.height*s)),Image.LANCZOS);return c,ImageDraw.Draw(c),lambda x,y:((x-b[0])*s,(y-b[1])*s)
m1=lambda x,y:(1300+x*2.65,300+y*2.65); m2=lambda x,y:(3700+x*3.0515,2300+y*3.0515); m3=lambda x,y:(300+x*2.65,3300+y*2.65)
bx=lambda f,a,b,c,d:tuple(round(v) for v in f(a,b)+f(c,d))
# map features
im,d,P=mp(bx(m1,690,330,1640,1130),1200)
for n,(x,y) in enumerate([(690+30,395),(935,470),(1010,690),(905,300+65),(1330,560),(1510,1050),(1320,1110)],1): pass
for n,q in ((1,(935,850)),(2,(1110,815)),(3,(905,370)),(4,(1240,520)),(5,(1475,960)),(6,(1360,1050)),(7,(1600,890))): badge(d,*P(*m1(*q)),n,26)
save(im,'map-features')
im,d,P=mp(bx(m2,1150,560,1620,860),900)
for n,q in ((8,(1572,738)),(9,(1390,735)),(10,(1520,640))): badge(d,*P(*m2(*q)),n,26)
save(im,'map-features-2')
# movement
im,d,P=mp(bx(m1,370,235,1130,640),1200)
f=lambda *q:P(*m1(*q))
piece(im,'army',*f(420,385),105);arrow(d,[f(470,370),f(640,322)]);badge(d,*f(560,344),2,25)
piece(im,'army',*f(765,500),105);arrow(d,[f(790,478),f(888,552)]);badge(d,*f(842,517),2,25)
tag(d,*f(376,240),'River: costs 2',28);tag(d,*f(1125,612),'Mountains: costs 2',28,anchor='rt')
save(im,'move-terrain')
im,d,P=mp(bx(m1,370,220,1130,640),1200)
f=lambda *q:P(*m1(*q))
road=[f(465,480),f(620,520),f(800,455),f(1000,285)]
for a,b in zip(road,road[1:]): d.line((a,b),fill=(70,52,34),width=26)
for a,b in zip(road,road[1:]): d.line((a,b),fill=(190,165,125),width=17)
for q in road[1:3]: d.ellipse((q[0]-13,q[1]-13,q[0]+13,q[1]+13),fill=(70,52,34))
piece(im,'army',*f(430,520),105);arrow(d,[f(480,455),f(620,466),f(790,400),f(965,262)],GRN);badge(d,*f(700,432),1,27,GRN)
tag(d,*f(376,612),'By road: 3 regions for 1, even over the river',28)
save(im,'move-road')
# sea
im,d,P=mp(bx(m2,560,60,1000,460),1000)
f=lambda *q:P(*m2(*q))
piece(im,'army',*f(625,368),125);arrow(d,[f(660,335),f(715,308)]);badge(d,*f(688,350),1,29)
piece(im,'navy',*f(758,345),120);arrow(d,[f(735,285),f(690,228)],GRN);badge(d,*f(700,268),1,29,GRN);arrow(d,[f(700,212),f(835,225)]);badge(d,*f(752,214),1,29)
tag(d,*f(566,436),'Army: 2 of its 3. Navy: 3 of its 4.',30)
save(im,'sea')
# market
im,d,P=mp(bx(m2,170,170,730,490),1200)
f=lambda *q:P(*m2(*q))
def rd(a,b): d.line((a,b),fill=(70,52,34),width=26);d.line((a,b),fill=(190,165,125),width=17)
A,B,C_,E_=f(355,318),f(470,325),f(470,388),f(600,340)
rd(A,B);rd(B,C_);rd(A,C_)
def mk(p,t,c):
    x,y=p;d.rectangle((x-34,y-6,x+34,y+26),fill=(140,106,60),outline=INK,width=3);d.polygon([(x-44,y-6),(x-32,y-36),(x+32,y-36),(x+44,y-6)],fill=(201,85,61),outline=INK);badge(d,x+46,y+24,t,25,c)
mk(A,'+1',GRN);mk(B,'+1',GRN);mk(C_,'+1',GRN);mk(E_,'0',RED)
save(im,'market')
# home regions
for k,b in {'rome':bx(m2,140,60,740,650),'greece':bx(m2,715,20,1450,690),'carthage':bx(m3,250,560,1990,1105),'barbarians':bx(m1,130,0,1130,730)}.items(): im,d,P=mp(b,1000);save(im,'home-'+k,q=80)
# faction boards
for i,k in enumerate(('rome','carthage','greece','barbarians'),1):
    b=Image.open(f'{T}/../fbx-{i}.png').convert('RGB');save(b,'board-'+k,1400,80)
    if k=='rome':
        d=ImageDraw.Draw(b);s=b.width/1313
        for n,(x,y) in enumerate([(112,232),(112,335),(600,184),(690,215),(188,850),(60,218),(1262,240),(1262,640)],1): badge(d,x*s,y*s,n,round(22*s))
        save(b,'board-guide',1500)
# card guides
def guide(im,marks,name,w):
    c=Image.new('RGB',(im.width+40,im.height+40),PAPER);r=rounded(im,34);c.paste(r,(20,20),r);d=ImageDraw.Draw(c)
    for n,(x,y) in enumerate(marks,1): badge(d,20+x,20+y,n,36)
    save(c,name,w)
guide(cardi('EA42F1',0),[(205,60),(205,195),(205,365),(205,600),(205,790),(640,955),(640,70)],'card-troop',640)
guide(cardi('EA42F1',7),[(205,190),(205,420),(205,860),(205,955),(700,880)],'card-general',640)
guide(act(0,0),[(395,125),(690,330),(700,650),(700,905)],'card-action',640)
# events trio
c=Image.new('RGB',(802*3+80,1088+40),PAPER)
for i,(r,k) in enumerate(((1,6),(1,3),(4,3))): q=rounded(act(r,k),30);c.paste(q,(20+i*822,20),q)
save(c,'events',1200)
# action pictures
for n,(r,k) in dict(spy=(0,0),trade=(0,8),protests=(1,6),treaty=(2,3),distrust=(3,1),riots=(3,3),recruit=(3,5),rebel=(3,7),bribe=(4,1),double=(4,5),sabotage=(4,7),assassination=(5,0),theft=(5,3)).items(): save(act(r,k).crop((102,98,440,496)),'a-'+n,150,82)
# setup
def back(n,w): i=Image.open(U+'/Assets/Components (Setup)/Cardbacks/'+n).convert('RGB');return rounded(i.resize((w,round(i.height*w/i.width)),Image.LANCZOS),14)
b=Image.open(f'{T}/../fbx-1.png').convert('RGB').resize((1000,713),Image.LANCZOS);W=1500;c=Image.new('RGB',(W,1150),(233,223,200));d=ImageDraw.Draw(c);c.paste(b,(250,100))
def put(n,x,y,w,t): i=back(n,w);c.paste(i,(x,y),i);tag(d,x+w/2,y+i.height-46,t,28,anchor='mt')
put('Cardback - Ship.png',35,60,180,'3 ships');put('Cardback - Ship.png',35,330,180,'2 ships');put('Cardback - Rome 1.png',1285,40,180,'Reserve');put('Cardback - Action.png',1285,312,180,'5 cards');put('Cardback - Initiative.png',1285,580,180,'1 card')
for i in range(4): put('Cardback - Rome 1.png',285+i*238,835,200,f'Army {i+1}')
piece(c,'agent',640,190,170);piece(c,'agent',720,190,170);tag(d,775,40,'2 agents',28)
for x in(85,150): d.ellipse((x-36,570-0,x+36,642-0),fill=(224,183,28),outline=INK,width=4);d.text((x,606),'1',font=font(38),fill=INK,anchor='mm')
tag(d,125,655,'2 gold',28,(241,217,138),anchor='mt')
save(c,'setup')
# walkthrough
import diagrams as D
K={'lib':('4D59A6',0),'cit':('4D59A6',1),'his':('4D59A6',3),'sli':('4D59A6',17),'leg':('9493A8',0),'ita':('9493A8',3),'cav':('9493A8',5),'vel':('9493A8',6)}
CW,CH=300,407;LW=430
def dief(d,x,y,c,f,s=58):
    col={'R':(194,42,32),'Y':(224,183,28),'G':(47,154,74),'W':(255,255,255),'B':(43,40,38)}[c];k='white' if c in'RGB' else INK
    d.rounded_rectangle((x,y,x+s,y+s),11,fill=col,outline=INK,width=3)
    if f=='X': d.line((x+14,y+14,x+s-14,y+s-14),fill=k,width=8);d.line((x+s-14,y+14,x+14,y+s-14),fill=k,width=8)
    if f=='S': d.text((x+s/2,y+s/2),'S',font=font(44),fill=k,anchor='mm')
    if f=='K': cx,cy=x+s/2,y+s/2-3;d.ellipse((cx-17,cy-17,cx+17,cy+15),fill=k);d.rectangle((cx-9,cy+9,cx+9,cy+22),fill=k);[d.ellipse((cx+q-5,cy-3,cx+q+5,cy+7),fill=col) for q in(-7,7)]
def lay(cols,name,dice={},arr=None):
    H=1150;c=Image.new('RGB',(3*LW+40,H),PAPER);d=ImageDraw.Draw(c)
    for i,(t,u) in enumerate(cols):
        x=20+i*LW;d.rounded_rectangle((x,0,x+LW-14,H),26,fill=(217,205,184) if i==0 else (223,232,207));d.text((x+(LW-14)/2,24),f'{i+1}'+(' ROUGH' if i==0 else ''),font=font(30),fill=(106,93,76),anchor='mm')
        for s,q in((0,t),(1,u)):
            if not q: continue
            n,st,sup=(list(q)+['',None])[:3]; cx=x+(LW-14)/2; cy=290 if s==0 else 830
            if sup:
                z=rounded(cardi(*K[sup]).resize((CW,CH),Image.LANCZOS),14); y=(cy-CH//2-28) if s==0 else (cy-CH//2+62); c.paste(z,(round(cx-CW/2+(40 if s else -40)),round(y)),z)
            z=rounded(cardi(*K[n]).resize((CW,CH),Image.LANCZOS),14)
            if st=='w': z=z.rotate(-90,expand=True)
            if st=='dead': z.putalpha(z.split()[3].point(lambda v:v*.45))
            px,py=round(cx-z.width/2),round(cy-z.height/2); c.paste(z,(px,py),z)
            if st=='dead': d.line((px+40,py+60,px+z.width-40,py+z.height-60),fill=RED,width=26);d.line((px+z.width-40,py+60,px+40,py+z.height-60),fill=RED,width=26)
            if st=='w': tag(d,cx,py+z.height-50,'Wounded',30,(233,136,44),(255,255,255),'mt')
        for s in(0,1):
            for j,(a,f) in enumerate(dice.get((i,s),[])): dief(d,(x+18+j*64) if s==0 else (x+LW-32-64*(len(dice[(i,s)])-j)),530,a,f)
    if arr: arrow(d,arr,GOLD,22)
    save(c,name,1100,82)
s0=[(('his',),('ita','','vel')),(('lib','','sli'),('cav',)),(('cit',),('leg',))]
lay(s0,'walk-1')
s1=[(('cit',),('ita','','vel')),(('lib','','sli'),('leg',)),(('his',),('cav',))];lay(s1,'walk-2')
lay([(('cit','w'),('ita','','vel')),s1[1],s1[2]],'walk-3',{(0,1):[('W','X'),('W','')],(1,0):[('W','')]})
lay([(('cit','dead'),('ita','w','vel')),(('lib','w','sli'),('leg','w')),(('his',),('cav','dead'))],'walk-4',{(0,0):[('W','X'),('B','')],(0,1):[('W',''),('W','X')],(1,0):[('W','X'),('W','S')],(1,1):[('Y','X'),('W','')],(2,0):[('G','K'),('W','')],(2,1):[('Y','S')]})
lay([(None,('ita','w','vel')),(('lib','w','sli'),('leg','dead')),(('his',),None)],'walk-5',{(2,0):[('G','X'),('W','')]},[(985,615),(880,690),(770,760)])

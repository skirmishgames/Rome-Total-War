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
GR=((150,146,138),(118,114,107),(92,88,82))
def cyl(d,x,y,r=30):
    e=r*.36;h=r*1.25
    d.rectangle((x-r,y-h,x+r,y),fill=GR[1]);d.ellipse((x-r,y-e,x+r,y+e),fill=GR[1],outline=INK,width=3);d.rectangle((x-r+2,y-h,x+r-2,y),fill=GR[1]);d.line((x-r,y-h,x-r,y),fill=INK,width=3);d.line((x+r,y-h,x+r,y),fill=INK,width=3);d.ellipse((x-r,y-h-e,x+r,y-h+e),fill=GR[0],outline=INK,width=3)
def pyr(d,x,y,r=34):
    d.polygon([(x-r,y-r*.25),(x-r*.1,y-r*1.7),(x+r*.05,y+r*.1)],fill=GR[0],outline=INK,width=3);d.polygon([(x+r*.05,y+r*.1),(x-r*.1,y-r*1.7),(x+r,y-r*.35)],fill=GR[2],outline=INK,width=3)
def bar(d,a,b,w=20):
    g=math.atan2(b[1]-a[1],b[0]-a[0])+math.pi/2;u,v=math.cos(g)*w/2,math.sin(g)*w/2
    q=[(a[0]-u,a[1]-v),(b[0]-u,b[1]-v),(b[0]+u,b[1]+v),(a[0]+u,a[1]+v)];d.polygon([(x+3,y+8) for x,y in q],fill=GR[2]);d.polygon(q,fill=GR[0],outline=INK,width=3)
BK=Image.open(U+'/Assets/Components (Setup)/12.2 Barracks.png').convert('RGBA')
def arch(im,x,y,h=78): sprite(im,BK,x,y-h/2,h)
def sprite(im,p,x,y,h,edge=0):
    p=p.resize((round(p.width*h/p.height),round(h)),Image.LANCZOS);im.paste(p,(round(x-p.width/2),round(y-h/2)),p)
def pcs(n): return Image.open(U+'/Assets/'+n).convert('RGBA')
# market
im,d,P=mp(bx(m2,170,170,730,490),1200)
f=lambda *q:P(*m2(*q))
A,B,C_,E_=f(352,338),f(470,325),f(470,388),f(600,340)
bar(d,(A[0]+42,A[1]-20),(B[0]-42,B[1]-28));bar(d,(B[0],B[1]+16),(C_[0],C_[1]-58));bar(d,(A[0]+38,A[1]+6),(C_[0]-42,C_[1]-26))
for p,t,c in((A,'+1',GRN),(B,'+1',GRN),(C_,'+1',GRN),(E_,'0',RED)): cyl(d,*p,32);badge(d,p[0]+46,p[1]+10,t,25,c)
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

# ---- second set: more examples with real pieces
FM={k:pcs('Faction Markers/'+v+' - no bg2.png') for k,v in dict(rome='Rome',carthage='Carth',greece='Greece',barbarians='Barb').items()}
COIN=pcs('Other/Bronze coin1.1.png');SCAN=Image.open(U+'/Assets/Other/RAW - Components - Cropped.jpg').convert('RGB')
def disc(cx,cy,r):
    p=SCAN.crop((cx-r,cy-r,cx+r,cy+r)).convert('RGBA');m=Image.new('L',(r*8,r*8),0);ImageDraw.Draw(m).ellipse((8,8,r*8-8,r*8-8),fill=255);p.putalpha(m.resize(p.size,Image.LANCZOS));return p
UNR=disc(988,2018,71)
def put_card(c,im,x,y,w,dead=False,rot=0):
    z=rounded(im.resize((w,round(im.height*w/im.width)),Image.LANCZOS),round(w*.045))
    if dead: z.putalpha(z.split()[3].point(lambda v:round(v*.45)))
    c.paste(z,(round(x),round(y)),z)
    if dead: d=ImageDraw.Draw(c);H=z.height;k=round(w*.08);d.line((x+w*.15,y+H*.18,x+w*.85,y+H*.82),fill=RED,width=k);d.line((x+w*.85,y+H*.18,x+w*.15,y+H*.82),fill=RED,width=k)
    return z.height
def canvas(w,h,c=PAPER): i=Image.new('RGB',(w,h),c);return i,ImageDraw.Draw(i)
def txt(d,x,y,t,s=32,c=INK,a='mm'): d.text((x,y),t,font=font(s),fill=c,anchor=a)
# the five dice
D5=[('2AF7F7','Black'),('3BCECC','White'),('94DE3B','Green'),('C67CEF','Yellow'),('9E6E64','Red')]
import glob
c,d=canvas(1200,330,(0,0,0))
for i,(k,n) in enumerate(D5):
    z=Image.open(glob.glob(U+'/TTS/*'+k+'.png')[0]).convert('RGB');z.thumbnail((205,225),Image.LANCZOS);c.paste(z,(round(20+i*236+(216-z.width)/2),20));txt(d,128+i*236,285,n,36,(255,255,255))
save(c,'dice')
# type symbols from the faction board
b=Image.open(f'{T}/../fbx-1.png').convert('RGB');a1=b.crop((140,56,500,156));a2=b.crop((1909-500,56,1909-140,156));save(a1.resize((1080,300),Image.LANCZOS),'sym-type',q=88);save(a2.resize((1080,300),Image.LANCZOS),'sym-fight',q=88)
# abilities
c,d=canvas(1200,560)
for i,(k,n,t) in enumerate((('9493A8',0,'Republican Legionaries'),('4D59A6',1,'Citizen Spearmen'),('4D59A6',2,'Hispanic Scutarii'))):
    z=cardi(k,n).crop((6,770,232,1000)).resize((372,379),Image.LANCZOS);z=rounded(z,16);x=16+i*398;c.paste(z,(x,70),z);d.rounded_rectangle((x,70,x+371,448),16,outline=GOLD,width=4);badge(d,x+40,110,i+1,34);txt(d,x+186,36,t,32)
save(c.crop((0,0,1200,470)),'abilities')
# initiative
IN=lambda n:cardi('2E744F',{1:0,3:1,4:2,2:11}[n],802,1088)
c,d=canvas(1200,560)
for i,(n,g,r) in enumerate(((3,2,'Total 5'),(4,0,'Total 4'),(2,3,'Total 5, wins'))):
    x=30+i*390;d.rounded_rectangle((x,10,x+360,550),24,fill=(223,232,207) if i==2 else (240,230,208));put_card(c,IN(n),x+20,35,240)
    for j in range(g): sprite(c,COIN,x+300,95+j*105,100)
    txt(d,x+180,460,f'Card {n}, bids {g}',32);txt(d,x+180,508,r,38,GRN if i==2 else INK)
save(c,'initiative')
# agent move
im,d,P=mp((3050,1170,4500,2330),1200)
piece(im,'agent',*P(4140,2075),130);arrow(d,[P(4060,2010),P(3850,1950)]);badge(d,*P(3960,1978),1,27);arrow(d,[P(3640,1760),P(3520,1530)]);badge(d,*P(3590,1650),1,27)
for j in(0,1): sprite(im,COIN,P(3480+j*140,0)[0],P(0,1295)[1],88)
save(im,'agent-move')
# unrest and tax
im,d,P=mp((4430,2960,5850,3760),1200)
for x,y in((5175,3425),(5440,3585),(5550,3585),(5420,3275)): sprite(im,UNR,*P(x,y),82)
arch(im,*P(5265,3330),84)
tag(d,*P(4545,3235),'3 gold',34);tag(d,*P(4825,3625),'1 gold',34);tag(d,*P(5630,3550),'0 gold',34,(243,214,208));tag(d,*P(5490,3245),'2 gold',34,(223,232,207))
save(im,'tax-unrest')
# supply line
im,d,P=mp((3380,1640,4980,3090),1100)
arrow(d,[P(4500,2870),P(4130,2650)],GRN,14);arrow(d,[P(4080,2440),P(4020,2290)],GRN,14);arrow(d,[P(3850,2110),P(3760,1960)],GRN,14)
sprite(im,FM['rome'],*P(3785,2690),82);sprite(im,FM['rome'],*P(3660,2250),82)
piece(im,'army',*P(3960,1935),130);tag(d,*P(4470,3010),'Home region',30)
save(im,'supply')
# the buildings
def slab(d,x,y,r=80):
    t=r*.42;k=r*.5;h=r*.32
    a,b,c_,e=(x-r,y),(x-r+k,y-t*1.5),(x+r,y-t*1.5),(x+r-k,y)
    d.polygon([a,b,c_,e],fill=GR[0],outline=INK,width=3);d.polygon([a,e,(e[0],e[1]+h),(a[0],a[1]+h)],fill=GR[1],outline=INK,width=3);d.polygon([e,c_,(c_[0],c_[1]+h),(e[0],e[1]+h)],fill=GR[2],outline=INK,width=3)
c,d=canvas(1300,300)
for i,n in enumerate(('Market','Barracks','Walls','Road','Ancient Wonder')):
    x=125+i*255
    if i==0: cyl(d,x,165,60)
    if i==1: arch(c,x,200,145)
    if i==2: slab(d,x,165)
    if i==3: bar(d,(x-85,160),(x+85,100),38)
    if i==4: pyr(d,x,192,82)
    txt(d,x,255,n,34)
save(c,'pieces')
# army
c,d=canvas(1200,560)
G=[('General',1,[('9493A8',7)],0),('Battle cards',0,[('9493A8',0),('9493A8',1),('9493A8',3),('9493A8',5)],0),('Skirmisher',0,[('9493A8',6)],0),('Artillery',0,[('9493A8',40)],0)]
x=14
for n,_,L,_ in G:
    w=190+(len(L)-1)*90;d.rounded_rectangle((x,8,x+w+14,345),20,fill=(223,232,207) if len(L)>1 else (240,230,208));txt(d,x+w/2+7,40,n,30)
    for j,q in enumerate(L): put_card(c,cardi(*q),x+7+j*90,72,190)
    x+=w+22
save(c.crop((0,0,x+4,353)),'army')
# conquest
im,d0,P=mp((3380,2140,4980,3090),1000)
piece(im,'army',*P(4700,2850),130);arrow(d0,[P(4600,2760),P(4180,2560)])
c,d=canvas(1000,1190);c.paste(im,(0,0));y=im.height+20
txt(d,30,y+42,'The region rolls:',36,a='lm')
for j,f in enumerate('XS'): dief(d,330+j*90,y+8,'G',f,70)
txt(d,540,y+26,'X: half a card, so nobody',30,a='lm');txt(d,540,y+62,'S: one skirmisher is lost',30,a='lm')
for j,(q,z) in enumerate(((('9493A8',0),0),(('9493A8',1),0),(('9493A8',3),0),(('9493A8',6),1))): put_card(c,cardi(*q),18+j*245,y+110,230,z)
save(c.crop((0,0,1000,y+110+322)),'conquer')
# avoiding
c,d=canvas(1000,560)
for x,q,f,col,t,t2 in((20,('9493A8',7),'S','Y','Rome wants to fight','Rolls S'),(520,('4D59A6',13),'X','G','Carthage wants to avoid','Rolls X, and gets away')):
    d.rounded_rectangle((x,8,x+460,550),22,fill=(240,230,208) if x<100 else (223,232,207));txt(d,x+230,42,t,34);put_card(c,cardi(*q),x+30,78,275);dief(d,x+335,180,col,f,96);txt(d,x+230,505,t2,34,INK if x<100 else GRN)
save(c,'avoid')
# battle line, face down
c,d=canvas(1500,720)
cb=lambda n,w:back(n,w)
for i in range(6):
    x=10+i*248;r=i<2;d.rounded_rectangle((x,0,x+238,720),22,fill=(217,205,184) if r else (223,232,207));txt(d,x+119,28,f'{i+1}'+(' ROUGH' if r else ''),32,(106,93,76))
    if i<5:
        if i in(1,3): z=cb('Cardback - Carthage.png',185);c.paste(z,(x+10,52),z)
        z=cb('Cardback - Carthage.png',185);c.paste(z,(x+27,78),z)
    else: txt(d,x+119,190,'nobody',30,(106,93,76));txt(d,x+119,226,'opposite',30,(106,93,76))
    if i in(0,2): z=cb('Cardback - Rome 1.png',185);c.paste(z,(x+43,440),z)
    z=cb('Cardback - Rome 1.png',185);c.paste(z,(x+27,412),z)
save(c,'deploy',1400)
# assault
c,d=canvas(1000,920);z=sheet('A73750').crop((7500,2570,8130,2890)).resize((394,200),Image.LANCZOS);c.paste(z,(20,20))
txt(d,440,45,'The city: value 2, no barracks',34,a='lm')
for j,f in enumerate('XXS'): dief(d,440+j*100,80,'R',f,80)
txt(d,440,195,'Half + half = 1 damage',34,RED,'lm')
for j,(q,f) in enumerate(((('9493A8',7),'S'),(('9493A8',0),'K'),(('9493A8',1),'X'),(('9493A8',2),''))): h=put_card(c,cardi(*q),18+j*245,250,230,j==3);dief(d,18+j*245+75,580,'Y',f,80)
txt(d,500,700,'Your army: 1 + half = 1.5 damage. The city falls.',36,GRN)
txt(d,500,750,"The city's two X results still cost you one battle card.",32)
save(c.crop((0,0,1000,785)),'assault')
# interception
im,d,P=mp((5150,2420,6450,3560),1000)
NV={'g':pcs('Pieces/Piece, Navy - crop, purple.png')}
piece(im,'army',*P(5390,2790),105);piece(im,'navy',*P(5500,2850),120);arrow(d,[P(5600,2760),P(5800,2650)]);badge(d,*P(5690,2700),1,28)
sprite(im,NV['g'],*P(5830,3400),125);arrow(d,[P(5760,3300),P(5580,3000)],(91,63,134));badge(d,*P(5665,3150),2,28,(91,63,134))
save(im,'intercept')
# sea battle
SHIP=SCAN.rotate(9.5,center=(1590,1520),resample=Image.BICUBIC).crop((1457,1412,1673,1707))
c,d=canvas(1000,486)
for y,t,n,F in((0,'Rome',3,'KX '),(240,'Greece',2,'X ')):
    d.rounded_rectangle((8,y+8,992,y+236),20,fill=(240,230,208) if y==0 else (228,220,236));sprite(c,FM[t.lower()],85,y+95,110);txt(d,85,y+180,t,34)
    for j in range(n):
        x=170+j*205;put_card(c,SHIP,x,y+24,143,y>0 and j==1);dief(d,x+148,y+95,'G',F[j].strip(),50)
    txt(d,792,y+(100 if y==0 else 60),'1 + half' if y==0 else 'Half',34,a='lm');txt(d,792,y+(145 if y==0 else 100),'= 1.5 damage' if y==0 else 'damage',32,a='lm')
txt(d,792,388,'Loses 1 ship',34,RED,'lm');txt(d,792,430,'and retreats',34,RED,'lm')
save(c,'sea-battle')
# faction line-ups
def strip(n,L):
    c,d=canvas(1200,408)
    for j,q in enumerate(L): put_card(c,cardi(*q),8+j*298,6,290)
    save(c,n)
strip('cards-rome',[('9493A8',7),('9493A8',0),('9493A8',3),('9493A8',5)]);strip('cards-carthage',[('4D59A6',6),('4D59A6',1),('4D59A6',35),('4D59A6',5)])
strip('cards-greece',[('EA42F1',7),('EA42F1',0),('EA42F1',30),('EA42F1',4)]);strip('cards-barbarians',[('79A620',6),('79A620',20),('79A620',3),('79A620',4)])
strip('cards-mercenaries',[('F1E81E',9),('F1E81E',16),('F1E81E',26),('F1E81E',33)])
c,d=canvas(900,402)
for j,n in enumerate((53,52,51)): put_card(c,cardi('F1E81E',n),6+j*298,4,290)
save(c,'special-cards')
# diplomacy
b=Image.open(f'{T}/../fbx-1.png').convert('RGB').crop((130,225,828,440)).resize((1200,370),Image.LANCZOS)
for k,x in(('greece',420),('carthage',735),('barbarians',1025)): sprite(b,FM[k],x,235,150)
save(b,'diplomacy')

# ---- site art: page banners, the home page line-up and the link preview
def art(k,n,y,h=330): return cardi(k,n).crop((254,y,761,y+h))
R,CA,GK,BA,ME,MA='9493A8','4D59A6','EA42F1','79A620','F1E81E','0E7367'
BN=dict(learn=(R,0,160),setup=(R,3,150),cards=(GK,0,170),initiative=(GK,7,190),agents=(CA,5,200),campaign=(R,5,140),spend=(R,40,350),region=(BA,20,160),battle=(CA,32,170),walk=(CA,3,145),cities=(R,44,400),rome=(R,7,215),carthage=(CA,35,185),greece=(GK,30,170),barbarians=(BA,4,290),mercenaries=(ME,33,190),unplayed=(BA,0,150),quick=(MA,0,160),events=(ME,52,330),troops=(GK,4,145),terms=(BA,3,170),changes=(ME,26,190),about=(BA,37,160))
for n,(k,i,y) in BN.items(): save(art(k,i,y).resize((720,456),Image.LANCZOS),'bn-'+n,q=80)
def mapart(b,n): save(sheet('A73750').crop(b).resize((720,456),Image.LANCZOS),'bn-'+n,q=80)
mapart((4200,2650,6100,3853),'map');mapart((6000,2650,7900,3853),'tax')
z=Image.open(U+'/Assets/Components (Setup)/Cardbacks/Cardback - Ship.png').convert('RGB');w=z.width-80;save(z.crop((40,z.height//2-w*456//1440,40+w,z.height//2+w*456//1440)).resize((720,456),Image.LANCZOS),'bn-navies',q=80)
def pair(L):
    c=Image.new('RGB',(720,516))
    for j,(k,n,y) in enumerate(L): c.paste(cardi(k,n).crop((254,y,761,y+750)).resize((360,516),Image.LANCZOS),(j*360,0))
    return c
HERO=dict(rome=[(R,0,150),(R,7,150)],carthage=[(CA,1,150),(CA,35,150)],greece=[(GK,30,150),(GK,0,145)],barbarians=[(BA,20,150),(BA,3,150)])
for n,L in HERO.items(): save(pair(L),'hero-'+n,q=80);k,i,y=L[0];save(cardi(k,i).crop((254,y,761,y+620)),'one-'+n,q=80)
import tempfile
from fontTools.ttLib import TTFont
def cinzel(n):
    f=TTFont(os.path.dirname(os.path.dirname(OUT))+'/fonts/cinzel-latin-700-normal.woff2');f.flavor=None;p=tempfile.mktemp('.ttf');f.save(p);return ImageFont.truetype(p,n)
c=Image.new('RGB',(1200,630),(74,15,12));d=ImageDraw.Draw(c)
for j,L in enumerate(HERO.values()): c.paste(pair(L[:1]).crop((0,0,360,516)).resize((300,430),Image.LANCZOS),(j*300,0))
save(c.crop((0,0,1200,430)),'cover',q=84);d.rectangle((0,430,1200,438),fill=(201,160,74))
d.text((600,505),'Line of Battle',font=cinzel(74),fill=(243,220,160),anchor='mm');d.text((600,580),'A fan rulebook for Total War: ROME - The Board Game',font=font(32),fill=(240,228,205),anchor='mm')
save(c,'og',q=84)

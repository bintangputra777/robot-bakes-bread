#!/usr/bin/env python3
"""Tiny earnest robot proudly presenting a hilariously lopsided sourdough."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S=2; W=1024*S
img=Image.new('RGB',(W,W),(255,214,165)); d=ImageDraw.Draw(img,'RGBA')
def sc(v): return int(v*S)
def box(x,y,x2,y2): return [sc(x),sc(y),sc(x2),sc(y2)]
def ell(x,y,x2,y2,**k): d.ellipse(box(x,y,x2,y2),**k)
def rrect(x,y,x2,y2,r,**k): d.rounded_rectangle(box(x,y,x2,y2),radius=sc(r),**k)
def line(pts,**k):
    if 'width' in k: k['width']=sc(k['width'])
    d.line([(sc(x),sc(y)) for x,y in pts],**k)
def poly(pts,**k): d.polygon([(sc(x),sc(y)) for x,y in pts],**k)
def arc(x,y,x2,y2,a,b,**k):
    if 'width' in k: k['width']=sc(k['width'])
    d.arc(box(x,y,x2,y2),a,b,**k)
def font(sz,bold=True):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    return ImageFont.truetype(p,sc(sz))
def text(x,y,s,sz,fill,anchor='mm'):
    d.text((sc(x),sc(y)),s,font=font(sz),fill=fill,anchor=anchor)
random.seed(7)

# warm kitchen wall + floor
for y in range(1024):
    t=y/1024
    c=(int(255-35*t),int(222-55*t),int(174-45*t)) if y<760 else (150,82,48)
    d.line([(0,sc(y)),(W,sc(y))],fill=c)
# wall tiles
for x in range(0,1025,128): line([(x,0),(x,760)],fill=(255,240,210,90),width=3)
for y in range(0,761,128): line([(0,y),(1024,y)],fill=(255,240,210,80),width=3)
# floor planks
for x in range(-200,1200,170): line([(x,1024),(x+220,760)],fill=(110,58,34,160),width=5)
line([(0,760),(1024,760)],fill=(120,64,36),width=8)

# arched window left, morning sun
rrect(48,72,330,430,120,fill=(174,225,235),outline=(122,72,42),width=sc(12))
ell(205,105,300,200,fill=(255,214,84)); ell(222,122,283,183,fill=(255,232,130))
for cx,cy,cs in [(105,175,1),(145,300,.8),(250,330,.7)]:
    for dx,dy,r in [(-38,8,34),(0,-12,44),(42,8,36),(0,14,42)]:
        ell(cx+dx*cs-r*cs,cy+dy*cs-r*cs*.62,cx+dx*cs+r*cs,cy+dy*cs+r*cs*.62,fill=(255,255,255,235))
line([(189,76),(189,426)],fill=(122,72,42),width=9); line([(52,255),(326,255)],fill=(122,72,42),width=9)
# bunting
line([(350,62),(660,105),(985,55)],fill=(122,72,42),width=4)
cols=[(232,84,74),(245,166,35),(64,164,160),(239,111,151),(96,165,250)]
for i in range(9):
    x=370+i*72; y=68+math.sin(i/8*math.pi)*28
    poly([(x,y),(x+52,y+5),(x+26,y+58)],fill=cols[i%5])

# shelf right with jars
rrect(700,300,990,326,10,fill=(122,72,42))
for x,c,lab in [(720,(240,180,80),'FLOUR'),(820,(190,220,190),'SUGAR'),(915,(245,190,190),'JAM')]:
    rrect(x,205,x+62,302,14,fill=c,outline=(110,70,45),width=sc(5))
    rrect(x-4,188,x+66,212,8,fill=(122,72,42))
    rrect(x+7,240,x+55,278,6,fill=(255,250,235)); text(x+31,259,lab,13,(110,70,45))
# hanging utensils
for x in [735,800,865,935]:
    line([(x,360),(x,425)],fill=(90,90,100),width=6); ell(x-18,420,x+18,472,fill=(190,200,210),outline=(90,90,100),width=sc(4))

# counter
rrect(38,742,986,800,18,fill=(166,94,52),outline=(110,58,32),width=sc(6))
rrect(70,800,954,985,16,fill=(52,128,130),outline=(34,92,96),width=sc(6))
for x in [120,360,610]:
    rrect(x,830,x+210,950,14,outline=(220,245,240,170),width=sc(5)); ell(x+92,878,x+118,904,fill=(255,205,90))
# tipped flour bowl + spill on counter left
poly([(78,742),(238,742),(205,688),(112,688)],fill=(64,164,160),outline=(34,92,96))
ell(100,672,218,706,fill=(255,252,242))
for _ in range(45):
    x=random.gauss(250,85); y=random.gauss(748,16); r=random.uniform(5,20)
    ell(x-r,y-r*.4,x+r,y+r*.4,fill=(255,252,242,220))
# eggs + rolling pin right
for x,y in [(845,725),(895,735),(935,718)]:
    ell(x-24,y-30,x+24,y+28,fill=(255,244,220),outline=(205,170,130),width=sc(3))
line([(790,700),(965,660)],fill=(210,150,90),width=30); line([(760,708),(800,700)],fill=(150,95,55),width=14); line([(958,662),(992,654)],fill=(150,95,55),width=14)

# soft shadow
ell(285,905,745,985,fill=(0,0,0,55))
# robot legs / feet (tiny, standing on stool)
rrect(390,850,660,890,14,fill=(122,72,42)); rrect(420,888,455,965,8,fill=(96,54,32)); rrect(595,888,630,965,8,fill=(96,54,32))
line([(470,790),(455,858)],fill=(70,90,105),width=34); line([(575,790),(592,858)],fill=(70,90,105),width=34)
ell(400,845,505,888,fill=(232,84,74),outline=(150,45,40),width=sc(5))
ell(545,845,655,888,fill=(232,84,74),outline=(150,45,40),width=sc(5))
# body: rounded cream tin with teal apron
rrect(355,545,675,815,95,fill=(245,248,250),outline=(70,90,105),width=sc(9))
rrect(405,620,630,812,55,fill=(64,164,160),outline=(34,110,112),width=sc(6))
line([(455,620),(430,560)],fill=(34,110,112),width=16); line([(580,620),(605,560)],fill=(34,110,112),width=16)
rrect(465,715,570,785,18,outline=(255,255,255,190),width=sc(5))
# heart on apron pocket
for dx in [-22,22]: ell(517+dx-28,722,517+dx+28,768,fill=(255,205,90))
poly([(468,748),(566,748),(517,800)],fill=(255,205,90))
# flour dust on body
for _ in range(70):
    x=random.gauss(515,150); y=random.gauss(650,115); r=random.uniform(3,13)
    if 355<x<675 and 545<y<815: ell(x-r,y-r,x+r,y+r,fill=(255,255,255,190))

# arms raised holding tray/loaf (draw before loaf, hands after)
line([(375,650),(255,650)],fill=(70,90,105),width=42); line([(655,650),(785,625)],fill=(70,90,105),width=42)
line([(375,650),(255,650)],fill=(210,225,235),width=26); line([(655,650),(785,625)],fill=(210,225,235),width=26)
# oven mitts
ell(200,600,300,695,fill=(232,84,74),outline=(150,45,40),width=sc(6))
ell(745,575,850,675,fill=(232,84,74),outline=(150,45,40),width=sc(6))
for x,y in [(232,632),(262,624),(778,608),(808,600)]:
    line([(x,y),(x+8,y+34)],fill=(255,220,210),width=5)

# head big round
ell(330,235,700,575,fill=(250,252,253),outline=(70,90,105),width=sc(10))
# ears / antenna
ell(300,385,355,465,fill=(245,166,35),outline=(160,100,20),width=sc(6))
ell(675,385,730,465,fill=(245,166,35),outline=(160,100,20),width=sc(6))
line([(515,240),(515,175)],fill=(70,90,105),width=12); ell(485,125,545,185,fill=(232,84,74),outline=(150,45,40),width=sc(6))
ell(500,138,522,160,fill=(255,255,255,220))
# face screen
rrect(385,320,645,525,80,fill=(38,58,72),outline=(20,35,48),width=sc(6))
# proud happy eyes: big shiny, looking up at loaf
for cx in [460,570]:
    ell(cx-42,365,cx+42,455,fill=(255,255,255))
    ell(cx-27,378,cx+27,442,fill=(35,45,60))
    ell(cx-16,382,cx+4,404,fill=(255,255,255)); ell(cx+8,420,cx+20,434,fill=(255,255,255,220))
# raised brows
arc(415,335,505,390,200,335,fill=(255,205,90),width=10)
arc(525,335,615,390,205,340,fill=(255,205,90),width=10)
# open delighted mouth
ell(478,448,552,502,fill=(255,120,110),outline=(255,205,90),width=sc(5))
ell(492,474,538,500,fill=(190,60,70))
# cheeks
ell(398,452,455,492,fill=(255,150,140,190)); ell(578,452,635,492,fill=(255,150,140,190))
# flour splodge on forehead + chef hat askew
for dx,dy,r in [(0,0,34),(-38,12,24),(38,10,26),(0,24,28)]:
    ell(430+dx-r,292+dy-r*.6,430+dx+r,292+dy+r*.6,fill=(255,255,255,235))
# chef hat tilted: band + puffs
poly([(405,285),(640,250),(650,205),(420,238)],fill=(255,255,255),outline=(190,200,210))
for cx,cy,r in [(455,205,62),(545,180,72),(625,205,58),(500,225,58),(590,225,56)]:
    ell(cx-r,cy-r*.78,cx+r,cy+r*.78,fill=(255,255,255),outline=(205,215,225),width=sc(4))
ell(500,150,545,185,fill=(255,252,242))  # flour on hat

# THE LOAF: huge, hilariously lopsided, held high front-center, tilting right-down
# tray
poly([(215,680),(825,620),(780,668),(265,730)],fill=(180,195,205),outline=(100,120,135))
# loaf body via layered blobs: small left nub, giant right bulge sagging
loaf=(214,132,62); loaf2=(238,164,82); crust=(168,92,38)
for cx,cy,rx,ry in [(320,650,100,64),(440,615,145,92),(585,600,170,108),(715,628,125,96),(660,520,92,66),(640,675,150,62),(460,680,160,60)]:
    ell(cx-rx,cy-ry,cx+rx,cy+ry,fill=loaf)
# top highlight
for cx,cy,rx,ry in [(470,560,135,68),(620,555,145,74),(735,590,82,50)]:
    ell(cx-rx,cy-ry,cx+rx,cy+ry,fill=loaf2)
# sagging drip on right (comic droop)
poly([(760,625),(835,645),(820,725),(775,700)],fill=loaf)
ell(782,690,835,738,fill=loaf)
# crust outline arcs (partial)
arc(250,530,520,725,95,265,fill=crust,width=9)
arc(455,475,850,730,285,95,fill=crust,width=9)
# scoring slashes pale
for x,y,a in [(390,582,-25),(510,555,-20),(635,558,-15),(735,600,-10)]:
    line([(x-52,y+18),(x+52,y-18)],fill=(255,232,190),width=22)
    line([(x-52,y+18),(x+52,y-18)],fill=(255,246,220),width=11)
# flour dusting on loaf
for _ in range(55):
    x=random.gauss(560,190); y=random.gauss(585,58); r=random.uniform(3,11)
    ell(x-r,y-r*.6,x+r,y+r*.6,fill=(255,252,242,200))
# steam hearts rising
def heart(cx,cy,s,c):
    for dx in [-s*.45,s*.45]: ell(cx+dx-s*.55,cy-s*.55,cx+dx+s*.55,cy+s*.45,c=c) if False else ell(cx+dx-s*.55,cy-s*.55,cx+dx+s*.55,cy+s*.45,fill=c)
    poly([(cx-s,cy),(cx+s,cy),(cx,cy+s*1.25)],fill=c)
for cx,cy,s in [(255,470,24),(790,465,28),(875,540,20)]:
    heart(cx,cy,s,(255,150,140,200))
for x in [350,690]:
    arc(x-24,430,x+24,495,300,140,fill=(255,255,255,210),width=9)

# oven mitts gripping the tray ends, in front of the loaf
ell(168,625,268,720,fill=(232,84,74),outline=(150,45,40),width=sc(6))
ell(772,600,878,700,fill=(232,84,74),outline=(150,45,40),width=sc(6))
for x,y in [(205,655),(232,648),(812,632),(842,625)]:
    line([(x,y),(x+7,y+32)],fill=(255,220,210),width=5)
# sparkles of pride
for cx,cy,s in [(180,620,26),(880,600,30),(905,250,24),(140,250,20)]:
    poly([(cx,cy-s),(cx+s*.28,cy-s*.28),(cx+s,cy),(cx+s*.28,cy+s*.28),(cx,cy+s),(cx-s*.28,cy+s*.28),(cx-s,cy),(cx-s*.28,cy-s*.28)],fill=(255,205,70))

img=img.resize((1024,1024),Image.LANCZOS)
os.makedirs(os.path.join(os.path.dirname(__file__),'..','assets'),exist_ok=True)
out=os.path.join(os.path.dirname(__file__),'..','assets','entry.png')
img.save(out,optimize=True); print(out,img.size,os.path.getsize(out))

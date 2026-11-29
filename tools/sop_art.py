# Procedural mock illustrations for SOP steps (algorithmic art, no external assets).
import math, random
from PIL import Image, ImageDraw, ImageFont
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
CROP_COL = {"maize":(212,170,40),"sesame":(226,214,170),"pigeonpea":(150,120,60),"groundnut":(196,150,95),
            "tomato":(214,52,40),"cabbage":(130,190,90),"onion":(150,60,120),"leafy":(40,130,60)}
LEAF=(64,140,58); LEAF2=(44,110,44); SOIL=(122,82,50); SOIL2=(96,62,38)
def font(sz,b=True): return ImageFont.truetype(FB if b else FR, int(sz))

def plant(d, crop, x, y, s, stage):
    """Draw one plant with its base at (x,y), height scale s (pixels)."""
    small = stage in ("plant","transplant","nursery")
    if small: s *= .35
    elif stage=="care": s *= .6
    ripe = stage in ("harvest",)
    if crop=="maize":
        col = (180,160,90) if ripe else LEAF
        d.line([(x,y),(x,y-s)], fill=col, width=max(2,int(s*.06)))
        for i in range(4):
            yy=y-s*(.25+.18*i); sgn=1 if i%2 else -1
            d.line([(x,yy),(x+sgn*s*.35,yy-s*.12),(x+sgn*s*.5,yy+s*.02)], fill=col, width=max(2,int(s*.045)), joint="curve")
        if not small and stage!="care":
            d.ellipse([x+s*.03,y-s*.62,x+s*.16,y-s*.38], fill=CROP_COL["maize"] if ripe else (150,170,80))
    elif crop=="sesame":
        d.line([(x,y),(x,y-s)], fill=LEAF2, width=max(2,int(s*.04)))
        for i in range(5):
            yy=y-s*(.2+.15*i)
            for sg in (-1,1): d.ellipse([x+sg*s*.02-(s*.12 if sg<0 else 0), yy-s*.03, x+sg*s*.02+(s*.12 if sg>0 else 0), yy+s*.03], fill=LEAF)
            if not small and stage!="care": d.rectangle([x-s*.03,yy-s*.09,x+s*.03,yy-s*.02], fill=(200,190,90) if ripe else (120,170,70))
    elif crop=="pigeonpea":
        r=s*.42
        for i in range(14):
            a=random.random()*math.pi; rr=r*random.uniform(.4,1)
            cx=x+math.cos(a)*rr*1.1; cy=y-s*.45-math.sin(a)*rr*.9
            d.ellipse([cx-s*.08,cy-s*.05,cx+s*.08,cy+s*.05], fill=random.choice([LEAF,LEAF2]))
        d.line([(x,y),(x,y-s*.5)], fill=(110,80,40), width=max(2,int(s*.05)))
        if not small and stage!="care":
            for i in range(6):
                cx=x+random.uniform(-r,r); cy=y-s*.5+random.uniform(-r*.6,r*.4)
                d.rounded_rectangle([cx-s*.07,cy-s*.025,cx+s*.07,cy+s*.025], radius=3, fill=(160,120,60) if ripe else (110,160,60))
    elif crop=="groundnut":
        for i in range(7):
            a=math.pi*(i/6); cx=x+math.cos(a)*s*.28; cy=y-s*.12-math.sin(a)*s*.2
            for k in range(2): d.ellipse([cx-s*.07+k*s*.06,cy-s*.05,cx+s*.01+k*s*.06,cy+s*.04], fill=LEAF if k else LEAF2)
        if stage=="harvest":
            for i in range(5):
                cx=x+random.uniform(-s*.25,s*.25); cy=y+s*.06+random.uniform(0,s*.12)
                d.ellipse([cx-s*.06,cy-s*.03,cx+s*.06,cy+s*.03], fill=CROP_COL["groundnut"], outline=(140,100,60))
    elif crop=="tomato":
        if not small: d.line([(x+s*.12,y),(x+s*.12,y-s)], fill=(150,110,70), width=max(2,int(s*.04)))
        d.line([(x,y),(x+s*.05,y-s*.9)], fill=LEAF2, width=max(2,int(s*.04)))
        for i in range(6):
            yy=y-s*(.15+.13*i); sg=1 if i%2 else -1
            d.ellipse([x+sg*s*.02-(s*.2 if sg<0 else 0),yy-s*.05,x+sg*s*.02+(s*.2 if sg>0 else 0),yy+s*.05], fill=LEAF)
        if not small and stage!="care":
            for i in range(4):
                cx=x+random.uniform(-s*.15,s*.2); cy=y-s*random.uniform(.25,.7)
                d.ellipse([cx-s*.07,cy-s*.07,cx+s*.07,cy+s*.07], fill=CROP_COL["tomato"] if ripe or random.random()<.5 else (150,190,80))
    elif crop=="cabbage":
        r=s*(.32 if not small else .5)
        for k in range(5,0,-1):
            rr=r*k/5; c=tuple(int(v*(0.75+0.06*k)) for v in CROP_COL["cabbage"])
            d.ellipse([x-rr,y-r-rr*.9,x+rr,y-r+rr*.9], fill=c, outline=(80,140,60))
    elif crop=="onion":
        for i in range(5):
            dx=(i-2)*s*.06
            if stage=="harvest": d.line([(x,y-s*.15),(x+s*.25+dx,y-s*.3),(x+s*.7+dx,y-s*.12)], fill=(170,160,80), width=max(2,int(s*.035)))
            else: d.line([(x+dx*.3,y-s*.12),(x+dx,y-s*.95)], fill=LEAF, width=max(2,int(s*.035)))
        if not small: d.ellipse([x-s*.13,y-s*.2,x+s*.13,y+s*.02], fill=CROP_COL["onion"])
    elif crop=="leafy":
        for i in range(8):
            a=math.pi*(0.1+0.8*i/7); L=s*.55
            cx=x+math.cos(a)*L*.5; cy=y-math.sin(a)*L*.7
            d.ellipse([cx-s*.13,cy-s*.18,cx+s*.13,cy+s*.18], fill=random.choice([LEAF,LEAF2,(60,150,70)]))
        d.line([(x,y),(x,y-s*.3)], fill=(140,180,110), width=max(2,int(s*.04)))

def produce(d, crop, x, y, s):
    c=CROP_COL[crop]
    if crop in ("maize",): d.ellipse([x-s*.18,y-s*.06,x+s*.18,y+s*.06], fill=c, outline=(160,120,20))
    elif crop in ("sesame",):
        for i in range(25): xx=x+random.uniform(-s*.25,s*.25); yy=y+random.uniform(-s*.08,s*.08); d.ellipse([xx-2,yy-1.4,xx+2,yy+1.4], fill=c)
    elif crop=="pigeonpea":
        for i in range(18): xx=x+random.uniform(-s*.22,s*.22); yy=y+random.uniform(-s*.07,s*.07); d.ellipse([xx-3,yy-3,xx+3,yy+3], fill=(220,190,120))
    elif crop=="groundnut": d.rounded_rectangle([x-s*.12,y-s*.045,x+s*.12,y+s*.045], radius=int(s*.04), fill=c, outline=(140,100,60))
    elif crop=="cabbage": d.ellipse([x-s*.12,y-s*.12,x+s*.12,y+s*.12], fill=c, outline=(80,140,60))
    elif crop=="leafy":
        d.ellipse([x-s*.08,y-s*.2,x+s*.08,y+s*.05], fill=LEAF); d.line([(x,y),(x,y+s*.1)], fill=(140,180,110), width=3)
    else: d.ellipse([x-s*.08,y-s*.08,x+s*.08,y+s*.08], fill=c)

def bug(d,x,y,s,col=(70,90,40)):
    d.ellipse([x-s,y-s*.45,x+s,y+s*.45], fill=col)
    for i in range(4): d.ellipse([x-s+i*s*.5,y-s*.5,x-s+i*s*.5+s*.45,y+s*.5], fill=col, outline=(40,50,20))
    d.ellipse([x+s*.8,y-s*.3,x+s*1.3,y+s*.3], fill=(40,40,20))

def scene(crop, stage, W, H, seed=0, t=0.0):
    """Return an RGB image. t in [0,1] animates a few elements."""
    random.seed(seed); S2=2; W2,H2=W*S2,H*S2
    im=Image.new("RGB",(W2,H2)); d=ImageDraw.Draw(im)
    hor=int(H2*.42)
    for yy in range(hor):  # sky gradient
        k=yy/hor; d.line([(0,yy),(W2,yy)], fill=(int(120+100*k),int(180+55*k),int(230+15*k)))
    sx=W2*(.82-.1*t); d.ellipse([sx-H2*.07,H2*.08,sx+H2*.07,H2*.22], fill=(255,214,90))
    d.polygon([(0,hor),(W2*.3,hor-H2*.07),(W2*.6,hor-H2*.02),(W2,hor-H2*.09),(W2,hor),(0,hor)], fill=(110,150,90))
    d.rectangle([0,hor,W2,H2], fill=SOIL)
    rows=5
    for r in range(rows):  # perspective furrows
        y0=hor+(H2-hor)*((r+1)/(rows+0.6))**1.3
        d.line([(0,y0),(W2,y0)], fill=SOIL2, width=int(3+r*2))
    if stage in ("nursery",):
        d.rectangle([W2*.1,hor+H2*.12,W2*.9,H2*.92], fill=(90,60,36))
        d.polygon([(W2*.08,hor+H2*.06),(W2*.92,hor+H2*.06),(W2*.95,hor+H2*.11),(W2*.05,hor+H2*.11)], fill=(200,180,110))
        for i in range(4):
            for j in range(10): plant(d,crop,W2*(.16+.075*j),hor+H2*(.22+.17*i),H2*.25,"nursery")
    elif stage=="land":
        for i in range(3):
            x=W2*(.15+.3*i); y=H2*.88; d.polygon([(x,y),(x+W2*.08,y-H2*.05),(x+W2*.16,y)], fill=(170,140,80))
        hx=W2*.68+W2*.03*math.sin(t*6.28); d.line([(hx,H2*.5),(hx+W2*.12,H2*.86)], fill=(120,80,40), width=10)
        d.polygon([(hx+W2*.1,H2*.84),(hx+W2*.17,H2*.84),(hx+W2*.15,H2*.9)], fill=(150,150,160))
        d.line([(W2*.05,H2*.62),(W2*.95,H2*.6)], fill=(240,240,230), width=4)
    elif stage in ("plant","transplant"):
        d.line([(W2*.03,H2*.66),(W2*.97,H2*.66)], fill=(240,240,230), width=4)
        n=9
        for j in range(n):
            x=W2*(.08+.84*j/(n-1)); y=H2*.72
            d.ellipse([x-W2*.02,y-H2*.015,x+W2*.02,y+H2*.02], fill=SOIL2)
            if j/(n-1)<=t+0.15: plant(d,crop,x,y,H2*.5,stage)
        if stage=="plant":
            fx=W2*(.08+.84*t); 
            for k in range(3): d.ellipse([fx-5,H2*(.5+.06*k)-5,fx+5,H2*(.5+.06*k)+5], fill=(230,200,120))
        for k in range(12):
            rx=(k*97+t*400)%W2; ry=(k*53+t*900)%(hor)
            d.line([(rx,ry),(rx-6,ry+18)], fill=(200,220,255), width=3)
    elif stage=="care":
        for r,(yf,sc) in enumerate([(.6,.3),(.75,.4),(.95,.52)]):
            for j in range(7):
                x=W2*(.07+.86*j/6)+(r*20); plant(d,crop,x,H2*yf,H2*sc,"care")
        for k in range(6):  # weeds being removed
            x=W2*(.1+.15*k); y=H2*.86
            if k/6 > t: d.polygon([(x,y),(x-8,y-30),(x+2,y-8),(x+10,y-34),(x+8,y)], fill=(120,170,60))
        cx=W2*.85; cy=H2*.45
        d.rounded_rectangle([cx-50,cy-30,cx+40,cy+30], radius=10, fill=(60,120,180)); d.line([(cx+40,cy-10),(cx+100,cy-40)], fill=(60,120,180), width=12)
        for k in range(5): yy=cy-30+((k*30+t*200)%120); d.ellipse([cx+100+k*6-4,yy-4,cx+100+k*6+4,yy+4], fill=(150,200,255))
    elif stage=="pests":
        for j in range(5): plant(d,crop,W2*(.1+.2*j),H2*.8,H2*.6,"pests")
        cx,cy,r=W2*.5,H2*.55,H2*.3
        d.ellipse([cx-r,cy-r,cx+r,cy+r], fill=(130,185,95), outline=(255,255,255), width=12)
        d.ellipse([cx-r*.85,cy-r*.45,cx+r*.85,cy+r*.45], fill=LEAF, outline=LEAF2, width=4)
        d.line([(cx-r*.8,cy),(cx+r*.8,cy)], fill=LEAF2, width=4)
        for k in range(6):
            hx=cx+random.uniform(-r*.6,r*.6); hy=cy+random.uniform(-r*.3,r*.3); hr=random.uniform(6,14)
            d.ellipse([hx-hr,hy-hr,hx+hr,hy+hr], fill=(130,185,95))
        bx=cx-r*.5+r*1.0*t; bug(d,bx,cy-r*.12,H2*.04)
        d.line([(cx+r*.7,cy+r*.7),(cx+r*1.2,cy+r*1.2)], fill=(80,60,40), width=24)
    elif stage=="harvest":
        for r,(yf,sc) in enumerate([(.62,.36),(.84,.5)]):
            for j in range(6): plant(d,crop,W2*(.08+.17*j)+r*30,H2*yf,H2*sc,"harvest")
        bx,by=W2*.78,H2*.9
        d.polygon([(bx-90,by-80),(bx+90,by-80),(bx+65,by),(bx-65,by)], fill=(190,150,80), outline=(140,100,50))
        n=int(3+7*t)
        for k in range(n): produce(d,crop,bx-60+(k%5)*30,by-85-(k//5)*22,H2*.35)
    else:  # store / market
        d.rectangle([W2*.05,H2*.62,W2*.95,H2*.95], fill=(40,90,150))  # tarpaulin
        if stage=="market":
            for k in range(3):
                x=W2*(.12+.28*k); d.rectangle([x,H2*.58,x+W2*.22,H2*.82], fill=(170,120,60), outline=(120,80,40), width=6)
                for i in range(int(4+6*t)): produce(d,crop,x+W2*.03+(i%4)*W2*.05,H2*.6-(i//4)*14,H2*.3)
        else:
            for i in range(int(20+40*t)): produce(d,crop,W2*.1+random.random()*W2*.45,H2*.68+random.random()*H2*.22,H2*.28)
            for k in range(2):
                x=W2*(.62+.16*k); d.rounded_rectangle([x,H2*.45,x+W2*.13,H2*.86], radius=18, fill=(235,228,205), outline=(160,150,120), width=5)
                d.rectangle([x,H2*.86,x+W2*.13,H2*.9], fill=(120,80,40))
                d.line([(x+10,H2*.5),(x+W2*.13-10,H2*.5)], fill=(160,150,120), width=6)
    return im.resize((W,H), Image.LANCZOS)

def label(im, top, bottom, n, color):
    d=ImageDraw.Draw(im); W,H=im.size
    f=font(H*.055); fb=font(H*.06); fs=font(H*.045,False)
    tw=d.textlength(top,font=f); d.rounded_rectangle([8,8,8+tw+20,8+H*.085], radius=8, fill=(20,20,20))
    d.text((18,10+H*.012), top, font=f, fill=(255,220,80))
    r=H*.085
    if n is not None: d.ellipse([W-8-2*r,8,W-8,8+2*r], fill=color, outline=(255,255,255), width=3)
    if n is not None: d.text((W-8-r,8+r), str(n), font=font(r*1.1), fill=(255,255,255), anchor="mm")
    d.rectangle([0,H-H*.13,W,H], fill=(0,0,0))
    d.text((10,H-H*.065), bottom, font=fs, fill=(255,255,255), anchor="lm")
    return im

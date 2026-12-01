from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os
W,H=720,1280
FD="fonts/DMSerifDisplay.ttf"; FG="fonts/GreatVibes.ttf"

# ---------- NEVE (loop 180 frame) ----------
os.makedirs("work/snow",exist_ok=True)
import random; random.seed(7)
N=70; NF=180
flakes=[]
for _ in range(N):
    r=random.uniform(2,6)
    x0=random.uniform(0,W)
    y0=random.uniform(0,H+40)
    k=random.choice([1,2,3])              # giri verticali interi -> loop seamless
    sway=random.uniform(6,20); m=random.choice([1,2]); ph=random.uniform(0,6.28)
    a=random.randint(110,225)
    flakes.append((r,x0,y0,k,sway,m,ph,a))
period=H+40
for f in range(NF):
    img=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
    for (r,x0,y0,k,sway,m,ph,a) in flakes:
        y=(y0 + k*period*f/NF) % period
        x=x0 + sway*math.sin(2*math.pi*m*f/NF+ph)
        d.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,255,a))
    img=img.filter(ImageFilter.GaussianBlur(0.6))
    img.save(f"work/snow/s_{f:03d}.png")
print("neve: 180 frame")

# ---------- TITOLO (banner alto) ----------
img=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
bx0,by0,bx1,by1=40,150,680,350
# banner arrotondato bordeaux semitrasparente
d.rounded_rectangle([bx0,by0,bx1,by1],radius=28,fill=(122,31,43,210),outline=(214,178,110,255),width=3)
f1=ImageFont.truetype(FD,54); f2=ImageFont.truetype(FG,88)
t1="Il barattolo"; t2="dell'Avvento"
w1=d.textlength(t1,font=f1); d.text(((W-w1)/2,by0+22),t1,font=f1,fill=(245,240,232,255))
w2=d.textlength(t2,font=f2); d.text(((W-w2)/2,by0+92),t2,font=f2,fill=(222,186,120,255))
# fiocchi decorativi
def flake(dr,cx,cy,s,col):
    for ang in range(0,360,60):
        a=math.radians(ang); dr.line([cx,cy,cx+s*math.cos(a),cy+s*math.sin(a)],fill=col,width=2)
flake(d,bx0+34,by0+34,12,(222,186,120,255)); flake(d,bx1-34,by0+34,12,(222,186,120,255))
img.save("assets/title.png"); print("titolo ok")

# ---------- BADGE "Giorno 1" ----------
img=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
d.rounded_rectangle([40,70,250,150],radius=22,fill=(30,74,52,220),outline=(214,178,110,255),width=3)
fb=ImageFont.truetype(FD,40)
d.text((64,88),"Giorno 1",font=fb,fill=(245,240,232,255))
# pallina
d.ellipse([214,96,238,120],fill=(170,30,40,255),outline=(214,178,110,255),width=2)
img.save("assets/badge.png"); print("badge ok")

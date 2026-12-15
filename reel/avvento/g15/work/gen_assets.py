from PIL import Image, ImageDraw, ImageFont
import math
W,H=1080,1920
FD="fonts/DMSerifDisplay.ttf"; FG="fonts/GreatVibes.ttf"
# TITOLO
img=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
bx0,by0,bx1,by1=60,810,1020,1110
d.rounded_rectangle([bx0,by0,bx1,by1],radius=42,fill=(122,31,43,210),outline=(214,178,110,255),width=4)
f1=ImageFont.truetype(FD,81); f2=ImageFont.truetype(FG,132)
t1="Il barattolo"; t2="dell'Avvento"
w1=d.textlength(t1,font=f1); d.text(((W-w1)/2,by0+33),t1,font=f1,fill=(245,240,232,255))
w2=d.textlength(t2,font=f2); d.text(((W-w2)/2,by0+138),t2,font=f2,fill=(222,186,120,255))
def flake(dr,cx,cy,s,col):
    for a in range(0,360,60):
        r=math.radians(a); dr.line([cx,cy,cx+s*math.cos(r),cy+s*math.sin(r)],fill=col,width=3)
flake(d,bx0+50,by0+50,18,(222,186,120,255)); flake(d,bx1-50,by0+50,18,(222,186,120,255))
img.save("g15/assets/title.png")
# BADGE Giorno 15
img=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
fb=ImageFont.truetype(FD,60)
txt="Giorno 15"; tx=96; tw=d.textlength(txt,font=fb)
gap=16; bd=36; padr=26
bx0b=60; bxr=int(tx+tw+gap+bd+padr)
d.rounded_rectangle([bx0b,105,bxr,225],radius=33,fill=(30,74,52,220),outline=(214,178,110,255),width=4)
d.text((tx,132),txt,font=fb,fill=(245,240,232,255))
ex0=int(tx+tw+gap); ey0=146
d.ellipse([ex0,ey0,ex0+bd,ey0+bd],fill=(170,30,40,255),outline=(214,178,110,255),width=3)
img.save("g15/assets/badge.png")
print("title + badge (Giorno 15) @1080x1920 ok")

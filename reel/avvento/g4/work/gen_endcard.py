from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys, math
SHOT=sys.argv[1]
W,H=1080,1920
FD="fonts/DMSerifDisplay.ttf"; FG="fonts/GreatVibes.ttf"
BORD=(122,31,43); GOLD=(222,186,120); CREAM=(245,240,232)
img=Image.new("RGB",(W,H),BORD); d=ImageDraw.Draw(img)
# leggero schiarimento al centro
glow=Image.new("L",(W,H),0); ImageDraw.Draw(glow).ellipse([W*0.1,H*0.2,W*0.9,H*0.8],fill=70); glow=glow.filter(ImageFilter.GaussianBlur(180))
light=Image.new("RGB",(W,H),(150,70,85)); img=Image.composite(light,img,glow)
d=ImageDraw.Draw(img)
# cornice oro
d.rounded_rectangle([34,34,W-34,H-34],radius=40,outline=GOLD,width=4)
# fiocchi decorativi
def flake(cx,cy,s):
    for a in range(0,360,45):
        r=math.radians(a); d.line([cx,cy,cx+s*math.cos(r),cy+s*math.sin(r)],fill=GOLD,width=3)
flake(140,150,26); flake(W-140,150,26)
# occhiello alto
ft=ImageFont.truetype(FD,46)
t0="Il barattolo dell'Avvento · Giorno 4"
w0=d.textlength(t0,font=ft); d.text(((W-w0)/2,120),t0,font=ft,fill=GOLD)
# foto profilo (CTA)
sw=760; im=Image.open(SHOT).convert("RGB"); sh=int(im.height*sw/im.width)
im=im.resize((sw,sh),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6,percent=100,threshold=2)).convert("RGBA")
rad=28; mask=Image.new("L",(sw,sh),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,sw,sh],radius=rad,fill=255); im.putalpha(mask)
cx=(W-sw)//2; cy=360
sl=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sl).rounded_rectangle([cx-8,cy-8,cx+sw+8,cy+sh+8],radius=rad+8,fill=(0,0,0,120)); sl=sl.filter(ImageFilter.GaussianBlur(14))
img=Image.alpha_composite(img.convert("RGBA"),sl).convert("RGB"); d=ImageDraw.Draw(img)
img.paste(im,(cx,cy),im)
d.rounded_rectangle([cx-9,cy-9,cx+sw+9,cy+sh+9],radius=rad+9,outline=GOLD,width=5)
d.rounded_rectangle([cx,cy,cx+sw,cy+sh],radius=rad,outline=(255,255,255,255),width=3)
yb=cy+sh+70
# headline
fh=ImageFont.truetype(FD,70)
l1="Scrivimi"; w1=d.textlength(l1,font=fh); d.text(((W-w1)/2,yb),l1,font=fh,fill=CREAM)
fm=ImageFont.truetype(FD,116); l2="«MENOPAUSA»"; w2=d.textlength(l2,font=fm)
d.text(((W-w2)/2,yb+80),l2,font=fm,fill=GOLD)
# subtext
fs=ImageFont.truetype(FD,54); l3="per ricevere la versione avanzata"
w3=d.textlength(l3,font=fs); d.text(((W-w3)/2,yb+230),l3,font=fs,fill=CREAM)
# handle
fhnd=ImageFont.truetype(FG,88); hn="@manurippa"; wh=d.textlength(hn,font=fhnd)
d.text(((W-wh)/2,yb+320),hn,font=fhnd,fill=GOLD)
img.save("g4/assets/endcard.png"); print("endcard ok  photo_bottom",cy+sh)

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys, math
SHOT=sys.argv[1]; W,H=1080,1920
FD="fonts/DMSerifDisplay.ttf"; FG="fonts/GreatVibes.ttf"
BORD=(122,31,43); GOLD=(222,186,120); CREAM=(245,240,232)
img=Image.new("RGB",(W,H),BORD)
glow=Image.new("L",(W,H),0); ImageDraw.Draw(glow).ellipse([W*0.1,H*0.18,W*0.9,H*0.82],fill=70); glow=glow.filter(ImageFilter.GaussianBlur(180))
img=Image.composite(Image.new("RGB",(W,H),(150,70,85)),img,glow); d=ImageDraw.Draw(img)
d.rounded_rectangle([34,34,W-34,H-34],radius=40,outline=GOLD,width=4)
def flake(cx,cy,s):
    for a in range(0,360,45):
        r=math.radians(a); d.line([cx,cy,cx+s*math.cos(r),cy+s*math.sin(r)],fill=GOLD,width=3)
flake(140,150,26); flake(W-140,150,26)
ft=ImageFont.truetype(FD,46); t0="Il barattolo dell'Avvento · Giorno 5"
w0=d.textlength(t0,font=ft); d.text(((W-w0)/2,120),t0,font=ft,fill=GOLD)
sw=700; im=Image.open(SHOT).convert("RGB"); sh=int(im.height*sw/im.width)
im=im.resize((sw,sh),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6,percent=100,threshold=2)).convert("RGBA")
rad=28; mask=Image.new("L",(sw,sh),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,sw,sh],radius=rad,fill=255); im.putalpha(mask)
cx=(W-sw)//2; cy=320
sl=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sl).rounded_rectangle([cx-8,cy-8,cx+sw+8,cy+sh+8],radius=rad+8,fill=(0,0,0,120)); sl=sl.filter(ImageFilter.GaussianBlur(14))
img=Image.alpha_composite(img.convert("RGBA"),sl).convert("RGB"); d=ImageDraw.Draw(img)
img.paste(im,(cx,cy),im)
d.rounded_rectangle([cx-9,cy-9,cx+sw+9,cy+sh+9],radius=rad+9,outline=GOLD,width=5)
d.rounded_rectangle([cx,cy,cx+sw,cy+sh],radius=rad,outline=(255,255,255),width=3)
yb=cy+sh+50
def ctr(txt,font,y,fill):
    w=d.textlength(txt,font=font); d.text(((W-w)/2,y),txt,font=font,fill=fill)
ctr("Commenta",ImageFont.truetype(FD,62),yb,CREAM)
ctr("«BARATTOLO»",ImageFont.truetype(FD,104),yb+74,GOLD)
ctr("per accedere al canale Instagram",ImageFont.truetype(FD,47),yb+222,CREAM)
ctr("e ricevere l'esercizio completo",ImageFont.truetype(FD,47),yb+282,CREAM)
ctr("@manurippa",ImageFont.truetype(FG,84),yb+360,GOLD)
img.save("g5/assets/endcard.png"); print("endcard BARATTOLO/Instagram ok")

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
SHOT=sys.argv[1]
W,H=720,1280
FD="fonts/DMSerifDisplay.ttf"
canvas=Image.new("RGBA",(W,H),(0,0,0,0))
sw=500                                   # più piccola
im=Image.open(SHOT).convert("RGB")
sh=int(im.height*sw/im.width)
im=im.resize((sw,sh),Image.LANCZOS)      # alta qualità
im=im.filter(ImageFilter.UnsharpMask(radius=1.4,percent=90,threshold=2))  # più nitida
im=im.convert("RGBA")
rad=22
mask=Image.new("L",(sw,sh),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,sw,sh],radius=rad,fill=255)
im.putalpha(mask)
cx=(W-sw)//2; cy=772                      # SOTTO il viso (viso fino a ~660)
# ombra
sl=Image.new("RGBA",(W,H),(0,0,0,0))
ImageDraw.Draw(sl).rounded_rectangle([cx-6,cy-6,cx+sw+6,cy+sh+6],radius=rad+6,fill=(0,0,0,150))
sl=sl.filter(ImageFilter.GaussianBlur(9)); canvas=Image.alpha_composite(canvas,sl)
d=ImageDraw.Draw(canvas)
d.rounded_rectangle([cx-7,cy-7,cx+sw+7,cy+sh+7],radius=rad+7,outline=(214,178,110,255),width=4)
canvas.alpha_composite(im,(cx,cy))
d.rounded_rectangle([cx,cy,cx+sw,cy+sh],radius=rad,outline=(255,255,255,230),width=3)
# pill "Seguimi qui" sopra (sotto il mento)
f=ImageFont.truetype(FD,40); t="Seguimi qui"
tw=d.textlength(t,font=f); pw=tw+60; px=(W-pw)//2; py=cy-80
d.rounded_rectangle([px,py,px+pw,py+60],radius=18,fill=(122,31,43,235),outline=(214,178,110,255),width=3)
d.text((px+30,py+6),t,font=f,fill=(245,240,232,255))
canvas.save("assets/follow_card.png")
print("card: sw",sw,"sh",sh,"cy",cy,"-> bottom",cy+sh,"pill_top",py)

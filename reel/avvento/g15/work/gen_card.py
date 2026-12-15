from PIL import Image, ImageDraw, ImageFont, ImageFilter
SHOT="/root/.claude/uploads/3967d912-6f33-5e1e-9f35-542b922c7982/fb670ed2-image.jpg"
W,H=1080,1920
FD="fonts/DMSerifDisplay.ttf"
BORD=(122,31,43); GOLD=(214,178,110); CREAM=(245,240,232)
canvas=Image.new("RGBA",(W,H),(0,0,0,0))
sw=560
im=Image.open(SHOT).convert("RGB"); sh=int(im.height*sw/im.width)
im=im.resize((sw,sh),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6,percent=100,threshold=2)).convert("RGBA")
rad=26; mask=Image.new("L",(sw,sh),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,sw,sh],radius=rad,fill=255); im.putalpha(mask)
cx=(W-sw)//2; cy=330
sl=Image.new("RGBA",(W,H),(0,0,0,0))
ImageDraw.Draw(sl).rounded_rectangle([cx-9,cy-9,cx+sw+9,cy+sh+9],radius=rad+9,fill=(0,0,0,150))
sl=sl.filter(ImageFilter.GaussianBlur(13)); canvas=Image.alpha_composite(canvas,sl)
d=ImageDraw.Draw(canvas)
d.rounded_rectangle([cx-10,cy-10,cx+sw+10,cy+sh+10],radius=rad+10,outline=GOLD+(255,),width=5)
canvas.alpha_composite(im,(cx,cy))
d.rounded_rectangle([cx,cy,cx+sw,cy+sh],radius=rad,outline=(255,255,255,230),width=4)
# pill "Seguimi qui" sopra
f=ImageFont.truetype(FD,48); t="Seguimi qui"
tw=d.textlength(t,font=f); pw=tw+76; px=(W-pw)//2; py=cy-96
d.rounded_rectangle([px,py,px+pw,py+74],radius=24,fill=BORD+(235,),outline=GOLD+(255,),width=4)
d.text((px+38,py+8),t,font=f,fill=CREAM+(255,))
# pill caption (due righe) sotto
f2=ImageFont.truetype(FD,48)
l1="Nella caption te lo spiego"; l2="passo passo"
w1=d.textlength(l1,font=f2); w2=d.textlength(l2,font=f2)
lh=58; th=lh*2; tw2=max(w1,w2); pw2=int(tw2+90); ph2=int(th+40)
px2=(W-pw2)//2; py2=cy+sh+34
sl2=Image.new("RGBA",(W,H),(0,0,0,0))
ImageDraw.Draw(sl2).rounded_rectangle([px2-4,py2+6,px2+pw2+4,py2+ph2+6],radius=32,fill=(0,0,0,130))
sl2=sl2.filter(ImageFilter.GaussianBlur(12)); canvas=Image.alpha_composite(canvas,sl2); d=ImageDraw.Draw(canvas)
d.rounded_rectangle([px2,py2,px2+pw2,py2+ph2],radius=32,fill=GOLD+(255,),outline=CREAM+(230,),width=4)
d.text(((W-w1)//2,py2+16),l1,font=f2,fill=BORD+(255,))
d.text(((W-w2)//2,py2+16+lh),l2,font=f2,fill=BORD+(255,))
canvas.save("g15/assets/follow.png")
print("box g15: card",cy,cy+sh," caption_pill_y",py2)

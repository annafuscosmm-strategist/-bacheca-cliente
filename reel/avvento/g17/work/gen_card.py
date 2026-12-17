from PIL import Image, ImageDraw, ImageFont, ImageFilter
SHOT="/root/.claude/uploads/3967d912-6f33-5e1e-9f35-542b922c7982/fb670ed2-image.jpg"
W,H=1080,1920
FD="fonts/DMSerifDisplay.ttf"
canvas=Image.new("RGBA",(W,H),(0,0,0,0))
sw=560                                   # più piccolo (prima 700)
im=Image.open(SHOT).convert("RGB")
sh=int(im.height*sw/im.width)
im=im.resize((sw,sh),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6,percent=100,threshold=2)).convert("RGBA")
rad=26
mask=Image.new("L",(sw,sh),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,sw,sh],radius=rad,fill=255)
im.putalpha(mask)
cx=(W-sw)//2; cy=520                      # sotto il viso
sl=Image.new("RGBA",(W,H),(0,0,0,0))
ImageDraw.Draw(sl).rounded_rectangle([cx-9,cy-9,cx+sw+9,cy+sh+9],radius=rad+9,fill=(0,0,0,150))
sl=sl.filter(ImageFilter.GaussianBlur(13)); canvas=Image.alpha_composite(canvas,sl)
d=ImageDraw.Draw(canvas)
d.rounded_rectangle([cx-10,cy-10,cx+sw+10,cy+sh+10],radius=rad+10,outline=(214,178,110,255),width=5)
canvas.alpha_composite(im,(cx,cy))
d.rounded_rectangle([cx,cy,cx+sw,cy+sh],radius=rad,outline=(255,255,255,230),width=4)
f=ImageFont.truetype(FD,48); t="Seguimi qui"
tw=d.textlength(t,font=f); pw=tw+76; px=(W-pw)//2; py=cy-96
d.rounded_rectangle([px,py,px+pw,py+74],radius=24,fill=(122,31,43,235),outline=(214,178,110,255),width=4)
d.text((px+38,py+8),t,font=f,fill=(245,240,232,255))
canvas.save("g17/assets/follow.png")
print("card piccola: sw",sw,"sh",sh,"cy",cy,"bottom",cy+sh,"pill_top",py)

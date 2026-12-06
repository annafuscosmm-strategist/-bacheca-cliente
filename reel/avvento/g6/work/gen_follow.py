from PIL import Image, ImageDraw, ImageFont, ImageFilter
PHOTO="g6/work/avatar_pic.jpg"
FD="fonts/DMSerifDisplay.ttf"; FG="fonts/GreatVibes.ttf"
BORD=(122,31,43); GOLD=(222,186,120); CREAM=(245,240,232)
W,H=1080,1920
card=Image.new("RGBA",(W,H),(0,0,0,0))
cw,ch=920,366; cx=(W-cw)//2; cy=688
sh=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([cx-6,cy+12,cx+cw+6,cy+ch+24],radius=46,fill=(0,0,0,150)); sh=sh.filter(ImageFilter.GaussianBlur(22))
card=Image.alpha_composite(card,sh); d=ImageDraw.Draw(card)
d.rounded_rectangle([cx,cy,cx+cw,cy+ch],radius=44,fill=BORD+(242,))
d.rounded_rectangle([cx,cy,cx+cw,cy+ch],radius=44,outline=GOLD,width=4)
# avatar
av=228; ax=cx+46; ay=cy+(ch-av)//2
im=Image.open(PHOTO).convert("RGB"); s=min(im.size); im=im.crop(((im.width-s)//2,(im.height-s)//2,(im.width-s)//2+s,(im.height-s)//2+s)).resize((av,av),Image.LANCZOS)
m=Image.new("L",(av,av),0); ImageDraw.Draw(m).ellipse([0,0,av,av],fill=255); im.putalpha(m)
d.ellipse([ax-7,ay-7,ax+av+7,ay+av+7],fill=GOLD)
card.paste(im,(ax,ay),im); d=ImageDraw.Draw(card)
d.ellipse([ax,ay,ax+av,ay+av],outline=CREAM,width=3)
tx=ax+av+42
d.text((tx,cy+54),"Manuela Rippa",font=ImageFont.truetype(FD,56),fill=CREAM)
d.text((tx-4,cy+108),"@manurippa",font=ImageFont.truetype(FG,82),fill=GOLD)
d.text((tx,cy+200),"13,5 mila follower",font=ImageFont.truetype(FD,36),fill=CREAM)
# Segui pill
pf=ImageFont.truetype(FD,46); pt="Segui +"
pw=d.textlength(pt,font=pf); bx0=tx; by0=cy+262; bx1=tx+pw+72; by1=by0+66
d.rounded_rectangle([bx0,by0,bx1,by1],radius=32,fill=GOLD)
d.text((bx0+36,by0+4),pt,font=pf,fill=BORD)
card.save("g6/assets/follow.png"); print("follow card v3 ok", cx,cy,cw,ch)

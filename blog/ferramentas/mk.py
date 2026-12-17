from PIL import Image, ImageDraw, ImageFont
W,H=1200,630
NAVY,TEAL,GOLD,WHITE=(10,33,71),(14,78,92),(224,165,38),(245,247,250)
F="/usr/share/fonts/truetype/crosextra/"
def font(n,s): return ImageFont.truetype(F+n,s)
def cover(photo,cx,tag,lines,sub,out,size=78,cy=0.5):
    src=Image.open(photo).convert("RGB"); sw,sh=src.size
    cw=int(sh*1.1); cw=min(cw,sw); x0=int(cx*sw-0.62*cw); x0=max(0,min(sw-cw,x0))
    crop=src.crop((x0,0,x0+cw,sh))
    pw=int(cw*H/sh)+60
    ph_=crop.resize((pw,H),Image.LANCZOS)
    img=Image.new("RGB",(W,H)); px=img.load()
    for y in range(H):
        c=tuple(int(NAVY[i]+(TEAL[i]-NAVY[i])*y/H) for i in range(3))
        for x in range(W): px[x,y]=c
    mask=Image.new("L",(pw,H)); md=ImageDraw.Draw(mask); fade=380
    for x in range(pw): md.line([(x,0),(x,H)],fill=int(255*min(1,x/fade)**1.4))
    px0=W-pw
    if px0<0: ph_=ph_.crop((-px0,0,pw,H)); mask=mask.crop((-px0,0,pw,H)); px0=0
    img.paste(ph_,(px0,0),mask)
    d=ImageDraw.Draw(img)
    ft=font("Carlito-Bold.ttf",30); tw=d.textlength(tag,font=ft)
    d.rounded_rectangle([64,70,64+tw+44,128],radius=29,fill=GOLD); d.text((86,81),tag,font=ft,fill=NAVY)
    f1=font("Caladea-Bold.ttf",size); y=170
    for t,c in lines:
        d.text((64,y),t,font=f1,fill=WHITE if c=="w" else GOLD); y+=int(size*1.18)
    d.text((64,max(y+14,468)),sub,font=font("Carlito-Bold.ttf",34),fill=WHITE)
    d.line([(64,H-84),(W-64,H-84)],fill=(120,160,175),width=1)
    d.text((64,H-66),"AV  |  Eng. André Victor · CREA-RJ 2014128139",font=font("Carlito-Bold.ttf",27),fill=GOLD)
    d.ellipse([W-116,40,W-64,92],fill=GOLD); fa=font("Caladea-Bold.ttf",28); aw=d.textlength("AV",font=fa); d.text((W-90-aw/2,50),"AV",font=fa,fill=NAVY)
    img.save(out,"JPEG",quality=88)

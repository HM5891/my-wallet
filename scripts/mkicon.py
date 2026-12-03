from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=1024;im=Image.new('RGB',(S,S));d=ImageDraw.Draw(im)
for i in range(S):
    t=i/S;d.line((0,i,S,i),fill=(int(34*(1-t)+4),int(26*(1-t)+4),int(6*(1-t)+6)))
def grad(box_fn,c1,c2):
    m=Image.new('L',(S,S),0);box_fn(ImageDraw.Draw(m));g=Image.new('RGB',(S,S));gd=ImageDraw.Draw(g)
    for i in range(2*S):
        t=i/(2*S);gd.line((i,0,0,i),fill=tuple(int(c1[k]+(c2[k]-c1[k])*t) for k in range(3)),width=3)
    im.paste(g,(0,0),m)
sh=Image.new('L',(S,S),0);ImageDraw.Draw(sh).ellipse((172,196,852,876),fill=150);sh=sh.filter(ImageFilter.GaussianBlur(40))
im.paste(Image.new('RGB',(S,S),(0,0,0)),(0,0),sh)
grad(lambda m:m.ellipse((162,162,862,862),fill=255),(250,232,160),(150,105,8))
grad(lambda m:(m.ellipse((205,205,819,819),fill=255)),(160,115,10),(250,232,160))
d=ImageDraw.Draw(im);d.ellipse((232,232,792,792),fill=(14,12,6))
grad(lambda m:m.ellipse((246,246,778,778),outline=255,width=6),(243,217,139),(184,134,11))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',430)
grad(lambda m:m.text((512,520),'\u20b9',font=f,anchor='mm',fill=255),(250,232,160),(196,150,20))
m=Image.new('L',(S,S),0);ImageDraw.Draw(m).rounded_rectangle((0,0,S,S),230,fill=255)
o=im.convert('RGBA');o.putalpha(m);o.save('assets/icon.png')

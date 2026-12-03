from PIL import Image,ImageDraw
S=1024;im=Image.new('RGB',(S,S));d=ImageDraw.Draw(im)
a=(124,92,255);b=(34,211,238)
for i in range(2*S):
    t=i/(2*S);d.line((i,0,0,i),fill=tuple(int(a[k]+(b[k]-a[k])*t) for k in range(3)),width=3)
d.rounded_rectangle((200,330,824,760),90,fill=(255,255,255))
d.rounded_rectangle((250,270,700,400),60,fill=(255,255,255,))
d.rounded_rectangle((560,480,824,610),65,fill=(91,74,214))
d.ellipse((620,517,692,589),fill=(255,255,255))
m=Image.new('L',(S,S),0);ImageDraw.Draw(m).rounded_rectangle((0,0,S,S),230,fill=255)
o=im.convert('RGBA');o.putalpha(m);o.save('assets/icon.png')

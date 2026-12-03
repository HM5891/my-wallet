from PIL import Image,ImageDraw
S=1024;im=Image.new('RGB',(S,S),(8,8,10));d=ImageDraw.Draw(im)
for i in range(S):
    t=i/S;d.line((0,i,S,i),fill=(int(30*(1-t)+6),int(24*(1-t)+6),int(8*(1-t)+8)))
g1=(243,217,139);g2=(184,134,11)
def gold(box,r):
    m=Image.new('L',(S,S),0);ImageDraw.Draw(m).rounded_rectangle(box,r,fill=255)
    gr=Image.new('RGB',(S,S));gd=ImageDraw.Draw(gr)
    for i in range(2*S):
        t=i/(2*S);gd.line((i,0,0,i),fill=tuple(int(g1[k]+(g2[k]-g1[k])*t) for k in range(3)),width=3)
    im.paste(gr,(0,0),m)
gold((250,270,700,400),60);gold((200,330,824,760),90)
d.rounded_rectangle((560,480,824,610),65,fill=(14,14,16))
d.ellipse((620,517,692,589),fill=(212,175,55))
m=Image.new('L',(S,S),0);ImageDraw.Draw(m).rounded_rectangle((0,0,S,S),230,fill=255)
o=im.convert('RGBA');o.putalpha(m);o.save('assets/icon.png')

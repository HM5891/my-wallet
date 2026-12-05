from PIL import Image,ImageDraw
S=1024
BG=(11,14,17)        # deep black
Y=(252,213,53)       # bright yellow (same as the app accent)
im=Image.new('RGB',(S,S),BG);d=ImageDraw.Draw(im)
d.rounded_rectangle((250,270,700,400),60,fill=Y)
d.rounded_rectangle((200,330,824,760),90,fill=Y)
d.rounded_rectangle((560,480,824,610),65,fill=BG)
d.ellipse((620,517,692,589),fill=Y)
m=Image.new('L',(S,S),0);ImageDraw.Draw(m).rounded_rectangle((0,0,S,S),230,fill=255)
o=im.convert('RGBA');o.putalpha(m);o.save('assets/icon.png')

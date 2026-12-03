from PIL import Image
import os,glob
src=Image.open('assets/icon.png').convert('RGBA')
res='android/app/src/main/res'
for d,s in {'mdpi':48,'hdpi':72,'xhdpi':96,'xxhdpi':144,'xxxhdpi':192}.items():
    p=f'{res}/mipmap-{d}';os.makedirs(p,exist_ok=True)
    im=src.resize((s,s),Image.LANCZOS)
    for n in ('ic_launcher.png','ic_launcher_round.png','ic_launcher_foreground.png'):
        im.save(f'{p}/{n}')
for x in glob.glob(f'{res}/mipmap-anydpi-v26/*'):os.remove(x)
print('icons done')

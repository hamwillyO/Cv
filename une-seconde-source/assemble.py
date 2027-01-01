import json,base64,glob,re
b=lambda f,t:f'data:{t};base64,'+base64.b64encode(open(f,'rb').read()).decode()
I={}
for f in sorted(glob.glob('images/*')):
    n=re.sub(r'.*/|\.\w+$','',f);a,q=(n.rsplit('-',1)+['seule'])[:2] if n.endswith(('-fond','-sujet')) else (n,'seule');I.setdefault(a,{})[q]=b(f,'image/webp' if f.endswith('webp') else 'image/jpeg')
h=open('page.html').read();R={'DATA':json.dumps({'minutage':json.load(open('minutage.json')),'images':I},ensure_ascii=False,separators=(',',':')),'JS':open('film.js').read().replace('@@LEDS@@',open('leds.json').read()),'SON':b('son.m4a','audio/mp4'),'ARCHIVO':b('archivo.woff2','font/woff2'),'PLEX4':b('plex4.woff2','font/woff2'),'PLEX5':b('plex5.woff2','font/woff2')}
for k,v in R.items():h=h.replace(f'@@{k}@@',v)
open('../une-seconde.html','w').write(h);print(len(h)//1024,'Ko',list(I))

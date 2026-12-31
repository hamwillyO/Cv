# Bande-son de dessin-anime.html : mêmes voix, musique et bruitages que le film 3D,
# mais avec son propre texte et son propre découpage. Produit son-dessin.m4a + son-dessin.json,
# puis les intègre dans la page (chemin en argument).
import re,sys,json,base64,difflib,subprocess,numpy as np
from tts import dire,ecoute
PAGE=sys.argv[1];html=open(PAGE,encoding='utf-8').read()
sc=[(m[1],float(m[2]),json.loads(re.sub(r'(?<![\d])\.(\d)',r'0.\1',m[3]))) for m in re.finditer(r"\{n:'([^']+)',d:([\d.]+),st:(\[\[.*?\]\]),\n",html)]
DIT={"XLM-RoBERTa":"ixe elle emme Roberta","RoBERTa":"Roberta","« ":""," »":"","…":".","Programmeur :":"Programmeur.","Administrateur :":"Administrateur.","Consultant en sécurité :":"Consultant en sécurité.","Responsable :":"Responsable.","Chef de projet :":"Chef de projet.","Résultat :":"Résultat,",". et je relance":"Et je relance"}
exec(open('voix.py').read().split("norm=lambda")[0].split("S=[")[0]);src=open('voix.py').read();exec(src[src.index("V={'A'"):src.index("P={};M=[]")])
P={};MAP=[];T=F=0;L=[]
for i,(n,d,st) in enumerate(sc):
    MAP.append([T,F]);f=0
    for j,(a,b,x) in enumerate(st):
        q='E' if x.startswith('« On mange') else 'A';txt=x
        for u,w in DIT.items():txt=txt.replace(u,w)
        if q=='E':txt="On mange ensemble, à midi ?"
        sid,sp,h=V[q];sp*=1.14 if q=='A' else .85;best=None
        for e in range(3):
            s,sr=dire(txt.strip(),sid,sp*[1,.97,1.03][e],20)
            if h!=1:s=resample_poly(s,100,int(round(100*h))).astype(np.float32)
            s=taille(s);y=ecoute(s,sr);r=difflib.SequenceMatcher(None,norm(txt),norm(y)).ratio()
            if best is None or r>best[0]+.02:best=(r,s,y)
            if r>.96:break
        r,s,y=best;s=np.tanh(s/np.sqrt((s**2)[np.abs(s)>.01].mean())*.143);P[f'{i}_{j}']=s;l=len(s)/SR
        ta=T+a-f;D=max(b-a,l+.2);MAP.append([ta,F+a]);MAP.append([ta+D,F+b]);L.append((ta,l,f'{i}_{j}'));T=ta+D;f=b
        print(f'{r:.2f} {l:.1f}s pour {b-a:.1f}s | {txt.strip()} | {y}',flush=True)
    T+=d-f;F+=d
MAP.append([T,F]);print('durée',round(T,1),'au lieu de',F)
ms,mf=np.array(MAP).T;np.savez('voix-dessin.npz',**P)
# --- instruments et bruitages repris de bande.py
b=open('bande.py').read();i0=b.index("vo=np.zeros");SR=44100;M=[];TOT=T;N=int(TOT*SR)+SR
code='import soundfile as sf\nfrom scipy.signal import butter,sosfilt,fftconvolve\n'+b[i0:b.index("B={s['n']")]+b[b.index("# bruitages"):b.index("v='ville'")];exec(code)
for ta,l,k in L:pose(vo,P[k].astype(float),ta)
deb=np.cumsum([0]+[d for _,d,_ in sc]);q=0;at=lambda i,t:float(np.interp(deb[i]+t,mf,ms))
def ev(t,s,g=.3,pan=0):e(at(q,t),s,g,pan)
def marche(t,t1,g=.4,pan=0,dt=.27):
    u=at(q,t)
    while u<at(q,t1):e(u,tap(),g,pan);u+=dt
def zone(i,t,j,u,*r):musique(at(i,t),at(j,u)-at(i,t),*r)
zone(0,0,1,0,J,112,'joie')
zone(1,0,1,6.1,[A,F,C,G],116,'code');zone(1,6.1,1,11.1,[A],100,'tendu');zone(1,11.1,2,0,[C,G],116,'code')
zone(2,0,2,3.6,[F,C],112,'joie');zone(2,3.6,2,9.8,[D],104,'tendu');zone(2,9.8,3,0,[C,G],116,'lift')
zone(3,0,4,0,[(45,MIN),(45,MIN),(38,MIN),(40,MAJ)],116,'pizz')
zone(4,0,4,8.2,[A,Em],140,'course');zone(4,8.2,5,0,[F,G,C,A],108,'joie')
zone(5,0,5,12,[C,F,A,G],100,'curieux');zone(5,12,6,0,[F,G],112,'lift')
zone(6,0,7,0,[(45,MIN),(41,MAJ),(48,MAJ),(43,MAJ)],100,'curieux')
zone(7,0,7,4.2,[C,F],112,'joie');r=at(7,7.3);musique(r,TOT-1.9-r,J,112,'lift')
for i,n in enumerate([60,64,67,72,76,79,84]):pose(mu,note('marimba',n,1.2),TOT-1.85+i*.05,.3)
pose(mu,note('basse',36,1.6),TOT-1.85,.6)
q=0;marche(0,1.9,.45,.4);ev(.5,bal(300,800,.25),.16);ev(4.3,bal(1000,260,.5),.16);ev(4.84,ressort(),.3);marche(9.6,11.6,.35,.4)
q=1
for z0,z1 in((.9,4.1),):
    u=at(1,z0)
    while u<at(1,z1):e(u,clic(),.24,-.4);u+=rng.uniform(.07,.16)
for u in np.arange(4.3,6.2,.11):ev(u,bal(170,210,.09),.09,.3)
ev(6.1,croc(),.7);ev(6.25,croc(),.6);marche(6.9,8.4,.3,.5);ev(8.45,bal(1100,160,.8,1,.8),.25,.4);ev(9.3,boum(),.4,.4);ev(8.9,bal(420,300,.4),.18);ev(10.9,bal(500,1100,.2),.22,-.2);ev(11.1,eclat(79),.35);ev(11.9,croc(),.7,-.4);marche(12.4,13.9,.3,.5);ev(13.9,bal(260,820,.45),.24,.5);ev(14.9,boum(),.3,.5);ev(15,eclat(88),.4,.4)
q=2;marche(0,3.3,.3,-.4,.22);ev(3.55,croc(),.7);ev(3.6,boum(1.3),.55);ev(3.7,souffle(1.8,1500,7000),.15);marche(5.4,7,.45,-.3);ev(8.1,bal(140,460,1.3),.17);ev(9.7,croc(),.7);ev(9.8,eclat(79),.42,.2);ev(10,bal(900,350,.9),.16);marche(12.2,14.6,.3,.5,.22)
q=3;marche(0,1.9,.35,-.4,.22);ev(3.3,note('celesta',88,.3),.5,.4);ev(3.42,note('celesta',93,.4),.5,.4);ev(3.6,souffle(.7,200,1200),.25,.4);marche(4.6,6.4,.3,.3,.22);ev(7.4,boum(),.45,.4);marche(7.8,9.6,.3,-.5,.3);ev(9.4,bal(300,520,.12),.2,-.3);ev(11.95,bal(700,200,.5),.2,-.3);ev(12.05,boum(1.5),.6,-.2);marche(13.6,15.2,.4,-.6,.16)
q=4
for u in np.arange(at(4,.3),at(4,8),.62):e(u,(note('celesta',86,.12)+note('celesta',90,.12))*np.sign(np.sin(2*np.pi*22*x(.37))),.09,.5)
for i in range(3):ev(.75+i*.5,bal(350+i*80,700+i*80,.12),.22);ev(8.3+i*.85,souffle(.5,600,4000),.24,(i-1)*.6);ev(8.95+i*.85,bal(600+i*120,900+i*120,.1),.24,(i-1)*.6);ev(12.3+i*.6,note('celesta',84+[0,4,7][i],.6),.55,(i-1)*.6)
ev(1.6,bal(500,800,.1),.2,-.5);ev(2.3,bal(560,860,.1),.2,.5)
q=5
for i,u in enumerate((1.98,3.48,9.18,10.48)):ev(u,boum(1.3),.55,(i-1.5)*.4);ev(u,croc(),.3,(i-1.5)*.4)
ev(3.8,souffle(1.1,150,900),.2);ev(5.7,bal(400,250,.15),.24);marche(12.2,15.8,.35,.2);ev(14.6,eclat(84),.35,.5)
q=6;marche(.4,1.9,.35,.3,.22);ev(2,bal(400,800,.12),.24)
for i in range(3):ev(2.4+i*.13,bal(900-i*220,860-i*220,.09),.15,.2)
for i in range(12):ev(5+i*.17+.3,tap(),1.0,-.1);ev(5+i*.17+.3,bal(180+i*22,150+i*22,.07),.2,-.1)
ev(7.76,tap(),1.2,.3);ev(8.2,bal(420,280,.3),.18,.3)
for i in range(5):ev(9.7+i*.75,note('celesta',76+[0,2,4,7,9][i],.3),.4,(i-2)*.3);ev(9.7+i*.75,bal(300+i*60,600+i*60,.12),.2,(i-2)*.3)
for i in range(11):ev(14.4+i*.27,bal([620,820,520,900][i%4],[620,820,520,900][i%4],.07),.09,np.sin(i*2)*.6)
q=7;marche(0,2.1,.4,-.3,.22);ev(2.2,bal(300,1100,.6),.24);ev(3.15,note('celesta',88,.4),.5,.3);ev(3.4,note('celesta',95,.5),.5,.3);ev(4.4,bal(500,900,.12),.26,.3);ev(7.3,croc(),.8);ev(7.3,eclat(91),.4)
for i in range(1,8):e(at(i,0)-.35,souffle(.7,300,2500),.10)
m=b[b.index("# mixage"):b.index("pas30=")].replace("'son.wav'","'son-dessin.wav'").replace('son.wav','son-dessin.wav').replace('son.m4a','son-dessin.m4a').replace('-b:a 112k','-b:a 96k');exec(m)
p30=SR//30;lv=''.join(str(int(min(9,max(0,np.sqrt((vo[i*p30:i*p30+2*p30]**2).mean())-.012)*46))) for i in range(int(TOT*30)))
D={'m':[[round(a,3),round(c,3)] for a,c in MAP],'v':lv};json.dump(D,open('son-dessin.json','w'))
au='data:audio/mp4;base64,'+base64.b64encode(open('son-dessin.m4a','rb').read()).decode()
html=re.sub(r'<audio id="son"[^>]*></audio>\n<script>const SON=.*?</script>\n',lambda _:f'<audio id="son" preload="auto" src="{au}"></audio>\n<script>const SON={json.dumps(D,separators=(",",":"))};</script>\n',html,flags=re.S)
open(PAGE,'w',encoding='utf-8').write(html)

# Musique à 120 à la noire calée sur les coupes, bruitages discrets, voix -> son.m4a
import json,numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;M=json.load(open('minutage.json'));P=np.load('voix.npz');TOT=M[-1]['t0']+M[-1]['d'];N=int(TOT*SR);rng=np.random.default_rng(5)
B={s['n']:s for s in M};a=lambda n,j:B[n]['t0']+B[n]['l'][j]['a'];z=lambda n,j:B[n]['t0']+B[n]['l'][j]['b'];t0=lambda n:B[n]['t0']
vo=np.zeros(N);mu=np.zeros((N,2));fx=np.zeros((N,2));x=lambda d:np.arange(int(d*SR))/SR;hz=lambda n:440*2**((n-69)/12)
F=lambda s,f,k='low',o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),s)
def pose(b,s,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    s=s[:N-i]*g
    if b.ndim==1:b[i:i+len(s)]+=s
    else:b[i:i+len(s),0]+=s*np.sqrt((1-pan)/2);b[i:i+len(s),1]+=s*np.sqrt((1+pan)/2)
for s in M:
    for j,l in enumerate(s['l']):pose(vo,P[f"{s['n']}{j}"].astype(float),t0(s['n'])+l['a'])
# --- musique : 120 à la noire, ré majeur, une mesure = 2 s
BT=.5;R_=np.random.default_rng(9)
def scie(f,d,det=(-.004,.004)):
    t=x(d);return sum(2*((f*(1+e)*t+.3*k)%1)-1 for k,e in enumerate(det))/len(det)
def fm(f,d,ix=2.2,dec=9,r=2):t=x(d);return np.sin(2*np.pi*f*t+ix*np.exp(-t*dec*1.6)*np.sin(2*np.pi*f*r*t))*np.exp(-t*dec)*np.minimum(1,t*700)
_m={}
def mem(cle,f):
    if cle not in _m:_m[cle]=f()
    return _m[cle]
arp=lambda n:mem(('a',n),lambda:fm(hz(n),.32,1.9,11)+.25*fm(hz(n+12),.32,1,16))
def piano(n,d=.9):return mem(('p',n,d),lambda:(lambda t:F(sum(np.sin(2*np.pi*hz(n)*h*np.sqrt(1+.0004*h*h)*t+h)*.66**(h-1)*np.exp(-t*(1.6+.7*h)) for h in range(1,9))*np.minimum(1,t*500)+.10*F(R_.standard_normal(len(t)),2500)*np.exp(-t*60),4200)*np.minimum(1,(d-t)*12))(x(d)))
def basse(n,d=.22):return mem(('b',n,d),lambda:(lambda t:(F(scie(hz(n),d,(0,)),620)*.75+.8*np.sin(2*np.pi*hz(n)*t))*np.minimum(1,t*250)*np.minimum(1,(d-t)*40))(x(d)))
def nap(n,d):return mem(('n',n,d),lambda:(lambda t:F(scie(hz(n),d,(-.006,-.002,.003,.007)),1900)*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.15))(x(d)))
kick=(lambda t:np.sin(2*np.pi*(50*t+3.6*(1-np.exp(-t*34))))*np.exp(-t*9)+.25*F(rng.standard_normal(len(t)),[1500,6000],'band')*np.exp(-t*220))(x(.32))
clap=(lambda t:F(rng.standard_normal(len(t)),[900,5200],'band')*(np.exp(-t*24)+.7*np.exp(-abs(t-.011)*220)+.5*np.exp(-abs(t-.022)*220)))(x(.22))
char=(lambda t:F(rng.standard_normal(len(t)),7500,'high')*np.exp(-t*85))(x(.06))
ouv=(lambda t:F(rng.standard_normal(len(t)),7000,'high')*np.exp(-t*16))(x(.2))
cloche=lambda n:mem(('c',n),lambda:fm(hz(n),.9,1.3,4.2,3))
crash=(lambda t:F(rng.standard_normal(len(t)),3500,'high')*np.exp(-t*2.6))(x(1.8))
def montee(d):t=x(d);s=rng.standard_normal(len(t));return (F(s,[500,2200],'band')*(1-t/d)+F(s,[2500,9000],'band')*(t/d))*(t/d)**2
ACC=[(38,(62,66,69)),(33,(61,64,69)),(35,(62,66,71)),(31,(62,67,71))]   # ré, la, si mineur, sol
MEL=[(0,78),(1.5,81),(2,83),(3,81)],[(0,76),(1.5,78),(2.5,76),(3,73)],[(0,74),(1.5,78),(2,81),(3.5,83)],[(0,83),(1,81),(2,79),(3,78)]
bat=np.zeros((N,2));har=np.zeros((N,2));coups=[]
def K(t,g=.62):pose(bat,kick,t,g);coups.append(t)
envoi=z('ouverture',1)+2.5;recu=a('arrivee',0);FIN=TOT-2
def jeu(n,t):
    """couches selon la séquence : batterie, charley, clap, basse, arpège, piano, nappe, mélodie"""
    if t<envoi:return dict(arp=.5 if t>=2 else .25,nap=.5,pia=.6,bas=0)
    return {'ouverture':dict(k=4,h=1,b=1,arp=1,nap=.6,pia=.7),'code':dict(k=4,h=1,b=1,arp=1,nap=.4),'admin':dict(k=4,h=1,c=1,b=1,arp=1,nap=.6,pia=.6),'securite':dict(k=2,h=1,b=1,arp=.6,pia=.9,c=0),'responsable':dict(k=4,h=2,c=1,b=1,arp=.8,pia=1,nap=.5),'projet':dict(k=4,h=2,c=1,b=1,arp=1,pia=.9,nap=.7,mel=.8),'recherche':dict(k=0 if t<t0('recherche')+8 else 4,h=1,b=.7,arp=1,nap=1,pia=.4),'arrivee':dict(k=4 if t>=recu+.5 else 0,h=2,c=1,b=1,arp=1,pia=1,nap=.9,mel=1)}[n]
for m in range(int(FIN/2)):
    t=m*2.;r,ch=ACC[m%4];n=[s['n'] for s in M if s['t0']<=t+.01][-1];q=jeu(n,t);g=q.get
    for h in range(4):
        u=t+h*BT
        if g('k',0)==4 or (g('k',0)==2 and h in(0,2)):K(u)
        if g('c') and h%2:pose(bat,clap,u,.24,.08)
        if g('h'):
            pose(bat,ouv if g('h')==2 else char,u+.25,.10 if g('h')==2 else .12,.3)
            if g('h')==2:[pose(bat,char,u+v,.055,-.3) for v in(0,.125,.375)]
    if g('b'):[pose(har,basse(r+(12 if h in(3,6) else 0)),t+h*.25,.34*g('b')) for h in range(8)]
    if g('nap'):[pose(har,nap(c_,2.),t,.045*g('nap'),p_) for c_,p_ in zip(ch,(-.6,0,.6))]
    if g('arp'):
        L=[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12,ch[0]+24,ch[2]+12,ch[1]+12,ch[2]+12]
        for h in range(16):pose(har,arp(L[h%8]),t+h*.125,(.11 if h%4==0 else .075)*g('arp'),.55*np.sin(h*1.3))
    if g('pia'):
        for v in((0,.75,1.5) if g('k') else (0,)):[pose(har,piano(c_,.9 if g('k') else 1.9),t+v,.105*g('pia'),-.15) for c_ in(ch[0]-12,)+ch]
    if g('mel'):[pose(har,cloche(w),t+v*BT,.085*g('mel'),.25) for v,w in MEL[m%4]]
    if m%4==3 and g('k'):[pose(bat,clap,t+1.5+v,.10+.05*i) for i,v in enumerate((0,.125,.25,.375))]
for s in M[1:]:pose(bat,montee(1.),s['t0']-1,.16);pose(bat,crash,s['t0'],.13)
pose(bat,montee(2.),envoi-2,.30);pose(bat,crash,envoi,.22);pose(bat,montee(1.5),recu-1.5,.26);pose(bat,crash,recu,.2);K(recu,.8)
for c_ in(26,38,50,62,66,69,74,78):pose(har,piano(c_,2.),FIN,.2)
pose(har,nap(62,2.),FIN,.05);pose(har,nap(69,2.),FIN,.05);pose(bat,crash,FIN,.24);K(FIN,.9);pose(har,cloche(86),FIN,.12)
sc=np.ones(N)                                   # la grosse caisse creuse les accords
for t in coups:
    i=int(t*SR);l=min(int(.26*SR),N-i)
    if l>0:sc[i:i+l]=np.minimum(sc[i:i+l],.45+.55*(np.arange(l)/(.26*SR))**1.3)
mu=bat+har*sc[:,None]
def souf(d,lo,hi):t=x(d);return F(rng.standard_normal(len(t)),[lo,hi],'band')*np.sin(np.pi*t/d)**2
touche=lambda:F(rng.standard_normal(int(.03*SR)),[900,4200],'band')*np.exp(-x(.03)*130)
tic=lambda f:ton(f,.12)
def ton(f,d=.5):t=x(d);return np.sin(2*np.pi*f*t)*np.exp(-t*9)*np.minimum(1,t*300)
def sourd():t=x(.5);return np.sin(2*np.pi*(46*t+2*(1-np.exp(-t*30))))*np.exp(-t*8)
def amb(t,d,lo,hi,g):s=F(rng.standard_normal(int(d*SR)),[lo,hi],'band');e=x(d);e=np.minimum(1,e/1.2)*np.minimum(1,(d-e[:len(s)])/.6);pose(fx,s[:len(e)]*e,t,g,-.1);pose(fx,np.roll(s,4000)[:len(e)]*e,t,g,.3)
p=z('ouverture',1)+.5;amb(0,p,90,420,.10);[pose(fx,touche(),p+.2+i/30,.10,.1) for i in range(0,40,1) if i%3!=2];pose(fx,ton(880),envoi,.10);pose(fx,ton(1320),envoi+.09,.10);pose(fx,souf(.9,500,4000),envoi+.05,.12,.5)
c=t0('code');amb(c,a('code',1)-.35-c,2500,9000,.035);t=c+.3
while t<a('code',1)-.6:pose(fx,touche(),t,.07,-.2);t+=rng.choice([.09,.12,.17,.5],p=[.4,.3,.2,.1])
q=a('code',1)-.05;pose(fx,ton(196,.6),q+1.35,.14);pose(fx,ton(784),q+3.9,.09);pose(fx,ton(1175),q+4,.09)
c=t0('admin');q=a('admin',2)-.35;amb(c,q-c,110,900,.13);pose(fx,sourd(),q+1.75,.4);pose(fx,ton(185,.6),q+1.75,.12);pose(fx,ton(740),q+3.9,.08)
c=t0('securite');q=a('securite',1)-.35;amb(c,q-c,200,1400,.03);[pose(fx,ton(f,.25),c+d,.07,.4) for f,d in((1568,1.0),(1568,3.9))];pose(fx,ton(233,.6),q+2.7,.12);pose(fx,sourd(),q+B['securite']['d']-(q-c)-2.1,.4)
c=t0('responsable');q=a('responsable',1)-.35;amb(c,q-c,250,1600,.05);[pose(fx,(ton(950,.35)+ton(1180,.35))*.6,c+d,.06,-.5) for d in(.5,.75,2.9,3.15)];[pose(fx,tic(900),q+2.6+i*.55,.3) for i in range(4)]
c=t0('projet');q=a('projet',1)-.35;amb(c,q-c,250,1500,.035);pose(fx,ton(440),q+.9,.06);pose(fx,sourd(),q+3.7,.45);pose(fx,ton(175,.7),q+3.7,.12)
c=t0('recherche');q=a('recherche',1)-.35;amb(c,q-c,90,500,.05);[pose(fx,tic(1100),q+.25+i*.5,.18) for i in range(5)]
pose(fx,ton(880),recu,.10);pose(fx,ton(1320),recu+.09,.10)
for s in M[1:]:pose(fx,souf(.8,200,1600),t0(s['n'])-.4,.06)
rv=rng.standard_normal((int(1.8*SR),2))*np.exp(-x(1.8)*3.2)[:,None];rv=np.stack([F(rv[:,i],3200) for i in(0,1)],1)*.009
sal=lambda b:b+np.stack([fftconvolve(b[:,i],rv[:,i])[:N] for i in(0,1)],1)
e=np.sqrt(np.convolve(vo**2,np.ones(4410)/4410,'same'));h=np.hanning(22050);g=1-.64*np.clip(np.convolve((e>.02).astype(float),h/h.sum(),'same')*1.3,0,1)
v2=F(vo,70,'high');v2=np.stack([v2,v2],1);v2=v2+.12*np.stack([fftconvolve(vo,rv[:,i])[:N] for i in(0,1)],1);o=v2+(mu+.35*(sal(mu)-mu))*.80*g[:,None]+sal(fx)*.75;p_=(e[:N]>.02);mm=((mu+.35*(sal(mu)-mu))*.80*g[:,None]).mean(1);db=lambda s:round(20*np.log10(np.sqrt((s**2).mean())),1);print('voix',db(vo[p_]),'musique sous la voix',db(mm[p_]),'musique seule',db(mm[~p_]),'bruitages',db((fx*.75).mean(1)))
o=np.tanh(o*1.15);o*=.9/abs(o).max();sf.write('son.wav',o,SR)
subprocess.run('ffmpeg -y -loglevel error -i son.wav -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 112k -movflags +faststart son.m4a',shell=True,check=True);print('son ok',round(TOT,1))

# Piano feutré, nappe, tic d'horloge à la seconde et bruitages discrets -> son.m4a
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
def piano(n,d=4):
    t=x(d);f=hz(n);s=sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*t+h)*(.62**(h-1))*np.exp(-t*(.7+.45*h)) for h in range(1,7));return F(s*np.minimum(1,t*140)+.05*F(rng.standard_normal(len(t)),700)*np.exp(-t*40),1500)*np.minimum(1,(d-t)*3)
def nappe(n,d):
    t=x(d);f=hz(n);s=sum(np.sin(2*np.pi*f*(1+e)*t+900*e)+.3*np.sin(4*np.pi*f*(1+e)*t) for e in(-.0025,0,.0025));return s/3*np.minimum(1,t/1.5)*np.minimum(1,(d-t)/1.5)
AC=[(38,[57,62,65,69]),(34,[58,62,65,70]),(41,[57,60,65,69]),(36,[55,60,64,67]),(38,[57,62,65,69]),(43,[58,62,67,70]),(33,[57,61,64,69]),(38,[57,62,65,69])]
T=.5;i=0
while T<TOT-5:
    r,ch=AC[i%8]
    pose(mu,nappe(r,5.2),T,.16);[pose(mu,nappe(n-12,5.2),T,.035,p) for n,p in zip(ch,(-.6,-.2,.2,.6))]
    pose(mu,piano(r+12),T,.20,-.2)
    for h,(q,g) in enumerate([(0,.17),(1,.13),(2,.16),(1,.10),(3,.15),(2,.10),(1,.11),(None,0)]):
        if q is not None and T>6:pose(mu,piano(ch[q]+(12 if i%4==3 and h==4 else 0),3),T+h*.5+rng.uniform(0,.012),g*(1 if T>12 else .5),.25)
    T+=4;i+=1
for n,g in((38,.25),(50,.22),(57,.16),(62,.16),(66,.17),(69,.14)):pose(mu,piano(n,6),TOT-5.4+(n-38)*.006,g)
envoi=z('ouverture',1)+2.4;recu=a('arrivee',0)
tic=lambda f:np.sin(2*np.pi*f*x(.03))*np.exp(-x(.03)*190)+.5*F(rng.standard_normal(int(.03*SR)),3000,'high')*np.exp(-x(.03)*260)
for s in np.arange(envoi,recu,1):pose(fx,tic(2100 if int(s-envoi)%2 else 1750),s,.10,.1)
def souf(d,lo,hi):t=x(d);return F(rng.standard_normal(len(t)),[lo,hi],'band')*np.sin(np.pi*t/d)**2
touche=lambda:F(rng.standard_normal(int(.03*SR)),[900,4200],'band')*np.exp(-x(.03)*130)
def ton(f,d=.5):t=x(d);return np.sin(2*np.pi*f*t)*np.exp(-t*9)*np.minimum(1,t*300)
def sourd():t=x(.5);return np.sin(2*np.pi*(46*t+2*(1-np.exp(-t*30))))*np.exp(-t*8)
def amb(t,d,lo,hi,g):s=F(rng.standard_normal(int(d*SR)),[lo,hi],'band');e=x(d);e=np.minimum(1,e/1.2)*np.minimum(1,(d-e[:len(s)])/.6);pose(fx,s[:len(e)]*e,t,g,-.1);pose(fx,np.roll(s,4000)[:len(e)]*e,t,g,.3)
p=z('ouverture',1)+.5;amb(0,p,90,420,.10);[pose(fx,touche(),p+.25+i/26,.10,.1) for i in range(0,34,1) if i%3!=2];pose(fx,ton(880),envoi,.10);pose(fx,ton(1320),envoi+.09,.10);pose(fx,souf(.9,500,4000),envoi+.05,.12,.5)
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
e=np.sqrt(np.convolve(vo**2,np.ones(4410)/4410,'same'));h=np.hanning(22050);g=1-.45*np.clip(np.convolve((e>.02).astype(float),h/h.sum(),'same')*1.3,0,1)
v2=F(vo,70,'high');v2=np.stack([v2,v2],1);v2=v2+.12*np.stack([fftconvolve(vo,rv[:,i])[:N] for i in(0,1)],1);o=v2+sal(mu)*.62*g[:,None]+sal(fx)*.9;o=np.tanh(o*1.15);o*=.9/abs(o).max();sf.write('son.wav',o,SR)
subprocess.run('ffmpeg -y -loglevel error -i son.wav -af loudnorm=I=-17:TP=-1.5 -ar 44100 -c:a aac -b:a 112k -movflags +faststart son.m4a',shell=True,check=True);print('son ok',round(TOT,1))

# Mixe voix + musique + bruitages -> son.m4a, et calcule le mouvement des lèvres
import json,numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;M=json.load(open('minutage.json'));P=np.load('voix.npz');TOT=M[-1]['t0']+M[-1]['d'];N=int(TOT*SR)+SR
vo=np.zeros(N);mu=np.zeros((N,2));fx=np.zeros((N,2));rng=np.random.default_rng(3)
def pose(b,a,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    a=a[:N-i]*g
    if b.ndim==1:b[i:i+len(a)]+=a
    else:b[i:i+len(a),0]+=a*np.sqrt((1-pan)/2)*1.2;b[i:i+len(a),1]+=a*np.sqrt((1+pan)/2)*1.2
for s in M:
    for j,l in enumerate(s['l']):pose(vo,P[f"{s['n']}{j}"].astype(float),s['t0']+l['a'])
x=lambda d:np.arange(int(d*SR))/SR
hz=lambda n:440*2**((n-69)/12)
filt=lambda a,f,k='low',o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),a)
# instruments
_c={}
def note(i,n,d=.6):
    k=(i,n,d)
    if k in _c:return _c[k]
    f=hz(n);t=x(d+.25)
    if i=='marimba':a=np.sin(2*np.pi*f*t)*np.exp(-t*6)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*22)+.06*rng.standard_normal(len(t))*np.exp(-t*160)
    elif i=='uke':
        L=int(SR/f);b=filt(rng.uniform(-1,1,L),5200);a=np.zeros(len(t));a[:L]=b
        for q in range(L,len(t),L):
            p=a[q-L:q];p2=(.5*p+.5*np.roll(p,1))*.992;a[q:q+L]=p2[:len(a[q:q+L])]
        a*=.8
    elif i=='basse':a=(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.minimum(1,t*120)*np.exp(-t*3.2)
    elif i=='celesta':a=(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2*t)*np.exp(-t*3)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*9))*np.exp(-t*3.4)*.6
    elif i=='nappe':a=sum(np.sin(2*np.pi*f*(1+e)*t+e*900) for e in(-.003,0,.003))/3*np.minimum(1,t*2.5)*np.minimum(1,(t[-1]-t)*2.5)
    elif i=='pizz':a=(np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.25*np.sin(6*np.pi*f*t))*np.exp(-t*13)
    _c[k]=a;return a
def kick():t=x(.22);return np.sin(2*np.pi*(48*t+90*(1-np.exp(-t*28))/28))*np.exp(-t*17)
def shak():t=x(.07);return filt(rng.standard_normal(len(t)),6500,'high')*np.exp(-t*60)
def clap():t=x(.16);return filt(rng.standard_normal(len(t)),[900,3800],'band')*(np.exp(-t*32)+.6*np.exp(-abs(t-.012)*150))
MAJ,MIN=(0,4,7),(0,3,7)
def musique(t0,d,prog,bpm,st):
    b=60/bpm;m=max(1,round(d/(4*b)));b=d/(4*m);seg=np.zeros((int(d*SR)+SR,2))
    def p(a,t,g,pan=0):
        i=int(t*SR);a=a[:max(0,len(seg)-i)];seg[i:i+len(a),0]+=a*g*np.sqrt((1-pan)/2);seg[i:i+len(a),1]+=a*g*np.sqrt((1+pan)/2)
    mel=[[7,None,12,None,16,14,12,None],[9,None,7,None,4,None,7,None],[12,None,16,19,None,16,14,None],[12,None,None,7,4,None,2,None]]
    for q in range(m):
        r,ty=prog[q%len(prog)];T=q*4*b;ch=[r+z for z in ty]
        if st in('joie','lift','course'):
            for h in range(8):
                if h%2 or st=='course':
                    for z,n in enumerate(ch):p(note('uke',n+12,.4),T+h*b/2+z*.011,.17,-.35)
                p(shak(),T+h*b/2,.10 if h%2 else .05,.4)
            for h in(0,2):p(note('basse',r-12+(7 if h else 0),.7),T+h*b,.42);p(kick(),T+h*b,.5)
            for h in(1,3):p(clap(),T+h*b,.13,.1)
            for h,n in enumerate(mel[q%4]):
                if n is not None:p(note('marimba',60+n+(12 if st=='lift' else 0),.5),T+h*b/2,.26,.3)
        if st=='code':
            for h in range(16):p(note('celesta',ch[[0,1,2,1][h%4]]+24+(12 if h%8>3 else 0),.35),T+h*b/4,.10,np.sin(h)*.6)
            for h in range(4):p(note('basse',r-12,.5),T+h*b,.36);p(kick(),T+h*b,.42);p(shak(),T+h*b+b/2,.09)
            p(sum(note('nappe',n+12,4*b) for n in ch),T,.045)
        if st=='pizz':
            for h,n in enumerate([0,None,7,None,3,None,6,7]):
                if n is not None:p(note('pizz',r+n,.3),T+h*b/2,.36,-.2)
            for h in(1,3):p(note('pizz',ch[1]+12,.3),T+h*b,.2,.4);p(note('pizz',ch[2]+12,.3),T+h*b,.2,.4)
            p(kick(),T,.3)
        if st=='tendu':
            for h in range(16):p(note('basse',r-12+(1 if h%8>5 else 0),.2),T+h*b/4,.3)
            p(sum(note('nappe',n+12,4*b) for n in(r,r+3,r+6)),T,.07)
        if st=='curieux':
            for h,n in enumerate([0,7,12,16,14,12,7,None]):
                if n is not None:p(note('celesta',r+12+n,.7),T+h*b/2,.17,.3*np.sin(h*2))
            for h in(0,2):p(note('basse',r-12,.8),T+h*b,.34);p(kick(),T+h*b,.25)
            for h in(1,3):
                for n in ch:p(note('uke',n+12,.4),T+h*b,.13,-.4)
    e=int(d*SR);f=int(.12*SR);seg[e:]*=0;seg[e-f:e]*=np.linspace(1,0,f)[:,None];i=int(t0*SR);L=min(e,N-i);mu[i:i+L]+=seg[:L]
C,G,A,F,D,Em=(48,MAJ),(43,MAJ),(45,MIN),(41,MAJ),(38,MIN),(40,MIN);J=[C,A,F,G]
B={s['n']:s for s in M};a=lambda n,j:B[n]['t0']+B[n]['l'][j]['a'];z=lambda n,j:B[n]['t0']+B[n]['l'][j]['b'];t0=lambda n:B[n]['t0'];d=lambda n:B[n]['d']
musique(0,d('ville'),J,112,'joie')
u=a('code',2)-.1;r=a('code',4)-.25;musique(t0('code'),u-t0('code'),[A,F,C,G],116,'code');musique(u,r-u,[A],100,'tendu');musique(r,t0('serveurs')-r,[C,G],116,'code')
u=z('serveurs',0);r=a('serveurs',3)+1.1;musique(t0('serveurs'),u-t0('serveurs'),[F,C],112,'joie');musique(u,r-u,[D],104,'tendu');musique(r,t0('securite')-r,[C,G],116,'lift')
musique(t0('securite'),d('securite'),[(45,MIN),(45,MIN),(38,MIN),(40,MAJ)],116,'pizz')
u=a('bureau',3)-.1;musique(t0('bureau'),u-t0('bureau'),[A,Em],152,'course');musique(u,t0('pont')-u,[F,G,C,A],108,'joie')
u=a('pont',4)+.4;musique(t0('pont'),u-t0('pont'),[C,F,A,G],100,'curieux');musique(u,t0('labo')-u,[F,G],112,'lift')
musique(t0('labo'),d('labo'),[(45,MIN),(41,MAJ),(48,MAJ),(43,MAJ)],100,'curieux')
u=a('arrivee',2)-.6;musique(t0('arrivee'),u-t0('arrivee'),[C,F],112,'joie');r=a('arrivee',3)-.6;musique(r,TOT-1.9-r,J,112,'lift')
for i,n in enumerate([60,64,67,72,76,79,84]):pose(mu,note('marimba',n,1.2),TOT-1.85+i*.05,.3)
pose(mu,note('basse',36,1.6),TOT-1.85,.6)
# bruitages
def bal(f0,f1,dur,g=1,c=1.0):t=x(dur);f=f0*(f1/f0)**((t/dur)**c);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t*200)*np.minimum(1,(dur-t)*40)*g
def souffle(dur,lo=400,hi=3000):t=x(dur);return filt(rng.standard_normal(len(t)),[lo,hi],'band')*np.sin(np.pi*t/dur)**2
def boum(g=1):t=x(.35);return (np.sin(2*np.pi*(55*t+5*(1-np.exp(-t*30))))*np.exp(-t*12)+.3*filt(rng.standard_normal(len(t)),900)*np.exp(-t*30))*g
def ressort():t=x(.9);return np.sin(2*np.pi*(180*t+260*t*t)+7*np.sin(2*np.pi*24*t)*np.exp(-t*3))*np.exp(-t*3.5)
def eclat(b=84):o=np.zeros(int(1.2*SR));[o.__setitem__(slice(int(i*.055*SR),int(i*.055*SR)+len(note('celesta',b+n,.6))),o[int(i*.055*SR):int(i*.055*SR)+len(note('celesta',b+n,.6))]+note('celesta',b+n,.6)[:len(o[int(i*.055*SR):int(i*.055*SR)+len(note('celesta',b+n,.6))])]) for i,n in enumerate([0,4,7,12])];return o
clic=lambda:filt(rng.standard_normal(int(.018*SR)),[1500,7000],'band')*np.linspace(1,0,int(.018*SR))**2
croc=lambda:filt(rng.standard_normal(int(.09*SR)),[300,2500],'band')*np.exp(-x(.09)*35)
tap=lambda:filt(rng.standard_normal(int(.05*SR)),[120,900],'band')*np.exp(-x(.05)*70)
def e(t,s,g=.3,pan=0):pose(fx,s,t,g,pan)
def pas(t,t1,dt,g=.22,pan=0):
    while t<t1:e(t,tap(),g,pan);t+=dt
v='ville';pas(.1,1.9,.37,.5,-.4);e(a(v,1)+.25,croc(),.5,.4);e(a(v,1)+.45,bal(300,900,.35),.22,.3);e(a(v,1)+1.2,bal(500,250,.12),.25,.2);e(z(v,3)-1.3+.0,souffle(1.6),.12,.4)
v='code'
for i in range(5):e(t0(v)+.0+i*.16,bal(400+i*90,700+i*90,.1),.14,i*.15)
for q0,q1 in((a(v,0),z(v,0)-.2),(a(v,3)+.7,a(v,4)-.3)):
    t=q0
    while t<q1:e(t,clic(),.22,-.4);t+=rng.uniform(.07,.16)
for i in range(5):e(a(v,2)-1.0+i*.27,croc(),.55,.2)
tb=z(v,2)+.15;e(tb+.35,bal(1100,160,1.15,1,.8),.25,.2);e(tb+1.45,boum(),.35,.2)
e(z(v,3)-.3,bal(300,1200,.25),.2);e(z(v,3)+.38,boum(),.3);e(a(v,4)-.25,eclat(),.35,.2)
go=z(v,4)-.1;e(go+.75,bal(260,820,.5),.22,.2);e(go+1.6,boum(),.3,.4);e(go+1.7,eclat(88),.35,.3)
v='serveurs';f=z(v,0)-.5;e(f,croc(),.6,.2);e(f+.05,boum(),.5,.2);e(f+.1,souffle(1.8,1500,7000),.14,.2)
t=z(v,1)
while t<a(v,3)+.6:e(t,bal(720,540,.32)*.9+0,.09);t+=.7
b0=a(v,3)+.28;e(b0+.38,croc(),.8,-.4);e(b0+.42,boum(),.6,-.4);e(b0+.5,bal(90,420,.6),.25,.1);e(b0+.98,eclat(79),.45,.4)
v='securite';pas(t0(v)+.1,a(v,0)+1.4,.24,.4,-.4);e(z(v,0)-1.5,note('celesta',88,.3),.5,.4);e(z(v,0)-1.36,note('celesta',93,.4),.5,.4);e(z(v,0)-1.45,bal(1500,200,.3),.09,.4);pas(z(v,0)-.4,z(v,0)+1.1,.24,.4,.3)
pas(z(v,0)+.3,a(v,1),.24,.4,-.5);e(a(v,2)+0-.7,bal(700,200,.45),.2,-.3);e(z(v,2)-.35,tap(),.8,-.3);ej=a(v,3)+.38;e(ej-.12,croc(),.6);e(ej,ressort(),.45,-.3);e(ej+.1,bal(300,1700,.8),.13,-.3);e(ej+1.75,tap(),.7,-.3)
v='bureau'
for t in np.arange(t0(v),a(v,3)-.2,.55):e(t,(note('celesta',86,.12)+note('celesta',90,.12))*np.sign(np.sin(2*np.pi*22*x(.37)))[:len(note('celesta',86,.12))],.10,.5)
pas(a(v,3)-.3,a(v,3)+.3,.2,.4,-.3)
for i in range(3):e(a(v,3)+.7+i*.12,bal(350+i*80,700+i*80,.12),.2);e(a(v,3)+3.9+i*.45+.1,souffle(.4,600,4000),.22,(i-1)*.6);e(a(v,3)+4.5+i*.45,bal(600+i*120,900+i*120,.1),.22,(i-1)*.6);e(a(v,4)+i*.38,note('celesta',84+[0,4,7][i],.6),.55,(i-1)*.6)
for t in np.arange(a(v,4)+1.5,t0('pont')-.45,.115):e(t+rng.uniform(-.02,.02),clap(),.22,rng.uniform(-.7,.7))
v='pont';e(z(v,1)-.7,souffle(1.1,150,900),.2,.3)
for w in(.14,.42,.9):t=a(v,2)+(z(v,2)-a(v,2))*w;e(t-.05,boum(1.3),.55,w-.5);e(t,croc(),.3,w-.5)
pas(z(v,4)-.6,t0('labo')-.4,.24,.32,.1);e(z(v,4)+2.2,eclat(84),.3,.3)
v='labo'
for i in range(5):e(t0(v)+.2+i*.32+.33,boum(.8),.3,(i-2)*.3);e(t0(v)+.2+i*.32+.36,note('celesta',76+[0,2,4,7,9][i],.3),.3,(i-2)*.3)
pas(z(v,0)-.6,a(v,1)-.35,.24,.35,.4);e(a(v,1)-.45,bal(400,800,.12),.25,.3)
for t in(0,.12,.24):e(a(v,1)-.15+t,bal(900-t*2500,860-t*2500,.09),.15,.1)
t2=a(v,2)+1.6
for i in range(13):e(t2+i*.13+.27,tap(),1.0,-.2);e(t2+i*.13+.27,bal(180+i*22,150+i*22,.07),.2,-.2)
e(z(v,2)-1.9+.33,tap(),1.2,.2);e(z(v,2)-1.0,bal(420,280,.3),.18,.2)
for i in range(10):e(a(v,3)+.2+i*.3,bal([620,820,520,900][i%4],[620,820,520,900][i%4],.07),.08,np.sin(i*2)*.6)
v='arrivee';pas(t0(v)+.1,t0(v)+1.35,.23,.4,-.3);e(t0(v)+1.35,bal(300,1100,.7),.22);e(t0(v)+2.15,eclat(84),.5,.2);e(a(v,2)-.75,note('celesta',88,.4),.5,.3);e(a(v,2)-.6,note('celesta',95,.5),.5,.3);e(z(v,2)+.35,croc(),.8);e(z(v,2)+.35,eclat(91),.35)
for q in M[1:]:e(q['t0']-.35,souffle(.7,300,2500),.10)
# mixage : la musique s'efface sous les voix
rv=rng.standard_normal((int(.55*SR),2))*np.exp(-x(.55)*9)[:,None];rv=np.stack([filt(rv[:,i],4500) for i in(0,1)],1)*.012
env=np.sqrt(np.convolve(vo**2,np.ones(4410)/4410,'same'));g=1-.62*np.clip(np.convolve((env>.02).astype(float),np.hanning(13230)/np.hanning(13230).sum(),'same')*1.3,0,1)
def salle(b):return b+np.stack([fftconvolve(b[:,i],rv[:,i])[:N] for i in(0,1)],1)
v2=np.stack([vo,vo],1);out=v2*1.0+(v2*0+np.stack([fftconvolve(vo,rv[:,i])[:N] for i in(0,1)],1))*.35+salle(mu)*.34*g[:,None]+salle(fx)*.62*(.55+.45*g)[:,None]
out=out[:int(TOT*SR)];out=np.tanh(out*1.25)/np.tanh(1.25);out*=.93/abs(out).max();sf.write('son.wav',out,SR)
subprocess.run('ffmpeg -y -loglevel error -i son.wav -af loudnorm=I=-16:TP=-1.5 -ar 44100 -c:a aac -b:a 112k -movflags +faststart son.m4a',shell=True,check=True)
pas30=SR//30;v,zc='',''
for i in range(int(TOT*30)+2):
    w=vo[i*pas30:i*pas30+pas30*2]
    if len(w)<10:v+='0';zc+='0';continue
    r=np.sqrt((w**2).mean());c=(np.diff(np.sign(w))!=0).mean();v+=str(int(min(9,max(0,r-.012)*46)));zc+=str(int(min(9,c*45)) if r>.012 else 0)
json.dump({'v':v,'z':zc},open('levres.json','w'));print(TOT,len(v),v[60:160])

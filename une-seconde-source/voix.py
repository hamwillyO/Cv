# Narration d'« Une seconde » -> voix.npz + minutage.json. Dépend de ../film-3d-source/tts.py et du modèle Supertonic 3.
import sys,json,re,difflib,numpy as np
sys.path.insert(0,'.')
from tts import dire,ecoute
SR=44100;SID=int(sys.argv[1]) if len(sys.argv)>1 else 6
# plan, silence avant, silence après, [(texte, silence avant)]
S=[('ouverture',1.6,3.6,[("Un message arrive en moins d'une seconde.",0),("J'ai passé ma carrière dans cette seconde.",.35)]),
('code',.8,1.9,[("Au départ, il y a du code. Programmer, c'est prévoir ce que fera la machine quand tout va bien.",0),("Et surtout quand la connexion tombe, au pire moment.",.6)]),
('admin',.8,1.2,[("Le message traverse ensuite des machines que personne ne regarde.",0),("Administrateur, mon travail était qu'on continue à ne pas les regarder.",.35),("Tout équipement finit par lâcher. Ce qui compte, c'est ce qui prend le relais.",.6)]),
('securite',.8,1.5,[("Consultant en sécurité, je posais toujours la même question : qui a accès à quoi, et pourquoi ?",0),("Le danger vient rarement d'un génie en capuche. Plus souvent d'un compte oublié après un départ.",.6)]),
('responsable',.8,1.1,[("Responsable informatique, je réparais de moins en moins, et je décidais de plus en plus.",0),("Quand tout tombe en même temps, il faut choisir ce qui attend, et le dire à ceux qui attendent.",.6)]),
('projet',.8,1.2,[("Chef de projet, je fais avancer ensemble des gens qui n'ont pas le même calendrier.",0),("Une semaine de retard peut passer inaperçue. La même, au mauvais endroit, repousse tout.",.6)]),
('recherche',.8,1.0,[("Reste une question : ce message est-il honnête ?",0),("Pour mon mémoire, j'ai comparé cinq modèles qui cherchent les messages piégés.",.35),("Au Luxembourg, trois langues se croisent dans une même phrase. Et pour l'une d'elles, les exemples manquent.",.6)]),
('arrivee',1.5,6.0,[("Le message est arrivé. Moins d'une seconde.",0),("Si chacun a bien fait son travail, personne ne s'en rend compte.",.6)])]
norm=lambda t:re.sub(r'[^a-zàâçéèêëîïôûùü ]','',t.lower().replace("'",' ')).split()
def taille(a):
    e=np.convolve(np.abs(a),np.ones(441)/441,'same');i=np.where(e>.005)[0];return a[max(0,i[0]-900):i[-1]+4500]
# 120 battements par minute : chaque coupe tombe sur un temps (0,5 s), chaque séquence dure un nombre entier de mesures
cale=lambda v,pas=.5:np.ceil(v/pas-1e-6)*pas
COUPE={'code':[1],'admin':[2],'securite':[1],'responsable':[1],'projet':[1],'recherche':[1,2]}
P={};M=[];T0=0
for n,av,ap,L in S:
    t=av;out=[]
    for j,(x,g) in enumerate(L):
        best=None
        for e in range(4):
            a,sr=dire(x,SID,[1.1,1.07,1.12,1.05][e],24);a=taille(a);y=ecoute(a,sr);r=difflib.SequenceMatcher(None,norm(x),norm(y)).ratio()
            if best is None or r>best[0]+.02:best=(r,a,y)
            if r>.97:break
        r,a,y=best;a=np.tanh(a/np.sqrt((a**2)[np.abs(a)>.01].mean())*.13);t+=g;DD=len(a)/SR
        if j in COUPE.get(n,[]):t=cale(t-.35)+.35
        if (n,j)==('ouverture',1):t=cale(t+DD+.5)-DD-.5
        if (n,j)==('arrivee',0):t=cale(t)
        if (n,j)==('arrivee',1):t=cale(t+DD+.5)-DD-.5
        P[f'{n}{j}']=a;d=len(a)/SR;out.append({'x':x,'a':round(t,3),'b':round(t+d,3)});t+=d;print(f'{r:.2f} {d:.1f}s | {y}',flush=True)
    d=float(cale(t+ap,2));M.append({'n':n,'t0':round(T0,3),'d':d,'l':out});T0+=d
print('durée',T0);np.savez('voix.npz',**P);json.dump(M,open('minutage.json','w'),ensure_ascii=False,indent=1)

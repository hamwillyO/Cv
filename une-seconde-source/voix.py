# Narration d'« Une seconde » -> voix.npz + minutage.json. Dépend de ../film-3d-source/tts.py et du modèle Supertonic 3.
import sys,json,re,difflib,numpy as np
sys.path.insert(0,'.')
from tts import dire,ecoute
SR=44100;SID=int(sys.argv[1]) if len(sys.argv)>1 else 6
# plan, silence avant, silence après, [(texte, silence avant)]
S=[('ouverture',2.6,4.6,[("Un message arrive en moins d'une seconde.",0),("J'ai passé ma carrière dans cette seconde.",.9)]),
('code',1.6,2.0,[("Au départ, il y a du code. Programmer, c'est prévoir ce que fera la machine quand tout va bien.",0),("Et surtout quand la connexion tombe, au pire moment.",1.0)]),
('admin',1.5,1.9,[("Le message traverse ensuite des machines que personne ne regarde.",0),("Administrateur, mon travail était qu'on continue à ne pas les regarder.",.6),("Tout équipement finit par lâcher. Ce qui compte, c'est ce qui prend le relais.",1.1)]),
('securite',1.5,1.9,[("Consultant en sécurité, je posais toujours la même question : qui a accès à quoi, et pourquoi ?",0),("Le danger vient rarement d'un génie en capuche. Plus souvent d'un compte oublié après un départ.",1.1)]),
('responsable',1.5,1.9,[("Responsable informatique, je réparais de moins en moins, et je décidais de plus en plus.",0),("Quand tout tombe en même temps, il faut choisir ce qui attend, et le dire à ceux qui attendent.",1.1)]),
('projet',1.5,2.2,[("Chef de projet, je fais avancer ensemble des gens qui n'ont pas le même calendrier.",0),("Une semaine de retard peut passer inaperçue. La même, au mauvais endroit, repousse tout.",1.1)]),
('recherche',1.5,2.0,[("Reste une question : ce message est-il honnête ?",0),("Pour mon mémoire, j'ai comparé cinq modèles qui cherchent les messages piégés.",.7),("Au Luxembourg, trois langues se croisent dans une même phrase. Et pour l'une d'elles, les exemples manquent.",1.1)]),
('arrivee',2.4,7.0,[("Le message est arrivé. Moins d'une seconde.",0),("Si chacun a bien fait son travail, personne ne s'en rend compte.",1.0)])]
norm=lambda t:re.sub(r'[^a-zàâçéèêëîïôûùü ]','',t.lower().replace("'",' ')).split()
def taille(a):
    e=np.convolve(np.abs(a),np.ones(441)/441,'same');i=np.where(e>.005)[0];return a[max(0,i[0]-900):i[-1]+4500]
P={};M=[];T0=0
for n,av,ap,L in S:
    t=av;out=[]
    for j,(x,g) in enumerate(L):
        best=None
        for e in range(4):
            a,sr=dire(x,SID,[.97,.95,.99,.93][e],24);a=taille(a);y=ecoute(a,sr);r=difflib.SequenceMatcher(None,norm(x),norm(y)).ratio()
            if best is None or r>best[0]+.02:best=(r,a,y)
            if r>.97:break
        r,a,y=best;a=np.tanh(a/np.sqrt((a**2)[np.abs(a)>.01].mean())*.13);t+=g;P[f'{n}{j}']=a;d=len(a)/SR;out.append({'x':x,'a':round(t,3),'b':round(t+d,3)});t+=d;print(f'{r:.2f} {d:.1f}s | {y}',flush=True)
    d=round(t+ap,3);M.append({'n':n,'t0':round(T0,3),'d':d,'l':out});T0+=d
print('durée',T0);np.savez('voix.npz',**P);json.dump(M,open('minutage.json','w'),ensure_ascii=False,indent=1)

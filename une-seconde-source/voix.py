# Narration d'« Une seconde » -> voix.npz + minutage.json. Dépend de ../film-3d-source/tts.py et du modèle Supertonic 3.
import sys,json,re,difflib,numpy as np
sys.path.insert(0,'.')
from tts import dire,ecoute
SR=44100;SID=int(sys.argv[1]) if len(sys.argv)>1 else 6
# plan, silence avant, silence après, [(texte, silence avant)]
S=[('ouverture',1.6,3.6,[("J'envoie un message. Il arrive en moins d'une seconde.",0),("En chemin, il passe entre les mains de six métiers. Je les ai exercés. Suivons-le.",.35)]),
('code',.8,1.6,[("Tout commence par le bouton « Envoyer ». Ce qu'il doit faire, c'est le programmeur qui l'écrit.",0),("Il prévoit même le pire : si la connexion tombe, le message repart tout seul.",.5)]),
('admin',.8,1.2,[("Le message est parti. Il traverse maintenant des câbles, des routeurs, des serveurs.",0),("L'administrateur veille sur eux, jour et nuit.",.35),("Si l'un d'eux tombe en panne, un autre prend le relais, et le message continue sa route.",.5)]),
('securite',.8,1.5,[("En chemin, personne d'autre ne doit pouvoir le lire. C'est là qu'intervient le consultant en sécurité.",0),("Il contrôle qui a accès à quoi, et il ferme les comptes oubliés, comme celui d'une salariée déjà partie.",.5)]),
('responsable',.8,1.1,[("Et le jour où plus aucun message ne passe ? Tout le monde appelle en même temps.",0),("Le responsable informatique décide quoi réparer en premier, et il l'explique à ceux qui attendent.",.5)]),
('projet',.8,1.2,[("Un jour, il faut remplacer toute la messagerie. C'est le chef de projet qui réunit tout le monde.",0),("Il sait quel retard est sans conséquence, et lequel repousse toute la livraison.",.5)]),
('recherche',.8,1.0,[("Dernière question avant d'arriver : et si ce message était un piège ?",0),("Pour mon mémoire, j'ai comparé cinq modèles d'intelligence artificielle qui repèrent le phishing.",.35),("Le défi, au Luxembourg : trois langues dans une même phrase, et très peu d'exemples en luxembourgeois.",.5)]),
('arrivee',1.5,6.0,[("Le message est arrivé.",0),("Une seconde, six métiers. Je les ai exercés, et je sais les faire travailler ensemble.",.6)])]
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
            a,sr=dire(x.replace('« ','').replace(' »',''),SID,[1.1,1.07,1.12,1.05][e],24);a=taille(a);y=ecoute(a,sr);r=difflib.SequenceMatcher(None,norm(x),norm(y)).ratio()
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

# Dialogues -> voix.npz (une piste par réplique) + minutage.json
import sys,json,difflib,re,numpy as np
sys.path.insert(0,'.')
from tts import *
from scipy.signal import resample_poly
SR=44100
# (qui, sous-titre, silence avant, texte à prononcer si différent)
S=[
('ville',1.9,.9,[('A',"Salut ! Moi, c'est Ahmed.",0),('A',"Et lui, c'est Message.",.35),('E',"Bonjour ! Je dois aller à l'autre bout de la ville, et c'est urgent !",.5),('A',"Alors en route ! Dans l'informatique, j'ai fait presque tous les métiers.",.35)]),
('code',.9,1.3,[('A',"Programmeur, d'abord. J'écris des instructions, et la machine obéit.",0),('E',"J'avance, j'avance…",.3,"J'avance, j'avance, j'avance."),('E',"Attention ! Il manque un bout !",.5),('A',"Un bug ! Attends, je corrige la ligne.",1.7),('A',"Voilà. Tu peux réessayer !",1.2),('E',"Ça marche !",1.7)]),
('serveurs',.9,2.8,[('A',"Ensuite, administrateur. Je veille sur les serveurs, jour et nuit.",0),('E',"Euh… et celui-là, il fume. C'est normal ?",.7,"Et celui-là, il fume. C'est normal ?"),('A',"Pas du tout ! Heureusement, j'en ai prévu un deuxième.",.5),('A',"On bascule !",.7)]),
('securite',.9,2.6,[('A',"À la sécurité, je vérifie qui entre. Ton badge ? Parfait, tu peux passer.",0),('V',"Laissez-moi entrer ! Je suis le directeur, donnez-moi vos mots de passe !",1.7),('A',"Un vrai directeur ne demande jamais ça.",.7),('A',"Au revoir !",.6)]),
('bureau',.8,2.2,[('C',"L'imprimante est bloquée !",0),('D',"La messagerie ne marche plus !",.05),('F',"Et mon écran est tout noir !",.05),('A',"Du calme ! Je suis responsable informatique : je regarde qui est bloqué, et je décide de l'ordre.",.5,"Du calme ! Je suis responsable informatique. Je regarde qui est bloqué, et je décide de l'ordre."),('A',"Un, deux, trois. Au travail !",.4)]),
('pont',.9,3.4,[('E',"Je peux traverser ?",0),('A',"Pas encore ! Un chef de projet pose les blocs dans l'ordre.",.3),('A',"Le besoin. Le code. Et surtout, les tests !",.4),('E',"Et maintenant ?",.9),('A',"Maintenant, oui. Vas-y !",.3)]),
('labo',.9,1.6,[('A',"Pour mon mémoire, j'ai appris à cinq machines à repérer les messages pièges.",0),('R',"« Moien » ? Je ne connais pas ce mot.",1.0,"Moyenne ? Je ne connais pas ce mot."),('A',"C'est du luxembourgeois. Elles ont des tonnes d'exemples en anglais, mais presque rien dans cette langue.",.4),('A',"Laquelle s'en sort le mieux ? C'était toute la question.",.6)]),
('arrivee',2.6,5.0,[('E',"Ça y est, je suis arrivé !",0),('A',"Alors, c'était quoi, ce message urgent ?",.5),('E',"On mange ensemble à midi ?",1.1,"On mange ensemble, à midi ?"),('A',"Tout ça pour ça ! Bon… ça valait quand même le voyage.",.9,"Tout ça pour ça ! Bon, ça valait quand même le voyage.")]),
]
# voix, vitesse, rapport de hauteur
V={'A':(5,1.0,1.0),'E':(1,.84,1.24),'V':(6,1.0,.95),'C':(8,1.02,1.06),'D':(2,1.03,1.0),'F':(9,1.1,1.1),'R':(4,1.0,1.0)}
norm=lambda t:re.sub(r'[^a-zàâçéèêëîïôûùü ]','',t.lower().replace("'",' ')).split()
def taille(a):
    e=np.convolve(np.abs(a),np.ones(441)/441,'same');i=np.where(e>.005)[0];return a[max(0,i[0]-900):i[-1]+3500]
P={};M=[];T0=0
for n,av,ap,L in S:
    t=av;out=[]
    for j,l in enumerate(L):
        q,st,gap=l[:3];txt=l[3] if len(l)>3 else st;sid,sp,h=V[q];best=None
        for essai in range(3):
            a,sr=dire(txt,sid,sp*[1,.97,1.03,.94][essai],20)
            if q=='R':
                m1,_=dire('Moien?',sid,.8,20,'de');m2,_=dire('Je ne connais pas ce mot.',sid,sp,20);a=np.concatenate([taille(m1),np.zeros(9000,np.float32),taille(m2)])
            if h!=1:a=resample_poly(a,100,int(round(100*h))).astype(np.float32)
            a=taille(a);e=ecoute(a,sr);r=difflib.SequenceMatcher(None,norm(txt),norm(e)).ratio()
            if best is None or r>best[0]+.02:best=(r,a,e)
            if r>.97:break
        r,a,e=best
        if q=='R':
            k=np.arange(len(a))/SR;a=(.55*a+.45*a*np.sign(np.sin(2*np.pi*70*k))).astype(np.float32);a+=.35*np.pad(a,(700,0))[:len(a)]
        a=a/np.sqrt((a**2)[np.abs(a)>.01].mean())*.13;a=np.tanh(a*1.1)
        t+=gap;P[f'{n}{j}']=a;d=len(a)/SR;out.append({'q':q,'x':st,'a':round(t,3),'b':round(t+d,3)});t+=d
        print(f'{r:.2f} {q} {d:.2f}s | {txt} | {e}',flush=True)
    d=round(t+ap,3);M.append({'n':n,'t0':round(T0,3),'d':d,'l':out});T0+=d
print('total',T0)
np.savez('voix.npz',**P);json.dump(M,open('minutage.json','w'),ensure_ascii=False,indent=1)

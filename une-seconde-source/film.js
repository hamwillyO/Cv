const $=i=>document.getElementById(i),S=FILM.minutage,tot=S.at(-1).t0+S.at(-1).d,{sin,cos,min,max,PI,abs,floor}=Math;
const W=1600,H=900,PAPIER='#e9e5da',ENCRE='#14232b',GRIS='#8a949a',ROUGE='#d8432a',c=$('c'),x=c.getContext('2d');
const k=(t,...a)=>{if(t<=a[0])return a[1];for(let i=2;i<a.length;i+=2)if(t<a[i]){const u=(t-a[i-2])/(a[i]-a[i-2]),s=u*u*(3-2*u);return a[i-1]+(a[i+1]-a[i-1])*s}return a.at(-1)};
const dans=(t,a,b)=>t>=a&&t<b;
const txt=(s,X,Y,px,o={})=>{x.font=`${o.w||500} ${px}px ${o.mono?'"Plex"':'"Archivo V"'},sans-serif`;x.textAlign=o.al||'left';x.textBaseline='alphabetic';x.fillStyle=o.c||ENCRE;x.globalAlpha=o.a??1;x.fillText(s,X,Y);x.globalAlpha=1};
const larg=(s,px,w=500,mono)=>{x.font=`${w} ${px}px ${mono?'"Plex"':'"Archivo V"'},sans-serif`;return x.measureText(s).width};
const trait=(p,col,w,u=1,dash)=>{let L=[0];for(let i=1;i<p.length;i++)L.push(L[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));const D=L.at(-1)*max(0,min(1,u));x.beginPath();x.moveTo(...p[0]);let q=p[0];for(let i=1;i<p.length;i++){if(L[i]<=D){x.lineTo(...p[i]);q=p[i]}else{const f=(D-L[i-1])/(L[i]-L[i-1]);if(f>0){q=[p[i-1][0]+(p[i][0]-p[i-1][0])*f,p[i-1][1]+(p[i][1]-p[i-1][1])*f];x.lineTo(...q)}break}}x.strokeStyle=col;x.lineWidth=w;x.lineCap='round';x.lineJoin='round';x.setLineDash(dash||[]);x.stroke();x.setLineDash([]);return q};
const halo=(X,Y,r,a,col='255,150,90')=>{const g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(1,`rgba(${col},0)`);x.globalCompositeOperation='lighter';x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r);x.globalCompositeOperation='source-over'};
const papier=()=>{x.fillStyle=PAPIER;x.fillRect(0,0,W,H)};
const rr=(X,Y,w,h,r,col,st,lw=4)=>{x.beginPath();x.roundRect(X,Y,w,h,r);if(col){x.fillStyle=col;x.fill()}if(st){x.strokeStyle=st;x.lineWidth=lw;x.stroke()}};
/* ---- grain et vignettage ---- */
const gr=document.createElement('canvas');gr.width=gr.height=256;{const g=gr.getContext('2d'),d=g.createImageData(256,256);for(let i=0;i<d.data.length;i+=4){const v=Math.random()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0)}
const grain=(t,a)=>{const n=floor(t*12);x.globalAlpha=a;x.globalCompositeOperation='overlay';x.save();x.translate(-(n*97%256),-(n*57%256));x.fillStyle=x.createPattern(gr,'repeat');x.fillRect(0,0,W+256,H+256);x.restore();x.globalAlpha=1;x.globalCompositeOperation='source-over'};
/* ---- images ---- */
const IM={};for(const n in FILM.images){const o=IM[n]={};for(const q in FILM.images[n]){const i=new Image;i.src=FILM.images[n][q];o[q]=i}}
function tableau(n,t,d,m,titre){const u=min(1,max(0,t/d)),z=m.z[0]+(m.z[1]-m.z[0])*u,X=m.x[0]+(m.x[1]-m.x[0])*u,Y=m.y[0]+(m.y[1]-m.y[0])*u,o=IM[n];
  const pose=(i,p,dy=0)=>{const q=1+(z-1)*p;x.drawImage(i,W/2-W/2*q+X*p,H/2-H/2*q+Y*p+dy,W*q,H*q)};
  const pos=(a,b)=>[W/2+(a-W/2)*z+X,H/2+(b-H/2)*z+Y];
  if(o?.fond){pose(o.fond,1);m.vie?.(t,d,pos,z);pose(o.sujet,m.p||1.25,sin(t*1.5)*.8)}
  else if(o?.seule){pose(o.seule,1);m.vie?.(t,d,pos,z)}
  else{const g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,'#14242f');g.addColorStop(1,'#31485a');x.fillStyle=g;x.fillRect(0,0,W,H);txt('Image à venir',W/2,H/2,44,{al:'center',c:'#9fb2bf',w:450})}
  m.plus?.(t,d,pos);
  const v=x.createRadialGradient(W/2,H*.45,H*.45,W/2,H/2,W*.68);v.addColorStop(0,'rgba(6,12,18,0)');v.addColorStop(1,'rgba(6,12,18,.5)');x.fillStyle=v;x.fillRect(0,0,W,H);grain(t,.07);m.texte?.(t,d);
  if(titre){const a=k(t,.25,0,.6,1,d-.6,1,d-.2,0),g=x.createLinearGradient(0,H-360,0,H);g.addColorStop(0,'rgba(6,12,18,0)');g.addColorStop(1,`rgba(6,12,18,${.78*a})`);x.fillStyle=g;x.fillRect(0,H-360,W,360);const dx=k(t,.25,-60,.7,0);txt(titre,80+dx,H-132,88,{w:650,c:'#fff',a});txt(m.role,82,H-66,48,{w:500,c:'#fff',a:a*k(t,.6,0,1,1)})}}
const M=(z0,z1,x0=0,x1=0,y0=0,y1=0,p)=>({z:[z0,z1],x:[x0,x1],y:[y0,y1],p});
/* ---- planches ---- */
const P={
message(t){papier();const s="Bien arrivé. Je t'appelle tout à l'heure.",n=floor(max(0,t-.2)*30),en=t>2,w=larg(s,60,500)+110,X=(W-w)/2,dy=k(t,1.9,0,2.2,-70),Y=390+dy;
  rr(X,Y,w,136,en?68:20,en?ENCRE:'#fffdf8',en?null:ENCRE);txt(s.slice(0,n),X+55,Y+89,60,{c:en?'#fff':ENCRE});if(!en&&t%.9<.5)x.fillStyle=ROUGE,x.fillRect(X+62+larg(s.slice(0,n),60),Y+36,4,66);
  if(t<2.15){const b=dans(t,1.8,2)?6:0,a=k(t,2,1,2.15,0);x.globalAlpha=a;rr(W/2-150+b,590+b,300-2*b,96-2*b,48,ROUGE);txt('Envoyer',W/2,653,48,{al:'center',c:'#fff',w:600,a})}
  if(en){const q=trait([[X+w,Y+68],[W+60,Y+68]],ROUGE,9,k(t,2.05,0,2.5,1))}},
code(t,d){papier();const l=['def envoyer(message, essais=3):','    for n in range(essais):','        try:','            return serveur.poster(message)','        except ConnexionPerdue:','            attendre(0.05 * 2 ** n)','    raise EchecEnvoi(message)'],px=47,y0=132,h=82,T=(t-.3),seq=[[0,0],[.35,1],[.6,2],[.85,3],[1.5,4],[1.9,5],[2.9,1],[3.1,2],[3.3,3]];let i=-1;for(const q of seq)if(T>=q[0])i=q[1];
  const ech=T>=1.35&&T<2.9,ok=T>=3.9;if(i>=0){x.fillStyle=i>=4?'#f3cfc6':ok?'#cfe0d2':'#d6d6cc';x.fillRect(0,y0+i*h-54,W,h-4)}
  l.forEach((s,j)=>{txt(s,110,y0+j*h,px,{mono:1,w:i===j?500:400,c:i===j?(j>=4&&j<6?'#a82a14':ENCRE):'#4d5c64'})});
  const Y=800;[['Essai 1',1.35,'connexion perdue','#a82a14'],['Attente',1.9,'50 ms','#4d5c64'],['Essai 2',3.1,T>3.9?'remis':'en cours','#1d6b45']].forEach(([a,s,b,co],j)=>{if(T<s)return;const X=110+j*480,o=k(T,s,0,s+.25,1);x.fillStyle=ENCRE;x.globalAlpha=o;x.fillRect(X,Y-86,420,4);x.globalAlpha=1;txt(a,X,Y-26,42,{w:600,a:o});txt(b,X,Y+30,42,{c:co,a:o})})},
reseau(t,d){papier();const N={dep:[150,450,'Téléphone'],sw:[500,450,'Commutateur'],ra:[860,230,'Routeur A'],rb:[860,670,'Routeur B'],s:[1230,450,'Serveur'],},E=[['dep','sw'],['sw','ra'],['sw','rb'],['ra','s'],['rb','s']],hs=t>1.75,p=q=>q.map(a=>N[a].slice(0,2));
  E.forEach(e=>{const m=hs&&e.includes('ra');trait(p(e),m?'#cfcabd':'#a9b0b0',6,1,m?[4,18]:null)});trait([N.s.slice(0,2),[W+40,450]],'#a9b0b0',6);
  if(!hs){const q=trait([...p(['dep','sw','ra','s']),[W+40,450]],ROUGE,12,k(t,.2,0,1.6,.56))}else{const a=k(t,1.75,.56,2.35,.245);if(t<2.5)trait([...p(['dep','sw','ra','s']),[W+40,450]],ROUGE,12,a);else trait([...p(['dep','sw','rb','s']),[W+40,450]],ROUGE,12,k(t,2.5,.245,3.9,1))}
  for(const n in N){const[X,Y,s]=N[n],m=hs&&n==='ra';x.beginPath();x.arc(X,Y,m?34:30,0,7);x.fillStyle=m?PAPIER:ENCRE;x.fill();if(m){x.strokeStyle='#a82a14';x.lineWidth=6;x.stroke();x.beginPath();x.moveTo(X-14,Y-14);x.lineTo(X+14,Y+14);x.moveTo(X+14,Y-14);x.lineTo(X-14,Y+14);x.stroke()}const bas=n==='rb'||n==='dep'||n==='s';txt(s,n==='sw'?X-105:n==='s'?X+110:X,bas?Y+92:Y-60,46,{al:'center',w:600,c:m?'#a82a14':ENCRE});if(m)txt('hors service',X,Y+92,42,{al:'center',c:'#a82a14'});if(n==='rb'&&t>2.5)txt('prend le relais',X,Y+146,42,{al:'center',c:'#4d5c64',a:k(t,2.5,0,2.9,1)})}},
acces(t,d){papier();const R=[['Comptabilité','hier','Factures'],['Support','ce matin','Postes'],['Partenaire','lundi','Zone de dépôt'],['Ancienne salariée','cette nuit','Tous les dossiers']],X=[110,720,1060],f=d-2.1;txt('Compte',X[0],150,42,{c:'#5d6b72'});txt('Dernier usage',X[1],150,42,{c:'#5d6b72'});txt('Accès',X[2],150,42,{c:'#5d6b72'});
  x.fillStyle=ENCRE;x.fillRect(110,182,1380,4);R.forEach((r,i)=>{const a=k(t,.2+i*.28,0,.55+i*.28,1),Y=282+i*132,al=i===3&&t>2.7,fe=i===3&&t>f;if(al&&!fe){x.fillStyle='#f3cfc6';x.fillRect(70,Y-82,1460*k(t,2.7,0,3.1,1),124)}x.fillStyle='#bdb8aa';x.globalAlpha=a;x.fillRect(110,Y+46,1380,2);x.globalAlpha=1;r.forEach((s,j)=>txt(s,X[j],Y,54,{a:fe?.38:a,w:j?450:600,c:al&&!fe?'#a82a14':ENCRE}));if(fe){x.strokeStyle=ROUGE;const u=k(t,f,0,f+.35,1);trait([[100,Y-18],[1500,Y-18]],ROUGE,7,u)}});if(t>f+.3)txt('Compte fermé',110,836,54,{w:650,c:ROUGE,a:k(t,f+.3,0,f+.6,1)})},
priorites(t,d){papier();const X0=250,Y0=770,X1=1500,Y1=90;trait([[X0,Y0],[X1,Y0]],ENCRE,5,k(t,0,0,.6,1));trait([[X0,Y0],[X0,Y1]],ENCRE,5,k(t,0,0,.6,1));txt('Urgence',X1,Y0+72,46,{al:'right',w:600});x.save();x.translate(X0-50,Y1);x.rotate(-PI/2);txt('Personnes bloquées',0,0,46,{al:'right',w:600});x.restore();
  const Q=[['Messagerie',1030,210,1],['Guichet fermé',1270,370,2],['Imprimante',640,560,3],['Nouveau poste',400,690,4]];Q.forEach(([s,X,Y,n],i)=>{const t0=.5+i*.35,a=k(t,t0,0,t0+.3,1);if(!a)return;const o=2.6+(n-1)*.55,c2=t>o;x.globalAlpha=a;x.beginPath();x.arc(X,Y-(1-a)*40,c2?42:20,0,7);x.fillStyle=c2?(n<3?ROUGE:ENCRE):ENCRE;x.fill();x.globalAlpha=1;if(c2)txt(n+'',X,Y+18,50,{al:'center',c:'#fff',w:650});txt(s,X+(n===2?0:64),n===2?Y+104:Y+16,46,{w:600,a,al:n===2?'center':'left'})})},
planning(t,d){papier();const R=[['Besoins',0,2,1],['Cahier des charges',2,2,1],['Développement',4,4,1],['Reprise des données',4,2,0],['Tests',8,2,1],['Mise en service',10,1,1]],a=k(t,.9,0,1.5,1),b=k(t,3.7,0,4.3,1),X=w=>610+w*72,fin=11+b;
  for(let w=0;w<=12;w++){x.fillStyle=w===11?ENCRE:'#cfcabd';x.fillRect(X(w)-1,104,w===11?4:2,636)}
  R.forEach(([s,w,l,cr],i)=>{const Y=112+i*104,dec=i>=4?b:0;txt(s,80,Y+48,48,{w:600});rr(X(w+dec),Y,l*72,66,6,cr?ENCRE:GRIS);const r=i===3?a:i===2?b:0;if(r>.02)rr(X(w+l),Y,r*72,66,6,ROUGE)});
  if(b>.02){x.fillStyle=ROUGE;x.fillRect(X(fin)-2,104,6,636)}
  if(t<3.5)txt('+ 1 semaine, sans effet sur la livraison',80,838,50,{w:550,a:k(t,1.3,0,1.7,1,3.2,1,3.5,0)});else txt('+ 1 semaine, et toute la suite recule',80,838,50,{w:600,c:ROUGE,a:k(t,4.1,0,4.5,1)})},
modeles(t,d){papier();[['Régression logistique','pèse chaque mot'],['SVM','trace une frontière'],['Forêt aléatoire','fait voter des arbres'],['RoBERTa','lit le contexte, en anglais'],['XLM-RoBERTa','lit le contexte, en cent langues']].forEach(([s,q],i)=>{const a=k(t,.25+i*.5,0,.6+i*.5,1),Y=190+i*142;txt(s,110,Y,62,{w:650,a});txt(q,800+(1-a)*24,Y,50,{w:450,c:'#4d5c64',a});x.globalAlpha=a;x.fillStyle='#bdb8aa';x.fillRect(110,Y+46,1380,2);x.globalAlpha=1})},
langues(t,d){papier();const C={lb:ROUGE,fr:'#1f5f8b',de:'#8a6a12'},m=[['Moien,','lb'],['votre','fr'],['Konto','de'],['ass','lb'],['bloqué.','fr'],['Klickt','lb'],['hei.','lb']],px=72;let w=m.reduce((s,q)=>s+larg(q[0],px,600)+26,-26),X=(W-w)/2;m.forEach(([s,l],i)=>{const q=larg(s,px,600);txt(s,X,240,px,{w:600,a:k(t,.1+i*.14,0,.35+i*.14,1)});x.fillStyle=C[l];x.fillRect(X,262,q*k(t,1.2+i*.12,0,1.5+i*.12,1),12);X+=q+26});
  const a=k(t,3.0,0,3.4,1);txt("Textes disponibles pour l'entraînement",150,452,48,{w:500,c:'#4d5c64',a});[['Français','fr',1],['Allemand','de',.96],['Luxembourgeois','lb',.012]].forEach(([s,l,v],i)=>{const Y=545+i*112;txt(s,150,Y,56,{w:600,a});x.fillStyle=C[l];x.fillRect(640,Y-46,810*v*k(t,3.3+i*.2,0,4.2+i*.2,1),60)})},
fin(t,d){x.fillStyle='#0d1820';x.fillRect(0,0,W,H);const a=k(t,.5,0,1.2,1);txt('Ahmed',110,330,170,{w:700,c:'#fff',a});['Programmeur','Administrateur systèmes et réseaux','Consultant en sécurité','Responsable informatique','Chef de projet',"Chercheur, le temps d'un mémoire"].forEach((s,i)=>txt(s,110,440+i*80,54,{w:450,c:'#c9d3d8',a:k(t,1+i*.22,0,1.5+i*.22,1)}));trait([[1490,0],[1490,H]],ROUGE,9,k(t,.2,0,1.6,1));grain(t,.05)}};
/* ---- montage : [début, dessin] par séquence ---- */
const l=n=>S.find(s=>s.n===n).l,coupe=(n,i)=>l(n)[i].a-.35;
const quai=M(1.03,1.13,10,-22,0,16,1.3);quai.plus=(t,d)=>{halo(150,330,520,.16+.02*sin(t*.8),'255,190,120');const e=.16+.05*sin(t*2.2);halo(822,432,80,e,'255,226,180');
  const a=k(t,.5,0,1,1,d-.8,1,d-.3,0);const g=x.createRadialGradient(1230,300,60,1230,300,720);g.addColorStop(0,`rgba(10,20,30,${.62*a})`);g.addColorStop(1,'rgba(10,20,30,0)');x.fillStyle=g;x.fillRect(400,0,1200,900);};quai.texte=(t,d)=>{const a=k(t,.5,0,1,1,d-.8,1,d-.3,0);txt('Une seconde',870,330,108,{w:700,c:'#fff',a});txt("Six métiers de l'informatique",874,400,48,{w:500,c:'#fff',a})};
const LEDS=@@LEDS@@,poussiere=(t,x0,x1,y0,y1,n=34)=>{x.fillStyle='#fff3da';for(let i=0;i<n;i++){const a=(i*.618)%1,b=(i*.381+.13)%1,X=x0+((a+t*.006*(1+b))%1)*(x1-x0),Y=y0+((b+sin(t*.3+i)*.02+t*.004)%1)*(y1-y0);x.globalAlpha=.10+.16*(.5+.5*sin(t*.9+i*2));x.beginPath();x.arc(X,Y,1.4+a*1.8,0,7);x.fill()}x.globalAlpha=1};
const code=M(1.02,1.12,10,-22,0,0,1.16),admin=M(1,1.17,0,0,0,8,1.3),secu=M(1.1,1.08,44,-44,0,0,1.45),resp=M(1.03,1.13,14,-20,0,12,1.35),proj=M(1.0,1.14,0,0,0,-6),rech=M(1.02,1.09,10,-10,0,0,1.14),arr=M(1.1,1.02,-16,4,0,0,1.15);
code.vie=(t,d,pos,z)=>{for(const[a,b]of[[872,1082],[1172,1472]]){const[p,q]=pos(a,0),[r]=pos(b,0),[,s]=pos(0,352);x.save();x.beginPath();x.rect(p,0,r-p,s);x.clip();x.strokeStyle='#cfe2ee';x.lineWidth=1.6;for(let i=0;i<46;i++){const f=(i*.618+t*(1.1+i%5*.16))%1,X=p+((i*.377)%1)*(r-p),Y=f*(s+90)-60;x.globalAlpha=.10+.16*((i*.71)%1);x.beginPath();x.moveTo(X,Y);x.lineTo(X-5,Y+34+i%4*10);x.stroke()}x.restore();x.globalAlpha=1}halo(...pos(786,318),330,.13+.012*sin(t*1.7)+.008*sin(t*7),'255,190,110');halo(...pos(950,470),360,.07+.02*sin(t*2.3)*sin(t*.9),'150,210,230');halo(...pos(1280,490),340,.06+.02*sin(t*1.9+2),'160,205,235')};
admin.vie=(t,d,pos,z)=>{LEDS.forEach(([a,b,r,c],i)=>{const v=sin(t*(2.2+i%7*.9)+i*2.4);if(v>.1)halo(...pos(a,b),r*5*z,.55*v,c)});halo(...pos(798,330),420,.05+.02*sin(t*.8),'190,225,235')};
secu.vie=(t,d,pos)=>{halo(...pos(1330,170),760,.10+.02*sin(t*.6),'255,205,140');poussiere(t,700,1500,120,720)};
resp.vie=(t,d,pos)=>{halo(...pos(1420,330),760,.11+.02*sin(t*.5),'255,190,110');poussiere(t,500,1500,120,700)};
proj.vie=(t,d,pos)=>{halo(...pos(420,300),700,.07+.02*sin(t*.5),'255,220,160');poussiere(t,250,1350,120,520,26)};
rech.vie=(t,d,pos)=>{halo(...pos(1000,310),420,.15+.014*sin(t*1.6)+.008*sin(t*6.4),'255,200,120');halo(...pos(1250,590),200,.06+.01*sin(t*2),'190,215,240');poussiere(t,820,1200,300,620,16)};
const TA=l('arrivee')[0].a;arr.vie=(t,d,pos)=>{halo(...pos(1265,95),420,.10+.01*sin(t*1.5),'255,195,110');for(let i=0;i<5;i++){const f=(t*.16+i/5)%1;halo(...pos(700+sin(f*7+i)*14,690-f*130),26+f*34,.11*sin(f*PI),'235,235,240')}};
arr.plus=(t,d,pos)=>{const[X,Y]=pos(806,492);if(dans(t,TA-.75,TA+.5))x.globalAlpha=k(t,TA,1,TA+.45,0),trait([[-20,Y],[X,Y]],ROUGE,9,k(t,TA-.75,0,TA,1)),x.globalAlpha=1;halo(X+14,Y-6,150,t<TA?.05:.16+.45*Math.exp(-(t-TA)*2.4),'255,232,200')};
arr.texte=(t,d)=>{const a=k(t,TA+.15,0,TA+.55,1,d-.5,1,d-.1,0);if(!a)return;const w=larg("Bien arrivé. Je t'appelle",52,500)+84;x.globalAlpha=a;rr(90,110-(1-a)*16,w,176,34,ENCRE);txt("Bien arrivé. Je t'appelle",132,182-(1-a)*16,52,{c:'#fff',a});txt("tout à l'heure.",132,248-(1-a)*16,52,{c:'#fff',a})};
/* le message traverse chaque décor : trajet, moment, puis petite bulle au bout du trait */
function voyage(t,pos,p,t0,t1,o={}){const q=p.map(a=>pos(...a)),u=o.pause?k(t,t0,0,o.pause[0],o.u,o.pause[1],o.u,t1,1):k(t,t0,0,t1,1);if(t<t0)return;x.shadowColor='rgba(6,12,18,.55)';x.shadowBlur=10*c.width/W;const[X,Y]=trait(q,ROUGE,8,u);x.shadowBlur=0;if(X<-40||X>W+40)return;
  rr(X-46,Y-32,92,58,16,'#fff');x.beginPath();x.moveTo(X-22,Y+24);x.lineTo(X-26,Y+44);x.lineTo(X+2,Y+24);x.fillStyle='#fff';x.fill();x.fillStyle=ENCRE;x.fillRect(X-28,Y-17,56,7);x.fillRect(X-28,Y-1,36,7);
  if(o.bloque&&u>=1){const a=k(t,t1,0,t1+.25,1),b=54+20*(1-a);x.globalAlpha=a;x.beginPath();x.arc(X+72,Y-4,b*.5,0,7);x.fillStyle=ROUGE;x.fill();x.strokeStyle='#fff';x.lineWidth=7;x.beginPath();x.moveTo(X+62,Y-14);x.lineTo(X+82,Y+6);x.moveTo(X+82,Y-14);x.lineTo(X+62,Y+6);x.stroke();x.globalAlpha=1}}
const dos=(m,f)=>{const v=m.vie;m.vie=(t,d,pos,z)=>{v(t,d,pos,z);f(t,d,pos)}};
code.plus=(t,d,pos)=>voyage(t,pos,[[1195,742],[1195,470],[1680,470]],1.1,3.0,{pause:[1.7,2.1],u:.36});
dos(admin,(t,d,pos)=>voyage(t,pos,[[-60,575],[610,400],[990,400],[1680,575]],.5,4.6));
dos(secu,(t,d,pos)=>voyage(t,pos,[[-60,470],[1120,470],[1720,470]],.5,4.2,{pause:[2,3.1],u:.64}));
dos(resp,(t,d,pos)=>voyage(t,pos,[[-60,205],[800,205]],.5,1.7,{bloque:1}));
proj.plus=(t,d,pos)=>voyage(t,pos,[[985,960],[985,800],[800,655]],.5,1.9);
rech.plus=(t,d,pos)=>voyage(t,pos,[[815,-60],[815,445],[930,560]],.4,1.5);
code.role="écrit ce que fait le bouton « Envoyer »";admin.role='garde la route ouverte';secu.role='empêche les autres de le lire';resp.role='agit quand plus rien ne passe';proj.role='remplace la messagerie sans tout bloquer';rech.role="vérifie que ce n'est pas un piège";
const PLANS={ouverture:[[0,(t,d)=>tableau('ouverture',t,d,quai)],[l('ouverture')[1].b+.5,P.message]],
 code:[[0,(t,d)=>tableau('code',t,d,code,'Programmeur')],[coupe('code',1),P.code]],
 admin:[[0,(t,d)=>tableau('admin',t,d,admin,'Administrateur')],[coupe('admin',2),P.reseau]],
 securite:[[0,(t,d)=>tableau('securite',t,d,secu,'Consultant en sécurité')],[coupe('securite',1),P.acces]],
 responsable:[[0,(t,d)=>tableau('responsable',t,d,resp,'Responsable informatique')],[coupe('responsable',1),P.priorites]],
 projet:[[0,(t,d)=>tableau('projet',t,d,proj,'Chef de projet')],[coupe('projet',1),P.planning]],
 recherche:[[0,(t,d)=>tableau('recherche',t,d,rech,'Chercheur')],[coupe('recherche',1),P.modeles],[coupe('recherche',2),P.langues]],
 arrivee:[[0,(t,d)=>tableau('arrivee',t,d,arr)],[l('arrivee')[1].b+.5,P.fin]]};
const NOMS={ouverture:'Ouverture',code:'Programmeur',admin:'Administrateur',securite:'Sécurité',responsable:'Responsable',projet:'Chef de projet',recherche:'Recherche',arrivee:'Arrivée'};
const ENVOI=l('ouverture')[1].b+.5+2,RECU=S.at(-1).t0+l('arrivee')[0].a,compte=T=>T<ENVOI?0:min(1,(T-ENVOI)/(RECU-ENVOI))*.84;
let T0=0,joue=false,cur=-1;
function image(T){let i=S.findIndex(s=>T<s.t0+s.d);if(i<0)i=S.length-1;const s=S[i],t=T-s.t0,p=PLANS[s.n];let j=p.length-1;while(t<p[j][0])j--;const a=p[j][0],b=p[j+1]?.[0]??s.d;
  x.setTransform(c.width/W,0,0,c.height/H,0,0);p[j][1](t-a,b-a);
  {const q=min(...S.slice(1).map(s=>abs(T-s.t0))),n=S.slice(1).find(s=>abs(T-s.t0)===q);if(q<.24){const u=(T-n.t0+.24)/.48,e=u*u*(3-2*u),L=W*1.25,X=-L+e*(W+L);x.fillStyle=ROUGE;x.beginPath();x.moveTo(X,0);x.lineTo(X+L,0);x.lineTo(X+L-120,H);x.lineTo(X-120,H);x.fill()}}
  const clair=j>0&&!(s.n==='arrivee'),aa=s.n==='arrivee'&&j?0:k(T,ENVOI,0,ENVOI+.3,1);if(aa){if(!clair){x.shadowColor='rgba(6,12,18,.9)';x.shadowBlur=14*c.width/W}txt(compte(T).toFixed(3).replace('.',',')+' s',W-60,s.n==='langues'?70:78,44,{mono:1,al:'right',c:clair?'#4d5c64':'#fff',a:aa});x.shadowBlur=0}
  if(i===0&&t<1){x.fillStyle=`rgba(8,14,20,${1-t})`;x.fillRect(0,0,W,H)}if(i===S.length-1&&t>s.d-.8){x.fillStyle=`rgba(8,14,20,${k(t,s.d-.8,0,s.d-.05,1)})`;x.fillRect(0,0,W,H)}
  if(i!==cur){cur=i;document.querySelectorAll('#ch button').forEach((e,n)=>e.setAttribute('aria-current',n===i))}
  const st=s.l.find(q=>t>=q.a-.05&&t<q.b+.4),y=st?st.x:'';if($('st').dataset.x!==y){$('st').dataset.x=y;$('st').textContent=y.replace(/ ([?!:;])/g,'\u00a0$1')}$('r').value=T}
function taille(){const b=c.parentElement.getBoundingClientRect(),w=min(1920,Math.round(b.width*min(3,devicePixelRatio||1)));c.width=w;c.height=Math.round(w*9/16);neuf?affiche():joue||image(T0)}
let neuf=true;const affiche=()=>{image(3.2);$('st').textContent='Moins de deux minutes, avec le son.';$('st').dataset.x='~';$('r').value=0};
const au=$('son');try{const o=atob(au.src.split(',')[1]),t=new Uint8Array(o.length);for(let i=0;i<o.length;i++)t[i]=o.charCodeAt(i);au.src=URL.createObjectURL(new Blob([t],{type:'audio/mp4'}))}catch(e){console.warn(e)}
let av=0,fini=false;function boucle(h){if(!joue)return;const dt=min(.1,(h-av)/1000);av=h;T0+=dt;if(!au.paused&&au.readyState>2){const e=au.currentTime-T0;T0+=abs(e)>.25?e:e*.1}if(T0>=tot-.04){T0=tot-1.2;image(T0);pause();$('pp').textContent='Revoir';fini=true;return}image(T0);requestAnimationFrame(boucle)}
function pause(){joue=false;au.pause();$('pp').textContent='Lecture'}
function lire(){neuf=false;if(fini){T0=0;fini=false}joue=true;$('go').hidden=true;$('pp').textContent='Pause';au.currentTime=T0;au.play().catch(()=>{});av=performance.now();requestAnimationFrame(boucle)}
function aller(T){neuf=false;fini=false;T0=max(0,min(tot-.05,T));au.currentTime=T0;$('go').hidden=true;image(T0)}
$('r').max=tot;$('ch').innerHTML=S.map(s=>`<button class="b">${NOMS[s.n]}</button>`).join('');[...$('ch').children].forEach((b,i)=>b.onclick=()=>{aller(S[i].t0);if(!joue)lire();$('film').scrollIntoView({block:'start'})});
$('go').onclick=lire;$('pp').onclick=c.onclick=()=>joue?pause():lire();$('r').oninput=e=>aller(+e.target.value);$('mu').onclick=()=>{au.muted=!au.muted;$('mu').textContent=au.muted?'Remettre le son':'Couper le son'};
if(document.fullscreenEnabled)$('fs').onclick=()=>document.fullscreenElement?document.exitFullscreen():$('film').requestFullscreen();else $('fs').hidden=true;
document.addEventListener('visibilitychange',()=>{if(document.hidden&&joue)pause()});
document.addEventListener('keydown',e=>{if(/BUTTON|INPUT|^A$/.test(e.target.tagName))return;if(e.key===' '){e.preventDefault();joue?pause():lire()}if(e.key==='ArrowRight')aller(S[min(S.length-1,cur+1)].t0);if(e.key==='ArrowLeft')aller(S[max(0,cur-1)].t0)});
const pret=Promise.all([...Object.values(IM).flatMap(o=>Object.values(o).map(i=>i.decode().catch(()=>{}))),document.fonts.load('600 40px "Archivo V"'),document.fonts.load('400 40px "Plex"'),document.fonts.load('500 40px "Plex"')]).then(()=>{taille();addEventListener('resize',taille);window.PRET=1});

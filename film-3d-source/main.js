import {THREE,k,brancheVoix,toile,max,min,sin} from './moteur.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import decors from './scenes.js';
const S=window.FILM.minutage,ENV=window.FILM.levres,$=i=>document.getElementById(i),tot=S.at(-1).t0+S.at(-1).d;
let R,scene,cam,sun,hemi,ctx={pt:[]},D,cur=-1,T0=0,joue=false;
/* lèvres : volume et brillance du son, 30 valeurs par seconde */
const val=(s,i)=>(s.charCodeAt(max(0,min(s.length-1,i)))-48)/9;let T_im=0,qui='';
brancheVoix(q=>{if(q!==qui)return[0,0];const f=T_im*30,i=f|0,u=f-i;return[val(ENV.v,i)*(1-u)+val(ENV.v,i+1)*u,val(ENV.z,i)*(1-u)+val(ENV.z,i+1)*u]});
export function init(){
  R=new THREE.WebGLRenderer({canvas:$('c'),antialias:true,powerPreference:'high-performance'});R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.NeutralToneMapping;R.toneMappingExposure=1.02;
  scene=new THREE.Scene();cam=new THREE.PerspectiveCamera(38,16/9,.1,120);const pm=new THREE.PMREMGenerator(R);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;scene.environmentIntensity=.32;
  sun=new THREE.DirectionalLight('#fff',2);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;sun.shadow.radius=5;const c=sun.shadow.camera;c.left=c.bottom=-9;c.right=c.top=9;c.near=1;c.far=40;scene.add(sun,sun.target);
  hemi=new THREE.HemisphereLight('#fff','#888',1);scene.add(hemi);for(let i=0;i<2;i++){const p=new THREE.PointLight('#fff',0,14,1.6);scene.add(p);ctx.pt.push(p)}scene.fog=new THREE.Fog('#fff',10,50);
  D=decors(S);S.forEach(s=>{const d=D[s.n];d.g=new THREE.Group();scene.add(d.g);d.pre?.(d.g);d.maj=d.f(d.g,ctx);d.k=d.cam(s.l);d.bg=toile(4,256,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,d.fond[0]);g.addColorStop(.72,d.fond[1]);x.fillStyle=g;x.fillRect(0,0,w,h)});d.g.visible=false});
  taille();addEventListener('resize',taille);
}
let ech=1;function taille(){const b=$('c').parentElement.getBoundingClientRect();R.setPixelRatio(min(devicePixelRatio||1,2)*ech);R.setSize(b.width,b.height,false);cam.aspect=b.width/b.height;cam.updateProjectionMatrix();if(!joue)neuf?affiche():image(T0)}
let neuf=true;
function affiche(){image(S[0].l[1].b+.25);cam.position.set(-.75,1.75,6.4);cam.lookAt(-.45,1.45,0);R.render(scene,cam);$('titre').style.opacity=1;$('st').textContent='Deux minutes et quart, avec le son.';$('st').dataset.x='~';$('r').value=0}
export function image(T){
  T_im=T;let i=S.findIndex(s=>T<s.t0+s.d);if(i<0)i=S.length-1;const s=S[i],d=D[s.n],t=T-s.t0;
  if(i!==cur){S.forEach((x,j)=>D[x.n].g.visible=j===i);cur=i;scene.background=d.bg;scene.fog.color.set(d.brume[0]);scene.fog.near=d.brume[1];scene.fog.far=d.brume[2];sun.color.set(d.sol[0]);sun.intensity=d.sol[1];hemi.color.set(d.ciel[0]);hemi.groundColor.set(d.ciel[1]);hemi.intensity=d.ciel[2];ctx.pt.forEach((p,j)=>{const q=d.pts?.[j];p.intensity=q?q[1]:0;if(q){p.color.set(q[0]);p.position.set(...q[2])}});document.querySelectorAll('#ch button').forEach((b,j)=>b.setAttribute('aria-current',j===i))}
  const li=s.l.find(l=>t>=l.a-.03&&t<l.b+.05);qui=li?li.q:'';d.maj(t);
  const K=d.k;let a=0;while(a<K.length-1&&t>=K[a+1][0])a++;const A=K[a],B=K[min(a+1,K.length-1)],w=B[0]>A[0]?min(1,max(0,(t-A[0])/(B[0]-A[0]))):0,u=w*w*(3-2*w),v=[1,2,3,4,5,6].map(j=>A[j]+(B[j]-A[j])*u);
  cam.position.set(v[0]+sin(T*.7)*.03,v[1]+sin(T*.9+1)*.025,v[2]);cam.lookAt(v[3],v[4],v[5]);sun.target.position.set(v[3],0,0);sun.position.set(v[3]+d.sol[2][0]*1.4,d.sol[2][1]*1.4,d.sol[2][2]*1.4);
  const st=s.l.find(l=>t>=l.a-.05&&t<l.b+.45);const x=st?(st.q==='A'?'':'')+st.x:'';if($('st').dataset.x!==x){$('st').dataset.x=x;$('st').textContent=x.replace(/ ([?!:;»])/g,'\u00a0$1').replace(/« /g,'«\u00a0')}
  const dern=i===S.length-1,ir=dern?k(t,0,0,.55,1,s.d-.5,1,s.d,0):k(t,0,i?0:1,.55,1,s.d-.45,1,s.d,0);$('iris').style.opacity=ir<.999?1:0;$('iris').style.setProperty('--r',(ir*75)+'%');
  const ti=$('titre');ti.style.opacity=i?0:k(t,.15,0,.45,1,1.45,1,1.8,0);$('fin').style.opacity=dern?k(t,s.l[3].b+1.9,0,s.l[3].b+2.3,1):0;
  if($('r')!==document.activeElement||joue)$('r').value=T;R.render(scene,cam)}
/* ---------- lecteur calé sur la bande-son ---------- */
const au=$('son');
/* Safari se déplace mal dans un son intégré à la page : on le convertit en Blob */
try{const o=atob(au.src.split(',')[1]),t=new Uint8Array(o.length);for(let i=0;i<o.length;i++)t[i]=o.charCodeAt(i);au.src=URL.createObjectURL(new Blob([t],{type:'audio/mp4'}))}catch(e){console.warn(e)}
let av=0,lent=0;
function boucle(h){if(!joue)return;const dt=min(.1,(h-av)/1000);av=h;T0+=dt;if(!au.paused&&au.readyState>2){const e=au.currentTime-T0;T0+=Math.abs(e)>.25?e:e*.1}
  if(T0>=tot-.03){T0=tot-1.2;image(T0);pause();$('pp').textContent='Revoir';fini=true;return}
  image(T0);lent=dt>.045?lent+1:max(0,lent-1);if(lent>45&&ech>.5){ech*=.75;lent=0;taille()}requestAnimationFrame(boucle)}
let fini=false;
function pause(){joue=false;au.pause();$('pp').textContent='Lecture'}
function lire(){neuf=false;if(fini){T0=0;fini=false}joue=true;$('go').hidden=true;$('pp').textContent='Pause';au.currentTime=T0;au.play().catch(()=>{});av=performance.now();requestAnimationFrame(boucle)}
function aller(T){neuf=false;T0=max(0,min(tot-.05,T));fini=false;au.currentTime=T0;$('go').hidden=true;image(T0)}
export function lecteur(){
  $('r').max=tot;$('ch').innerHTML=S.map(s=>`<button class="b">${D[s.n].nom}</button>`).join('');[...$('ch').children].forEach((b,i)=>b.onclick=()=>{aller(S[i].t0);if(!joue)lire();$('film').scrollIntoView({block:'start'})});
  $('go').onclick=lire;$('pp').onclick=$('c').onclick=()=>joue?pause():lire();$('r').oninput=e=>aller(+e.target.value);
  $('mu').onclick=()=>{au.muted=!au.muted;$('mu').textContent=au.muted?'Remettre le son':'Couper le son'};
  if(document.fullscreenEnabled)$('fs').onclick=()=>document.fullscreenElement?document.exitFullscreen():$('film').requestFullscreen();else $('fs').hidden=true;
  document.addEventListener('visibilitychange',()=>{if(document.hidden&&joue)pause()});
  document.addEventListener('keydown',e=>{if(/BUTTON|INPUT|^A$/.test(e.target.tagName))return;if(e.key===' '){e.preventDefault();joue?pause():lire()}if(e.key==='ArrowRight')aller(S[min(S.length-1,cur+1)].t0);if(e.key==='ArrowLeft')aller(S[max(0,cur-1)].t0)});
}
try{init();lecteur();affiche();
  setTimeout(()=>S.forEach(s=>{const g=D[s.n].g,v=g.visible;g.visible=true;R.compile(scene,cam);g.visible=v}),300);
}catch(e){console.error(e);$('go').hidden=true;$('st').textContent="Ce navigateur n'affiche pas la 3D. Essayez avec Chrome, Edge ou Safari à jour."}
Object.assign(window,{image,FILM_TOT:tot,FILM_S:S,FILM_D:D});

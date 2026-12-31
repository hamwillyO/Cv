import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
export {THREE};
export const {sin,cos,abs,PI,min,max,floor}=Math;
export const V3=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
export const k=(t,...a)=>{if(t<=a[0])return a[1];for(let i=2;i<a.length;i+=2)if(t<a[i]){const u=(t-a[i-2])/(a[i]-a[i-2]),s=u*u*(3-2*u);return a[i-1]+(a[i+1]-a[i-1])*s}return a.at(-1)};
export const pop=(t,t0,d=.5)=>{const u=max(0,min(1,(t-t0)/d));return u<=0?0:1+2.7*(u-1)**3+1.7*(u-1)**2};
export const dans=(t,a,b)=>t>=a&&t<b;
export const chute=u=>{u=max(0,min(1,u));return u<.55?(u/.55)**2:1-.14*sin((u-.55)/.45*PI)};
const cache={};
export const mat=(c,r=.62,o={})=>{const cle=c+r+JSON.stringify(o);return cache[cle]??=new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:0,...o})};
export const lum=(c,i=1.6)=>new THREE.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i,roughness:.4});
export const M=(p,geo,m,x=0,y=0,z=0,o=1)=>{const e=new THREE.Mesh(geo,typeof m==='string'?mat(m):m);e.position.set(x,y,z);e.castShadow=e.receiveShadow=!!o;p.add(e);return e};
export const Gr=(p,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g};
export const boite=(w,h,d,r=.08)=>new RoundedBoxGeometry(w,h,d,4,min(r,w/2.01,h/2.01,d/2.01));
export const sph=(r,a=28,b=20)=>new THREE.SphereGeometry(r,a,b);
export const cyl=(a,b,h,s=28)=>new THREE.CylinderGeometry(a,b,h,s);
export const cap=(r,h)=>new THREE.CapsuleGeometry(r,h,8,16);
const POLICE='"Avenir Next","Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif';
export function toile(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');f(x,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;t.dessine=g=>{x.clearRect(0,0,w,h);g(x,w,h);t.needsUpdate=true};return t}
export const texte=(x,s,cx,cy,px,c='#12303a',al='center')=>{x.font=`800 ${px}px ${POLICE}`;x.fillStyle=c;x.textAlign=al;x.textBaseline='middle';x.fillText(s,cx,cy)};
export const plan=(p,w,h,tex,x=0,y=0,z=0,o={})=>{const e=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:tex,transparent:true,toneMapped:false,...o}));e.position.set(x,y,z);p.add(e);return e};
export const bulle=(p,s,w=2.2,px=88)=>{const t=toile(w*200,240,(x,W,H)=>{x.fillStyle='#fff';x.beginPath();x.roundRect(6,6,W-12,170,60);x.fill();x.beginPath();x.moveTo(W/2-40,170);x.lineTo(W/2-10,232);x.lineTo(W/2+30,170);x.fill();texte(x,s,W/2,96,px)});return plan(p,w,1.2,t)};

/* Membre souple : un tube dont la courbe est recalculée à chaque image */
export class Tuyau extends THREE.Mesh{
  constructor(p,m,n=14,r=12){const g=new THREE.BufferGeometry(),c=(n+1)*(r+1);g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(c*3),3));g.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(c*3),3));
    const ix=[];for(let i=0;i<n;i++)for(let j=0;j<r;j++){const a=i*(r+1)+j,b=a+r+1;ix.push(a,a+1,b,b,a+1,b+1)}g.setIndex(ix);super(g,typeof m==='string'?mat(m):m);this.n=n;this.r=r;this.castShadow=this.receiveShadow=true;this.frustumCulled=false;p.add(this)}
  trace(a,c,b,r0,r1){const P=this.geometry.attributes.position.array,N=this.geometry.attributes.normal.array;let nx,ny,nz,o=0;
    for(let i=0;i<=this.n;i++){const u=i/this.n,v=1-u,q0=v*v,q1=2*u*v,q2=u*u,px=a.x*q0+c.x*q1+b.x*q2,py=a.y*q0+c.y*q1+b.y*q2,pz=a.z*q0+c.z*q1+b.z*q2;
      let tx=v*(c.x-a.x)+u*(b.x-c.x),ty=v*(c.y-a.y)+u*(b.y-c.y),tz=v*(c.z-a.z)+u*(b.z-c.z),l=Math.hypot(tx,ty,tz)||1;tx/=l;ty/=l;tz/=l;
      if(!i){if(abs(tz)<.8){nx=0;ny=0;nz=1}else{nx=1;ny=0;nz=0}}
      const d=nx*tx+ny*ty+nz*tz;nx-=d*tx;ny-=d*ty;nz-=d*tz;l=Math.hypot(nx,ny,nz)||1;nx/=l;ny/=l;nz/=l;
      const bx=ty*nz-tz*ny,by=tz*nx-tx*nz,bz=tx*ny-ty*nx,R=r0+(r1-r0)*u;
      for(let j=0;j<=this.r;j++){const g=j/this.r*2*PI,C=cos(g),S=sin(g),X=nx*C+bx*S,Y=ny*C+by*S,Z=nz*C+bz*S;P[o]=px+X*R;P[o+1]=py+Y*R;P[o+2]=pz+Z*R;N[o]=X;N[o+1]=Y;N[o+2]=Z;o+=3}}
    this.geometry.attributes.position.needsUpdate=this.geometry.attributes.normal.needsUpdate=true}
}
/* Bouche : une grille plaquée sur le visage */
class Bouche{
  constructor(p,surf){this.s=surf;this.n=20;this.m=6;const f=(c,z)=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array((this.n+1)*(this.m+1)*3),3));const ix=[];for(let i=0;i<this.n;i++)for(let j=0;j<this.m;j++){const a=i*(this.m+1)+j,b=a+this.m+1;ix.push(a,b,a+1,b,b+1,a+1)}g.setIndex(ix);const e=new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide}));e.frustumCulled=false;e.z=z;p.add(e);return e};
    this.fond=f('#4a1015',.006);this.dents=f('#fffdf6',.012);this.langue=f('#e0606a',.011)}
  set(w,o,h){const T=(e,v0,v1,marge)=>{const P=e.geometry.attributes.position.array;let q=0;for(let i=0;i<=this.n;i++){const u=(i/this.n*2-1)*marge,x=u*w/2,ee=Math.sqrt(max(0,1-u*u)),yc=h*w*.42*(u*u-.4),yh=yc+ee*(.014+o*.10),yb=yc-ee*(.014+o*.30);for(let j=0;j<=this.m;j++){const v=v0+(v1-v0)*j/this.m,y=yh+(yb-yh)*v;P[q++]=x;P[q++]=y;P[q++]=this.s(x,y)+e.z}}e.geometry.attributes.position.needsUpdate=true};
    T(this.fond,0,1,1);const v=o>.18;this.dents.visible=this.langue.visible=v;if(v){T(this.dents,.05,.24,.8);T(this.langue,.62,.95,.6)}}
}
const blanc=mat('#ffffff',.18),noir=mat('#140d0b',.15),eclat=new THREE.MeshBasicMaterial({color:'#fff'});
function oeil(p,x,y,z,r,peau,iris='#5a3318',ou=-.62){const g=Gr(p,x,y,z),b=Gr(g);M(b,sph(r),blanc,0,0,0,0);const c=(R,th,m)=>{const e=M(b,new THREE.SphereGeometry(R,24,10,0,2*PI,0,th),m,0,0,0,0);e.rotation.x=PI/2};c(r*1.012,.62,mat(iris,.25));c(r*1.024,.38,noir);
  const e=M(g,sph(r*.17,10,8),eclat,r*.3,r*.42,r*.9,0);const lid=M(g,new THREE.SphereGeometry(r*1.09,24,12,0,2*PI,0,PI/2),peau,0,0,0,0);
  return(rx,ry,ferme)=>{b.rotation.set(-ry*.5,rx*.55,0);lid.rotation.x=ou+ferme*(1.45-ou)}}
const Y=V3(0,1,0),_q=new THREE.Quaternion(),_a=V3(),_b=V3(),_c=V3(),_d=V3();
function main(p,m,s=1){const g=Gr(p);g.scale.setScalar(s);const e=M(g,sph(.1),m,0,.05,0);e.scale.set(1,1.05,.7);[-.055,0,.055].forEach((x,i)=>{const d=M(g,cap(.032,.07),m,x*1.15,.15+(i===1?.015:0),0);d.rotation.z=-x*3});const po=M(g,cap(.032,.05),m,.095,.06,.02);po.rotation.z=-.9;return g}

/* ---------- Un personnage humain, pieds en y=0, 2,75 de haut ---------- */
export function humain(p,o={}){
  o={peau:'#c98a5b',cheveux:'#1d1411',haut:'#e4572e',bas:'#2b4468',chauss:'#f5f2ea',tenue:'',g:0,q:'A',coupe:'',...o};
  const g=Gr(p),c=Gr(g),peau=mat(o.peau,.5),haut=mat(o.haut,.8),bas=mat(o.bas,.85),chv=mat(o.cheveux,.55);
  const buste=Gr(c),prof=[[.02,.8],[.3,.82],[.345,.9],[.35,1.1],[.365,1.32],[.36,1.48],[.3,1.62],[.19,1.71],[.13,1.76],[.12,1.8]].map(a=>new THREE.Vector2(...a));
  const tr=M(buste,new THREE.LatheGeometry(prof,36),haut);tr.scale.z=.78;M(buste,cyl(.12,.13,.24),peau,0,1.8,0);
  const col=M(buste,new THREE.TorusGeometry(.14,.035,10,28),mat(o.tenue==='labo'?'#4aa3c7':o.col||'#ffc21a',.8),0,1.765,0);col.rotation.x=PI/2;
  if(o.tenue==='labo'){const t=M(buste,cyl(.36,.43,.55,36),haut,0,.72,0);t.scale.z=.8;[1.35,1.1,.85].forEach(y=>M(buste,sph(.022,8,6),mat('#33505a'),0,y,.3,0));M(buste,boite(.15,.13,.02,.01),mat('#e3ecec'),.17,1.32,.262)}
  if(o.tenue==='cravate'){const t=M(buste,boite(.11,.5,.03,.02),mat('#c23427',.5),0,1.42,.275);t.rotation.x=-.05;M(buste,boite(.13,.1,.06,.03),mat('#a02a1f',.5),0,1.69,.17)}
  if(o.tenue==='gilet'){[-.2,.2].forEach(x=>{const e=M(buste,boite(.08,.72,.6,.03),mat('#f7f36b',.5,{emissive:'#6b6500',emissiveIntensity:.4}),x,1.24,0)});const e=M(buste,new THREE.TorusGeometry(.352,.045,8,36),mat('#f7f36b',.5,{emissive:'#6b6500',emissiveIntensity:.4}),0,1.08,0);e.rotation.x=PI/2;e.scale.set(1,.8,1)}
  if(o.tenue==='outils'){const e=M(buste,new THREE.TorusGeometry(.345,.05,8,36),mat('#6b4020'),0,.93,0);e.rotation.x=PI/2;e.scale.set(1,.8,1.2);M(buste,boite(.14,.2,.1),mat('#8a5528'),.26,.83,.2);const t=M(buste,cap(.03,.16),mat('#ffc21a'),.27,.98,.21)}
  if(o.tenue==='garde'){const e=M(buste,cyl(.085,.085,.02,6),mat('#ffc21a',.25,{metalness:.5}),.16,1.45,.27);e.rotation.x=PI/2}
  const tete=Gr(buste,0,1.88,0),T=Gr(tete,0,.42,0),cr=M(T,sph(.52,40,30),peau);cr.scale.set(1,1.04,.95);
  const jo=mat('#e2805f',.7,{transparent:true,opacity:.28});[-1,1].forEach(s=>{const e=M(T,sph(.13),peau,s*.51,-.02,0);e.scale.set(.5,1,.75);const j=M(T,sph(.1,16,10),jo,s*.3,-.17,.375,0);j.scale.z=.35});
  const nez=M(T,sph(.085),peau,0,-.05,.5);nez.scale.set(1,.9,1);
  if(o.coupe!=='chauve'){const h=M(T,new THREE.SphereGeometry(.548,36,20,0,2*PI,0,1.5),chv);h.scale.set(1.02,1.05,.98);h.rotation.x=-.52;
    if(o.coupe==='long'){const e=M(T,sph(.5),chv,0,-.22,-.17);e.scale.set(1.12,1.2,.75)}
    else if(!['outils','garde','gilet'].includes(o.tenue))[[-.3,.33,.3,.16],[-.14,.42,.35,.18],[.04,.46,.35,.2],[.22,.4,.32,.18],[.35,.29,.25,.14]].forEach(([x,y,z,r])=>{const e=M(T,sph(r,18,14),chv,x,y,z);e.scale.set(1.15,.75,.9);e.rotation.z=-.35})}
  const y1=oeil(T,-.175,.07,.385,.135,peau),y2=oeil(T,.175,.07,.385,.135,peau),s1=M(T,cap(.024,.14),chv,-.18,.27,.48,0),s2=M(T,cap(.024,.14),chv,.18,.27,.48,0);
  const bg=Gr(T,0,-.27,0),bo=new Bouche(bg,(x,y)=>{y-=.27;return .494*Math.sqrt(max(0,1-(x/.52)**2-(y/.541)**2))});
  if(o.tenue==='code'){const a=M(T,new THREE.TorusGeometry(.6,.045,10,36,PI),mat('#22333a',.4),0,.03,0);[-1,1].forEach(s=>{const e=M(T,cyl(.17,.17,.14),mat('#ffc21a',.4),s*.6,0,0);e.rotation.z=PI/2})}
  if(o.tenue==='outils'||o.tenue==='garde'){const m=mat(o.tenue==='garde'?'#1f3f63':'#ffc21a',.7),e=M(T,new THREE.SphereGeometry(.585,36,16,0,2*PI,0,PI/2),m,0,.16,-.02);e.scale.set(1,.9,1);const v=M(T,cyl(.42,.42,.045,32),o.tenue==='garde'?mat('#10202e',.3):m,0,.19,.36);v.scale.set(1,1,.85);v.rotation.x=.12;if(o.tenue==='garde')M(T,sph(.06),mat('#ffc21a',.25,{metalness:.5}),0,.42,.52)}
  if(o.tenue==='gilet'){const m=mat('#fdfdfa',.35),e=M(T,new THREE.SphereGeometry(.61,36,16,0,2*PI,0,PI/2),m,0,.17,-.02);M(T,cyl(.72,.72,.05,36),m,0,.19,.02);const v=M(T,new THREE.TorusGeometry(.6,.055,10,32,PI),mat('#ffc21a',.4),0,.17,-.02);v.rotation.y=PI/2}
  if(o.tenue==='labo'||o.lunettes){const m=mat('#1b2529',.3);[-1,1].forEach(s=>{M(T,new THREE.TorusGeometry(.165,.02,10,32),m,s*.18,.07,.51,0);const b=M(T,cap(.014,.42),m,s*.45,.09,.27,0);b.rotation.set(PI/2,0,s*.42)});const b=M(T,cap(.016,.04),m,0,.09,.53,0);b.rotation.z=PI/2}
  const bras=[new Tuyau(buste,haut),new Tuyau(buste,haut)],mains=[main(buste,peau),main(buste,peau)];mains[0].scale.x=-1;
  const jam=[new Tuyau(c,bas),new Tuyau(c,bas)];M(c,sph(.31),bas,0,.88,0).scale.set(1,.5,.78);
  const pieds=[0,1].map(()=>{const f=Gr(c);const e=M(f,sph(.15),mat(o.chauss,.5),0,.02,.07);e.scale.set(.95,.8,1.65);const s=M(f,boite(.27,.07,.48,.03),mat('#23343a'),0,-.065,.07);return f});
  const dernier={};
  return{g,tete:T,buste,dernier,pose(t,q={}){
    q={x:0,y:0,z:0,ry:0,s:1,marche:0,ph:t*8.5,L:null,R:null,regard:[0,0],t:[0,0,0],h:.7,sourcil:0,fache:0,penche:0,ouvre:0,parle:1,...q};
    const [amp,cl]=q.parle?voix(o.q):[0,0],m=q.marche,ph=q.ph,rb=m?abs(sin(ph))*.07*m:sin(t*2.2+o.g*2)*.012;
    g.position.set(q.x,q.y,q.z);g.rotation.y=q.ry;g.scale.setScalar(q.s);const sq=q.sq||0;c.scale.set(1-sq*.35,1+sq,1-sq*.35);
    buste.position.y=rb;buste.rotation.set(q.penche+m*.08,m*sin(ph)*.1,sin(t*1.3+o.g)*.012+(q.hanche||0));
    const dt=[q.t[0]+(amp*.09)*sin(t*7)+sin(t*.9+o.g)*.02,q.t[1]+sin(t*.7+o.g*3)*.04,q.t[2]+amp*.07*sin(t*4.3)];T.rotation.set(...dt);tete.scale.y=1+amp*.03;
    const f=(t*1.0+o.g*1.7)%3.7,bl=f<.16?sin(f/.16*PI):(f>1.9&&f<2.03?sin((f-1.9)/.13*PI):0),fe=max(bl,q.ferme||0);y1(q.regard[0],q.regard[1],fe);y2(q.regard[0],q.regard[1],fe);
    const so=.045*q.sourcil+amp*.03;s1.position.y=.28+so;s2.position.y=.28+so;s1.rotation.z=PI/2+.12+q.sourcil*.1-q.fache*.45;s2.rotation.z=-PI/2-.12-q.sourcil*.1+q.fache*.45;
    bo.set(.3+cl*.07-amp*.05,max(amp*.85,q.ouvre),q.h);
    [-1,1].forEach((s,i)=>{const S=_a.set(s*.3,1.55,0),w=sin(ph)*s;let H=i?q.R:q.L;H=H&&!(m&&!q.tient)?_b.set(...H):_b.set(s*(.47-.02*m),.88+m*abs(w)*.12,.06-w*.42*m*-1+ (m?0:sin(t*1.7+i+o.g)*.015));
      const L=S.distanceTo(H),pli=Math.sqrt(max(0,.98*.98-L*L))*.62;_c.copy(S).add(H).multiplyScalar(.5);_c.x+=s*pli*.75;_c.z-=pli*.55;_c.y-=pli*.35;bras[i].trace(S,_c,H,.125,.082);
      _d.copy(H).sub(_c).normalize();mains[i].position.copy(H);mains[i].quaternion.setFromUnitVectors(Y,_d);
      const fz=sin(ph)*s*-.42*m,fy=max(0,cos(ph)*s*-1)*.22*m,F=_b.set(s*.17,.17+fy,fz),h=_a.set(s*.15,.92+rb,0);_c.copy(h).add(F).multiplyScalar(.5);_c.z+=.05+fy*1.1;jam[i].trace(h,_c,F,.15,.105);pieds[i].position.set(s*.175,.1+fy,fz);pieds[i].rotation.x=fy*1.4*(fz<0?1:-.4)});
  }}}

/* ---------- Une enveloppe sur pattes, 1,15 de haut ---------- */
export function enveloppe(p,o={}){
  o={corps:'#fffaf0',rabat:'#ffdc8a',membre:'#ffc21a',mal:0,q:'E',g:0,...o};
  const g=Gr(p),c=Gr(g),cm=mat(o.corps,.7),mm=mat(o.membre,.55);const b=M(c,boite(1.02,.72,.24,.07),cm,0,.7,0);
  const sh=new THREE.Shape();sh.moveTo(-.46,0);sh.lineTo(.46,0);sh.quadraticCurveTo(.05,-.33,0,-.34);sh.quadraticCurveTo(-.05,-.33,-.46,0);
  const r=M(c,new THREE.ExtrudeGeometry(sh,{depth:.02,bevelEnabled:true,bevelSize:.02,bevelThickness:.015,bevelSegments:3}),mat(o.rabat,.65),0,1.02,.115);
  const peau=mat(o.rabat,.65),y1=oeil(c,-.17,.8,.13,.135,peau,o.mal?'#a32020':'#2d6f8a',o.mal?-.6:-.95),y2=oeil(c,.17,.8,.13,.135,peau,o.mal?'#a32020':'#2d6f8a',o.mal?-.6:-.95);
  const bg=Gr(c,0,.52,0),bo=new Bouche(bg,()=>.122);
  let mous,chap,sc;if(o.mal){const n=mat('#1c1420',.6);sc=[-1,1].map(s=>{const e=M(c,cap(.035,.2),n,s*.18,.98,.25);e.rotation.z=PI/2+s*.45;return e});mous=Gr(c,0,.57,.2);[-1,1].forEach(s=>{const e=M(mous,cap(.05,.17),n,s*.12,0,0);e.rotation.z=PI/2-s*.35;const f=M(mous,cap(.028,.09),n,s*.25,.015,0);f.rotation.z=-s*.7});chap=Gr(c,0,1.08,0);M(chap,cyl(.46,.46,.05),mat('#2b2030'));M(chap,cyl(.26,.3,.34),mat('#2b2030'),0,.18,0);M(chap,cyl(.305,.31,.08),mat('#c23427'),0,.07,0)}
  const bras=[new Tuyau(c,mm,10,10),new Tuyau(c,mm,10,10)],ma=[0,1].map(()=>main(c,mm,.75)),jam=[new Tuyau(c,mm,8,10),new Tuyau(c,mm,8,10)],pi=[0,1].map(()=>{const f=Gr(c),e=M(f,sph(.1),mat(o.mal?'#1c1420':'#e4572e',.45),0,.0,.04);e.scale.set(1,.75,1.5);return f});ma[0].scale.x=-.75;
  return{g,c,mous,chap,main:ma,pose(t,q={}){
    q={x:0,y:0,z:0,ry:0,rx:0,rz:0,s:1,sq:0,marche:0,ph:t*13,L:null,R:null,bras:0,regard:[0,0],h:.8,ouvre:0,penche:0,parle:1,air:0,...q};
    const[amp,cl]=q.parle?voix(o.q):[0,0],m=q.marche,rb=m?abs(sin(q.ph))*.09:sin(t*3+o.g)*.012,sq=q.sq+amp*.05*sin(t*18)+(m?sin(q.ph*2)*.04:0);
    g.position.set(q.x,q.y,q.z);g.rotation.set(q.rx,q.ry,q.rz);g.scale.setScalar(max(.001,q.s));c.scale.set(1-sq*.5,1+sq,1-sq*.5);c.position.y=rb;c.rotation.set(q.penche,0,sin(t*2+o.g)*.02+m*sin(q.ph)*.07);
    const f=(t+o.g+1)%3.1,bl=f<.15?sin(f/.15*PI):0;y1(q.regard[0],q.regard[1],max(bl,q.ferme||0));y2(q.regard[0],q.regard[1],max(bl,q.ferme||0));
    bo.set(.28+cl*.06,max(amp*.8,q.ouvre),q.h);
    [-1,1].forEach((s,i)=>{const w=sin(q.ph)*s,S=_a.set(s*.49,.68,0);let H=i?q.R:q.L;H=H?_b.set(...H):_b.set(s*(.74-.04*q.bras),.42+q.bras*(.78+sin(t*15+i)*.06)+(m?abs(w)*.1:sin(t*2.4+i)*.015),.05+w*.25*m);
      _c.copy(S).add(H).multiplyScalar(.5);_c.x+=s*.1;_c.y+=q.bras?-.08:.04;bras[i].trace(S,_c,H,.05,.045);_d.copy(H).sub(_c).normalize();ma[i].position.copy(H);ma[i].quaternion.setFromUnitVectors(Y,_d);
      const fz=-w*.26*m+(q.air?sin(t*16+i*2)*.12:0),fy=max(0,-cos(q.ph)*s)*.15*m,F=_b.set(s*.2,.1+fy-rb*(m?.8:0),fz),h=_a.set(s*.18,.38,0);_c.copy(h).add(F).multiplyScalar(.5);_c.z+=.06;jam[i].trace(h,_c,F,.055,.05);pi[i].position.set(s*.2,.075+fy-rb*(m?.8:0),fz)});
  }}}

/* ---------- Robot ---------- */
export function robot(p,coul,nom,o={}){
  const g=Gr(p),c=Gr(g),m=mat(coul,.35);M(c,boite(.78,.62,.6,.16),m,0,.52,0);const T=Gr(c,0,1.22,0);M(T,boite(1.06,.76,.72,.2),m);M(T,boite(.88,.56,.06,.05),mat('#0c2229',.15),0,0,.35);
  M(c,cyl(.1,.1,.16),mat('#33505a',.3),0,.87,0);[-.2,.2].forEach(x=>{M(c,cyl(.08,.08,.2),mat('#33505a',.3),x,.16,0);const e=M(c,sph(.13),mat('#33505a',.3),x,.07,.04);e.scale.set(1,.55,1.3)});
  M(T,cyl(.025,.025,.22),mat('#33505a',.3),0,.47,0);const lb=M(T,sph(.085),lum('#ffc21a',1),0,.62,0);
  const ye=[-1,1].map(s=>M(T,cap(.065,.06),lum('#7dffca',1.5),s*.2,.05,.385,0)),bo=M(T,boite(.26,.05,.02,.01),lum('#7dffca',1.5),0,-.14,.385,0),pq=plan(T,.5,.5,toile(128,128,x=>texte(x,'?',64,68,120,'#7dffca')),0,0,.392);
  const br=[new Tuyau(c,mat('#33505a',.3),8,8),new Tuyau(c,mat('#33505a',.3),8,8)],pc=[0,1].map(()=>M(c,sph(.09),m));
  if(nom){const t=toile(420,120,(x,w,h)=>{x.fillStyle='#12303a';x.beginPath();x.roundRect(4,4,w-8,h-8,34);x.fill();texte(x,nom,w/2,h/2+4,62,'#fff')});plan(c,1.16,.33,t,0,.52,.33)}
  return{g,lb,pose(t,q={}){q={x:0,y:0,z:0,ry:0,s:1,q:0,parle:0,lampe:'#ffc21a',t:[0,0,0],bras:0,g:0,...q};const a=q.parle?voix('R')[0]:0;g.position.set(q.x,q.y+abs(sin(t*3+q.g))*.03,q.z);g.rotation.y=q.ry;g.scale.setScalar(max(.001,q.s));T.rotation.set(q.t[0],q.t[1]+sin(t*1.1+q.g)*.08,q.t[2]+a*.1*sin(t*9));
    const cl=(t+q.g)%2.7<.12;ye.forEach(e=>{e.visible=!q.q;e.scale.y=cl?.15:1});bo.visible=!q.q;bo.scale.y=1+a*4.5;pq.visible=!!q.q;lb.material.color.set(q.lampe);lb.material.emissive.set(q.lampe);
    [-1,1].forEach((s,i)=>{const S=_a.set(s*.38,.65,0),H=_b.set(s*(.62),.34+q.bras*.7+sin(t*2+q.g+i)*.03,.1);_c.copy(S).add(H).multiplyScalar(.5);_c.x+=s*.12;br[i].trace(S,_c,H,.045,.045);pc[i].position.copy(H)})}}}

let voix=()=>[0,0];export const brancheVoix=f=>voix=f;

# Sépare le personnage du décor : entrée.jpg x0,y0,x1,y1 -> nom-fond.jpg + nom-sujet.webp
import sys,cv2,numpy as np
from PIL import Image
f,n,r=sys.argv[1:4];x0,y0,x1,y1=map(int,r.split(','));im=cv2.imread(f);h,w=im.shape[:2]
m=np.zeros((h,w),np.uint8);b=np.zeros((1,65));g=np.zeros((1,65));cv2.grabCut(im,m,(x0,y0,x1-x0,y1-y0),b,g,8,cv2.GC_INIT_WITH_RECT)
for p in sys.argv[4:]:
    a,b0,c,d=map(int,p.lstrip('!').split(','));m[b0:d,a:c]=cv2.GC_BGD if p[0]=='!' else cv2.GC_FGD   # « ! » = décor
if len(sys.argv)>4:cv2.grabCut(im,m,None,b,g,4,cv2.GC_INIT_WITH_MASK)
s=np.isin(m,(1,3)).astype(np.uint8);k,l,st,_=cv2.connectedComponentsWithStats(s);s=(l==1+st[1:,4].argmax()).astype(np.uint8)
s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((5,5)));a=cv2.GaussianBlur(s.astype(np.float32),(0,0),1.1);a=np.clip((a-.35)/.5,0,1)
D=cv2.dilate(s,np.ones((15,15)));fond=cv2.inpaint(cv2.resize(im,None,fx=.5,fy=.5),cv2.resize(D,None,fx=.5,fy=.5,interpolation=0),6,cv2.INPAINT_TELEA);fond=cv2.resize(fond,(w,h));A=cv2.GaussianBlur(D.astype(np.float32),(0,0),2)[...,None];out=(im*(1-A)+fond*A).astype(np.uint8)
cv2.imwrite(n+'-fond.jpg',out,[1,88]);Image.fromarray(np.dstack([im[...,::-1],(a*255).astype(np.uint8)])).save(n+'-sujet.webp',quality=90)
v=np.dstack([a]*3);cv2.imwrite(n+'-v.jpg',np.hstack([(im*v+(1-v)*np.array([80,200,80])).astype(np.uint8),out]))

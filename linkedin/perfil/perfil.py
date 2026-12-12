"""Genera las fotos de perfil a partir de foto-original.jpg.
Requiere: scratchpad/alpha.npy (máscara de la persona con rembg) y EDSR_x4.pb. Salidas: foto-perfil-{A-lima,B-negro,C-pared}[-logo].png"""
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFilter
S='/tmp/claude-0/s/614399058784/scratchpad/'
im=cv2.imread('foto-original.jpg'); H,W=im.shape[:2]
al=np.load(S+'alpha.npy').astype(np.uint8)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
white=((hsv[...,1]<70)&(hsv[...,2]>150)).astype(np.uint8)
zone=np.zeros_like(al); zone[200:345,728:800]=1; al[(white*zone)>0]=0
# OREJAS: rembg las recorta; se recuperan con el tono de piel pegado a la cabeza
h_,s_,v_=hsv[...,0].astype(int),hsv[...,1].astype(int),hsv[...,2].astype(int)
skin=(((h_<=24)|(h_>=172))&(s_>=28)&(v_>=60)).astype(np.uint8)
reg=np.zeros_like(al); reg[215:480,540:800]=1
near=cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))
cand=(skin&reg&near)
cand=cv2.morphologyEx(cand,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
al2=(al|cand).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(al2); al2=(lab==(np.argmax(st[1:,4])+1)).astype(np.uint8)
al2=cv2.morphologyEx(al2,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
al=al2
# texto de la sudadera
x0,y0,x1,y1=515,568,705,625
box=np.zeros((H,W),np.uint8); box[y0:y1,x0:x1]=1
txt=((hsv[...,1]<80)&(hsv[...,2]>95)&(box>0)).astype(np.uint8); txt=cv2.dilate(txt,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
clean=cv2.inpaint(im,txt*255,6,cv2.INPAINT_TELEA)
g=np.random.default_rng(1).normal(0,2.2,(H,W,1)).astype(np.float32); m=cv2.GaussianBlur(txt.astype(np.float32),(0,0),2)[...,None]
clean=np.clip(clean.astype(np.float32)+g*m,0,255).astype(np.uint8)
cx,cy,s=660,405,540; x=cx-s//2; y=cy-s//2+10
crop=clean[y:y+s,x:x+s]; ca=al[y:y+s,x:x+s]
sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel(S+'sr/EDSR_x4.pb'); sr.setModel('edsr',4)
big=cv2.resize(sr.upsample(crop),(1000,1000),interpolation=cv2.INTER_AREA)
b=(cv2.resize(ca.astype(np.float32),(1000,1000))>0.5).astype(np.uint8)
inner=cv2.erode(b,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); band=(b>0)&(inner==0)
fixed=cv2.inpaint(big,(band*255).astype(np.uint8),7,cv2.INPAINT_TELEA)
hs=cv2.cvtColor(fixed,cv2.COLOR_BGR2HSV)
edge=cv2.dilate(b,np.ones((3,3),np.uint8))-cv2.erode(b,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(35,35)))
light=cv2.dilate(((hs[...,1]<90)&(hs[...,2]>185)&(edge>0)).astype(np.uint8),np.ones((5,5),np.uint8))
b2=b.copy(); b2[light>0]=0
n,lab,st,_=cv2.connectedComponentsWithStats(b2); b2=(lab==(np.argmax(st[1:,4])+1)).astype(np.uint8)
b2=cv2.erode(b2,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)))
alpha=cv2.GaussianBlur(b2.astype(np.float32),(0,0),2.0)[...,None]
yy,xx=np.mgrid[0:1000,0:1000].astype(np.float32)
lime=np.zeros((1000,1000,3),np.float32); lime[:]=(43,255,181)
d=np.sqrt((xx-500)**2+(yy-430)**2)/620; glow=np.clip(1-d,0,1)**1.6
dark=np.zeros((1000,1000,3),np.float32); dark[:]=(7,7,7); dark=dark*(1-glow[...,None])+np.array((43,255,181),np.float32)*glow[...,None]*0.85
comp=lambda bg:np.clip(fixed.astype(np.float32)*alpha+bg*(1-alpha),0,255).astype(np.uint8)
# C: pared original recoloreada (sin recorte): azul -> negro verdoso, logo blanco -> lima apagado
hv=cv2.cvtColor(big,cv2.COLOR_BGR2HSV).astype(np.float32)
blue=((hv[...,0]>95)&(hv[...,0]<140)&(hv[...,1]>70)).astype(np.float32)
blue=cv2.GaussianBlur(blue,(0,0),1.2)[...,None]
rec=hv.copy(); rec[...,0]=62; rec[...,1]=np.clip(hv[...,1]*0.75,0,255); rec[...,2]=hv[...,2]*0.32
recb=cv2.cvtColor(rec.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
bgmask=(1-cv2.GaussianBlur(cv2.dilate(b,np.ones((15,15),np.uint8)).astype(np.float32),(0,0),3))[...,None]
wh=((hv[...,1]<60)&(hv[...,2]>120)).astype(np.float32); wh=cv2.GaussianBlur(wh,(0,0),1.0)[...,None]*bgmask
limeTint=np.array((43,255,181),np.float32)*(hv[...,2:3]/255.0)*0.55
C=big.astype(np.float32)
C=C*(1-blue*bgmask)+recb*blue*bgmask
C=C*(1-wh)+limeTint*wh
C=np.clip(C,0,255).astype(np.uint8)
def logo(size_w=96,rot=-6,ss=6):
    k=size_w/60*ss; im_=Image.new('RGBA',(int(60*k),int(64*k)),(0,0,0,0)); d_=ImageDraw.Draw(im_); c=(181,255,43,255); sw=int(5*k)
    d_.rounded_rectangle((4*k,4*k,56*k,20*k),radius=8*k,outline=c,width=sw); d_.rounded_rectangle((14*k,28*k,46*k,42*k),radius=7*k,outline=c,width=sw)
    d_.ellipse(((30-5.5)*k,(55-5.5)*k,(30+5.5)*k,(55+5.5)*k),fill=c)
    im_=im_.rotate(rot,resample=Image.BICUBIC,expand=True); return im_.resize((im_.width//ss,im_.height//ss),Image.LANCZOS)
LG=logo().filter(ImageFilter.GaussianBlur(0.5))
def save(arr,name):
    cv2.imwrite(name+'.png',arr); cv2.imwrite(name+'-400.png',cv2.resize(arr,(400,400),interpolation=cv2.INTER_AREA))
    p=Image.fromarray(cv2.cvtColor(arr,cv2.COLOR_BGR2RGB)).convert('RGBA'); cx_,cy_=585,800
    p.alpha_composite(LG,(cx_-LG.width//2,cy_-LG.height//2)); p=p.convert('RGB'); p.save(name+'-logo.png'); p.resize((400,400),Image.LANCZOS).save(name+'-logo-400.png')
save(comp(lime),'foto-perfil-A-lima'); save(comp(dark),'foto-perfil-B-negro'); save(C,'foto-perfil-C-pared')
A=comp(lime); Bk=comp(dark)
def z(img,box,sz): x0,y0,x1,y1=box; return cv2.resize(img[y0:y1,x0:x1],sz)
cv2.imwrite(S+'ears.png',np.vstack([np.hstack([z(A,(560,160,800,440),(480,560)),z(A,(250,160,490,440),(480,560)),z(C,(560,160,800,440),(480,560))])]))
cv2.imwrite(S+'abc.png',np.hstack([cv2.resize(A,(420,420)),cv2.resize(Bk,(420,420)),cv2.resize(C,(420,420))]))

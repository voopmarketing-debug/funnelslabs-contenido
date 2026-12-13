"""Recorta los 8 objetos de una hoja de Gemini (fondo gris liso) -> img/<nombre>.png con transparencia, ampliados x4 con EDSR.
Uso: python3 extraer_hoja.py gemini/hoja-A-v2.jpg embudo,cohete,trofeo,diana,monedas,carrito,regalo,apreton"""
import sys,os,numpy as np,cv2
from PIL import Image
from rembg import remove,new_session
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR='/tmp/claude-0/s/614399058784/scratchpad/sr/EDSR_x4.pb'
sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel(SR); sr.setModel('edsr',4)
ses=new_session('u2net'); im=cv2.imread(sys.argv[1]); H,W=im.shape[:2]; names=sys.argv[2].split(',')
cw,ch=W//4,H//2
for k,n in enumerate(names):
    c,r=k%4,k//4; x0,y0=c*cw,r*ch
    cell=im[y0:y0+ch,x0:x0+cw]
    big=sr.upsample(cell)
    cut=np.array(remove(Image.fromarray(big[...,::-1]),session=ses)); a=cut[...,3]
    nn,lab,st,_=cv2.connectedComponentsWithStats((a>30).astype(np.uint8))
    if nn>1:
        keep=np.zeros(a.shape,bool)
        for i in range(1,nn):
            if st[i,4]>0.02*st[1:,4].max()*10 or st[i,4]>=0.15*st[1:,4].max(): keep|=(lab==i)
        a=np.where(keep,a,0)
    cut[...,3]=a; ys,xs=np.where(a>30); p=12
    out=cut[max(ys.min()-p,0):ys.max()+p,max(xs.min()-p,0):xs.max()+p]
    Image.fromarray(out).save(f'img/{n}.png'); print(n,out.shape[1],out.shape[0])

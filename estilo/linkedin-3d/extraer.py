"""Recorta las imágenes 3D de las referencias (ref/nexora.jpg, ref/luizpaulo.jpg), les quita el texto de la marca original,
las amplía x4 con EDSR y las guarda en img/<nombre>.png. Imprime el color de fondo para que las slides empaten con el recorte."""
import numpy as np, cv2, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR='/tmp/claude-0/s/614399058784/scratchpad/sr/EDSR_x4.pb'
sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel(SR); sr.setModel('edsr',4)
N=cv2.imread('ref/nexora.jpg'); L=cv2.imread('ref/luizpaulo.jpg')
def inpaint(im,box,mode):
    x0,y0,x1,y1=box; g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    m=np.zeros(g.shape,np.uint8)
    if mode=='light-text':      # texto sobre fondo oscuro
        sel=(g>95)|((hsv[...,1]>90)&(hsv[...,2]>110))
    else:                       # texto oscuro o lima sobre fondo claro
        sel=(g<205)|((hsv[...,1]>70)&(hsv[...,2]>140))
    m[y0:y1,x0:x1]=sel[y0:y1,x0:x1].astype(np.uint8)
    m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    return cv2.inpaint(im,m*255,6,cv2.INPAINT_TELEA)
L2=inpaint(L.copy(),(870,1035,930,1095),'light-text')
N2=N.copy()
N2=inpaint(N2,(455,900,590,975),'light-text')          # texto del laptop+phone
N2=inpaint(N2,(212,150,252,360),'light-text')          # "GROWTH." junto al rey
N2=inpaint(N2,(452,1372,620,1508),'dark-text')         # titular junto al astronauta
N2=inpaint(N2,(452,1512,585,1602),'dark-text')
N2=inpaint(N2,(1118,1290,1284,1400),'light-text')         # párrafo junto al astronauta
crops={ # nombre: (imagen, x0,y0,x1,y1)
 'ajedrez':(N2,215,165,428,615),'laptop':(N2,440,240,852,545),'altavoz':(N2,870,395,1284,625),
 'puzzle':(N2,172,815,428,1165),'laptop-movil':(N2,440,892,852,1176),'astronauta':(N2,428,1340,852,1905),
 'arco':(N2,1135,1268,1284,1900),'busto-lima':(L2,705,672,930,1172)}
info={}
for k,(im,x0,y0,x1,y1) in crops.items():
    c=im[y0:y1,x0:x1]; up=sr.upsample(c)
    cv2.imwrite(f'img/{k}.png',up)
    edge=np.vstack([up[:6].reshape(-1,3),up[-6:].reshape(-1,3),up[:,:6].reshape(-1,3),up[:,-6:].reshape(-1,3)])
    bg=np.median(edge,0)[::-1].astype(int); info[k]=dict(size=[up.shape[1],up.shape[0]],bg='#%02x%02x%02x'%tuple(bg))
    print(k,up.shape[:2],info[k]['bg'])
json.dump(info,open('img/info.json','w'),indent=1)
# hoja de contacto
tiles=[cv2.resize(cv2.imread(f'img/{k}.png'),None,fx=300/cv2.imread(f'img/{k}.png').shape[0] if False else 1,fy=1) for k in crops]
sheet=[]
for k in crops:
    t=cv2.imread(f'img/{k}.png'); s=380/t.shape[0]; sheet.append(cv2.resize(t,(int(t.shape[1]*s),380)))
W=sum(t.shape[1] for t in sheet)+10*len(sheet); out=np.full((380,W,3),60,np.uint8); x=0
for t in sheet: out[:,x:x+t.shape[1]]=t; x+=t.shape[1]+10
cv2.imwrite('/tmp/claude-0/s/614399058784/scratchpad/crops.png',cv2.resize(out,None,fx=0.8,fy=0.8))

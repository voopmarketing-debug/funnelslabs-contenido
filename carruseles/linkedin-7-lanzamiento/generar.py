import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),feather='',**k)
S=[
 dict(t='hero',theme='dark',top=190,w=640,hs=100,tag='HISTORIA',lines=[('EL LANZAMIENTO',W),('DE MARTA',W),('SALIÓ BIEN.',A),('EL DÍA 2',W),('FUE UN',W),('DESIERTO.',A)],sub='',img=P('cohete',pos=dict(right='20px',bottom='0px',width='360px',height='733px'))),
 dict(t='text',tag='EL PROBLEMA',theme='light',top=190,hs=112,lines=[('TODO EL',W),('PRESUPUESTO FUE',W),('AL LANZAMIENTO.',A),('NADA AL',W),('SEGUIMIENTO.',A)]),
 dict(t='text',tag='EL ERROR',theme='lime',top=210,hs=130,lines=[('UN LANZAMIENTO',W),('NO ES UN DÍA.',W),('ES UNA',W),('SECUENCIA.',A)]),
 dict(t='text',tag='LA SOLUCIÓN',theme='dark',top=170,hs=100,lines=[('RECORDATORIOS,',A),('RESPUESTAS Y',W),('SEGUIMIENTO',W),('HASTA QUE',W),('DECIDEN.',W)],img=P('campana',pos=dict(right='30px',bottom='30px',width='520px',height='590px'))),
 dict(t='text',tag='EL CAMBIO',theme='light',top=190,hs=108,lines=[('EL CLIENTE QUE',W),('NO COMPRÓ HOY,',W),('A VECES COMPRA',A),('EL VIERNES.',A)]),
 dict(t='cta',theme='dark',top=210,hs=116,w=640,lines=[('¿Y TU',W),('DESPUÉS DEL',A),('LANZAMIENTO?',W)],sub='Comenta **LANZAMIENTO** y armamos tu secuencia.',btn='Comenta LANZAMIENTO')
]
build('Lanzamiento: el día 2 también cuenta',S,B,motion='push')

import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),feather='',**k)
S=[
 dict(t='hero',theme='dark',top=190,w=620,hs=96,tag='HISTORIA',lines=[('ELENA BUSCABA',W),('CLIENTES NUEVOS.',A),('LOS MEJORES',W),('YA ESTABAN',W),('EN SU LISTA.',A)],sub='',img=P('regalo',pos=dict(right='0px',bottom='0px',width='520px',height='552px'))),
 dict(t='text',tag='EL PROBLEMA',theme='light',top=190,hs=108,lines=[('TENÍA SUS DATOS,',W),('SUS COMPRAS',A),('Y SUS FECHAS.',A),('NO LOS USABA.',W)]),
 dict(t='text',tag='EL ERROR',theme='lime',top=210,hs=116,lines=[('VENDERLE A',W),('QUIEN YA TE',W),('COMPRÓ SUELE',W),('SER MÁS FÁCIL.',A)]),
 dict(t='text',tag='LA SOLUCIÓN',theme='dark',top=170,hs=100,lines=[('ORDENÓ',A),('SUS CLIENTES',W),('Y LES ESCRIBIÓ',W),('UNA OFERTA',W),('A SU MEDIDA.',W)],img=P('base-datos',pos=dict(right='40px',bottom='30px',width='480px',height='597px'))),
 dict(t='text',tag='EL CAMBIO',theme='light',top=190,hs=112,lines=[('UN CLIENTE',W),('CONTENTO',A),('COMPRA OTRA VEZ...',W),('SI LE ESCRIBES.',A)]),
 dict(t='cta',theme='dark',top=210,hs=116,w=640,lines=[('¿QUÉ HACES',W),('CON TUS CLIENTES',A),('ACTUALES?',W)],sub='Comenta **CLIENTES** y armamos tu plan de recompra.',btn='Comenta CLIENTES')
]
build('Clientes actuales: la venta que olvidas',S,B,motion='push')

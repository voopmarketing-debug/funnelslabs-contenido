import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),feather='',**k)
S=[
 dict(t='hero',theme='light',top=190,w=620,hs=100,tag='HISTORIA',lines=[('LUCÍA PERDÍA',W),('VENTAS',A),('CADA DÍA',W),('Y NI LO',W),('SABÍA.',A)],sub='',img=P('carrito',pos=dict(right='0px',bottom='0px',width='540px',height='595px'))),
 dict(t='text',tag='EL PROBLEMA',theme='dark',top=190,hs=118,lines=[('EL CLIENTE',W),('ELEGÍA,',W),('SE DISTRAÍA',A),('Y SE IBA.',A)]),
 dict(t='text',tag='EL ERROR',theme='lime',top=210,hs=130,lines=[('NO LO PERDIÓ',W),('LA TIENDA.',W),('LO PERDIÓ',A),('EL SILENCIO.',A)]),
 dict(t='text',tag='LA SOLUCIÓN',theme='dark',top=170,hs=100,lines=[('UN MENSAJE',A),('A TIEMPO POR',W),('WHATSAPP',W),('LO HACE',W),('VOLVER.',W)],img=P('avion',pos=dict(right='20px',bottom='60px',width='620px',height='460px'))),
 dict(t='text',tag='EL CAMBIO',theme='light',top=190,hs=108,lines=[('RECORDAR.',W),('RESOLVER',A),('UNA DUDA.',A),('FACILITAR',W),('EL PAGO.',W)]),
 dict(t='cta',theme='dark',top=210,hs=116,w=640,lines=[('¿CUÁNTOS',W),('CARRITOS SE',A),('TE QUEDAN?',W)],sub='Comenta **CARRITO** y te muestro cómo recuperarlos.',btn='Comenta CARRITO')
]
build('Carrito abandonado: el silencio cuesta',S,B,motion='float')

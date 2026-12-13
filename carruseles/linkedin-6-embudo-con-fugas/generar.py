import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),feather='',**k)
S=[
 dict(t='hero',theme='light',top=190,w=620,hs=104,tag='HISTORIA',lines=[('CARLOS TENÍA',W),('MILES DE VISITAS.',A),('CASI CERO',W),('VENTAS.',A)],sub='',img=P('embudo',pos=dict(right='0px',bottom='0px',width='560px',height='597px'))),
 dict(t='text',tag='EL PROBLEMA',theme='dark',top=190,hs=112,lines=[('LA GENTE ENTRABA,',W),('MIRABA',W),('Y SE IBA.',A),('NADIE LES',W),('PREGUNTABA NADA.',A)]),
 dict(t='text',tag='EL ERROR',theme='lime',top=210,hs=124,lines=[('SU ERROR:',W),('PAGAR MÁS',W),('ANUNCIOS.',W),('EL PROBLEMA ERA',W),('LAS FUGAS.',A)]),
 dict(t='text',tag='LA SOLUCIÓN',theme='dark',top=170,hs=100,lines=[('REVISAMOS',A),('CADA PASO:',W),('ANUNCIO, PÁGINA,',W),('MENSAJE Y',W),('SEGUIMIENTO.',W)],img=P('lupa',pos=dict(right='20px',bottom='30px',width='580px',height='562px'))),
 dict(t='text',tag='EL CAMBIO',theme='light',top=190,hs=118,lines=[('DONDE HABÍA',W),('UNA FUGA,',A),('PUSIMOS',W),('UNA RESPUESTA.',A)]),
 dict(t='cta',theme='dark',top=210,hs=124,w=640,lines=[('¿DÓNDE SE TE',W),('VA LA GENTE?',A)],sub='Comenta **EMBUDO** y lo revisamos juntos.',btn='Comenta EMBUDO')
]
build('Embudo con fugas: visitas sin ventas',S,B,motion='float')

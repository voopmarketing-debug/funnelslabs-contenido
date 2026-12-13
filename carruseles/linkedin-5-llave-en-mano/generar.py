import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),feather='',**k)
S=[
 dict(t='hero',theme='dark',top=190,w=860,hs=108,tag='HISTORIA',lines=[('ANA PAGÓ',W),('5 HERRAMIENTAS.',A),('VENDIÓ',W),('CERO.',A)],sub='',img=P('llave',pos=dict(right='0px',bottom='0px',width='560px',height='587px'))),
 dict(t='text',tag='EL PROBLEMA',theme='light',top=190,hs=112,lines=[('UNA PARA ANUNCIOS.',W),('OTRA PARA EL CHAT.',W),('OTRA PARA AGENDAR.',W),('NINGUNA HABLABA',A),('CON LA OTRA.',A)]),
 dict(t='text',tag='EL ERROR',theme='lime',top=210,hs=130,lines=[('COMPRÓ PIEZAS.',W),('NADIE LE',W),('ARMÓ EL',W),('SISTEMA.',A)]),
 dict(t='text',tag='LA SOLUCIÓN',theme='dark',top=180,hs=104,lines=[('LLAVE EN MANO:',A),('TODO DISEÑADO,',W),('CONECTADO Y',W),('FUNCIONANDO.',W)],img=P('engranajes',pos=dict(right='20px',bottom='30px',width='600px',height='568px'))),
 dict(t='text',tag='EL CAMBIO',theme='light',top=190,hs=112,lines=[('ATRAE.',W),('RESPONDE.',A),('AGENDA.',W),('CIERRA.',A)],sub='Todo en un solo sistema, listo para vender.',ss=38),
 dict(t='cta',theme='dark',top=210,hs=124,w=640,lines=[('¿TIENES',W),('HERRAMIENTAS',A),('SUELTAS?',W)],sub='Comenta **SISTEMA** y te cuento cómo lo armamos.',btn='Comenta SISTEMA')
]
build('Llave en mano: tus herramientas, conectadas',S,B,motion='float')

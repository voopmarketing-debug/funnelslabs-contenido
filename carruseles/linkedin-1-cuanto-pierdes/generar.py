import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),**k)
ARCO=P('arco',pos=dict(right='0px',top='0px',width='318px',height='1350px'),feather='l')
S=[
 dict(t='hero',theme='dark',top=190,w=610,hs=112,tag='HISTORIA',lines=[('ESTE MES,',W),('LAURA PERDIÓ',W),('US$1.350',A),('SIN SABERLO.',W)],sub='Ejemplo ilustrativo.',
      img=P('ajedrez',pos=dict(right='0px',bottom='0px',height='1010px',width='478px'))),
 dict(t='text',theme='light',top=190,hs=108,lines=[('RECIBÍA 300',W),('MENSAJES AL MES.',W),('90 SE RESPONDÍAN',A),('TARDE O NUNCA.',A)],
      img=P('astronauta',pos=dict(right='0px',bottom='0px',height='640px',width='480px'))),
 dict(t='text',theme='lime',top=210,hs=150,lines=[('9 HABRÍAN',W),('COMPRADO.',W),('9 × US$150',A)],sub='= US$1.350 que se quedaron en el camino.',ss=36),
 dict(t='text',theme='dark',top=210,hs=130,lines=[('NO FUE EL PRECIO.',W),('NO FUE LA',W),('PUBLICIDAD.',W),('FUE LA VELOCIDAD',A),('DE RESPUESTA.',A)],
      img=P('altavoz',pos=dict(left='0px',bottom='0px',width='1080px',height='560px'),feather='t')),
 dict(t='text',theme='dark',top=170,hs=104,lines=[('HOY, UN AGENTE DE IA',A),('RESPONDE EN SEGUNDOS,',W),('24/7, CON SU TONO.',W)],
      img=P('laptop-movil',pos=dict(left='0px',bottom='0px',width='1080px',height='790px'),feather='t')),
 dict(t='cta',theme='dark',top=210,hs=130,w=640,lines=[('¿CUÁNTO',W),('PIERDES TÚ?',A)],sub='Comenta **AGENTE** y te envío el kit para calcularlo.',btn='Comenta AGENTE',img=ARCO),
]
build('Cuánto te cuesta no responder a tiempo',S,B)

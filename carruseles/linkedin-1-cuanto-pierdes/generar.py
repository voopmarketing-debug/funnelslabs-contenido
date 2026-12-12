import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),**k)
S=[
 dict(t='hero',theme='dark',top=190,w=610,hs=112,lines=[('CUÁNTO DINERO',W),('PIERDES',A),('CADA MES',W)],sub='por no responder WhatsApp a tiempo. **Calcúlalo en 1 minuto.**',
      img=P('ajedrez',pos=dict(right='0px',bottom='0px',height='1010px',width='478px'))),
 dict(t='text',theme='light',top=190,hs=104,lines=[('CADA MENSAJE',W),('SIN RESPUESTA',W),('ES UN CLIENTE',A),('QUE LE ESCRIBE',A),('A TU COMPETENCIA.',A)],
      img=P('astronauta',pos=dict(right='0px',bottom='0px',height='700px',width='525px'))),
 dict(t='step',theme='dark',top=190,hs=118,step='PASO 1',
      img=P('altavoz',pos=dict(left='0px',bottom='0px',width='1080px',height='600px'),feather='t'),lines=[('¿CUÁNTOS',W),('MENSAJES NUEVOS',A),('RECIBES AL MES?',W)],exlabel='Ejemplo',ex='300 mensajes'),
 dict(t='step',theme='light',top=190,hs=118,step='PASO 2',
      img=P('laptop',pos=dict(right='0px',bottom='0px',width='760px',height='563px'),feather='lt'),lines=[('¿CUÁNTOS SE',W),('RESPONDEN',W),('TARDE O NUNCA?',A)],exlabel='Ejemplo',ex='30 % = 90 mensajes'),
 dict(t='step',theme='dark',top=190,hs=118,step='PASO 3',
      img=P('ajedrez',pos=dict(right='0px',bottom='0px',height='640px',width='303px')),lines=[('¿QUÉ PORCENTAJE',W),('DE ESOS CLIENTES',W),('COMPRA?',A)],exlabel='Ejemplo',ex='10 % = 9 clientes'),
 dict(t='step',theme='light',top=190,hs=118,step='PASO 4',
      img=P('puzzle',pos=dict(right='0px',bottom='0px',height='640px',width='468px')),lines=[('MULTIPLICA',A),('POR TU TICKET.',W)],exlabel='Ejemplo',ex='9 × US$150 = US$1.350 al mes'),
 dict(t='text',theme='lime',top=210,hs=150,lines=[('ESE ES EL DINERO',W),('QUE SE QUEDA',W),('EN EL CAMINO.',A)],sub='Ejemplo ilustrativo. Haz la cuenta con tus números.',ss=34),
 dict(t='text',theme='dark',top=170,hs=104,lines=[('UN AGENTE DE IA',A),('RESPONDE EN SEGUNDOS,',W),('24/7, CON TU TONO.',W)],
      img=P('laptop-movil',pos=dict(left='0px',bottom='0px',width='1080px',height='790px'),feather='t')),
 dict(t='cta',theme='dark',top=210,hs=118,w=640,lines=[('¿QUIERES DEJAR',W),('DE PERDER ESOS',W),('CLIENTES?',A)],sub='Comenta **AGENTE** y te envío el kit para empezar.',btn='Comenta AGENTE',
      img=P('arco',pos=dict(right='0px',top='0px',width='318px',height='1350px'),feather='l')),
]
build('Cuánto te cuesta no responder a tiempo',S,B)

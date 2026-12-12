import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),**k)
ARCO=P('arco',pos=dict(right='0px',top='0px',width='318px',height='1350px'),feather='l')
S=[
 dict(t='hero',theme='light',top=190,w=540,hs=112,tag='HISTORIA',lines=[('EL BOT DE',W),('DANIEL',A),('RESPONDÍA TODO.',W),('Y NO VENDÍA',W),('NADA.',A)],sub='Ejemplo ilustrativo.',
      img=P('puzzle',pos=dict(right='0px',bottom='0px',height='760px',width='556px'))),
 dict(t='text',theme='dark',top=190,hs=120,lines=[('CONTESTABA',W),('RÁPIDO,',W),('PERO SONABA',A),('A ROBOT',A),('Y NO PREGUNTABA',W),('NADA.',W)],
      img=P('altavoz',pos=dict(left='0px',bottom='0px',width='1080px',height='520px'),feather='t')),
 dict(t='text',theme='dark',top=190,hs=116,lines=[('LE FALTABAN',W),('PIEZAS:',A),('CALIFICAR,',W),('AGENDAR,',W),('RECORDAR Y',W),('DAR SEGUIMIENTO.',A)],
      img=P('ajedrez',pos=dict(right='0px',bottom='0px',height='740px',width='350px'))),
 dict(t='text',theme='lime',top=210,hs=140,lines=[('AL SUMARLAS,',W),('EL CHAT DEJÓ',W),('DE SER',W),('CONVERSACIÓN',A),('Y SE VOLVIÓ',W),('CITA.',A)]),
 dict(t='text',theme='dark',top=180,hs=98,lines=[('UN AGENTE QUE VENDE',A),('TIENE 7 PIEZAS:',W)],sub='Tono, información, calificación, agenda, recordatorio, traspaso y seguimiento.',ss=36,w=900,
      img=P('laptop-movil',pos=dict(left='0px',bottom='0px',width='1080px',height='790px'),feather='t')),
 dict(t='cta',theme='dark',top=210,hs=116,w=640,lines=[('¿CUÁNTAS TIENE',W),('TU WHATSAPP',A),('HOY?',W)],sub='Comenta **AGENTE**.',btn='Comenta AGENTE',img=ARCO),
]
build('Anatomía de un agente de WhatsApp que vende',S,B,motion='float')

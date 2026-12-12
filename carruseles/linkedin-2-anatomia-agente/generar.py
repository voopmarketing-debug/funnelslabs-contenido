import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),**k)
def piece(i,word,sub,theme,img,hs=230,top=190,sw=560,**k): return dict(t='piece',theme=theme,top=top,hs=hs,idx=f'{i:02d} / 07',lines=[(word,A)],sub=sub,sw=sw,img=img)
S=[
 dict(t='hero',theme='light',top=190,w=520,hs=118,tag='ANATOMÍA',lines=[('AGENTE DE',W),('WHATSAPP',A),('QUE VENDE',W)],sub='(y no solo responde) 7 piezas que no pueden faltar.',
      img=P('puzzle',pos=dict(right='0px',bottom='0px',height='820px',width='600px'))),
 piece(1,'TONO','Habla como tu marca, no como un robot.','dark',P('altavoz',pos=dict(left='0px',bottom='0px',width='1080px',height='600px'),feather='t')),
 piece(2,'INFORMACIÓN','Sabe precios, horarios, servicios y políticas.','light',P('laptop',pos=dict(right='0px',bottom='0px',width='1000px',height='740px'),feather='lt'),hs=170,sw=700),
 piece(3,'CALIFICACIÓN','Pregunta lo necesario antes de pasar al cliente.','dark',P('ajedrez',pos=dict(right='0px',bottom='0px',height='740px',width='350px')),hs=150,sw=520),
 piece(4,'AGENDA','Reserva citas, visitas o llamadas sin intervención.','dark',P('laptop-movil',pos=dict(left='0px',bottom='0px',width='1080px',height='790px'),feather='t'),sw=620),
 piece(5,'RECORDATORIO','Confirma el día anterior.','light',P('astronauta',pos=dict(right='0px',bottom='0px',height='780px',width='585px')),hs=150,sw=520),
 piece(6,'TRASPASO','Sabe cuándo pasar la conversación a una persona.','light',P('puzzle',pos=dict(right='0px',bottom='0px',height='760px',width='556px')),hs=210,sw=500),
 piece(7,'SEGUIMIENTO','Vuelve a escribir a quien no agendó.','dark',P('altavoz',pos=dict(left='0px',bottom='0px',width='1080px',height='600px'),feather='t'),hs=170,sw=620),
 dict(t='cta',theme='dark',top=210,hs=112,w=640,lines=[('¿CUÁNTAS DE',W),('ESTAS 7 TIENE',A),('TU WHATSAPP HOY?',W)],sub='Comenta **AGENTE**.',btn='Comenta AGENTE',
      img=P('arco',pos=dict(right='0px',top='0px',width='318px',height='1350px'),feather='l')),
]
build('Anatomía de un agente de WhatsApp que vende',S,B)

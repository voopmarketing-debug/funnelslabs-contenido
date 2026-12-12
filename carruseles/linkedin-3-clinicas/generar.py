import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),**k)
C='Clínica'
def chat(i,who,msg,**k): return dict(t='chat',theme='dark',top=170,clinic=C,who=who,label=f'Mensaje {i}',msg=msg,**k)
S=[
 dict(t='hero',theme='light',top=190,w=950,hs=104,tag='CLÍNICAS',lines=[('DEL «HOLA, ¿PRECIO?»',W),('A LA CITA AGENDADA',A),('EN 5 MENSAJES',W)],sub='',
      img=P('laptop',pos=dict(right='0px',bottom='0px',width='1000px',height='740px'),feather='lt')),
 chat(1,'p','Hola, ¿cuánto cuesta una valoración?'),
 chat(2,'a','¿Para qué tratamiento sería?',chip='Precio + qué incluye +'),
 chat(3,'p','Cuenta su caso.',it=True),
 chat(4,'a','Tenemos mañana a las 10:00 o el jueves a las 4:00 p. m. ¿Cuál prefieres?'),
 chat(5,'a','Confirmación + dirección + recordatorio el día anterior.',it=True),
 dict(t='hero',theme='lime',top=210,w=600,hs=112,lines=[('LO CLAVE:',W),('RESPONDER',W),('LA PREGUNTA',W),('Y HACER',W),('UNA PREGUNTA.',A)],sub='Nunca dejar el chat en un callejón sin salida.',ss=31,
      img=P('busto-lima',pos=dict(right='0px',bottom='0px',height='960px',width='432px'),feather='l',matchbg=False)),
 dict(t='cta',theme='dark',top=210,hs=116,w=640,lines=[('¿Y SI TU CLÍNICA',W),('RESPONDIERA',A),('ASÍ?',W)],sub='Comenta **AGENTE** y te muestro cómo quedaría en tu clínica.',btn='Comenta AGENTE',
      img=P('arco',pos=dict(right='0px',top='0px',width='318px',height='1350px'),feather='l')),
]
build('Clínicas: del hola, ¿precio? a la cita en 5 mensajes',S,B)

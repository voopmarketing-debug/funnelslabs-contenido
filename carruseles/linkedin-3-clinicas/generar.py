import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),**k)
ARCO=P('arco',pos=dict(right='0px',top='0px',width='318px',height='1350px'),feather='l')
C='Clínica'
S=[
 dict(t='hero',theme='light',matchbg=False,top=190,w=950,hs=104,tag='CLÍNICAS',lines=[('DEL «HOLA, ¿PRECIO?»',W),('A LA CITA AGENDADA',A),('EN 5 MENSAJES',W)],sub='',
      img=P('dashboard',pos=dict(right='-30px',bottom='40px',width='1020px',height='750px'),feather='')),
 dict(t='chat',theme='dark',top=170,clinic=C,label='Un paciente escribe',msgs=[dict(who='p',msg='Hola, ¿cuánto cuesta una valoración?'),dict(who='a',chip='Precio + qué incluye +',msg='¿Para qué tratamiento sería?')]),
 dict(t='chat',theme='dark',top=170,clinic=C,label='Cuenta su caso',msgs=[dict(who='p',msg='Cuenta su caso.',it=True),dict(who='a',msg='Tenemos mañana a las 10:00 o el jueves a las 4:00 p. m. ¿Cuál prefieres?')]),
 dict(t='chat',theme='dark',top=170,clinic=C,label='Y queda la cita',msgs=[dict(who='a',msg='Confirmación + dirección + recordatorio el día anterior.',it=True)]),
 dict(t='hero',theme='lime',top=210,w=600,hs=112,lines=[('LO CLAVE:',W),('RESPONDER',W),('LA PREGUNTA',W),('Y HACER',W),('UNA PREGUNTA.',A)],sub='Nunca dejar el chat en un callejón sin salida.',ss=31,
      img=P('busto-lima',pos=dict(right='0px',bottom='0px',height='960px',width='432px'),feather='l',matchbg=False)),
 dict(t='cta',theme='dark',top=210,hs=116,w=640,lines=[('¿Y SI TU CLÍNICA',W),('RESPONDIERA',A),('ASÍ?',W)],sub='Comenta **AGENTE** y te muestro cómo quedaría en tu clínica.',btn='Comenta AGENTE',img=P('calendario',pos=dict(right='-20px',bottom='60px',width='470px',height='484px'),feather='')),
]
build('Clínicas: del hola, ¿precio? a la cita en 5 mensajes',S,B,motion='chat')

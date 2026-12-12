import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin import build
C='Clínica'
S=[
 dict(t='cover',tag='Clínicas',title='Del **«hola, ¿precio?»** a la cita agendada en **5 mensajes**.',sub='Así lo hace un agente de IA.'),
 dict(t='chat',clinic=C,who='p',label='Mensaje 1',msg='Hola, ¿cuánto cuesta una valoración?'),
 dict(t='chat',clinic=C,who='a',label='Mensaje 2',chip='Precio + qué incluye +',msg='¿Para qué tratamiento sería?'),
 dict(t='chat',clinic=C,who='p',label='Mensaje 3',msg='Cuenta su caso.',it=True),
 dict(t='chat',clinic=C,who='a',label='Mensaje 4',msg='Tenemos mañana a las 10:00 o el jueves a las 4:00 p. m. ¿Cuál prefieres?'),
 dict(t='chat',clinic=C,who='a',label='Mensaje 5',msg='Confirmación + dirección + recordatorio el día anterior.',it=True),
 dict(t='statement',text='Lo clave: **responder la pregunta Y hacer una pregunta.** Nunca dejar el chat en un callejón sin salida.'),
 dict(t='cta',q='¿Y si tu clínica respondiera así?',kw='AGENTE',b='Comenta **AGENTE** y te muestro cómo quedaría en tu clínica.'),
]
build('Clínicas: del hola, ¿precio? a la cita en 5 mensajes',S,B)

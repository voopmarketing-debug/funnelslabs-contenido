import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin import build
S=[
 dict(t='cover',tag='WhatsApp + IA',title='Cuánto dinero **pierdes cada mes** por no responder WhatsApp a tiempo.',sub='Calcúlalo en 1 minuto.'),
 dict(t='statement',text='Cada mensaje sin respuesta es un **cliente que le escribe a tu competencia.**'),
 dict(t='step',step='Paso 1',q='¿Cuántos **mensajes nuevos** recibes al mes?',exlabel='Ejemplo',ex='300 mensajes'),
 dict(t='step',step='Paso 2',q='¿Cuántos se responden **tarde o nunca**?',exlabel='Ejemplo',ex='30 % = 90 mensajes'),
 dict(t='step',step='Paso 3',q='¿Qué porcentaje de esos clientes **compra**?',exlabel='Ejemplo',ex='10 % = 9 clientes'),
 dict(t='result',step='Paso 4',q='**Multiplica** por tu ticket.',exlabel='Ejemplo',ex='9 × US$150 = US$1.350 al mes'),
 dict(t='note',text='Ese es el dinero que **se queda en el camino.**',note='Ejemplo ilustrativo. Haz la cuenta con tus números.'),
 dict(t='statement',text='Un **agente de IA** responde en segundos, 24/7, con tu tono.'),
 dict(t='cta',q='¿Quieres dejar de perder esos clientes?',kw='AGENTE',b='Comenta **AGENTE** y te envío el kit para empezar.'),
]
build('Cuánto te cuesta no responder a tiempo',S,B)

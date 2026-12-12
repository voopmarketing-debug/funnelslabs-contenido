import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin import build
S=[
 dict(t='cover',tag='Agentes de IA',title='Anatomía de un **agente de WhatsApp** que vende (y no solo responde).',sub='7 piezas que no pueden faltar.'),
 dict(t='piece',idx='01 / 07',label='**Tono**',desc='Habla como tu marca, no como un robot.'),
 dict(t='piece',idx='02 / 07',label='**Información**',desc='Sabe precios, horarios, servicios y políticas.'),
 dict(t='piece',idx='03 / 07',label='**Calificación**',desc='Pregunta lo necesario antes de pasar al cliente.'),
 dict(t='piece',idx='04 / 07',label='**Agenda**',desc='Reserva citas, visitas o llamadas sin intervención.'),
 dict(t='piece',idx='05 / 07',label='**Recordatorio**',desc='Confirma el día anterior.'),
 dict(t='piece',idx='06 / 07',label='**Traspaso**',desc='Sabe cuándo pasar la conversación a una persona.'),
 dict(t='piece',idx='07 / 07',label='**Seguimiento**',desc='Vuelve a escribir a quien no agendó.'),
 dict(t='cta',q='¿Cuántas de estas **7** tiene tu WhatsApp hoy?',kw='AGENTE',b='Comenta **AGENTE**.'),
]
build('Anatomía de un agente de WhatsApp que vende',S,B)

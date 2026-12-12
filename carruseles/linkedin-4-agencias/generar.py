import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin import build
S=[
 dict(t='cover',tag='Para agencias',title='Agencias: el **servicio recurrente** que les falta a tus clientes.',sub='Y que puedes cobrar cada mes.'),
 dict(t='statement',text='Tus anuncios traen leads. **Tus clientes no los atienden.**'),
 dict(t='statement',text='Resultado: el cliente **culpa a los anuncios** y cancela.'),
 dict(t='statement',text='La solución: un **agente de IA** en el WhatsApp de cada cliente.'),
 dict(t='statement',text='Responde en segundos, **califica y agenda.**'),
 dict(t='statement',text='Tú lo implementas y lo gestionas desde **un solo panel.**'),
 dict(t='statement',text='Lo cobras **cada mes,** como un servicio más.'),
 dict(t='statement',text='Más cierres para tu cliente = **más meses de retención para ti.**'),
 dict(t='cta',q='¿Tienes una agencia?',kw='AGENCIA',b='Escríbeme **AGENCIA** y te cuento cómo funciona.'),
]
build('Agencias: el servicio recurrente que les falta a tus clientes',S,B)

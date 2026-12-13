import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),**k)
ARCO=P('arco',pos=dict(right='0px',top='0px',width='318px',height='1350px'),feather='l')
S=[
 dict(t='hero',theme='dark',top=190,w=900,hs=104,tag='AGENCIAS',lines=[('MARCOS HACÍA',W),('BUENOS ANUNCIOS.',W),('Y AUN ASÍ',A),('PERDÍA CLIENTES.',A)],sub='',
      img=P('diana',pos=dict(right='20px',bottom='-20px',width='640px',height='651px'),feather='')),
 dict(t='text',theme='light',top=190,hs=112,lines=[('LOS LEADS LLEGABAN,',W),('PERO NADIE LOS',A),('ATENDÍA A TIEMPO.',A),('EL CLIENTE CULPÓ',W),('A LOS ANUNCIOS',W),('Y CANCELÓ.',W)],
      img=P('reloj',pos=dict(right='20px',bottom='30px',width='420px',height='421px'),feather='')),
 dict(t='hero',theme='lime',top=190,w=600,hs=100,lines=[('ENTONCES',W),('SUMÓ UN',W),('SERVICIO:',W),('UN AGENTE',A),('DE IA EN EL',W),('WHATSAPP DE',W),('CADA CLIENTE.',W)],sub='',hs2=0,
      img=P('audifonos',pos=dict(right='-80px',bottom='0px',width='537px',height='640px'),feather='')),
 dict(t='text',theme='dark',top=170,hs=100,lines=[('RESPONDE EN SEGUNDOS,',A),('CALIFICA Y AGENDA.',W),('MARCOS LO GESTIONA',W),('DESDE UN SOLO PANEL.',W)],
      img=P('grafico',pos=dict(right='40px',bottom='30px',width='620px',height='643px'),feather='')),
 dict(t='hero',theme='light',top=190,w=560,hs=112,lines=[('LO COBRA',W),('CADA MES.',A),('MÁS CIERRES',W),('PARA SU CLIENTE,',W),('MÁS MESES',A),('PARA ÉL.',A)],sub='',
      img=P('monedas',pos=dict(right='0px',bottom='0px',width='560px',height='542px'),feather='')),
 dict(t='cta',theme='dark',top=210,hs=130,w=640,lines=[('¿TIENES UNA',W),('AGENCIA?',A)],sub='Escríbeme **AGENCIA** y te cuento cómo funciona.',btn='Escríbeme AGENCIA',
      img=P('apreton',pos=dict(right='-60px',bottom='0px',width='820px',height='515px'),feather='')),
]
build('Agencias: el servicio recurrente que les falta a tus clientes',S,B,motion='push')

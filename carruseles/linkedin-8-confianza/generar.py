import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),feather='',**k)
S=[
 dict(t='hero',theme='dark',top=190,w=620,hs=100,tag='HISTORIA',lines=[('JUAN TENÍA',W),('EL MEJOR',W),('SERVICIO.',A),('NADIE LE',W),('COMPRABA.',A)],sub='',img=P('escudo',pos=dict(right='0px',bottom='0px',width='460px',height='537px'))),
 dict(t='text',tag='EL PROBLEMA',theme='light',top=190,hs=108,lines=[('SU PÁGINA NO',W),('MOSTRABA',W),('SU PROCESO,',A),('NI CÓMO',W),('TRABAJA.',A)]),
 dict(t='text',tag='EL ERROR',theme='lime',top=210,hs=124,lines=[('COMPRAR ES',W),('UN ACTO DE',W),('CONFIANZA.',W),('HAY QUE',A),('FACILITARLO.',A)]),
 dict(t='text',tag='LA SOLUCIÓN',theme='dark',top=170,hs=100,lines=[('MOSTRÓ SU PROCESO,',A),('SUS CASOS Y',W),('RESPONDIÓ DUDAS',W),('EN MINUTOS.',W)],img=P('trofeo',pos=dict(right='30px',bottom='30px',width='500px',height='587px'))),
 dict(t='text',tag='EL CAMBIO',theme='light',top=190,hs=116,lines=[('CUANDO EL',W),('CLIENTE ENTIENDE,',A),('DECIDE',W),('MÁS RÁPIDO.',A)]),
 dict(t='cta',theme='dark',top=210,hs=124,w=640,lines=[('¿TU NEGOCIO',W),('GENERA',W),('CONFIANZA?',A)],sub='Comenta **CONFIANZA** y revisamos tu proceso.',btn='Comenta CONFIANZA')
]
build('Confianza: por qué no te compran',S,B)

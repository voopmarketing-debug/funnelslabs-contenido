import os,sys
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(B))
from _motor_linkedin_3d import build
W,A='w','a'
def P(n,**k): return dict(n=n,pos=k.pop('pos'),**k)
S=[
 dict(t='hero',theme='dark',top=190,w=900,hs=112,tag='AGENCIAS',lines=[('EL SERVICIO',W),('RECURRENTE',A),('QUE LES FALTA',W),('A TUS CLIENTES',W)],sub='',
      img=P('altavoz',pos=dict(left='0px',bottom='0px',width='1080px',height='600px'),feather='t')),
 dict(t='text',theme='light',top=190,hs=118,lines=[('TUS ANUNCIOS',W),('TRAEN LEADS.',A),('TUS CLIENTES',W),('NO LOS ATIENDEN.',A)],
      img=P('laptop',pos=dict(right='0px',bottom='0px',width='1000px',height='740px'),feather='lt')),
 dict(t='hero',theme='lime',top=210,w=600,hs=118,lines=[('RESULTADO:',W),('EL CLIENTE',W),('CULPA A LOS',W),('ANUNCIOS',A),('Y CANCELA.',W)],sub='',
      img=P('busto-lima',pos=dict(right='0px',bottom='0px',height='960px',width='432px'),feather='l',matchbg=False)),
 dict(t='text',theme='dark',top=170,hs=100,lines=[('LA SOLUCIÓN:',A),('UN AGENTE DE IA',W),('EN EL WHATSAPP',W),('DE CADA CLIENTE.',W)],
      img=P('laptop-movil',pos=dict(left='0px',bottom='0px',width='1080px',height='790px'),feather='t')),
 dict(t='hero',theme='light',top=190,w=560,hs=122,lines=[('RESPONDE',W),('EN SEGUNDOS,',W),('CALIFICA',A),('Y AGENDA.',A)],sub='',
      img=P('astronauta',pos=dict(right='0px',bottom='0px',height='780px',width='585px'))),
 dict(t='hero',theme='dark',top=190,w=640,hs=96,lines=[('TÚ LO IMPLEMENTAS',W),('Y LO GESTIONAS',W),('DESDE UN SOLO',W),('PANEL.',A)],sub='',
      img=P('ajedrez',pos=dict(right='0px',bottom='0px',height='760px',width='360px'))),
 dict(t='hero',theme='light',top=190,w=560,hs=122,lines=[('LO COBRAS',W),('CADA MES,',A),('COMO UN',W),('SERVICIO MÁS.',W)],sub='',
      img=P('puzzle',pos=dict(right='0px',bottom='0px',height='760px',width='556px'))),
 dict(t='hero',theme='dark',top=190,w=700,hs=112,lines=[('MÁS CIERRES',W),('PARA TU CLIENTE',W),('= MÁS MESES',A),('DE RETENCIÓN',A),('PARA TI.',A)],sub='',
      img=P('arco',pos=dict(right='0px',top='0px',width='318px',height='1350px'),feather='l')),
 dict(t='cta',theme='dark',top=210,hs=130,w=640,lines=[('¿TIENES UNA',W),('AGENCIA?',A)],sub='Escríbeme **AGENCIA** y te cuento cómo funciona.',btn='Escríbeme AGENCIA',
      img=P('ajedrez',pos=dict(right='0px',bottom='0px',height='1000px',width='473px'))),
]
build('Agencias: el servicio recurrente que les falta a tus clientes',S,B)

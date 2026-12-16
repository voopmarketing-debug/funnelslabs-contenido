"""Historias de Instagram de Funnels Labs (1080x1920), formato 'responde esta historia con PALABRA'.
Cada historia = 3 slides: gancho -> valor -> CTA con campo de texto que se escribe solo.
Uso: python3 generar.py   (crea <slug>/carrusel.html; luego: node render.cjs)"""
import os
B=os.path.dirname(os.path.abspath(__file__))

CSS='''
@import url(img/montserrat.css);
*{box-sizing:border-box;margin:0;padding:0}
body{background:#222;display:flex;flex-direction:column;gap:40px;align-items:center;padding:40px;font-family:Montserrat,sans-serif}
.slide{position:relative;width:1080px;height:1920px;background:#0A0A0A;overflow:hidden;color:#fff}
.slide:before{content:"";position:absolute;inset:0;background:radial-gradient(900px 900px at 85% 18%,rgba(181,255,43,.16),transparent 70%),radial-gradient(800px 800px at 10% 95%,rgba(181,255,43,.09),transparent 70%)}
.slide:after{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:90px 90px;-webkit-mask-image:linear-gradient(180deg,transparent,#000 30%,#000 70%,transparent);mask-image:linear-gradient(180deg,transparent,#000 30%,#000 70%,transparent)}
.hd{position:absolute;left:84px;right:84px;top:270px;display:flex;align-items:center;justify-content:space-between;z-index:3}
.hd .l{display:flex;align-items:center;gap:20px;font-weight:700;font-size:34px;letter-spacing:.2px}
.hd .l img{width:68px;height:68px;border-radius:50%;object-fit:cover}
.hd .c{font-weight:600;font-size:30px;letter-spacing:6px;color:rgba(255,255,255,.55)}
.bd{position:absolute;left:84px;right:84px;top:480px;bottom:420px;z-index:3;display:flex;flex-direction:column;justify-content:center}
.tag{font-weight:700;font-size:28px;letter-spacing:7px;color:#B5FF2B;text-transform:uppercase;margin-bottom:34px}
h1{font-weight:800;font-size:112px;line-height:1.04;letter-spacing:-3px}
h1 b{color:#B5FF2B;font-weight:800}
.sub{margin-top:44px;font-weight:500;font-size:44px;line-height:1.3;color:rgba(255,255,255,.72)}
.rows{display:flex;flex-direction:column;gap:46px;margin-top:64px}
.row{display:flex;align-items:center;gap:36px}
.row .n{flex:none;width:96px;height:96px;border-radius:50%;background:#B5FF2B;color:#0A0A0A;font-weight:800;font-size:50px;display:flex;align-items:center;justify-content:center}
.row .t{font-weight:700;font-size:52px;line-height:1.15;letter-spacing:-1px}
.pill{display:inline-block;background:#B5FF2B;color:#0A0A0A;font-weight:800;border-radius:34px;padding:10px 52px 16px;margin:36px 0 30px;letter-spacing:-3px}
.lbl{font-weight:600;font-size:28px;letter-spacing:6px;color:rgba(255,255,255,.6);margin-bottom:26px}
.inp{height:124px;border:3px solid rgba(255,255,255,.55);border-radius:70px;display:flex;align-items:center;padding:0 52px;font-weight:800;font-size:60px;color:#B5FF2B;letter-spacing:1px}
.inp .cur{display:inline-block;width:30px;height:66px;background:#B5FF2B;margin-left:6px;border-radius:4px}
.inp i{font-style:normal}
.slide:not(.cta) .inp{display:none}
/* estático: el campo muestra las 2 primeras letras */
.inp i:nth-child(n+3){display:none}
.ft{position:absolute;left:84px;right:84px;bottom:360px;z-index:3;font-weight:600;font-size:28px;letter-spacing:5px;color:rgba(255,255,255,.4);text-transform:uppercase}
@keyframes up{from{opacity:0;transform:translateY(46px)}to{opacity:1;transform:none}}
@keyframes sh{to{opacity:1}}
@keyframes bl{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes pop{0%{transform:scale(.85);opacity:0}60%{transform:scale(1.05);opacity:1}100%{transform:scale(1);opacity:1}}
body.anim .a{opacity:0;animation:up .8s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:var(--d,.15s)}
body.anim .pill{opacity:0;animation:pop .7s ease-out forwards;animation-delay:var(--d,.4s)}
body.anim .inp i{display:inline;opacity:0;animation:sh 0s forwards;animation-delay:var(--d)}
body.anim .cur{animation:bl .9s steps(1) infinite}
'''

def esc(s): return s
def slide(n,total,cls,body,dur,handle='@funnelslabs'):
    return f'''<section class="slide {cls}" data-dur="{dur}">
<div class="hd"><div class="l"><img src="img/logo.png"><span>{handle}</span></div><div class="c">{n:02d} / {total:02d}</div></div>
<div class="bd">{body}</div>
</section>'''

def story(slug,palabra,tag,hook,puntos,sub_cta,hook_sub=''):
    letters=''.join(f'<i style="--d:{1.4+k*.42:.2f}s">{c}</i>' for k,c in enumerate(palabra))
    s1=f'<div class="tag a" style="--d:.1s">{tag}</div><h1 class="a" style="--d:.3s">{hook}</h1>'+(f'<div class="sub a" style="--d:.9s">{hook_sub}</div>' if hook_sub else '')
    rows=''.join(f'<div class="row a" style="--d:{.45+k*.35:.2f}s"><div class="n">{k+1}</div><div class="t">{t}</div></div>' for k,t in enumerate(puntos))
    s2=f'<div class="tag a" style="--d:.1s">{tag}</div><h1 class="a" style="--d:.25s" >{puntos_title(slug)}</h1><div class="rows">{rows}</div>'
    fs=148 if len(palabra)<=7 else 120
    s3=f'''<h1 class="a" style="--d:.1s;font-size:86px">Responde esta historia con</h1>
<div><span class="pill" style="font-size:{fs}px">{palabra}</span></div>
<h1 class="a" style="--d:.7s;font-size:64px">y te lo mando por DM.</h1>
<div class="sub a" style="--d:.9s;font-size:40px">{sub_cta}</div>
<div style="margin-top:70px"><div class="lbl a" style="--d:1s">↓ ESCRÍBELA AQUÍ ABAJO</div><div class="inp a" style="--d:1s">{letters}<span class="cur"></span></div></div>'''
    html=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Historia {palabra}</title><style>{CSS}</style></head><body>
{slide(1,3,'',s1,4)}
{slide(2,3,'',s2,5)}
{slide(3,3,'cta',s3,7)}
</body></html>'''
    d=os.path.join(B,slug); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'carrusel.html'),'w').write(html)
    # la carpeta img se comparte: enlace relativo
    link=os.path.join(d,'img')
    if not os.path.exists(link): os.symlink('../img',link)

TITLES={}
def puntos_title(slug): return TITLES[slug]

S=[
('01-kit','KIT','Ventas por WhatsApp','Cada mensaje sin responder es una venta que <b>se va.</b>',
 'Dentro del kit:',['La calculadora de lo que pierdes','Las 7 piezas de un agente que vende','Qué medir el primer mes'],
 'El kit para calcular cuánto pierdes por no responder a tiempo.'),
('02-anuncios','ANUNCIOS','Inteligencia de mercado','Tu competencia ya probó lo que tú <b>aún no.</b>',
 'En la guía aprendes a:',['Entrar a la Biblioteca de anuncios de Meta','Ver qué anuncios llevan meses activos','Convertir lo que ves en tu propia idea'],
 'La guía para espiar los anuncios de tu competencia, paso a paso.'),
('03-carrusel','CARRUSEL','Contenido con IA','Un carrusel por semana ya no toma <b>horas.</b>',
 'En la guía:',['Defines la idea','Claude arma el copy y las imágenes','Tú lo revisas y lo publicas'],
 'La guía para crear carruseles con IA, de la idea al post.'),
('04-skills','SKILLS','Claude para tu negocio','Tu Claude no sabe qué skills <b>existen.</b>',
 'Con find-skills:',['Le dices lo que necesitas','Ella busca la skill indicada','La instalas y la adaptas a tu negocio'],
 'La guía para instalar y adaptar find-skills en Claude.'),
('05-instagram','INSTAGRAM','Claude + Instagram','Tu Instagram ya tiene <b>respuestas.</b> Falta leerlas.',
 'En la guía:',['Conectas Claude a tu cuenta','Le pides que analice tus posts','Decides qué publicar con datos'],
 'La guía para conectar Claude a tu Instagram.'),
]
for slug,palabra,tag,hook,title,pts,sub in S:
    TITLES[slug]=title
    story(slug,palabra,tag,hook,pts,sub)
print('ok',len(S))

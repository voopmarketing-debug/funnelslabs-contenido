"""Historias de Instagram de Funnels Labs (1080x1920): UN solo video por oferta (lead magnet).
Todo el mensaje se ve desde el primer fotograma: oferta + portada del PDF + qué incluye + «Responde con PALABRA»;
el campo de texto se escribe solo. Uso: python3 generar.py && node render.cjs  -> <serie>/historia.mp4"""
import os
B=os.path.dirname(os.path.abspath(__file__))
CSS='''
@import url(img/montserrat.css);
*{box-sizing:border-box;margin:0;padding:0}
body{background:#222;font-family:Montserrat,sans-serif}
.slide{position:relative;width:1080px;height:1920px;background:#0A0A0A;overflow:hidden;color:#fff}
.slide:before{content:"";position:absolute;inset:0;background:radial-gradient(900px 900px at 80% 38%,rgba(181,255,43,.20),transparent 70%),radial-gradient(800px 800px at 8% 96%,rgba(181,255,43,.10),transparent 70%)}
.slide:after{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:90px 90px;-webkit-mask-image:linear-gradient(180deg,transparent,#000 30%,#000 70%,transparent);mask-image:linear-gradient(180deg,transparent,#000 30%,#000 70%,transparent)}
.hd{position:absolute;left:84px;right:84px;top:262px;display:flex;align-items:center;justify-content:space-between;z-index:3}
.hd .l{display:flex;align-items:center;gap:20px;font-weight:700;font-size:34px}
.hd .l img{width:68px;height:68px;border-radius:50%}
.bdg{background:#B5FF2B;color:#0A0A0A;font-weight:800;font-size:27px;letter-spacing:3px;border-radius:40px;padding:12px 30px;text-transform:uppercase}
.bd{position:absolute;left:84px;right:84px;top:392px;bottom:300px;z-index:3;display:flex;flex-direction:column;justify-content:space-between}
h1{font-weight:800;font-size:82px;line-height:1.04;letter-spacing:-2.5px}
h1 b{color:#B5FF2B;font-weight:800}
.mid{display:flex;align-items:center;gap:44px}
.cv{position:relative;flex:none;width:330px;height:467px;border-radius:12px;overflow:hidden;border:2px solid rgba(255,255,255,.18);box-shadow:0 40px 80px rgba(0,0,0,.65),0 0 110px rgba(181,255,43,.28);transform:rotate(-4deg);animation:flo 4s ease-in-out infinite}
.cv img{width:100%;height:100%;display:block}
.cv:after{content:"";position:absolute;top:-20%;bottom:-20%;width:45%;left:-60%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.28),transparent);transform:skewX(-18deg);animation:sheen 4s ease-in-out infinite}
.its{display:flex;flex-direction:column;gap:34px}
.it{display:flex;gap:24px;align-items:flex-start}
.it svg{flex:none;width:54px;height:54px;margin-top:2px;animation:pop 4s ease-out infinite;animation-delay:var(--d)}
.it span{font-weight:700;font-size:40px;line-height:1.14;letter-spacing:-.6px}
.cta{display:flex;flex-direction:column}
.q{font-weight:800;font-size:46px;letter-spacing:-1px}
.row{display:flex;align-items:center;gap:30px;margin:14px 0 26px}
.pill{background:#B5FF2B;color:#0A0A0A;font-weight:800;border-radius:30px;padding:6px 40px 12px;letter-spacing:-3px;line-height:1.1;animation:pul 1.6s ease-in-out infinite}
.row .t{font-weight:700;font-size:42px;line-height:1.12;letter-spacing:-.8px}
.lbl{font-weight:600;font-size:26px;letter-spacing:6px;color:rgba(255,255,255,.6);margin-bottom:16px}
.inp{height:112px;border:3px solid rgba(255,255,255,.55);border-radius:60px;display:flex;align-items:center;padding:0 48px;font-weight:800;font-size:56px;color:#B5FF2B;letter-spacing:1px}
.inp i{font-style:normal;display:inline-block;max-width:0;overflow:hidden;white-space:nowrap;animation:sh 0s forwards;animation-delay:var(--d)}
.cur{display:inline-block;width:28px;height:60px;background:#B5FF2B;margin-left:6px;border-radius:4px;animation:bl .9s steps(1) infinite}
@keyframes flo{0%,100%{transform:rotate(-4deg) translateY(0)}50%{transform:rotate(-2deg) translateY(-14px)}}
@keyframes sheen{0%,35%{left:-60%}75%,100%{left:130%}}
@keyframes pop{0%,100%{transform:scale(1)}8%{transform:scale(1.28)}18%{transform:scale(1)}}
@keyframes pul{0%,100%{transform:scale(1)}50%{transform:scale(1.045)}}
@keyframes sh{to{max-width:1.2em}}
@keyframes bl{0%,49%{opacity:1}50%,100%{opacity:0}}
'''
CHK='<svg viewBox="0 0 54 54"><circle cx="27" cy="27" r="27" fill="#B5FF2B"/><path d="M15 28l8 8 17-18" fill="none" stroke="#0A0A0A" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def serie(slug,palabra,badge,head,items,cover):
    letters=''.join(f'<i style="--d:{1.2+k*.42:.2f}s">{c}</i>' for k,c in enumerate(palabra))
    its=''.join(f'<div class="it" style="--d:{.4+k*.45:.2f}s">{CHK}<span>{t}</span></div>' for k,t in enumerate(items))
    fs=132 if len(palabra)<=7 else 100
    html=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Historia {palabra}</title><style>{CSS}</style></head><body>
<section class="slide" data-dur="8">
<div class="hd"><div class="l"><img src="img/logo.png"><span>@funnelslabs</span></div><div class="bdg">{badge}</div></div>
<div class="bd">
<h1>{head}</h1>
<div class="mid"><div class="cv"><img src="img/{cover}"></div><div class="its">{its}</div></div>
<div class="cta"><div class="q">Responde esta historia con</div>
<div class="row"><div class="pill" style="font-size:{fs}px">{palabra}</div><div class="t">y te lo mando<br>por DM.</div></div>
<div class="lbl">↓ ESCRÍBELA AQUÍ ABAJO</div><div class="inp">{letters}<span class="cur"></span></div></div>
</div></section></body></html>'''
    d=os.path.join(B,slug); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'historia.html'),'w').write(html)
    link=os.path.join(d,'img')
    if not os.path.lexists(link): os.symlink('../img',link)
S=[
('01-kit','KIT','Kit gratis · 5 págs.','Calcula cuánto <b>pierdes</b> por no responder a tiempo',
 ['Tu calculadora de ventas perdidas','Las 7 piezas de un agente que vende','Qué medir tu primer mes'],'cov-kit.png'),
('02-anuncios','ANUNCIOS','Guía gratis · 7 págs.','<b>Espía</b> los anuncios de tu competencia',
 ['Cómo entrar y configurar la Biblioteca de Meta','Cómo leer un anuncio como estratega','Convierte lo que ves en ideas tuyas'],'cov-anuncios.png'),
('03-carrusel','CARRUSEL','Guía gratis · 9 págs.','Crea <b>carruseles</b> con IA, de la idea al post',
 ['Estructura y textos con Claude','7 ideas de imágenes con su prompt','Plantilla para el texto del post'],'cov-carrusel.png'),
('04-skills','SKILLS','Guía gratis · 7 págs.','Enséñale a Claude lo que tu <b>negocio</b> necesita',
 ['Instala find-skills paso a paso','Revisa la seguridad antes de instalar','Adáptala con tus propias reglas'],'cov-skills.png'),
('05-instagram','INSTAGRAM','Guía gratis · 7 págs.','Conecta <b>Claude</b> a tu Instagram',
 ['Pasa tu cuenta a profesional','Elige y conecta el conector','Tus primeros mensajes para probarlo'],'cov-instagram.png'),
]
for s in S: serie(*s)
print('ok',len(S))

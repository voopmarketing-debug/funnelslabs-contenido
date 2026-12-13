"""Motor del estilo LinkedIn 3D de Funnels Labs (referencias: estilo/linkedin-3d/ref). 1080x1350.
Titulares en Barlow Condensed MAYÚSCULAS, mezcla blanco/negro + lima; alterna fondos oscuro / claro / lima; imágenes 3D de estilo/linkedin-3d/img.
Uso: build(nombre, slides, carpeta_del_carrusel).  Cada slide es un dict (ver SLIDE_TYPES). Marcado: **texto** = lima."""
import os, re, html, json
import numpy as np
from PIL import Image
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','estilo','linkedin-3d','img')
INFO=json.load(open(os.path.join(ROOT,'info.json')))
LIME='#B5FF2B'; LIME_ON_LIGHT='#9BD40F'
THEME={'dark':dict(bg='#0b0d0c',fg='#ffffff',mut='#a9aca6',ac=LIME,line='rgba(255,255,255,.16)'),
       'light':dict(bg='#f2f1ec',fg='#0b0d0c',mut='#5d605a',ac=LIME_ON_LIGHT,line='rgba(0,0,0,.14)'),
       'lime':dict(bg=LIME,fg='#0b0d0c',mut='#2d3a07',ac='#0b0d0c',line='rgba(0,0,0,.25)')}
LOGO='<svg viewBox="0 0 60 64" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"><rect x="4" y="4" width="52" height="16" rx="8"/><rect x="14" y="28" width="32" height="14" rx="7"/><circle cx="30" cy="55" r="5.5" fill="currentColor" stroke="none"/></svg>'
ARROW='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def md(t): return re.sub(r'\*\*(.+?)\*\*',r'<b class="a">\1</b>',html.escape(t).replace('\n','<br>'))
def nwords(*p):
    t=re.sub(r'\*\*','',' '.join(x for x in p if x)); return len(re.findall(r"[\wÁÉÍÓÚÜÑáéíóúüñ$%€.,:;¿?¡!«»“”/×=→+-]+",t))
def img_bg(name):
    im0=Image.open(os.path.join(ROOT,name+'.png'))
    if im0.mode=='RGBA' and im0.getchannel('A').getextrema()[0]<250: return None   # PNG con transparencia: usa el fondo del tema
    im=im0.convert('RGB'); a=np.array(im)[:14].reshape(-1,3); return '#%02x%02x%02x'%tuple(np.median(a,0).astype(int))
def image(s):
    i=s.get('img')
    if not i: return ''
    st=''.join(f'{k}:{v};' for k,v in i['pos'].items())
    fe=i.get('feather','lt'); layers=[]
    if 'l' in fe: layers.append('linear-gradient(90deg,transparent 0,#000 16%)')
    if 't' in fe: layers.append('linear-gradient(180deg,transparent 0,#000 14%)')
    if 'r' in fe: layers.append('linear-gradient(270deg,transparent 0,#000 12%)')
    if 'b' in fe: layers.append('linear-gradient(0deg,transparent 0,#000 12%)')
    m=','.join(layers) or 'linear-gradient(#000,#000)'
    return f'<div class="im" style="{st}background-image:url(../../estilo/linkedin-3d/img/{i["n"]}.png);-webkit-mask-image:{m};mask-image:{m};-webkit-mask-composite:source-in;mask-composite:intersect"></div>'
def head(lines,size,color_a=True):
    out=''
    for t,c in lines: out+=f'<span class="{"a" if c=="a" else ""}">{html.escape(t)}</span><br>'
    return f'<h1 style="font-size:{size}px">{out}</h1>'
def slide(s,i,n):
    th=s.get('theme','dark'); T=THEME[th]
    bg=(img_bg(s['img']['n']) if (s.get('img') and s.get('matchbg',True) and th!='lime') else None) or T['bg']
    t=s['t']; body=''; w=0
    top=s.get('top',150)
    if t=='hero':
        tag=f'<div class="tag">{html.escape(s["tag"])}</div>' if s.get('tag') else ''
        body=f'<div class="blk" style="top:{top}px;width:{s.get("w",600)}px">{tag}{head(s["lines"],s.get("hs",118))}<p class="sb" style="font-size:{s.get("ss",30)}px">{md(s.get("sub",""))}</p></div>'
        w=nwords(s.get('tag',''),*[l[0] for l in s['lines']],s.get('sub',''))
    elif t=='text':
        tg=f'<div class="tag">{html.escape(s["tag"])}</div>' if s.get('tag') else ''
        body=f'<div class="blk" style="top:{top}px;width:{s.get("w",900)}px">{tg}{head(s["lines"],s.get("hs",118))}<p class="sb" style="font-size:{s.get("ss",34)}px">{md(s.get("sub",""))}</p></div>'
        w=nwords(s.get('tag',''),*[l[0] for l in s['lines']],s.get('sub',''))
    elif t=='step':
        body=(f'<div class="blk" style="top:{top}px;width:900px"><div class="tag">{html.escape(s["step"])}</div>{head(s["lines"],s.get("hs",120))}'
              f'<div class="card"><small>{html.escape(s["exlabel"])}</small><span>{md(s["ex"])}</span></div></div>')
        w=nwords(s['step'],*[l[0] for l in s['lines']],s['exlabel'],s['ex'])
    elif t=='piece':
        body=(f'<div class="blk" style="top:{top}px;width:{s.get("w",900)}px"><div class="idx">{s["idx"]}</div>{head(s["lines"],s.get("hs",210))}'
              f'<p class="sb" style="font-size:{s.get("ss",40)}px;max-width:{s.get("sw",560)}px">{md(s["sub"])}</p></div>')
        w=nwords(*[l[0] for l in s['lines']],s['sub'])
    elif t=='chat':
        msgs=s.get('msgs') or [dict(who=s['who'],msg=s['msg'],chip=s.get('chip'),it=s.get('it'))]
        bub=''; dl=.9
        for x in msgs:
            who='PACIENTE' if x['who']=='p' else 'AGENTE DE IA'
            chip=f'<span class="chip">{html.escape(x["chip"])}</span>' if x.get('chip') else ''
            cls=f'bub {x["who"]}'+(' it' if x.get('it') else '')
            ty=('<div class="ty" style="--d:%.2fs"><div class="dots"><span></span><span></span><span></span></div></div>'%dl) if x['who']=='a' else ''
            bub+=f'<div class="wh {x["who"]}" style="--d:{dl:.2f}s">{who}</div>{ty}<div class="{cls}" style="--d:{dl:.2f}s">{chip}{md(x["msg"])}</div>'
            dl+=1.8
        body=(f'<div class="blk" style="top:{top}px;width:900px"><div class="tag">{html.escape(s["label"])}</div></div>'
              f'<div class="chat"><div class="hd"><div class="av">{LOGO}</div><div><b>{html.escape(s["clinic"])}</b><span>en línea</span></div></div>'
              f'<div class="bd">{bub}</div></div>')
        w=nwords(s['label'],*[(x.get('chip') or '')+' '+x['msg'] for x in msgs])
    elif t=='cta':
        body=(f'<div class="blk" style="top:{top}px;width:{s.get("w",640)}px">{head(s["lines"],s.get("hs",120))}<p class="sb" style="font-size:{s.get("ss",34)}px">{md(s.get("sub",""))}</p>'
              f'<div class="btn">{html.escape(s["btn"])}<i>{ARROW}</i></div></div>')
        w=nwords(*[l[0] for l in s['lines']],s.get('sub',''),s['btn'])
    dur=(dl+2.4) if t=='chat' else (4.2 if t=='cta' else 3.6)
    arrow='' if t=='cta' else f'<div class="go">{ARROW}</div>'
    micro='Sistema de ventas<br>llave en mano.'
    return (f'<section class="slide th-{th}" data-dur="{dur:.1f}" style="background:{bg};--bg:{bg};--fg:{T["fg"]};--mut:{T["mut"]};--ac:{T["ac"]};--line:{T["line"]}">'
            f'{image(s)}<div class="lg"><i>{LOGO}</i>FUNNELS LABS</div><div class="mi">{micro}</div>{body}'
            f'<div class="pg">{i:02d} / {n:02d}</div>{arrow}</section>'), w
ANIM='''
.ty{display:none}
@keyframes rise{from{opacity:0;transform:translateY(70px)}to{opacity:1;transform:none}}
@keyframes fadeup{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:none}}
@keyframes imin{from{opacity:0;transform:translateY(90px) scale(.9)}to{opacity:1;transform:none}}
@keyframes flo{from{transform:translateY(0) rotate(0)}to{transform:translateY(-26px) rotate(1.8deg)}}
@keyframes clipin{from{clip-path:inset(100% 0 0 0);transform:scale(1.18)}to{clip-path:inset(0 0 0 0);transform:none}}
@keyframes slidel{from{opacity:0;transform:translateX(-140px)}to{opacity:1;transform:none}}
@keyframes wipe{from{transform:translateX(0)}to{transform:translateX(101%)}}
@keyframes pop{from{opacity:0;transform:scale(.55) translateY(30px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes tyk{0%{opacity:0}12%{opacity:1}88%{opacity:1}100%{opacity:0}}
@keyframes dot{from{transform:translateY(0);opacity:.45}to{transform:translateY(-10px);opacity:1}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}
@keyframes nudge{0%,100%{transform:translateX(0)}50%{transform:translateX(10px)}}
.anim .sb,.anim .tag,.anim .card,.anim .idx{animation:fadeup .7s ease 1s both}
.anim .btn{animation:fadeup .7s ease 1.1s both,pulse 1.6s ease-in-out 2s infinite}
.anim .go{animation:nudge 1.2s ease-in-out infinite}
.anim .lg,.anim .mi,.anim .pg{animation:fade .6s ease both}
.ty{height:0;position:relative;align-self:flex-end}.anim .ty{display:block;animation:tyk 1s linear calc(var(--d) - 1s) both}
.ty .dots{position:absolute;right:30px;bottom:-62px;display:flex;gap:10px;z-index:2}
.ty .dots span{width:18px;height:18px;border-radius:50%;background:#B5FF2B;animation:dot .5s ease-in-out infinite alternate}
.ty .dots span:nth-child(2){animation-delay:.15s}.ty .dots span:nth-child(3){animation-delay:.3s}
.anim.mo-float .im{animation:imin 1s cubic-bezier(.2,.8,.2,1) both,flo 4.2s ease-in-out 1s infinite alternate}
.anim.mo-float h1 span{animation:rise .8s cubic-bezier(.2,.8,.2,1) calc(.2s + .14s*var(--i,1)) both}
.anim.mo-chat .im{animation:imin 1s cubic-bezier(.2,.8,.2,1) both}
.anim.mo-chat h1 span{animation:rise .7s cubic-bezier(.2,.8,.2,1) calc(.15s + .12s*var(--i,1)) both}
.anim.mo-chat .bub{animation:pop .5s cubic-bezier(.2,1.3,.4,1) var(--d) both}
.anim.mo-chat .bub.p{transform-origin:left bottom}.anim.mo-chat .bub.a{transform-origin:right bottom}
.anim.mo-chat .wh{animation:fade .4s ease var(--d) both}
.anim.mo-chat .chat{animation:fadeup .6s ease .1s both}
.anim.mo-push .slide::after{content:"";position:absolute;inset:0;background:#B5FF2B;z-index:20;animation:wipe .75s cubic-bezier(.7,0,.2,1) both}
.anim.mo-push .th-lime::after{background:#0b0d0c}
.anim.mo-push .im{animation:clipin 1.2s cubic-bezier(.7,0,.2,1) .35s both}
.anim.mo-push h1 span{animation:slidel .7s cubic-bezier(.2,.8,.2,1) calc(.5s + .13s*var(--i,1)) both}
h1 span:nth-of-type(1){--i:1}
h1 span:nth-of-type(2){--i:2}
h1 span:nth-of-type(3){--i:3}
h1 span:nth-of-type(4){--i:4}
h1 span:nth-of-type(5){--i:5}
h1 span:nth-of-type(6){--i:6}
h1 span:nth-of-type(7){--i:7}
h1 span:nth-of-type(8){--i:8}
h1 span:nth-of-type(9){--i:9}
'''
CSS='''*{box-sizing:border-box;margin:0;padding:0}
@page{size:1080px 1350px;margin:0}
body{background:#222;display:flex;flex-direction:column;align-items:center;gap:40px;padding:40px 0;font-family:"Inter",Arial,sans-serif;-webkit-font-smoothing:antialiased}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;color:var(--fg);page-break-after:always;break-after:page}
.a{color:var(--ac);font-weight:inherit}
.th-lime .a{color:#fff;-webkit-text-stroke:0}
.im{position:absolute;background-repeat:no-repeat;background-size:100% 100%;z-index:1}
.lg{position:absolute;left:64px;top:54px;z-index:6;display:flex;align-items:center;gap:14px;font-weight:800;font-size:23px;letter-spacing:.08em}
.lg i{display:block;width:34px;height:36px;color:var(--ac)}.th-lime .lg i{color:#0b0d0c}
.mi{position:absolute;right:64px;top:50px;z-index:6;text-align:right;font-size:20px;line-height:1.3;color:var(--mut);font-weight:500}
.blk{position:absolute;left:64px;z-index:5}
h1{font-family:"Barlow Condensed","Inter",sans-serif;font-weight:800;text-transform:uppercase;line-height:.9;letter-spacing:-.005em}
h1 span{display:inline-block}
.sb{margin-top:34px;font-weight:500;line-height:1.3;color:var(--mut);max-width:620px}
.sb b{color:var(--fg);font-weight:700}
.tag{display:inline-block;font-weight:800;font-size:22px;letter-spacing:.2em;text-transform:uppercase;border:2px solid var(--ac);color:var(--ac);border-radius:99px;padding:9px 24px;margin-bottom:34px}
.th-lime .tag{border-color:#0b0d0c;color:#0b0d0c}
.idx{font-family:"Barlow Condensed",sans-serif;font-weight:700;font-size:38px;letter-spacing:.12em;color:var(--mut);margin-bottom:6px}
.card{margin-top:44px;display:inline-block;border:2px solid var(--line);border-radius:26px;padding:26px 38px;background:rgba(255,255,255,.05)}
.th-light .card{background:rgba(0,0,0,.04)}
.card small{display:block;font-weight:700;font-size:21px;letter-spacing:.2em;text-transform:uppercase;color:var(--mut);margin-bottom:10px}
.card span{font-family:"Barlow Condensed",sans-serif;font-weight:800;font-size:76px;line-height:1;text-transform:uppercase;color:var(--ac)}
.btn{margin-top:46px;display:inline-flex;align-items:center;gap:22px;background:#B5FF2B;color:#0b0d0c;border-radius:99px;padding:20px 22px 20px 38px;font-weight:800;font-size:30px;letter-spacing:.04em;text-transform:uppercase}
.btn i{width:58px;height:58px;border-radius:50%;background:#0b0d0c;color:#B5FF2B;display:flex;align-items:center;justify-content:center;padding:14px}
.go{position:absolute;right:64px;bottom:56px;z-index:6;width:68px;height:68px;border-radius:50%;background:#B5FF2B;color:#0b0d0c;display:flex;align-items:center;justify-content:center;padding:17px}
.th-lime .go{background:#0b0d0c;color:#B5FF2B}
.pg{position:absolute;left:64px;bottom:66px;z-index:6;font-weight:700;font-size:21px;letter-spacing:.18em;color:var(--mut)}
.chat{position:absolute;left:64px;right:64px;top:300px;z-index:5;border-radius:44px;background:#131615;border:2px solid rgba(255,255,255,.12);overflow:hidden}
.chat .hd{display:flex;align-items:center;gap:20px;padding:28px 36px;background:#181c1a;border-bottom:2px solid rgba(255,255,255,.08);color:#fff}
.chat .av{width:68px;height:68px;border-radius:50%;background:#222826;display:flex;align-items:center;justify-content:center;padding:15px;color:#B5FF2B}
.chat .hd b{display:block;font-size:30px;font-weight:700}.chat .hd span{font-size:22px;color:#B5FF2B;font-weight:600}
.chat .bd{padding:70px 40px 90px;display:flex;flex-direction:column;min-height:680px;justify-content:center}
.bub{max-width:88%;padding:30px 36px;border-radius:34px;font-size:42px;font-weight:600;line-height:1.25;letter-spacing:-.015em}
.bub.p{align-self:flex-start;background:#232827;border-bottom-left-radius:8px;color:#f2f2ec}
.bub.a{align-self:flex-end;background:#B5FF2B;color:#0b0d0c;border-bottom-right-radius:8px}
.bub .chip{display:block;font-size:26px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;opacity:.65;margin-bottom:10px}
.bub.it{font-style:italic;font-weight:500}
.wh{font-size:21px;font-weight:700;letter-spacing:.18em;color:#8b908a;margin:30px 0 12px}.wh.a{text-align:right}.wh:first-child{margin-top:0}
@media print{body{background:none;padding:0;gap:0;display:block}.slide{margin:0}}
'''
def build(name, slides, base, limit=25, motion=None):
    os.chdir(base); n=len(slides); out=[]; rep=[]
    for i,s in enumerate(slides,1):
        h,w=slide(s,i,n); out.append(h); rep.append(w)
    fonts='<link rel="stylesheet" href="../_fonts/inter.css"><link rel="stylesheet" href="../_fonts/barlow-condensed.css">'
    open('carrusel.html','w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{html.escape(name)}</title>{fonts}<style>{CSS}{ANIM}</style></head><body class="{('mo-'+motion) if motion else ''}">{"".join(out)}</body></html>')
    over=[(i,w) for i,w in enumerate(rep,1) if w>limit]
    print(name,'palabras:',rep,'| >',limit,':',over or 'ninguna')

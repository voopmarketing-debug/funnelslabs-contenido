"""Motor de carruseles de LinkedIn de Funnels Labs: 1080x1350, fondo #0A0A0A, acento lima #B5FF2B, Inter.
Cada carrusel define `slides` (lista de dicts) y llama a build(nombre, slides, carpeta). Marcado: **texto** = resaltado en lima."""
import os, re, html
LOGO='<svg viewBox="0 0 60 64" fill="none" stroke="#B5FF2B" stroke-width="5" stroke-linecap="round"><rect x="4" y="4" width="52" height="16" rx="8"/><rect x="14" y="28" width="32" height="14" rx="7"/><circle cx="30" cy="55" r="5.5" fill="#B5FF2B" stroke="none"/></svg>'
def md(t): return re.sub(r'\*\*(.+?)\*\*',r'<b class="l">\1</b>',html.escape(t).replace('\n','<br>'))
def words(*parts):
    t=' '.join(p for p in parts if p); t=re.sub(r'\*\*','',t); return len(re.findall(r"[\wÁÉÍÓÚÜÑáéíóúüñ$%€.,:;¿?¡!«»“”/×=→+-]+",t))
CSS='''*{box-sizing:border-box;margin:0;padding:0}
@page{size:1080px 1350px;margin:0}
body{background:#222;display:flex;flex-direction:column;align-items:center;gap:40px;padding:40px 0;font-family:"Inter",Arial,sans-serif;-webkit-font-smoothing:antialiased}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;background:#0A0A0A;color:#fff;page-break-after:always;break-after:page}
.slide::before{content:"";position:absolute;right:-260px;top:-260px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(181,255,43,.13),rgba(181,255,43,0) 68%)}
.l{color:#B5FF2B;font-weight:inherit}
.in{position:absolute;left:84px;right:84px;top:130px;bottom:190px;display:flex;flex-direction:column;justify-content:center}
.top{align-items:flex-start;justify-content:flex-start;padding-top:40px}
.tag{align-self:flex-start;font-weight:800;font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:#0A0A0A;background:#B5FF2B;border-radius:99px;padding:12px 28px;margin-bottom:46px}
.tag.o{background:transparent;color:#B5FF2B;border:2px solid #B5FF2B}
.h1{font-weight:800;font-size:88px;line-height:1.04;letter-spacing:-.035em}
.sub{margin-top:38px;font-weight:500;font-size:42px;line-height:1.25;color:#b9b9b2}
.st{font-weight:800;font-size:84px;line-height:1.08;letter-spacing:-.035em}
.q{font-weight:800;font-size:72px;line-height:1.1;letter-spacing:-.03em}
.ex{margin-top:56px;border:2px solid rgba(181,255,43,.55);border-radius:28px;padding:34px 40px;background:rgba(181,255,43,.07);font-weight:800;font-size:60px;letter-spacing:-.02em;color:#B5FF2B;line-height:1.12}
.ex small{display:block;font-weight:600;font-size:26px;letter-spacing:.16em;text-transform:uppercase;color:#9b9b94;margin-bottom:14px}
.big{font-weight:900;font-size:150px;line-height:1;letter-spacing:-.05em;color:#B5FF2B}
.idx{font-weight:800;font-size:34px;letter-spacing:.14em;color:#8a8a84;margin-bottom:26px}
.lab{font-weight:900;font-size:128px;line-height:1;letter-spacing:-.05em}
.desc{margin-top:40px;font-weight:500;font-size:52px;line-height:1.22;color:#d6d6cf;letter-spacing:-.015em}
.pill{display:inline-block;background:#B5FF2B;color:#0A0A0A;border-radius:26px;padding:4px 34px 10px;margin-top:20px;font-weight:900;letter-spacing:-.03em}
.ctaq{font-weight:800;font-size:70px;line-height:1.1;letter-spacing:-.03em}
.ctab{margin-top:54px;font-weight:700;font-size:44px;line-height:1.25;color:#d6d6cf}
.note{margin-top:34px;font-size:36px;font-weight:500;color:#8f8f88;font-style:italic}
.chat{position:absolute;left:60px;right:60px;top:150px;bottom:190px;border-radius:40px;background:#101010;border:1.5px solid rgba(255,255,255,.1);overflow:hidden;display:flex;flex-direction:column}
.chat .hd{display:flex;align-items:center;gap:20px;padding:26px 34px;background:#151515;border-bottom:1.5px solid rgba(255,255,255,.08)}
.chat .av{width:64px;height:64px;border-radius:50%;background:#1e1e1e;display:flex;align-items:center;justify-content:center;padding:13px}
.chat .hd b{display:block;font-size:30px;font-weight:700}.chat .hd span{font-size:22px;color:#B5FF2B;font-weight:600}
.chat .bd{flex:1;display:flex;flex-direction:column;justify-content:center;padding:40px 36px;gap:22px}
.who{font-size:24px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#8a8a84}.who.r{text-align:right}
.bub{max-width:82%;padding:30px 36px;border-radius:30px;font-size:46px;font-weight:600;line-height:1.28;letter-spacing:-.015em}
.bub.p{align-self:flex-start;background:#1d1d1d;border-bottom-left-radius:8px;color:#f2f2ec}
.bub.a{align-self:flex-end;background:#B5FF2B;color:#0A0A0A;border-bottom-right-radius:8px}
.bub .chip{display:block;font-size:26px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;opacity:.65;margin-bottom:10px}
.bub.it{font-style:italic;font-weight:500;opacity:.9}
.ft{position:absolute;left:84px;right:84px;bottom:58px;display:flex;align-items:center;justify-content:space-between;color:#8a8a84;font-weight:600;font-size:26px;letter-spacing:.04em}
.ft .lg{display:flex;align-items:center;gap:16px;color:#e9e9e2;font-weight:800;letter-spacing:.02em}.ft .lg svg{width:36px;height:38px}
.ft .nx{color:#B5FF2B;font-weight:700}
@media print{body{background:none;padding:0;gap:0;display:block}.slide{margin:0}}
'''
def slide_html(s,i,n):
    t=s['t']; body=''; w=0
    if t=='cover':
        body=f'<div class="in"><div class="tag">{html.escape(s["tag"])}</div><div class="h1">{md(s["title"])}</div><div class="sub">{md(s["sub"])}</div></div>'; w=words(s['title'],s['sub'])
    elif t=='statement':
        body=f'<div class="in"><div class="st">{md(s["text"])}</div></div>'; w=words(s['text'])
    elif t=='step':
        body=f'<div class="in"><div class="tag o">{html.escape(s["step"])}</div><div class="q">{md(s["q"])}</div><div class="ex"><small>{html.escape(s["exlabel"])}</small>{md(s["ex"])}</div></div>'; w=words(s['step'],s['q'],s['exlabel'],s['ex'])
    elif t=='result':
        body=f'<div class="in"><div class="tag o">{html.escape(s["step"])}</div><div class="q">{md(s["q"])}</div><div class="ex"><small>{html.escape(s["exlabel"])}</small>{md(s["ex"])}</div></div>'; w=words(s['step'],s['q'],s['exlabel'],s['ex'])
    elif t=='piece':
        body=f'<div class="in"><div class="idx">{s["idx"]}</div><div class="lab">{md(s["label"])}</div><div class="desc">{md(s["desc"])}</div></div>'; w=words(s['label'],s['desc'])
    elif t=='cta':
        kw=f'<div class="pill" style="font-size:{s.get("kwsize",120)}px">{html.escape(s["kw"])}</div>' if s.get('kw') else ''
        body=f'<div class="in"><div class="ctaq">{md(s["q"])}</div>{kw}<div class="ctab">{md(s.get("b",""))}</div></div>'; w=words(s['q'],s.get('kw',''),s.get('b',''))
    elif t=='note':
        body=f'<div class="in"><div class="st">{md(s["text"])}</div><div class="note">{md(s["note"])}</div></div>'; w=words(s['text'],s['note'])
    elif t=='chat':
        who='PACIENTE' if s['who']=='p' else 'AGENTE DE IA'
        chip=f'<span class="chip">{html.escape(s["chip"])}</span>' if s.get('chip') else ''
        cls=f'bub {s["who"]}'+(' it' if s.get('it') else '')
        body=(f'<div class="chat"><div class="hd"><div class="av">{LOGO}</div><div><b>{html.escape(s["clinic"])}</b><span>en línea</span></div></div>'
              f'<div class="bd"><div class="who {"r" if s["who"]=="a" else ""}">{html.escape(s["label"])} · {who}</div><div class="{cls}">{chip}{md(s["msg"])}</div></div></div>')
        w=words(s['label'],s.get('chip',''),s['msg'])
    foot=f'<div class="ft"><div class="lg">{LOGO}Funnels Labs</div><div class="nx">{i}/{n}</div></div>'
    return f'<section class="slide">{body}{foot}</section>', w
def build(name, slides, base, limit=25):
    os.chdir(base); n=len(slides); out=[]; report=[]
    for i,s in enumerate(slides,1):
        h,w=slide_html(s,i,n); out.append(h); report.append(w)
    doc=f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{html.escape(name)}</title><link rel="stylesheet" href="../_fonts/inter.css"><style>{CSS}</style></head><body>{"".join(out)}</body></html>'
    open('carrusel.html','w').write(doc)
    over=[(i,w) for i,w in enumerate(report,1) if w>limit]
    print(name,'palabras por slide:',report,'| pasan de',limit,':',over or 'ninguna')

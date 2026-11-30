# Infográficos do LinkedIn no padrão da marca Ritter (template Tweet: avatar, selo, Instrument Sans, verdes),
# com a ideia desenhada como nas referências (gargalo, rosca, dois círculos). Precisa de avatar.jpg na mesma pasta.
import math, random
PAL={'light':dict(bg='#F8F8F6',txt='#252F25',sup='#667266',line='#D7D7C9',soft='#E4E4D2'),'dark':dict(bg='#252F25',txt='#F8F8F6',sup='#ABB9AB',line='#445644',soft='#3A4A3A')}
def page(mode,title,svg,end):
    c=PAL[mode]
    return f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>body{{margin:0}}
.p{{width:1080px;height:1350px;background:{c['bg']};color:{c['txt']};font-family:'Instrument Sans',sans-serif;display:flex;align-items:center;justify-content:center}}
.in{{width:864px;display:flex;flex-direction:column;gap:52px}}
.hd{{display:flex;align-items:center;gap:22px}}
.hd img{{width:92px;height:92px;border-radius:50%;object-fit:cover}}
.nm{{display:flex;align-items:center;gap:10px;font-weight:600;font-size:32px}}
.sb{{font-size:26px;color:{c['sup']};margin-top:4px}}
h1{{margin:0;font-weight:600;font-size:52px;line-height:1.2;letter-spacing:-.01em}}
.end{{font-size:34px;line-height:1.35;font-weight:500}}
</style></head><body><div class="p"><div class="in">
<div class="hd"><img src="avatar.jpg"><div><div class="nm">Mateus Ritter<svg width="28" height="28" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#4193EF"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#FFF" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class="sb">Posicionamento para SaaS B2B</div></div></div>
<h1>{title}</h1>
<div>{svg}</div>
<div class="end">{end}</div>
</div></div></body></html>'''
def shape(kind,x,y,s,fill):
    if kind=='c': return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s}" fill="{fill}"/>'
    if kind=='s': return f'<rect x="{x-s:.1f}" y="{y-s:.1f}" width="{2*s}" height="{2*s}" rx="3" fill="{fill}" transform="rotate({random.randint(-15,15)} {x:.1f} {y:.1f})"/>'
    return f'<polygon points="{x:.1f},{y-s*1.1:.1f} {x+s:.1f},{y+s*.8:.1f} {x-s:.1f},{y+s*.8:.1f}" fill="{fill}"/>'
def T(x,y,t,c,a='middle',w=400,s=26,col=None): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Instrument Sans" font-size="{s}" font-weight="{w}" fill="{col or c["txt"]}">{t}</text>'
def gargalo(mode):
    random.seed(4); c=PAL[mode]; ink=c['txt']
    els=[f'<path d="M0,20 C230,20 300,220 395,220 L469,220 C564,220 634,20 864,20" fill="none" stroke="{c["sup"]}" stroke-width="2.5"/>',
         f'<path d="M0,500 C230,500 300,300 395,300 L469,300 C564,300 634,500 864,500" fill="none" stroke="{c["sup"]}" stroke-width="2.5"/>']
    pts=[]
    while len(pts)<34:
        x=random.uniform(30,300); half=230-(x)*0.5
        y=random.uniform(260-half+18,260+half-18)
        if all((x-a)**2+(y-b)**2>34**2 for a,b in pts): pts.append((x,y))
    for x,y in pts: els.append(shape(random.choice('ccst'),x,y,12,ink))
    els.append(shape('c',432,260,13,ink))
    for x,y in [(620,230),(690,300),(760,245)]: els.append(shape('c',x,y,12,ink))
    els+=[f'<rect x="372" y="318" width="120" height="44" rx="22" fill="{ink}"/>',T(432,348,'Você',c,w=600,s=24,col=c['bg']),
          T(150,550,'Clientes querendo comprar',c,s=24,col=c['sup']),T(720,550,'Vendas que fecham',c,s=24,col=c['sup'])]
    return page(mode,'O gargalo do seu comercial',f'<svg width="864" height="570" viewBox="0 0 864 570">{"".join(els)}</svg>','Se toda venda precisa passar por você, a empresa cresce no ritmo da sua agenda.')
def rosca(mode):
    c=PAL[mode]; ink=c['txt']
    small=['#9FB09F','#7E917E','#5F735F','#ABB9AB'] if mode=='light' else ['#7E917E','#9FB09F','#C5D0C5','#5F735F']
    parts=[('No site',small[0],3),('Na proposta',small[1],3),('No time de vendas',small[2],3),('Na apresentação',small[3],3),('Na cabeça do fundador',ink,88)]
    R=180; C=2*math.pi*R; cx,cy=236,260; gap=6; off=0; arcs=''; start=110
    for nm,col,pct in parts:
        L=C*pct/100-gap
        arcs+=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{col}" stroke-width="84" stroke-dasharray="{L:.1f} {C-L:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate({start} {cx} {cy})"/>'
        off+=C*pct/100
    leg=''; y=150
    for nm,col,pct in parts:
        leg+=f'<rect x="510" y="{y-22}" width="26" height="26" rx="4" fill="{col}"/>'
        if pct>50: leg+=f'<text font-family="Instrument Sans" font-size="30" font-weight="600" fill="{ink}"><tspan x="554" y="{y}">Na cabeça</tspan><tspan x="554" dy="36">do fundador</tspan></text>'
        else: leg+=T(554,y,nm,c,a='start',s=28,col=c['sup'])
        y+=62
    return page(mode,'Onde mora a explicação do seu SaaS:',f'<svg width="864" height="520" viewBox="0 0 864 520">{arcs}{leg}</svg>','Se o seu time ainda te liga pra explicar a empresa, a sua marca mora no seu celular.')
def circulos(mode):
    random.seed(7); c=PAL[mode]; ink=c['txt']
    bx,by,br=250,250,230
    els=[f'<circle cx="{bx}" cy="{by}" r="{br}" fill="none" stroke="{c["sup"]}" stroke-width="2.5"/>']
    pts=[]
    while len(pts)<28:
        a=random.uniform(0,2*math.pi); d=br*math.sqrt(random.uniform(0,1))*0.85
        x,y=bx+d*math.cos(a),by+d*math.sin(a)
        if all((x-p)**2+(y-q)**2>44**2 for p,q in pts): pts.append((x,y))
    for x,y in pts: els.append(shape(random.choice('cst'),x,y,14,ink))
    els.append(f'<circle cx="690" cy="380" r="95" fill="none" stroke="{c["sup"]}" stroke-width="2.5" stroke-dasharray="8 8"/>')
    els+=[T(250,535,'Meta, verba, contratação,',c,s=26,col=c['sup']),T(250,570,'ferramenta nova, evento…',c,s=26,col=c['sup']),T(690,515,'A mensagem',c,w=600,s=28),T(690,550,'da empresa',c,w=600,s=28)]
    return page(mode,'O que entra no planejamento de 2027',f'<svg width="864" height="580" viewBox="0 0 864 580">{"".join(els)}</svg>','Tem espaço pra tudo. Menos pra decidir o que a empresa vai dizer.')
for n,h in [('br-gargalo',gargalo('light')),('br-rosca',rosca('light')),('br-circulos',circulos('dark'))]: open(n+'.html','w').write(h)

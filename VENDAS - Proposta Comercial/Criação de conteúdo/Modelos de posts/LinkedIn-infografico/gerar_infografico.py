# Uso: python3 gerar_infografico.py (gera os HTML; tirar o PNG com o Chrome headless em 1080 x 1350). Precisa de avatar.jpg só se o modelo usar foto.
# Infográficos do LinkedIn no estilo das referências Self:Creative (Victor Wendt): papel, uma ideia desenhada, título serifado, pouco texto.
import math, random
PAL={'light':dict(bg='#EDEAE1',ink='#1F241F',sup='#6B6F66',line='#1F241F'),'dark':dict(bg='#1F241F',ink='#EDEAE1',sup='#A9ADA2',line='#EDEAE1')}
def page(mode,title_html,svg,caption):
    c=PAL[mode]
    return f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>body{{margin:0}}
.p{{position:relative;width:1080px;height:1350px;background:{c['bg']};color:{c['ink']};font-family:'Instrument Sans',sans-serif;overflow:hidden}}
.top{{position:absolute;top:64px;left:0;right:0;text-align:center;font-size:24px;font-weight:600;letter-spacing:.02em}}
h1{{position:absolute;top:150px;left:80px;right:80px;margin:0;text-align:center;font-family:'Instrument Serif',serif;font-weight:400;font-size:104px;line-height:1.0;letter-spacing:-.01em}}
h1 i{{font-style:italic}}
.fig{{position:absolute;left:0;right:0;top:420px;display:flex;justify-content:center}}
.cap{{position:absolute;left:120px;right:120px;top:1060px;text-align:center;font-family:'Instrument Serif',serif;font-size:46px;line-height:1.12}}
.bot{{position:absolute;bottom:56px;left:0;right:0;text-align:center;font-size:20px;letter-spacing:.06em;text-transform:uppercase;color:{c['sup']}}}
</style></head><body><div class="p">
<div class="top">Mateus Ritter</div>
<h1>{title_html}</h1>
<div class="fig">{svg}</div>
<div class="cap">{caption}</div>
<div class="bot">Posicionamento para SaaS B2B · 2026</div>
</div></body></html>'''
def shape(kind,x,y,s,fill):
    if kind=='c': return f'<circle cx="{x}" cy="{y}" r="{s}" fill="{fill}"/>'
    if kind=='s': return f'<rect x="{x-s}" y="{y-s}" width="{2*s}" height="{2*s}" fill="{fill}" transform="rotate({random.randint(-15,15)} {x} {y})"/>'
    return f'<polygon points="{x},{y-s*1.1} {x+s},{y+s*.8} {x-s},{y+s*.8}" fill="{fill}"/>'
# A) gargalo
def gargalo(mode):
    random.seed(4); c=PAL[mode]; ink=c['ink']
    W,H=900,560
    top=f'M40,40 C260,40 330,250 430,250 L470,250 C570,250 640,40 860,40'
    bot=f'M40,520 C260,520 330,310 430,310 L470,310 C570,310 640,520 860,520'
    els=[f'<path d="{top}" fill="none" stroke="{ink}" stroke-width="2.5"/>',f'<path d="{bot}" fill="none" stroke="{ink}" stroke-width="2.5"/>']
    pts=[]
    while len(pts)<34:
        x=random.uniform(70,330); half=(230-(x-40)*0.45) if x<330 else 60
        y=random.uniform(280-half+20,280+half-20)
        if all((x-a)**2+(y-b)**2>34**2 for a,b in pts): pts.append((x,y))
    for x,y in pts: els.append(shape(random.choice('ccst'),x,y,13,ink))
    els.append(shape('c',450,280,13,ink))
    for x,y in [(640,250),(700,320),(760,270)]: els.append(shape('c',x,y,13,ink))
    T=lambda x,y,t,a='middle',w=500,s=26:f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Instrument Sans" font-size="{s}" font-weight="{w}" fill="{ink}">{t}</text>'
    els+= [T(450,370,'Você',w=600,s=30), f'<line x1="450" y1="340" x2="450" y2="318" stroke="{ink}" stroke-width="2"/>',
           T(180,555,'Clientes querendo comprar',s=24), T(720,555,'Vendas que fecham',s=24)]
    svg=f'<svg width="{W}" height="580" viewBox="0 0 {W} 580">{"".join(els)}</svg>'
    return page(mode,'O gargalo do<br><i>seu comercial</i>',svg,'Se toda venda precisa passar por você, a empresa cresce no ritmo da sua agenda.')
# B) rosca
def rosca(mode):
    c=PAL[mode]; ink=c['ink']
    parts=[('No site','#B9853F',3),('Na proposta','#8A9160',3),('No time de vendas','#5E7C93',3),('Na apresentação','#8B78A8',3),('Na cabeça do fundador',ink,88)]
    R=200; C=2*math.pi*R; cx,cy=250,280; gap=6; off=0; arcs=''
    # start at bottom-left like reference
    start=-90+200
    for nm,col,pct in parts:
        L=C*pct/100-gap
        arcs+=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{col}" stroke-width="88" stroke-dasharray="{L:.1f} {C-L:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate({start} {cx} {cy})"/>'
        off+=C*pct/100
    leg=''; y=150
    for nm,col,pct in parts:
        big=pct>50
        leg+=f'<rect x="530" y="{y-22}" width="26" height="26" fill="{col}"/>'
        if big:
            leg+=f'<text x="574" y="{y}" font-family="Instrument Sans" font-size="30" font-weight="600" fill="{ink}"><tspan x="574">Na cabeça</tspan><tspan x="574" dy="36">do fundador</tspan></text>'
        else:
            leg+=f'<text x="574" y="{y}" font-family="Instrument Sans" font-size="28" fill="{ink}">{nm}</text>'
        y+=64
    svg=f'<svg width="900" height="580" viewBox="0 0 900 580">{arcs}{leg}</svg>'
    return page(mode,'Onde mora a explicação<br><i>do seu SaaS:</i>',svg,'Se o seu time ainda te liga pra explicar a empresa, a sua marca mora no seu celular.').replace('font-size:104px','font-size:92px')
# C) dois círculos
def circulos(mode):
    random.seed(7); c=PAL[mode]; ink=c['ink']
    els=[]
    bx,by,br=300,300,240
    els.append(f'<circle cx="{bx}" cy="{by}" r="{br}" fill="none" stroke="{ink}" stroke-width="2.5"/>')
    pts=[]
    while len(pts)<30:
        a=random.uniform(0,2*math.pi); d=br*math.sqrt(random.uniform(0,1))*0.86
        x,y=bx+d*math.cos(a),by+d*math.sin(a)
        if all((x-p)**2+(y-q)**2>44**2 for p,q in pts): pts.append((x,y))
    for x,y in pts: els.append(shape(random.choice('cst'),x,y,15,ink))
    sx,sy,sr=720,420,90
    els.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="none" stroke="{ink}" stroke-width="2.5" stroke-dasharray="8 8"/>')
    T=lambda x,y,t:f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Instrument Serif" font-size="38" fill="{ink}">{t}</text>'
    els+=[T(300,600,'Meta, verba, contratação,'),T(300,642,'ferramenta nova, evento…'),T(720,560,'A mensagem'),T(720,602,'da empresa')]
    svg=f'<svg width="900" height="660" viewBox="0 0 900 660">{"".join(els)}</svg>'
    return page(mode,'O planejamento<br><i>de 2027</i>',svg,'Tem espaço pra tudo. Menos pra decidir o que a empresa vai dizer.').replace("top:1060px","top:1110px")
for n,h in [('ref-gargalo',gargalo('light')),('ref-rosca',rosca('light')),('ref-circulos',circulos('dark'))]: open(n+'.html','w').write(h)

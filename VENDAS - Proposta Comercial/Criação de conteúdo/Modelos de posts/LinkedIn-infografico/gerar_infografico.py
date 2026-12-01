# Infográficos do LinkedIn no padrão da marca Ritter, com desenhos próprios de cada pauta
# (agenda, celular, checklist). As referências dão só a ideia do formato: uma imagem que explica a mensagem.
PAL={'light':dict(bg='#F8F8F6',txt='#252F25',sup='#667266',line='#D7D7C9',soft='#E4E4D2',card='#FFFFFF'),
     'dark':dict(bg='#252F25',txt='#F8F8F6',sup='#ABB9AB',line='#445644',soft='#3A4A3A',card='#2E3A2E')}
def page(mode,title,body,end,css=''):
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
{css}
</style></head><body><div class="p"><div class="in">
<div class="hd"><img src="avatar.jpg"><div><div class="nm">Mateus Ritter<svg width="28" height="28" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#4193EF"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#FFF" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class="sb">Posicionamento para SaaS B2B</div></div></div>
<h1>{title}</h1>
{body}
<div class="end">{end}</div>
</div></div></body></html>'''
# 2/12 · agenda da semana em que toda venda passa por você
def agenda(mode):
    c=PAL[mode]
    days=['Seg','Ter','Qua','Qui','Sex']
    slots=[[1,1,0,1,1],[1,0,1,1,0],[1,1,1,0,1],[0,1,1,1,1]]
    labels={(0,0):'Reunião com cliente',(1,2):'Entrar na proposta',(2,4):'Fechamento',(3,1):'Cliente pediu você'}
    cells=''.join(f'<div class="dh">{d}</div>' for d in days)
    for r,row in enumerate(slots):
        for col,v in enumerate(row):
            if v: cells+=f'<div class="ev"><span class="who">Você</span><span class="t">{labels.get((r,col),"Reunião de venda")}</span></div>'
            else: cells+='<div class="free"></div>'
    css=f'''.cal{{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}}
.dh{{font-size:22px;font-weight:600;color:{c['sup']};padding-bottom:6px;border-bottom:2px solid {c['line']}}}
.ev{{background:{c['txt']};color:{c['bg']};border-radius:12px;padding:12px 12px;height:104px;box-sizing:border-box;display:flex;flex-direction:column;gap:6px}}
.ev .who{{font-size:17px;font-weight:600;opacity:.75}}
.ev .t{{font-size:19px;line-height:1.2;font-weight:500}}
.free{{border:2px dashed {c['line']};border-radius:12px;height:104px}}'''
    return page(mode,'A agenda de quem ainda é o único que vende',f'<div class="cal">{cells}</div>','Se toda venda precisa passar por você, a empresa cresce no ritmo da sua agenda.',css)
# 4/12 · o celular do fundador
def celular(mode):
    c=PAL[mode]
    msgs=[('Vendas','Como eu explico isso pro cliente?'),('Vendas','Ele perguntou a diferença pro concorrente. O que eu falo?'),('Parceiro','Me manda aquela frase que você usa?'),('Vendas','Consegue entrar na reunião das 16h?')]
    ns=''.join(f'<div class="nt"><div class="nh"><span class="app"></span><b>{f}</b><span class="tm">agora</span></div><div class="nb">{m}</div></div>' for f,m in msgs)
    css=f'''.wrap{{display:flex;gap:36px;align-items:center}}
.ph{{width:350px;height:560px;border:3px solid {c['txt']};border-radius:52px;padding:56px 20px 20px;box-sizing:border-box;display:flex;flex-direction:column;gap:12px;position:relative;flex:none}}
.ph:before{{content:"";position:absolute;top:20px;left:50%;width:90px;height:18px;margin-left:-45px;border-radius:10px;background:{c['txt']}}}
.nt{{background:{c['soft']};border-radius:18px;padding:14px 16px}}
.nh{{display:flex;align-items:center;gap:8px;font-size:16px;color:{c['sup']}}}
.nh b{{color:{c['txt']};font-weight:600}}
.app{{width:18px;height:18px;border-radius:5px;background:{c['txt']}}}
.tm{{margin-left:auto}}
.nb{{font-size:20px;line-height:1.25;margin-top:6px}}
.side{{display:flex;flex-direction:column;gap:22px;flex:1}}
.row{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid {c['line']};padding-bottom:12px;font-size:26px;color:{c['sup']};gap:16px}}
.row b{{font-size:26px;white-space:nowrap;font-weight:600;color:{c['sup']}}}
.row.big{{color:{c['txt']};border-bottom:none}}
.row.big b{{color:{c['txt']}}}
.lab{{font-size:22px;font-weight:600;color:{c['sup']};letter-spacing:.02em}}'''
    side='<div class="side"><div class="lab">Onde a explicação está escrita</div><div class="row">Site <b>quase nada</b></div><div class="row">Proposta <b>quase nada</b></div><div class="row">Apresentação <b>quase nada</b></div><div class="row big">Celular do fundador <b>tudo</b></div></div>'
    return page(mode,'Onde mora a explicação do seu SaaS',f'<div class="wrap"><div class="ph">{ns}</div>{side}</div>','Se o seu time ainda te liga pra explicar a empresa, a sua marca mora no seu celular.',css)
# 5/12 · checklist do planejamento
def checklist(mode):
    c=PAL[mode]
    done=['Meta de venda','Verba de anúncio','Contratação','Ferramenta nova']
    todo=['Pra quem você vai falar primeiro','A frase que todo mundo vai usar','O que você vai parar de dizer']
    rows=''.join(f'<div class="it done"><span class="bx">✓</span>{t}</div>' for t in done)
    rows+='<div class="sep">Mensagem da empresa</div>'
    rows+=''.join(f'<div class="it todo"><span class="bx"></span>{t}</div>' for t in todo)
    css=f'''.sheet{{background:{c['card']};border:2px solid {c['line']};border-radius:24px;padding:36px 40px;display:flex;flex-direction:column;gap:18px}}
.sh{{display:flex;justify-content:space-between;font-size:22px;font-weight:600;color:{c['sup']};padding-bottom:14px;border-bottom:2px solid {c['line']}}}
.it{{display:flex;align-items:center;gap:20px;font-size:30px;line-height:1.25}}
.bx{{flex:none;width:36px;height:36px;border-radius:8px;border:2px solid {c['sup']};display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:600}}
.done{{color:{c['sup']}}}
.done .bx{{background:{c['sup']};color:{c['card']};border-color:{c['sup']}}}
.todo{{font-weight:500}}
.todo .bx{{border:2px dashed {c['txt']}}}
.sep{{margin-top:10px;font-size:22px;font-weight:600;color:{c['txt']};letter-spacing:.02em}}'''
    return page(mode,'O planejamento de 2027 de quase todo SaaS',f'<div class="sheet"><div class="sh"><span>Planejamento 2027</span><span>4 de 7</span></div>{rows}</div>','Meta de venda sem mensagem decidida é o time explicando a empresa do zero o ano todo.',css)
for n,h in [('own-agenda',agenda('light')),('own-celular',celular('light')),('own-checklist',checklist('dark'))]: open(n+'.html','w').write(h)

# 2/12 (troca de 1 de Dezembro) · quatro canais, quatro empresas
def canais(mode):
    c=PAL[mode]
    cards=[('Site','browser','“Plataforma completa de gestão”'),('Instagram','perfil','“Automatize tudo”'),('Apresentação do vendedor','slide','“O sistema mais fácil do mercado”'),('Proposta','doc','“Feito sob medida pra você”')]
    def chrome(k):
        if k=='browser': return f'<div class="bar"><i></i><i></i><i></i><span></span></div>'
        if k=='perfil': return f'<div class="bar"><b class="av"></b><span class="sh"></span></div>'
        if k=='slide': return f'<div class="bar"><span class="sh"></span><em>1/12</em></div>'
        return f'<div class="bar"><span class="sh"></span><span class="sh s2"></span></div>'
    html=''.join(f'<div class="cd"><div class="lb">{l}</div>{chrome(k)}<div class="q">{q}</div></div>' for l,k,q in cards)
    css=f'''.g{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}
.cd{{background:{c['card']};border:2px solid {c['line']};border-radius:22px;padding:24px 26px;display:flex;flex-direction:column;gap:16px;min-height:200px;box-sizing:border-box}}
.lb{{font-size:20px;font-weight:600;color:{c['sup']};letter-spacing:.02em}}
.bar{{display:flex;align-items:center;gap:8px;padding-bottom:12px;border-bottom:2px solid {c['line']}}}
.bar i{{width:12px;height:12px;border-radius:50%;background:{c['line']}}}
.bar span{{flex:1;height:12px;border-radius:6px;background:{c['soft']};margin-left:8px}}
.bar .sh{{flex:none;width:120px;margin-left:0}}
.bar .s2{{width:70px}}
.bar .av{{width:28px;height:28px;border-radius:50%;background:{c['txt']}}}
.bar em{{margin-left:auto;font-style:normal;font-size:16px;color:{c['sup']}}}
.q{{font-size:31px;line-height:1.25;font-weight:500}}'''
    return page(mode,'O cliente conheceu quatro empresas. Todas eram você.',f'<div class="g">{html}</div>','Se cada canal diz uma coisa, o cliente conhece uma empresa diferente em cada um.',css)
open('own-canais.html','w').write(canais('light'))

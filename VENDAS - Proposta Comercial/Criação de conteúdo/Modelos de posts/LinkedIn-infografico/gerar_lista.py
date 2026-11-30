# Infográficos do LinkedIn: caminho (linha do tempo) e antes e depois em duas colunas. Usado em 30 de Novembro, 2026 (2, 4 e 5 de Dezembro). Precisa de avatar.jpg na mesma pasta.
# Infográficos do LinkedIn no padrão do modelo (linha do tempo / caminho e antes e depois em duas colunas).
def colors(mode):
    return dict(bg='#252F25',txt='#F8F8F6',sup='#ABB9AB',line='#445644',pill='#F8F8F6',pillt='#252F25',card='#2E3A2E') if mode=='dark' else dict(bg='#F8F8F6',txt='#252F25',sup='#667266',line='#D7D7C9',pill='#252F25',pillt='#F8F8F6',card='#EEEEE6')
HEAD='''<div class="hd"><img src="avatar.jpg"><div><div class="nm">Mateus Ritter<svg width="28" height="28" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#4193EF"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#FFF" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class="sb">Posicionamento para SaaS B2B</div></div></div>'''
def base_css(c):
    return f'''body{{margin:0}}
.p{{width:1080px;height:1350px;background:{c['bg']};color:{c['txt']};font-family:'Instrument Sans',sans-serif;display:flex;align-items:center;justify-content:center}}
.in{{width:864px;display:flex;flex-direction:column;gap:56px}}
.hd{{display:flex;align-items:center;gap:22px}}
.hd img{{width:92px;height:92px;border-radius:50%;object-fit:cover}}
.nm{{display:flex;align-items:center;gap:10px;font-weight:600;font-size:32px}}
.sb{{font-size:26px;color:{c['sup']};margin-top:4px}}
h1{{margin:0;font-weight:600;font-size:52px;line-height:1.2;letter-spacing:-.01em}}
.pill{{display:inline-block;background:{c['pill']};color:{c['pillt']};font-weight:500;font-size:24px;padding:10px 20px;border-radius:999px}}
.end{{font-size:34px;line-height:1.35;font-weight:500}}'''
def wrap(c,css,inner):
    return f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet"><style>{base_css(c)}{css}</style></head><body><div class="p"><div class="in">{HEAD}{inner}</div></div></body></html>'''
def caminho(mode,title,steps,pill_after,pill,end):
    c=colors(mode)
    css=f'''.tl{{position:relative;display:flex;flex-direction:column;gap:34px;padding-left:4px}}
.tl:before{{content:"";position:absolute;left:12px;top:14px;bottom:14px;width:2px;background:{c['line']}}}
.row{{display:flex;gap:34px;align-items:flex-start;position:relative}}
.dot{{width:18px;height:18px;border-radius:50%;background:{c['txt']};flex:none;margin-top:8px;margin-left:-1px;box-shadow:0 0 0 8px {c['bg']}}}
.when{{font-size:22px;color:{c['sup']};letter-spacing:.02em}}
.what{{font-size:34px;line-height:1.3;margin-top:4px}}
.cut{{position:relative;padding-left:52px}}'''
    rows=''
    for i,(w,t) in enumerate(steps):
        rows+=f'<div class="row"><span class="dot"></span><div><div class="when">{w}</div><div class="what">{t}</div></div></div>'
        if i==pill_after: rows+=f'<div class="cut"><span class="pill">{pill}</span></div>'
    return wrap(c,css,f'<h1>{title}</h1><div class="tl">{rows}</div><div class="end">{end}</div>')
def colunas(mode,title,lt,rt,rows,end):
    c=colors(mode)
    css=f'''.grid{{display:grid;grid-template-columns:1fr 1fr;gap:0 24px}}
.ch{{font-size:24px;font-weight:600;letter-spacing:.02em;padding:0 0 18px;border-bottom:2px solid {c['line']}}}
.ch.l{{color:{c['sup']}}}
.cell{{font-size:31px;line-height:1.3;padding:22px 0;border-bottom:2px solid {c['line']}}}
.cell.l{{color:{c['sup']}}}
.cell.r{{font-weight:500}}
.grid>div:nth-last-child(-n+2){{border-bottom:none}}'''
    g=f'<div class="ch l">{lt}</div><div class="ch">{rt}</div>'
    for a,b in rows: g+=f'<div class="cell l">{a}</div><div class="cell r">{b}</div>'
    return wrap(c,css,f'<h1>{title}</h1><div class="grid">{g}</div><div class="end">{end}</div>')
A=caminho('light','4 sinais de que o seu SaaS ainda depende de você pra vender',
 [('Na apresentação','Cada vendedor explica a empresa de um jeito.'),('Na dúvida do cliente','Ele pede pra falar com você.'),('Na proposta','O vendedor te chama pra entrar na reunião.'),('No fechamento','Sem você, só fecha com desconto.')],
 3,'Aqui a margem começa a ir embora','Se a explicação mora só na sua cabeça, a empresa cresce no ritmo da sua agenda.')
B=colunas('light','Onde mora a explicação do seu SaaS','Na cabeça do fundador','Escrita, onde o time usa',
 [('O vendedor te liga pra perguntar o que dizer.','O vendedor abre a proposta e a resposta tá ali.'),('Cada um apresenta a empresa de um jeito.','Todo mundo usa a mesma frase.'),('A venda espera a sua agenda.','A venda anda sem você na sala.')],
 'Se o seu time ainda te liga pra explicar a empresa, a sua marca mora no seu celular.')
C=colunas('dark','O que entra no planejamento de 2027','O que quase sempre entra','O que quase nunca entra',
 [('Meta de venda','Pra quem você vai falar primeiro'),('Verba de anúncio','A frase que todo mundo vai usar'),('Contratação','O que você vai parar de dizer')],
 'Meta de venda sem mensagem decidida é o time explicando a empresa do zero o ano todo.')
for n,h in [('sinais2',A),('celular2',B),('decisoes2',C)]: open(n+'.html','w').write(h)

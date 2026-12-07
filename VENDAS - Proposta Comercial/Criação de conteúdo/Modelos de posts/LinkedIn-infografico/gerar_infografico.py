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

# 9/12 · página de site e o que o cliente entende
def site(mode):
    c=PAL[mode]
    rows=[('Plataforma completa','Faz tudo. Então pra que serve?'),('Solução intuitiva','Igual às outras cinco que eu vi.'),('Atendimento humanizado','Tem gente respondendo. Ainda bem.'),('Somos diferentes','Todo mundo diz isso. Em quê?')]
    html=''.join(f'<div class="r"><div class="ph">{a}</div><div class="bl">{b}</div></div>' for a,b in rows)
    css=f'''.br{{background:{c['card']};border:2px solid {c['line']};border-radius:24px;overflow:hidden}}
.top{{display:flex;align-items:center;gap:8px;padding:18px 24px;border-bottom:2px solid {c['line']}}}
.top i{{width:14px;height:14px;border-radius:50%;background:{c['line']}}}
.top span{{margin-left:12px;flex:1;height:26px;border-radius:13px;background:{c['soft']};font-size:16px;color:{c['sup']};padding-left:16px;line-height:26px}}
.bd{{padding:30px 32px 34px;display:flex;flex-direction:column;gap:22px}}
.lb{{display:flex;justify-content:space-between;font-size:20px;font-weight:600;color:{c['sup']}}}
.r{{display:flex;align-items:center;gap:26px}}
.ph{{flex:1;font-size:32px;font-weight:600;line-height:1.2}}
.bl{{flex:none;width:330px;box-sizing:border-box;background:{c['soft']};border-radius:28px;padding:16px 22px;font-size:23px;line-height:1.3;position:relative}}
.bl:before{{content:"";position:absolute;left:-20px;top:50%;width:14px;height:14px;margin-top:-7px;border-radius:50%;background:{c['soft']}}}
.bl:after{{content:"";position:absolute;left:-34px;top:50%;width:8px;height:8px;margin-top:-4px;border-radius:50%;background:{c['soft']}}}'''
    body=f'<div class="br"><div class="top"><i></i><i></i><i></i><span>suaempresa.com.br</span></div><div class="bd"><div class="lb"><span>O site diz</span><span style="width:330px">O cliente entende</span></div>{html}</div></div>'
    return page(mode,'O que o seu site diz e o que o cliente entende',body,'Se a frase serve pra qualquer empresa, o cliente não guarda nenhuma.',css)
# 10/12 · dois recibos
def recibos(mode):
    c=PAL[mode]
    css=f'''.two{{display:flex;gap:28px;align-items:flex-start}}
.rc{{flex:1;background:{c['card']};border:2px solid {c['line']};border-radius:20px 20px 0 0;padding:30px 30px 40px;display:flex;flex-direction:column;gap:18px;position:relative;
-webkit-mask:radial-gradient(circle 12px at 12px 100%,transparent 11px,#000 12px) 0 0/24px 100% repeat-x}}
.hd2{{font-size:20px;font-weight:600;color:{c['sup']};text-align:center;letter-spacing:.06em}}
.ti{{font-size:30px;font-weight:600;text-align:center;padding-bottom:16px;border-bottom:2px dashed {c['line']}}}
.ln{{display:flex;justify-content:space-between;font-size:25px;gap:10px}}
.ln b{{font-weight:600}}
.ck{{color:{c['sup']}}}
.tt{{display:flex;justify-content:space-between;font-size:30px;font-weight:600;padding-top:16px;border-top:2px dashed {c['line']}}}
.q{{font-size:22px;font-weight:600;color:{c['sup']}}}
.empty{{height:120px;border:2px dashed {c['sup']};border-radius:14px}}'''
    cafe='<div class="rc"><div class="hd2">RECIBO</div><div class="ti">Café</div><div class="ln">Um lugar bom pra sentar<b class="ck">✓</b></div><div class="ln">Atendimento que te chama pelo nome<b class="ck">✓</b></div><div class="ln">15 minutos de pausa no meio do dia<b class="ck">✓</b></div><div class="tt"><span>Total</span><span>R$ 20</span></div></div>'
    ferr='<div class="rc"><div class="hd2">RECIBO</div><div class="ti">Ferramenta</div><div class="ln">Plano Pro<b>R$ 200</b></div><div class="q">O que muda pra mim</div><div class="empty"></div><div class="tt"><span>Total</span><span>R$ 200</span></div></div>'
    return page(mode,'O café de R$&nbsp;20 e a ferramenta de R$&nbsp;200',f'<div class="two">{cafe}{ferr}</div>','Quase ninguém pede desconto no que entende de verdade.',css)
# 11/12 · duas segundas-feiras
def segunda(mode):
    c=PAL[mode]; red='#D2694F'
    antes=[('8h','Conferir o extrato banco por banco'),('9h30','Atualizar a planilha de quem pagou'),('11h','Cobrar cliente no WhatsApp'),('14h','Refazer boleto vencido'),('16h','Conferir tudo de novo')]
    depois=[('9h','Já sei quem não pagou',True),('','',False),('11h','Reunião com cliente novo',True),('','',False),('','',False)]
    a=''.join(f'<div class="sl x"><span class="h">{h}</span><span class="t">{t}</span></div>' for h,t in antes)
    d=''.join((f'<div class="sl ok"><span class="h">{h}</span><span class="t">{t}</span></div>' if v else '<div class="sl fr">livre</div>') for h,t,v in depois)
    css=f'''.two{{display:flex;gap:24px}}
.cl{{flex:1;background:{c['card']};border:2px solid {c['line']};border-radius:22px;padding:26px 24px;display:flex;flex-direction:column;gap:12px}}
.ch{{display:flex;justify-content:space-between;align-items:baseline;padding-bottom:12px;border-bottom:2px solid {c['line']}}}
.ch b{{font-size:28px;font-weight:600}}
.ch span{{font-size:20px;font-weight:600;color:{c['sup']}}}
.sl{{height:92px;box-sizing:border-box;border-radius:14px;padding:12px 16px;display:flex;flex-direction:column;justify-content:center;gap:4px}}
.h{{font-size:18px;font-weight:600;color:{c['sup']}}}
.t{{font-size:23px;line-height:1.2;font-weight:500}}
.x{{background:{c['soft']}}}
.x .t{{text-decoration:line-through;text-decoration-color:{red};text-decoration-thickness:3px}}
.ok{{background:{c['txt']};color:{c['bg']}}}
.ok .h{{color:{c['bg']};opacity:.7}}
.fr{{border:2px dashed {c['line']};color:{c['sup']};font-size:20px;align-items:center}}'''
    body=f'<div class="two"><div class="cl"><div class="ch"><b>Segunda</b><span>Antes de contratar</span></div>{a}</div><div class="cl"><div class="ch"><b>Segunda</b><span>Depois</span></div>{d}</div></div>'
    return page(mode,'A segunda-feira do seu cliente',body,'Quando a apresentação mostra a segunda-feira do cliente, a conversa sai do preço.',css)
if __name__=='__main__':
    import sys
    if 'dez8' in sys.argv:
        for n,h in [('own-site',site('dark')),('own-recibos',recibos('light')),('own-segunda',segunda('dark'))]: open(n+'.html','w').write(h)

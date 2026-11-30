# Gera infográficos de lista (itens numerados) no padrão do LinkedIn. Usado em 30 de Novembro, 2026 para os infográficos de 2 e 5 de Dezembro. Precisa de avatar.jpg na mesma pasta.
import sys
def page(mode,title,items,pill_after,pill,end,numbered):
    dark=mode=='dark'
    c=dict(bg='#252F25',txt='#F8F8F6',sup='#ABB9AB',line='#445644',pill='#F8F8F6',pillt='#252F25') if dark else dict(bg='#F8F8F6',txt='#252F25',sup='#667266',line='#D7D7C9',pill='#252F25',pillt='#F8F8F6')
    rows=''
    for i,(w,t,d) in enumerate(items):
        rows+=f'<div class="row"><span class="num">{i+1}</span><div><div class="when">{w}</div><div class="what">{t}</div>'+(f'<div class="desc">{d}</div>' if d else '')+'</div></div>'
        if i==pill_after: rows+=f'<div class="cut"><span class="pill">{pill}</span></div>'
    return f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
.p{{width:1080px;height:1350px;background:{c['bg']};color:{c['txt']};font-family:'Instrument Sans',sans-serif;display:flex;align-items:center;justify-content:center}}
.in{{width:864px;display:flex;flex-direction:column;gap:56px}}
.hd{{display:flex;align-items:center;gap:22px}}
.hd img{{width:92px;height:92px;border-radius:50%;object-fit:cover}}
.nm{{display:flex;align-items:center;gap:10px;font-weight:600;font-size:32px}}
.sb{{font-size:26px;color:{c['sup']};margin-top:4px}}
h1{{margin:0;font-weight:600;font-size:52px;line-height:1.2;letter-spacing:-.01em}}
.tl{{display:flex;flex-direction:column;gap:30px}}
.row{{display:flex;gap:28px;align-items:flex-start;padding-bottom:30px;border-bottom:2px solid {c['line']}}}
.row:last-of-type{{border-bottom:none;padding-bottom:0}}
.num{{flex:none;width:52px;height:52px;border-radius:50%;border:2px solid {c['sup']};color:{c['txt']};font-size:26px;font-weight:600;display:flex;align-items:center;justify-content:center;margin-top:2px}}
.when{{font-size:22px;color:{c['sup']};letter-spacing:.02em}}
.what{{font-size:34px;line-height:1.3;margin-top:4px;font-weight:500}}
.desc{{font-size:26px;line-height:1.35;margin-top:8px;color:{c['sup']}}}
.cut{{padding-left:80px;margin-top:-14px}}
.pill{{display:inline-block;background:{c['pill']};color:{c['pillt']};font-weight:500;font-size:24px;padding:10px 20px;border-radius:999px}}
.end{{font-size:34px;line-height:1.35;font-weight:500}}
</style></head><body><div class="p"><div class="in">
<div class="hd"><img src="avatar.jpg"><div><div class="nm">Mateus Ritter<svg width="28" height="28" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#4193EF"/><path d="M7 12.5l3.2 3.2L17 9" stroke="#FFF" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class="sb">Posicionamento para SaaS B2B</div></div></div>
<h1>{title}</h1>
<div class="tl">{rows}</div>
<div class="end">{end}</div>
</div></div></body></html>'''
A=page('light','4 sinais de que o seu SaaS ainda depende de você pra vender',
 [('Sinal 1','O vendedor te chama pra fechar.',None),('Sinal 2','Cada vendedor apresenta a empresa de um jeito.',None),('Sinal 3','O cliente pede pra falar com você.',None),('Sinal 4','Sem você na reunião, só fecha com desconto.',None)],
 3,'Aqui a margem começa a ir embora','Se a explicação mora só na sua cabeça, a empresa cresce no ritmo da sua agenda.',True)
B=page('dark','3 decisões de mensagem pro planejamento de 2027',
 [('Decisão 1','Pra quem você vai falar primeiro.','Escolhe o cliente que você mais quer ter e escreve pra ele.'),('Decisão 2','A frase que todo mundo vai usar.','Uma só, no site, na proposta, nas redes e na boca do vendedor.'),('Decisão 3','O que você vai parar de dizer.','Decidir o que sai deixa a mensagem clara o ano inteiro.')],
 1,'A que o time mais sente no dia a dia','Meta de venda sem mensagem decidida é o time explicando a empresa do zero o ano todo.',True)
open('sinais.html','w').write(A); open('decisoes.html','w').write(B)

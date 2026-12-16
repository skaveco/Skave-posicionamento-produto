# Infográficos do LinkedIn da semana de 15 a 21 de Dezembro, 2026 (17, 18 e 19/12).
# Usa o page() e a paleta do gerar_infografico.py. Uso: python3 exemplo_linkedin_17-19-12.py <pasta de saída>
# Na pasta de saída precisa haver avatar.jpg; gera li-17-pergunta.html, li-18-concorrente.html e li-19-proposta.html.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_infografico import page, PAL

# 17/12 · a pergunta da Superhuman, como um formulário de pesquisa com o que fazer em cada resposta
def pergunta(mode):
    c = PAL[mode]
    ops = [('Muito decepcionado', 'É pra esse grupo que você vende. Use as palavras dele no site.', True),
           ('Um pouco decepcionado', 'Pergunte o que falta e construa o que aproxima do primeiro grupo.', False),
           ('Nada decepcionado', 'Não tente agradar. É o caminho mais rápido pra virar genérico.', False)]
    rows = ''.join(
        f'<div class="op{" on" if on else ""}"><div class="ra"><span class="r"></span><b>{a}</b></div>'
        f'<div class="ar">→</div><div class="dz">{d}</div></div>' for a, d, on in ops)
    css = f'''.fm{{background:{c['card']};border:2px solid {c['line']};border-radius:24px;padding:40px;display:flex;flex-direction:column;gap:32px}}
.lb{{font-family:'Courier Prime',monospace;font-weight:700;font-size:22px;letter-spacing:.08em;color:{c['sup']}}}
.q{{font-size:38px;line-height:1.25;font-weight:600}}
.ops{{display:flex;flex-direction:column;gap:16px}}
.op{{display:grid;grid-template-columns:300px 32px 1fr;align-items:center;gap:16px;padding:16px 0;border-top:2px solid {c['line']}}}
.ra{{display:flex;align-items:center;gap:16px}}
.ra b{{font-size:26px;font-weight:600;line-height:1.2}}
.r{{width:28px;height:28px;border-radius:50%;border:3px solid {c['sup']};flex:none;box-sizing:border-box}}
.on .r{{border:9px solid {c['txt']}}}
.ar{{font-size:28px;color:{c['sup']}}}
.dz{{font-size:24px;line-height:1.35;color:{c['sup']}}}
.on .dz{{color:{c['txt']}}}'''
    body = (f'<div class="fm"><div class="lb">PESQUISA COM CLIENTES</div>'
            f'<div class="q">Como você se sentiria se não pudesse mais usar o produto?</div>'
            f'<div class="ops">{rows}</div></div>')
    return page(mode, 'A pergunta que mostra pra quem o seu SaaS deveria vender', body,
                'A resposta mostra pra quem o seu SaaS já é indispensável. O posicionamento começa por esse grupo.', css)

# 18/12 · com quem o cliente compara de verdade (milkshake e banana, planilha)
def concorrente(mode):
    c = PAL[mode]
    voce = ['Concorrente A', 'Concorrente B', 'Concorrente C']
    real = [('Planilha', 'grade'), ('WhatsApp', 'chat'), ('Um estagiário', 'pessoa'), ('Deixar como está', 'nada')]
    ic = {
        'grade': f'<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{c["txt"]}" stroke-width="1.75"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M3 14h18M9 4v16M15 4v16"/></svg>',
        'chat': f'<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{c["txt"]}" stroke-width="1.75" stroke-linejoin="round"><path d="M4 5h16v11H9l-5 4z"/></svg>',
        'pessoa': f'<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{c["txt"]}" stroke-width="1.75"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.5-6 8-6s7 1.5 8 6"/></svg>',
        'nada': f'<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{c["txt"]}" stroke-width="1.75" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M8 12h8"/></svg>'}
    a = ''.join(f'<div class="lg"><span class="sq"></span>{n}</div>' for n in voce)
    b = ''.join(f'<div class="al">{ic[i]}<span>{n}</span></div>' for n, i in real)
    css = f'''.two{{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:start}}
.cl{{display:flex;flex-direction:column;gap:16px}}
.lb{{font-family:'Courier Prime',monospace;font-weight:700;font-size:22px;letter-spacing:.08em;color:{c['sup']};line-height:1.3;min-height:58px}}
.lg{{display:flex;align-items:center;gap:16px;font-size:26px;color:{c['sup']};border:2px dashed {c['line']};border-radius:16px;padding:20px 24px}}
.sq{{width:32px;height:32px;border-radius:8px;background:{c['line']};flex:none}}
.al{{display:flex;align-items:center;gap:16px;font-size:28px;font-weight:600;background:{c['card']};border:2px solid {c['line']};border-radius:16px;padding:16px 24px}}'''
    body = (f'<div class="two"><div class="cl"><div class="lb">QUEM VOCÊ ACHA QUE<br>É A CONCORRÊNCIA</div>{a}</div>'
            f'<div class="cl"><div class="lb">O QUE O CLIENTE<br>USA HOJE</div>{b}</div></div>')
    return page(mode, 'Com quem o seu cliente compara o seu SaaS de verdade', body,
                'O concorrente que mais tira cliente do seu SaaS quase nunca aparece no seu benchmark.', css)

# 19/12 · as páginas da proposta, em ordem, com as quatro que quase ninguém usa em destaque
def proposta(mode):
    c = PAL[mode]
    pgs = [('Capa', False, ''), ('Pra quem não&nbsp;é', True, '1'), ('O custo de não fazer nada', True, '2'), ('A solução', False, ''),
           ('Processo', False, ''), ('Cases', False, ''), ('Investimento', True, '3'), ('Plano B guardado', True, '4')]
    lock = f'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="{c["bg"]}" stroke-width="2"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'
    cells = ''
    for i, (t, on, n) in enumerate(pgs, 1):
        extra = lock if t.startswith('Plano') else ''
        cells += (f'<div class="pg{" on" if on else ""}"><div class="pn">{i:02d}</div>'
                  f'<div class="ln"></div><div class="ln s"></div><div class="tt">{t}</div>'
                  + (f'<div class="bd">{n}</div>' if on else '') + (f'<div class="lk">{extra}</div>' if extra else '') + '</div>')
    css = f'''.gr{{display:grid;grid-template-columns:repeat(4,1fr);gap:24px}}
.pg{{position:relative;aspect-ratio:3/4;border:2px solid {c['line']};border-radius:12px;padding:20px;box-sizing:border-box;display:flex;flex-direction:column;gap:12px;color:{c['sup']}}}
.pn{{font-family:'Courier Prime',monospace;font-weight:700;font-size:20px}}
.ln{{height:8px;border-radius:4px;background:{c['line']};width:80%}}
.ln.s{{width:55%}}
.tt{{margin-top:auto;font-size:22px;line-height:1.2;font-weight:600}}
.on{{background:{c['txt']};border-color:{c['txt']};color:{c['bg']}}}
.on .ln{{background:{c['bg']};opacity:.35}}
.bd{{position:absolute;top:-16px;right:-16px;width:44px;height:44px;border-radius:50%;background:{c['bg']};color:{c['txt']};border:2px solid {c['txt']};display:flex;align-items:center;justify-content:center;font-weight:600;font-size:22px}}
.lk{{position:absolute;top:16px;right:20px}}'''
    return page(mode, '4 páginas da minha proposta comercial que quase nenhum SaaS coloca na dele',
                f'<div class="gr">{cells}</div>',
                'Cada uma resolve uma objeção antes de ela aparecer na reunião.', css)

if __name__ == '__main__':
    out = sys.argv[1]
    for n, h in [('li-17-pergunta', pergunta('dark')), ('li-18-concorrente', concorrente('light')), ('li-19-proposta', proposta('dark'))]:
        open(os.path.join(out, n + '.html'), 'w').write(h.replace("family=Instrument+Sans:wght@400;500;600&", "family=Instrument+Sans:wght@400;500;600&family=Courier+Prime:wght@700&"))

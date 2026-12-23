# Artes de 23 de Dezembro, 2026 (modo claro, pedido de Ritter): carrossel "As frases que eu sublinhei em 2026 e levo pra 2027"
# (capa do brand kit, uma frase por slide, fechamento só texto) e infográfico do LinkedIn "Antes de planejar 2027".
# Reaproveita o cabeçalho de exemplo_15-12_southwest.py e os helpers de UI de exemplo_17-22-12_ui.py.
# Ajuste de Ritter em 23 de Dezembro, 2026: sem marca-texto, sem crédito do livro na arte, fundo do carrossel #F3F3E7
# (Background/Secondary do brand kit) e capa em peso 600; o infográfico ficou só com título e perguntas.
# Uso: rode numa pasta de trabalho; grava dc/ (artboards do canvas) e pv/ (prévias, precisam de avatar.jpg ao lado).
import os
HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, 'exemplo_15-12_southwest.py')).read()
exec(_src[:_src.index('\nC={}')])
_ui = open(os.path.join(HERE, 'exemplo_17-22-12_ui.py')).read()
exec(_ui[_ui.index('# ---------- Sistema'):_ui.index('# ---------- 17/12')])
_ex = open(os.path.join(HERE, 'exemplo_17-22-12.py')).read()
_a = _ex.index('def capa_html'); exec(_ex[_a:_ex.index('\nCAPA=', _a)])

CREDITO = 'Joel Jota · Esteja, viva e permaneça 100% presente'

def MARK(t):
    # marca-texto atrás da palavra-chave
    return f'<span style="background: linear-gradient(transparent 58%, {T("soft")} 58%, {T("soft")} 92%, transparent 92%); padding: 0 6px; margin: 0 -6px">{e(t)}</span>'

def QUOTE(antes, chave, depois, size):
    txt = e(antes) + e(chave) + e(depois)
    q = (f'<p style="margin: 0; font-size: {size}px; line-height: 1.15; font-weight: 600; letter-spacing: -0.02em; color: {T("txt")}; text-wrap: balance">'
         f'“{txt}”</p>')
    rule = f'<i style="display: block; width: 64px; height: 4px; border-radius: 2px; background: {T("line")}"></i>'
    return FRAME(q, 'center')

FRASES = [
    ('O sucesso é ', 'treinável', '.', 96),
    ('', 'Pessoas', ' precisam de pessoas.', 96),
    ('Todo mundo nasce com predisposição pra alguma coisa, mas se ela não for ', 'trabalhada', ' não serve pra nada.', 64),
    ('Se uma pessoa não se conhece, ela não sabe em que ponto se sustenta pra ter ', 'coragem', '.', 64),
    ('Você nunca pode ser o melhor da sala. Tem que estar onde as pessoas são ', 'melhores que você', ', porque é isso que te motiva a melhorar.', 60),
    ('Faça o que quiser, pense como quiser, mas não culpe ninguém pelos seus ', 'resultados', '.', 64),
]

def FECHO():
    return FRAME(STACK(TXT('Qual delas tu leva pra 2027?', 80, 600, 'txt', 1.1, '; letter-spacing: -0.02em; text-wrap: balance'),
                       TXT('Me conta aqui embaixo.', 44, 500, 'sup', 1.3), gap=32), 'center')

# ---------- LinkedIn · linha do tempo do ano com as 4 perguntas ----------
def LINKEDIN():
    meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
    ticks = ''.join(f'<span style="font-family: \'Courier Prime\', monospace; font-weight: 700; font-size: 18px; color: {T("sup")}; text-align: center">{m}</span>' for m in meses)
    line = (f'<div style="display: grid; grid-template-columns: repeat(12, 1fr); gap: 0">{ticks}</div>'
            f'<div style="position: relative; height: 8px; border-radius: 4px; background: {T("line")}">'
            + ''.join(f'<i style="position: absolute; top: -8px; left: calc({p}% - 12px); width: 24px; height: 24px; border-radius: 50%; background: {T("txt")}; display: block"></i>' for p in (20, 46, 70))
            + f'<i style="position: absolute; top: -12px; right: -4px; width: 32px; height: 32px; box-sizing: border-box; border-radius: 50%; border: 4px solid {T("txt")}; background: {T("bg")}; display: block"></i></div>')
    qs = [('01', 'O que a empresa faz hoje que não fazia em janeiro?'),
          ('02', 'Que cliente ninguém imaginava atender?'),
          ('03', 'O que ela parou de fazer?'),
          ('04', 'O site já sabe de tudo isso?')]
    rows = ''.join(f'<div style="display: grid; grid-template-columns: 64px 1fr; align-items: baseline; padding: 22px 0; border-top: 2px solid {T("line")}">'
                   f'<span style="font-family: \'Courier Prime\', monospace; font-weight: 700; font-size: 24px; color: {T("sup")}">{n}</span>'
                   f'<span style="font-size: 34px; line-height: 1.3; font-weight: {600 if n == "04" else 500}; color: {T("txt")}">{e(q)}</span></div>' for n, q in qs)
    site = (f'<div style="display: flex; align-items: center; gap: 16px; background: {T("card")}; border: 2px solid {T("line")}; border-radius: 16px; padding: 20px 24px">'
            f'<span style="font-size: 24px; color: {T("sup")}">suaempresa.com.br</span>'
            f'<span style="flex: 1; font-size: 26px; font-weight: 600; color: {T("txt")}">“A primeira frase do teu site”</span>'
            f'<span style="flex: none; font-family: \'Courier Prime\', monospace; font-weight: 700; font-size: 20px; letter-spacing: .08em; background: {T("txt")}; color: {T("bg")}; border-radius: 8px; padding: 8px 14px">JANEIRO</span></div>')
    main = STACK(TITLE('Antes de planejar 2027, responde essas 4 perguntas', 56),
                 STACK(STACK(line, gap=16), f'<div style="border-bottom: 2px solid {T("line")}">{rows}</div>', gap=40),
                 site,
                 TXT('Se o site ainda fala da empresa de janeiro, a meta de 2027 vai ser vendida com o discurso velho.', 32, 500, 'sup', 1.35), gap=48)
    return FRAME(main, 'center')

def dcwrap(body, mode, title):
    t = slide_html('@@', mode, title, True)
    a = t.index('<div style="position: relative'); b = t.index('</x-dc>')
    return t[:a] + body.replace('AVATAR', AVB) + '\n' + t[b:]

def preview(body, mode):
    h = body.replace('AVATAR', 'avatar.jpg')
    for k, v in PAL[mode].items(): h = h.replace('{{' + k + '}}', v)
    assert '{{' not in h
    return ('<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;family=Courier+Prime:wght@400;700&amp;display=swap" rel="stylesheet">'
            '<style>body{margin:0}</style></head><body>' + h + '</body></html>')

if __name__ == '__main__':
    mode = 'light'
    os.makedirs(f'{OUT}/dc', exist_ok=True); os.makedirs(f'{OUT}/pv', exist_ok=True)
    pecas = [('d23-carrossel-frases', 'Carrossel · frases',
              [capa_html('As frases que eu sublinhei em 2026 e levo pra 2027', mode, True)] + [QUOTE(*f) for f in FRASES] + [FECHO()]),
             ('d23-linkedin-perguntas', 'LinkedIn · perguntas', [LINKEDIN()])]
    for kw, rot, bodies in pecas:
        for i, body in enumerate(bodies, 1):
            name = f'{kw}-{i:02d}'
            open(f'{OUT}/dc/{name}.dc.html', 'w').write(dcwrap(body, mode, f'23 de Dezembro · {rot} · {i}/{len(bodies)}'))
            open(f'{OUT}/pv/{name}.html', 'w').write(preview(body, mode))

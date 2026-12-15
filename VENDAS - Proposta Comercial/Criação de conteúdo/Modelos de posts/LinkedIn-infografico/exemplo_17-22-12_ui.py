# Carrosséis de 17, 18, 20 e 22 de Dezembro, 2026, refeitos com regras de UI (pedido de Ritter em 15 de Dezembro, 2026):
# escala tipográfica fixa, grade de 8 px, elementos no tamanho do conteúdo (nada esticado para encher o slide)
# e composições variadas: só texto, texto com elemento, elemento em destaque.
# Precisa de base.py (cabeçalho do gerador) na mesma pasta. Grava dc/ (artboards do canvas) e pv/ (prévias).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))  # base.py: cabeçalho de exemplo_15-12_southwest.py até 'C={}'
exec(open(os.path.join(HERE, 'base.py')).read())

# ---------- Sistema ----------
# Escala tipográfica (px / altura de linha):
#   display 64/1.1 · título 52/1.15 · subtítulo 40/1.2 · corpo 32/1.4 · apoio 26/1.35 · rótulo 20 caixa-alta
# Espaços (grade de 8): 8 16 24 32 48 64 96
T = lambda v: '{{' + v + '}}'

def LABEL(t, col='sup'):
    return f'<span style="font-family: \'Courier Prime\', monospace; font-weight: 700; font-size: 22px; letter-spacing: .08em; text-transform: uppercase; color: {T(col)}">{e(t)}</span>'

def TXT(t, size=32, w=400, col='txt', lh=1.4, extra=''):
    return f'<p style="margin: 0; font-size: {size}px; line-height: {lh}; font-weight: {w}; color: {T(col)}; text-wrap: pretty{extra}">{e(t)}</p>'

def TITLE(t, size=52): return TXT(t, size, 600, 'txt', 1.15, '; letter-spacing: -0.01em; text-wrap: balance')

def STEP(n, title, body, tsize=44, bsize=34):
    # número em coluna própria: o título e o corpo ficam alinhados pela mesma borda
    return (f'<div style="display: grid; grid-template-columns: 72px 1fr; column-gap: 24px; row-gap: 12px; align-items: baseline">'
            f'<span style="font-family: \'Courier Prime\', monospace; font-weight: 700; font-size: 30px; color: {T("sup")}">{n:02d}</span>'
            f'{TXT(title, tsize, 600, "txt", 1.2)}<span></span>{TXT(body, bsize, 400, "sup", 1.4)}</div>')

def STACK(*items, gap=48, extra=''):
    return f'<div style="display: flex; flex-direction: column; gap: {gap}px{extra}">{"".join(items)}</div>'

def BOX(inner, pad='40px', gap=24, extra=''):
    return f'<div style="background: {T("card")}; border: 2px solid {T("line")}; border-radius: 24px; padding: {pad}; display: flex; flex-direction: column; gap: {gap}px{extra}">{inner}</div>'

def FRAME(main, align='start'):
    # perfil fixo no topo; conteúdo começa sempre na mesma altura (start) ou fica no centro ótico da área (center)
    j = {'start': 'flex-start', 'center': 'center', 'end': 'flex-end'}[align]
    pad = 'padding-top: 96px' if align == 'start' else 'padding-top: 72px; padding-bottom: 40px'
    return (f'<div style="position: relative; width: 1080px; height: 1350px; overflow: hidden; background: {T("bg")}; {FONT}; color: {T("txt")}; '
            f'box-sizing: border-box; padding: 108px; display: flex; flex-direction: column">{prof()}'
            f'<div style="flex: 1; display: flex; flex-direction: column; justify-content: {j}; {pad}">{main}</div></div>')

def CHIP(t, on=False, size=28):
    return (f'<span style="display: inline-flex; align-items: center; height: 64px; padding: 0 28px; border-radius: 32px; font-size: {size}px; font-weight: 600; '
            f'background: {T("txt") if on else T("card")}; color: {T("bg") if on else T("txt")}; border: 2px solid {T("txt") if on else T("line")}">{e(t)}</span>')

def CHECKS(items, size=32, label=None):
    rows = ''.join(f'<div style="display: flex; align-items: center; gap: 24px; padding: 24px 0; {"border-top: 2px solid " + T("line") if i else ""}">'
                   f'<span style="flex: none; width: 40px; height: 40px; border-radius: 10px; border: 2px solid {T("sup")}"></span>'
                   f'<span style="font-size: {size}px; font-weight: 500; line-height: 1.3; color: {T("txt")}">{e(t)}</span></div>' for i, t in enumerate(items))
    head = LABEL(label) if label else ''
    return BOX(head + f'<div>{rows}</div>', '40px 48px 24px', 8)

def TABLE(head, rows, size=30, first_bold=True, blank=False):
    cols = len(head)
    th = ''.join(f'<div style="padding: 0 0 20px">{LABEL(h)}</div>' for h in head)
    td = ''
    for r in rows:
        for j, c in enumerate(r):
            style = f'padding: 22px 16px 22px 0; border-top: 2px solid {T("line")}; font-size: {size}px; line-height: 1.3; color: {T("txt")}; font-weight: {600 if (j == 0 and first_bold) else 400}'
            if blank and j == 1:
                c = ''
                style += f'; border-bottom: 0'
            td += f'<div style="{style}">{e(c)}</div>'
    tmpl = ' '.join(['1fr'] * cols) if cols != 3 else '0.8fr 1.1fr 1.1fr'
    if blank: tmpl = '1fr 1.4fr'
    return BOX(f'<div style="display: grid; grid-template-columns: {tmpl}">{th}{td}</div>', '40px 48px 24px', 0)

# ---------- 17/12 Superhuman · claro ----------
Q = 'Como você se sentiria se não pudesse mais usar o produto?'
def S17_2():
    # só tipografia: a pergunta é o destaque e as respostas aparecem como a lista da pesquisa
    row = lambda t: (f'<div style="display: flex; align-items: center; gap: 24px; padding: 26px 0; border-top: 2px solid {T("line")}">'
                     f'<span style="flex: none; width: 36px; height: 36px; box-sizing: border-box; border-radius: 50%; border: 3px solid {T("sup")}"></span>'
                     f'<span style="font-size: 36px; font-weight: 500; color: {T("txt")}">{e(t)}</span></div>')
    opts = ''.join(row(o) for o in ['Muito decepcionado', 'Um pouco decepcionado', 'Nada decepcionado'])
    main = STACK(STACK(LABEL('A pergunta'), TXT(f'“{Q}”', 64, 600, 'txt', 1.1, '; letter-spacing: -0.015em; text-wrap: balance'), gap=24),
                 STACK(TXT('E a pessoa tinha três respostas pra escolher:', 34, 400, 'sup'), f'<div style="border-bottom: 2px solid {T("line")}">{opts}</div>', gap=16), gap=72)
    return FRAME(main, 'center')

def GROUPS():
    def g(label, n, on):
        dots = ''.join(f'<i style="width: 44px; height: 44px; border-radius: 50%; background: {T("bg") if on else T("soft")}; display: block"></i>' for _ in range(n))
        return (f'<div style="border-radius: 20px; padding: 24px; display: flex; flex-direction: column; gap: 20px; '
                f'background: {T("txt") if on else T("card")}; border: 2px solid {T("txt") if on else T("line")}">'
                f'<div style="display: flex; flex-wrap: wrap; gap: 8px">{dots}</div>'
                f'<span style="font-size: 28px; font-weight: 600; line-height: 1.25; color: {T("bg") if on else T("txt")}">{e(label)}</span></div>')
    return f'<div style="display: grid; grid-template-columns: 1.2fr 1fr 1fr; gap: 16px; align-items: stretch">{g("Muito decepcionado", 8, True)}{g("Um pouco", 5, False)}{g("Nada", 3, False)}</div>'

def S17_3():
    main = STACK(STEP(1, 'Separa quem respondeu “muito decepcionado”', 'Esse é o grupo que mais valoriza o seu SaaS, então olha o cargo, o tamanho da empresa e o momento que eles estão vivendo.'),
                 STEP(2, 'Pergunta pra eles qual é o maior ganho', 'As palavras que eles usarem são as mesmas que vão pro seu site.'),
                 GROUPS(), gap=56)
    return FRAME(main, 'center')

def S17_4():
    tbl = TABLE(['Resposta', 'O que fazer'], [['Muito', 'Ouvir e usar as palavras deles'], ['Um pouco', 'Perguntar o que falta'], ['Nada', 'Deixar pra lá']], 34)
    main = STACK(STEP(3, 'Olha pro “um pouco decepcionado”', 'Pergunta o que falta pra eles e constrói o que for parecido com o ganho do primeiro grupo.'),
                 STEP(4, 'Ignora o “nada decepcionado”', 'Tentar agradar quem não sentiria falta é o jeito mais rápido de virar um produto genérico.'),
                 tbl, gap=56)
    return FRAME(main, 'center')

def S17_5():
    main = STACK(TITLE('Faz essa pergunta pros seus clientes ainda essa semana e salva pra não esquecer as quatro etapas.', 48),
                 CHECKS(['Separa o “muito decepcionado”', 'Pergunta qual é o maior ganho', 'Olha pro “um pouco decepcionado”', 'Ignora o “nada decepcionado”'], 34, 'As quatro etapas'), gap=56)
    return FRAME(main, 'center')

# ---------- 18/12 Salesforce · escuro ----------
def SIGN(word, crossed=True, w=600, h=300, size=72, sub=''):
    cross = (f'<div style="position: absolute; inset: 0; display: flex; align-items: center; justify-content: center">'
             f'<div style="width: {int(h*0.86)}px; height: {int(h*0.86)}px; border: 10px solid {T("txt")}; border-radius: 50%; position: relative; box-sizing: border-box">'
             f'<i style="position: absolute; left: 50%; top: -5px; width: 10px; height: calc(100% + 10px); background: {T("txt")}; transform: translateX(-50%) rotate(45deg)"></i></div></div>') if crossed else ''
    subt = f'<span style="position: relative; font-size: 24px; color: {T("sup")}">{e(sub)}</span>' if sub else ''
    return (f'<div style="display: flex; flex-direction: column; align-items: center">'
            f'<div style="position: relative; width: {w}px; height: {h}px; box-sizing: border-box; background: {T("card")}; border: 2px solid {T("line")}; border-radius: 20px; '
            f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px">{cross}'
            f'<span style="position: relative; font-size: {size}px; font-weight: 600; letter-spacing: .04em; color: {T("txt")}">{e(word)}</span>{subt}</div>'
            f'<div style="width: 16px; height: 96px; background: {T("line")}; border-radius: 0 0 6px 6px"></div></div>')

def S18_2():
    tbl = TABLE(['', 'Software da época', 'Salesforce'],
                [['Onde roda', 'No computador do cliente', 'Na internet'], ['Pra começar', 'Meses de instalação', 'Entra e usa'], ['Manutenção', 'Por conta do cliente', 'Por conta dela']], 30)
    main = STACK(LABEL('1999'),
                 TXT('Quando a Salesforce começou, software de empresa era instalado nos computadores do cliente, demorava meses pra funcionar e custava caro pra manter, e a Salesforce vendia tudo pela internet.', 40, 500, 'txt', 1.3),
                 tbl, gap=40)
    return FRAME(main, 'center')

def S18_3():
    # elemento em destaque: uma placa só, grande, com o texto curto acima
    main = STACK(TXT('Só que em vez de explicar isso numa lista de vantagens eles escolheram contra o que estavam: um logo com a palavra “software” riscada e a frase “No Software”.', 40, 500, 'txt', 1.3),
                 TXT('Eles chegaram a fazer um protesto com cartaz na porta do evento de um concorrente.', 34, 400, 'sup', 1.4),
                 f'<div style="display: flex; justify-content: center; padding-top: 24px">{SIGN("SOFTWARE", True, 620, 300, 80)}</div>', gap=32)
    return FRAME(main, 'center')

def ENEMY(t):
    return (f'<div style="display: flex; align-items: center; gap: 24px; padding: 28px 0; border-top: 2px solid {T("line")}">'
            f'<span style="flex: none; width: 48px; height: 48px; box-sizing: border-box; border-radius: 50%; border: 5px solid {T("sup")}; position: relative">'
            f'<i style="position: absolute; left: 50%; top: -3px; width: 5px; height: 48px; background: {T("sup")}; transform: translateX(-50%) rotate(45deg)"></i></span>'
            f'<span style="font-size: 40px; font-weight: 600; color: {T("txt")}">{e(t)}</span></div>')

def S18_4():
    # texto como protagonista; a lista de "inimigos" é tipográfica, sem caixas
    main = STACK(TITLE('Quando você escolhe contra o que a sua empresa está fica muito mais claro o que ela é.', 52),
                 STACK(LABEL('No seu SaaS pode ser'),
                       f'<div style="border-bottom: 2px solid {T("line")}">{ENEMY("A planilha")}{ENEMY("O sistema que leva meses pra implantar")}{ENEMY("O contrato que prende o cliente")}</div>', gap=16), gap=72)
    return FRAME(main, 'center')

def S18_5():
    main = STACK(TITLE('Contra o que o seu SaaS está? Escreve isso em uma frase e salva pra lembrar.', 52),
                 f'<div style="display: flex; justify-content: center">{SIGN("CONTRA ______", False, 680, 260, 64)}</div>', gap=72)
    return FRAME(main, 'center')

# ---------- 20/12 Dunford · claro ----------
def ICON_TILE(label, art):
    return (f'<div style="display: flex; flex-direction: column; gap: 16px; align-items: center">'
            f'<div style="width: 100%; height: 200px; box-sizing: border-box; background: {T("card")}; border: 2px solid {T("line")}; border-radius: 20px; display: flex; align-items: center; justify-content: center">{art}</div>'
            f'<span style="font-size: 28px; font-weight: 600; color: {T("txt")}">{e(label)}</span></div>')
SHEET = (f'<div style="width: 132px; height: 96px; display: grid; grid-template-columns: repeat(4,1fr); grid-template-rows: repeat(4,1fr); border: 2px solid {T("sup")}; border-radius: 6px; overflow: hidden">'
         + ''.join(f'<i style="border: 1px solid {T("line")}; background: {T("soft") if k < 4 else T("card")}"></i>' for k in range(16)) + '</div>')
SYS = (f'<div style="width: 132px; height: 96px; box-sizing: border-box; border: 2px solid {T("sup")}; border-radius: 10px; overflow: hidden; display: flex; flex-direction: column">'
       f'<i style="height: 18px; background: {T("soft")}; display: block"></i><div style="flex: 1; display: flex; flex-direction: column; gap: 8px; padding: 10px 12px">'
       + ''.join(f'<i style="height: 8px; width: {w}%; border-radius: 4px; background: {T("line")}; display: block"></i>' for w in (80, 55, 70)) + '</div></div>')
PERSON = (f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px"><i style="width: 44px; height: 44px; border-radius: 50%; background: {T("sup")}; display: block"></i>'
          f'<i style="width: 84px; height: 48px; border-radius: 42px 42px 10px 10px; background: {T("sup")}; display: block"></i></div>')

def S20_2():
    tiles = f'<div style="display: grid; grid-template-columns: repeat(3,1fr); gap: 16px; margin-left: 96px">{ICON_TILE("Planilha", SHEET)}{ICON_TILE("Outro sistema", SYS)}{ICON_TILE("Um estagiário", PERSON)}</div>'
    main = STACK(STEP(1, 'Se o seu SaaS não existisse, o que o cliente usaria?', 'Planilha, outro sistema ou até um estagiário, e esse é o seu concorrente de verdade.'),
                 tiles,
                 STEP(2, 'O que você tem que essas alternativas não têm?', 'Só conta o que o cliente consegue perceber hoje, o que tá no seu roadmap fica de fora.'), gap=48)
    return FRAME(main, 'center')

def FLOW(a_label, a, b_label, b):
    card = lambda l, t, on: (f'<div style="flex: 1; border-radius: 20px; padding: 28px 32px; display: flex; flex-direction: column; gap: 12px; '
                             f'background: {T("txt") if on else T("card")}; border: 2px solid {T("txt") if on else T("line")}">'
                             f'{LABEL(l, "bg" if on else "sup")}<span style="font-size: 36px; font-weight: 600; line-height: 1.2; color: {T("bg") if on else T("txt")}">{e(t)}</span></div>')
    arrow = f'<svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="{T("sup")}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex: none"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
    return f'<div style="display: flex; align-items: center; gap: 16px; margin-left: 96px">{card(a_label, a, False)}{arrow}{card(b_label, b, True)}</div>'

def S20_3():
    main = STACK(STEP(3, 'O que isso muda pro cliente?', 'Cada diferença precisa virar um ganho que ele sente no dia a dia.'),
                 FLOW('Diferença', 'Lembrete automático', 'Ganho', 'Menos paciente faltando'),
                 STEP(4, 'Quem mais se importa com esse ganho?', 'Esse é o seu cliente ideal e quase sempre é um grupo bem menor do que você gostaria.'), gap=48)
    return FRAME(main, 'center')

def SHELF():
    books = lambda hs: ''.join(f'<i style="width: 44px; height: {h}px; border-radius: 6px 6px 0 0; background: {T("soft")}; display: block"></i>' for h in hs)
    tag = lambda t, on: (f'<span style="flex: 1; display: flex; align-items: center; justify-content: center; text-align: center; padding: 20px 12px; border-radius: 14px; font-size: 30px; font-weight: 600; '
                         f'background: {T("txt") if on else T("card")}; color: {T("bg") if on else T("txt")}; border: 2px solid {T("txt") if on else T("line")}">{e(t)}</span>')
    shelf = lambda hs: f'<div style="display: flex; align-items: flex-end; justify-content: center; gap: 10px; height: 120px">{books(hs)}</div><i style="height: 14px; border-radius: 7px; background: {T("line")}; display: block"></i>'
    return BOX(LABEL('Onde o cliente procura') + f'<div style="display: flex; flex-direction: column">{shelf((90,110,80,100,70,104,86,96))}</div>'
               + f'<div style="display: flex; gap: 16px">{tag("Software de gestão", False)}{tag("Agenda online", True)}{tag("CRM", False)}</div>', '40px 48px 48px', 32)

def S20_4():
    # uma pergunta só: número grande e o desenho em destaque
    main = STACK(f'<span style="font-family: \'Courier Prime\', monospace; font-weight: 700; font-size: 96px; line-height: 1; color: {T("sup")}">05</span>',
                 STACK(TITLE('Em que prateleira o cliente procura você?', 52),
                       TXT('A categoria é o atalho que faz o cliente entender o resto, e se ela tá errada ele compara você com quem não devia.', 36, 400, 'sup'), gap=20),
                 SHELF(), gap=40)
    return FRAME(main, 'center')

def S20_5():
    tbl = TABLE(['Pergunta', 'Sua resposta'], [['Alternativas', ''], ['Diferença', ''], ['Ganho', ''], ['Cliente ideal', ''], ['Categoria', '']], 34, True, True)
    main = STACK(TITLE('Responde as cinco por escrito antes de mexer no site, no logo ou no anúncio e salva pra fazer junto com o seu sócio.', 44), tbl, gap=48)
    return FRAME(main, 'center')

# ---------- 22/12 Proposta · escuro ----------
def PAGE_DOC(title, lines, w=None, extra=''):
    return BOX(LABEL(title) + ''.join(lines) + extra, '36px 40px', 20, f'; width: {w}px; box-sizing: border-box' if w else '')
def LN(t, mark=''):
    st = {'strike': f'text-decoration: line-through; text-decoration-thickness: 2px; color: {T("sup")}',
          'hl': f'background: {T("soft")}; border-radius: 10px; padding: 12px 16px; font-weight: 600', '': ''}[mark]
    return f'<span style="font-size: 32px; line-height: 1.35; color: {T("txt")}; {st}">{e(t)}</span>'
def SK(w): return f'<i style="height: 12px; width: {w}%; border-radius: 6px; background: {T("soft")}; display: block"></i>'

def S22_2():
    doc = PAGE_DOC('Página 1', [LN('A nossa empresa foi fundada em 2015...', 'strike'), LN('“Ninguém confirma a consulta e a agenda fica com buraco”', 'hl')], extra='')
    main = STACK(STEP(1, 'A primeira página fala de quem?', 'Se ela começa com “a nossa empresa foi fundada em...” o cliente já desligou, porque a primeira página é dele e do problema dele.'),
                 STEP(2, 'O problema tá escrito com as palavras do cliente?', 'Eu procuro a frase que o cliente disse na reunião e se a proposta usa outras palavras ele não se reconhece.'),
                 f'<div style="margin-left: 96px">{doc}</div>', gap=44)
    return FRAME(main, 'center')

def ORDER(label, first, second, verdict, good):
    row = lambda n, t, on: (f'<div style="display: flex; align-items: center; gap: 16px; padding: 18px 20px; border-radius: 14px; background: {T("soft") if on else "transparent"}; border: 2px solid {T("line")}">'
                            f'<span style="font-family: \'Courier Prime\', monospace; font-weight: 700; font-size: 22px; color: {T("sup")}">{n}</span>'
                            f'<span style="font-size: 32px; font-weight: 600; color: {T("txt")}">{e(t)}</span></div>')
    mark = '✓' if good else '✕'
    return BOX(LABEL(label) + row('01', first, False) + row('02', second, False)
               + f'<span style="font-size: 30px; font-weight: 600; color: {T("txt") if good else T("sup")}">{mark}  {e(verdict)}</span>', '36px 36px', 16, '; flex: 1')

def S22_3():
    main = STACK(f'<span style="font-family: \'Courier Prime\', monospace; font-weight: 700; font-size: 96px; line-height: 1; color: {T("sup")}">03</span>',
                 STACK(TITLE('O preço aparece antes ou depois do valor?', 52),
                       TXT('Quando o preço vem antes de o cliente entender o que muda pra ele, ele passa o resto da proposta procurando desconto.', 36, 400, 'sup'), gap=20),
                 f'<div style="display: flex; gap: 16px">{ORDER("Ordem que trava", "Preço", "O que muda pra você", "Procura desconto", False)}{ORDER("Ordem que vende", "O que muda pra você", "Preço", "Entende o valor", True)}</div>', gap=40)
    return FRAME(main, 'center')

def S22_4():
    side = lambda l, url, t: BOX(LABEL(l) + f'<span style="font-size: 20px; color: {T("sup")}">{e(url)}</span>'
                                 + f'<span style="font-size: 40px; font-weight: 600; line-height: 1.2; color: {T("txt")}">{e(t)}</span>' + SK(80) + SK(60), '36px 36px', 16, '; flex: 1')
    neq = f'<span style="flex: none; font-size: 64px; font-weight: 500; color: {T("sup")}">≠</span>'
    main = STACK(f'<span style="font-family: \'Courier Prime\', monospace; font-weight: 700; font-size: 96px; line-height: 1; color: {T("sup")}">04</span>',
                 STACK(TITLE('A proposta diz o mesmo que o seu site?', 52),
                       TXT('Eu abro os dois lado a lado e se o site promete uma coisa e a proposta destaca outra o cliente fica sem saber qual é a verdadeira.', 36, 400, 'sup'), gap=20),
                 f'<div style="display: flex; align-items: center; gap: 16px">{side("Site", "seusaas.com.br", "“Agenda sem buraco”")}{neq}{side("Proposta", "Página 2", "“Prontuário completo”")}</div>', gap=40)
    return FRAME(main, 'center')

def S22_5():
    main = STACK(TITLE('Pega a última proposta que você mandou, faz essas quatro marcações ainda hoje e salva pra usar na próxima.', 48),
                 CHECKS(['A primeira página fala do cliente', 'O problema tá nas palavras dele', 'O valor vem antes do preço', 'A proposta diz o mesmo que o site'], 34, 'As quatro marcações'), gap=56)
    return FRAME(main, 'center')

SLIDES = {(17, 'superhuman', 'light'): [S17_2, S17_3, S17_4, S17_5],
          (18, 'salesforce', 'dark'): [S18_2, S18_3, S18_4, S18_5],
          (20, 'dunford', 'light'): [S20_2, S20_3, S20_4, S20_5],
          (22, 'proposta', 'dark'): [S22_2, S22_3, S22_4, S22_5]}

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
    os.makedirs(f'{OUT}/dc', exist_ok=True); os.makedirs(f'{OUT}/pv', exist_ok=True)
    for (day, kw, mode), fns in SLIDES.items():
        for i, fn in enumerate(fns, 2):
            name = f'd{day}-carrossel-{kw}-{i:02d}'
            body = fn()
            open(f'{OUT}/dc/{name}.dc.html', 'w').write(dcwrap(body, mode, f'{day} de Dezembro · Carrossel · {kw} · {i}/5'))
            open(f'{OUT}/pv/{name}.html', 'w').write(preview(body, mode))

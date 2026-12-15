# Carrosséis do Instagram no estilo dos infográficos do LinkedIn (decisão de 7 de Dezembro, 2026).
# Cada slide: perfil, texto aprovado e um desenho próprio da pauta. Exemplos: semana de 8 a 14 de Dezembro, 2026.
# Layout (pedido de Ritter em 15 de Dezembro, 2026): perfil e texto alinhados no topo (margens de 120 px em cima e 108 px nas laterais e embaixo)
# e o desenho ocupando toda a área que sobra até a margem de baixo. Monte cada slide com PAGE(texto, STAGE(desenhos)),
# com cards de flex: 1 e fontes maiores (36 a 44 px), em vez de cards pequenos centralizados. Exemplo: 15 de Dezembro, 2026.
# Rode numa pasta de trabalho: gera dc/ (artboards do canvas) e pv/ (prévias em HTML).
import html, os, re, json, sys
OUT=os.getcwd()
PAL={'light':dict(bg='#F8F8F6',txt='#252F25',sup='#667266',line='#D7D7C9',soft='#E4E4D2',card='#FFFFFF'),
     'dark':dict(bg='#252F25',txt='#F8F8F6',sup='#ABB9AB',line='#445644',soft='#3A4A3A',card='#2E3A2E')}
AVB='/_blob/ec1fa96dc175db7beb969dc68f4f35df'
e=lambda s: html.escape(s, quote=False)
FONT="font-family: 'Instrument Sans', sans-serif"
def prof():
    return f'''<div style="display: flex; align-items: center; gap: 22px"><img src="AVATAR" alt="Mateus Ritter" style="width: 92px; height: 92px; border-radius: 50%; object-fit: cover; display: block; flex-shrink: 0"><div style="display: flex; flex-direction: column; gap: 4px"><div style="display: flex; align-items: center; gap: 10px"><span style="font-weight: 600; font-size: 32px; color: {{{{txt}}}}">Mateus Ritter</span><svg width="28" height="28" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#4193EF"></circle><path d="M7 12.5l3.2 3.2L17 9" stroke="#FFFFFF" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"></path></svg></div><span style="font-weight: 400; font-size: 26px; color: {{{{sup}}}}">Posicionamento para SaaS B2B</span></div></div>'''
def H(t,size=52): return f'<p style="margin: 0; font-weight: 600; font-size: {size}px; line-height: 1.2; color: {{{{txt}}}}">{e(t)}</p>'
def B(t,size=38,w=500,col='txt'): return f'<p style="margin: 0; font-weight: {w}; font-size: {size}px; line-height: 1.3; color: {{{{{col}}}}}">{t if t.startswith("<") else e(t)}</p>'
def LB(t,extra=''): return f'<span style="font-size: 21px; font-weight: 600; color: {{{{sup}}}}; letter-spacing: .02em{extra}">{e(t)}</span>'
def CARD(inner,pad='28px 32px',gap=16,extra=''): return f'<div style="background: {{{{card}}}}; border: 2px solid {{{{line}}}}; border-radius: 24px; padding: {pad}; display: flex; flex-direction: column; gap: {gap}px{extra}">{inner}</div>'
def SOFT(inner,pad='22px 28px',gap=8,extra=''): return f'<div style="background: {{{{soft}}}}; border-radius: 28px; padding: {pad}; display: flex; flex-direction: column; gap: {gap}px{extra}">{inner}</div>'
def BROWSER(url,inner): return f'<div style="background: {{{{card}}}}; border: 2px solid {{{{line}}}}; border-radius: 24px; overflow: hidden"><div style="display: flex; align-items: center; gap: 8px; padding: 18px 24px; border-bottom: 2px solid {{{{line}}}}"><i style="width: 14px; height: 14px; border-radius: 50%; background: {{{{line}}}}"></i><i style="width: 14px; height: 14px; border-radius: 50%; background: {{{{line}}}}"></i><i style="width: 14px; height: 14px; border-radius: 50%; background: {{{{line}}}}"></i><span style="margin-left: 12px; flex: 1; height: 28px; border-radius: 14px; background: {{{{soft}}}}; font-size: 17px; color: {{{{sup}}}}; padding-left: 16px; line-height: 28px">{url}</span></div><div style="padding: 32px 36px 36px; display: flex; flex-direction: column; gap: 22px">{inner}</div></div>'
def SK(w): return f'<div style="height: 16px; width: {w}; border-radius: 8px; background: {{{{soft}}}}"></div>'
def BTN(t): return f'<span style="align-self: flex-start; background: {{{{txt}}}}; color: {{{{bg}}}}; border-radius: 14px; padding: 14px 26px; font-size: 22px; font-weight: 600">{e(t)}</span>'
def THOUGHT(label,text,width=640,size=34):
    dots=f'<div style="position: absolute; left: 60px; top: -24px; width: 20px; height: 20px; border-radius: 50%; background: {{{{soft}}}}"></div><div style="position: absolute; left: 40px; top: -44px; width: 12px; height: 12px; border-radius: 50%; background: {{{{soft}}}}"></div>'
    return f'<div style="align-self: flex-end; width: {width}px; box-sizing: border-box; position: relative; background: {{{{soft}}}}; border-radius: 36px; padding: 22px 30px; display: flex; flex-direction: column; gap: 8px">{dots}{LB(label)}<p style="margin: 0; font-size: {size}px; line-height: 1.3; font-weight: 500; color: {{{{txt}}}}">{e(text)}</p></div>'
def BOX(dashed=True,check=False):
    if check: return f'<span style="flex: none; width: 38px; height: 38px; border-radius: 9px; background: {{{{sup}}}}; color: {{{{card}}}}; display: flex; align-items: center; justify-content: center; font-size: 26px; font-weight: 600">✓</span>'
    return f'<span style="flex: none; width: 38px; height: 38px; border-radius: 9px; border: 2px {"dashed" if dashed else "solid"} {{{{txt}}}}"></span>'
def CHECK(items,label,size=32,check=False):
    rows=''.join(f'<div style="display: flex; align-items: center; gap: 20px; font-size: {size}px; font-weight: 500; color: {{{{txt}}}}">{BOX(check=check)}{e(t)}</div>' for t in items)
    return CARD(LB(label)+rows,'30px 36px',18)
def ROW(a,b,bw=True,size=27,last=False):
    return f'<div style="display: flex; justify-content: space-between; gap: 16px; font-size: {size}px; color: {{{{txt}}}}"><span>{e(a)}</span><b style="font-weight: 600; white-space: nowrap; color: {{{{{"sup" if b=="✓" else "txt"}}}}}">{e(b)}</b></div>'
def RECEIPT(title,rows,total,extra='',w=None):
    dash=f'border-bottom: 2px dashed {{{{line}}}}'
    r=''.join(ROW(a,b) for a,b in rows)
    tot=f'<div style="display: flex; justify-content: space-between; font-size: 30px; font-weight: 600; padding-top: 16px; border-top: 2px dashed {{{{line}}}}; color: {{{{txt}}}}"><span>Total</span><span>{e(total)}</span></div>' if total else ''
    return CARD(f'<span style="font-size: 18px; font-weight: 600; color: {{{{sup}}}}; text-align: center; letter-spacing: .12em">RECIBO</span><span style="font-size: 30px; font-weight: 600; text-align: center; padding-bottom: 14px; {dash}; color: {{{{txt}}}}">{e(title)}</span>{r}{extra}{tot}','28px 32px 34px',16,('; flex: 1' if w is None else f'; width: {w}px; box-sizing: border-box'))
def EMPTY(label,h=110,fill=None):
    inner=f'<div style="height: {h}px; border: 2px dashed {{{{sup}}}}; border-radius: 14px"></div>' if fill is None else f'<div style="border-radius: 14px; background: {{{{soft}}}}; padding: 18px 20px; font-size: 26px; line-height: 1.3; font-weight: 500; color: {{{{txt}}}}">{e(fill)}</div>'
    return LB(label)+inner
def GRADE(n,size=40,dim=None):
    d=dim or size*2.4
    return f'<div style="flex: none; width: {d}px; height: {d}px; border-radius: 50%; background: {{{{txt}}}}; color: {{{{bg}}}}; display: flex; align-items: center; justify-content: center; font-size: {size}px; font-weight: 600">{e(n)}</div>'
def PROFILE(bio,name='suaempresa',extra=''):
    return CARD(f'<div style="display: flex; align-items: center; gap: 24px"><div style="width: 96px; height: 96px; border-radius: 50%; background: {{{{soft}}}}; flex: none"></div><div style="display: flex; gap: 34px; font-size: 22px; color: {{{{sup}}}}"><span><b style="color: {{{{txt}}}}; font-weight: 600">128</b> posts</span><span><b style="color: {{{{txt}}}}; font-weight: 600">2.340</b> seguidores</span></div></div><span style="font-size: 26px; font-weight: 600; color: {{{{txt}}}}">{e(name)}</span><span style="font-size: 30px; line-height: 1.3; color: {{{{txt}}}}">{e(bio)}</span>{extra}','28px 32px',14)
def MSG(who,text,me=False):
    bg='{{txt}}' if me else '{{soft}}'; col='{{bg}}' if me else '{{txt}}'
    return f'<div style="align-self: {"flex-end" if me else "flex-start"}; max-width: 620px; background: {bg}; color: {col}; border-radius: 26px; padding: 18px 24px; display: flex; flex-direction: column; gap: 6px"><span style="font-size: 18px; font-weight: 600; opacity: .7">{e(who)}</span><span style="font-size: 28px; line-height: 1.3; font-weight: 500">{e(text)}</span></div>'
def POST(lines,avatar_dim=True,extra=''):
    return CARD(f'<div style="display: flex; align-items: center; gap: 14px"><div style="width: 44px; height: 44px; border-radius: 50%; background: {{{{soft}}}}"></div><div style="height: 14px; width: 160px; border-radius: 7px; background: {{{{soft}}}}"></div></div>'+''.join(f'<span style="font-size: 25px; line-height: 1.3; color: {{{{txt}}}}">{e(l)}</span>' for l in lines)+extra,'22px 26px',10,'; flex: 1')
def ROWS(*items,gap=20): return f'<div style="display: flex; gap: {gap}px; align-items: stretch">{"".join(items)}</div>'
def COL(*items,gap=24): return f'<div style="display: flex; flex-direction: column; gap: {gap}px">{"".join(items)}</div>'

def slide_html(content, mode, title, for_dc=True):
    inner=f'<div style="position: relative; width: 1080px; height: 1350px; overflow: hidden; background: {{{{bg}}}}; {FONT}; color: {{{{txt}}}}; box-sizing: border-box; padding: 120px 108px 108px; display: flex"><div style="width: 864px; display: flex; flex-direction: column; gap: 44px">{prof()}{content}</div></div>'
    head='<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;family=Courier+Prime:wght@400;700&amp;display=swap" rel="stylesheet">'
    if for_dc:
        inner=inner.replace('AVATAR',AVB)
        return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{head}
<style>
body{{margin:0}}
</style>
</helmet>
{inner}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"mode":{{"editor":"enum","options":["light","dark"],"default":"{mode}"}},"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    const dark = (this.props.mode ?? 'light') === 'dark';
    return dark
      ? {{ bg: '#252F25', txt: '#F8F8F6', sup: '#ABB9AB', line: '#445644', soft: '#3A4A3A', card: '#2E3A2E' }}
      : {{ bg: '#F8F8F6', txt: '#252F25', sup: '#667266', line: '#D7D7C9', soft: '#E4E4D2', card: '#FFFFFF' }};
  }}
}}
</script>
</body>
</html>
'''
    p=PAL[mode]; h=inner.replace('AVATAR','avatar.jpg')
    for k,v in p.items(): h=h.replace('{{'+k+'}}',v)
    assert '{{' not in h, re.findall(r'\{\{\w+\}\}',h)[:3]
    return f'<!doctype html><html><head><meta charset="utf-8">{head}<style>body{{margin:0}}</style></head><body>{h}</body></html>'

def STAGE(*items,gap=28,just='space-between'): return f'<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; gap: {gap}px; justify-content: {just}">{"".join(items)}</div>'
def PAGE(*items,gap=44): return f'<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; gap: {gap}px">{"".join(items)}</div>'
def PHOTO(src,credit,pos='center'):
    return f'<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; gap: 12px"><div style="flex: 1; min-height: 0; border-radius: 24px; overflow: hidden; border: 2px solid {{{{line}}}}"><img src="{src}" alt="" style="width: 100%; height: 100%; object-fit: cover; object-position: {pos}; display: block"></div><span style="font-size: 18px; color: {{{{sup}}}}">{e(credit)}</span></div>'
C={}
# 8/12 glossário — claro
def pair(d,x): return COL(CARD(LB('No seu site')+f'<b style="font-size: 40px; font-weight: 600; line-height: 1.2; color: {{{{txt}}}}">“{e(d)}”</b>','26px 30px',10), THOUGHT('O cliente entende',x),gap=30)
C[(8,'glossario','light')]=[
 COL(H('O que você diz e o que o seu cliente entende 👉'), BROWSER('seusaas.com.br', LB('Página inicial')+f'<span style="font-size: 42px; font-weight: 600; line-height: 1.15; color: {{{{txt}}}}">A plataforma completa e intuitiva que vai transformar a sua gestão</span>'+SK('90%')+SK('70%')+BTN('Teste grátis')),gap=44),
 COL(pair('plataforma completa','Faz tudo, então eu ainda não sei pra que serve.'),pair('solução intuitiva','Igual às outras cinco que eu vi essa semana.'),gap=48),
 COL(pair('atendimento humanizado','Tem gente respondendo (ainda bem, né?)'),pair('tecnologia de ponta','Tá, e o que muda no meu dia?'),gap=48),
 COL(pair('somos diferentes','Todo mundo diz isso, me mostra em quê.'),pair('preço justo','Então deve ter um mais barato.'),gap=48),
 COL(H('Se sua promessa serve pra qualquer cliente, ele acaba não servindo em nenhuma.',48), CHECK(['Plataforma completa','Solução intuitiva','Atendimento humanizado','Tecnologia de ponta','Somos diferentes','Preço justo'],'No seu site'),gap=44),
]
# 9/12 café — escuro
C[(9,'cafe','dark')]=[
 COL(H('Você paga R$ 20 num café sem pensar duas vezes e pede desconto numa ferramenta de R$ 200 👉'), ROWS(RECEIPT('Café',[('Cappuccino','R$ 20')],'R$ 20',f'<span style="font-size: 24px; color: {{{{sup}}}}">Pago sem pensar</span>'), RECEIPT('Ferramenta',[('Plano Pro','R$ 200')],'R$ 200',f'<span style="font-size: 24px; color: {{{{sup}}}}">Tem desconto?</span>')),gap=44),
 COL(B('O café não é barato, e você sabe disso. Só que você sabe exatamente o que tá pagando: o lugar, o atendimento, os quinze minutos de pausa no meio do dia.'), RECEIPT('Café',[('O lugar','✓'),('O atendimento','✓'),('15 minutos de pausa','✓')],'R$ 20',w=600).replace('display: flex; flex-direction: column','display: flex; align-self: center; flex-direction: column',1),gap=44),
 COL(B('Na ferramenta de R$ 200, você não sabe. Vê uma lista de funcionalidades, um "plano Pro" e um botão de teste grátis. Sem imaginar o que muda na sua rotina, a única coisa que dá pra comparar é o preço.'), RECEIPT('Ferramenta',[('Plano Pro','R$ 200'),('Lista de funcionalidades','32 itens')],'R$ 200',EMPTY('O que muda pra mim',90),w=600).replace('display: flex; flex-direction: column','display: flex; align-self: center; flex-direction: column',1),gap=40),
 COL(B('Agora vira a mesa: é assim que o seu cliente olha pro seu SaaS. Se ele não entende o que muda na vida dele, ele faz igualzinho você fez. Pede desconto.'), CARD(MSG('Seu cliente','Gostei, mas achei caro. Tem como fazer um desconto?')+MSG('Você','Deixa eu ver com o financeiro...',True),'28px 28px',18),gap=44),
 COL(H('Quase ninguém pede desconto no que entende de verdade.',48), RECEIPT('Ferramenta',[('Plano Pro','R$ 200')],'R$ 200',EMPTY('O que muda pra mim',fill='Segunda de manhã eu já sei quem não pagou.'),w=600).replace('display: flex; flex-direction: column','display: flex; align-self: center; flex-direction: column',1), B('Salva pra lembrar disso antes de baixar o seu preço.',34,500,'sup'),gap=40),
]
# 10/12 IA — claro
gen=['No mundo de hoje, a inovação é essencial 🚀🚀🚀','Vamos juntos nessa!']
C[(10,'escrevendo','light')]=[
 COL(H('Todo mundo tá escrevendo igual. E o seu cliente já sente quando o texto saiu da IA 👉'), CARD(MSG('Você','Escreve um post sobre a minha empresa',True)+MSG('IA','No mundo de hoje, a inovação é essencial. Vamos juntos nessa jornada! 🚀🚀🚀'),'28px 28px',18),gap=44),
 COL(B('Você conhece o tom: "no mundo de hoje", "vamos juntos nessa", três foguetinhos e uma lista que podia estar em qualquer perfil.'), ROWS(POST(gen),POST(gen),POST(gen)),gap=44),
 COL(B('A IA escreve rápido e escreve bem. Só que, sem ninguém dizer o que a empresa pensa, ela escreve a média de tudo que já leu. E a média não tem cara.'), ROWS(COL(*[CARD(SK('100%')+SK('70%'),'18px 22px',10) for _ in range(3)],gap=12).replace('flex-direction: column','flex-direction: column; width: 300px',1), f'<span style="align-self: center; font-size: 44px; color: {{{{sup}}}}">→</span>', CARD(LB('A média')+f'<div style="width: 96px; height: 96px; border-radius: 50%; background: {{{{soft}}}}"></div>'+SK('100%')+SK('80%')+SK('60%'),'26px 28px',16,'; flex: 1'),gap=24).replace('align-items: stretch','align-items: center'),gap=44),
 COL(B('Primeiro ponto: decide o que a sua empresa defende e com quem ela fala. Depois usa a IA pra escrever a partir disso. IA escala o que já está claro.'), CARD(LB('1. Você decide')+B('O que a empresa defende',30,600)+B('Com quem ela fala',30,600),'24px 30px',10), f'<span style="align-self: center; font-size: 40px; color: {{{{sup}}}}; line-height: 1">↓</span>', CARD(LB('2. A IA escreve a partir disso')+SK('100%')+SK('75%'),'24px 30px',14),gap=18).replace('gap: 18px','gap: 18px',1),
 COL(H('Se você tira o nome da empresa do post e ninguém sabe de quem é, ele não tá trabalhando pra você.',46), CARD(f'<div style="display: flex; align-items: center; gap: 14px"><div style="width: 56px; height: 56px; border-radius: 50%; background: {{{{txt}}}}"></div><div style="height: 30px; width: 240px; border-radius: 6px; background: {{{{txt}}}}"></div></div>'+''.join(f'<span style="font-size: 28px; line-height: 1.3; color: {{{{txt}}}}">{e(l)}</span>' for l in gen)+f'<span style="font-size: 24px; font-weight: 600; color: {{{{sup}}}}">De quem é esse post?</span>','28px 30px',14),gap=44),
]
# 11/12 bio — escuro
def nota(q,n,c): return CARD(f'<div style="display: flex; align-items: center; gap: 26px">{GRADE(n,34,110)}<b style="font-size: 36px; font-weight: 600; line-height: 1.2; color: {{{{txt}}}}">{e(q)}</b></div>'+B(c,32,400),'26px 30px',18)
C[(11,'bio','dark')]=[
 COL(H('Dei nota pras frases que toda empresa coloca na bio do Instagram 👉'), PROFILE('Transformando sonhos em realidade ✨\nQualidade e compromisso desde 2015'.replace('\n',' · '),extra=BTN('Seguir')),gap=44),
 COL(nota('"Transformando sonhos em realidade"','2/10','Bonita, serve pra padaria, construtora e software. Ninguém sabe o que você faz.'), nota('"Qualidade e compromisso"','3/10','É o mínimo. Ninguém escreve "sem qualidade e sem compromisso".'),gap=28),
 COL(nota('"Soluções inovadoras para o seu negócio"','2/10','Falta dizer inovadora em quê e pra qual negócio.'), nota('"Desde 2015 no mercado"','5/10','Tempo de casa ajuda, mas ainda não diz por que te escolher.'),gap=28),
 COL(PROFILE('Ajudo clínicas a encher a agenda sem depender de convênio',name='suaclinica.software'), nota('"Ajudo clínicas a encher a agenda sem depender de convênio"','9/10','Diz pra quem é, o que muda e já deixa claro se é pra mim.'),gap=28),
 COL(H('Bio boa responde em uma linha: pra quem você é e o que muda pra essa pessoa.',48), CARD(f'<div style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 22px; font-weight: 600; color: {{{{sup}}}}">Pra quem</span><span style="font-size: 32px; font-weight: 500; color: {{{{txt}}}}">Clínicas que dependem de convênio</span></div><div style="height: 2px; background: {{{{line}}}}"></div><div style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 22px; font-weight: 600; color: {{{{sup}}}}">O que muda</span><span style="font-size: 32px; font-weight: 500; color: {{{{txt}}}}">A agenda cheia de paciente particular</span></div>','30px 34px',18),gap=44),
]
# 13/12 Gillette — escuro
def kv(rows): return CARD(''.join(f'<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px; padding-bottom: 14px; border-bottom: 2px solid {{{{line}}}}; font-size: 30px; color: {{{{sup}}}}"><b style="font-weight: 600; color: {{{{txt}}}}">{e(a)}</b><span>{e(b)}</span></div>' for a,b in rows),'28px 32px',16)
C[(13,'gillette','dark')]=[
 COL(H('Ninguém pede uma lâmina de barbear. Pede uma Gillette. É isso que acontece quando a marca vira o nome da coisa 👉',48), CHECK(['Gillette','Bombril','Durex','Cotonete'],'Lista do mercado'),gap=44),
 COL(B('Bombril, Durex, Cotonete, Xerox. Em algum momento, essas marcas ficaram tão ligadas a um problema que o nome delas virou o nome do produto.'), kv([('Bombril','palha de aço'),('Durex','fita adesiva'),('Cotonete','haste flexível'),('Xerox','fotocópia')]),gap=36),
 COL(B('Você não precisa virar sinônimo da sua categoria. Mas dá pra usar a mesma lógica: ser a primeira empresa que vem na cabeça quando o cliente tem aquele problema específico.'), SOFT(LB('O seu cliente')+B('“Tenho aquele problema de novo...”',32,500),'22px 28px',8,'; align-self: flex-start; width: 620px; box-sizing: border-box'), THOUGHT('Primeiro nome que vem na cabeça','A sua empresa',520,40),gap=44),
 COL(B('Pra isso, você escolhe um problema e um tipo de cliente e repete a mesma mensagem em todo lugar, por tempo suficiente pra ela grudar.'), ROWS(*[CARD(LB(a)+B(b,30,600),'22px 24px',10,'; flex: 1') for a,b in [('1','Um problema'),('2','Um tipo de cliente'),('3','A mesma mensagem'),('4','Por tempo suficiente')]],gap=14),gap=44),
 COL(H('Quando o seu cliente tem o problema que você resolve, ele lembra o seu nome ou vai procurar no Google?',46), ROWS(CARD(LB('Lembra')+B('“Vou chamar a [sua empresa]”',30,600),'24px 26px',10,'; flex: 1'), CARD(LB('Procura')+f'<div style="border: 2px solid {{{{line}}}}; border-radius: 30px; padding: 12px 20px; font-size: 24px; color: {{{{sup}}}}">🔍 melhor sistema pra...</div>','24px 26px',14,'; flex: 1'),gap=18), B('Salva pra pensar nisso com calma.',34,500,'sup'),gap=40),
]
# 14/12 3 coisas — claro
C[(14,'tres-coisas','light')]=[
 COL(H('3 coisas que eu olho antes de dizer se uma marca tá bem posicionada 👉'), CHECK(['Dá pra entender em uma frase','O diferencial é de verdade','Todo lugar fala a mesma coisa'],'O que eu olho'),gap=44),
 COL(H('1. Se dá pra entender em uma frase',44), B('Eu leio a home e a bio como se fosse cliente. Se em poucos segundos eu não sei o que a empresa faz e pra quem, a conversa começa por aí.',36), BROWSER('suaempresa.com.br', SK('60%')+f'<div style="display: flex; gap: 14px">'+''.join(f'<span style="border: 2px dashed {{{{sup}}}}; border-radius: 30px; padding: 10px 20px; font-size: 24px; font-weight: 600; color: {{{{sup}}}}">{t}</span>' for t in ['O que faz?','Pra quem?'])+'</div>'),gap=36),
 COL(H('2. Se o diferencial é de verdade',44), B('Muita empresa escreve o que acha bonito. Eu procuro o motivo real pelo qual os clientes escolhem ela e vejo se isso tá escrito em algum lugar.',36), ROWS(CARD(LB('O que tá escrito')+B('Inovação',30,600)+B('Qualidade',30,600),'24px 26px',10,'; flex: 1'), CARD(LB('Por que o cliente escolhe')+B('Responde no mesmo dia',30,600),'24px 26px',10,'; flex: 1'),gap=18),gap=36),
 COL(H('3. Se todo lugar fala a mesma coisa',44), B('Site, proposta, Instagram e o vendedor na reunião. Quando cada um conta uma história, o cliente fica sem saber qual é a verdadeira.',36), f'<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 14px">'+''.join(CARD(LB(a)+B(b,26,500),'18px 22px',8) for a,b in [('Site','“Plataforma completa”'),('Proposta','“Feito sob medida”'),('Instagram','“Automatize tudo”'),('Vendedor','“O mais fácil do mercado”')])+'</div>',gap=36),
 COL(H('Se uma dessas três falha, trocar o logo não resolve.',48), CHECK(['Dá pra entender em uma frase','O diferencial é de verdade','Todo lugar fala a mesma coisa'],'Antes de trocar o logo'), B('Salva pra olhar a sua marca com esses três olhos.',34,500,'sup'),gap=40),
]
os.makedirs(f'{OUT}/dc',exist_ok=True); os.makedirs(f'{OUT}/pv',exist_ok=True)
names=[]
for (day,kw,mode),slides in C.items():
    for i,c in enumerate(slides,1):
        t=f'{day} de Dezembro · Carrossel · {kw} · {i}/{len(slides)}'
        fn=f'd{day}-carrossel-{kw}-{i:02d}'
        open(f'{OUT}/dc/{fn}.dc.html','w').write(slide_html(c,mode,t,True))
        open(f'{OUT}/pv/{fn}.html','w').write(slide_html(c,mode,t,False)); names.append(fn)
open(f'{OUT}/names.txt','w').write('\n'.join(names)); print(len(names))

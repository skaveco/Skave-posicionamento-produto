# Exemplo do layout de 15 de Dezembro, 2026 (desenho ocupando a área até a margem de baixo). Fotos opcionais em imgs.json, ao lado do script: {"p1": [arquivo, crédito, posição]}.
# Carrosséis do Instagram no estilo dos infográficos do LinkedIn (decisão de 7 de Dezembro, 2026).
# Cada slide: perfil, texto aprovado e um desenho próprio da pauta. Exemplos: semana de 8 a 14 de Dezembro, 2026.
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
C={}
import json as _j
_F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'imgs.json')
_I=_j.load(open(_F)) if os.path.exists(_F) else {}

def PHOTO(src,credit,pos='center'):
    return f'<div style="flex: 1; min-height: 0; display: flex; flex-direction: column; gap: 12px"><div style="flex: 1; min-height: 0; border-radius: 24px; overflow: hidden; border: 2px solid {{{{line}}}}"><img src="{src}" alt="" style="width: 100%; height: 100%; object-fit: cover; object-position: {pos}; display: block"></div><span style="font-size: 18px; color: {{{{sup}}}}">{e(credit)}</span></div>'
def MENU(strike=False,size=40):
    it=['Amendoim','Refrigerante','Salada de frango']
    def mark(a): return ('✕' if strike else '?') if a=='Salada de frango' else '✓'
    rows=''.join(f'<div style="display: flex; justify-content: space-between; align-items: center; font-size: {size}px; color: {{{{{"sup" if (strike and a=="Salada de frango") else "txt"}}}}}; padding-bottom: 16px; border-bottom: 2px solid {{{{line}}}}"><span style="{"text-decoration: line-through; text-decoration-thickness: 3px" if (strike and a=="Salada de frango") else ""}">{e(a)}</span><b style="font-weight: 600">{mark(a)}</b></div>' for a in it)
    return CARD(f'<span style="font-size: 20px; font-weight: 600; color: {{{{sup}}}}; text-align: center; letter-spacing: .12em">SERVIÇO DE BORDO</span>'+rows,'32px 40px',0,'; flex: 1; justify-content: space-between')
def NODE(t,strong=False,size=32): return f'<div style="background: {{{{{"txt" if strong else "card"}}}}}; color: {{{{{"bg" if strong else "txt"}}}}}; border: 2px solid {{{{line}}}}; border-radius: 22px; padding: 26px 28px; font-size: {size}px; font-weight: 600; text-align: center; line-height: 1.25; flex: 1">{e(t)}</div>'
FLOW=COL(NODE('A salada ajuda a gente a ser a companhia de tarifa baixa?',True,34), f'<div style="display: flex; justify-content: space-around; font-size: 40px; color: {{{{sup}}}}; line-height: 1"><span>↙</span><span>↘</span></div>', ROWS(NODE('Sim: entra'),NODE('Não: fica de fora'),gap=24),gap=14)
def TABLE():
    rows=['Funcionalidade nova','Segmento novo','Parceria','Post de amanhã']
    head=f'<div style="display: flex; justify-content: space-between; font-size: 22px; font-weight: 600; letter-spacing: .06em; color: {{{{sup}}}}; padding-bottom: 18px; border-bottom: 2px solid {{{{line}}}}"><span>DECISÃO</span><span>PASSA PELA FRASE?</span></div>'
    r=''.join(f'<div style="display: flex; justify-content: space-between; align-items: center; font-size: 40px; font-weight: 500; color: {{{{txt}}}}; padding-bottom: 22px; border-bottom: 2px solid {{{{line}}}}"><span>{e(a)}</span><span style="width: 76px; height: 60px; border: 2px dashed {{{{sup}}}}; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 32px; color: {{{{sup}}}}">?</span></div>' for a in rows)
    return CARD(head+r,'34px 40px',0,'; flex: 1; justify-content: space-between')
def PASS():
    L=lambda t: f'<span style="font-size: 22px; font-weight: 600; letter-spacing: .1em; color: {{{{sup}}}}">{t}</span>'
    V=lambda t,sz=52: f'<span style="font-size: {sz}px; font-weight: 600; line-height: 1.15; color: {{{{txt}}}}">{e(t)}</span>'
    return CARD(f'<div style="display: flex; justify-content: space-between; align-items: center">{L("CARTÃO DE EMBARQUE")}<span style="font-size: 48px">✈</span></div>'
      f'<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 24px; padding-bottom: 34px; border-bottom: 2px dashed {{{{line}}}}"><div style="display: flex; flex-direction: column; gap: 10px">{L("DE")}{V("Toda decisão")}</div><span style="font-size: 56px; color: {{{{sup}}}}">→</span><div style="display: flex; flex-direction: column; gap: 10px; text-align: right">{L("PARA")}{V("Tarifa baixa")}</div></div>'
      f'<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 28px 40px"><div style="display: flex; flex-direction: column; gap: 8px">{L("PASSAGEIRO")}{V("Seu SaaS",36)}</div><div style="display: flex; flex-direction: column; gap: 8px">{L("ASSENTO")}{V("Qualquer um",36)}</div><div style="display: flex; flex-direction: column; gap: 8px; grid-column: span 2">{L("SERVIÇO DE BORDO")}{V("Só o que passa pela frase",36)}</div></div>'
      f'<div style="height: 86px; border-radius: 10px; background: repeating-linear-gradient(90deg, {{{{txt}}}} 0 6px, transparent 6px 12px, {{{{txt}}}} 12px 14px, transparent 14px 22px)"></div>','40px 44px',0,'; flex: 1; justify-content: space-between')
def S1(): return PHOTO(*_I['p1']) if 'p1' in _I else PASS()
def S2(): return PHOTO(*_I['p2']).replace('flex: 1; min-height: 0; display: flex; flex-direction: column; gap: 12px','width: 330px; flex: none; display: flex; flex-direction: column; gap: 12px',1) if 'p2' in _I else ''
C[(15,'southwest','dark')]=[
 PAGE(H('O dono de uma companhia aérea explicava a estratégia inteira com uma salada. E ela serve pro seu SaaS também 👉',50), S1()),
 PAGE(B('A Southwest decidiu ser a companhia aérea de tarifa baixa. O Herb Kelleher, que comandava a empresa, explicava isso com um exemplo: alguém do marketing aparece dizendo que os passageiros iam gostar de uma salada de frango no voo.',36), STAGE(ROWS(S2(), SOFT(LB('O marketing')+B('“Os passageiros iam adorar uma salada de frango no voo.”',38,500),'30px 34px',12,'; flex: 1; justify-content: center'),gap=24).replace('align-items: stretch','align-items: stretch; flex: 1; min-height: 0'),MENU(size=38),gap=28,just='flex-start')),
 PAGE(B('A resposta dele era uma pergunta: a salada ajuda a gente a ser a companhia de tarifa baixa? Se não ajuda, a salada não entra. E qualquer pessoa da empresa conseguia fazer essa pergunta sem precisar chamar o chefe.',36), STAGE(FLOW, MENU(True,38),gap=32,just='flex-start')),
 PAGE(B('No seu SaaS, funcionalidade nova, segmento novo, parceria e até o post de amanhã podem passar pela mesma pergunta. Sem essa frase, cada decisão vira reunião, e quase sempre quem decide é você.',38), STAGE(TABLE())),
 PAGE(H('Escreve a frase da sua empresa e usa na próxima decisão.',52), STAGE(CARD(LB('A frase da sua empresa')+f'<span style="font-size: 54px; font-weight: 600; line-height: 1.5; color: {{{{txt}}}}">Isso ajuda a gente a ser <span style="display: inline-block; width: 100%; height: 70px; border-bottom: 3px dashed {{{{sup}}}}"></span><span style="display: inline-block; width: 90%; height: 70px; border-bottom: 3px dashed {{{{sup}}}}"></span>?</span>','40px 44px',24,'; flex: 1; justify-content: center'), B('Salva pra lembrar.',36,500,'sup'),gap=28,just='flex-start')),
]
os.makedirs(f'{OUT}/dc',exist_ok=True); os.makedirs(f'{OUT}/pv',exist_ok=True)
for (day,kw,mode),slides in C.items():
    for i,c in enumerate(slides,1):
        t=f'{day} de Dezembro · Carrossel · {kw} · {i}/{len(slides)}'; fn=f'd{day}-carrossel-{kw}-{i:02d}'
        open(f'{OUT}/dc/{fn}.dc.html','w').write(slide_html(c,mode,t,True)); open(f'{OUT}/pv/{fn}.html','w').write(slide_html(c,mode,t,False))

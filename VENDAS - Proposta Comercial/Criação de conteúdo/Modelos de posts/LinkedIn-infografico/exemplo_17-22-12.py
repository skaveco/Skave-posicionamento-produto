# Carrosséis de 17, 18, 20 e 22 de Dezembro, 2026 no layout novo. Precisa de base.py (o cabeçalho de exemplo_15-12_southwest.py até 'C={}') na mesma pasta.
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'base.py')).read())
C={}
def ITEM(t,x,ts=40,xs=34): return f'<div style="display: flex; flex-direction: column; gap: 10px"><b style="font-size: {ts}px; font-weight: 600; line-height: 1.2; color: {{{{txt}}}}">{e(t)}</b><p style="margin: 0; font-size: {xs}px; line-height: 1.3; font-weight: 400; color: {{{{txt}}}}">{e(x)}</p></div>'
def BIG(t,size=40,w=600,col='txt'): return f'<span style="font-size: {size}px; font-weight: {w}; line-height: 1.2; color: {{{{{col}}}}}">{e(t)}</span>'
def RADIO(t,on=False,size=38):
    dot=f'<span style="flex: none; width: 44px; height: 44px; border-radius: 50%; border: 3px solid {{{{{"bg" if on else "sup"}}}}}; display: flex; align-items: center; justify-content: center">{"<i style=\'width: 20px; height: 20px; border-radius: 50%; background: {{bg}}\'></i>" if on else ""}</span>'
    return f'<div style="flex: 1; display: flex; align-items: center; gap: 24px; padding: 0 34px; border-radius: 22px; border: 2px solid {{{{line}}}}; background: {{{{{"txt" if on else "card"}}}}}; color: {{{{{"bg" if on else "txt"}}}}}; font-size: {size}px; font-weight: 600">{dot}{e(t)}</div>'
def GROUP(label,n,on=False):
    heads=''.join(f'<i style="width: 54px; height: 54px; border-radius: 50%; background: {{{{{"bg" if on else "soft"}}}}}; display: block"></i>' for _ in range(n))
    return f'<div style="flex: 1; border-radius: 24px; border: 2px solid {{{{line}}}}; background: {{{{{"txt" if on else "card"}}}}}; padding: 28px 24px; display: flex; flex-direction: column; justify-content: space-between; gap: 18px"><div style="display: flex; flex-wrap: wrap; gap: 10px">{heads}</div><span style="font-size: 28px; font-weight: 600; line-height: 1.2; color: {{{{{"bg" if on else "txt"}}}}}">{e(label)}</span></div>'
def TBL(head,rows,size=34,mark=None):
    h=''.join(f'<span style="flex: 1">{e(x)}</span>' for x in head)
    r=''
    for i,row in enumerate(rows):
        cells=''.join(f'<span style="flex: 1; {"font-weight: 600" if j==0 else ""}">{e(c)}</span>' for j,c in enumerate(row))
        r+=f'<div style="display: flex; gap: 24px; align-items: center; font-size: {size}px; line-height: 1.25; color: {{{{txt}}}}; padding-bottom: 20px; border-bottom: 2px solid {{{{line}}}}">{cells}</div>'
    return CARD(f'<div style="display: flex; gap: 24px; font-size: 21px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: {{{{sup}}}}; padding-bottom: 16px; border-bottom: 2px solid {{{{line}}}}">{h}</div>'+r,'34px 38px',0,'; flex: 1; justify-content: space-between')
def SIGN(word,crossed=True,size=64,flex=True,sub=''):
    cross=f'<div style="position: absolute; inset: 0; display: flex; align-items: center; justify-content: center"><div style="width: 78%; aspect-ratio: 1; max-height: 92%; border: 12px solid {{{{txt}}}}; border-radius: 50%; position: relative"><div style="position: absolute; left: 50%; top: -6%; width: 12px; height: 112%; background: {{{{txt}}}}; transform: translateX(-50%) rotate(45deg)"></div></div></div>' if crossed else ''
    board=f'<div style="position: relative; {"flex: 1;" if flex else ""} min-height: 0; background: {{{{card}}}}; border: 2px solid {{{{line}}}}; border-radius: 22px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; padding: 30px">{cross}<span style="position: relative; font-size: {size}px; font-weight: 600; letter-spacing: .04em; color: {{{{txt}}}}">{e(word)}</span>{f"<span style=\'position: relative; font-size: 26px; color: {{{{sup}}}}\'>{e(sub)}</span>" if sub else ""}</div>'
    return f'<div style="{"flex: 1;" if flex else ""} min-height: 0; display: flex; flex-direction: column; align-items: center">{board.replace("display: flex; flex-direction: column; align-items: center; justify-content: center","display: flex; flex-direction: column; align-items: center; justify-content: center; align-self: stretch")}<div style="width: 18px; height: 90px; background: {{{{line}}}}; border-radius: 0 0 6px 6px"></div></div>'
def DOC(lines,title='Proposta comercial',flex=True,extra=''):
    return CARD(f'<span style="font-size: 20px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: {{{{sup}}}}">{e(title)}</span>'+''.join(lines)+extra,'34px 38px',18,('; flex: 1; justify-content: space-evenly' if flex else ''))
def LINE(t,mark=None,size=38):
    st={'strike':f'text-decoration: line-through; text-decoration-thickness: 3px; color: {{{{sup}}}}','hl':f'background: {{{{soft}}}}; border-radius: 10px; padding: 4px 10px; margin: 0 -10px','':''}[mark or '']
    return f'<span style="font-size: {size}px; line-height: 1.3; color: {{{{txt}}}}; {st}">{e(t)}</span>'
def NOTE(t): return f'<span style="align-self: flex-start; border: 2px dashed {{{{sup}}}}; border-radius: 14px; padding: 10px 18px; font-size: 28px; font-weight: 600; color: {{{{sup}}}}">{e(t)}</span>'
ARROW=lambda d='→',s=48: f'<span style="align-self: center; font-size: {s}px; color: {{{{sup}}}}; line-height: 1">{d}</span>'

# 17/12 Superhuman · claro
Q='“Como você se sentiria se não pudesse mais usar o produto?”'
OPTS=['Muito decepcionado','Um pouco decepcionado','Nada decepcionado']
C[(17,'superhuman','light')]=[
 PAGE(H('A pergunta que a Superhuman fez pros usuários pra descobrir pra quem vender\xa0👉',52), STAGE(CARD(LB('Pesquisa com os usuários')+BIG(Q,42)+COL(*[RADIO(o,i==0) for i,o in enumerate(OPTS)],gap=16).replace('display: flex; flex-direction: column','display: flex; flex: 1; flex-direction: column',1),'36px 40px',28,'; flex: 1'))),
 PAGE(ITEM('A pergunta: '+Q,'E a pessoa tinha três respostas pra escolher: muito decepcionado, um pouco decepcionado ou nada decepcionado.',44,36), STAGE(*[RADIO(o,size=42) for o in OPTS],gap=22)),
 PAGE(ITEM('1. Separa quem respondeu “muito decepcionado”','Esse é o grupo que mais valoriza o seu SaaS, então olha o cargo, o tamanho da empresa e o momento que eles estão vivendo.',38,32), ITEM('2. Pergunta pra eles qual é o maior ganho','As palavras que eles usarem são as mesmas que vão pro seu site.',38,32), STAGE(ROWS(GROUP('Muito decepcionado',6,True),GROUP('Um pouco',6),GROUP('Nada',6),gap=16).replace('align-items: stretch','align-items: stretch; flex: 1; min-height: 0'), BROWSER('seusaas.com.br', LB('Página inicial')+f'<span style="font-size: 34px; font-weight: 600; line-height: 1.2; color: {{{{txt}}}}">“As palavras de quem mais sentiria a sua falta”</span>'),gap=22,just='flex-start'),gap=34),
 PAGE(ITEM('3. Olha pro “um pouco decepcionado”','Pergunta o que falta pra eles e constrói o que for parecido com o ganho do primeiro grupo.',38,32), ITEM('4. Ignora o “nada decepcionado”','Tentar agradar quem não sentiria falta é o jeito mais rápido de virar um produto genérico.',38,32), STAGE(TBL(['Resposta','O que fazer'],[['Muito','Ouvir e copiar as palavras'],['Um pouco','Perguntar o que falta'],['Nada','Deixar pra lá']],34)),gap=34),
 PAGE(H('Faz essa pergunta pros seus clientes ainda essa semana e salva pra não esquecer as quatro etapas.',48), STAGE(CHECK(['Separa o “muito decepcionado”','Pergunta qual é o maior ganho','Olha pro “um pouco decepcionado”','Ignora o “nada decepcionado”'],'As quatro etapas',38).replace('display: flex; flex-direction: column','display: flex; flex: 1; justify-content: space-around; flex-direction: column',1))),
]
# 18/12 Salesforce · escuro
C[(18,'salesforce','dark')]=[
 PAGE(H('A Salesforce fez um protesto contra o próprio mercado e foi assim que todo mundo entendeu o que ela vendia\xa0👉',50), STAGE(SIGN('SOFTWARE',True,96))),
 PAGE(B('Quando a Salesforce começou, lá em 1999, software de empresa era instalado nos computadores do cliente, demorava meses pra funcionar e custava caro pra manter, e a Salesforce vendia tudo pela internet.',38), STAGE(TBL(['','Software da época','Salesforce'],[['Onde roda','No computador do cliente','Na internet'],['Pra começar','Meses de instalação','Entra e usa'],['Manutenção','Por conta do cliente','Por conta dela']],32))),
 PAGE(B('Só que em vez de explicar isso numa lista de vantagens eles escolheram contra o que estavam: um logo com a palavra “software” riscada e a frase “No Software”. Eles chegaram a fazer um protesto com cartaz na porta do evento de um concorrente.',36), STAGE(ROWS(SIGN('SOFTWARE',True,26),SIGN('SOFTWARE',True,26),SIGN('SOFTWARE',True,26),gap=18).replace('align-items: stretch','align-items: stretch; flex: 1; min-height: 0'))),
 PAGE(B('Quando você escolhe contra o que a sua empresa está fica muito mais claro o que ela é. No seu SaaS pode ser a planilha, o sistema que leva meses pra implantar ou o contrato que prende o cliente.',38), STAGE(*[CARD(f'<div style="display: flex; align-items: center; gap: 26px"><span style="flex: none; width: 64px; height: 64px; border-radius: 50%; border: 6px solid {{{{txt}}}}; position: relative"><i style="position: absolute; left: 50%; top: -4px; width: 6px; height: 72px; background: {{{{txt}}}}; transform: translateX(-50%) rotate(45deg)"></i></span><span style="font-size: 40px; font-weight: 600; color: {{{{txt}}}}">{e(t)}</span></div>','30px 36px',0,'; flex: 1; justify-content: center') for t in ['A planilha','A implantação de meses','O contrato que prende']],gap=20)),
 PAGE(H('Contra o que o seu SaaS está? Escreve isso em uma frase e salva pra lembrar.',52), STAGE(SIGN('CONTRA ______',False,76))),
]
SHEET=f'<div style="flex: 1; display: grid; grid-template-columns: repeat(3,1fr); grid-auto-rows: 1fr; gap: 0; border: 2px solid {{{{line}}}}; border-radius: 8px; overflow: hidden">'+''.join(f'<i style="border: 1px solid {{{{line}}}}; background: {{{{{"soft" if k<3 else "card"}}}}}"></i>' for k in range(15))+'</div>'
SYS=f'<div style="flex: 1; display: flex; flex-direction: column; gap: 12px; border: 2px solid {{{{line}}}}; border-radius: 12px; padding: 16px">'+''.join(f'<i style="height: 18px; width: {w}%; border-radius: 9px; background: {{{{soft}}}}"></i>' for w in (90,60,75,50,80))+'</div>'
PERSON=f'<div style="flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px"><i style="width: 90px; height: 90px; border-radius: 50%; background: {{{{soft}}}}"></i><i style="width: 150px; height: 90px; border-radius: 75px 75px 16px 16px; background: {{{{soft}}}}"></i></div>'
# 20/12 Dunford · claro
def SHELF(labels,on):
    items=''.join(f'<div style="flex: 1; border-radius: 16px; padding: 26px 18px; text-align: center; font-size: 30px; font-weight: 600; line-height: 1.2; background: {{{{{"txt" if i==on else "card"}}}}}; color: {{{{{"bg" if i==on else "txt"}}}}}; border: 2px solid {{{{line}}}}">{e(t)}</div>' for i,t in enumerate(labels))
    box=lambda: f'<div style="flex: 1; display: flex; gap: 14px; align-items: flex-end; padding: 0 20px">{"".join(f"<i style=\'flex: 1; height: {h}%; border-radius: 10px 10px 0 0; background: {{{{soft}}}}\'></i>" for h in (70,90,60,80,75))}</div>'
    plank=f'<div style="height: 16px; background: {{{{line}}}}; border-radius: 8px"></div>'
    return CARD(LB('Onde o cliente procura')+f'<div style="flex: 1; display: flex; flex-direction: column; gap: 0">{box()}{plank}</div><div style="display: flex; gap: 16px">{items}</div>'+f'<div style="flex: 1; display: flex; flex-direction: column">{box()}{plank}</div>','32px 36px',22,'; flex: 1')
C[(20,'dunford','light')]=[
 PAGE(H('As 5 perguntas que todo posicionamento de SaaS precisa responder (e na ordem certa)\xa0👉',52), STAGE(*[CARD(f'<div style="display: flex; align-items: center; gap: 26px">{GRADE(str(i),32,72)}<span style="font-size: 38px; font-weight: 600; color: {{{{txt}}}}">{e(t)}</span></div>','20px 28px',0,'; flex: 1; justify-content: center') for i,t in enumerate(['Alternativas','Diferença','Ganho','Cliente ideal','Categoria'],1)],gap=16)),
 PAGE(ITEM('1. Se o seu SaaS não existisse, o que o cliente usaria?','Planilha, outro sistema ou até um estagiário, e esse é o seu concorrente de verdade.',38,32), ITEM('2. O que você tem que essas alternativas não têm?','Só conta o que o cliente consegue perceber hoje, o que tá no seu roadmap fica de fora.',38,32), STAGE(ROWS(*[CARD(LB('Alternativa')+d+BIG(t,36),'26px 28px',16,'; flex: 1; justify-content: space-between') for t,d in [('Planilha',SHEET),('Outro sistema',SYS),('Um estagiário',PERSON)]],gap=16).replace('align-items: stretch','align-items: stretch; flex: 1; min-height: 0')),gap=34),
 PAGE(ITEM('3. O que isso muda pro cliente?','Cada diferença precisa virar um ganho que ele sente no dia a dia.',38,32), ITEM('4. Quem mais se importa com esse ganho?','Esse é o seu cliente ideal e quase sempre é um grupo bem menor do que você gostaria.',38,32), STAGE(ROWS(CARD(LB('Diferença')+BIG('Lembrete automático',34),'26px 28px',12,'; flex: 1; justify-content: center'),ARROW(),CARD(LB('Ganho')+BIG('Menos paciente faltando',34),'26px 28px',12,'; flex: 1; justify-content: center'),gap=16).replace('align-items: stretch','align-items: stretch; flex: 1; min-height: 0'), SOFT(LB('Quem mais se importa')+BIG('Clínicas que vivem de agenda cheia',36),'26px 30px',10,'; flex: 1; justify-content: center'),gap=18,just='flex-start'),gap=34),
 PAGE(ITEM('5. Em que prateleira o cliente procura você?','A categoria é o atalho que faz o cliente entender o resto, e se ela tá errada ele compara você com quem não devia.',44,36), STAGE(SHELF(['Software de gestão','Agenda online','CRM'],1))),
 PAGE(H('Responde as cinco por escrito antes de mexer no site, no logo ou no anúncio e salva pra fazer junto com o seu sócio.',46), STAGE(TBL(['Pergunta','Sua resposta'],[['Alternativas',''],['Diferença',''],['Ganho',''],['Cliente ideal',''],['Categoria','']],32))),
]
# 22/12 Proposta · escuro
C[(22,'proposta','dark')]=[
 PAGE(H('Como eu leio a proposta comercial de um SaaS em 10 minutos (e as 4 marcações que quase sempre aparecem)\xa0👉',48), STAGE(DOC([LINE('A nossa empresa foi fundada em 2015...','strike'),LINE('“Hoje a gente perde paciente porque ninguém confirma a consulta”','hl'),LINE('Investimento: R$ ____'),LINE('Plataforma completa e intuitiva...')],extra=f'<div style="display: flex; gap: 12px; flex-wrap: wrap">{NOTE("1")}{NOTE("2")}{NOTE("3")}{NOTE("4")}</div>'))),
 PAGE(ITEM('1. A primeira página fala de quem?','Se ela começa com “a nossa empresa foi fundada em...” o cliente já desligou, porque a primeira página é dele e do problema dele.',38,32), ITEM('2. O problema tá escrito com as palavras do cliente?','Eu procuro a frase que o cliente disse na reunião e se a proposta usa outras palavras ele não se reconhece.',38,32), STAGE(DOC([LINE('A nossa empresa foi fundada em...','strike'),LINE('“Ninguém confirma a consulta e a agenda fica com buraco”','hl')],'Página 1',extra=NOTE('As palavras que o cliente usou na reunião'))),gap=34),
 PAGE(ITEM('3. O preço aparece antes ou depois do valor?','Quando o preço vem antes de o cliente entender o que muda pra ele, ele passa o resto da proposta procurando desconto.',44,36), STAGE(ROWS(DOC([LINE('1. Preço'),LINE('2. O que muda pra você')],'Ordem que trava',extra=NOTE('Procura desconto')),DOC([LINE('1. O que muda pra você'),LINE('2. Preço')],'Ordem que vende',extra=NOTE('Entende o valor')),gap=18).replace('align-items: stretch','align-items: stretch; flex: 1; min-height: 0'))),
 PAGE(ITEM('4. A proposta diz o mesmo que o seu site?','Eu abro os dois lado a lado e se o site promete uma coisa e a proposta destaca outra o cliente fica sem saber qual é a verdadeira.',44,36), STAGE(ROWS(DOC([BIG('“Agenda sem buraco”',34)],'Site'),ARROW('≠',64),DOC([BIG('“Prontuário completo”',34)],'Proposta'),gap=16).replace('align-items: stretch','align-items: stretch; flex: 1; min-height: 0'))),
 PAGE(H('Pega a última proposta que você mandou, faz essas quatro marcações ainda hoje e salva pra usar na próxima.',48), STAGE(CHECK(['A primeira página fala do cliente','O problema tá nas palavras dele','O valor vem antes do preço','A proposta diz o mesmo que o site'],'As quatro marcações',38).replace('display: flex; flex-direction: column','display: flex; flex: 1; justify-content: space-around; flex-direction: column',1))),
]
def capa_html(title,mode,raw=False):
    # Capa do brand kit (Figma / Claude Design), sem o emoji 👉, nas cores do carrossel (15 de Dezembro, 2026)
    body=f'''<div style="position: relative; width: 1080px; height: 1350px; overflow: hidden; background: {{{{bg}}}}; {FONT}; color: {{{{txt}}}}">
  <div style="position: absolute; left: 108px; right: 108px; top: 82px; height: 92px; display: flex; align-items: center; justify-content: space-between">
    <span style="width: 300px; font-family: 'Courier Prime', monospace; font-weight: 700; font-size: 16px; color: {{{{txt}}}}">BRANDING</span>
    <img src="AVATAR" alt="Mateus Ritter" style="width: 92px; height: 92px; border-radius: 50%; object-fit: cover; display: block">
    <span style="width: 300px; text-align: right; font-family: 'Courier Prime', monospace; font-size: 16px; color: {{{{sup}}}}">POSICIONE-SE<br><b>OU SERÁ POSICIONADO</b></span>
  </div>
  <div style="position: absolute; left: 108px; width: 864px; top: 174px; bottom: 192px; display: flex; flex-direction: column; justify-content: center; gap: 36px">
    <h1 style="margin: 0; font-weight: 500; font-size: 80px; line-height: 1.05; letter-spacing: -0.04em; color: {{{{txt}}}}">{e(title.replace('\xa0👉','').replace(' 👉','').strip())}</h1>
  </div>
  <div style="position: absolute; left: 108px; right: 108px; top: 1158px; display: flex; align-items: center; justify-content: space-between">
   <div style="display: flex; flex-direction: column; gap: 4px">
    <div style="display: flex; align-items: center; gap: 10px"><span style="font-weight: 600; font-size: 32px; color: {{{{txt}}}}">Mateus Ritter</span><svg width="28" height="28" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#4193EF"></circle><path d="M7 12.5l3.2 3.2L17 9" stroke="#FFFFFF" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"></path></svg></div>
    <span style="font-weight: 400; font-size: 26px; color: {{{{sup}}}}">Posicionamento para SaaS B2B</span>
   </div>
   <div style="width: 88px; height: 88px; box-sizing: border-box; border-radius: 50%; border: 2px solid {{{{line}}}}; display: flex; align-items: center; justify-content: center"><svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="{{{{txt}}}}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"></path></svg></div>
  </div>
</div>'''
    if raw: return body
    h=body.replace('AVATAR','avatar.jpg')
    for k,v in PAL[mode].items(): h=h.replace('{{'+k+'}}',v)
    return '<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&amp;family=Courier+Prime:wght@400;700&amp;display=swap" rel="stylesheet"><style>body{margin:0}</style></head><body>'+h+'</body></html>'
CAPA={17: 'A pergunta que a Superhuman fez pros usuários pra descobrir pra quem vender\xa0👉', 18: 'A Salesforce fez um protesto contra o próprio mercado e foi assim que todo mundo entendeu o que ela vendia\xa0👉', 20: 'As 5 perguntas que todo posicionamento de SaaS precisa responder (e na ordem certa)\xa0👉', 22: 'Como eu leio a proposta comercial de um SaaS em 10 minutos (e as 4 marcações que quase sempre aparecem)\xa0👉'}
os.makedirs(f'{OUT}/pv',exist_ok=True)
for (day,kw,mode),slides in C.items():
    for i,c in enumerate(slides,1):
        fn=f'd{day}-carrossel-{kw}-{i:02d}'
        h=capa_html(CAPA[day],mode) if i==1 else slide_html(c,mode,fn,False)
        open(f'{OUT}/pv/{fn}.html','w').write(h)

def dcwrap(body,mode,title):
    t=slide_html('@@',mode,title,True)
    a=t.index('<div style="position: relative'); b=t.index('</x-dc>')
    return t[:a]+body.replace('AVATAR',AVB)+'\n'+t[b:]
os.makedirs(f'{OUT}/dc',exist_ok=True)
for (day,kw,mode),slides in C.items():
    for i,c in enumerate(slides,1):
        fn=f'd{day}-carrossel-{kw}-{i:02d}'
        title=f'{day} de Dezembro · Carrossel · {kw} · {i}/{len(slides)}'
        h=dcwrap(capa_html(CAPA[day],mode,True),mode,title) if i==1 else slide_html(c,mode,title,True)
        open(f'{OUT}/dc/{fn}.dc.html','w').write(h)

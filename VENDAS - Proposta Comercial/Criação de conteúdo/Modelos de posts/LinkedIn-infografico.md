# Modelo · Infográfico de LinkedIn

## Referências e padrão (atualizado em 1 de Dezembro, 2026)

As referências de infográfico que Ritter mandou estão em `LinkedIn-infografico/referencias/` (posts de Victor Wendt, Self:Creative). **Delas, só vale a ideia do formato:** uma imagem que explica uma mensagem só, com um desenho no centro e pouco texto. **Não repita os gráficos nem os elementos delas** (dois círculos, curva, rosca, gargalo, funil, grade de frameworks, fonte serifada, fundo de papel). Ritter achou parecido demais na primeira tentativa.

- **O desenho nasce da pauta e do mundo do dono de SaaS:** uma agenda da semana, a tela de um celular com mensagens do time, um checklist de planejamento, uma proposta, um CRM, uma página de site, uma conversa. Algo que ele reconhece da própria rotina.
- **Uma mensagem por imagem**, e o desenho prova essa mensagem sem precisar de explicação. Se a mensagem cabe numa frase, talvez seja Tweet e não infográfico.
- **Visual da marca, sempre:** avatar com selo, "Mateus Ritter" e "Posicionamento para SaaS B2B" no topo; Instrument Sans; título em peso 600; cores do brand kit (`#252F25`, `#F8F8F6`, apoio `#667266` ou `#ABB9AB`, linhas `#D7D7C9` ou `#445644`, superfície `#E4E4D2` ou `#3A4A3A`); frase de fechamento embaixo. Modo claro ou escuro.
- **Formato:** 1080 × 1350 (4:5), PNG.
- Gerador: `gerar_infografico.py` (agenda, celular e checklist), para adaptar a cada pauta.

O exemplo "Rebobinando" abaixo continua valendo como está; os próximos seguem o estilo acima.


Formato aprovado por Ritter em 24 de Novembro, 2026, a partir dos posts de maior compartilhamento do perfil de Nicole Zadinello (B2B Insiders): uma imagem que resume uma ideia inteira num quadro visual, salva e repassada como material de consulta. O texto do post explica a imagem.

Exemplo de referência: `LinkedIn-infografico/exemplo-escuro.png` e `exemplo-claro.png` ("Rebobinando uma venda perdida no preço"). Serve para calibrar estrutura e respiro, não para copiar.

## Visual

- Base do template Tweet: 1080 × 1350, avatar, nome com selo e "Posicionamento para SaaS B2B" no topo, Instrument Sans, cores do brand kit (`#252F25` e `#F8F8F6`, apoio `#ABB9AB` ou `#667266`, linhas `#445644` ou `#D7D7C9`). Modo claro ou escuro.
- Pouca informação e muito respiro: no máximo 5 ou 6 itens, uma frase curta por item, um rótulo pequeno em cima (quando, número, nome).
- Um destaque só (uma etiqueta, um corte), e uma frase de fechamento abaixo do quadro.
- Nada de caixas dentro de caixas, fonte de máquina de escrever, caixa alta, texto pequeno demais ou elementos encostados.

## Estruturas que funcionam

- Linha do tempo de trás para frente ("Rebobinando…").
- Antes e depois em duas colunas ("Como o seu SaaS se descreve" e "O que o cliente compra").
- Grade de leis ou princípios, cada um com uma ação prática.
- Caminho ou funil simples ("Onde a sua mensagem vaza").

## Texto

- Linguagem do Ritter, com curadoria de vocabulário antes de entregar: sem jargão de vendas ("comitê", "demo", "pipeline", "lead"), conforme `Linguagem-do-Ritter.md`.
- Sem número de pesquisa sem fonte lida. Marca real só se a afirmação sobre ela for verificável.
- Post: duas primeiras linhas com tensão antes do "ver mais", parágrafos curtos explicando o quadro, pergunta para comentar no fim, até três hashtags.
- Um infográfico por semana como post principal do LinkedIn, mais 2 ou 3 textos adaptados do Instagram.
- **No Instagram (decisão de 7 de Dezembro, 2026):** os carrosséis usam este mesmo design, um desenho por slide, sem foto (`gerar_carrossel_instagram.py`, nesta pasta).
- **Variedade (pedido de 7 de Dezembro, 2026):** além das telas (site, recibo, conversa, perfil, checklist), use tabelas, gráficos simples (barras, linha, pizza, escala, funil) e ícones da biblioteca do brand kit, variando ao longo do post e da semana. Gráfico sem número inventado: só ilustrativo ou com fonte verificável.

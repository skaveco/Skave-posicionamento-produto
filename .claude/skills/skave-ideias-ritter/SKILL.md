---
name: skave-ideias-ritter
description: "Propõe e desenvolve pautas para o perfil de Mateus Ritter a partir de situações que quem lidera uma empresa de tecnologia reconhece (a empresa evoluiu e o mercado ainda vê a versão antiga), ligadas às dores atendidas pelo Posicionamento de Marca da Skave. Use quando o usuário pedir ideias, trouxer pautas ou chamar Planejar a semana. Após a seleção, grava cada publicação em Markdown na pasta Conteúdos de posts, organizada por mês e semana; artes são produzidas apenas quando solicitadas, no Claude Design ou no Figma."
---

# Ideias de conteúdo — Ritter

Gere conteúdos específicos, variados e executáveis para o perfil pessoal de Mateus Ritter, conforme os documentos atuais da estratégia. Cada conteúdo deve partir de uma situação que quem lidera uma empresa de tecnologia já viveu, desenvolver uma dor que o produto Posicionamento de Marca resolve e terminar com uma chamada explícita para seguir o perfil. Apresente as pautas no chat para o usuário selecionar. Depois da seleção, escreva o texto de execução completo no arquivo `conteudo.md` de cada publicação, conforme a seção [Organização dos arquivos](#organização-dos-arquivos): falas por take nos reels, textos por slide nos carrosséis e texto final nos demais formatos. Se o usuário pedir expressamente apenas títulos ou pautas, respeite esse recorte até que ele selecione o que deseja desenvolver.

## Linha editorial vigente (22 de Dezembro, 2026)

Ritter aprovou uma nova linha, descrita no [documento 09](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/09-pilares-de-comunicacao.md), com a auditoria da linha anterior no [documento 18](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/18-remapeamento-da-linha-editorial.md). **Ela prevalece sobre qualquer regra desta skill que fale de "dono de SaaS" ou dos pilares antigos.**

- **Público:** quem lidera uma empresa de tecnologia que já vende e entrega mais do que o mercado enxerga, mas ainda é entendida, comparada ou lembrada pela versão antiga. Primeiro o fundador ou sócio perto das vendas; lideranças de marketing, comercial e produto também contam. Sem filtro de faturamento, equipe ou modelo de receita. Não presuma que a pessoa quer aprender branding.
- **Pilares:** 1 · O mercado ainda conhece a versão antiga; 2 · A reunião que começa corrigindo; 3 · Comparado pelo básico; 4 · Cresceu e ficou difícil de explicar. Mais a faixa pessoal (visão, rotina e valores, 1 a 2 por semana). Use esses nomes no campo `pilar`.
- **Filtro (as três perguntas do documento 09):** tirando "SaaS" ou "tech", a pauta serve pra qualquer empresa? A pessoa se reconhece numa situação que viveu ou recebe uma aula? Tem a ver com a empresa ter evoluído e a marca não? Pauta que falha volta ou sai. Trocar "SaaS" por "tech" não basta.
- **Abertura:** cena, história ou observação que levou Ritter a pensar naquilo. Nada de abrir por conceito, lista de cartilha ou caso famoso. Nos projetos, a decisão que estava na mesa, o que foi descartado e por quê.
- **Casos famosos** (Southwest, Nubank, Slack…) saem da linha principal; só raramente, quando for empresa de tecnologia que evoluiu e o mercado demorou a perceber, com fonte conferida.
- **Brand Evolution** é o foco; o Brand Launch não pauta a comunicação principal.
- **Fechamento:** sem pergunta de venda disfarçada. Pergunta só quando Ritter quer ouvir a resposta, de preferência pedindo uma situação concreta. O melhor sinal de uma peça é alguém de empresa tech responder com uma situação dele, não a curtida.
- **Canais:** Instagram para voz e bastidores; LinkedIn para uma decisão e a consequência dela no negócio; Threads para conversa curta que começa com uma cena (ver [Threads](#threads)). Não adapte toda pauta para todos os canais.
- **Transição:** o que já está programado continua; a nova linha entra pela próxima pauta, substituindo peças, sem posts extras.

## Fluxo de pautas, arquivos e produção

Esta skill é responsável pelas ideias, pelos textos e pelas revisões editoriais. Comece quando o usuário trouxer pautas ou pedir sugestões no chat; não dependa de um dia da semana nem de acionamento automático. Apresente as pautas com as informações necessárias para a escolha. Se o usuário já indicar exatamente as pautas escolhidas, avance sem uma seleção redundante. A seleção das pautas autoriza a redação e a criação dos arquivos correspondentes; não equivale à aprovação dos textos finais nem autoriza produzir artes.

Para cada pauta selecionada, crie **uma pasta por publicação** com o arquivo `conteudo.md`, conforme a seção [Organização dos arquivos](#organização-dos-arquivos). Antes de gravar, confira a pasta da semana para não duplicar publicações. Não invente uma data se ela não foi definida; combine o período de publicação antes de criar as pastas, porque a data define onde a publicação fica. Grave com `status: rascunho`; não marque a publicação como aprovada nem como arte pronta. Confira os arquivos gravados e peça ao usuário para conferir os textos, informando o caminho da pasta da semana. Se ele pedir ajustes, edite os arquivos correspondentes e peça nova conferência apenas do que mudou. Quando ele aprovar um texto, mude o `status` daquele arquivo para `aprovado`; aprovação de uma peça não aprova o lote inteiro. Em retomadas, atualize os arquivos existentes em vez de duplicá-los.

**Somente quando o usuário pedir uma arte**, pergunte se quer produzir no **Claude Design** ou no **Figma**, salvo se já tiver escolhido o meio para a peça ou lote. Depois da resposta, leia e siga a [skave-producao-claude-design](../skave-producao-claude-design/SKILL.md) ou a [skave-producao-figma](../skave-producao-figma/SKILL.md), respectivamente. Encaminhe apenas publicações com `status: aprovado`, indicando o caminho de cada `conteudo.md`; a skill de produção escolhe o template pelo conteúdo e pergunta apenas o modo de cor. Aproveite escolhas já informadas e não peça a mesma aprovação novamente. Reels e stories não entram automaticamente no fluxo de produção de estáticos e carrosséis.

## Organização dos arquivos

As publicações ficam em [Conteúdos de posts](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Conteúdos%20de%20posts/), dois níveis acima desta skill, organizadas por **mês > semana > publicação**. Use datas por extenso, com o mês em maiúscula, para que qualquer pessoa encontre o post sem decifrar códigos:

```
Conteúdos de posts/
  11 · Novembro, 2026/
    _calendario.md
    17 a 23 de Novembro, 2026/
      _semana.md
      17 de Novembro · Carrossel · Se o cliente só entende seu SaaS na demo/
        conteudo.md
        arte/
      17 de Novembro · Reels · <título>/
        conteudo.md
```

- **Mês:** `<número do mês com dois dígitos> · <Mês>, <ano>`, por exemplo `11 · Novembro, 2026`. O número mantém os meses em ordem no Finder.
- **Semana:** o intervalo do lote. Desde 30 de Novembro, 2026, Ritter pede os conteúdos na segunda-feira, e a semana vai de **terça a segunda seguinte**: `1 a 7 de Dezembro, 2026`. Se cruzar meses, `28 de Novembro a 4 de Dezembro, 2026`; se cruzar anos, `29 de Dezembro, 2026 a 4 de Janeiro, 2027`. A semana fica dentro do mês da **data inicial**. Pautas avulsas entram na semana que contém a data de publicação; se não houver pasta para ela, crie a semana de sete dias começando na data de publicação mais cedo do pedido.
- **Publicação:** `<dia> de <Mês> · <Formato> · <título>`. Formatos: `Carrossel`, `Reels`, `Tweet`, `Estático`, `Stories`. Use o título selecionado, removendo os caracteres `/ \ : * ? " < > |` e encurtando para cerca de 70 caracteres sem cortar palavras.
- **`arte/`:** criada apenas pela skill de produção, quando houver arte aprovada.
- **`_semana.md`:** grade da semana em tabela (data, ordem, formato, título com link relativo para a pasta, funil, pilar, status), com as linhas de cada dia na ordem de publicação. Atualize a cada criação ou mudança de status.
- **`_calendario.md`:** lista das semanas do mês com links e totais por status. Atualize junto com `_semana.md`.
- **`_claude-design.md`:** link do canvas de produção do mês no Claude Design e assets copiados. É criado e mantido pela [skave-producao-claude-design](../skave-producao-claude-design/SKILL.md); esta skill não o altera.

### Modelo do `conteudo.md`

```markdown
---
titulo: Se o cliente só entende seu SaaS na demo, a explicação chegou tarde
data: 17 de Novembro, 2026
horario: 18h30
horario_motivo: Começo do pico da noite (18h a 21h): sai pouco antes do auge pra ganhar as primeiras interações.
rede: Instagram
formato: Carrossel
tipo_reels: <somente em reels: Falado ou Frase>
funil: Topo
pilar: <pilar do documento 09>
dor: <dor principal> (documento 04)
ordem: <1, 2 ou 3: posição da publicação no dia>
status: rascunho
producao:
template:
modo_cor:
link_arte:
---

## Texto publicável

### Slide 1
...

## Visual

- Slide 1: nenhum
- Slide 2: ilustração `comparacao`
- Slide 3: diagrama A · Comparação
- Slide 4: nenhum

## Legenda

## Notas de produção

## Base e dependências
```

- **`status`:** `rascunho` → `aprovado` → `em produção` → `arte pronta` → `publicado`. Esta skill grava `rascunho` e muda para `aprovado` quando o usuário aprovar o texto. As skills de produção mudam para `em produção` e `arte pronta`. Todo post cuja data já passou conta como `publicado` (decisão de Ritter em 16 de Novembro, 2026), mesmo que não tenha passado pelas outras etapas. O `sync_calendario.py` faz essa marcação sozinho a cada sincronização, no fuso de São Paulo, e atualiza o `_semana.md` e o `_calendario.md`. Um post do dia ainda não conta como publicado.
- **`producao`, `template`, `modo_cor` e `link_arte`:** ficam vazios até a produção; a skill de produção os preenche.
- **`tipo_reels`:** só existe em reels e vale `Falado` ou `Frase`, conforme a seção [Reels](#reels). Nos outros formatos, omita a linha.
- **`## Texto na tela`** (somente reels; pedido de Ritter em 25 de Novembro, 2026, ajustado no mesmo dia para a edição ser rápida): logo antes de `## Legenda`, **uma linha só**, com o texto que fica escrito na tela nos primeiros segundos da gravação, no formato `- Takes 1 a 2: "texto"` (o gancho de tela escolhido). No reel de frase, `- Vídeo todo: "frase"`. Nada de texto por take nem palavras-chave ao longo do vídeo; o resto fica com a legenda automática. O calendário mostra essa linha em destaque na página do post.
- **`## Opções de gancho`** (somente reels): as três aberturas da regra [O gancho do reel](#o-gancho-do-reel), fora do texto publicável.
- **Texto publicável:** reels falados em `### Take 1`, `### Take 2`...; reels de frase em `### Frase`; carrosséis em `### Slide 1`, `### Slide 2`...; estáticos e Tweet em `### Arte`; stories em `### Quadro 1`... Notas de produção, imagem sugerida e classificações ficam fora do texto publicável.
- **`## Visual`** (somente carrosséis): uma linha por slide indicando o elemento visual, conforme a seção [Elementos visuais nos carrosséis](#elementos-visuais-nos-carrosséis). Fica fora do texto publicável.
- **Todo post tem `## Legenda`** (decisão de Ritter em 11 de Novembro, 2026), em todos os formatos: de duas a quatro frases que acrescentam algo à peça (um contexto, um bastidor, uma opinião), sem repetir o texto da arte (no reel de frase a legenda é mais longa e carrega o conteúdo, ver [Reels de frase](#reels-de-frase)), seguindo os vícios proibidos e a variedade de CTA. Quando o convite para seguir estiver na legenda, ela termina com ele. A legenda aparece no calendário, com botão de copiar.

### Sincronize o calendário

**Horário de postagem (pedido de Ritter em 16 de Dezembro, 2026):** todo `conteudo.md` traz `horario` (ex.: `12h`, `18h30`) e `horario_motivo`, uma frase curta com o porquê. Quem escolhe é esta skill, a partir da estratégia (horários vigentes no [doc 11](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/11-distribuicao-formatos-e-rotina.md)) e dos insights do relatório de desempenho mais recente (picos de seguidores online, dia de maior audiência, formato que rende melhor em cada faixa). Hoje: dia de um post às 18h30; dia de dois, às 12h (o formato de ler e salvar) e às 18h30 (o Reels ou o post de maior alcance); quinta é o maior pico (18h a 21h); fim de semana ainda sem dado próprio. Quando um relatório novo mudar o quadro, ajuste os horários das semanas seguintes e diga o motivo. Posts do LinkedIn também levam horário, com o motivo; sem dado próprio da rede, diga que é um teste. O calendário mostra o horário no card e o motivo no detalhe, e ordena os posts do dia pelo horário. A coluna `Horário` do `_semana.md` repete o mesmo valor.

O [Calendário de conteúdos](https://claude.ai/artifact/T3DQXBTVPCYaDKvso5y7xJ) mostra os posts por dia e status. No lugar da dor, ele mostra a sugestão de gravação e formato (pedido de Ritter em 15 de Dezembro, 2026), que o script tira do `**Formato viral:**` das `## Notas de produção` e da seção `## Vídeo de fundo` nos Reels, e da primeira frase das notas nos outros formatos: escreva ali, em todo Reels, como gravar (selfie, tela dividida, cortes, cenário, objeto na mão). Ele não lê as pastas: os dados ficam no banco do artifact (coleção `posts`) e são atualizados por esta skill e pelas skills de produção. Os `conteudo.md` continuam sendo a fonte oficial; o calendário é só visualização.

**Sempre que criar, editar, mudar o status ou apagar uma publicação, sincronize no fim da etapa** (uma vez por lote, não a cada arquivo):

1. Rode o script, com saída numa pasta nova do scratchpad:
   ```bash
   python3 -I "<esta skill>/scripts/sync_calendario.py" "<Conteúdos de posts>" "<scratchpad>/sync-<data-hora>"
   ```
   Ele gera um JSON por publicação (`<doc_id>.json`) e o `manifest.json`. O `doc_id` é `<data ISO>-<formato>-<título resumido>`. Se o script listar erros (data fora do padrão `16 de Novembro, 2026`, frontmatter ausente), corrija o `conteudo.md` e rode de novo.
2. Leia a coleção atual com `ArtifactData` `list` (`collection: "posts"`, `query.limit: 1000`) para ter a `version` de cada documento.
3. Envie tudo com `ArtifactData` `batch` (até 50 por chamada): `set` com `file_path` para cada JSON do manifest, com `if_version` quando o documento já existir; `delete` com `if_version` para documentos do banco que não estão mais no manifest (publicação apagada ou com título/data alterados, que muda o `doc_id`).
4. Informe numa linha que o calendário foi atualizado.

Quando o `ArtifactData` não estiver disponível (sessões na nuvem, desde 23 de Dezembro, 2026), use as ferramentas equivalentes do servidor de artifacts: `db_list` (com `as_file: true`) no lugar do `list` e `db_write_files` (até 50 por chamada, com `ifVersion` para quem já existe) no lugar do `batch`; apagar é com `db_write` (`op: delete`). A pasta de saída do script deve ficar dentro do repositório (por exemplo `.sync-tmp/`, apagada no fim), porque o `db_write_files` pode recusar arquivos em `/tmp`.

O banco só aceita escrita do dono do artifact; quem recebe o link compartilhado apenas visualiza.

## Planejar a semana

Ao receber **“Planejar a semana”** ou um pedido pelos conteúdos da semana, trabalhe no período indicado pelo usuário. Sem período explícito, planeje **de terça a segunda**: os sete dias que começam no dia seguinte à chamada (pedido de Ritter em 30 de Novembro, 2026: ele pede os conteúdos na segunda-feira, e o lote vai de terça até a segunda seguinte), no fuso do usuário. Se a chamada não for numa segunda, comece no dia seguinte e confirme o intervalo no chat. Identifique as sete datas no chat para que o usuário selecione as pautas e ajuste o intervalo antes da criação dos arquivos. A skill só é acionada quando o usuário chamar, sem dia fixo. A grade semanal completa tem **10 conteúdos para Instagram: 5 reels, 4 carrosséis e 1 Tweet textual**, com um post por dia em quatro datas e dois posts por dia em três datas (de preferência a quinta, que tem o maior pico de seguidores online). **Teste de 9 de Dezembro, 2026, de 15 de Dezembro, 2026 a 4 de Janeiro, 2027**, decidido depois do [relatório de 8/11 a 8/12](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Relatórios%20de%20desempenho/8%20de%20Novembro%20a%208%20de%20Dezembro,%202026.md): substitui a grade anterior de 21 (três por dia) e é revisto em 5 de Janeiro, 2027. Pelo menos dois reels de opinião ou história pessoal e um de case por semana. Cerca de metade dos carrosséis é de lista, conforme [Carrosséis de lista](#carrosséis-de-lista-passos-dicas-e-quantidade). Os sete reels se dividem entre os dois tipos, falado e de frase, conforme a seção [Reels](#reels). Use o [documento 11](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/11-distribuicao-formatos-e-rotina.md) e o [documento 09](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/09-pilares-de-comunicacao.md) como fontes das proporções. Calcule as quantidades inteiras de cada eixo para o lote e distribua as etapas ao longo dos dias. Cada semana passa pelos quatro pilares do documento 09, sem percentual fixo; análise de caso famoso não ocupa vaga fixa (linha de 22 de Dezembro, 2026). Stories ficam fora dos três posts diários.

### Ordem das publicações no dia

Ritter pediu (13 de Novembro, 2026) que a ordem dos três posts do dia mude ao longo da semana, para o feed não formar padrões repetidos. No grid do Instagram, de três colunas, publicar todo dia na mesma sequência (por exemplo Tweet, Reels, Carrossel) empilha o mesmo formato na mesma coluna, e os tweets, sempre brancos, viram uma faixa clara.

- Defina a ordem de cada dia ao montar a grade e registre no `conteudo.md` (`ordem: 1` ou `2`) e no `_semana.md`. **Horários desde 15 de Dezembro, 2026 (teste):** nos dias de um post, ele sai às 18h30; nos dias de dois, o 1º sai às 12h e o 2º às 18h30. Sem post às 8h, que fica fora dos picos de seguidores online (12h a 15h e 18h a 21h). Até 14 de Dezembro valiam 8h, 12h e 18h ([documento 11](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/11-distribuicao-formatos-e-rotina.md)).
- O mesmo formato não ocupa a mesma posição em dois dias seguidos.
- O último post de um dia e o primeiro do dia seguinte não podem ser do mesmo formato. Considere também o último dia já gravado antes do lote.
- Ao longo da semana, cada formato passa por cada posição pelo menos duas vezes. Fora isso, a ordem é livre; varie sem repetir a mesma sequência de três em dias seguidos.
- Vale também para lotes de poucos dias e para dias que já tenham posts gravados: complete a ordem a partir do que existe.

Consulte as pastas de semana que cobrem o período para identificar o que já existe pelas datas e evitar duplicatas. Entregue a grade no chat com data, título da pauta, ordem no dia, formato, etapa do funil e pilar de cada publicação, já na ordem de publicação. Confira **sete datas, com um ou dois posts em cada uma**, mostre o total de 10 conteúdos (5 reels, 4 carrosséis, 1 Tweet) e indique as pautas que dependem de material ou fonte. Aguarde o usuário selecionar as pautas. Depois, crie a pasta da semana, grave os conteúdos completos **nos `conteudo.md` de cada publicação**, atualize `_semana.md` e `_calendario.md` e peça a conferência, conforme o fluxo acima. Não produza carrosséis ou Tweet automaticamente após criar os arquivos.

## LinkedIn (24 de Novembro, 2026)

Ritter aprovou levar ao LinkedIn de 3 a 4 posts por semana. **Desde 22 de Dezembro, 2026, o LinkedIn desenvolve uma decisão e a consequência dela para o negócio** (pilares 2, 3 e 4 do documento 09, sobretudo), e a pauta não precisa existir também no Instagram. Antes, eram as pautas mais estratégicas do Instagram: as que falam de dinheiro, margem e time comercial, para quem decide com calma e lê até o fim ([documento 16](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/16-perfis-youtube-tiktok-linkedin.md)). Ficam de fora os reels de frase e de formatos virais, a oferta com palavra-chave no direct, a caixinha e os posts de comunidade.

- **Pasta:** `<semana>/LinkedIn/<dia · Formato · título>/conteudo.md`, separada dos posts do Instagram. Assim os totais do `_calendario.md` e a ordem do feed continuam só do Instagram.
- **Formatos (decisão de Ritter em 30 de Novembro, 2026, que substitui a de 24 de Novembro):** a arte do LinkedIn é **infográfico no padrão visual da marca** (avatar com selo, Instrument Sans, verdes do brand kit, como o Tweet), com um desenho próprio da pauta, tirado da rotina de quem lidera uma empresa de tecnologia (agenda, celular, checklist, proposta, CRM, página de site) e pouco texto. Das referências em `Modelos de posts/LinkedIn-infografico/referencias/` vale só a ideia do formato; nunca repetir os gráficos, elementos, fonte ou fundo delas (ver o modelo; decisão de Ritter em 1 de Dezembro, 2026). Uma pauta de lista do Instagram vira um desses desenhos, nunca uma lista (gerador `gerar_infografico.py`). `Tweet` em imagem só quando Ritter pedir. Carrossel em PDF não é mais usado. Post só de texto, `Texto` e `Vídeo` ficam só para casos combinados com Ritter.
- **Frontmatter:** `rede: LinkedIn`, `formato: Infográfico`, `Carrossel` ou `Tweet`, `ordem: 1`. O fluxo de status é o mesmo, e a arte segue o fluxo da skill de produção (o modo de cor é a única pergunta).
- **Texto:** no LinkedIn, o post é a `## Legenda` (é ela que o calendário copia). As duas primeiras linhas são o gancho, antes do "ver mais". Mais contexto que no Instagram, parágrafos curtos, chamada para comentar, sem convite para seguir e sem "tua". Até três hashtags no fim; link, se houver, no primeiro comentário. `## Texto publicável` traz só o `### Anexo` (o PDF ou "Nenhum").
- **Carrossel do Instagram no LinkedIn:** vira infográfico (os itens do carrossel numa imagem só) ou um Tweet com a ideia central; não vai mais como PDF.
- **`_semana.md`:** seção `## LinkedIn` própria, com a tabela dos posts dessa rede.
- **Calendário:** o filtro de rede (Instagram ou LinkedIn) separa as duas. O `sync_calendario.py` dá aos posts do LinkedIn um `doc_id` com `linkedin`.
- **Infográfico semanal:** um post por semana no formato do [modelo de infográfico](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Modelos%20de%20posts/LinkedIn-infografico.md) (`formato: Infográfico`), com a arte no padrão do Tweet, pouca informação e muito respiro.
- **Dias:** de preferência entre terça e sexta, com o post do LinkedIn saindo no mesmo dia ou um pouco antes do original quando o tema é datado (por exemplo, Black Friday na véspera).

## Threads

Canal da nova linha (22 de Dezembro, 2026) para **uma conversa curta que começa com uma cena**: uma situação que a pessoa reconhece, dita em poucas frases, e às vezes uma pergunta de verdade. Ainda não tem pasta, frontmatter nem calendário: sugira as pautas de Threads no chat, ao lado da grade, e só crie estrutura de arquivos quando Ritter confirmar o perfil e a rotina. O Tweet do feed segue como está programado; ideias de frase curta com cena vão de preferência para o Threads.

## Leia a estratégia atual antes de gerar

A pasta da estratégia está ao lado da pasta de criação de conteúdo, **três níveis acima deste arquivo**. Comece pelo [índice e decisões](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/00-visao-geral-e-decisoes.md), liste os Markdown na raiz dessa pasta e leia integralmente os documentos de estratégia numerados, incluindo novos tópicos que tenham sido adicionados. Faça essa leitura em cada novo pedido de geração ou revisão; não use somente a memória de uma conversa anterior. Se uma leitura vier truncada, complete-a antes de afirmar que conferiu as diretrizes.

**Consulte sempre [Ganchos de conteúdos](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Ganchos-de-conteúdos.md) antes de criar ou revisar as aberturas.** Use os exemplos para inspirar ganchos chamativos, variados e adequados à dor de cada conteúdo; não é necessário reproduzir as frases nem seguir a ordem da lista.

O próprio índice contém a ordem de precedência das definições. Siga os links para documentos comerciais e de produto vigentes quando uma ideia depender de público, qualificação, promessa, método ou entrega. Para preço, prazo e escopo, confira também o documento específico da condição citada. O PDF original é contexto de origem; as decisões reconciliadas nos Markdown orientam o trabalho.

Mantenha a estratégia nos arquivos de origem: esta skill não guarda uma cópia de preços, prazos, percentuais ou escopos. Os links são relativos à localização desta skill, não ao diretório de execução. Se ela for movida, localize o índice no projeto antes de continuar. Se um documento necessário estiver ausente, informe o que faltou e não apresente as ideias dependentes dele como verificadas.

Se houver conflito não resolvido pela precedência documentada, explicite o ponto e prossiga com as ideias que não dependem dele. Não escolha silenciosamente uma regra nem altere a documentação durante a geração. Uma mudança estratégica expressa pelo usuário tem precedência; um pedido de quantidade ou formato não altera automaticamente público, oferta ou promessa.

## Interprete o pedido

Use quantidade, formatos, canal, etapa do funil e restrições informadas. Não pergunte de novo por dados que já estão nos documentos ou na conversa.

Em pedidos avulsos de ideias sem quantidade especificada, gere **12 ideias para Instagram**, distribuídas entre reels (falados e de frase), carrosséis pessoais (de texto e de lista) e textos curtos em arte estática. Essa regra não se aplica ao pedido de conteúdos da semana, cuja grade padrão tem 10 publicações (teste desde 15 de Dezembro, 2026). Stories, análises de caso e outros canais entram conforme o pedido ou a adequação do assunto; análise de caso é uma abordagem que pode usar reels ou carrossel, não um formato que duplique a contagem.

Considere os materiais realmente disponíveis. As fotos reais de Ritter estão no [catálogo do ensaio](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Ensaio%20Fotogáfico%20Ritter/_catalogo.md): quando uma peça pedir foto, escolha ali o arquivo cujo tom e uso combinam com a pauta. Só indique uma foto nova como dependência quando a pauta exigir uma cena que o catálogo não tem (um cliente, um evento específico, um bastidor datado); não presuma que ela existe. Para bastidores, fatos pessoais ou provas de cliente, indique a dependência específica sem inventar uma cena ou um relato.

## Monte o lote

1. Consulte os pilares e proporções em [09](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/09-pilares-de-comunicacao.md) e o funil em [11](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/11-distribuicao-formatos-e-rotina.md). Trate pilar, etapa e formato como dimensões diferentes: um reels não é automaticamente topo, e um bastidor de projeto não é automaticamente fundo.
2. Aplique as proporções ao conjunto editorial, com aproximação razoável no lote. Em pedidos pequenos ou focados em um formato, tema ou etapa, respeite o recorte e informe a composição real; não force todos os pilares nem venda em todo pedido para atingir percentuais.
3. Parta de uma situação de um dos quatro pilares do [09](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/09-pilares-de-comunicacao.md) e passe a pauta pelas três perguntas do filtro. Depois escolha uma dor principal em [04](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/04-dores-e-desejos.md) e use o [banco de temas](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/12-banco-de-temas.md) para encontrar um ângulo. Construa a situação concreta, o raciocínio e a orientação em torno dessa dor. História pessoal, disciplina, networking e IA podem ilustrá-la, mas não sustentam uma pauta isolada sem essa ligação. Evite só reescrever os títulos do banco.
4. Consulte o histórico em [Conteúdos de posts](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Conteúdos%20de%20posts/): leia os `_semana.md` das últimas quatro semanas e abra os `conteudo.md` cujo tema se aproxime da pauta. Considere também ideias trazidas na conversa. Compare premissa, gancho e desenvolvimento, não apenas título. Trocar o formato ou sinônimos não torna uma ideia nova. Reaproveitamento deve ser identificado como variação e ter um ângulo diferente.
5. Use o `status` de cada arquivo para saber o que foi aprovado ou publicado; não presuma além do que está registrado. Se a pasta estiver vazia ou não cobrir o período, evite repetições dentro do lote e não alegue originalidade em relação a conteúdos anteriores.

## Crie o gancho de abertura

**Fórmula da abertura (definida por Ritter em 16 de Novembro, 2026), obrigatória em reels e carrosséis:**

1. **Gancho forte**, que fisga a atenção.
2. **Motivo para continuar**, que diz por que a pessoa precisa ver o resto do post.

São dois passos, nessa ordem, e os dois aparecem na abertura. O gancho para o dedo; o motivo dá à pessoa o que ela ganha ficando ou perde saindo (“a terceira é a que mais custa venda”, “no final eu te mostro onde isso aparece no seu site”, “e a maioria só descobre quando perde o cliente”). O motivo é concreto e ligado ao negócio de quem assiste, é cumprido no conteúdo e não entrega a resposta. Não use “assiste até o final” ou “fica até o fim” soltos: sem dizer o que há lá, não é motivo.

- **Reels:** o gancho é a primeira fala do Take 1; o motivo vem logo em seguida, na segunda fala do Take 1 ou no começo do Take 2, ainda nos primeiros segundos.
- **Carrosséis:** o gancho é o título da capa; o motivo é o subtítulo da capa ou, no máximo, a abertura do Slide 2.
- **Tweet:** não se aplica; ele é uma ideia só e segue a seção [Tweet](#tweet).

Use o repertório do arquivo de ganchos para explorar perguntas, identificação com uma dificuldade, curiosidade, descoberta, contraste entre duas situações reais (nunca o “não é X, é Y” da seção [Vícios de linguagem proibidos](#vícios-de-linguagem-proibidos)), listas e outros caminhos adequados à pauta. Crie uma redação própria, na voz de Ritter, que apresente a situação **e já revele uma tensão, consequência ou descoberta**. O público deve perceber, na própria abertura, por que vale continuar. Uma pergunta que apenas nomeia a dor não basta; não deixe o motivo para seguir só para o segundo slide ou take. Varie a estrutura entre os conteúdos do lote e considere o histórico disponível; não repita a mesma fórmula apenas trocando o assunto.

**Referência de gancho fornecida pelo usuário:** “Seu SaaS só fica fácil de entender quando entra na call?” identifica uma situação, mas não dá motivo suficiente para passar para o lado. Para um carrossel, a direção é: **“Se o seu produto só fica fácil de entender quando você entra na call, você tem um problema.”** Subtítulo possível: **“Não entendeu? Vem comigo.”** A frase principal traz a consequência; a continuação abre espaço para explicar o problema. Use essa lógica para criar ganchos próprios, sem repetir “você tem um problema” ou o subtítulo em todas as peças.

O gancho deve aparecer na primeira fala do primeiro take, no primeiro slide, na primeira linha da arte estática ou no primeiro quadro de stories. Conecte-o à dor principal desde a abertura e entregue no desenvolvimento aquilo que ele desperta ou promete. Evite introduções genéricas antes do gancho.

Os exemplos são referências criativas, não fatos sobre Ritter nem promessas aprovadas. Aberturas sobre ganhos, prazos, experimentos ou histórias pessoais exigem base real; quando ela não existir, adapte a estrutura para uma pergunta ou observação sustentada pelo conteúdo. Não invente uma experiência para encaixar uma frase da lista.

## Escreva como uma conversa real

O texto publicável deve soar como Ritter conversando com quem lidera uma empresa de tecnologia: próximo, direto e espontâneo, com menos formalidade. Ser sério sobre o negócio não exige uma fala fria, corporativa ou professoral. Essa orientação vale para ganchos, falas, slides, legendas e chamadas finais.

- Use palavras comuns, situações reconhecíveis e frases que alguém diria em voz alta. Quando uma expressão estratégica ficar abstrata, mostre como ela aparece na conversa com o cliente, no site ou na rotina do comercial.
- Preserve o raciocínio entre as frases. Não encurte tanto que o público precise decifrar uma metáfora, nem monte uma sequência de frases de efeito desconectadas. Varie o ritmo e use transições de conversa quando ajudarem. O Tweet é a exceção: ele é curto de propósito e segue as regras da seção [Tweet](#tweet).
- Fale diretamente com a pessoa, usando “você”, “seu cliente” e “seu produto” quando couber. **Fale sempre com uma pessoa por vez, no singular** (desde 22 de Dezembro, 2026, quem lidera uma empresa de tecnologia; antes, o dono de SaaS) (pedido de Ritter, 13 de Novembro, 2026): nunca use “vocês” para se dirigir ao público nem para falar da empresa de quem lê. Troque “pra quem vocês fazem” por “pra quem você faz”, “os clientes escolheram vocês” por “os clientes escolheram você” ou “a sua empresa”, e “o time de vocês” por “o seu time”. Vale para falas de reels, slides, tweets, legendas e CTAs; nos reels, que soam como conversa, a atenção é maior. Formas como “pra”, “tá” e “a gente” podem aparecer naturalmente, sem virar obrigação ou caricatura. Mantenha a ortografia correta e evite intimidade, gírias ou bordões forçados.
- Troque o vocabulário de apresentação institucional por explicações concretas. Por exemplo, “seu cliente não entendeu por que escolher você” costuma comunicar melhor do que “existe uma lacuna de percepção da diferenciação”. Use termos técnicos apenas quando ajudarem o público a entender a ideia.
- Faça a curiosidade nascer da situação e da consequência para o empresário. Não dependa sempre de suspense, pergunta retórica ou da mesma expressão no fim da frase.

### A linguagem do próprio Ritter

O jeito real de Ritter falar está registrado na [Linguagem do Ritter](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Linguagem-do-Ritter.md): expressões que ele usa, trocas que já fez nos textos e o que ele não fala. **Leia esse arquivo antes de cada geração ou revisão** e escreva a partir dele. Ele vale mais que qualquer referência genérica de tom, porque as pessoas percebem quando o texto não é de quem assina. Use as expressões dele com naturalidade, sem transformar nenhuma em bordão repetido no lote.

O arquivo cresce com o uso. Mantenha-o assim:

- **Correção no chat:** quando Ritter reescrever uma frase, trocar uma palavra ou disser que não falaria de um jeito, registre na seção de trocas o antes e o depois, a data, o post de origem e o **padrão** que a troca revela (não só a frase). Se a correção mostrar uma expressão que ele usa ou evita, registre também na seção correspondente.
- **Edição direta nos arquivos:** antes de gerar ou revisar, confira com `git log -p --since=<data do último registro> -- "VENDAS - Proposta Comercial/Criação de conteúdo/Conteúdos de posts"` se alguém editou o texto publicável de algum `conteudo.md` depois que esta skill o gravou. Compare a versão gravada com a editada e registre os padrões das mudanças feitas por Ritter. Ajustes de status, frontmatter ou produção não contam.
- Atualize a data de "Último registro" no topo do arquivo e inclua o arquivo no commit da etapa.
- Registre padrões, não cópias. Se uma troca contradisser outra anterior, mantenha a mais recente e anote a mudança.
- **Curadoria de vocabulário antes de entregar** (pedido de 24 de Novembro, 2026). Depois de escrever, releia palavra por palavra contra o arquivo e troque toda palavra que ele não usa, em especial jargão de vendas e marketing (“comitê”, “demo” e similares). Vale para todo texto, inclusive o que vai dentro de arte, infográfico ou PDF, que é onde o jargão passa mais fácil.

## Vícios de linguagem proibidos

Estes vícios deixam o texto com cara de IA e de copy genérica. Não use em nenhum texto publicável, legenda ou CTA, e corrija quando aparecerem em revisões:

1. **Contraste artificial.** “Não é sobre X, é sobre Y”, “Não é só A, é B” e a versão em duas frases, “Isso não é X. É Y.” Diga diretamente o que é. Em vez de “Isso não é equipe insegura. É equipe sem direção escrita”, prefira “A equipe pergunta tudo pra você porque ninguém escreveu qual é a mensagem”. Comparar duas coisas reais continua permitido (antes e depois, site e proposta, dois concorrentes); o que fica fora é negar uma ideia que ninguém defendeu só para dar peso à outra.
2. **Pergunta retórica de efeito.** “A verdade? Mudou tudo.”, “O segredo? Diversificar.”, “O resultado?” Faça a frase inteira. Pergunta só entra quando é uma pergunta de verdade para o leitor, e nunca em sequência (“Dá pra saber…? Dá pra entender…?”); se precisar de várias, transforme em uma frase só.
3. **Vocabulário robótico e adjetivos vazios.** Não use: crucial, fundamental, essencial, vital, revolucionário, inspirador, mergulhar, navegar, jornada, ecossistema. Evite também sinônimos pomposos do mesmo tipo. Troque por uma palavra comum ou pelo fato concreto.
4. **Transições repetitivas.** Nada de “É importante lembrar que…”, “É fundamental ressaltar…”. Evite empilhar “além disso”, “por outro lado”, “portanto”, “dessa forma”; numa conversa, a ligação vem de “aí”, “e”, “só que”, “então” ou simplesmente da ordem das frases.
5. **Lista onde cabia conversa.** Não transforme uma explicação em itens verticais. Em reels, legendas e Tweet, escreva em frases corridas. Nos carrosséis, os diagramas de passos ou checklist da biblioteca continuam valendo quando o argumento é de fato uma sequência ou uma lista.
6. **Pontuação engessada.** Não use travessão como respiro (prefira vírgula, ponto ou parênteses), nem ponto e vírgula fora de contexto. Depois de dois-pontos, use minúscula, salvo nome próprio ou citação.
7. **“Sem X. Sem Y. Só Z.”** Ex.: “Sem dicas milagrosas. Sem enrolação. Só estratégia.” Não use essa fórmula nem variações com três frases curtas em série.

## Critérios editoriais

- **Público:** a ideia deve fazer quem lidera uma empresa de tecnologia que evoluiu (fundador ou sócio primeiro; lideranças de marketing, comercial e produto também) se reconhecer numa situação que já viveu. Evite conteúdo genérico de empreendedorismo, aula de branding, tutorial para designers ou pauta feita para atrair outros estrategistas. Se a pauta servir igual tirando “SaaS” ou “tech”, ela ainda é genérica.
- **Exceção · visão, rotina e valores (2 de Dezembro, 2026):** de 1 a 2 posts por semana sobre a visão, a rotina, os pensamentos e os valores de Ritter podem dispensar a dor do cliente; a conexão vem pela pessoa ([documento 09](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/09-pilares-de-comunicacao.md)). Pautas no [banco de temas](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/12-banco-de-temas.md). Só fatos confirmados por Ritter; ele não tem receio de falar de si.
- **Dor central obrigatória:** o conteúdo inteiro deve desenvolver uma dor documentada e atendida pelo produto, de preferência pela lente do documento 09 (o que a empresa perde quando ainda é entendida, comparada ou lembrada pela versão antiga), como valor difícil de explicar, comunicação incoerente, comparação por preço ou funcionalidades, marca aquém da operação ou dependência do fundador. A ligação precisa aparecer no texto, não apenas na classificação da pauta ou no CTA. Não atribua ao posicionamento a solução de problemas gerais de gestão, distribuição ou desempenho técnico do software.
- **Voz:** preserve o estrategista direto, provocativo, sério, bem-humorado e parceiro descrito em [01](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/01-posicionamento-pessoal.md) e [08](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/08-narrativa-pessoal.md), com linguagem de conversa e pouca formalidade. A provocação precisa sustentar uma ideia; não depende de ataque pessoal, humilhação ou frase absoluta sem fundamento.
- **Funil:** topo gera identificação com a dor; meio mostra como pensar ou enfrentar essa dor; fundo apresenta provas, responde objeções e pode convidar para uma conversa sobre a oferta vigente. Todas as etapas terminam com uma chamada para seguir o perfil. Um convite comercial no fundo pode aparecer antes desse fechamento.
- **Chamada final obrigatória e contextual:** escreva a frase exata como um convite feito pelo próprio Ritter, em primeira pessoa, continuando o raciocínio do post. Retome a situação, a dor ou o aprendizado específico desenvolvido e diga por que vale acompanhá-lo naquele assunto. Use construções naturais e variadas, conforme [Varie os fechamentos](#varie-os-fechamentos); o @mateusritter pode identificar o perfil, mas não deve substituir a voz de quem fala. Não use “siga @mateusritter”, que soa como uma recomendação de terceiros, nem frases genéricas como “Me siga para mais conteúdos” ou “Me acompanha para mais dicas”. Acrescentar “sobre SaaS” ou “sobre branding” a uma frase genérica não basta: o motivo para acompanhar precisa estar ligado ao argumento daquela peça. Varie a redação com naturalidade, sem transformar o exemplo em fórmula nem prometer resultados comerciais. Perguntas, pedidos de comentário, salvamento, compartilhamento ou convite para call não substituem a chamada para acompanhar. Coloque-a na última fala do último take, no último slide, no final da arte estática ou no último quadro da sequência de stories, **ou na legenda**, conforme a subseção abaixo. Quando houver legenda, ela também termina com um convite contextual em primeira pessoa. Referências e notas de produção ficam fora do texto publicável.
- **Oferta:** siga a hierarquia vigente de produto, planos e downsell. Não promova Start como alternativa pública equivalente, workshops ou mentorias como ofertas ativas do perfil, nem planos de continuidade ainda indefinidos.
- **Promessa:** preserve clareza e percepção de valor. Não transforme “parar de ser comparado por preço”, “vale mais” ou metas internas em garantia de venda, faturamento, margem ou conversão.
- **IA:** mantenha a coerência da narrativa: uma pessoa pensa a direção; a ferramenta apoia sua aplicação. Não trate as Skills como substitutas da estratégia nem transforme a tese de momento em prova de que todo SaaS tem o mesmo problema.
- **Temas e exposição:** siga os limites de [08](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/08-narrativa-pessoal.md). Política, religião e vida de famosos ficam fora. Casos e tendências precisam ter relação concreta com negócios, marca ou tecnologia. Referência pessoal e familiar documentada pode inspirar uma pauta, mas o trecho a expor deve respeitar a escolha de Ritter. Não invente episódios, diálogos ou detalhes biográficos.

### Exemplos de CTA ligado ao conteúdo

- **Post sobre depender do fundador para explicar o produto:** “Se você quer que seu time explique o que a empresa resolve hoje sem chamar você em toda conversa, me acompanha por aqui. Eu falo sobre como construir uma mensagem que a equipe consiga usar.”
- **Post sobre mensagens diferentes no site e na proposta:** “Se o seu site promete uma coisa e a proposta destaca outra, me acompanha por aqui. Eu falo sobre como colocar esses pontos na mesma direção.”

Esses exemplos mostram a ligação com o assunto; não são fechamentos fixos. Escreva o CTA a partir do conteúdo efetivamente desenvolvido, sem introduzir uma nova dor no encerramento nem transformar toda chamada em pergunta.

### Papel de cada post e convite na legenda (23 de Novembro, 2026)

Decisão de Ritter a partir da análise da @carol.iasmim ([documento 17](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/17-referencia-carol-iasmim.md)). **Prevalece sobre as regras anteriores de onde fica o convite para seguir.**

- **Ação principal por papel:** Reels de alcance pedem envio para alguém específico ("manda pro seu sócio", "manda pro seu time de vendas", "manda pro founder que você admira"); carrosséis e Tweets de autoridade pedem salvamento; posts de prova pedem comentário (a dúvida ou a opinião de quem lê), e post de prova com depoimento termina no próprio depoimento, sem slide de fechamento. **Sem testes nos posts (decisão de Ritter em 30 de Novembro, 2026):** nada de teste de posicionamento (palavra-chave FRASE) nem de "faz o teste", "testa hoje" ou exercício de teste na peça ou na legenda. Só volta se ele pedir. "Me segue" deixa de ser a ação principal.
- **Convite para seguir só no fim da legenda**, em todos os formatos, numa frase curta e contextual. A última fala do reel e o último slide do carrossel terminam com a ação principal, não com o convite. Registre em `## Notas de produção`: "Convite para seguir na legenda."
- **Alcance e venda separados:** o post de oferta é curto, só oferta, e não tenta viralizar; os demais não vendem.
- **Tema da semana:** os posts giram em torno de uma ideia de identidade só (primeira semana: SaaS B2B não deveria competir por preço), e o Reels do dia pode se desdobrar no carrossel ou no Tweet do mesmo dia.
- **Reels falados em selfie, um por dia**, com a frase-gancho escrita grande na tela nos 2 primeiros segundos (indicar o texto em `## Notas de produção`), gravados em bloco numa sessão de cerca de 1 hora. Reels de frase entram como complemento, de preferência com trecho real de palestra, áudio em alta e texto por cima. A divisão meio a meio entre os dois tipos deixa de valer.
- A grade continua com três posts por dia e a regra de ordem no dia. **Atualização de 9 de Dezembro, 2026:** a grade passa a 10 posts por semana (5 reels), então deixa de haver um reel falado por dia; ver a grade semanal acima.
- **Carrossel no estilo infográfico (decisão de Ritter em 7 de Dezembro, 2026):** os carrosséis do Instagram seguem o padrão visual dos infográficos do LinkedIn: sem foto, cada slide com um desenho próprio da pauta (página de site, recibo, conversa, perfil, checklist, tabela, agenda), no padrão da marca. Em `## Visual`, descreva o desenho de cada slide (`- Slide N: <desenho>`). A grade não muda: os Tweets continuam só texto.
- **Variedade de elementos (pedido de Ritter em 7 de Dezembro, 2026, ao aprovar a semana de 8 a 14):** mais liberdade para variar o desenho dos slides e deixar o post mais dinâmico. Além das telas de site, recibo, conversa, perfil e checklist, use tabelas (comparação lado a lado, antes e depois), gráficos simples (barras, linha, pizza, escala, funil) e ícones da biblioteca do brand kit (`project/ElementosVisuais.dc.html`), misturando os tipos dentro do mesmo carrossel e ao longo da semana. Gráfico só ilustra a ideia: sem número inventado; quando aparecer número, ele precisa ter fonte verificável ou ser claramente um exemplo (eixos sem valores, rótulos como "antes" e "depois"). Desenho que só repete o texto sai: capa de frase forte e fechamento podem ficar só no texto, como Ritter fez nos carrosséis de 8, 11, 13 e 14/12.

**Layout dos carrosséis (pedido de Ritter em 15 de Dezembro, 2026, que substitui a regra de encher o slide até a margem de baixo):** nenhum card precisa preencher o espaço. Use as boas práticas de UI: (1) escala tipográfica fixa: título 48 a 64 px, subtítulo de item 44 px, corpo 34 a 36 px, rótulos em Courier Prime 22 px em caixa-alta, com altura de linha de 1,1 nos títulos e 1,4 no corpo; (2) espaços na grade de 8 px (16, 24, 32, 48, 56, 72), mais espaço entre blocos diferentes do que dentro de um bloco; (3) margens de 108 px, perfil fixo no topo e o bloco de conteúdo no centro ótico do espaço que sobra, com pelo menos 72 px abaixo do perfil; (4) elementos gráficos no tamanho do conteúdo, nunca esticados (`flex: 1`) para ocupar sobra, e alinhados pela mesma borda do texto; (5) hierarquia por peso e cor (texto principal na cor do texto, explicação na cor de apoio), sem caixas desnecessárias. Varie a composição dentro do carrossel conforme o conteúdo pede: slide só de texto, texto com elemento, ou elemento em destaque com pouco texto, e listas numeradas com o número em coluna própria. Gerador de referência: `Modelos de posts/LinkedIn-infografico/exemplo_17-22-12_ui.py` (`FRAME`, `STEP`, `TABLE`, `CHECKS`).

**Fotos reais e capa (15 de Dezembro, 2026):** Em pautas de caso de marca, um ou dois slides podem levar uma foto real do caso (`PHOTO`), só com licença livre (Wikimedia Commons) ou enviada pelo Ritter, com o crédito no fim da legenda do post, nunca escrito na arte. A capa do carrossel usa o modelo Capa do brand kit (`project/Capa.dc.html`, igual ao do Figma): selo BRANDING à esquerda, avatar no centro, "Posicione-se ou será posicionado" à direita, título de 80 px, nome com o selo e a seta redonda embaixo, nas cores do carrossel. Só o título, sem subtítulo, sem desenho e sem o emoji 👉 no fim, salvo quando a capa é a foto real do caso. Função `capa_html` em `Modelos de posts/LinkedIn-infografico/exemplo_17-22-12.py`.
- **Caixinha de perguntas semanal:** ao planejar a semana, inclua o stories da caixinha (pasta `<dia> · Stories · Caixinha…`, sem `ordem`), com a pergunta ligada ao tema da semana e um lembrete no dia seguinte. Quando Ritter enviar as perguntas (na quinta), escolha as relevantes para quem lidera empresa de tecnologia e escreva as respostas como Reels falados, com a pergunta na tela no primeiro take; se houver perguntas boas, elas ocupam o domingo. Nunca invente pergunta nem atribua a um seguidor uma pergunta que não chegou.

### Varie os fechamentos

Ritter pediu (11 de Novembro, 2026) que os CTAs não sejam sempre iguais. Um lote em que todo post fecha com “Se você quer X, me acompanha por aqui. Eu falo sobre Y” soa automático, mesmo que cada frase seja contextual.

- **Onde fica o convite.** No Tweet, o convite para seguir fica **sempre** na legenda (ver [Tweet](#tweet)). Em cerca de um terço a metade dos estáticos e carrosséis do lote, leve também o convite para seguir à **legenda**. A arte termina então com o próprio argumento ou com outra ação ligada ao conteúdo (salvar pra revisar, mandar pro sócio), e a legenda, de duas a quatro frases, acrescenta algo ao post (um contexto, um bastidor, uma opinião) e termina com o convite. Registre em `## Notas de produção`: “Convite para seguir na legenda.” Reels mantêm o convite na última fala, porque o vídeo circula sem a legenda; neles a variedade fica na redação.
- **Como o convite é dito.** Alterne estruturas, por exemplo: convite direto (“me segue”), “segue aqui que eu vou…”, “fica por perto”, convite ligado a uma série (“nos próximos posts eu mostro…”), desafio ou pedido de comentário seguido do convite. São referências de estrutura, não frases prontas.
- **Tipo de CTA principal.** Além do convite para seguir, a peça pode ter outra ação como CTA principal, desde que ligada ao conteúdo. Misture no lote:
  - **comentário:** opinião, número ou a frase do próprio leitor. Se o CTA prometer resposta (“eu leio e respondo”), registre em `## Notas de produção` que Ritter responde. Os comentários alimentam a abordagem do [documento 10](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/10-funil-e-geracao-de-demanda.md);
  - **salvar ou compartilhar:** “salva pra revisar”, “manda pro sócio”, “manda pro parceiro”, quando houver exercício, checklist ou alguém a quem o post serve;
  - **conversa no direct:** só em fundo, uma ou duas por semana, com palavra-chave (“me manda PERGUNTAS no direct”). Marque a peça como `funil: Fundo`. Não chame de “diagnóstico” enquanto essa oferta não estiver definida nos documentos comerciais, e não prometa proposta no direct;
  - **palavra-chave com material** (“comenta X que eu te mando…”): só quando o material existir.
  O convite para seguir continua em toda peça, logo depois da ação principal ou na legenda. Em um mesmo dia, não repita o tipo de CTA.
- **Limites no lote.** Dois posts seguidos não fecham com a mesma estrutura, e “me acompanha por aqui” aparece no máximo uma ou duas vezes por semana. Confira também os posts já gravados nos mesmos dias.

## Fatos, notícias e provas

Use a distinção de [13](../../../VENDAS%20-%20Proposta%20Comercial/Estratégia%20de%20marca%20pessoal%20e%20conteúdo%20-%20Ritter/13-provas-e-medicao.md) entre fatos, hipóteses, resultados observados e causalidade. Não invente depoimentos, métricas, clientes, eventos, autorizações ou resultados. Uma hipótese de dor não é um relato real de cliente. Dados datados de diagnóstico não descrevem automaticamente a situação atual.

Ao usar notícia, caso público ou informação atual, pesquise e confira fonte e data antes de apoiar uma ideia nesse fato. **Análise de caso só é desenvolvida com a fonte confirmada pela leitura da página original** (pedido de Ritter, 16 de Novembro, 2026); resultado de busca não basta. Se a página não puder ser aberta, proponha outra pauta. Cite a página que o sustenta, preferindo a fonte original. Separe o ocorrido da interpretação de Ritter e da ação que ele sugeriria. Não atribua decisões internas ou perda de vendas a uma empresa com base apenas em seu site.

Sem verificação disponível, transforme o assunto em uma pauta geral ou indique claramente o fato que precisa ser confirmado. Para resultados e materiais de clientes, registre a fonte e a necessidade de autorização quando ela ainda não estiver comprovada. A ausência de case numérico não impede ideias de fundo sobre objeções, método e entregas verificadas.

## Apresentação das pautas e conteúdo dos arquivos

Abra a seleção no chat com uma frase sobre quantidade e composição. Apresente as pautas numeradas, agrupadas por formato quando facilitar a escolha. Identifique **título, formato, pilar, etapa e dor principal**, com referência ao documento que sustenta essa dor, a situação que o público reconhece e uma frase que mostre por que ela só faz sentido para uma empresa de tecnologia. Indique o canal mais adequado (Instagram, LinkedIn ou Threads). **Desenvolva o conteúdo completo apenas para as pautas selecionadas e grave-o no `conteudo.md` de cada publicação.** Se o usuário pedir o texto no chat também, apresente-o ali sem dispensar o arquivo.

### Padrões dos virais (Radar 100K, 4 de Dezembro, 2026)

Antes de montar qualquer lote, leia o [guia dos padrões do Radar 100K](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Modelos%20de%20posts/Radar-100K-padroes-virais.md) (52 virais de negócios e tecnologia) e aplique-o em todas as redes, junto com as demais regras desta skill, que prevalecem em caso de conflito:

- **Frase da tela primeiro:** todo reel nasce da frase escrita na tela no primeiro segundo, de 3 a 12 palavras, com uma tensão só (inimigo, número ou contradição), legível sem som. Nos carrosséis e Tweets, a capa segue a mesma lógica.
- **Formatos com mais peso:** Lista, frase forte (corte de palestra ou opinião), Opinião, Tutorial com resultado primeiro e História com o pico no gancho. Pelo menos uma Lista por semana, com todos os itens visíveis. Publicidade e notícia pura ficam fora; novidade só com opinião.
- **Estrutura e gancho:** escolha para cada reel uma das quatro estruturas de roteiro do guia (Frase + defesa, Lista para salvar, Resultado-passos-prova, História com virada) e um dos tipos de gancho, e registre em `## Notas de produção` como `**Padrão Radar:** <estrutura> · <tipo de gancho>`. Mostre o padrão na grade do chat. Mantenha a variedade no lote.
- **CTA pelo objetivo:** um CTA por peça, escolhido pelo objetivo (envio, pergunta de opinião, salvar, seguir com promessa, parte 2). A peça pode terminar na própria frase forte, com o convite para seguir na legenda. Palavra-chave nos comentários só com material ou oferta existente e automação de DM, e nunca com teste (regra de 30 de Novembro, 2026). Link na bio não é CTA de post.
- **Moldes com cuidado:** os moldes do guia são ponto de partida. O "Quer X? Y" vira afirmação, porque pergunta retórica é vício proibido; inimigo é prática ou categoria, nunca empresa sem fonte; números e histórias só com fato confirmado por Ritter.

### Reels

Ritter definiu (16 de Novembro, 2026) que os reels passam a ter **dois tipos**, mesclados no lote:

- **Falado:** Ritter fala para a câmera, com roteiro em takes.
- **Frase:** vídeo de fundo com o Ritter em uma cena real (tomando café, dirigindo, palestrando), uma frase na tela e o conteúdo na legenda.

**Formatos virais (23 de Novembro, 2026):** além do tipo, escolha para cada reel um dos formatos do [guia de formatos virais](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Modelos%20de%20posts/Formatos-virais-2026.md) (Notas, Curiosidade, Caixinha de pergunta, Cortes rápidos, Tela dividida, React) e registre em `## Notas de produção` como `**Formato viral: <nome>**`, com as instruções de edição. Varie os formatos na semana e mantenha um reel falado de sempre como controle enquanto o teste durar. Caixinha só com pergunta real; Tela dividida e React só com a fonte lida e conferida. Mostre o formato na grade do chat. A primeira fala parte de um gancho das seções "Bônus: + de 100 ganchos virais" ou "Bônus 2: 200 ganchos validados" (organizado por mecanismo, com 25 ganchos visuais de cena) do [arquivo de ganchos](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Ganchos-de-conteúdos.md), adaptado à voz do Ritter e ao mundo de quem lidera uma empresa de tecnologia, e o gancho de origem fica registrado em `## Notas de produção` como `**Gancho do bônus** (<categoria ou bloco>: "<frase original>")`; o reel de controle e o de oferta ficam de fora.

Registre o tipo em `tipo_reels` no frontmatter e mostre-o na grade apresentada no chat (“Reels · Falado”, “Reels · Frase”). O nome da pasta continua `Reels`. **Divida os reels do lote mais ou menos pela metade entre os dois tipos e alterne ao longo dos dias**, sem dois dias seguidos do mesmo tipo quando der. Escolha o tipo pela pauta: história pessoal, opinião e raciocínio que dependem da voz dele vão para o falado; checklist, passo a passo e constatação forte que cabe em uma frase vão para o de frase. Reels sem `tipo_reels`, gravados antes desta regra, são falados.

**Trecho de palestra (30 de Novembro, 2026):** reel com corte real de palestra vai **sem texto na tela, só com a legenda da fala**. Não escreva `### Frase` nem opções de tela; `## Texto na tela` fica "Nenhum" e a legenda do post leva o contexto.

#### Opinião do founder (teste aprovado em 30 de Novembro, 2026)

Ritter percebeu que vídeos naturais, com assunto natural e a visão do founder, estão funcionando melhor que roteiro: os dois melhores posts de 13 a 29 de Novembro foram vídeos dele fora do plano (relatório em `Criação de conteúdo/Relatórios de desempenho/`). Na semana de 1 a 7 de Dezembro, parte dos reels falados vira **Opinião do founder**, e os outros ficam roteirizados como controle, para comparar alcance, comentários e seguidores.

- **Gravação natural**, sem decorar: andando, no carro parado, tomando café; de 30 a 60 segundos. Ele fala do jeito dele.
- **No `conteudo.md`**, em vez de takes: `### Gancho` (a primeira frase, escrita e curta), `### Minha opinião` (a tese numa frase, dita como opinião dele), `### Pontos pra falar` (dois ou três tópicos curtos, que lembram o raciocínio sem virar fala decorada), `### Exemplo` (uma situação real dele ou do mercado; se depender de memória dele, peça em `## Base e dependências`) e `### Fechamento` (a ação principal do papel). Os tópicos podem ser itens curtos; o resto segue os vícios proibidos.
- `tipo_reels: Falado` e `**Formato: Opinião do founder**` em `## Notas de produção`. Mantém `## Opções de gancho` (três falas e três textos de tela), `## Texto na tela` e `## Legenda` escritos, porque é o que segura quem assiste sem som.
- **Assunto:** opinião sincera do founder sobre algo que quem lidera uma empresa de tecnologia vive ou ouve no mercado (uma promessa de anúncio, uma prática comum, uma frase que todo mundo repete), ligada a uma dor do documento 04. Pode discordar do mercado, sem atacar pessoas. Analogia simples ajuda (exemplo de Ritter: acreditar que só especialista que tem SaaS entende de SaaS é como acreditar que médico só cura doença que já teve).
- **Expectativa x realidade:** variação bem-humorada e "instagramável", com duas telas (o que ele esperava e o que aconteceu, em cortes reais da rotina dele). Exemplo de Ritter: "quando a empresa se estruturar, eu vou ter mais tempo" e, na outra tela, "o tempo:" com cortes dele trabalhando ainda mais. Só com cenas reais dele.

#### Reels falados

No `conteudo.md`, escreva o roteiro completo em takes numerados (`### Take 1`, `### Take 2`...), com uma fala curta e exata em cada take. A abertura segue [O gancho do reel](#o-gancho-do-reel). Os takes seguintes desenvolvem a dor, o raciocínio e uma orientação concreta; a última fala convida a seguir o perfil. Inclua texto de tela e indicação visual apenas quando ajudarem a execução. Não substitua as falas por instruções vagas como “explique a dor” ou “fale sobre o método”. Mantenha transições claras para que Ritter consiga gravar sem completar o argumento por conta própria.

#### O gancho do reel

Orientação de Ritter (16 de Novembro, 2026): os primeiros 3 a 5 segundos são os mais importantes para a performance do reel, e cerca de 80% do sucesso do conteúdo está no **título** e nas **primeiras palavras que ele diz**. A abertura existe para fazer a pessoa assistir mais tempo do vídeo. **Antes de escrever ou revisar um reel, leia os [modelos de Reels](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Modelos%20de%20posts/Reels.md)**; eles calibram a lógica, não são frases para copiar.

- **Siga a [fórmula da abertura](#crie-o-gancho-de-abertura):** gancho forte na primeira fala e, logo depois, o motivo para continuar assistindo.
- **Abra uma pergunta na cabeça de quem assiste.** A primeira fala promete algo que a pessoa ainda não sabe e que mexe com o negócio dela, como em “Essas 3 coisas estão atrapalhando a diferenciação do seu produto no mercado”: quem ouve quer saber quais são. A resposta fica para os takes seguintes.
- **Não entregue a conclusão na abertura.** Se a primeira fala já traz a instrução e o resultado, a pessoa não precisa do resto. Guarde a resposta, o terceiro item ou o porquê para depois, e cumpra a promessa no desenvolvimento.
- **O Take 1 é só o gancho.** Uma fala curta, informal, que ele diria olhando para a câmera, sem saudação, apresentação, “hoje eu vou falar sobre” nem contexto antes. Não há limite fixo de palavras; o critério é a pessoa ser fisgada antes de pensar em passar o vídeo.
- **O `titulo` é o título do reel**, usado como texto de tela e capa. É curto e reforça a curiosidade para quem assiste sem som. Não copie nele a fala inteira do Take 1 nem entregue a resposta.
- **Segure a atenção depois do gancho.** Listas numeradas, “a terceira é a que mais pega” e a ordem do menos para o mais forte ajudam a pessoa a ficar até o fim, desde que o conteúdo sustente.
- **Use o [arquivo de ganchos](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Ganchos-de-conteúdos.md)** para variar a estrutura no lote: nem todo reel é “essas 3 coisas”. Promessa sem base, número inventado e suspense que o vídeo não paga continuam fora.
- **Três opções de gancho por reel** (pedido de Ritter em 24 de Novembro, 2026, substitui a regra de um gancho só). Para todo vídeo que ele vai gravar, falado ou de frase, escreva três aberturas com estruturas diferentes (por exemplo, uma contraintuitiva, uma de curiosidade e uma de situação com consequência), todas compatíveis com o resto do roteiro sem reescrever os takes seguintes. A primeira opção, a recomendada, vai no `### Take 1` (ou na `### Frase`); as três ficam na seção `## Opções de gancho`, logo depois de `## Texto publicável`, numeradas, com o tipo e o gancho do bônus que inspirou cada uma. Apresente as três no chat junto com o roteiro. Quando Ritter escolher, passe a escolhida para o Take 1 e marque-a na lista. Se ele escrever um gancho próprio, ele vale como escolhido.
- **Três opções de gancho de tela** (pedido de Ritter em 24 de Novembro, 2026). Além das falas, todo reel traz três opções de texto para ficar na tela nos primeiros 7 segundos. São curtas (cerca de 4 a 9 palavras), lidas sem som, e somam à fala em vez de repeti-la palavra por palavra: podem nomear o tema, a promessa ou a tensão. Ficam em `## Opções de gancho`, numa lista própria ("Na tela, primeiros 7 s"), depois das falas; a recomendada também vai em `## Notas de produção` como texto de tela. No reel de frase, a própria frase é o texto de tela, então as três opções de tela são as três opções de frase.

Organize os takes em unidades naturais de fala. A divisão ajuda a gravar, mas a leitura do roteiro inteiro deve soar como uma conversa contínua, sem um corte artificial a cada frase ou tom de texto decorado.

### Carrosséis

No `conteudo.md`, organize os textos finais em **Slide 1, Slide 2...** (`### Slide 1`...), incluindo títulos e corpo quando necessários. **Limite cada carrossel a cinco slides no total, incluindo capa e fechamento.** Use menos slides quando o raciocínio couber. **O Slide 1 precisa dar um motivo concreto para passar para o lado:** o título traz a tensão, consequência ou descoberta, e um subtítulo curto pode convidar à explicação. Não use como gancho apenas uma pergunta diagnóstica que o leitor possa responder mentalmente e encerrar ali. A capa segue [O gancho do carrossel](#o-gancho-do-carrossel). Os slides seguintes cumprem a curiosidade aberta, desenvolvem a dor e o raciocínio, e o último encerra com a chamada para seguir o perfil. Use uma ideia principal por slide e texto que caiba em leitura rápida. Indique o elemento visual de cada slide na seção `## Visual`, conforme a subseção abaixo; uma foto sugerida também entra ali. Para caber no limite, recorte o argumento e elimine repetições; não comprima vários assuntos nem reduza a legibilidade. Se a pauta exigir mais espaço, proponha outro recorte ou outra peça em vez de acrescentar slides.

#### Reels de frase

O vídeo prende, a frase fisga e manda a pessoa para a legenda, onde ela passa mais tempo no post. A [fórmula da abertura](#crie-o-gancho-de-abertura) vale aqui assim: **a frase é o gancho, e o motivo para continuar é o que está na legenda**.

- **`### Frase`:** o texto que aparece na tela, em uma a três linhas. Pode ser uma frase impactante, no tom da seção [Tweet](#tweet), ou um conteúdo curto que abre uma curiosidade (“3 sinais de que o seu site vende outra coisa”). Não entrega a explicação.
- **Chamada para a legenda:** a última linha da tela manda ler a legenda dizendo o que há lá, como “te explico na legenda” ou “passo a passo na legenda”. Varie a redação no lote.
- **`## Legenda`:** aqui ela é o conteúdo, e não segue o limite de duas a quatro frases. Abra retomando a frase, entregue a explicação ou o passo a passo completo e termine com o convite para seguir. Passo a passo numerado é permitido nessa legenda quando o conteúdo for de fato uma sequência; o resto continua em frases corridas, sem os [vícios proibidos](#vícios-de-linguagem-proibidos). A primeira linha da legenda precisa segurar quem acabou de chegar do vídeo, porque o Instagram corta o texto depois dela.
- **`## Vídeo de fundo`:** uma linha com a cena sugerida, escolhida pelo tom da frase (por exemplo `café`, `dirigindo`, `palestra`, `escritório`). O vídeo é sempre gravação real do Ritter; **nunca gere vídeo ou imagem com o rosto ou o corpo dele**. Se a cena depender de material que ainda não existe, registre em `## Base e dependências`. Varie as cenas no lote.
- Não há takes nem fala. Não use `## Visual`.

#### Carrosséis de lista: passos, dicas e quantidade

Ritter pediu (16 de Novembro, 2026) mais carrosséis em formato de passos, dicas e quantidade, mesclados com os de texto corrido. A pessoa fica ansiosa para ver os itens, e esse tipo de post é o que mais se salva e se compartilha. A comparação dele: “Sente que seu SaaS está com dificuldade para se diferenciar do mercado?” é o texto normal; “Como diferenciar seu SaaS do mercado em 5 passos” é o de quantidade.

- **Proporção:** em cada lote, **cerca de metade dos carrosséis é de lista** (em uma semana de sete, três ou quatro), alternando com os de texto corrido ao longo dos dias. Mostre o tipo na grade apresentada no chat (“Carrossel · Lista”, “Carrossel · Texto”).
- **Variações de lista:** passo a passo (“como fazer X em N passos”), dicas, erros, sinais, perguntas, checklist, motivos, o que fazer e o que não fazer. As linhas 21 a 50 do [arquivo de ganchos](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Ganchos-de-conteúdos.md) trazem mais ângulos. Varie no lote: nem toda lista é “N passos”.
- **Capa com o número:** o título promete a quantidade e o resultado (“Como diferenciar seu SaaS do mercado em 5 passos”). O número é o gancho, e o motivo para continuar segue a [fórmula da abertura](#crie-o-gancho-de-abertura).
- **O número é verdadeiro.** A quantidade prometida na capa é exatamente a entregue, e cada item é uma ação ou constatação concreta, que quem lidera a empresa consegue aplicar. Não infle a lista para chegar a um número redondo nem divida uma ideia em duas.
- **Itens numerados e na ordem certa:** cada item começa com o número e um título curto, seguido de uma ou duas frases. Em passo a passo, a ordem é a de execução; em dicas e erros, o item mais forte fica por último.
- **Dentro do limite de cinco slides:** com até três itens, use um item por slide. Com quatro ou cinco, agrupe dois itens curtos por slide ou use os diagramas de passos ou checklist da biblioteca. Se a lista não couber com leitura confortável, reduza o número de itens em vez de apertar o texto.
- **Fechamento que pede o salvamento ou o envio:** o CTA principal costuma ser “salva pra aplicar” ou “manda pro sócio”, conforme [Varie os fechamentos](#varie-os-fechamentos), com o convite para seguir junto ou na legenda.
- **Continua tendo dor:** a lista resolve uma dor documentada. Lista genérica de marketing, que serviria para qualquer empresa, não entra.

#### O gancho do carrossel

Ritter pediu (16 de Novembro, 2026) que a regra de gancho dos reels valha também para os carrosséis: gancho forte, que cause curiosidade e gere interesse, para a pessoa puxar para as próximas telas. Vale a mesma lógica de [O gancho do reel](#o-gancho-do-reel), com a capa no lugar da primeira fala.

- **Siga a [fórmula da abertura](#crie-o-gancho-de-abertura):** gancho forte no título da capa e o motivo para continuar no subtítulo ou na abertura do Slide 2.
- **A capa abre uma pergunta na cabeça de quem lê e não entrega a resposta.** O título promete algo que a pessoa ainda não sabe sobre o próprio negócio (os três erros, o motivo, o que ninguém contou). Se a capa já traz a conclusão, ninguém passa para o lado.
- **Cada slide puxa o próximo.** O Slide 2 começa a pagar a promessa sem esgotá-la, e os slides do meio terminam deixando algo em aberto para a tela seguinte: o próximo item da lista, a consequência, o “só que”. A resposta mais forte fica perto do fim.
- **A promessa é cumprida.** O que a capa despertou aparece nos slides. Curiosidade que o conteúdo não paga é isca e não entra.
- **Tom e variedade:** informal, na voz do Ritter, com estrutura tirada do [arquivo de ganchos](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Ganchos-de-conteúdos.md) e variada no lote. Um gancho por carrossel; se o usuário não gostar, pede outro.

#### Elementos visuais nos carrosséis

**Atualização de 23 de Novembro, 2026:** os carrosséis passam a usar o modelo Tweet (capa no Tweet com foto e os demais slides no Tweet textual). Em `## Visual`, registre `Slide 1: foto <arquivo do catálogo> (Tweet com foto)`, `Slides 2 a N-1: Tweet textual, sem elemento visual` e `Slide N: foto <outro arquivo> (Tweet com foto)`. Capa com foto que provoca ou combina com o gancho; fechamento com foto que convida (olhando para a câmera, sorrindo, apontando). Fotos diferentes entre si e na semana. **Sem foto repetida (7 de Dezembro, 2026):** se não houver no catálogo foto que não tenha sido usada nas últimas quatro semanas, o slide fica no Tweet textual, sem foto (`Slide N: Tweet textual, sem foto`). Prefira as fotos naturais de palestras e eventos do catálogo; as de estúdio entram no máximo em uma ou duas peças por semana. Ícones, ilustrações e diagramas deixam de ser usados; o texto que seria de um diagrama (antes e depois, citação) entra como texto corrido no slide. As regras abaixo valem só para consultar carrosséis antigos.

Os slides de carrossel não precisam ser só texto. A página **Elementos visuais** do [Brand Kit no Claude Design](https://claude.ai/artifact/3rjExY97iHpq4SxLJbHzUU) (e a seção 5A do [brand kit em texto](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Brand-kit-mateus-ritter.md)) define 16 ícones, 12 ilustrações em linha e 6 padrões de diagrama. Ao escrever cada carrossel, escolha o visual de cada slide junto com o argumento e registre em `## Visual`:

- **Formato da linha:** `Slide N: nenhum`, `Slide N: ícone <nome>`, `Slide N: ilustração <nome>`, `Slide N: diagrama <letra> · <nome>` ou `Slide N: foto <descrição ou arquivo>`. Use os nomes de referência da biblioteca (`comparacao`, `preco`, `fundador`...).
- **Padrão: slides de desenvolvimento com elemento visual.** Sempre que houver espaço sem reduzir o texto, dê ao slide um ícone, uma ilustração ou um diagrama, para o carrossel ficar dinâmico. Texto puro (`nenhum`) é a exceção: use só quando o texto ocupa a área inteira ou quando nenhum item da biblioteca tem relação com a ideia do slide.
- **Nunca sem contexto.** O elemento precisa ter relação direta com o que o slide diz: nomear a situação (ícone ou ilustração) ou mostrar uma relação do argumento (diagrama). Um elemento genérico só para preencher espaço não entra; nesse caso, prefira outro item da biblioteca ou `nenhum`.
- **Um elemento por slide, no máximo.**
- **Capa:** no máximo um ícone, e só quando ele reforça o gancho. **Nunca ilustração nem diagrama na capa.** Foto na capa só como fundo inteiro, no template **Imagem** (Ritter, 16 de Novembro, 2026): registre `Slide 1: foto <arquivo>` e escolha uma foto com espaço para o título na metade de baixo. Ritter não quer foto nos slides do meio; use os ícones, ilustrações e diagramas ali.
- **Fechamento:** `nenhum` por padrão; no máximo um ícone discreto quando reforçar o CTA.
- **Diagramas reorganizam o texto aprovado** (comparação, antes e depois, passos, checklist, citação, espectro). Escreva o texto do slide já na estrutura do diagrama, com os rótulos (por exemplo `GENÉRICA` e `CLARA`) dentro do próprio texto publicável.
- **Variedade no lote:** alterne entre ícone, ilustração e diagrama ao longo dos slides e dos carrosséis da semana; não repita o mesmo elemento em slides seguidos nem use o mesmo item em todos os carrosséis.
- **Não use** em Tweet, reels nem stories. Nunca crie gráfico com números sem fonte verificável.
- **Foto:** registre o nome exato do arquivo do [catálogo do ensaio](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Ensaio%20Fotogáfico%20Ritter/_catalogo.md) (`Slide N: foto ritter_estudio-escuro_camiseta-verde_mao-no-queixo.png`), escolhido pelo tom do slide e pelo modo de cor previsto. Vale o mesmo para Tweet com foto e estático de Imagem de fundo, numa linha `Arte: foto <arquivo>`. Não repita uma foto usada nas últimas quatro semanas (confira os `## Visual` dos `_semana.md` lidos no histórico) nem a mesma foto em duas peças do lote. Siga os cuidados de recorte da coluna "Cuidados" do catálogo.
- Se nenhum item da biblioteca servir para uma ideia importante, registre `Slide N: nenhum` e, em Notas de produção, sugira o elemento que faltou para o usuário decidir se entra na biblioteca.

### Tweet

Ritter pediu (16 de Novembro, 2026) Tweets mais curtos, mais fortes e mais informais, "como se fosse um tapa na cara". Os primeiros saíram como miniartigos de quatro parágrafos. **Antes de escrever ou revisar um Tweet, leia os [modelos de Tweet](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Modelos%20de%20posts/Tweet.md)**, que guardam os exemplos de antes e depois. Eles calibram tamanho e força; não copie as frases nem as adapte trocando o assunto.

- **Tamanho:** de uma a três frases, no máximo cerca de 40 palavras, em um bloco só, sem parágrafos.
- **Uma ideia só:** o Tweet não explica, não dá exemplo e não percorre o raciocínio. Se a pauta precisa de explicação para fazer sentido, ela é de carrossel ou reel; proponha a troca de formato em vez de alongar o texto.
- **Estrutura:** abra confrontando o leitor com a contradição ou o erro que ele comete e feche com o veredito, dito como opinião do Ritter. Corte contexto, ressalva, "pode ser que" e passo a passo.
- **Gancho forte:** consulte os [Ganchos de conteúdos](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Ganchos-de-conteúdos.md) para a abertura. Para Tweet servem os de confronto, como "Para de perder tempo com…", "Te enganaram sobre…", "Seja honesto:", "Se você ainda faz isso, para agora…" e "Isso explica por que você não cresce…", sempre com redação própria.
- **Tom:** o mais informal e opinativo dos formatos, do jeito que ele falaria na lata para quem lidera uma empresa de tecnologia. A pergunta que confronta de verdade ("Do que adianta…?") é permitida; a pergunta retórica de efeito continua proibida, assim como os demais [vícios](#vícios-de-linguagem-proibidos). Forte não é ofensivo: o alvo é o erro, não a pessoa.
- **Sem convite na arte:** o convite para seguir vai sempre para a legenda, que pode trazer o contexto ou a explicação que não coube. Registre em `## Notas de produção`: “Convite para seguir na legenda.”
- **Título da pasta:** use a primeira frase do Tweet, encurtada conforme a regra de nomes.

### Textos curtos e stories

No `conteudo.md` de Tweet, escreva o texto final em `### Arte` conforme a seção [Tweet](#tweet). No de arte estática, escreva o texto final em `### Arte` e a chamada para seguir ao final da peça ou na legenda, conforme [Varie os fechamentos](#varie-os-fechamentos). Em stories, organize o texto ou a fala por quadro. A sequência de stories do dia é da skill [skave-stories-do-dia](../skave-stories-do-dia/SKILL.md), que fecha cada sequência com o convite dela; esta skill só trata de stories que entram no planejamento da semana, como a caixinha semanal. Quando o pedido incluir legenda, registre o texto completo e o mesmo objetivo de fechamento.

### Base e dependências

Após o texto publicável, indique fontes externas usadas e qualquer material, fato ou autorização que ainda seja necessário. Não preencha lacunas de um case com números inventados: reformule para uma orientação geral ou identifique a dependência concreta.

Ao fim do lote, compartilhe links para a pasta da semana e para cada `conteudo.md` criado e mostre a composição efetiva por etapa e pilar em uma linha ou tabela breve. Peça ao usuário para conferir os textos nos arquivos. Roteiro escrito não comprova que todos os materiais ou autorizações de publicação estejam disponíveis.

## Revise antes de entregar

Faça esta revisão antes de gravar cada `conteudo.md`. A conferência posterior do usuário pode gerar ajustes, mas a primeira versão do arquivo já deve estar completa e coerente.

Confira o lote inteiro e corrija conteúdos que falhem em aderência ao ICP, voz, etapa, variedade, factualidade ou condição comercial. Verifique a quantidade pedida e a adequação real dos formatos. Em cada peça, confirme que a dor documentada orienta todo o desenvolvimento e que a última fala ou texto chama explicitamente para seguir o perfil. No Tweet, o convite está na legenda e a arte tem **no máximo três frases e cerca de 40 palavras**; se passou disso ou se ficou explicativo, corte até sobrar a contradição e o veredito. Reels falados precisam de falas completas por take; reels de frase, de `tipo_reels: Frase`, frase na tela com chamada para a legenda, cena de vídeo indicada e legenda que entrega o que a frase prometeu; confira também se o lote mescla os dois tipos; carrosséis, de textos completos por slide, cerca de metade do lote em formato de lista com o número da capa igual ao de itens entregues, e **no máximo cinco slides, contando capa e fechamento**. Confirme a consulta ao arquivo de ganchos e teste a abertura isoladamente, conferindo os dois passos da fórmula em reels e carrosséis (gancho forte e motivo para continuar): **o Slide 1 faz querer passar para o lado sem entregar a resposta, e cada slide do meio dá motivo para ver o seguinte? A primeira fala do reels deixa a pessoa querendo saber o que vem depois, sem entregar a conclusão, e o título é diferente dela?** Se a resposta depender do conteúdo que vem depois para surgir interesse, reescreva o gancho. Confira também se o desenvolvimento cumpre a expectativa criada. Remova ganchos repetidos e variações que só troquem palavras. Se faltar evidência para uma premissa essencial, substitua o conteúdo por outro verificável ou exponha a dependência concreta.

Revise também a especificidade e a voz do CTA: **ele poderia ser usado sem alteração em posts sobre dores diferentes? Soa como Ritter convidando a pessoa a acompanhá-lo, em primeira pessoa?** Se o convite for genérico ou soar como recomendação de terceiros, reescreva para retomar a situação ou o aprendizado daquela peça e dar um motivo concreto para acompanhá-lo. A conexão deve estar no próprio convite, inclusive quando houver legenda. Leia em sequência todos os fechamentos do lote: se dois seguidos tiverem a mesma estrutura ou se “me acompanha por aqui” se repetir além do limite, reescreva.

Faça essa revisão internamente. Na resposta, relate apenas dependências e conflitos que afetem a escolha do usuário. Não declare conformidade de 100% quando alguma fonte necessária não tiver sido lida ou houver uma divergência em aberto.

Faça também uma revisão de oralidade: leia o texto como se Ritter estivesse falando com uma pessoa. Reescreva trechos que soem como relatório, anúncio genérico, sequência de slogans ou frase que exige releitura para fazer sentido. Confira se o gancho, o desenvolvimento e o convite para seguir mantêm a mesma voz próxima. A naturalidade deve vir da clareza e do ritmo, não da adição automática de gírias.

Por último, passe o texto pela lista de [vícios de linguagem proibidos](#vícios-de-linguagem-proibidos) e compare com a [Linguagem do Ritter](../../../VENDAS%20-%20Proposta%20Comercial/Criação%20de%20conteúdo/Linguagem-do-Ritter.md). Além da leitura, faça uma busca textual nos arquivos gravados, por exemplo:

```bash
grep -niE "não é (sobre|só)|não é [^.]*\. é |crucial|fundamental|essencial|vital|revolucion|inspirador|mergulh|naveg|jornada|ecossistema|é importante (lembrar|ressaltar)|além disso|por outro lado|portanto|dessa forma|—|;|\bvocês\b|\b(sem [^.]+\. ){2}" <conteudo.md>
```

Cada ocorrência no texto publicável precisa ser reescrita ou ter um motivo claro para ficar (por exemplo, “vital” dentro de uma citação). Todo “vocês” no texto publicável ou na legenda vira “você” ou “a sua empresa”. Também confira à mão perguntas retóricas seguidas de resposta curta, que a busca não pega bem.

# Skave · Posicionamento e Produtos

Documentação da Skave (posicionamento, produto, vendas) e operação de conteúdo do perfil pessoal @mateusritter. Usado por mais de uma pessoa, localmente e em sessões do Claude Code na nuvem: tudo o que precisa ser lembrado entre sessões fica neste repositório, não em memória local.

## Mapa das pastas

- `SKAVE - Posicionamento/`: posicionamento da própria Skave.
- `PRODUTO - Posicionamento de marca/`: o produto Posicionamento de Marca.
- `VENDAS - Proposta Comercial/`
  - `Modelos de proposta/`: PDFs das propostas de Brand Launch e Brand Evolution e o resumo `_modelos-de-proposta.md` (estrutura, entregáveis, ticket e inconsistências a corrigir). Fonte do preço vigente.
  - `Prospecção/`: leads do Instagram separados por quem aborda, `Ritter/` e `Seifert/`, e dentro de cada um por mês e semana (`<NN · Mês, ano>/<intervalo da semana>/leads-AAAA-MM-DD.md`). O índice único `_leads.md`, na raiz, traz o responsável e o status de abordagem de cada lead. Gerados pela skill `skave-prospeccao`, rodada manualmente com o Chrome conectado.
  - `Estratégia de marca pessoal e conteúdo - Ritter/`: estratégia editorial (dores, pilares, narrativa, banco de temas, provas). Linha editorial vigente desde 22 de Dezembro, 2026: quem lidera uma empresa de tecnologia que evoluiu e ainda é vista pela versão antiga, com quatro pilares no documento 09 e a auditoria da linha anterior no 18.
  - `Criação de conteúdo/`: operação de conteúdo.
    - `Brand-kit-mateus-ritter.md`: brand kit em texto.
    - `Ganchos-de-conteúdos.md`: repertório de ganchos.
    - `CHANGELOG.md`: registro simples das mudanças nas regras de conteúdo. Acrescente uma entrada a cada mudança de regra.
    - `Modelos de posts/`: exemplos de referência por formato (hoje, `Tweet.md`, `Reels.md`, `Carrossel.md` e `LinkedIn-infografico.md`). Servem para calibrar tamanho e tom; não são textos para publicar nem copiar. Na mesma pasta ficam os guias de formato: `Formatos-virais-2026.md` e `Radar-100K-padroes-virais.md` (padrões de gancho, roteiro e CTA de 52 virais), lidos antes de cada lote de pautas.
    - `Linguagem-do-Ritter.md`: jeito real de o Ritter falar, atualizado a cada correção dele. Lido antes de escrever qualquer copy; os vícios de linguagem proibidos estão na skill `skave-ideias-ritter`.
    - `Conteúdos de posts/<NN · Mês, ano>/<intervalo da semana>/<dia · Formato · título>/conteudo.md` (+ `arte/`): fonte oficial de cada post. Posts do LinkedIn ficam em `<intervalo da semana>/LinkedIn/`, separados dos do Instagram (filtro de rede no calendário).
    - `Stories/`: base de stories do RSL (`Sequencias-de-stories.md`, com as 10 sequências de venda, e `Ganchos-para-stories.md`, com os 30 ganchos), os PDFs originais e o `Registro-de-stories.md` (sugestões, postagens e métricas). Usada pela skill `skave-stories-do-dia`.
    - `Relatórios de desempenho/`: exportações do Instagram (planilha) e a análise de cada período, com o que mudar no plano.
    - `Materiais de captação/`: materiais enviados por palavra-chave no direct (hoje, o teste de posicionamento da palavra FRASE, suspenso dos posts desde 30 de Novembro, 2026: nenhum post usa teste como CTA).
    - `Ensaio Fotogáfico Ritter/_catalogo.md`: fotos reais do Ritter, originais em PNG. Nunca comprimir nem converter para JPEG.
- `.claude/skills/`: skills do fluxo de conteúdo, carregadas automaticamente.

## Fluxo de conteúdo

1. **Ideias e textos:** skill `skave-ideias-ritter`. Grava `conteudo.md` com `status: rascunho` e muda para `aprovado` quando o texto é aprovado.
2. **Arte:** `skave-producao-claude-design` (principal) ou `skave-producao-figma` (alternativa). O template é escolhido pela skill; só o modo de cor (claro ou escuro) é perguntado.
3. **Stories do dia:** skill `skave-stories-do-dia`. A cada pedido, sugere a sequência do dia quadro a quadro e registra em `Stories/Registro-de-stories.md`; só grava pasta de post se o texto for aprovado.
4. **Calendário:** cada mudança de status é sincronizada no banco `posts` do calendário.

Status: `rascunho` → `aprovado` → `em produção` → `arte pronta` → `publicado`. Post cuja data já passou conta como publicado (decisão de 16 de Novembro, 2026): o script de sincronização do calendário marca sozinho, no `conteudo.md`, no `_semana.md` e no `_calendario.md`.

## Links fixos (artifacts da conta)

- Calendário de conteúdos (só visualização): https://claude.ai/artifact/T3DQXBTVPCYaDKvso5y7xJ
- Brand Kit no Claude Design (somente leitura): https://claude.ai/artifact/3rjExY97iHpq4SxLJbHzUU
- Canvas mensal de produção: link gravado em `_claude-design.md` na pasta de cada mês.

## Regras visuais que valem sempre

- Reels têm dois tipos, mesclados na semana: `Falado` (Ritter fala para a câmera) e `Frase` (vídeo real de fundo, frase na tela e o conteúdo na legenda). O tipo fica em `tipo_reels` no `conteudo.md`.
- Carrosséis mesclam dois tipos: texto corrido e lista (passos, dicas, quantidade), cerca de metade de cada na semana.
- Tweet (antigo TWICH) é só texto e usa sempre o template branco (modo claro), sem perguntar o modo. É curto: de uma a três frases, sem convite para seguir na arte.
- Carrossel no modelo Tweet (decisão de 23 de Novembro, 2026): capa e último slide no template Tweet com foto, com fotos diferentes do catálogo, e os slides do meio no Tweet textual, sem ícone, ilustração ou diagrama. O modo de cor alterna entre os dias, e o fechamento segue o modo do carrossel. Os templates de carrossel de texto (Capa, Conteúdo, Fechamento) deixam de ser usados.
- Carrossel no estilo infográfico (decisão de 7 de Dezembro, 2026, prevalece sobre o modelo Tweet com foto): os carrosséis do Instagram têm o mesmo design dos infográficos do LinkedIn, sem foto e com um desenho próprio da pauta em cada slide. Gerador: `Modelos de posts/LinkedIn-infografico/gerar_carrossel_instagram.py`.
- Variedade de elementos (pedido de 7 de Dezembro, 2026): carrosséis e infográficos têm liberdade para usar tabelas, gráficos simples e ícones do brand kit, variando dentro do post e na semana. Gráfico sem número inventado (só ilustrativo ou com fonte); desenho que repete o texto sai.
- Layout dos carrosséis infográficos (pedido de 15 de Dezembro, 2026): fontes maiores e, desde o segundo pedido do mesmo dia, regras de UI no lugar de encher o slide: escala tipográfica fixa, grade de 8 px, conteúdo no centro ótico, elementos no tamanho do conteúdo (nada esticado) e composições variadas (só texto, texto com elemento, elemento em destaque). Casos de marca podem trazer fotos reais do caso, com licença livre e crédito. A capa do carrossel usa o modelo Capa do brand kit, só com o título, sem desenho e sem o emoji 👉 (exceção: capa com foto real do caso).
- Descritor abaixo do nome (pedido de 23 de Dezembro, 2026): **Estrategista de Marca**, no lugar de "Posicionamento para SaaS B2B", em rodapé, cabeçalho e perfis.
- Sem marca-texto e sem crédito escrito na arte (pedido de 23 de Dezembro, 2026): destaque só por peso ou cor de apoio, crédito de livro ou autor na legenda. Sem degradê (pedido de 23 de Dezembro, 2026): foto entra com corte reto, sem degradê de transição ou por cima. Carrossel usa o fundo `#F3F3E7` (claro) ou `#2F3B2F` (escuro) do brand kit; `#F8F8F6` / `#252F25` só em Tweet e infográfico do LinkedIn.
- Cabeçalho e rodapé em todos os slides do carrossel (pedido de 23 de Dezembro, 2026): os slides internos usam o mesmo cabeçalho (categoria, avatar, lema) e rodapé (assinatura e seta) da capa; o último segue o Fechamento do brand kit, sem a seta.
- Texto na mesma linha em todo o carrossel (pedido de 23 de Dezembro, 2026): em slides só de texto, capa incluída, a primeira linha do texto principal fica na mesma altura (y = 416 px), sem centralizar cada slide; rótulo pequeno (número da pergunta) fica acima da linha. Com imagem, ilustração ou gráfico, avaliar caso a caso.
- Prévia do feed antes da cor (pedido de 23 de Dezembro, 2026): o modo de cor de cada card só é decidido depois de Ritter ver uma prévia do feed em grade (posts feitos e próximos, opções lado a lado), salva na pasta da semana como `_previa-feed-AAAA-MM-DD.png`. O perfil não pode parecer feed de template.
- Fotos vêm do catálogo do ensaio, sem perguntar. Prioridade para as fotos naturais de palestras e eventos; as de estúdio entram de forma pontual, no máximo uma ou duas peças por semana (decisão de 23 de Novembro, 2026). Nunca gerar imagem com o rosto ou o corpo do Ritter.

## Trabalho a dois

- Antes de começar, atualize o repositório (`git pull origin main`). Ao terminar, faça commit e push para o outro ver.
- Tudo vai direto para o `main`, sem branch nem pull request, inclusive em sessões na nuvem que abram em outro branch. Antes do push, `git pull --rebase origin main` para trazer o que o outro enviou.
- Uma pessoa por vez no mesmo post. O `_semana.md` da semana é o lugar de combinar quem está com o quê.

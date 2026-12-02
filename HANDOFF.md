# Handoff: site mandarinmaxxing

Ponto de partida para o próximo chat que mexer no site. Leia este arquivo inteiro antes de começar.

- **Converse com o Eduardo em português.** Todo o texto público do site é em inglês.
- **O site já está construído e no ar.** O design em ladrilhos está feito; a fase atual é revisar a copy.
- **30/11/2026: no ar com os fatos da skill 0.9.0.** Só correções de fato: versão no rodapé, card 03 da seção 04 (três baterias: tradução, perguntas e situações, conversa), card 04 (escuta só com áudio; sem áudio a aula termina nas baterias, não há mais leitura), a frase final da seção 03 e duas respostas do FAQ (idioma e duração). Ainda mostram o modelo antigo: a animação do card 03 (só tradução, que continua sendo a bateria 1) e o áudio de exemplo do card 04 (diálogo de duas vozes). O Paper não foi atualizado.
- **28/11/2026: no ar com os fatos da skill 0.8.0** (a branch `skill-0.8` foi juntada na `main` no dia da publicação da skill; a copy de mensagem continua a antiga). Traz só correções de fato para a skill 0.8.0 (versão, números de aulas do HSK 1 e 3, ritmo sem "any number", HSK 5 e 6 não oferecidos, duração das aulas, aulas conhecidas no FAQ) e a lista de fatos do `docs/messaging.md`. A proposta de novo norte e as alternativas de copy por trecho estão em https://claude.ai/artifact/EzZSrh8NCVbGych3Pc49wj e esperam a escolha do Eduardo; ficaram de fora o card do diálogo da seção 04 (ainda com duas vozes), o seletor que ainda mostra HSK 5 e 6, e o FAQ "How is it being built?".
- **Para mexer em texto, comece pelo `docs/messaging.md`** (reescrito em 15/11/2026): leitores, as três mensagens, vocabulário do site, o que a skill faz na v0.4.0, tom e a mensagem para abrir o chat de copy.

- **02/12/2026: seção nova 02 "A real lesson"** (`src/components/sections/RealLesson.astro`), logo depois da 01. Uma janela de chat do Claude já aberta, com uma parte real do curso: HSK 1 · Lesson 13 · part 2 of 4, escrita a partir do brief do `course.py` e conferida com o `check_plan.py`. Sem rolagem nem digitação (02/12, a pedido dele): três telas prontas, uma por passo (Review, Learn, Practice); clicar no passo desliza a conversa até a tela, e a janela tem a altura da tela mais alta; o Learn usa a tabela do curso com o `web/vocab.js` da skill (fonte Kaiti, traços no hover, som no clique), fixado na versão `SKILL_VERSION`. Áudio fica para depois. As seções seguintes foram renumeradas: 03 Situations, 04 How a lesson is built, 05 Your course, 06 Install.

## Links

- **Site no ar:** https://mandarinmaxxing.vercel.app (desde 18/11/2026; o endereço antigo mandarinmaxxing-site.vercel.app continua funcionando)
- **Repositório do site:** `aveduardo-br/mandarinmaxxing-site` (Astro 5). Cada push na `main` publica sozinho na Vercel, em cerca de 1 minuto.
  - Projeto na Vercel: `prj_tWI1Nl7UFscpAWkMAg2U6Y8lPDzt`, time `team_iF6SzN2M0FmIrVc7h5KJK22G`.
- **Repositório da skill:** https://github.com/aveduardo-br/mandarinmaxxing. É a fonte da verdade sobre o que o produto faz. Leia o `SKILL.md` e o README de lá antes de propor texto.
- **Como a skill funciona:** no repositório da skill, o `README.md` (em inglês, para o público) e a seção "Como a skill funciona hoje" do `HANDOFF.md` (em português, com os números por nível). São a fonte da verdade.
- **Mensagem e tom:** `docs/messaging.md`.
- `docs/content-background.md` é um arquivo histórico, de antes da v0.3.0. Não usar como referência.
- **Design original:** Paper, arquivo `01M73ZX4CG7GXQAC76RFJZ8R94`. O site já evoluiu além dele, então para o texto vale o que está no código.

## Onde o texto mora no código

Ordem da página (`src/pages/index.astro`): Hero, 01 What it is, 02 Situations, not chapters, 03 Chunks, 04 A lesson, step by step, 05 Your course, 06 Install, FAQ, Footer.

| Parte | Arquivo |
| --- | --- |
| Títulos das seções, side nav, FAQ, versão e links da skill | `src/data/site.ts` |
| Hero (frase, botões, meta linha) | `src/components/Hero.astro` |
| 01 What it is | `src/components/sections/WhatItIs.astro` |
| 02 Situations (intro, comparação com o livro, lista) | `src/components/sections/Topics.astro`, dados em `src/data/situations.ts` |
| 03 Chunks | `src/components/sections/Chunks.astro` |
| 04 Lesson (bento com 5 cards) | `src/components/sections/Lesson.astro`, mais `QuickReview`, `SpacedReview`, `TranslationChat` e `DialogueCard` |
| 05 Your course | `src/components/sections/Course.astro` |
| 06 Install | `src/components/sections/Install.astro` |
| 07 FAQ | `src/components/sections/Faq.astro` + `faq` em `site.ts` |
| Footer | `src/components/Footer.astro` |

Os títulos da side nav vêm de `sections` em `site.ts`. Se um título mudar, mude ali também.

## Regras de conteúdo

- **Fatos sobre HSK verificados.** As palavras dos tópicos foram checadas contra a lista do New HSK 4 (HSK 3.0). A lição do livro (HSK Standard Course 4A, Lesson 1 "简单的爱情") foi checada e tem fonte. Não invente números nem palavras.
- **Comparação com livros HSK com neutralidade.** É uma organização diferente, não "melhor".
- **Não prometer** fluência, resultado em prova nem nada que a skill não faz (veja `docs/messaging.md`).
- O curso pessoal do Eduardo (67 aulas, HSK 1–2) é a origem do projeto, não um número do produto.

## Preferências do Eduardo

- **Simples e limpo.** Frases curtas e diretas, sem jargão de marketing.
- Ele quer ver opções antes de mudanças grandes, e valida vendo.
- Ele gosta das seções Situations, Chunks e dos bentos: reaproveitar, não refazer. Ele rejeita coisas que ficam "travadas" ou coloridas demais.
- **Fontes:** Geist Light no texto corrido, Geist 600 nos títulos (`.display`) e Ma Shan Zheng em todos os hanzi. Ele quer a mesma fonte de hanzi em todo o site.

## Revisão de lançamento (18/11/2026)

O estado atual e o que falta para divulgar estão em [`LAUNCH.md`](LAUNCH.md). O site está na v0.5.6 da skill. A ordem da página agora termina em FAQ e Sources ("Where it comes from", `Research.astro`), e o menu do celular tem Sources e o link do X. `public/hero-art.json` foi removido (não era usado; o hero lê `src/data/hero-cells.json`).

## Mudanças de 18/11/2026

- **"How it's being built" virou pergunta do FAQ** (segunda, depois de "How did this start?"). A seção 07 saiu da página e da side nav. A lista do FAQ na side nav (`faq` em `site.ts`) agora tem as sete perguntas.
- **Card Spaced review** (`SpacedReview.astro`): uma aula por vez. A palavra nova em cima, em laranja, e as antigas que voltam naquela aula embaixo de "Coming back" (+1, +3, +7, +14), cada uma com o significado e a aula de origem. Linhas vazias mostram ladrilhos tracejados; a aula 1 diz "Nothing yet". Setas em ladrilho (ou ← →) trocam a aula, e o card anda sozinho quando está na tela e sem o mouse em cima. Protótipo aprovado: versão B2 do artifact https://claude.ai/artifact/M9tu4VTVRgnQ4xhfhT5o69. O carrossel e o `embla-carousel` saíram.
- `SKILL_VERSION` em v0.5.5.
- **Seção 02, troca de nível (HSK 1 a 6).** Acima da lista, "HSK 1" em ladrilhos (HSK pretos, o nível laranja); o clique gira o número para o próximo nível e as dez situações trocam em onda. HSK 1 vem de `situations.ts`; HSK 2 a 4 são dez aulas de cada mapa da skill; HSK 5 e 6 não têm mapa, então são dez exemplos feitos com o mesmo método, só com palavras da lista oficial de cada nível, com uma nota embaixo do seletor. Dados em `src/data/topics.ts`, gerados por `scripts/build-topics.py` (significados das cinco palavras mostradas escritos à mão no script). Caracteres novos da fonte pixel: `scripts/add-zpix-glyphs.py` com o `src/zpix.sfd` do repositório da Zpix.
- **Faixa dos livros:** os seis livros do HSK Standard Course, um quadradinho por lição (146), sem nomes dos livros embaixo.
- **Som:** cuelume nos controles e um "tec" gerado em `src/scripts/sound.ts` para ladrilhos virados pela pessoa, subindo 3% por ladrilho; volume geral `VOLUME = 0.2`; ladrilho de som na side nav e no menu do celular.
- **Endereço:** https://mandarinmaxxing.vercel.app.
- **Versão para celular.** Três faixas: celular até 720px, tablet de 721 a 1180px (a coluna de 680px já cabe; só a navegação muda) e desktop acima de 1180px (side nav).
  - `TopBar.astro` (abaixo de 1180px): ladrilho com o número e o título da seção atual (lê o `.is-active` que a SideNav põe nas seções) e um ladrilho de menu que abre a lista de seções, Questions, Download e GitHub. Escondida no hero; some ao rolar para baixo e volta ao rolar para cima. `--jump-offset` (global.css) dá espaço para ela ao pular para uma seção.
  - `html, body { overflow-x: clip }`: a página nunca rola para o lado.
  - Celular: bento em uma coluna na mesma ordem; card de áudio com o player em cima; card 03 com altura própria; faixa da seção 02 com a segunda linha em até duas linhas e nomes curtos dos livros; balão (i) abrindo para a esquerda; rodapé com as três lanternas reduzidas (transform no JS do Footer) e links em duas colunas.
  - Toque: hover só com mouse (`@media (hover: hover)`); no Spaced review, toque numa palavra antiga liga e desliga o destaque; áreas de toque maiores nos ladrilhos de seletor, setas e (i).
  - A esteira da seção 01 para quando sai da tela.
  - Conferido no navegador do app em 375, 430, 768 e 1440 px (script de overflow + capturas).

## Hero em ladrilhos (14/11/2026)

O hero agora é o MANDARIN em ladrilhos sobre o contorno do hero antigo (as 750 células em `src/data/hero-cells.json`), com MAXXING em ladrilhos pretos sobreposto embaixo. A configuração veio do artifact "Hero em ladrilhos — laboratório" (https://claude.ai/artifact/LdamsWc6y52qae8fuULxU9) e está em `CFG`, no script de `src/components/Hero.astro`. Easter egg: as sete letras viradas juntas formam 学汉语很有意思. Desde 16/11/2026 cada coluna é uma esteira: quando o ladrilho do topo se solta e sobe, os de baixo sobem uma casa e um novo abre embaixo (função `lift`). `public/hero-art.json` não é mais usado pelo site.

## Copy v0.4.0 (14/11/2026)

A copy das cópias "copy v0.4.0 (proposta)" do Paper (página "Site — atual") foi passada para o site: versão v0.4.0, HSK 1 a 4 mapeados (FAQ e seletor de nível), "lesson" no lugar de "sitting" na seção 04, intervalos 3/7/14 no Spaced review. Na 05, os níveis 2 a 4 usam o número real de aulas dos mapas da skill; só o HSK 1 mostra as situações nos ladrilhos.

## Estado atual (13/11/2026)

A copy foi reescrita para a skill v0.3.0, com o messaging de `docs/messaging.md`.

- **Hero:** frase principal nova. O bloco do comando de terminal saiu; os botões são download e "How to install".
- **02 Situations, not chapters:** mostra o mapa real do HSK 1 (22 aulas, 300 palavras), gerado do repositório da skill em `src/data/situations.ts`. A barra é a lista oficial do HSK 1, um quadrado por palavra, na ordem do syllabus. O exemplo do livro é a Lição 3 do HSK Standard Course 2, conferida na fonte.
- **03 Chunks e 04 (bentos):** mesmos componentes, com palavras do HSK 1. As frases de Chunks só usam caracteres que existem em `public/fonts/zpix-site.woff`.
- **05 Your course:** substitui "Pace and audio". Nível, ritmo (3 / 5 / 7 ou outro número), áudio e idioma.
- **06 Install:** quatro passos para o app do Claude, áudio opcional e uma linha para Claude Code e Codex.
- **FAQ:** reescrito. A primeira resposta é a única em primeira pessoa.

**Em aberto**

- **Card 04 do bento (áudio).** Desde a skill 0.5.0 o card se chama "Listen and write" e o texto fala em ditado e narração de uma pessoa, mas o exemplo ainda é o diálogo de duas vozes no restaurante. Falta gerar o áudio novo (Sarah, uma pessoa contando o dia, uns 10 segundos) e refazer os tempos em `DialogueCard.astro`. O Eduardo decidiu deixar para depois.
- Ao mudar o mapa da skill, gere `src/data/situations.ts` de novo e atualize `SKILL_VERSION` em `src/data/site.ts`.

## Próxima fase: design, com o Paper como fonte da verdade

O Eduardo quer revisitar o site no Paper (arquivo `01M73ZX4CG7GXQAC76RFJZ8R94`) e deixar o Paper como fonte da verdade do design. Hoje o código está à frente do Paper: a copy e três seções mudaram só no código.

**Leia `docs/ladrilhos.md` antes de desenhar.** Ele guarda a identidade visual de ladrilhos que o Eduardo aprovou na seção 05 (medidas, cores, etiquetas, seletores) e o raciocínio para aplicar o mesmo formato às outras seções.

Estado em 14/11/2026:
- A página do Paper "Site — atual (v0.3.0)" tem o site seção por seção. A coluna da esquerda é a versão ativa; propostas e versões anteriores ficam ao lado.
- **No código (branch `ladrilhos-sections`):** 02 com dez situações de exemplo, 03 Chunks em escada de ladrilhos, card 02 da seção 04 com o chunk em ladrilhos, 05 Your course com o número em ladrilhos. Decisões e regras em `docs/ladrilhos.md`.
- **Sem mudança nesta rodada:** Hero, 06 Install e FAQ. Há propostas ao lado no Paper, mas o Eduardo ainda vai fazer artes para elas.

Processo:
1. Redesenhar no Paper, uma seção por vez, mostrando opções ao Eduardo. Não apagar quadros dele: mover para o lado e renomear.
2. Só depois levar para o código, num branch, conferindo pelo link de prévia da Vercel.

Levantamento de 13/11/2026, feito pelo código e pelo texto renderizado, sem ver o layout. Confirme olhando o site antes de agir.

| Seção | Estado | O que fazer |
| --- | --- | --- |
| Hero | Bom | Ver se ficou vazio sem a caixa do comando; talvez uma linha de apoio sob a frase. |
| 01 What it is | Feito | Esteira de ladrilhos (a lista oficial entra misturada e sai agrupada por aula) entre dois parágrafos. Protótipo: https://claude.ai/artifact/AYjc4RuLx7rzXfCKknw8jS |
| 02 Situations | Feito | Dez situações de exemplo, numeradas de 01 a 10. |
| 03 Chunks | Feito | Escada de ladrilhos com três chunks. |
| 04 Bentos | Bom, com um card errado | Card 4: regravar o áudio com uma voz (Sarah) e refazer os tempos. |
| 05 Your course | Feito | Número em ladrilhos com seletores. Falta decidir o que os níveis 2 a 6 fazem ao clicar. |
| 06 Install | Funcional, sem revisão de design | Uma captura da tela do Claude em cada passo. |
| FAQ | Texto bom, layout simples | Acordeão. |
| Footer | Feito | Bloco de links à esquerda e 中文 em ladrilhos à direita (acima dos links em telas menores que 1280px), com MAXXING em sete ladrilhos pretos embaixo. Desenho em `src/data/zhongwen.ts` (bitmaps 11×11 de 中 e 文 da Zpix). As lanternas saíram em 18/11/2026. |

Na página inteira:
- **Celular.** Não há versão para tela pequena; só a side nav se adapta. É o problema mais grave.
- **Imagem de compartilhamento e favicon.** Não existem.
- **Uma aula de verdade.** Em nenhum lugar aparece a tabela real da skill, com a fonte Kaiti.
- **Domínio próprio.**
- Listas reais já existem para o HSK 1. Quando houver mapa do HSK 2, decidir se o site mostra os dois níveis.

Prioridade sugerida: celular, imagem de compartilhamento e favicon, card 4, Your course e Install, What it is e FAQ.

## Mensagem para abrir o novo chat

> Quero continuar o redesenho do site mandarinmaxxing no Paper, no formato de ladrilhos que aprovei na seção 05. O repositório é `aveduardo-br/mandarinmaxxing-site`, o site está em https://mandarinmaxxing.vercel.app e o arquivo do Paper é https://app.paper.design/file/01M73ZX4CG7GXQAC76RFJZ8R94/p-2-0. Leia o `HANDOFF.md` e o `docs/ladrilhos.md`, olhe no Paper os quadros "05 Your course" e "ref", e me mostre opções antes de mudar. Converse comigo em português; o texto do site é em inglês.

# Carbono (`carbono`)

> Corporativo suíço no escuro, grafite em camadas e um verde-petróleo de ação. Produtividade sem enfeite.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Produto escuro |
| Tags | corporativo, suíço, grafite, dados, B2B |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Sofia Sans (display; pesos 300, 400, 600); Overpass Mono (mono; pesos 400) |

## Caráter

Carbono. Corporativo suíço no escuro, grafite em camadas, grade colada com fios de 1 px e um verde-petróleo de ação. Para plataformas B2B, dados, infraestrutura, consultorias técnicas e produtos que vendem para equipes.

- **Palavras-chave:** produtivo, exato, sóbrio
- **Parece com:** relatório técnico bem diagramado, console de infraestrutura, pôster suíço em modo escuro
- **Nunca parece com:** startup com gradiente, neon, terminal retrô, cartões arredondados com sombra

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#161616` | grafite neutro, a camada zero. |
| surface | `--ds-surface` | `#262626` | camadas um e dois. A hierarquia é por camada: cada nível aninhado sobe um degrau. `line` é o mesmo `#393939`, por isso os fios da grade colada somem dentro da surface-2. |
| surface-2 | `--ds-surface-2` | `#393939` | camadas um e dois. A hierarquia é por camada: cada nível aninhado sobe um degrau. `line` é o mesmo `#393939`, por isso os fios da grade colada somem dentro da surface-2. |
| text | `--ds-text` | `#F2F4F8` | 16,4:1 no fundo e 10,5:1 na surface-2. |
| text-muted | `--ds-text-muted` | `#B9BEC6` | 9,7:1 no fundo e 6,2:1 na surface-2. |
| accent | `--ds-accent` | `#3DDBD9` | verde-petróleo, o único preenchimento de ação. Rótulo `#161616` a 10,6:1; como texto, a mesma cor (10,6:1 no fundo, 6,8:1 na surface-2). |
| on-accent | `--ds-on-accent` | `#161616` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#3DDBD9` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFFFFF` | anel branco de 2 px por dentro do elemento, 18,1:1. |
| line | `--ds-line` | `#393939` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7A7E86` | bordas de campo e botão secundário, 4,4:1. |
| success | `--ds-success` | `#42BE65` | Sucesso. |
| danger | `--ds-danger` | `#FF6370` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#3DDBD9` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#78A9FF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FF7EB6` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#BE95FF` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#42BE65` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F2F4F8` | Fundo da página. |
| surface | `--ds-surface` | `#FFFFFF` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#DDE1E6` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#161616` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#4D5157` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#08BDBA` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#161616` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#006A67` | Links e destaque em texto. |
| focus | `--ds-focus` | `#161616` | Anel de foco do teclado. |
| line | `--ds-line` | `#DDE1E6` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#787C82` | Bordas de campos e controles. |
| success | `--ds-success` | `#2E8540` | Sucesso. |
| danger | `--ds-danger` | `#C9303D` | Erro. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#00807C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#2F66E0` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#C8387A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7A4DD8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#2E8540` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Sofia Sans | `clamp(2.75rem, 1.4rem + 5.2vw, 5.75rem)` | 300 | 1.04 | -0.02em | none |
| Título de seção (`headline`) | Sofia Sans | `clamp(2rem, 1.35rem + 2.5vw, 3.25rem)` | 300 | 1.12 | -0.01em | none |
| Título (`title`) | Sofia Sans | `clamp(1.125rem, 1rem + 0.5vw, 1.375rem)` | 600 | 1.3 | 0em | none |
| Corpo (`body`) | Sofia Sans | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.55 | 0.005em | none |
| Corpo pequeno (`body-sm`) | Sofia Sans | `0.875rem` | 400 | 1.45 | 0.01em | none |
| Rótulo (`label`) | Overpass Mono | `0.75rem` | 400 | 1.3 | 0.06em | uppercase |
| Mono (`mono`) | Overpass Mono | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 2px 6px rgb(0 0 0 / .3)`; sobreposição `0 12px 32px rgb(0 0 0 / .5)`
- **Seção:** `112px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 3vw, 32px)`; vão entre cartões `1px`
- **Curvas:** saída `cubic-bezier(.2,0,.1,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `110ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `15px 24px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 23px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `3px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .96)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-surface-2)` |

## Faça

- costure os cartões com fios de 1 px em vez de espaçá-los.
- escreva números de prova grandes e leves, com a unidade em mono.
- mantenha a ordem das séries de gráfico em toda a página.

## Não faça

- cantos arredondados, sombras em cartão, gradientes, brilho.
- títulos pesados; o peso 600 é só para a palavra em destaque e títulos de cartão.
- dois botões verde-petróleo na mesma seção.

## Tom de voz

Clara, institucional, orientada a resultado. Frases curtas com dado concreto, verbos de ação, nenhum exagero. Exemplos de CTA: "Falar com um especialista", "Ver a plataforma", "Começar a avaliação". Títulos do tipo: "Menos incidentes. Mais tempo para construir."

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="carbono" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Sofia+Sans:wght@300;400;600&family=Overpass+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=carbono&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=carbono&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- Oxocarbon (github.com/nyoom-engineering/oxocarbon.nvim) (licença MIT). Usado: base #161616 e os matizes verde-petróleo, azul, rosa, violeta e verde

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

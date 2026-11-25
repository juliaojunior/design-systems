# Bento (`bento`)

> Ladrilhos brancos sobre cinza claro, um fato por ladrilho, o produto no centro. Calma de lançamento.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Minimalista |
| Tags | produto, grade, ladrilhos, claro, lançamento |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Cor de destaque |
| Fontes | Figtree (display; pesos 400, 600, 700) |

## Caráter

Bento. Ladrilhos brancos de cantos generosos sobre cinza claro, um fato por ladrilho e o produto no centro. Calma de apresentação de lançamento para eletrônicos, apps, hardware e qualquer oferta que se explica em números.

- **Palavras-chave:** preciso, calmo, generoso
- **Parece com:** página de lançamento de eletrônico, ficha de app, vitrine de hardware, catálogo de mobiliário técnico
- **Nunca parece com:** painel de SaaS com dez cores, landing de infoproduto com selo piscando, revista

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F2F2F4` | cinza claro frio, o tabuleiro. É ele que desenha o vão entre os ladrilhos. |
| surface | `--ds-surface` | `#FFFFFF` | o ladrilho. Sem borda e sem sombra; a diferença de luminosidade basta. |
| surface-2 | `--ds-surface-2` | `#E8E8EC` | ladrilho rebaixado, badges, campos de busca. |
| text | `--ds-text` | `#1B1B1F` | grafite, 15,4:1 no tabuleiro e 17,2:1 no ladrilho. |
| text-muted | `--ds-text-muted` | `#5B5B65` | legendas e especificações, 6,0:1. |
| accent | `--ds-accent` | `#C2410C` | laranja de sinal. Botão principal com rótulo branco (5,2:1), o ponto de status e o rótulo de novidade. Como texto, `accent-text` `#B03B0A` (5,4:1). |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#B03B0A` | Links e destaque em texto. |
| focus | `--ds-focus` | `#1B1B1F` | Anel de foco do teclado. |
| line | `--ds-line` | `#DEDEE3` | `line` só na navegação e em tabelas; `line-strong` em campos. |
| line-strong | `--ds-line-strong` | `#7E7E88` | `line` só na navegação e em tabelas; `line-strong` em campos. |
| success | `--ds-success` | `#1F7A45` | Sucesso. |
| danger | `--ds-danger` | `#C4253A` | Erro. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#C2410C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#3653C7` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#0A7A70` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#A23B97` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#946200` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0B0B0D` | Fundo da página. |
| surface | `--ds-surface` | `#18181C` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#232328` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F4F4F6` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A3A3AD` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FF6B2C` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#160700` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FF8A55` | Links e destaque em texto. |
| focus | `--ds-focus` | `#F4F4F6` | Anel de foco do teclado. |
| line | `--ds-line` | `#2A2A30` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6B6B75` | Bordas de campos e controles. |
| success | `--ds-success` | `#5CD08A` | Sucesso. |
| danger | `--ds-danger` | `#FF7A88` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FF8A55` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#7D96FF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#3FCDBE` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#E07BD8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#E7B84A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Figtree | `clamp(2.75rem, 1.2rem + 6vw, 6.5rem)` | 700 | 0.95 | -0.045em | none |
| Título de seção (`headline`) | Figtree | `clamp(2rem, 1.25rem + 2.8vw, 3.75rem)` | 700 | 1.02 | -0.035em | none |
| Título (`title`) | Figtree | `clamp(1.2rem, 1.05rem + 0.6vw, 1.5rem)` | 600 | 1.2 | -0.015em | none |
| Corpo (`body`) | Figtree | `clamp(1rem, 0.95rem + 0.25vw, 1.1875rem)` | 400 | 1.55 | normal | none |
| Corpo pequeno (`body-sm`) | Figtree | `0.9375rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Figtree | `0.9375rem` | 600 | 1.3 | -0.005em | none |

## Forma, espaço e movimento

- **Raios:** sm `12px`, md `28px`, lg `36px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 2px 6px rgb(16 16 22 / .06), 0 24px 48px -24px rgb(16 16 22 / .2)`; sobreposição `0 30px 80px -20px rgb(16 16 22 / .32)`
- **Seção:** `120px` (no celular `72px`); largura máxima `1240px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `12px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `240ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `13px 24px` | - |
| Botão secundário | `transparent` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `12px 22px` | `1px solid var(--ds-accent-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `36px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .82)` | `var(--ds-text)` | - | `14px 0` | `1px solid var(--ds-line)` |

## Faça

- um fato por ladrilho, com um número grande.
- deixe o produto ser a única fonte de cor além do laranja.
- mantenha o vão de 12 px igual em toda a grade.

## Não faça

- sombra em ladrilho parado, borda em ladrilho, gradiente de fundo.
- mais de um botão laranja por ladrilho, ou laranja em título.
- rótulo em caixa alta espaçada; aqui o rótulo fala normal.

## Tom de voz

Frases curtas, afirmativas, com número. Sem adjetivo vazio. CTAs: "Comprar", "Ver a ficha completa", "Comparar modelos".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="bento" data-mw-mode="light" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=bento&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=bento&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

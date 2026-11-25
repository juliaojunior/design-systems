# Coinbase (`coinbase`)

> Branco institucional, um azul elétrico só nas pílulas de ação e títulos grandes em peso 400. Cartões de 24 px e telas de produto em camadas, números em mono.

**Estilo de marca.** Este sistema recria o visual da marca Coinbase como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Coinbase) |
| Família | Finanças |
| Tags | azul, institucional, claro, cripto, pílula |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | DM Sans (display; pesos 400, 600); DM Mono (mono; pesos 500) |

## Caráter

Coinbase. O estilo visual da Coinbase. Branco institucional, tinta quase preta, um único azul elétrico nas pílulas de ação, títulos grandes e leves, em peso 400, cartões de 24 px com fio e números em mono; o hero escuro com telas de produto em camadas é o modo alternativo.

- **Palavras-chave:** institucional, sereno, exato
- **Parece com:** corretora regulada, banco de investimento digital, carteira para quem pensa a longo prazo
- **Nunca parece com:** mesa de operações neon, cassino de cripto, app infantil

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o branco da página é o mesmo dos cartões; eles se separam pelo fio de 1 px. **surface-2 `#EEF0F3`**: o cinza do botão secundário, da busca, dos selos e das placas de ícone. |
| surface | `--ds-surface` | `#FFFFFF` | o branco da página é o mesmo dos cartões; eles se separam pelo fio de 1 px. **surface-2 `#EEF0F3`**: o cinza do botão secundário, da busca, dos selos e das placas de ícone. |
| surface-2 | `--ds-surface-2` | `#EEF0F3` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0A0B0D` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#5B616E` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0052FF` | o azul, com rótulo branco a 5,8:1 e como texto a 5,8:1 no branco. Uma ou duas aparições por faixa. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0052FF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#0052FF` | Anel de foco do teclado. |
| line | `--ds-line` | `#DEE1E6` | fio de cartão e de lista. **line-strong `#7C828A`**: 3,9:1, em campos e eixos. |
| line-strong | `--ds-line-strong` | `#7C828A` | Bordas de campos e controles. |
| success | `--ds-success` | `#00A962` | Sucesso. |
| danger | `--ds-danger` | `#CF202F` | Erro. |
| warning | `--ds-warning` | `#ce8509` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0052FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#5B616E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#C88600` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#00A962` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#CF202F` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0A0B0D` | Fundo da página. |
| surface | `--ds-surface` | `#16181C` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#22252B` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A8ACB3` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0052FF` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#2B7AFF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#2B7AFF` | Anel de foco do teclado. |
| line | `--ds-line` | `rgb(255 255 255 / .12)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7C828A` | Bordas de campos e controles. |
| success | `--ds-success` | `#05B169` | Sucesso. |
| danger | `--ds-danger` | `#CF202F` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#0052FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#A8ACB3` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#F4B000` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#05B169` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#CF202F` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | DM Sans | `clamp(2.5rem, 1rem + 4.6vw, 5rem)` | 400 | 1 | -0.025em | none |
| Título de seção (`headline`) | DM Sans | `clamp(2.125rem, 1.2rem + 2.8vw, 3.25rem)` | 400 | 1 | -0.025em | none |
| Título (`title`) | DM Sans | `1.125rem` | 600 | 1.33 | normal | none |
| Corpo (`body`) | DM Sans | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | DM Sans | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | DM Sans | `0.75rem` | 600 | 1.5 | 0.02em | uppercase |
| Mono (`mono`) | DM Mono | `1rem` | 500 | 1.4 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `12px`, md `16px`, lg `24px`, pílula `100px`
- **Borda:** `1px`
- **Sombras:** elevada `0 4px 12px rgb(0 0 0 / .04)`; sobreposição `0 24px 64px -16px rgb(var(--ds-text-rgb) / .28)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `750ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `12px 20px` | - |
| Botão secundário | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 20px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `1px solid var(--ds-line)` |

## Faça

- o azul só na ação principal, no link e num ou outro detalhe; uma ou duas aparições por faixa.
- títulos em 400, grandes e apertados.
- toda cifra em mono, com verde e vermelho só no texto da variação.
- o hero escuro com telas de produto em camadas (`data-mw-mode="dark"` na seção).

## Não faça

- uma segunda cor de marca, verde ou vermelho em fundo de botão, título em negrito.
- mais de um nível de sombra, ou canto reto em ação.

## Tom de voz

Tom de instituição financeira: frases completas, sóbrias, sem gíria de cripto e sem promessa de ganho. Segunda pessoa, registro formal leve. Números exatos com unidade e sinal ("R$ 84.210,00", "+2,41 %", "−0,8 %"), sempre em mono. CTAs curtos: "Começar", "Criar conta", "Ver preços".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="coinbase" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600&family=DM+Mono:wght@500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=coinbase&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=coinbase&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/coinbase/DESIGN.md (licença MIT). Usado: paleta (azul #0052FF, tinta, cinzas, superfícies claras e escuras, verde e vermelho de cotação, amarelo de ilustração), hierarquia tipográfica (display em 400 com tracking negativo, números em mono), raios, espaçamento, sombra única e descrição dos componentes e do hero escuro em camadas

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

# SpaceX (`spacex`)

> Preto absoluto e branco, títulos em caixa alta condensada com tracking aberto e um botão fantasma em pílula. A borda de um planeta faz o papel da foto.

**Estilo de marca.** Este sistema recria o visual da marca SpaceX como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (SpaceX) |
| Família | Cinematográfico |
| Tags | preto, caixa-alta, condensada, aeroespacial, escuro |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Sem destaque |
| Fontes | Barlow Semi Condensed (display; pesos 700); Barlow (body; pesos 400, 700) |

## Caráter

SpaceX. Preto absoluto, branco e nada mais. Títulos em caixa alta condensada e pesada, entrelinha apertada e tracking aberto, um botão fantasma em pílula por faixa e a curva de um planeta visto da órbita no lugar da foto.

- **Palavras-chave:** missão, engenharia, austeridade
- **Parece com:** transmissão de lançamento, cartela de filme de ficção científica, painel de missão
- **Nunca parece com:** landing colorida, SaaS com cartões sombreados, página com dois botões cheios lado a lado

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | espaço. Preto puro, sem tom. |
| surface | `--ds-surface` | `#0A0A0A` | o preto levemente erguido onde o texto precisa de chão próprio, sempre com fio de 1 px em `line`. |
| surface-2 | `--ds-surface-2` | `#141416` | o preto levemente erguido onde o texto precisa de chão próprio, sempre com fio de 1 px em `line`. |
| text | `--ds-text` | `#FFFFFF` | o branco e um branco resfriado. A hierarquia vem do tamanho e da caixa alta, não do cinza (18,6:1). |
| text-muted | `--ds-text-muted` | `#F0F0FA` | o branco e um branco resfriado. A hierarquia vem do tamanho e da caixa alta, não do cinza (18,6:1). |
| accent | `--ds-accent` | `#FFFFFF` | a marca não tem cor de acento. A ação é branca: o contorno da pílula, o rótulo, a faixa final cheia com rótulo preto. `accent-text` também é branco. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFFFFF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFFFFF` | Anel de foco do teclado. |
| line | `--ds-line` | `#3A3A3F` | o fio da marca em cartões e divisores. **line-strong `#5C5C63`**: o fio da marca mede 1,9:1 no preto; para borda de campo, clareei até o menor cinza que passa de 3:1 (3,17:1). |
| line-strong | `--ds-line-strong` | `#5C5C63` | Bordas de campos e controles. |
| success | `--ds-success` | `#3DB57E` | Sucesso. |
| danger | `--ds-danger` | `#FF5A4D` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FFFFFF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#8A8A93` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#D2552B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F2A541` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#5B9BE0` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | Fundo da página. |
| surface | `--ds-surface` | `#F0F0FA` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E6E6EE` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#000000` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#5A5A5F` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#000000` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#000000` | Links e destaque em texto. |
| focus | `--ds-focus` | `#000000` | Anel de foco do teclado. |
| line | `--ds-line` | `#E0E0E8` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8A8A90` | Bordas de campos e controles. |
| success | `--ds-success` | `#1E8455` | Sucesso. |
| danger | `--ds-danger` | `#D0362A` | Erro. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#000000` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#6B6B73` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#B5441C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#A86500` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#2F6DB5` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Barlow Semi Condensed | `clamp(2.5rem, 1.2rem + 4.6vw, 5rem)` | 700 | 0.95 | 0.02em | uppercase |
| Título de seção (`headline`) | Barlow Semi Condensed | `clamp(2rem, 1.3rem + 2.4vw, 3.75rem)` | 700 | 1.1 | 0.02em | uppercase |
| Título (`title`) | Barlow Semi Condensed | `clamp(1.25rem, 1.15rem + 0.4vw, 1.5rem)` | 700 | 1.2 | 0.03em | uppercase |
| Corpo (`body`) | Barlow | `1rem` | 400 | 1.6 | 0.02em | none |
| Corpo pequeno (`body-sm`) | Barlow | `0.8125rem` | 400 | 1.5 | 0 | none |
| Rótulo (`label`) | Barlow | `0.8125rem` | 700 | 1.3 | 0.09em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `8px`, lg `16px`, pílula `32px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 0 0 1px rgb(var(--ds-line-rgb) / 1)`
- **Seção:** `144px` (no celular `80px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `250ms`, toque `100ms`, revelação `1000ms`, entrada `1400ms`, escalonamento `120ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `18px 24px` | `1px solid var(--ds-text)` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `18px 24px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `6px 14px` | `1px solid var(--ds-line)` |
| Navegação | `transparent` | `var(--ds-text)` | - | `20px 0` | `none` |

## Faça

- uma faixa, um título em caixa alta, uma pílula fantasma.
- entrelinha de 0,95 no display e tracking positivo em todo texto em caixa alta.
- fotografia ou vídeo de ponta a ponta do produto ou do trabalho do usuário, tratado para o texto assentar sem véu.

## Não faça

- cor de acento, botão cheio na página de marketing, sombra, gradiente sobre a foto.
- título em caixa baixa ou em frase; serifa ou sans humanista.

## Tom de voz

Frases curtas e declarativas, de 3 a 8 palavras no título, sem adjetivo e sem exclamação; tom de engenharia. O apoio dá um fato com número. Números em algarismos com unidade ("12 lançamentos", "500 km de órbita", "T−10 dias"), datas no formato curto brasileiro. CTA de duas a três palavras, que vira caixa alta no botão: "Ver a missão", "Acompanhar", "Reservar vaga".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="spacex" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@700&family=Barlow:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=spacex&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=spacex&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/spacex/DESIGN.md (licença MIT). Usado: paleta preto e branco (canvas, canvas suave, fios, branco resfriado, tinta da loja), hierarquia tipográfica (80/60/48 px em caixa alta, entrelinha 0,95, tracking de 1,6 px, rótulos de botão de 13 px com 1,17 px), raios de 4 a 32 px, botão fantasma em pílula, modo claro da loja

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

# ClickHouse (`clickhouse`)

> Preto quase puro e um amarelo elétrico que faz todo o trabalho da marca. Inter 700 apertada, números enormes em amarelo e código em cartões escuros.

**Estilo de marca.** Este sistema recria o visual da marca ClickHouse como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (ClickHouse) |
| Família | Produto escuro |
| Tags | sans, escuro, amarelo, dados, desenvolvedor |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Inter (body; pesos 400, 600, 700); JetBrains Mono (mono; pesos 400) |

## Caráter

ClickHouse. Banco de dados analítico em alto contraste. Preto #0A0A0A, amarelo elétrico #FAFF69 como única voltagem, Inter 700 com tracking negativo nos títulos, números de prova enormes em amarelo e cartões escuros com código dentro.

- **Palavras-chave:** rápido, técnico, direto
- **Parece com:** banco de dados, plataforma de observabilidade, ferramenta de engenharia de dados
- **Nunca parece com:** 

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0A0A0A` | o chão de toda página; a marca não tem superfície de marketing clara. **surface `#1A1A1A`** (cartões, código, planos) e **surface-2 `#242424`** (cartão dentro de cartão): o salto é sutil, de painel de engenharia. |
| surface | `--ds-surface` | `#1A1A1A` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#242424` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#CCCCCC` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FAFF69` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#0A0A0A` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FAFF69` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FAFF69` | Anel de foco do teclado. |
| line | `--ds-line` | `#2A2A2A` | o fio de cartão. **line-strong `#5D5D5D`**: borda de campo; o `#5A5A5A` da referência mede 2,9:1 e clareou um passo até 3,01:1. |
| line-strong | `--ds-line-strong` | `#5D5D5D` | Bordas de campos e controles. |
| success | `--ds-success` | `#22C55E` | Sucesso. |
| danger | `--ds-danger` | `#EF4444` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FAFF69` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#3B82F6` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#22C55E` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F59E0B` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#EF4444` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Inter | `clamp(2.5rem, 1.35rem + 4.4vw, 4.5rem)` | 700 | 1.05 | -0.035em | none |
| Título de seção (`headline`) | Inter | `clamp(2.125rem, 1.45rem + 2.6vw, 3.5rem)` | 700 | 1.1 | -0.035em | none |
| Título (`title`) | Inter | `clamp(1.25rem, 1.1rem + 0.6vw, 1.5rem)` | 700 | 1.3 | -0.0125em | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.55 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Inter | `0.75rem` | 600 | 1.4 | 0.125em | uppercase |
| Mono (`mono`) | JetBrains Mono | `0.875rem` | 400 | 1.55 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px #3A3A3A`; sobreposição `0 0 0 1px #3A3A3A, 0 24px 60px -18px rgb(0 0 0 / .8)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `12px 20px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 20px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | `1px solid var(--ds-line)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- ancore a página no preto e deixe o amarelo como a única cor de marca.
- mostre a consulta de verdade em JetBrains Mono, em vez de ilustrar o banco de dados.
- use números grandes em amarelo para provar escala.

## Não faça

- amarelo em texto corrido ou em superfícies grandes que não sejam a faixa ou o plano em destaque.
- segunda cor de marca, display acima de 700, botão em pílula, gradiente.

## Tom de voz

Confiante e técnico, com números na frente: frases curtas, voz ativa, comparações medidas ("consultas em milissegundos", "100 vezes mais rápido no mesmo hardware", só quando o usuário tiver o dado). Números em algarismos com "mil" e "mi" abreviados nos destaques ("74 mil", "2,8 mil"). CTAs de duas palavras: "Começar grátis", "Ver a consulta".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="clickhouse" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- Fontes: <https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=clickhouse&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=clickhouse&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/clickhouse/DESIGN.md (licença MIT). Usado: papéis de cor, hierarquia tipográfica, raios, espaçamento, elevação, anatomia dos componentes e a faixa amarela de chamada

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

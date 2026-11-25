# Wise (`wise`)

> Fundo sálvia, cartões brancos bem redondos e o verde-lima em todo botão principal. Títulos pretíssimos de peso 900, apertados como cartaz.

**Estilo de marca.** Este sistema recria o visual da marca Wise como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Wise) |
| Família | Finanças |
| Tags | lima, sálvia, títulos-pesados, câmbio, amigável |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Sem destaque |
| Fontes | Inter Tight (display; pesos 900); Inter (body; pesos 400, 600) |

## Caráter

Wise. O estilo visual da Wise. Fundo sálvia, cartões brancos de 24 px, um verde-lima vivo em todo botão principal e títulos pretíssimos de peso 900 com entrelinha 0,85, mais perto de uma revista escandinava do que de um banco.

- **Palavras-chave:** amigável, transparente, gráfico
- **Parece com:** app de transferência internacional, conta multimoeda, revista escandinava de economia
- **Nunca parece com:** banco de mármore e dourado, painel técnico escuro, página com gradiente

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#E8EBE6` | a sálvia, o clima da marca. **surface `#FFFFFF`**: o interior dos cartões e do menu. |
| surface | `--ds-surface` | `#FFFFFF` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E2F6D5` | o verde-pálido de cartões de recurso e selos. |
| text | `--ds-text` | `#0E0F0C` | tinta com um fundo de oliva, 16,0:1 na sálvia. **text-muted `#454745`**: 7,8:1. |
| text-muted | `--ds-text-muted` | `#454745` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#9FE870` | o verde-lima, cor de todo botão principal, com rótulo em tinta a 13,1:1. Na sálvia ele não passa como texto, então link, número em destaque e selo usam o **verde-floresta `#163300`** (11,6:1), o segundo verde da marca. |
| on-accent | `--ds-on-accent` | `#0E0F0C` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#163300` | Links e destaque em texto. |
| focus | `--ds-focus` | `#163300` | Anel de foco do teclado. |
| line | `--ds-line` | `rgb(14 15 12 / .12)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#868685` | Bordas de campos e controles. |
| success | `--ds-success` | `#054D28` | o verde positivo profundo e o vermelho negativo da referência. O lima nunca vira cor de sucesso, porque é a cor da ação. |
| danger | `--ds-danger` | `#D03238` | o verde positivo profundo e o vermelho negativo da referência. O lima nunca vira cor de sucesso, porque é a cor da ação. |
| warning | `--ds-warning` | `#b87708` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#163300` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#089A38` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#008EC3` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#B86700` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#D03238` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0E0F0C` | Fundo da página. |
| surface | `--ds-surface` | `#163300` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#054D28` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#E8EBE6` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#939392` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#9FE870` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#0E0F0C` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#9FE870` | Links e destaque em texto. |
| focus | `--ds-focus` | `#9FE870` | Anel de foco do teclado. |
| line | `--ds-line` | `rgb(232 235 230 / .14)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#868685` | Bordas de campos e controles. |
| success | `--ds-success` | `#2EAD4B` | Sucesso. |
| danger | `--ds-danger` | `#D03238` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#9FE870` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#38C8FF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FFC091` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#FFD11A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#2EAD4B` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Inter Tight | `clamp(2.75rem, 0.9rem + 6vw, 6rem)` | 900 | 0.85 | 0 | none |
| Título de seção (`headline`) | Inter Tight | `clamp(2.25rem, 1.2rem + 3.2vw, 4rem)` | 900 | 0.88 | 0 | none |
| Título (`title`) | Inter | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 600 | 1.3 | -0.02em | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.43 | normal | none |
| Rótulo (`label`) | Inter | `0.875rem` | 600 | 1.43 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `12px`, md `16px`, lg `24px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 10px 30px -12px rgb(var(--ds-text-rgb) / .22)`; sobreposição `0 30px 70px -20px rgb(var(--ds-text-rgb) / .3)`
- **Seção:** `88px` (no celular `56px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 40px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `650ms`, entrada `950ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-lg)` | `12px 24px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `11px 23px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-text)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-surface)` | `var(--ds-text)` | - | `12px 0` | `none` |

## Faça

- o lima em todo botão principal e em nenhum outro preenchimento grande além da faixa final.
- títulos sempre em 900 e muito apertados; o contraste com a Inter calma é a hierarquia.
- alterne sálvia e branco; o tom é a elevação.
- números de câmbio e taxa escritos por extenso e com precisão, dentro de cartões.

## Não faça

- um segundo acento de marca, nem lima sobre fundo verde.
- título em 700 ou mais leve, botão de canto reto, sombra em cartão.
- lima como texto sobre a sálvia ou o branco; ali o texto verde é o floresta.

## Tom de voz

Frases curtas, claras e honestas, como quem explica uma taxa para um amigo. Registro informal, em segunda pessoa, sem jargão bancário. Valores sempre exatos e com a moeda: "R$ 1.000,00 viram US$ 182,40", "taxa de R$ 6,12", "chega em 2 minutos". Títulos de duas a cinco palavras; CTAs de duas: "Enviar agora", "Abrir conta", "Ver a taxa".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="wise" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Inter+Tight:wght@900&family=Inter:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=wise&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=wise&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/wise/DESIGN.md (licença MIT). Usado: paleta (verde-lima, verde-floresta, tinta, sálvia, verde-pálido, semânticas e acentos de ilustração), hierarquia tipográfica (display 900 com entrelinha 0,85; Inter 600 nos subtítulos e 400 no corpo), raio de 24 px, espaçamento e descrição dos componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

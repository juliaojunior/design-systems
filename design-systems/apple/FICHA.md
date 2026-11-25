# Apple (`apple`)

> Branco e pérola, tinta quase preta e um único azul em pílula; títulos 600 apertados e faixas claras e escuras que se revezam como divisores.

**Estilo de marca.** Este sistema recria o visual da marca Apple como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Apple) |
| Família | Minimalista |
| Tags | sans, claro, produto, azul, vitrine |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Cor de destaque |
| Fontes | Inter Tight (display; pesos 600); Inter (body; pesos 400, 600) |

## Caráter

Apple. Vitrine de museu em branco e pérola, títulos em sans 600 apertada, um único azul de ação em pílula e faixas claras e escuras que se revezam como divisores.

- **Palavras-chave:** silencioso, preciso, reverente
- **Parece com:** página de lançamento de produto, catálogo de loja de design, apresentação de um aparelho novo
- **Nunca parece com:** painel cheio de cartões coloridos, landing com gradiente, página de promoção com selos

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o ladrilho claro, fundo dominante de vitrine e de conteúdo. |
| surface | `--ds-surface` | `#F5F5F7` | a pérola da marca, nos cartões e no ladrilho alternado. Diferente do branco o bastante para criar ritmo, nunca para virar caixa cinza. |
| surface-2 | `--ds-surface-2` | `#FAFAFC` | quase branco, para o botão secundário que precisa aparecer sobre a pérola. |
| text | `--ds-text` | `#1D1D1F` | um único quase preto para título e corpo, 16,8:1 no branco e 15,5:1 na pérola. Preto puro só no fundo do vídeo. |
| text-muted | `--ds-text-muted` | `#707070` | a referência traz `#7A7A7A`, que mede 4,29:1 no branco e 3,94:1 na pérola. O valor desceu o menor passo que passa (ΔE 4) e mede 4,55:1 na pérola; `#7A7A7A` continua como `line-strong` e como série de gráfico. |
| accent | `--ds-accent` | `#0066CC` | o azul de ação, o único da marca. Pílula com rótulo branco a 5,57:1; como link e texto (`accent-text`) é o mesmo azul, 5,11:1 na pérola. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0066CC` | Links e destaque em texto. |
| focus | `--ds-focus` | `#0071E3` | o irmão um pouco mais claro, reservado ao anel de foco. |
| line | `--ds-line` | `#E0E0E0` | o fio de 1 px dos cartões de loja e dos chips; quase nunca aparece no marketing. |
| line-strong | `--ds-line-strong` | `#7A7A7A` | Bordas de campos e controles. |
| success | `--ds-success` | `#248A3D` | Sucesso. |
| danger | `--ds-danger` | `#D70015` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0066CC` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#1D1D1F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#7A7A7A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#248A3D` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C93400` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | Fundo da página. |
| surface | `--ds-surface` | `#272729` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#2A2A2C` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#CCCCCC` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0066CC` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#2997FF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#2997FF` | Anel de foco do teclado. |
| line | `--ds-line` | `#333333` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7A7A7A` | Bordas de campos e controles. |
| success | `--ds-success` | `#30D158` | Sucesso. |
| danger | `--ds-danger` | `#FF453A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#2997FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#F5F5F7` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#7A7A7A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#30D158` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FF9F0A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Inter Tight | `clamp(2.75rem, 1.7rem + 4vw, 5rem)` | 600 | 1.07 | -0.012em | none |
| Título de seção (`headline`) | Inter Tight | `clamp(2rem, 1.5rem + 1.9vw, 3rem)` | 600 | 1.1 | -0.008em | none |
| Título (`title`) | Inter Tight | `clamp(1.1875rem, 1.1rem + 0.35vw, 1.3125rem)` | 600 | 1.19 | 0 | none |
| Corpo (`body`) | Inter | `1.0625rem` | 400 | 1.44 | -0.012em | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.43 | -0.01em | none |
| Rótulo (`label`) | Inter | `0.875rem` | 400 | 1.29 | -0.01em | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `11px`, lg `18px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `3px 5px 30px rgb(0 0 0 / .22)`
- **Seção:** `80px` (no celular `48px`); largura máxima `980px`; margem lateral `clamp(20px, 4vw, 48px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `240ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `11px 22px` | - |
| Botão secundário | `transparent` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `10px 21px` | `1px solid var(--ds-accent-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `28px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 20px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `6px 14px` | - |
| Navegação | `rgb(var(--ds-surface-rgb) / .8)` | `var(--ds-text)` | - | `4px 0` | `1px solid var(--ds-line)` |

## Faça

- um azul só, em toda ação e em nada mais.
- troque o fundo da seção (branco, pérola, ladrilho escuro) em vez de desenhar fio ou moldura.
- corpo em 17 px, títulos em 600 com tracking negativo, botão que encolhe a 95 % ao ser pressionado.

## Não faça

- gradiente decorativo, sombra em cartão, botão ou texto; a única sombra é a do objeto em destaque.
- segunda cor de destaque, peso 500, cantos entre 11 e 18 px.

## Tom de voz

Frases curtas e declarativas, de duas a oito palavras no título, com ponto final. Um adjetivo por frase, no máximo; o verbo carrega o argumento. Números em algarismos com a unidade por extenso ou abreviada sem pressa ("até 18 horas", "2 x mais rápido", "R$ 4.999"). Tom confiante e calmo, sem exclamação, sem superlativo vazio. CTAs de duas palavras: "Saiba mais", "Comprar agora", "Ver modelos". Nenhum slogan ou frase de campanha da marca de referência.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="apple" data-mw-mode="light" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600&family=Inter:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=apple&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=apple&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/apple/DESIGN.md (licença MIT). Usado: papéis de cor (branco, pérola, tinta, azul de ação e azul-céu, ladrilhos escuros), hierarquia tipográfica, raios, espaçamento, a sombra única de produto, a navegação fosca e a anatomia dos componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

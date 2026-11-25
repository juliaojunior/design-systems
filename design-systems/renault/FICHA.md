# Renault (`renault`)

> Branco e preto em blocos, um amarelo-sol só na ação e títulos semicondensados em negrito com entrelinha de 0,95. Um brilho de aurora roxo, rosa e amarelo acende atrás do produto.

**Estilo de marca.** Este sistema recria o visual da marca Renault como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Renault) |
| Família | Institucional |
| Tags | amarelo, preto-e-branco, semicondensada, automotivo, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Sofia Sans Semi Condensed (display; pesos 400, 600, 700) |

## Caráter

Renault. Alto contraste de catálogo. Branco e preto em blocos, um amarelo-sol reservado para a ação, títulos semicondensados em negrito com entrelinha de 0,95, cantos quase retos e o brilho de aurora roxo, rosa e amarelo atrás do produto.

- **Palavras-chave:** confiante, geométrico, acessível
- **Parece com:** concessionária moderna, catálogo de carro elétrico, campanha de varejo de produto industrial
- **Nunca parece com:** luxo escuro de nicho, landing com gradiente em tudo, SaaS de cantos redondos

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o branco do catálogo e o cinza que agrupa linhas de configurador e campos inativos. |
| surface | `--ds-surface` | `#F7F7F7` | o branco do catálogo e o cinza que agrupa linhas de configurador e campos inativos. |
| surface-2 | `--ds-surface-2` | `#F2F2F2` | o fio suave entre linhas. |
| text | `--ds-text` | `#000000` | tinta, logotipo, ícones e contornos. O preto é estrutura, não decoração. |
| text-muted | `--ds-text-muted` | `#666666` | texto de apoio (5,74:1). A marca escala o texto em `#222222`, `#333333` e `#666666`; abaixo disso, só placeholder. |
| accent | `--ds-accent` | `#FFED00` | botão principal, selo "novo", um bloco de destaque por faixa. Sempre com rótulo preto (17,4:1); amarelo com branco é proibido. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#000000` | amarelo não funciona como texto no branco (1,2:1); links usam a tinta preta e se distinguem pelo sublinhado, como na marca. |
| focus | `--ds-focus` | `#000000` | Anel de foco do teclado. |
| line | `--ds-line` | `#F2F2F2` | o fio suave entre linhas. |
| line-strong | `--ds-line-strong` | `#000000` | o fio forte da marca, para contornos de cartão, campo e filtro. |
| success | `--ds-success` | `#64A04C` | o verde da marca, `#8DC572`, mede 2,03:1 no branco; escureci até o primeiro tom que passa de 3:1 (3,15:1). No modo escuro ele volta ao valor original. **danger `#BE6464`**, o vermelho dessaturado da marca. |
| danger | `--ds-danger` | `#BE6464` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#000000` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#337AB7` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#C2185B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8A8A8A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7B3FC4` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | Fundo da página. |
| surface | `--ds-surface` | `#111111` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#1A1A1A` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#B8B8B8` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FFED00` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFED00` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFED00` | Anel de foco do teclado. |
| line | `--ds-line` | `#292929` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8A8A8A` | Bordas de campos e controles. |
| success | `--ds-success` | `#8DC572` | Sucesso. |
| danger | `--ds-danger` | `#D98080` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FFED00` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FFFFFF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#5B9BD5` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#E0559A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#A27BE0` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Sofia Sans Semi Condensed | `clamp(2.5rem, 1.6rem + 3vw, 3.5rem)` | 700 | 0.95 | 0 | none |
| Título de seção (`headline`) | Sofia Sans Semi Condensed | `clamp(1.875rem, 1.4rem + 1.5vw, 2.5rem)` | 700 | 0.95 | 0 | none |
| Título (`title`) | Sofia Sans Semi Condensed | `clamp(1.25rem, 1.15rem + 0.4vw, 1.5rem)` | 700 | 1.05 | 0 | none |
| Corpo (`body`) | Sofia Sans Semi Condensed | `clamp(1rem, 0.95rem + 0.25vw, 1.125rem)` | 400 | 1.5 | 0 | none |
| Corpo pequeno (`body-sm`) | Sofia Sans Semi Condensed | `0.875rem` | 400 | 1.57 | 0 | none |
| Rótulo (`label`) | Sofia Sans Semi Condensed | `0.8125rem` | 700 | 1.3 | 0.02em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `0px`, lg `0px`, pílula `46px`
- **Borda:** `1px`
- **Sombras:** elevada `0 2px 4px rgb(var(--ds-text-rgb) / .1)`; sobreposição `0 12px 32px rgb(var(--ds-text-rgb) / .14)`
- **Seção:** `80px` (no celular `48px`); largura máxima `1440px`; margem lateral `clamp(16px, 3vw, 24px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `15px 24px` | `none` |
| Botão secundário | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-sm)` | `15px 24px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `6px 14px` | `1px solid var(--ds-line-strong)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `8px 0` | `1px solid var(--ds-line)` |

## Faça

- amarelo só no botão principal, no selo "novo" e em um bloco de destaque por faixa; sempre com texto preto.
- títulos em 700 com entrelinha de 0,95; corpo em 400.
- alterne faixas brancas e pretas inteiras; cantos de 2 px nos botões e retos no resto.
- foto de produto de ponta a ponta no cartão, com o texto embaixo.

## Não faça

- segunda cor de acento, amarelo em texto ou em grandes superfícies, branco sobre amarelo.
- aurora fora do hero, sombra em cartões, cartões arredondados, cinza claro como texto no branco.

## Tom de voz

Tom de varejo confiante e próximo: frases de 6 a 14 palavras, diretas, em segunda pessoa, sem exclamação. Título com um benefício concreto; apoio com um número. Números em algarismos com unidade e separador brasileiro ("400 km de autonomia", "a partir de R$ 189.990", "36 parcelas"). CTAs no imperativo, de duas ou três palavras: "Agendar test drive", "Calcular parcela", "Ver modelos".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="renault" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Sofia+Sans+Semi+Condensed:wght@400;600;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=renault&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=renault&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/renault/DESIGN.md (licença MIT). Usado: paleta (amarelo-sol #FFED00 e seu tom pressionado, preto, branco, cinzas de texto e fio, superfícies escuras, semânticos), hierarquia tipográfica (56/40/32 px a 700 com entrelinha 0,95, corpo a 400, botão a 700), raios (2 px em botões, 0 em blocos, pílula em filtros), ritmo de 80 px, alternância branco e preto, gradiente de aurora do hero elétrico

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

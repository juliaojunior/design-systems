# Oura (`oura`)

> Papel creme, serifa fina de alto contraste em títulos enormes e grotesca calma no texto; terra, mostarda e oliva em faixas e dados, azul só no botão.

**Estilo de marca.** Este sistema recria o visual da marca Oura como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Oura) |
| Família | Bem-estar |
| Tags | serifa, claro, saúde, creme, terra |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Itálico |
| Fontes | Newsreader (display; pesos 300; itálico); Hanken Grotesk (body; pesos 400, 600) |

## Caráter

Oura. Diário de campo em papel creme, serifa fina de alto contraste nos títulos, grotesca neutra no texto, tons de terra em faixas e dados e um único azul reservado ao botão principal.

- **Palavras-chave:** calmo, editorial, terroso
- **Parece com:** revista de bem-estar, página de produto de saúde, relatório de sono bem diagramado
- **Nunca parece com:** app de academia neon, painel de dados escuro, página com vidro e gradiente

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F7F1E8` | o papel quente, estado de repouso da marca. Branco como fundo quebra a identidade. |
| surface | `--ds-surface` | `#FFFFFF` | cartões e campos sobre o creme, com fio `#E1DCD3`. |
| surface-2 | `--ds-surface-2` | `#ECECEC` | o cinza do palco de produto, frio e usado pouco. |
| text | `--ds-text` | `#1C1B1A` | tinta de títulos e corpo. 15,3:1 no creme. |
| text-muted | `--ds-text-muted` | `#4A4741` | a pedra, cor que faz a marca parecer ela mesma: texto secundário, links, palavra-marca, botão editorial. 8,2:1 no creme. O cinza `#838280` da referência mede 3,42:1 no creme e fica como borda de campo (`line-strong`). |
| accent | `--ds-accent` | `#2A72DE` | o azul de ação, com rótulo branco a 4,61:1, só no botão principal. A referência proíbe o azul em link, acento ou ícone; por isso `accent-text` é a pedra `#4A4741`, e o foco também. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#4A4741` | Links e destaque em texto. |
| focus | `--ds-focus` | `#4A4741` | Anel de foco do teclado. |
| line | `--ds-line` | `#E1DCD3` | o fio quente de 1 px no creme. |
| line-strong | `--ds-line-strong` | `#838280` | Bordas de campos e controles. |
| success | `--ds-success` | `#5C6F5D` | oliva e o vermelho de erro da referência (3,82:1 no creme). |
| danger | `--ds-danger` | `#E33A22` | oliva e o vermelho de erro da referência (3,82:1 no creme). |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#AF751B` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#5C6F5D` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#6B443D` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#224228` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#684D07` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Newsreader | `clamp(3rem, 1.5rem + 5.6vw, 6.875rem)` | 300 | 1.05 | -0.01em | none |
| Título de seção (`headline`) | Newsreader | `clamp(2.125rem, 1.6rem + 1.9vw, 3.5rem)` | 300 | 1.12 | -0.005em | none |
| Título (`title`) | Hanken Grotesk | `clamp(1.375rem, 1.15rem + 0.8vw, 2rem)` | 400 | 1.25 | -0.01em | none |
| Corpo (`body`) | Hanken Grotesk | `1.125rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Hanken Grotesk | `1rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Hanken Grotesk | `0.75rem` | 600 | 1.2 | 0.08em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `12px`, md `24px`, lg `40px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 14px 34px -14px rgb(57 34 30 / .22)`; sobreposição `0 30px 80px -24px rgb(57 34 30 / .3)`
- **Seção:** `144px` (no celular `88px`); largura máxima `1280px`; margem lateral `clamp(20px, 5vw, 64px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `260ms`, toque `100ms`, revelação `1000ms`, entrada `1250ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 28px` | - |
| Botão secundário | `var(--ds-text-muted)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 28px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 20px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text-muted)` | `var(--ds-radius-pill)` | `6px 14px` | `1px solid var(--ds-line)` |
| Navegação | `var(--ds-background)` | `var(--ds-text-muted)` | - | `14px 0` | `none` |

## Faça

- creme como fundo, branco só em cartão e campo.
- serifa fina grande nos títulos e grotesca em tudo o que se lê.
- terra, mostarda e oliva em faixas, ilustração e gráficos; seções separadas por silêncio.

## Não faça

- azul em link, ícone, acento ou fundo; terra em botão.
- sombra dura, gradiente decorativo, vidro.
- compactar o ritmo vertical; a calma é o produto.

## Tom de voz

Calma, segura e científica sem ser fria: frases curtas no título, completas no corpo, segunda pessoa. Títulos de duas a quatro palavras, às vezes em dois tempos com ponto ("Descanso. Medido."). Números exatos e com fonte ("98 % de precisão", "7 h 42 min de sono", "estudo com 1.200 pessoas"). Sem exclamação, sem promessa médica. Nenhum slogan da marca de referência.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="oura" data-mw-mode="light" data-mw-material="flat" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Newsreader:ital,wght@0,300;1,300&family=Hanken+Grotesk:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=oura&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=oura&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/oura/DESIGN.md (licença MIT). Usado: papéis de cor (creme, branco, cinzas, tinta, pedra, azul de ação, as rampas de mostarda, argila e oliva, vermelho de erro), hierarquia tipográfica com a dupla serifa fina e grotesca, raios, ritmo de seções, sombras quentes, os três mundos de superfície e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

# Claude (`claude`)

> Creme morno, serifa literária de peso 400 e botão coral de 8 px. Janelas de código escuras mostram o produto ao lado do texto.

**Estilo de marca.** Este sistema recria o visual da marca Claude como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Claude) |
| Família | Editorial |
| Tags | serifa, creme, coral, quente, produto |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Source Serif 4 (display; pesos 400); DM Sans (body; pesos 400, 500); JetBrains Mono (mono; pesos 400) |

## Caráter

Claude. Creme morno, serifa literária de peso 400 e coral nas ações, alternando com superfícies escuras que mostram o produto em janelas de código.

- **Palavras-chave:** literário, morno, considerado
- **Parece com:** ensaio de revista bem diagramado, caderno de quem pensa por escrito, documentação que dá vontade de ler
- **Nunca parece com:** painel em azul corporativo, landing com gradiente neon, página de ferramenta fria em cinza e branco

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#faf9f5` | o creme da marca, igual à referência. Nunca branco puro. |
| surface | `--ds-surface` | `#efe9de` | o creme dos cartões de recurso e o creme forte das abas ativas, um passo e dois passos abaixo da tela, sem sombra. |
| surface-2 | `--ds-surface-2` | `#e8e0d2` | o creme dos cartões de recurso e o creme forte das abas ativas, um passo e dois passos abaixo da tela, sem sombra. |
| text | `--ds-text` | `#141413` | tinta quente, 17,5:1 no creme. O corpo corrido da referência (`#3d3d3a`) entra como data-1 nos gráficos. |
| text-muted | `--ds-text-muted` | `#6b6963` | o cinza "muted" da referência (`#6c6a64`) escureceu um ponto (ΔE 0,4) para passar de 4,5:1 no creme de cartão; antes media 4,48:1. |
| accent | `--ds-accent` | `#b26045` | o coral da referência é `#cc785c`, mas o rótulo branco nele mede só 3,27:1. O coral desceu o menor passo de luminosidade em OKLCH (ΔE 8,8) até o branco medir 4,51:1. Esse é o preenchimento do botão, da faixa final e da barra do mês corrente. |
| on-accent | `--ds-on-accent` | `#ffffff` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#a35338` | o coral como texto, link e marcador. O "pressed" da referência (`#a9583e`) passa no creme (4,8:1) e não no cartão (4,19:1); o gêmeo mais escuro mede 4,51:1 nos dois. |
| focus | `--ds-focus` | `#cc785c` | o coral original, intacto, no anel de foco (3,11:1 no creme). |
| line | `--ds-line` | `#e6dfd8` | o fio de 1 px da referência, o mesmo tom do botão desativado. |
| line-strong | `--ds-line-strong` | `#89867d` | o "muted soft" (`#8e8b82`) escureceu ΔE 1,8 para medir 3:1 no cartão; borda de campo. |
| success | `--ds-success` | `#47a25e` | Sucesso. |
| danger | `--ds-danger` | `#c64545` | Erro. |
| warning | `--ds-warning` | `#b87708` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#3d3d3a` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#c37054` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#369584` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#b87829` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#89867d` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#181715` | Fundo da página. |
| surface | `--ds-surface` | `#1f1e1b` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#252320` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#faf9f5` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#a09d96` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#b26045` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#ffffff` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#cc785c` | Links e destaque em texto. |
| focus | `--ds-focus` | `#cc785c` | Anel de foco do teclado. |
| line | `--ds-line` | `#33312d` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6c6a64` | Bordas de campos e controles. |
| success | `--ds-success` | `#5db872` | Sucesso. |
| danger | `--ds-danger` | `#c64545` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#e8e0d2` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#cc785c` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#5db8a6` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#e8a55a` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#a09d96` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Source Serif 4 | `clamp(2.5rem, 1.3rem + 3.8vw, 4rem)` | 400 | 1.05 | -0.024em | none |
| Título de seção (`headline`) | Source Serif 4 | `clamp(2rem, 1.45rem + 1.8vw, 3rem)` | 400 | 1.1 | -0.02em | none |
| Título (`title`) | DM Sans | `clamp(1.125rem, 1.05rem + 0.3vw, 1.375rem)` | 500 | 1.3 | 0 | none |
| Corpo (`body`) | DM Sans | `clamp(1rem, 0.97rem + 0.15vw, 1.0625rem)` | 400 | 1.55 | normal | none |
| Corpo pequeno (`body-sm`) | DM Sans | `0.875rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | DM Sans | `0.75rem` | 500 | 1.4 | 0.125em | uppercase |
| Mono (`mono`) | JetBrains Mono | `0.875rem` | 400 | 1.6 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `12px`, lg `16px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 3px rgb(var(--ds-text-rgb) / .08)`; sobreposição `0 24px 64px -24px rgb(var(--ds-text-rgb) / .28)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `12px 20px` | - |
| Botão secundário | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 20px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `none` |

## Faça

- ancore toda página no creme; branco puro tira a marca do lugar.
- serifa 400 com tracking negativo em todo título de destaque; sans só do título de cartão para baixo.
- alterne creme, cartão creme e superfície escura entre seções; não repita a mesma superfície em duas faixas seguidas.
- mostre o produto em janela de código ou cartão escuro em vez de ilustrar código.

## Não faça

- coral espalhado; é raro em elementos e generoso só na faixa final.
- azul ou ciano como acento, cinza frio na tela, serifa em negrito.
- uma quarta superfície (cartão roxo, seção verde).

## Tom de voz

Frases completas e calmas, de tamanho variado, em registro de ensaio: segunda pessoa sem intimidade forçada, nenhuma exclamação. O texto explica antes de vender e admite limites. Números por extenso até dez em prosa ("três equipes", "dez minutos") e em algarismos com unidade nos dados ("R$ 84.210", "18%"). Chamadas na primeira pessoa do usuário: "Quero experimentar", "Ver como funciona", "Falar com a equipe".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="claude" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@400&family=DM+Sans:wght@400;500&family=JetBrains+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=claude&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=claude&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/claude/DESIGN.md (licença MIT). Usado: papéis de cor (creme, tinta quente, coral, cremes de cartão e as superfícies escuras), hierarquia tipográfica, escala de raios, espaçamento, elevação e anatomia dos componentes; a janela de código escura do motivo

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

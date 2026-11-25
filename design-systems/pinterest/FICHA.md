# Pinterest (`pinterest`)

> Branco e creme morno, vermelho só nas ações e um mural de fotos em colunas desencontradas; sans redonda de tracking apertado e tudo em cantos de 16 px.

**Estilo de marca.** Este sistema recria o visual da marca Pinterest como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Pinterest) |
| Família | Minimalista |
| Tags | sans, claro, imagem, vermelho, mural |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Plus Jakarta Sans (display; pesos 400, 600, 700) |

## Caráter

Pinterest. Descoberta pela imagem em branco e creme morno, um único vermelho nas ações, sans redonda com tracking negativo nos títulos e tudo arredondado em 16 px, sobre um mural de fotos em colunas.

- **Palavras-chave:** inspirador, amigável, visual
- **Parece com:** mural de ideias, catálogo de receitas e decoração, página de criadores
- **Nunca parece com:** painel escuro, página de canto reto, site com sombras e gradientes

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o branco do topo, dos modais e dos cartões de destaque. |
| surface | `--ds-surface` | `#F6F6F3` | o creme morno de cartões, pins, chips e busca. |
| surface-2 | `--ds-surface-2` | `#E5E5E0` | o cinza-creme do botão secundário, um degrau mais fundo. |
| text | `--ds-text` | `#000000` | títulos, botões e navegação em preto. 21:1 no branco, 19,4:1 no creme. |
| text-muted | `--ds-text-muted` | `#62625B` | metadados, links do rodapé, legendas. 5,7:1 no creme. |
| accent | `--ds-accent` | `#E60023` | o vermelho, preciso, nunca trocado por outro. Rótulo branco a 4,78:1. Como texto, o vermelho mede 4,42:1 no creme e fica abaixo do limite; o sistema usa o tom pressionado da própria referência, `#CC001F`, como `accent-text` (5,41:1 no creme). |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#CC001F` | Links e destaque em texto. |
| focus | `--ds-focus` | `#435EE5` | o azul do anel de foco duplo da marca (anel azul por fora, branco por dentro). |
| line | `--ds-line` | `#DADAD3` | o fio de divisor e a borda de campo da referência (3,2:1 no branco). |
| line-strong | `--ds-line-strong` | `#91918C` | o fio de divisor e a borda de campo da referência (3,2:1 no branco). |
| success | `--ds-success` | `#103C25` | os semânticos da referência. |
| danger | `--ds-danger` | `#9E0A0A` | os semânticos da referência. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#000000` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E60023` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#435EE5` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#103C25` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7E238B` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Plus Jakarta Sans | `clamp(2.5rem, 1.4rem + 4vw, 4.375rem)` | 600 | 1.1 | -0.017em | none |
| Título de seção (`headline`) | Plus Jakarta Sans | `clamp(1.75rem, 1.3rem + 1.6vw, 2.75rem)` | 700 | 1.15 | -0.025em | none |
| Título (`title`) | Plus Jakarta Sans | `clamp(1.125rem, 1rem + 0.45vw, 1.375rem)` | 600 | 1.25 | 0 | none |
| Corpo (`body`) | Plus Jakarta Sans | `1rem` | 400 | 1.4 | normal | none |
| Corpo pequeno (`body-sm`) | Plus Jakarta Sans | `0.875rem` | 400 | 1.4 | normal | none |
| Rótulo (`label`) | Plus Jakarta Sans | `0.75rem` | 700 | 1.5 | 0 | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `16px`, lg `32px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 0 16px rgb(var(--ds-text-rgb) / .16)`
- **Seção:** `64px` (no celular `32px`); largura máxima `1280px`; margem lateral `clamp(16px, 3vw, 48px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.2,.8,.2,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `12px 18px` | - |
| Botão secundário | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 18px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `11px 15px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `8px 16px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `none` |

## Faça

- vermelho só no botão principal e na aba ativa.
- 16 px em tudo, 32 px no que é grande, pílula no que é redondo.
- foto sem moldura, na proporção dela, em colunas com 8 px de vão.

## Não faça

- sombra em cartão, gradiente, canto reto, um terceiro raio no meio.
- trocar o vermelho por outro tom; colorir títulos para criar hierarquia.

## Tom de voz

Inspirador e prático, segunda pessoa: "Encontre ideias para o jantar", "Salve o que você ama", "Monte sua coleção". Frases curtas em sentença comum, sem ponto no título. Números leves e concretos ("120 ideias", "20 min", "5 ingredientes"). Pílulas de tema com duas ou três palavras ("Vermelho cereja", "Sala clara"). Nenhum slogan da marca de referência.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="pinterest" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=pinterest&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=pinterest&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/pinterest/DESIGN.md (licença MIT). Usado: papéis de cor (branco, cremes mornos, tintas, fios, o vermelho e seu tom pressionado, azul de foco, roxos e verde editoriais, vermelho de erro), hierarquia tipográfica e tracking, os três raios, espaçamento, o mural de colunas e a anatomia dos componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

# Sanity (`sanity`)

> Preto quase absoluto, cinzas neutros e títulos gigantes em peso 400 com tracking muito apertado. Rótulos em mono maiúscula e um coral só para a ação.

**Estilo de marca.** Este sistema recria o visual da marca Sanity como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Sanity) |
| Família | Produto escuro |
| Tags | sans, escuro, mono, coral, desenvolvedor |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Space Grotesk (display; pesos 400, 500); IBM Plex Mono (mono; pesos 400, 500) |

## Caráter

Sanity. Sala de controle noturna para conteúdo estruturado. Preto #0B0B0B, cinzas sem tom, títulos enormes em peso 400 com tracking muito negativo, rótulos técnicos em mono maiúscula e um único coral #F36458 para a ação principal.

- **Palavras-chave:** preciso, técnico, editorial
- **Parece com:** plataforma de conteúdo para desenvolvedores, API de dados, ferramenta de engenharia com voz de revista
- **Nunca parece com:** 

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0B0B0B` | o estado natural da marca, não um "modo escuro". **surface `#212121`** (cartões, campos de busca, botão secundário) e **surface-2 `#353535`** (destaque e fios visíveis). A elevação é de cor, nunca de sombra. |
| surface | `--ds-surface` | `#212121` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#353535` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#B9B9B9` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#F36458` | o coral do CTA. A referência põe rótulo branco nele, mas branco sobre `#F36458` mede 3,1:1; o coral ficou intacto e o rótulo passou para o preto da marca `#0B0B0B` (6,35:1). Como texto, o coral passa sozinho: **accent-text** é o mesmo `#F36458` (6,35:1 no fundo, 5,19:1 no cartão). |
| on-accent | `--ds-on-accent` | `#0B0B0B` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#F36458` | Links e destaque em texto. |
| focus | `--ds-focus` | `#0052EF` | o azul elétrico da referência, a cor de ativação de tudo (3,24:1 no fundo). |
| line | `--ds-line` | `#353535` | borda de cartão e divisores. |
| line-strong | `--ds-line-strong` | `#797979` | Bordas de campos e controles. |
| success | `--ds-success` | `#19D600` | Sucesso. |
| danger | `--ds-danger` | `#DD0000` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#55BEFF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#19D600` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#F36458` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F500FF` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#B9B9B9` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Space Grotesk | `clamp(2.75rem, 1.1rem + 6.4vw, 7rem)` | 400 | 1 | -0.04em | none |
| Título de seção (`headline`) | Space Grotesk | `clamp(2.25rem, 1.6rem + 2.4vw, 3rem)` | 400 | 1.08 | -0.035em | none |
| Título (`title`) | Space Grotesk | `clamp(1.25rem, 1.1rem + 0.6vw, 1.5rem)` | 500 | 1.24 | -0.01em | none |
| Corpo (`body`) | Space Grotesk | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Space Grotesk | `0.9375rem` | 400 | 1.5 | -0.01em | none |
| Rótulo (`label`) | IBM Plex Mono | `0.75rem` | 500 | 1.3 | 0.02em | uppercase |
| Mono (`mono`) | IBM Plex Mono | `0.9375rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `3px`, md `6px`, lg `12px`, pílula `99999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px var(--ds-surface-2)`; sobreposição `0 0 0 1px var(--ds-surface-2), 0 28px 64px -20px rgb(0 0 0 / .8)`
- **Seção:** `120px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 3vw, 32px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `150ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `10px 18px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text-muted)` | `var(--ds-radius-pill)` | `10px 16px` | `1px solid var(--ds-surface)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-pill)` | `5px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .86)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-surface)` |

## Faça

- mantenha os cinzas acromáticos; nada de cinza azulado ou amarelado.
- título grande sempre em peso 400 com tracking de -0,03 a -0,04 em e entrelinha entre 1,0 e 1,24.
- rótulos e metadados em mono maiúscula; o coral só na ação principal.

## Não faça

- sombras deslocadas, peso 700, raio entre 13 px e pílula, coral e azul no mesmo elemento.
- superfícies grandes em verde, azul ou magenta; eles são sinais pequenos.

## Tom de voz

Seco e preciso, com autoridade editorial: frases curtas, voz ativa, terceira pessoa ou imperativo. Termos técnicos usados sem pedir desculpa e explicados uma vez. Números em algarismos, unidades técnicas abreviadas ("120 ms", "10 mil documentos", "3 APIs"). CTAs diretos: "Começar", "Ver a documentação", "Falar com vendas".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="sanity" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500&family=IBM+Plex+Mono:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=sanity&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=sanity&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/sanity/DESIGN.md (licença MIT). Usado: papéis de cor, escala de cinzas acromática, hierarquia tipográfica (tamanhos, pesos, entrelinhas e tracking), raios, espaçamento, elevação por cor e anatomia dos componentes; os sinais de cor do motivo

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

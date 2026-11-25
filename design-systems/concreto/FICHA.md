# Concreto (`concreto`)

> Brutalismo paulista. Concreto aparente, estrutura à mostra e zarcão, para quem vende pela solidez.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Brutalista |
| Tags | brutalista, arquitetura, estêncil, cinza, condensada |
| Modos | padrão claro; alternativo escuro |
| Material | Brutalista: bordas grossas, sombra dura deslocada, nada de desfoque |
| Movimento | Parado |
| Destaque nos títulos | Marca-texto |
| Fontes | Big Shoulders Stencil Display (display; pesos 800); Work Sans (body; pesos 400, 600); Martian Mono (mono; pesos 400) |

## Caráter

Concreto. Brutalismo paulista como interface. Concreto aparente com marca de fôrma, estrutura à mostra, letreiro em estêncil e o zarcão das vigas como única cor. Para arquitetura, construção, design, cultura urbana e marcas que vendem pela solidez.

- **Palavras-chave:** estrutural, honesto, monumental
- **Parece com:** catálogo de escritório de arquitetura, programação de centro cultural num galpão, ficha técnica de obra, revista de urbanismo
- **Nunca parece com:** canteiro com fita zebrada, "industrial chique" de tijolinho e lâmpada de filamento, template corporativo cinza

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#C9C6BF` | concreto aparente, um cinza quente médio. É a assinatura: nenhum outro sistema da biblioteca tem fundo cinza médio. |
| surface | `--ds-surface` | `#D7D4CE` | concreto lixado, para cartões e campos de leitura longa. **surface-2 `#B8B5AE`**: concreto à sombra, para faixas alternadas e o rodapé de tabela. |
| surface-2 | `--ds-surface-2` | `#B8B5AE` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#141414` | grafite. 10,8:1 no concreto e 12,5:1 no lixado. |
| text-muted | `--ds-text-muted` | `#3A3835` | cimento molhado. 6,9:1. O secundário aqui é escuro, porque o fundo já é médio. |
| accent | `--ds-accent` | `#E05A1F` | zarcão. Botão principal, tarja de destaque, barra do plano recomendado, rota no mapa. **O rótulo sobre ele é grafite** (5,0:1); branco daria 3,7:1 e não passa. |
| on-accent | `--ds-on-accent` | `#141414` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#7A2808` | ferrugem, o zarcão oxidado, para links e números em destaque (5,8:1 no concreto). |
| focus | `--ds-focus` | `#141414` | anel grafite de 3 px com afastamento de 3 px (10,8:1). |
| line | `--ds-line` | `#ABA8A1` | junta de fôrma, decorativa. **line-strong `#55524C`**: bordas de controle (4,6:1). Bordas estruturais de cartão e botão usam o próprio grafite, 2 px. |
| line-strong | `--ds-line-strong` | `#55524C` | Bordas de campos e controles. |
| success | `--ds-success` | `#2F6B3A` | Sucesso. |
| danger | `--ds-danger` | `#A3150B` | Erro. |
| warning | `--ds-warning` | `#986206` | Atenção. |
| info | `--ds-info` | `#196dcc` | Informação. |
| data-1 | `--ds-data-1` | `#141414` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#B23A0E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#1F5FA8` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#2F6B3A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7F5E00` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#1B1A18` | Fundo da página. |
| surface | `--ds-surface` | `#252422` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#302E2B` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#E8E5DF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#ABA7A0` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#F0662A` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#141414` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FF8A55` | Links e destaque em texto. |
| focus | `--ds-focus` | `#E8E5DF` | Anel de foco do teclado. |
| line | `--ds-line` | `#3A3835` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7A766F` | Bordas de campos e controles. |
| success | `--ds-success` | `#7FB27A` | Sucesso. |
| danger | `--ds-danger` | `#FF6A5C` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#E8E5DF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#F0662A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#6FA0E0` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7FB27A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#D9B23A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Big Shoulders Stencil Display | `clamp(3.25rem, 1.2rem + 8.4vw, 9.5rem)` | 800 | 0.86 | 0.005em | uppercase |
| Título de seção (`headline`) | Big Shoulders Stencil Display | `clamp(2.25rem, 1.35rem + 3.6vw, 4.75rem)` | 800 | 0.92 | 0.01em | uppercase |
| Título (`title`) | Work Sans | `clamp(1.2rem, 1.06rem + 0.6vw, 1.55rem)` | 600 | 1.2 | -0.01em | none |
| Corpo (`body`) | Work Sans | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Work Sans | `0.9375rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Martian Mono | `0.6875rem` | 400 | 1.4 | 0.06em | uppercase |
| Mono (`mono`) | Martian Mono | `0.75rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `0px`
- **Borda:** `2px`
- **Sombras:** elevada `0 14px 0 -2px rgb(0 0 0 / .3)`; sobreposição `0 24px 0 -4px rgb(0 0 0 / .38)`
- **Seção:** `120px` (no celular `64px`); largura máxima `1320px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.2,.9,.1,1)`; entrada e saída `cubic-bezier(.7,0,.2,1)`
- **Durações:** hover `120ms`, toque `100ms`, revelação `600ms`, entrada `800ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `18px 28px` | `2px solid var(--ds-text)` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `18px 28px` | `2px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `2px solid var(--ds-text)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `2px solid var(--ds-text)` |
| Selo | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-pill)` | `5px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `16px 0` | `2px solid var(--ds-text)` |

## Faça

- deixe a grade aparecer e respeite-a sem exceção.
- use fotos de arquitetura, material e obra em preto e branco ou dessaturadas, com sombra dura.
- use o zarcão em blocos inteiros (botão, tarja, viga), nunca em detalhe miúdo.

## Não faça

- cantos arredondados, sombra difusa, vidro, gradiente, ícone colorido.
- zarcão como cor de texto; texto branco no zarcão.
- fita zebrada, capacete, cone ou qualquer clichê de canteiro.

## Tom de voz

Direta, técnica e curta, como prancha de projeto. Verbos no imperativo, sem adjetivo de propaganda, sem exclamação. Exemplos de CTA: "Agendar visita à obra", "Ver o projeto completo", "Baixar a ficha técnica".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="concreto" data-mw-mode="light" data-mw-material="brutal" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Big+Shoulders+Stencil+Display:wght@800&family=Work+Sans:wght@400;600&family=Martian+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=concreto&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=concreto&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

# Ensaio (`ensaio`)

> Página de livro de ensaios, uma serifa só, capitular e notas na margem; leitura longa e sem pressa.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Editorial |
| Tags | serifa, livro, leitura-longa, verde, claro, escuro |
| Modos | padrão claro; alternativo escuro |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Itálico |
| Fontes | Newsreader (display; pesos 400, 500, 600; itálico) |

## Caráter

Ensaio. Página de livro de ensaios. Uma única família serifada do título à nota de rodapé, capitular e notas na margem, verde de capa de livro na ação; leitura longa e sem pressa para mentorias, escritores, cursos de humanidades e cartas de vendas.

- **Palavras-chave:** literário, paciente, íntimo
- **Parece com:** livro de ensaios de editora independente, carta longa de um autor, revista literária
- **Nunca parece com:** página de vendas agitada, painel de tecnologia, jornal. Também não é o Papel & Tinta: aqui não há sans, não há vermelho, o corpo é serifado e a composição é de livro (coluna e margem), não de revista

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F7F4ED` | papel de livro, levemente amarelado e frio o bastante para não parecer creme de revista. |
| surface | `--ds-surface` | `#EEEAE1` | notas, quadros e citações em destaque. |
| surface-2 | `--ds-surface-2` | `#E4DFD3` | notas, quadros e citações em destaque. |
| text | `--ds-text` | `#1D1B18` | 15,6:1. **text-muted `#5A554D`**: notas na margem, legendas e cólofon, 6,7:1. |
| text-muted | `--ds-text-muted` | `#5A554D` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#2F5B4F` | verde de capa de livro em tecido. Botão com rótulo cor de papel (7,0:1), link, capitular, número de nota e foco, tudo na mesma cor. |
| on-accent | `--ds-on-accent` | `#F7F4ED` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#2F5B4F` | Links e destaque em texto. |
| focus | `--ds-focus` | `#2F5B4F` | Anel de foco do teclado. |
| line | `--ds-line` | `#D9D3C6` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#847D70` | Bordas de campos e controles. |
| success | `--ds-success` | `#3C6E2E` | Sucesso. |
| danger | `--ds-danger` | `#A8322A` | Erro. |
| warning | `--ds-warning` | `#ba7908` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#2F5B4F` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#B4532F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#8F721A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#3F5F8F` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7A4A6A` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#1A1917` | Fundo da página. |
| surface | `--ds-surface` | `#23221F` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#2D2B28` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#E9E4D8` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A9A396` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#356A5B` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#F7F4ED` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#8CC2AE` | Links e destaque em texto. |
| focus | `--ds-focus` | `#8CC2AE` | Anel de foco do teclado. |
| line | `--ds-line` | `#34322E` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#757064` | Bordas de campos e controles. |
| success | `--ds-success` | `#8DBF74` | Sucesso. |
| danger | `--ds-danger` | `#E8796B` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#7FB8A3` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E08A63` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#D4B154` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8AA6D6` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C792B4` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Newsreader | `clamp(2.75rem, 1.5rem + 5vw, 6rem)` | 500 | 1 | -0.025em | none |
| Título de seção (`headline`) | Newsreader | `clamp(2rem, 1.4rem + 2.4vw, 3.25rem)` | 500 | 1.08 | -0.018em | none |
| Título (`title`) | Newsreader | `clamp(1.25rem, 1.12rem + 0.5vw, 1.5rem)` | 600 | 1.25 | -0.008em | none |
| Corpo (`body`) | Newsreader | `clamp(1.0625rem, 1rem + 0.3vw, 1.25rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | Newsreader | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Newsreader | `0.75rem` | 600 | 1.3 | 0.14em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `4px`, lg `6px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 18px 40px -22px rgb(24 20 14 / .22)`; sobreposição `0 30px 70px -24px rgb(24 20 14 / .30)`
- **Seção:** `120px` (no celular `72px`); largura máxima `1100px`; margem lateral `clamp(20px, 6vw, 72px)`; vão entre cartões `28px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `240ms`, toque `100ms`, revelação `950ms`, entrada `1200ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `14px 26px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-md)` | `13px 25px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `28px 30px 28px 34px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 15px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `3px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `18px 0` | `1px solid var(--ds-line)` |

## Faça

- escreva parágrafos inteiros e dê espaço a eles; use a margem para o que é paralelo.
- numere figuras e notas; feche seções com * * *.
- mantenha o verde para agir, marcar e numerar.

## Não faça

- misturar uma sans; caixa alta inteira em botão; mais de uma capitular por seção.
- cartões em grade de três com ícones; sombras; contadores piscando.

## Tom de voz

Primeira pessoa, frases completas, ritmo de ensaio: uma ideia por parágrafo e uma pergunta de vez em quando. Sem exclamação, sem caixa alta para gritar. CTAs: "Começar a leitura", "Quero receber o próximo ensaio", "Entrar para a turma de leitura".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="ensaio" data-mw-mode="light" data-mw-material="paper" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Newsreader:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=ensaio&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=ensaio&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

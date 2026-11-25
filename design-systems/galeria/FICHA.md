# Galeria (`galeria`)

> Parede branca, a obra fala sozinha e um único sinal em azul-cobalto.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Minimalista |
| Tags | serifa, branco, espaço, cobalto, claro, escuro |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Parado |
| Destaque nos títulos | Itálico |
| Fontes | Instrument Serif (display; pesos 400; itálico); Instrument Sans (body; pesos 400, 500) |

## Caráter

Galeria. Parede branca de galeria. Muito espaço, uma serifa fina e alta nos títulos, a obra falando sozinha e um único sinal em azul-cobalto; para portfólios, arquitetura, design de produto e lançamentos de autor.

- **Palavras-chave:** silêncio, precisão, curadoria
- **Parece com:** site de galeria de arte contemporânea, portfólio de arquitetura, lançamento de coleção de design
- **Nunca parece com:** página de oferta apertada, jornal, painel de dados. Sem creme e sem papel: aqui a parede é branca

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | a parede branca. Branco puro de propósito: qualquer tom de creme ou cinza faria a parede competir com a obra. |
| surface | `--ds-surface` | `#F5F5F3` | o plinto, para cartões e formulários. **surface-2 `#EBEBE8`**: selos e áreas de apoio. |
| surface-2 | `--ds-surface-2` | `#EBEBE8` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0B0B0B` | 19,7:1. **text-muted `#5E5E5A`**: etiquetas de obra e metadados, 6,5:1 na parede e 6,0:1 no plinto. |
| text-muted | `--ds-text-muted` | `#5E5E5A` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#2340D9` | azul-cobalto. Botão com rótulo branco (7,5:1), link e foco na mesma cor. Um elemento cobalto preenchido por tela. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#2340D9` | Links e destaque em texto. |
| focus | `--ds-focus` | `#2340D9` | Anel de foco do teclado. |
| line | `--ds-line` | `#E5E5E1` | fio quase invisível, só para separar a navegação. **line-strong `#858580`**: borda de campo, 3,7:1. |
| line-strong | `--ds-line-strong` | `#858580` | Bordas de campos e controles. |
| success | `--ds-success` | `#0F7A4C` | Sucesso. |
| danger | `--ds-danger` | `#C8261B` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#2340D9` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D2381F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#A06F00` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#0F7A5C` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#5A5A56` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0E0E0F` | Fundo da página. |
| surface | `--ds-surface` | `#18181A` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#222225` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F2F2EF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A3A39E` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#3552F0` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#8FA2FF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#8FA2FF` | Anel de foco do teclado. |
| line | `--ds-line` | `#2A2A2D` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#77777A` | Bordas de campos e controles. |
| success | `--ds-success` | `#3FC28A` | Sucesso. |
| danger | `--ds-danger` | `#FF6B5C` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#7D93FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FF7A5C` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#E0B23A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#3FC29A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#B5B5B0` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Instrument Serif | `clamp(3.25rem, 1.1rem + 8.2vw, 9rem)` | 400 | 0.92 | -0.02em | none |
| Título de seção (`headline`) | Instrument Serif | `clamp(2.25rem, 1.5rem + 3vw, 4.25rem)` | 400 | 1 | -0.015em | none |
| Título (`title`) | Instrument Sans | `clamp(1.0625rem, 1rem + 0.3vw, 1.25rem)` | 500 | 1.35 | -0.005em | none |
| Corpo (`body`) | Instrument Sans | `clamp(1rem, 0.97rem + 0.15vw, 1.0625rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Instrument Sans | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Instrument Sans | `0.75rem` | 500 | 1.35 | 0.08em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 24px 60px -30px rgb(0 0 0 / .18)`; sobreposição `0 40px 100px -30px rgb(0 0 0 / .28)`
- **Seção:** `160px` (no celular `88px`); largura máxima `1320px`; margem lateral `clamp(20px, 6vw, 96px)`; vão entre cartões `40px`
- **Curvas:** saída `cubic-bezier(.25,1,.5,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `300ms`, toque `100ms`, revelação `1000ms`, entrada `1250ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 27px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `22px 0` | `1px solid var(--ds-line)` |

## Faça

- deixe metade da tela vazia; uma obra por vez.
- escreva a etiqueta de cada imagem (autor, título, ano, técnica).
- use o cobalto só para agir e para marcar o escolhido.

## Não faça

- moldura, sombra ou borda em imagem; caixa cinza em volta de mídia.
- dois botões cobalto na mesma tela, cobalto em título, gradiente.
- texto corrido longo; aqui se lê a obra.

## Tom de voz

Frases curtas e afirmativas, tom de texto de parede: o que é, de onde vem, por que importa. Sem exclamação. CTAs: "Ver a coleção", "Agendar uma visita", "Reservar a peça".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="galeria" data-mw-mode="light" data-mw-material="flat" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Instrument+Serif:ital,wght@0,400;1,400&family=Instrument+Sans:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=galeria&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=galeria&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

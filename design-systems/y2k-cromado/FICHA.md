# Y2K Cromado (`y2k-cromado`)

> Cromo líquido da virada do milênio, esferas de metal e brilho holográfico. Clima de vitrine de lançamento.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Retrô |
| Tags | cromo, holográfico, vidro-líquido, bolhas, claro, escuro |
| Modos | padrão claro; alternativo escuro |
| Material | Vidro líquido: desfoque, brilho no topo e borda que dobra a luz |
| Movimento | Elástico |
| Destaque nos títulos | Marca-texto |
| Fontes | Unbounded (display; pesos 500, 800); Manrope (body; pesos 400, 600) |

## Caráter

Y2K Cromado. Cromo líquido da virada do milênio. Prata polida, esferas de cromo, aro holográfico no vidro e letra larga. Para moda, música, beleza, tecnologia de consumo e lançamentos com brilho.

- **Palavras-chave:** brilhante, otimista, futurista, de lançamento
- **Parece com:** lançamento de coleção de moda, single de música pop, linha de cosméticos, fone de ouvido novo
- **Nunca parece com:** cyberpunk escuro com neon, cópia de sistema operacional da época, glitter cafona

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#E9ECF2` | prata clara, um cinza frio que deixa o cromo brilhar. |
| surface | `--ds-surface` | `rgb(255 255 255 / 0.62)` | o vidro líquido (62 % de branco sobre o que estiver atrás). **surface-2 `rgb(255 255 255 / .82)`**: vidro denso para campos e menus. |
| surface-2 | `--ds-surface-2` | `rgb(255 255 255 / 0.82)` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0B0D14` | preto azulado, 16,4:1 no fundo e 18,2:1 no vidro. |
| text-muted | `--ds-text-muted` | `#4A5063` | grafite para apoio; só sobre vidro de pelo menos 62 %. |
| accent | `--ds-accent` | `#2A2E3A` | grafite polido, o botão principal, como uma pílula de metal escuro. Rótulo branco a 13,6:1; como texto e link, a mesma cor (11,5:1 na prata), sempre sublinhado. A cor do sistema não é um matiz: é o cromo das formas e o holográfico das bordas. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#2A2E3A` | Links e destaque em texto. |
| focus | `--ds-focus` | `#1F5FE8` | Anel de foco do teclado. |
| line | `--ds-line` | `rgb(11 13 20 / 0.12)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7A8296` | Bordas de campos e controles. |
| success | `--ds-success` | `#12884A` | Sucesso. |
| danger | `--ds-danger` | `#D3203A` | Erro. |
| warning | `--ds-warning` | `#ba7908` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#1F5FE8` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#C0189E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#0A8798` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#3E8A12` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#D2500F` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#07080C` | Fundo da página. |
| surface | `--ds-surface` | `rgb(24 26 36 / 0.62)` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `rgb(36 39 52 / 0.72)` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#EEF1F7` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A3AABB` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#D7DBE4` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#07080C` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#D7DBE4` | Links e destaque em texto. |
| focus | `--ds-focus` | `#6EA8FF` | Anel de foco do teclado. |
| line | `--ds-line` | `rgb(255 255 255 / 0.1)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6E7486` | Bordas de campos e controles. |
| success | `--ds-success` | `#5BD98A` | Sucesso. |
| danger | `--ds-danger` | `#FF6B7D` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#5B9BFF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E15CF0` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#3FD6E8` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#A6E35A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FF9A4D` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Unbounded | `clamp(2.6rem, 1.2rem + 5.6vw, 6.25rem)` | 800 | 0.98 | -0.035em | none |
| Título de seção (`headline`) | Unbounded | `clamp(1.9rem, 1.2rem + 2.6vw, 3.25rem)` | 800 | 1.04 | -0.03em | none |
| Título (`title`) | Unbounded | `clamp(1.15rem, 1.02rem + 0.5vw, 1.45rem)` | 500 | 1.22 | -0.01em | none |
| Corpo (`body`) | Manrope | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Manrope | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Unbounded | `0.6875rem` | 500 | 1.3 | 0.14em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `14px`, md `24px`, lg `36px`, pílula `999px`
- **Borda:** `1.5px`
- **Sombras:** elevada `0 28px 64px -24px rgb(40 46 66 / .42), inset 0 1px 0 rgb(250 250 252 / .6)`; sobreposição `0 40px 90px -28px rgb(6 8 14 / .45)`
- **Seção:** `128px` (no celular `76px`); largura máxima `1200px`; margem lateral `clamp(16px, 4.5vw, 56px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `220ms`, toque `100ms`, revelação `800ms`, entrada `1100ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `16px 30px` | `inset 0 1px 0 rgb(250 250 252 / .45), inset 0 -2px 0 rgb(0 0 0 / .25), 0 10px 24px -10px rgb(var(--ds-accent-rgb) / .6)` |
| Botão secundário | `rgb(var(--ds-surface-rgb) / .7)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `15px 28px` | `1.5px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `1px solid rgb(250 250 252 / .55)` |
| Campo | `rgb(var(--ds-surface-rgb) / .74)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 18px` | `1.5px solid var(--ds-line-strong)` |
| Selo | `rgb(var(--ds-data-2-rgb) / .14)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 14px` | - |
| Navegação | `rgb(var(--ds-surface-rgb) / .58)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `10px 22px` | `1px solid rgb(250 250 252 / .55)` |

## Faça

- vidro sempre sobre algo que entorte; cromo nas formas e no destaque; texto sólido.
- renderização 3D de cromo, vidro e plástico translúcido, em fundo prata ou preto.

## Não faça

- cromo ou holográfico em parágrafo, botão ou rótulo; texto de `text-muted` sobre vidro abaixo de 62 %.
- mais de três painéis com desfoque visíveis ao mesmo tempo, animar o desfoque na rolagem.
- imitar a interface de um sistema operacional ou aparelho da época.

## Tom de voz

Otimista e curta, com energia de lançamento; frases de cartaz, sem jargão técnico. Exemplos de CTA: "Quero o meu primeiro", "Entrar na pré-venda", "Ouvir agora".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="y2k-cromado" data-mw-mode="light" data-mw-material="liquid-glass" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Unbounded:wght@500;800&family=Manrope:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=y2k-cromado&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=y2k-cromado&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

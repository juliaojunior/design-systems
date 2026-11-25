# Cru (`cru`)

> A web antes do CSS, com serifa de livro, links azuis sublinhados e fios pretos. Honestidade como estética.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Brutalista |
| Tags | web-crua, serifa, monocromático, links, claro, escuro |
| Modos | padrão claro; alternativo escuro |
| Material | Brutalista: bordas grossas, sombra dura deslocada, nada de desfoque |
| Movimento | Parado |
| Destaque nos títulos | Itálico |
| Fontes | Libre Baskerville (display; pesos 400, 700; itálico); Courier Prime (mono; pesos 400) |

## Caráter

Cru. A web antes do CSS. Serifa de livro, links azuis sublinhados, fios pretos de 1 px e nenhum enfeite. Para manifestos, estúdios, artistas, escritores e marcas que querem parecer honestas.

- **Palavras-chave:** honesto, direto, textual, sem enfeite
- **Parece com:** manifesto de estúdio de arquitetura, site de artista, editora independente, portfólio de escritor, página de produto que confia no argumento
- **Nunca parece com:** página quebrada sem cuidado, terminal de computador, neobrutalismo colorido com sombra dura

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o branco do navegador. Cartões não mudam de cor: são delimitados por fio. **surface-2 `#EFEFEF`**: o cinza de `<code>`, `<kbd>` e de uma tabela zebrada. |
| surface | `--ds-surface` | `#FFFFFF` | o branco do navegador. Cartões não mudam de cor: são delimitados por fio. **surface-2 `#EFEFEF`**: o cinza de `<code>`, `<kbd>` e de uma tabela zebrada. |
| surface-2 | `--ds-surface-2` | `#EFEFEF` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#000000` | preto, 21:1. |
| text-muted | `--ds-text-muted` | `#555555` | cinza para legendas e metadados, 7,5:1. |
| accent | `--ds-accent` | `#0000EE` | o azul de link, 9,4:1. Links, o botão principal e as séries principais. O rótulo branco sobre ele mede 9,4:1. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0000EE` | Links e destaque em texto. |
| focus | `--ds-focus` | `#000000` | anel preto de 2 px, como o contorno de foco do navegador. |
| line | `--ds-line` | `#000000` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#000000` | todos os fios são pretos e de 1 px. |
| success | `--ds-success` | `#008000` | Sucesso. |
| danger | `--ds-danger` | `#EE0000` | Erro. |
| warning | `--ds-warning` | `#ce8509` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0000EE` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#EE0000` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#008000` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#B000B0` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#CC6600` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#121212` | Fundo da página. |
| surface | `--ds-surface` | `#121212` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#2B2B2B` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#E8E8E8` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A8A8A8` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#9E9EFF` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#9E9EFF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFFFFF` | Anel de foco do teclado. |
| line | `--ds-line` | `#E8E8E8` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#E8E8E8` | Bordas de campos e controles. |
| success | `--ds-success` | `#4CC24C` | Sucesso. |
| danger | `--ds-danger` | `#FF6B6B` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#9E9EFF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FF6B6B` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#4CC24C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#E77FE7` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FFA94D` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Libre Baskerville | `clamp(2.6rem, 1.2rem + 5.8vw, 6.5rem)` | 700 | 1.04 | -0.03em | none |
| Título de seção (`headline`) | Libre Baskerville | `clamp(1.9rem, 1.35rem + 2.2vw, 3.1rem)` | 700 | 1.12 | -0.02em | none |
| Título (`title`) | Libre Baskerville | `clamp(1.15rem, 1.05rem + 0.45vw, 1.4rem)` | 700 | 1.3 | normal | none |
| Corpo (`body`) | Libre Baskerville | `clamp(1rem, 0.97rem + 0.15vw, 1.0625rem)` | 400 | 1.75 | normal | none |
| Corpo pequeno (`body-sm`) | Libre Baskerville | `0.875rem` | 400 | 1.65 | normal | none |
| Rótulo (`label`) | Courier Prime | `0.875rem` | 400 | 1.4 | normal | none |
| Mono (`mono`) | Courier Prime | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `0px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px var(--ds-text)`; sobreposição `0 0 0 1px var(--ds-text)`
- **Seção:** `96px` (no celular `56px`); largura máxima `1040px`; margem lateral `clamp(8px, 3vw, 40px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(0,0,1,1)`; entrada e saída `cubic-bezier(0,0,1,1)`
- **Durações:** hover `0ms`, toque `0ms`, revelação `0ms`, entrada `0ms`, escalonamento `0ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `12px 20px` | `1px solid var(--ds-text)` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 20px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `24px` | `1px solid var(--ds-text)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 12px` | `1px solid var(--ds-text)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `2px 6px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-text)` |

## Faça

- hierarquia só com tamanho, peso e espaço; links sempre sublinhados; imagens sem efeito.
- tabelas de verdade para comparar planos e números.

## Não faça

- raio, sombra, gradiente, ícone de biblioteca, animação de entrada.
- cinza claro para parecer "elegante"; o secundário é `#555555` e acabou.
- azul de link em texto que não é clicável.

## Tom de voz

Simples, factual, em primeira pessoa, frases declarativas e curtas; nenhum adjetivo de venda. Exemplos de CTA: "Comprar →", "Ler o manifesto", "Escrever para nós".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="cru" data-mw-mode="light" data-mw-material="brutal" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400;1,700&family=Courier+Prime:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=cru&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=cru&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

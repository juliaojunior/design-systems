# Tropicália (`tropicalia`)

> Pop psicodélico brasileiro. Cor que briga e se entende, letra gorda e forma que ondula.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Brasil |
| Tags | psicodélico, saturado, curvas, festivo, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Cor de destaque |
| Fontes | Bagel Fat One (display; pesos 400); Be Vietnam Pro (body; pesos 400, 600) |

## Caráter

Tropicália. Pop psicodélico brasileiro do fim dos anos 1960. Cores saturadas que brigam e se entendem, letras gordas e curvas, formas que ondulam. Para festivais, música, moda, bebidas, gastronomia e marcas com humor e brasilidade.

- **Palavras-chave:** saturado, ondulante, irreverente
- **Parece com:** cartaz de festival de música brasileira, rótulo de cerveja artesanal com humor, coleção de moda com estampa autoral, bar de drinques com nome de canção
- **Nunca parece com:** postal de carnaval, papagaio, banana, abacaxi, bandeira, "festa tropical" de loja de decoração

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFF2D9` | papel de cartaz amarelado pelo sol. **surface `#FFE6B5`** (manga clara) e **surface-2 `#FFD592`** (maracujá): cartões e faixas. |
| surface | `--ds-surface` | `#FFE6B5` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#FFD592` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0F3B27` | verde-mata profundo no lugar do preto; 11,3:1 no papel. É o que dá a cara brasileira ao texto, sem bandeira. **text-muted `#3A5A46`**: 6,9:1. |
| text-muted | `--ds-text-muted` | `#3A5A46` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#CF1A70` | rosa-choque. Botão principal, a primeira linha do eco, o realce do gráfico. Rótulo branco, 5,2:1. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#B0125C` | o rosa um tom mais fundo, para links e palavras em destaque (6,1:1 no papel). |
| focus | `--ds-focus` | `#0F3B27` | anel verde-mata de 3 px. |
| line | `--ds-line` | `#F2CF8E` | campos e controles (4,3:1). |
| line-strong | `--ds-line-strong` | `#5E7A5F` | campos e controles (4,3:1). |
| success | `--ds-success` | `#1E7F45` | Sucesso. |
| danger | `--ds-danger` | `#C42A12` | Erro. |
| warning | `--ds-warning` | `#b87708` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#CF1A70` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D9520B` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#1E7F45` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#1A66C2` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7A2FBF` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Bagel Fat One | `clamp(3rem, 1.3rem + 7vw, 7.75rem)` | 400 | 0.92 | -0.01em | none |
| Título de seção (`headline`) | Bagel Fat One | `clamp(2.1rem, 1.35rem + 3vw, 3.9rem)` | 400 | 1 | -0.005em | none |
| Título (`title`) | Bagel Fat One | `clamp(1.35rem, 1.15rem + 0.8vw, 1.85rem)` | 400 | 1.12 | normal | none |
| Corpo (`body`) | Be Vietnam Pro | `clamp(1rem, 0.96rem + 0.22vw, 1.125rem)` | 400 | 1.65 | normal | none |
| Corpo pequeno (`body-sm`) | Be Vietnam Pro | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Be Vietnam Pro | `0.75rem` | 600 | 1.3 | 0.14em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `12px`, md `28px`, lg `48px`, pílula `999px`
- **Borda:** `2px`
- **Sombras:** elevada `0 20px 40px -18px rgb(var(--ds-text-rgb) / .28)`; sobreposição `0 36px 80px -24px rgb(var(--ds-text-rgb) / .36)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1240px`; margem lateral `clamp(16px, 5vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `220ms`, toque `100ms`, revelação `800ms`, entrada `1100ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `16px 30px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `15px 28px` | `2px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `#FFFAF0` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 18px` | `2px solid var(--ds-line-strong)` |
| Selo | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-pill)` | `5px 14px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `18px 0` | - |

## Faça

- misture as cinco cores com intenção, sempre com verde-mata segurando o texto.
- use formas e ecos grandes, que saem da tela, e deixe o texto sobre cor lisa.
- fotografe gente, tecido, comida e bebida com luz de sol e cor viva.

## Não faça

- bichos, frutas e bandeira como enfeite; o tropical aqui é a cor e a forma.
- rosa como texto miúdo abaixo de 16 px sobre manga; preto puro; cinza.
- eco atrás de parágrafo; o eco é para título e forma.

## Tom de voz

Brincalhona, calorosa e brasileira sem sotaque encenado. Pode citar ritmo e verso, pode inventar palavra. Exemplos de CTA: "Quero entrar na festa", "Garantir meu ingresso", "Provar o sabor".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="tropicalia" data-mw-mode="light" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Bagel+Fat+One:wght@400&family=Be+Vietnam+Pro:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=tropicalia&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=tropicalia&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

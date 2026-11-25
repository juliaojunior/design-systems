# Nórdico (`nordico`)

> Calma escandinava em luz de inverno. Neve, ardósia e azul-gelo para quem vende foco.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Minimalista |
| Tags | frio, calmo, azul-gelo, sans, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sublinhado |
| Fontes | Manrope (display; pesos 400, 600); IBM Plex Mono (mono; pesos 400) |

## Caráter

Nórdico. Calma escandinava em luz de inverno. Neve azulada, ardósia polar e um azul-gelo para a ação. Para SaaS tranquilos, consultorias, design de interiores, saúde mental, produtividade e marcas que vendem foco.

- **Palavras-chave:** calmo, frio, preciso
- **Parece com:** app de foco e escrita, estúdio de interiores, consultoria de dados, clínica de terapia on-line, documentação de produto bem feita
- **Nunca parece com:** varejo em promoção, festa, neon, luxo dourado

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#ECEFF4` | neve sob céu nublado. **surface `#F7F8FA`**: neve fresca, para cartões que pairam. **surface-2 `#E5E9F0`**: neve batida, para selos, linhas de tabela e blocos alternados. |
| surface | `--ds-surface` | `#F7F8FA` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E5E9F0` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#2E3440` | noite polar, 10,8:1. **text-muted `#4C566A`**: ardósia, 6,4:1. |
| text-muted | `--ds-text-muted` | `#4C566A` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#88C0D0` | azul-gelo. Botão em tom pastel com rótulo em noite polar (6,2:1), fio de gelo, realce de gráfico. É um acento calmo de propósito: o botão se distingue pela cor, não pelo contraste com a neve. |
| on-accent | `--ds-on-accent` | `#2E3440` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#2B6577` | o gelo escurecido até a água funda, para links e números em destaque (5,6:1). |
| focus | `--ds-focus` | `#5E81AC` | azul de fiorde, 3,5:1, em anel de 2 px com afastamento de 3 px. |
| line | `--ds-line` | `#D8DEE9` | campos e controles (3,9:1). |
| line-strong | `--ds-line-strong` | `#6B7891` | campos e controles (3,9:1). |
| success | `--ds-success` | `#4F7D3C` | Sucesso. |
| danger | `--ds-danger` | `#B0545D` | Erro. |
| warning | `--ds-warning` | `#bc7a08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#4F7299` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#B0545D` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#4F7D3C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8B5E86` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#A8642F` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#2E3440` | Fundo da página. |
| surface | `--ds-surface` | `#3B4252` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#434C5E` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#ECEFF4` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#B4BDCC` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#88C0D0` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#2E3440` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#88C0D0` | Links e destaque em texto. |
| focus | `--ds-focus` | `#88C0D0` | Anel de foco do teclado. |
| line | `--ds-line` | `#434C5E` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7B88A1` | Bordas de campos e controles. |
| success | `--ds-success` | `#A3BE8C` | Sucesso. |
| danger | `--ds-danger` | `#E08A91` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#4390e8` | Informação. |
| data-1 | `--ds-data-1` | `#88C0D0` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D08770` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#A3BE8C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#B48EAD` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#EBCB8B` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Manrope | `clamp(2.6rem, 1.55rem + 4.4vw, 5.5rem)` | 600 | 1 | -0.04em | none |
| Título de seção (`headline`) | Manrope | `clamp(1.9rem, 1.3rem + 2.4vw, 3.25rem)` | 600 | 1.08 | -0.03em | none |
| Título (`title`) | Manrope | `clamp(1.2rem, 1.08rem + 0.5vw, 1.5rem)` | 600 | 1.25 | -0.015em | none |
| Corpo (`body`) | Manrope | `clamp(1rem, 0.96rem + 0.22vw, 1.125rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | Manrope | `0.9375rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | IBM Plex Mono | `0.75rem` | 400 | 1.4 | 0.1em | uppercase |
| Mono (`mono`) | IBM Plex Mono | `0.8125rem` | 400 | 1.55 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `12px`, lg `20px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 2px 4px rgb(36 42 54 / .06), 0 24px 48px -16px rgb(36 42 54 / .2)`; sobreposição `0 40px 80px -24px rgb(36 42 54 / .3)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1160px`; margem lateral `clamp(16px, 5vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `14px 24px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-md)` | `13px 22px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `28px` | `1px solid var(--ds-surface-2)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .9)` | `var(--ds-text)` | - | `16px 0` | `1px solid var(--ds-line)` |

## Faça

- deixe espaço; um bloco por dobra é suficiente.
- use o gelo pouco: botão, fio de gelo, uma série de gráfico.
- fotografe interiores claros, madeira, lã, cerâmica branca, paisagem de neblina.

## Não faça

- cores saturadas, gradiente, neon, sombra preta pesada.
- o gelo como texto sobre a neve (1,7:1); para isso existe `accent-text`.
- mais de dois pesos de fonte na mesma tela.

## Tom de voz

Clara, calma e precisa. Frases curtas, sem adjetivo inflado, sem exclamação. Promete foco, não milagre. Exemplos de CTA: "Começar com calma", "Experimentar por 14 dias", "Ver como funciona".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="nordico" data-mw-mode="light" data-mw-material="flat" data-mw-em="underline">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Manrope:wght@400;600&family=IBM+Plex+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=nordico&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=nordico&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- Nord, de Sven Greb (github.com/nordtheme/nord) (licença MIT). Usado: neve (nord4 a nord6), noite polar (nord0 a nord3), gelo (nord8 e nord10) e aurora (nord12 a nord15) como valores; as séries do modo claro, accent-text e line-strong são derivadas

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

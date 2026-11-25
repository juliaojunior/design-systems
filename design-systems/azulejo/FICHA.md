# Azulejo (`azulejo`)

> Cobalto sobre vidrado branco. Padrão em módulo e herança luso-brasileira, com calma de casarão.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Brasil |
| Tags | cobalto, padrão, herança, serifa, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Cor de destaque |
| Fontes | Gilda Display (display; pesos 400); Mulish (body; pesos 400, 700) |

## Caráter

Azulejo. Cobalto sobre vidrado branco. A azulejaria luso-brasileira como sistema, com padrão em módulo, simetria e um azul profundo. Para hotelaria, turismo, gastronomia, cerâmica, imóveis em centro histórico e marcas com herança.

- **Palavras-chave:** herança, ordem, frescor
- **Parece com:** pousada em centro histórico, restaurante de cozinha portuguesa e brasileira, ateliê de cerâmica, guia cultural de cidade, incorporadora de retrofit
- **Nunca parece com:** louça de cozinha de supermercado, "estilo português" de toalha xadrez, azul-bebê de chá de bebê

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FAF8F3` | vidrado branco de estanho, levemente quente. **surface `#EFF2F7`** e **surface-2 `#E1E8F3`**: o branco puxando para o azul, como peças vizinhas de fornadas diferentes. |
| surface | `--ds-surface` | `#EFF2F7` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E1E8F3` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0E1F3D` | cobalto queimado quase preto; 15,4:1. Nada de preto neutro. **text-muted `#475570`**: 7,1:1. |
| text-muted | `--ds-text-muted` | `#475570` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#163E85` | cobalto. Botão, link, o traço dos padrões, a rota no mapa. Rótulo em vidrado (9,6:1); como texto, a mesma cor (9,6:1 no fundo, 9,1:1 na superfície). |
| on-accent | `--ds-on-accent` | `#FAF8F3` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#163E85` | Links e destaque em texto. |
| focus | `--ds-focus` | `#8A5A0A` | amarelo de antimônio escurecido, o ocre dos azulejos policromos; distingue o foco do azul que está em toda parte (5,6:1). |
| line | `--ds-line` | `#D5DDEA` | a junta. **line-strong `#66789A`**: campos e controles (4,2:1). |
| line-strong | `--ds-line-strong` | `#66789A` | Bordas de campos e controles. |
| success | `--ds-success` | `#2E7A5E` | Sucesso. |
| danger | `--ds-danger` | `#B03A26` | Erro. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#163E85` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#A8701A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2E7A5E` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7A3F6E` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#B5462A` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0E1B33` | Fundo da página. |
| surface | `--ds-surface` | `#152647` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#1C305A` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F3F1EA` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#B3BED3` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#A9C4F5` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#0E1B33` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#A9C4F5` | Links e destaque em texto. |
| focus | `--ds-focus` | `#E0B04A` | Anel de foco do teclado. |
| line | `--ds-line` | `#243B66` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7286AD` | Bordas de campos e controles. |
| success | `--ds-success` | `#6FC2A0` | Sucesso. |
| danger | `--ds-danger` | `#F08A6A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#A9C4F5` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E0B04A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#6FC2A0` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#D59AC8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#F08A6A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Gilda Display | `clamp(2.75rem, 1.4rem + 5.6vw, 6.25rem)` | 400 | 1.02 | -0.015em | none |
| Título de seção (`headline`) | Gilda Display | `clamp(2rem, 1.35rem + 2.7vw, 3.6rem)` | 400 | 1.08 | -0.01em | none |
| Título (`title`) | Gilda Display | `clamp(1.35rem, 1.15rem + 0.8vw, 1.85rem)` | 400 | 1.2 | normal | none |
| Corpo (`body`) | Mulish | `clamp(1rem, 0.96rem + 0.22vw, 1.125rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | Mulish | `0.9375rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | Mulish | `0.75rem` | 700 | 1.3 | 0.18em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `4px`, lg `8px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 0 var(--ds-line), 0 18px 40px -20px rgb(8 20 44 / .22)`; sobreposição `0 30px 80px -24px rgb(8 20 44 / .3)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1200px`; margem lateral `clamp(18px, 5vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `220ms`, toque `100ms`, revelação `850ms`, entrada `1100ms`, escalonamento `45ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `16px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-accent-text)` | `var(--ds-radius-sm)` | `15px 26px` | `1.5px solid var(--ds-accent)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `18px 0` | `1px solid var(--ds-line)` |

## Faça

- desenhe padrões originais por módulo, girando a peça 90°.
- use o cobalto em traço fino e em blocos inteiros; os dois funcionam.
- fotografe arquitetura, mesa e cerâmica com luz natural fria da manhã.

## Não faça

- copiar painel de igreja, estação ou artista; reproduzir figura de santo ou cena histórica.
- padrão atrás de texto corrido; mais de uma seção inteira com padrão.
- azul-bebê, xadrez de toalha, galo de cerâmica, gradiente.

## Tom de voz

Acolhedora e culta, com memória de lugar e sem formalidade de cartório. Frases completas, verbos de convite. Exemplos de CTA: "Reservar minha estadia", "Conhecer a casa", "Ver o cardápio da estação".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="azulejo" data-mw-mode="light" data-mw-material="paper" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Gilda+Display:wght@400&family=Mulish:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=azulejo&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=azulejo&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

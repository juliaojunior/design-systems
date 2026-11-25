# Grand Hotel (`grand-hotel`)

> Laca verde-petróleo, latão e simetria art déco. Um saguão de 1930 que ainda recebe.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Luxo |
| Tags | art-déco, escuro, latão, simetria, hotelaria |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Poiret One (display; pesos 400); Josefin Sans (body; pesos 400, 600) |

## Caráter

Grand Hotel. Art déco de saguão antigo, laca verde-petróleo e latão polido. Simetria e geometria para hotelaria, bares, eventos, gastronomia e imóveis de época.

- **Palavras-chave:** geométrico, festivo, cerimonioso
- **Parece com:** cardápio de bar clássico, convite de baile, saguão de cinema de rua restaurado
- **Nunca parece com:** cassino, festa temática de fantasia, página de corretora

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0E2A2D` | laca verde-petróleo profunda. É a cor de assinatura; nenhum outro sistema da biblioteca vive neste campo. |
| surface | `--ds-surface` | `#133437` | painéis de madeira laqueada, um e dois degraus de luz acima. |
| surface-2 | `--ds-surface-2` | `#193E42` | painéis de madeira laqueada, um e dois degraus de luz acima. |
| text | `--ds-text` | `#F1E8D6` | marfim de porcelana, 12,4:1. |
| text-muted | `--ds-text-muted` | `#BFB49C` | latão fosco para legendas, 7,4:1. |
| accent | `--ds-accent` | `#DCCA98` | latão polido. Botões, preços, números de quarto. Rótulo em laca `#0E2A2D` (9,3:1); como texto, a mesma cor (9,3:1). |
| on-accent | `--ds-on-accent` | `#0E2A2D` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#DCCA98` | Links e destaque em texto. |
| focus | `--ds-focus` | `#9AD8CB` | verde-água claro, 9,4:1, distinto do latão para o anel nunca sumir sobre o botão. |
| line | `--ds-line` | `#24494C` | frisos discretos. **line-strong `#8C7C55`**: latão envelhecido, para bordas, leques e cantos escalonados, 3,7:1. |
| line-strong | `--ds-line-strong` | `#8C7C55` | Bordas de campos e controles. |
| success | `--ds-success` | `#7CC39A` | Sucesso. |
| danger | `--ds-danger` | `#EE8270` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#DCCA98` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E58E76` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#6FC2B4` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#9AB3DA` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C59BC9` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F4EEE2` | Fundo da página. |
| surface | `--ds-surface` | `#EBE3D3` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E0D6C2` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0E2A2D` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#4C5F5F` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#B39B5E` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#0E2A2D` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#6B5622` | Links e destaque em texto. |
| focus | `--ds-focus` | `#1F6E6E` | Anel de foco do teclado. |
| line | `--ds-line` | `#D6CBB6` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8A733E` | Bordas de campos e controles. |
| success | `--ds-success` | `#2F7A55` | Sucesso. |
| danger | `--ds-danger` | `#B23A2E` | Erro. |
| warning | `--ds-warning` | `#b37407` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#1F6E6E` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#94732F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#B5533A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#3A4F7A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7A2B3A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Poiret One | `clamp(2.75rem, 1.2rem + 5.8vw, 6.75rem)` | 400 | 1.02 | 0.06em | uppercase |
| Título de seção (`headline`) | Poiret One | `clamp(2rem, 1.3rem + 2.6vw, 3.4rem)` | 400 | 1.1 | 0.08em | uppercase |
| Título (`title`) | Josefin Sans | `clamp(1.05rem, 0.98rem + 0.35vw, 1.25rem)` | 600 | 1.3 | 0.14em | uppercase |
| Corpo (`body`) | Josefin Sans | `clamp(1.0625rem, 1rem + 0.25vw, 1.1875rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | Josefin Sans | `0.9375rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | Josefin Sans | `0.72rem` | 600 | 1.3 | 0.14em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 24px 60px -24px rgb(4 16 18 / .6)`; sobreposição `0 40px 100px -20px rgb(4 16 18 / .75)`
- **Seção:** `136px` (no celular `80px`); largura máxima `1160px`; margem lateral `clamp(18px, 5vw, 56px)`; vão entre cartões `28px`
- **Curvas:** saída `cubic-bezier(.2,.9,.25,1)`; entrada e saída `cubic-bezier(.7,0,.3,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1050ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `17px 34px 15px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `16px 33px 14px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `36px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `15px 16px 13px` | `1px solid var(--ds-line-strong)` |
| Selo | `transparent` | `var(--ds-accent-text)` | `var(--ds-radius-sm)` | `6px 14px 4px` | `1px solid var(--ds-line-strong)` |
| Navegação | `rgb(var(--ds-background-rgb) / .9)` | `var(--ds-text)` | - | `20px 0` | `1px solid var(--ds-line)` |

## Faça

- alinhe ao eixo central; o déco é simétrico.
- leques, losangos, degraus e linhas paralelas triplas como ornamento.

## Não faça

- Poiret One em texto corrido, em minúsculas no display ou abaixo de 32 px.
- gradiente dourado brilhante, cantos arredondados, sombra dura.
- mais de um ornamento grande por dobra.

## Tom de voz

Cortês e cerimoniosa, com um sorriso. Tratamento por "você", sem gírias. CTAs: "Reservar minha estadia", "Ver a carta do bar", "Garantir meu convite".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="grand-hotel" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Poiret+One:wght@400&family=Josefin+Sans:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=grand-hotel&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=grand-hotel&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

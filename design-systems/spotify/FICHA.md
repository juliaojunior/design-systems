# Spotify (`spotify`)

> Quase preto em camadas de carvão, verde vivo só no play e no botão principal; sans geométrica em negrito e uma onda de cor de capa no topo.

**Estilo de marca.** Este sistema recria o visual da marca Spotify como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Spotify) |
| Família | Produto escuro |
| Tags | sans, escuro, música, verde, pílula |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | DM Sans (display; pesos 400, 700) |

## Caráter

Spotify. Casulo quase preto em que só a capa e o verde têm cor; sans geométrica em negrito, botões em pílula com rótulo em caixa alta espaçada e sombras pesadas.

- **Palavras-chave:** imersivo, tátil, noturno
- **Parece com:** tocador de música, página de assinatura de streaming, retrospectiva anual de escuta
- **Nunca parece com:** site corporativo claro, revista em serifa, painel de banco

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#121212` | o fundo mais fundo. Preto puro não: o carvão deixa a sombra pesada aparecer. |
| surface | `--ds-surface` | `#181818` | cartões e controles. A profundidade é uma escada de carvões; o cartão clareia um degrau no hover. |
| surface-2 | `--ds-surface-2` | `#1F1F1F` | cartões e controles. A profundidade é uma escada de carvões; o cartão clareia um degrau no hover. |
| text | `--ds-text` | `#FFFFFF` | o prata dos metadados e da navegação inativa, 8,9:1 no fundo. |
| text-muted | `--ds-text-muted` | `#B3B3B3` | o prata dos metadados e da navegação inativa, 8,9:1 no fundo. |
| accent | `--ds-accent` | `#1ED760` | o verde, com rótulo preto a 10,9:1. Como texto e ícone ativo (`accent-text`), o mesmo verde a 9,8:1. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#1ED760` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFFFFF` | anel branco, que aparece em qualquer carvão e também sobre o verde. |
| line | `--ds-line` | `#4D4D4D` | borda de botão e o anel interno do campo de busca, 4,5:1 no fundo. |
| line-strong | `--ds-line-strong` | `#7C7C7C` | borda de botão e o anel interno do campo de busca, 4,5:1 no fundo. |
| success | `--ds-success` | `#1ED760` | os semânticos da referência. |
| danger | `--ds-danger` | `#F3727F` | os semânticos da referência. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#1ED760` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#539DF5` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FFA42B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F3727F` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#B3B3B3` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | DM Sans | `clamp(2.5rem, 1.4rem + 4.2vw, 5rem)` | 700 | 1.04 | -0.04em | none |
| Título de seção (`headline`) | DM Sans | `clamp(1.75rem, 1.3rem + 1.6vw, 2.5rem)` | 700 | 1.1 | -0.025em | none |
| Título (`title`) | DM Sans | `clamp(1.125rem, 1.05rem + 0.35vw, 1.5rem)` | 700 | 1.3 | -0.01em | none |
| Corpo (`body`) | DM Sans | `1rem` | 400 | 1.45 | normal | none |
| Corpo pequeno (`body-sm`) | DM Sans | `0.875rem` | 400 | 1.45 | normal | none |
| Rótulo (`label`) | DM Sans | `0.75rem` | 700 | 1.33 | 0.1em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `8px`, lg `20px`, pílula `500px`
- **Borda:** `1px`
- **Sombras:** elevada `0 8px 8px rgb(var(--ds-on-accent-rgb) / .3)`; sobreposição `0 8px 24px rgb(var(--ds-on-accent-rgb) / .5)`
- **Seção:** `96px` (no celular `56px`); largura máxima `1240px`; margem lateral `clamp(16px, 4vw, 40px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.3,0,0,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `14px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `13px 27px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `none` |
| Campo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 20px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `6px 14px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `8px 0` | `none` |

## Faça

- fundo quase preto em camadas; a cor vem da capa e do conteúdo.
- verde só em play, estado ativo e botão principal, com rótulo preto.
- pílula em todo botão, círculo em todo controle, sombra pesada no que flutua.

## Não faça

- verde em fundo, em ilustração ou em título.
- fundo claro como superfície principal, segunda cor de marca, borda cinza crua em cartão.
- entrelinha folgada ou texto corrido longo; a marca é compacta.

## Tom de voz

Direto e próximo, como um amigo indicando música: frases curtas, segunda pessoa, verbo no início ("Ouça", "Descubra", "Monte"). Títulos curtos em negrito, sem ponto final. Números no formato de retrospectiva: "3.218 minutos", "seu top 5", "+40 episódios". Botões em caixa alta curtos: "Começar agora", "Ver planos". Nenhum slogan ou frase de campanha da marca de referência.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="spotify" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=spotify&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=spotify&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/spotify/DESIGN.md (licença MIT). Usado: papéis de cor (carvões, cinzas de texto, verde e seu tom de borda, vermelho, laranja e azul semânticos), hierarquia tipográfica, rótulos em caixa alta espaçada, raios em pílula e círculo, sombras pesadas e borda interna, componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

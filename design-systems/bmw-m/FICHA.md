# BMW M (`bmw-m`)

> Preto puro, títulos em caixa alta e negrito sobre corpo leve, botões retos de contorno branco. A faixa tricolor azul, azul e vermelho marca os momentos de identidade.

**Estilo de marca.** Este sistema recria o visual da marca BMW M como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (BMW M) |
| Família | Produto escuro |
| Tags | preto, automobilismo, caixa-alta, tricolor, escuro |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Manrope (display; pesos 300, 400, 700) |

## Caráter

BMW M. Engenharia de pista em preto puro. Títulos em caixa alta e negrito contra corpo em peso leve, botões retangulares de contorno branco com rótulo espaçado e a faixa tricolor azul, azul e vermelho como marca de identidade.

- **Palavras-chave:** precisão, potência, engenharia
- **Parece com:** página de carro esportivo alemão, ficha técnica de pista, revista de automobilismo
- **Nunca parece com:** luxo dourado, landing colorida, botão arredondado de aplicativo

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | preto puro. A marca não tem superfície clara de marketing. |
| surface | `--ds-surface` | `#1A1A1A` | cartões, botão secundário, ícones circulares; sem sombra. |
| surface-2 | `--ds-surface-2` | `#262626` | cartões, botão secundário, ícones circulares; sem sombra. |
| text | `--ds-text` | `#FFFFFF` | títulos e rótulos. **text-muted `#BBBBBB`**: o corpo da marca, para parágrafos e metadados (10,9:1). O cinza `#7E7E7E` da marca vira `line-strong`: mede 4,29:1 sobre o cartão, abaixo do mínimo para texto. |
| text-muted | `--ds-text-muted` | `#BBBBBB` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FFFFFF` | a ação é branca, em contorno. A faixa tricolor nunca é botão nem fundo. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFFFFF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#1C69D4` | o azul do meio da faixa, 4:1 no preto. |
| line | `--ds-line` | `#3C3C3C` | o fio de 1 px entre seções e linhas de tabela. |
| line-strong | `--ds-line-strong` | `#7E7E7E` | Bordas de campos e controles. |
| success | `--ds-success` | `#0FA336` | Sucesso. |
| danger | `--ds-danger` | `#E22718` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FFFFFF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#1C69D4` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#E22718` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7FC4FF` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#F4B400` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Manrope | `clamp(2.5rem, 1.2rem + 4.6vw, 5rem)` | 700 | 1 | -0.01em | uppercase |
| Título de seção (`headline`) | Manrope | `clamp(2rem, 1.4rem + 2vw, 3.5rem)` | 700 | 1.05 | -0.005em | uppercase |
| Título (`title`) | Manrope | `1.5rem` | 700 | 1.3 | 0 | none |
| Corpo (`body`) | Manrope | `1rem` | 300 | 1.5 | 0 | none |
| Corpo pequeno (`body-sm`) | Manrope | `0.875rem` | 300 | 1.5 | 0 | none |
| Rótulo (`label`) | Manrope | `0.875rem` | 700 | 1.3 | 0.1em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 30px 80px -15px rgb(var(--ds-background-rgb) / .5)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1440px`; margem lateral `clamp(16px, 4vw, 64px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-background)` | `var(--ds-text)` | `0px` | `16px 32px` | `1px solid var(--ds-text)` |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `0px` | `17px 32px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `6px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `none` |

## Faça

- fotografia de ponta a ponta em cada faixa; a interface recua.
- título em caixa alta 700 contra corpo 300; rótulo com 1,5 px de tracking.
- faixa tricolor só em momentos de identidade (navegação, divisor, palavra em destaque).
- 96 px entre seções e canto reto em tudo, exceto botões de ícone.

## Não faça

- faixa tricolor como botão ou fundo, outra cor de marca, gradiente atrás do título, botão arredondado, corpo em negrito.

## Tom de voz

Frases curtas e técnicas, de 6 a 12 palavras, registro direto, sem exclamação; o título em caixa alta pode terminar com ponto final. Fatos de desempenho no lugar de adjetivos. Números em algarismos com unidade ("530 cv", "0 a 100 em 3,4 s", "7 min 30 s na volta"). CTAs em caixa alta com seta: "Ver modelo →", "Agendar teste", "Ler mais →".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="bmw-m" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=bmw-m&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=bmw-m&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/bmw-m/DESIGN.md (licença MIT). Usado: paleta (preto, superfícies #1A1A1A e #262626, fios, cinzas de texto, faixa tricolor #0066B1, #1C69D4 e #E22718, aviso e sucesso), hierarquia tipográfica (títulos de 80/56/40/32 px a 700 em caixa alta contra corpo a 300, rótulos com 1,5 px), raio zero com exceção circular, ritmo de 96 px, botão de contorno branco, divisor tricolor de 4 px, textura de fibra de carbono

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

# Cinema (`cinema`)

> Imagem em tela cheia, tipografia monumental e o escuro da sala. Letterbox, créditos espaçados e vermelho de cortina.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Cinematográfico |
| Tags | escuro, vídeo, monumental, filme, tela cheia |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Contorno |
| Fontes | Bebas Neue (display; pesos 400); Inter (body; pesos 400, 600) |

## Caráter

Cinema. Imagem em tela cheia, tipografia monumental e o escuro de uma sala de projeção. Barras de letterbox, créditos espaçados e um vermelho de cortina, para filmes, produtoras, festivais, lançamentos com vídeo e marcas que contam história em imagem.

- **Palavras-chave:** monumental, sombrio, narrativo
- **Parece com:** página de filme, produtora, festival, documentário, lançamento de carro ou relógio com filme
- **Nunca parece com:** catálogo de streaming em fileiras, cassino, portal de notícias

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0B0A0A` | o escuro da sala, quase preto com um fio de calor, para o vídeo preto fundir sem costura. |
| surface | `--ds-surface` | `#151313` | cartões de sessão, ficha técnica, campos. |
| surface-2 | `--ds-surface-2` | `#1F1C1C` | cartões de sessão, ficha técnica, campos. |
| text | `--ds-text` | `#F4F1EC` | branco de tela, nunca branco puro. 17,6:1. |
| text-muted | `--ds-text-muted` | `#A9A39C` | créditos, sinopse, legendas, 7,9:1. |
| accent | `--ds-accent` | `#C8261C` | vermelho de cortina. Botão "Assistir ao trailer" com rótulo `#FFF8F2` (5,3:1). Como texto, `accent-text` `#F2564C` (5,8:1). Um elemento vermelho por tela. |
| on-accent | `--ds-on-accent` | `#FFF8F2` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#F2564C` | Links e destaque em texto. |
| focus | `--ds-focus` | `#F4F1EC` | anel branco de tela, visível sobre qualquer imagem escura. |
| line | `--ds-line` | `#2A2626` | fios de ficha técnica e bordas de campo (3,9:1). |
| line-strong | `--ds-line-strong` | `#746D68` | fios de ficha técnica e bordas de campo (3,9:1). |
| success | `--ds-success` | `#59BE74` | Sucesso. |
| danger | `--ds-danger` | `#F2564C` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#F2564C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E8A33D` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#8FA8C8` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#4FB8A4` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C08AD8` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Bebas Neue | `clamp(4rem, 1.4rem + 11vw, 12rem)` | 400 | 0.92 | 0.005em | none |
| Título de seção (`headline`) | Bebas Neue | `clamp(2.5rem, 1.4rem + 4.2vw, 5.5rem)` | 400 | 0.9 | 0.01em | none |
| Título (`title`) | Inter | `clamp(1.15rem, 1rem + 0.6vw, 1.5rem)` | 600 | 1.25 | -0.01em | none |
| Corpo (`body`) | Inter | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Inter | `0.6875rem` | 600 | 1.4 | 0.18em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `2px`, lg `4px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 30px 80px -15px rgb(0 0 0 / .6)`; sobreposição `0 40px 120px -20px rgb(0 0 0 / .8)`
- **Seção:** `160px` (no celular `88px`); largura máxima `1320px`; margem lateral `clamp(20px, 5vw, 72px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `300ms`, toque `100ms`, revelação `1100ms`, entrada `1400ms`, escalonamento `120ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `16px 30px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-md)` | `15px 29px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-md)` | `5px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .72)` | `var(--ds-text)` | - | `20px 0` | - |

## Faça

- deixe a imagem falar; texto curto, sempre sobre scrim medido ou fora dela.
- mantenha uma ideia por tela e a montagem pela rolagem.
- ponha botão de pausa em todo vídeo que toca sozinho.

## Não faça

- fileiras de miniaturas em carrossel infinito.
- Bebas Neue em texto corrido ou abaixo de 28 px.
- dois vermelhos preenchidos na mesma tela, ou vermelho em texto longo.

## Tom de voz

Curta, evocativa, no presente. Datas e lugares concretos. CTAs: "Assistir ao trailer", "Garantir ingresso", "Ver a ficha técnica".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="cinema" data-mw-mode="dark" data-mw-material="flat" data-mw-em="outline">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Bebas+Neue:wght@400&family=Inter:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=cinema&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=cinema&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

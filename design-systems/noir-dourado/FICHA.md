# Noir Dourado (`noir-dourado`)

> Preto quente, folha de ouro e uma didone de alto contraste. Luxo que se revela devagar.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Luxo |
| Tags | didone, escuro, ouro, noturno, alto-padrão |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Itálico |
| Fontes | Bodoni Moda (display; pesos 500; itálico); Montserrat (body; pesos 400, 500) |

## Caráter

Noir Dourado. Luxo noturno, preto quente e folha de ouro. Revelação lenta para relojoaria, joalheria, automóveis, destilados e serviços de alto padrão.

- **Palavras-chave:** noturno, exato, raro
- **Parece com:** catálogo de relojoaria, convite de gala, lançamento de um carro feito à mão
- **Nunca parece com:** cassino, festa de réveillon com glitter, painel de criptomoeda

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0C0B09` | preto com um fio de calor. Preto puro só quando a mídia for preta de fundo infinito. |
| surface | `--ds-surface` | `#15130F` | veludo do estojo. Cartões e painéis sobem um degrau de luz, nunca dois. |
| surface-2 | `--ds-surface-2` | `#1F1C17` | veludo do estojo. Cartões e painéis sobem um degrau de luz, nunca dois. |
| text | `--ds-text` | `#F3EDE0` | marfim, 16,9:1 no fundo. Branco puro fica proibido; ele estoura ao lado do ouro. |
| text-muted | `--ds-text-muted` | `#ADA595` | legendas e metadados, 8,1:1. |
| accent | `--ds-accent` | `#C99A45` | ouro velho, a cor da ação. Um elemento dourado preenchido por dobra, no máximo. Rótulo do botão em `#0C0B09` (7,7:1). Como texto, `accent-text #D6AA58` (9,1:1). |
| on-accent | `--ds-on-accent` | `#0C0B09` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#D6AA58` | Links e destaque em texto. |
| focus | `--ds-focus` | `#EAC983` | ouro claro, 12,4:1, sempre com afastamento de 3 px para não sumir sobre o botão dourado. |
| line | `--ds-line` | `#2E2A22` | divisores quase invisíveis. **line-strong `#7A6638`**: ouro apagado, bordas de campo, botão secundário e cantoneiras de cartões em repouso. |
| line-strong | `--ds-line-strong` | `#7A6638` | Bordas de campos e controles. |
| success | `--ds-success` | `#7FB08C` | Sucesso. |
| danger | `--ds-danger` | `#D9705E` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#C99A45` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E6DDC8` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#7E9DB5` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#C47463` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#6FA68A` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F7F3EA` | Fundo da página. |
| surface | `--ds-surface` | `#EFE9DC` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E5DDCB` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#14120E` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#5E574A` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#7D5F25` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FBF7EE` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#725620` | Links e destaque em texto. |
| focus | `--ds-focus` | `#7D5F25` | Anel de foco do teclado. |
| line | `--ds-line` | `#DCD3C0` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8F7A4A` | Bordas de campos e controles. |
| success | `--ds-success` | `#3F7F52` | Sucesso. |
| danger | `--ds-danger` | `#A4503F` | Erro. |
| warning | `--ds-warning` | `#b87708` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#96732C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#2E2A24` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#3F6A8A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#A4503F` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#3F7F62` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Bodoni Moda | `clamp(3rem, 1.2rem + 6.6vw, 7.75rem)` | 500 | 0.94 | -0.02em | none |
| Título de seção (`headline`) | Bodoni Moda | `clamp(2.1rem, 1.4rem + 2.8vw, 3.75rem)` | 500 | 1.02 | -0.015em | none |
| Título (`title`) | Bodoni Moda | `clamp(1.3rem, 1.1rem + 0.7vw, 1.75rem)` | 500 | 1.2 | 0em | none |
| Corpo (`body`) | Montserrat | `clamp(1rem, 0.96rem + 0.2vw, 1.0625rem)` | 400 | 1.75 | normal | none |
| Corpo pequeno (`body-sm`) | Montserrat | `0.875rem` | 400 | 1.65 | normal | none |
| Rótulo (`label`) | Montserrat | `0.6875rem` | 500 | 1.3 | 0.16em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `2px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 30px 80px -24px rgb(0 0 0 / .7)`; sobreposição `0 40px 120px -20px rgb(0 0 0 / .85), 0 0 0 1px rgb(var(--ds-accent-rgb) / .22)`
- **Seção:** `152px` (no celular `88px`); largura máxima `1240px`; margem lateral `clamp(20px, 5vw, 72px)`; vão entre cartões `32px`
- **Curvas:** saída `cubic-bezier(.19,1,.22,1)`; entrada e saída `cubic-bezier(.77,0,.18,1)`
- **Durações:** hover `320ms`, toque `100ms`, revelação `950ms`, entrada `1250ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `17px 34px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `16px 33px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `40px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `16px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `transparent` | `var(--ds-accent-text)` | `var(--ds-radius-sm)` | `6px 12px` | `1px solid var(--ds-line-strong)` |
| Navegação | `rgb(var(--ds-background-rgb) / .84)` | `var(--ds-text)` | - | `22px 0` | `1px solid var(--ds-line)` |

## Faça

- deixe 60 % da dobra no escuro; o vazio é o luxo.
- fotografia de produto com luz de recorte sobre fundo preto.

## Não faça

- gradiente dourado em textos longos, glitter, reflexo cromado, dourado amarelo-limão.
- mais de um preenchimento dourado por dobra, nem título em caixa alta (a didone perde os finos).
- cantos arredondados em cartões ou botões.

## Tom de voz

Frases curtas e afirmativas, sem superlativos nem exclamação. CTAs: "Agendar uma visita privada", "Conhecer a peça", "Solicitar disponibilidade".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="noir-dourado" data-mw-mode="dark" data-mw-material="flat" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,wght@0,500;1,500&family=Montserrat:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=noir-dourado&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=noir-dourado&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

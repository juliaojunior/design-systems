# PlayStation (`playstation`)

> Capítulos em preto, branco e azul de console, títulos humanistas finos em 300, pílulas azuis com rótulo em negrito e cartões de 8 px sem sombra.

**Estilo de marca.** Este sistema recria o visual da marca PlayStation como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (PlayStation) |
| Família | Cinematográfico |
| Tags | sans, escuro, games, azul, capítulos |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Sem destaque |
| Fontes | Source Sans 3 (display; pesos 300, 400, 700) |

## Caráter

PlayStation. Lançamento de console em capítulos de preto, branco e azul, títulos em sans humanista fina 300, botões em pílula azul com rótulo em negrito e cartões de 8 px.

- **Palavras-chave:** premium, cinematográfico, contido
- **Parece com:** página de lançamento de console, vitrine de jogos, página de plano de assinatura
- **Nunca parece com:** site gamer neon com fonte pesada, painel corporativo claro, página com malha de gradiente

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | o preto puro das faixas de produto, do hero e da navegação. A mídia da marca é preta; aqui o preto puro é fiel. |
| surface | `--ds-surface` | `#181818` | cartões e painéis escuros; o `#121314` da referência fica no degradê do motivo. |
| surface-2 | `--ds-surface-2` | `#1F2024` | cartões e painéis escuros; o `#121314` da referência fica no degradê do motivo. |
| text | `--ds-text` | `#FFFFFF` | o corpo da marca é branco a 70 %, composto sobre o preto, 10:1 no fundo e 8,5:1 no cartão. |
| text-muted | `--ds-text-muted` | `#B3B3B3` | o corpo da marca é branco a 70 %, composto sobre o preto, 10:1 no fundo e 8,5:1 no cartão. |
| accent | `--ds-accent` | `#0070D1` | o azul, preciso. Pílula com rótulo branco a 4,95:1. Como texto no escuro (`accent-text`), o azul de link `#53B1FF`, 9,1:1; também é o foco. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#53B1FF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#53B1FF` | Anel de foco do teclado. |
| line | `--ds-line` | `#2E2E2E` | o fio de 20 % de cinza claro, composto sobre o preto. **line-strong `#6B6B6B`** (3,9:1) desenha borda de campo e o contorno do botão secundário. |
| line-strong | `--ds-line-strong` | `#6B6B6B` | Bordas de campos e controles. |
| success | `--ds-success` | `#53B1FF` | Sucesso. |
| danger | `--ds-danger` | `#C81B3A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#53B1FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#F5A623` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#0070D1` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#D53B00` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FFFFFF` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | Fundo da página. |
| surface | `--ds-surface` | `#F5F7FA` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#F3F3F3` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#000000` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#666666` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0070D1` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0064B7` | Links e destaque em texto. |
| focus | `--ds-focus` | `#0064B7` | Anel de foco do teclado. |
| line | `--ds-line` | `#E5E5E5` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6B6B6B` | Bordas de campos e controles. |
| success | `--ds-success` | `#0064B7` | Sucesso. |
| danger | `--ds-danger` | `#C81B3A` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0070D1` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#CE7B0B` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#121314` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#D53B00` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#6B6B6B` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Source Sans 3 | `clamp(2.25rem, 1.45rem + 2.8vw, 3.5rem)` | 300 | 1.2 | -0.002em | none |
| Título de seção (`headline`) | Source Sans 3 | `clamp(1.75rem, 1.35rem + 1.4vw, 2.75rem)` | 300 | 1.25 | 0.002em | none |
| Título (`title`) | Source Sans 3 | `clamp(1.25rem, 1.15rem + 0.4vw, 1.375rem)` | 300 | 1.25 | 0.005em | none |
| Corpo (`body`) | Source Sans 3 | `1.125rem` | 400 | 1.5 | 0.006em | none |
| Corpo pequeno (`body-sm`) | Source Sans 3 | `1rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Source Sans 3 | `0.875rem` | 700 | 1.25 | 0.023em | none |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `8px`, lg `16px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 4px 12px rgb(var(--ds-background-rgb) / .16)`; sobreposição `0 24px 64px rgb(var(--ds-background-rgb) / .6)`
- **Seção:** `96px` (no celular `48px`); largura máxima `1280px`; margem lateral `clamp(16px, 3.4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `220ms`, toque `100ms`, revelação `800ms`, entrada `1200ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `12px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `11px 27px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `none` |
| Campo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `4px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `2px 0` | `1px solid var(--ds-line)` |

## Faça

- títulos em 300 e botões em 700, sempre lado a lado.
- uma faixa azul por página; preto e branco para o resto.
- imagem ocupando a maior parte da faixa, texto numa coluna estreita.

## Não faça

- sombra em cartão parado, malha de gradiente, brilho neon.
- laranja fora de loja, dourado fora do plano de assinatura, outro tom de azul.
- botão que não seja pílula.

## Tom de voz

Confiante e econômica, de anúncio de lançamento: títulos informativos de quatro a oito palavras, sentença comum, sem ponto. Corpo claro e curto. Datas e números em destaque ("Chega em 12 de março", "4K a 120 fps", "R$ 3.999"). Botões de duas palavras: "Saiba mais", "Comprar agora", "Assinar plano". Nenhum slogan da marca de referência.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="playstation" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@300;400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=playstation&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=playstation&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/playstation/DESIGN.md (licença MIT). Usado: papéis de cor dos dois modos (preto, carvões, branco, cinzas de texto, o azul e seus tons, azuis de link, laranja de loja, dourado do plano, vermelho de aviso), hierarquia tipográfica com o display em 300, raios, espaçamento, o degradê da faixa escura, as faixas em capítulos e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

# Precisão (`precisao`)

> Grafite denso, escalas graduadas e um ponteiro laranja. Acabamento de instrumento para produtos que se vendem pelo detalhe.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Produto escuro |
| Tags | escuro, premium, denso, instrumento, produto |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sublinhado |
| Fontes | Inter (display; pesos 400, 500, 600); JetBrains Mono (mono; pesos 400) |

## Caráter

Precisão. Produto escuro de acabamento fino, grafite denso, escalas graduadas e um ponteiro laranja. Para software premium, hardware, ferramentas profissionais e marcas que vendem pelo cuidado nos detalhes.

- **Palavras-chave:** preciso, denso, contido
- **Parece com:** mostrador de relógio técnico, painel de equipamento de áudio profissional, software caro que não precisa se explicar
- **Nunca parece com:** painel com gradiente violeta, neon, terminal, landing barulhenta com selo piscando

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0B0B0D` | grafite quase preto com um fio de frio. |
| surface | `--ds-surface` | `#131316` | degraus mínimos. A separação vem do fio `line` e do realce de 1 px no topo de cada cartão. |
| surface-2 | `--ds-surface-2` | `#1A1A1E` | degraus mínimos. A separação vem do fio `line` e do realce de 1 px no topo de cada cartão. |
| text | `--ds-text` | `#ECECEE` | 16,7:1 no fundo e 14,7:1 na surface-2. |
| text-muted | `--ds-text-muted` | `#9D9DA5` | 7,3:1 no fundo e 6,4:1 na surface-2. É também a segunda voz do título em dois tons. |
| accent | `--ds-accent` | `#FF7448` | laranja de ponteiro. Botão principal com rótulo `#0B0B0D` (7,3:1), ponteiros e uma série de gráfico. Como texto clareia para **accent-text `#FF8A63`** (8,5:1). |
| on-accent | `--ds-on-accent` | `#0B0B0D` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FF8A63` | Links e destaque em texto. |
| focus | `--ds-focus` | `#ECECEE` | anel claro de 2 px, 16,7:1. O laranja fica livre para o ponteiro. |
| line | `--ds-line` | `#232328` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#64646B` | bordas de campo e traços da escala, 3,4:1. |
| success | `--ds-success` | `#7FD1A8` | Sucesso. |
| danger | `--ds-danger` | `#FF4D6A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FF8A63` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#8FB4FF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#E3C27A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7FD1A8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C7A8FF` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FAFAF9` | Fundo da página. |
| surface | `--ds-surface` | `#FFFFFF` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#F0F0EE` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#111113` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#5D5D64` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#C4421A` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#B83C14` | Links e destaque em texto. |
| focus | `--ds-focus` | `#111113` | Anel de foco do teclado. |
| line | `--ds-line` | `#E5E5E2` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#838389` | Bordas de campos e controles. |
| success | `--ds-success` | `#1F7A55` | Sucesso. |
| danger | `--ds-danger` | `#C42B4B` | Erro. |
| warning | `--ds-warning` | `#c98208` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#C9461C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#3462C9` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#8E6A12` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#1F7A55` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7647C2` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Inter | `clamp(2.5rem, 1.4rem + 4.4vw, 4.75rem)` | 600 | 1.02 | -0.04em | none |
| Título de seção (`headline`) | Inter | `clamp(1.875rem, 1.3rem + 2.2vw, 3rem)` | 600 | 1.08 | -0.03em | none |
| Título (`title`) | Inter | `clamp(1.0625rem, 1rem + 0.3vw, 1.25rem)` | 600 | 1.3 | -0.01em | none |
| Corpo (`body`) | Inter | `clamp(0.9375rem, 0.92rem + 0.15vw, 1.0625rem)` | 400 | 1.6 | -0.005em | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | JetBrains Mono | `0.75rem` | 400 | 1.3 | 0.12em | uppercase |
| Mono (`mono`) | JetBrains Mono | `0.8125rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `10px`, lg `14px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `inset 0 1px 0 rgb(255 255 255 / .08), 0 0 0 1px var(--ds-line), 0 16px 40px -12px rgb(0 0 0 / .5)`; sobreposição `inset 0 1px 0 rgb(255 255 255 / .08), 0 0 0 1px var(--ds-line-strong), 0 32px 80px -16px rgb(0 0 0 / .55)`
- **Seção:** `120px` (no celular `64px`); largura máxima `1120px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `45ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `12px 18px` | - |
| Botão secundário | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 18px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `11px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text-muted)` | `var(--ds-radius-pill)` | `3px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .82)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- mostre medidas, tolerâncias e números reais; o sistema vive de dado.
- use o laranja só no botão principal, no ponteiro e numa série.
- fotografe o produto em fundo preto com luz de recorte.

## Não faça

- gradientes violeta, brilho, vidro, sombra colorida.
- títulos gigantes ou em caixa alta; a precisão é de tamanho médio.
- mais de um ponteiro por bloco.

## Tom de voz

Seca, exata, confiante. Frases curtas com números e unidades, sem adjetivo vazio. Exemplos de CTA: "Comprar agora", "Ver especificações", "Agendar demonstração". Título em dois tons: "Feito para durar. Ajustado para você."

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="precisao" data-mw-mode="dark" data-mw-material="flat" data-mw-em="underline">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=precisao&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=precisao&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

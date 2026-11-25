# Relevo (`relevo`)

> Uma chapa só e uma luz só. Controles que saem da superfície e poços que afundam nela, desenhados por luz e sombra.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Profundidade |
| Tags | relevo, neumorfismo, tátil, controles, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Relevo: superfícies que saltam ou afundam, iluminadas por uma luz só |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Nunito Sans (display; pesos 400, 600, 800) |

## Caráter

Relevo. Uma chapa só e uma luz só. Controles que saem da superfície e poços que afundam nela, com contraste decidido em cada borda, para produtos físicos, casa conectada, apps de controle e painéis que pedem toque.

- **Palavras-chave:** tátil, sereno, físico
- **Parece com:** painel de termostato, mesa de som, app de casa conectada, controle remoto bem desenhado, ficha de produto de eletrônico
- **Nunca parece com:** o neumorfismo de 2020 (sombras cinza que somem e botões que não se distinguem do fundo), plástico brilhante, interface com bordas de 1 px

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#DFE4EB` | Fundo da página. |
| surface | `--ds-surface` | `#DFE4EB` | a chapa. São literalmente o mesmo valor; a profundidade vem só das sombras. |
| surface-2 | `--ds-surface-2` | `#D6DBE3` | o fundo dos poços (campos, trilhos de slider, bacia de tabela), 2,2 pontos de luminosidade abaixo da chapa. |
| text | `--ds-text` | `#262E3B` | 10,7:1 na chapa e 9,8:1 no poço. |
| text-muted | `--ds-text-muted` | `#4E5664` | legendas e apoio, 5,8:1 na chapa e 5,3:1 no poço. |
| accent | `--ds-accent` | `#3655CD` | azul de mostrador. Um controle colorido usa as mesmas duas camadas de sombra com `surface` trocada por `accent`, então ele sai da chapa como peça azul. Rótulo branco a 6,3:1. Como texto, `accent-text` `#2D4BC0` (5,7:1). |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#2D4BC0` | Links e destaque em texto. |
| focus | `--ds-focus` | `#2A45C2` | Anel de foco do teclado. |
| line | `--ds-line` | `#C3CAD5` | fio gravado de tabelas e divisores, sempre em par com um fio branco a 90 % logo abaixo, para parecer cortado na chapa. |
| line-strong | `--ds-line-strong` | `#6F7A8A` | bordas de campo e de controles fora do relevo (3,4:1). A linha de contato do relevo não usa um papel fixo: ela sai da própria chapa (veja Elevation & Depth) e mede 4,0:1 no claro. |
| success | `--ds-success` | `#0B6B33` | Sucesso. |
| danger | `--ds-danger` | `#AE1230` | Erro. |
| warning | `--ds-warning` | `#b37407` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#3655CD` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#B0461C` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#0B6E64` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7A3FB0` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7D5A00` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#252A32` | Fundo da página. |
| surface | `--ds-surface` | `#252A32` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#20252C` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#E6ECF3` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#AAB2BD` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#82A6FF` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#121826` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#8EB0FF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#92B8FF` | Anel de foco do teclado. |
| line | `--ds-line` | `#363C46` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7A818D` | Bordas de campos e controles. |
| success | `--ds-success` | `#69D98D` | Sucesso. |
| danger | `--ds-danger` | `#FF8A8A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#82A6FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#F59A6B` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#4FCFB6` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#C79BFF` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#E8C25A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Nunito Sans | `clamp(3rem, 1.1rem + 8vw, 8rem)` | 800 | 0.92 | -0.045em | none |
| Título de seção (`headline`) | Nunito Sans | `clamp(1.9rem, 1.2rem + 2.6vw, 3.25rem)` | 800 | 1.04 | -0.03em | none |
| Título (`title`) | Nunito Sans | `clamp(1.15rem, 1rem + 0.6vw, 1.45rem)` | 600 | 1.25 | -0.01em | none |
| Corpo (`body`) | Nunito Sans | `clamp(1rem, 0.965rem + 0.16vw, 1.075rem)` | 400 | 1.62 | normal | none |
| Corpo pequeno (`body-sm`) | Nunito Sans | `0.9rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Nunito Sans | `0.76rem` | 600 | 1.3 | 0.16em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `10px`, md `22px`, lg `30px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `-0.88px -0.88px 0.8px 0 oklab(from var(--ds-background) calc(l + .38) calc(a * .5) calc(b * .5)), 0.88px 0.88px 0.8px 0 oklab(from var(--ds-background) calc(l - .38) calc(a * 1.2) calc(b * 1.2)), -9.19px -9.19px 24.7px 0 oklab(from var(--ds-background) calc(l + .12) a b / .78), 9.19px 9.19px 24.7px 0 oklab(from var(--ds-background) calc(l - .26) calc(a * 1.3) calc(b * 1.3) / .55)`; sobreposição `-0.88px -0.88px 0.8px 0 oklab(from var(--ds-background) calc(l + .38) calc(a * .5) calc(b * .5)), 0.88px 0.88px 0.8px 0 oklab(from var(--ds-background) calc(l - .38) calc(a * 1.2) calc(b * 1.2)), -14.14px -14.14px 38px 0 oklab(from var(--ds-background) calc(l + .12) a b / .78), 14.14px 14.14px 38px 0 oklab(from var(--ds-background) calc(l - .26) calc(a * 1.3) calc(b * 1.3) / .55)`
- **Seção:** `140px` (no celular `76px`); largura máxima `1160px`; margem lateral `clamp(16px, 4.2vw, 44px)`; vão entre cartões `30px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `130ms`, toque `100ms`, revelação `600ms`, entrada `950ms`, escalonamento `55ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 28px` | `-0.88px -0.88px 0.8px 0 oklab(from var(--ds-background) calc(l + .38) calc(a * .5) calc(b * .5)), 0.88px 0.88px 0.8px 0 oklab(from var(--ds-background) calc(l - .38) calc(a * 1.2) calc(b * 1.2)), -3.54px -3.54px 9.5px 0 oklab(from var(--ds-background) calc(l + .12) a b / .78), 3.54px 3.54px 9.5px 0 oklab(from var(--ds-background) calc(l - .26) calc(a * 1.3) calc(b * 1.3) / .55)` |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `15px 28px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `30px` | `none` |
| Campo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 18px` | `none` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `6px 14px` | `-0.88px -0.88px 0.8px 0 oklab(from var(--ds-background) calc(l + .38) calc(a * .5) calc(b * .5)), 0.88px 0.88px 0.8px 0 oklab(from var(--ds-background) calc(l - .38) calc(a * 1.2) calc(b * 1.2)), -2.12px -2.12px 5.7px 0 oklab(from var(--ds-background) calc(l + .12) a b / .78), 2.12px 2.12px 5.7px 0 oklab(from var(--ds-background) calc(l - .26) calc(a * 1.3) calc(b * 1.3) / .55)` |
| Navegação | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `10px 12px 10px 24px` | `-0.88px -0.88px 0.8px 0 oklab(from var(--ds-background) calc(l + .38) calc(a * .5) calc(b * .5)), 0.88px 0.88px 0.8px 0 oklab(from var(--ds-background) calc(l - .38) calc(a * 1.2) calc(b * 1.2)), -3.54px -3.54px 9.5px 0 oklab(from var(--ds-background) calc(l + .12) a b / .78), 3.54px 3.54px 9.5px 0 oklab(from var(--ds-background) calc(l - .26) calc(a * 1.3) calc(b * 1.3) / .55)` |

## Faça

- mantenha a linha de contato sempre ligada; é ela que passa 3:1.
- relevo em controles, conteúdo plano. Foto entra em poço, nunca colada por cima.
- uma luz só, no mesmo ângulo, para a página inteira.

## Não faça

- duas luzes, sombras coloridas, brilho de plástico.
- animar `box-shadow` ou o ângulo da luz durante a rolagem.
- texto em relevo, ou estado desligado só por opacidade.
- cartões dentro de cartões, todos extrudados.

## Tom de voz

Concreta e calma, com verbo de ação e número. CTAs: "Quero o termostato", "Ajustar agora", "Ver a ficha técnica".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="relevo" data-mw-mode="light" data-mw-material="relief" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;800&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=relevo&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=relevo&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

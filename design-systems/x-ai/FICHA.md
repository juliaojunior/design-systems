# xAI (`x-ai`)

> Preto de ponta a ponta, títulos enormes em peso 400 e rótulos em mono caixa alta. Toda ação é uma pílula de contorno branco translúcido.

**Estilo de marca.** Este sistema recria o visual da marca xAI como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (xAI) |
| Família | Produto escuro |
| Tags | escuro, sans, mono, pílula, sóbrio |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Geist (display; pesos 400); Geist Mono (mono; pesos 400) |

## Caráter

xAI. Preto quase absoluto de ponta a ponta, títulos enormes em peso 400 com tracking apertado, rótulos em mono caixa alta e pílulas de contorno branco translúcido como única forma de ação.

- **Palavras-chave:** preciso, esparso, cósmico
- **Parece com:** página de anúncio de um laboratório de pesquisa, painel de missão espacial, documentação técnica à noite
- **Nunca parece com:** landing com depoimentos coloridos, painel claro de SaaS, página com botões cheios em toda parte

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0a0a0a` | a única superfície de página. Não existe modo claro. |
| surface | `--ds-surface` | `#191919` | o carvão dos cartões de conteúdo e produto, sempre com fio de 1 px. |
| surface-2 | `--ds-surface-2` | `#1a1c20` | o "canvas soft" da referência, em campos e itens de menu em foco. |
| text | `--ds-text` | `#ffffff` | todo texto e todo título, branco puro como na referência (19,8:1). |
| text-muted | `--ds-text-muted` | `#7e8288` | o cinza "mute" (`#7d8187`) clareou um ponto (ΔE 0,4) para passar de 4,5:1 no cartão; media 4,49:1. |
| accent | `--ds-accent` | `#ffffff` | a pílula branca cheia, rara (uma por tela), com rótulo `#0a0a0a`. Link e accent-text também são brancos: a marca não tem cor de ação. |
| on-accent | `--ds-on-accent` | `#0a0a0a` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#ffffff` | Links e destaque em texto. |
| focus | `--ds-focus` | `#ffffff` | Anel de foco do teclado. |
| line | `--ds-line` | `#212327` | o fio de 1 px entre seções e em volta dos cartões. |
| line-strong | `--ds-line-strong` | `#5d5d5d` | a borda das pílulas é branco a 25 % (`rgb(255 255 255 / .25)`, cerca de `#484848` na tela), que mede 2,2:1. Ela continua nos botões e selos; borda de campo e controle sobe até `#5d5d5d`, o menor passo que mede 3:1. |
| success | `--ds-success` | `#58c98b` | a referência não tem paleta semântica; os dois foram escolhidos para ler no preto e ficar fora da paleta de pôr do sol. |
| danger | `--ds-danger` | `#ff6b5b` | a referência não tem paleta semântica; os dois foram escolhidos para ler no preto e ficar fora da paleta de pôr do sol. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#a0c3ec` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#ff7a17` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#c4b5fd` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#ffc285` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7c3aed` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Geist | `clamp(3rem, 1.2rem + 5.6vw, 6rem)` | 400 | 1 | -0.025em | none |
| Título de seção (`headline`) | Geist | `clamp(2.25rem, 1.6rem + 2vw, 3rem)` | 400 | 1 | -0.025em | none |
| Título (`title`) | Geist | `clamp(1.25rem, 1.05rem + 0.6vw, 1.5rem)` | 400 | 1.2 | -0.015em | none |
| Corpo (`body`) | Geist | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Geist | `0.875rem` | 400 | 1.43 | normal | none |
| Rótulo (`label`) | Geist Mono | `0.8125rem` | 400 | 1.4 | 0.1em | uppercase |
| Mono (`mono`) | Geist Mono | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `8px`, lg `8px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 0 0 1px rgb(var(--ds-text-rgb) / .1)`
- **Seção:** `64px` (no celular `48px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 24px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `150ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `10px 18px` | `1px solid var(--ds-accent)` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `10px 18px` | `1px solid rgb(var(--ds-text-rgb) / .25)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | `1px solid rgb(var(--ds-text-rgb) / .25)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- mantenha `#0a0a0a` como a única superfície de página.
- títulos em peso 400 com tracking negativo; o aperto é a voz.
- pílula em todo elemento interativo; contorno translúcido no lugar de botão cheio.
- rótulo mono em caixa alta antes de cada título de seção, e em números de métrica.

## Não faça

- modo claro, negrito, sombra, botão cheio em série, cor de pôr do sol em botão ou texto corrido.
- trocar a Geist por uma sans genérica sem o tracking negativo.

## Tom de voz

Frases curtas, declarativas, sem adjetivo de venda e sem exclamação. Registro de comunicado técnico: diz o que foi feito e o que muda. Números em algarismos, com unidade e precisão ("84.210", "18%", "2 min"), muitas vezes em mono. Chamadas de duas ou três palavras: "Começar", "Ler o anúncio", "Ver documentação".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="x-ai" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Geist:wght@400&family=Geist+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=x-ai&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=x-ai&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/x.ai/DESIGN.md (licença MIT). Usado: papéis de cor (tela quase preta, cartão carvão, fios, branco e a paleta de pôr do sol e crepúsculo), hierarquia tipográfica (display 400 com tracking negativo, mono caixa alta nos rótulos), raios, espaçamento e anatomia dos componentes; o horizonte ao entardecer do motivo

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

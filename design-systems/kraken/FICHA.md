# Kraken (`kraken`)

> Branco limpo, roxo intenso no botão e no link, títulos em negrito com tracking negativo. Botões de canto de 12 px e sombras que mal aparecem.

**Estilo de marca.** Este sistema recria o visual da marca Kraken como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Kraken) |
| Família | Finanças |
| Tags | roxo, claro, cripto, negrito, confiável |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | IBM Plex Sans (display; pesos 400, 600, 700) |

## Caráter

Kraken. O estilo visual da Kraken. Branco limpo, tinta quase preta, um roxo intenso no botão e no link, títulos em negrito 700 com tracking negativo, botões de canto de 12 px (nunca pílula) e sombras que mal aparecem.

- **Palavras-chave:** confiável, firme, limpo
- **Parece com:** corretora de cripto regulada, plataforma de investimento, painel de conta com números claros
- **Nunca parece com:** página de cripto neon no escuro, app lúdico, editorial de revista

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o branco da página e dos cartões. **surface `#F6F7F8`**: o cinza do botão secundário da referência (`#9497A9` a 8 %) em valor sólido, para faixas alternadas. |
| surface | `--ds-surface` | `#F6F7F8` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#ECE5FE` | o roxo a 16 % em valor sólido, fundo do botão em tom e de destaques. |
| text | `--ds-text` | `#101114` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#686B82` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#7132F5` | o roxo, em botão, link e palavra em destaque. Rótulo branco a 6,0:1; como texto, 6,0:1 no branco e 4,95:1 no roxo em tom. O roxo escuro `#5741D8` é a borda do botão vazado. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#7132F5` | Links e destaque em texto. |
| focus | `--ds-focus` | `#7132F5` | Anel de foco do teclado. |
| line | `--ds-line` | `#DEDEE5` | os fios. **line-strong `#8F92A4`**: o cinza azulado `#9497A9` um passo mais escuro, para chegar a 3:1 em campos. |
| line-strong | `--ds-line-strong` | `#8F92A4` | Bordas de campos e controles. |
| success | `--ds-success` | `#149E61` | o verde da marca. **danger `#D32F45`**: a referência não traz vermelho; este é deste sistema. |
| danger | `--ds-danger` | `#D32F45` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#7132F5` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#101114` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#149E61` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#686B82` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#026B3F` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | IBM Plex Sans | `clamp(2.25rem, 1.5rem + 2.2vw, 3rem)` | 700 | 1.17 | -0.02em | none |
| Título de seção (`headline`) | IBM Plex Sans | `clamp(1.75rem, 1.3rem + 1.3vw, 2.25rem)` | 700 | 1.22 | -0.014em | none |
| Título (`title`) | IBM Plex Sans | `clamp(1.125rem, 1rem + 0.4vw, 1.375rem)` | 600 | 1.2 | normal | none |
| Corpo (`body`) | IBM Plex Sans | `1rem` | 400 | 1.38 | normal | none |
| Corpo pequeno (`body-sm`) | IBM Plex Sans | `0.875rem` | 400 | 1.43 | normal | none |
| Rótulo (`label`) | IBM Plex Sans | `0.8125rem` | 600 | 1.33 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `12px`, lg `16px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 4px rgb(16 24 40 / .04), 0 4px 24px rgb(0 0 0 / .03)`; sobreposição `0 24px 64px -16px rgb(var(--ds-text-rgb) / .22)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 40px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.2,.8,.2,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `13px 16px` | - |
| Botão secundário | `var(--ds-surface-2)` | `var(--ds-accent-text)` | `var(--ds-radius-md)` | `13px 16px` | `none` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `#EDEDF0` | `#484B5E` | `var(--ds-radius-sm)` | `4px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- roxo `#7132F5` no botão principal e nos links.
- canto de 12 px em todo botão; cartões com 16 px.
- títulos em 700 com tracking negativo; corpo em 400.
- sombras quase invisíveis; fio de 1 px separa melhor que sombra.

## Não faça

- botão em pílula, roxos fora da escala da marca, gradiente roxo.
- cinza azulado claro `#9497A9` em texto.

## Tom de voz

Tom direto e confiável, frases curtas, sem euforia de cripto. Segunda pessoa. Números com sinal, unidade e duas casas ("R$ 84.210,00", "+1,24 %", "taxa de 0,40 %"). Títulos que dizem o benefício em até sete palavras; CTAs de duas: "Criar conta", "Começar agora", "Ver preços".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="kraken" data-mw-mode="light" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- Fontes: <https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=kraken&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=kraken&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/kraken/DESIGN.md (licença MIT). Usado: paleta (roxo e seus tons, tinta, cinzas azulados, fio, verde de sucesso), hierarquia tipográfica (títulos 700 com tracking negativo, corpo 400 e 500), família de reserva dos títulos (IBM Plex Sans), raios, sombras sussurradas e descrição dos botões e selos

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

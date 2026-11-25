# Uber (`uber`)

> Preto e branco puros, títulos geométricos 700 em sentença comum, pílula preta em toda ação e um cartão de pedido flutuando no hero.

**Estilo de marca.** Este sistema recria o visual da marca Uber como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Uber) |
| Família | Minimalista |
| Tags | sans, claro, mobilidade, monocromático, pílula |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Manrope (display; pesos 400, 500, 700) |

## Caráter

Uber. Dueto de preto e branco com cinza de chip, sans geométrica 700 em sentença comum, pílula em toda ação, cartões de 16 px e faixas pretas que viram a polaridade da página.

- **Palavras-chave:** direto, urbano, engenheirado
- **Parece com:** página de serviço de mobilidade, cadastro de motorista, app de entrega
- **Nunca parece com:** página colorida com ilustração alegre, editorial em serifa, painel com gradiente

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | a página. |
| surface | `--ds-surface` | `#EFEFEF` | o cinza de chip, de campo e de cartão discreto. É o único "tom" além de preto e branco. |
| surface-2 | `--ds-surface-2` | `#E2E2E2` | o cinza de toque, estado pressionado das pílulas brancas e divisor de linhas de tabela. |
| text | `--ds-text` | `#000000` | títulos e corpo, 21:1. |
| text-muted | `--ds-text-muted` | `#5E5E5E` | legendas, apoio, subtítulos. 6,5:1 no branco e 5,6:1 no cinza de chip. |
| accent | `--ds-accent` | `#000000` | a marca não tem cor de acento; o preto é a conversão. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | a marca não tem cor de acento; o preto é a conversão. |
| accent-text | `--ds-accent-text` | `#000000` | Links e destaque em texto. |
| focus | `--ds-focus` | `#000000` | anel preto de 2 px; sobre a faixa preta, o anel vira branco. |
| line | `--ds-line` | `#E2E2E2` | fio entre linhas e borda de campo. |
| line-strong | `--ds-line-strong` | `#5E5E5E` | fio entre linhas e borda de campo. |
| success | `--ds-success` | `#05944F` | Sucesso. |
| danger | `--ds-danger` | `#E11900` | Erro. |
| warning | `--ds-warning` | `#bc7a08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#000000` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#0000EE` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#4B4B4B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#767676` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#05944F` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Manrope | `clamp(2.25rem, 1.55rem + 2.6vw, 3.5rem)` | 700 | 1.2 | 0 | none |
| Título de seção (`headline`) | Manrope | `clamp(1.75rem, 1.4rem + 1.2vw, 2.25rem)` | 700 | 1.22 | 0 | none |
| Título (`title`) | Manrope | `clamp(1.25rem, 1.15rem + 0.4vw, 1.5rem)` | 700 | 1.33 | 0 | none |
| Corpo (`body`) | Manrope | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Manrope | `0.875rem` | 400 | 1.43 | normal | none |
| Rótulo (`label`) | Manrope | `0.75rem` | 500 | 1.33 | 0.04em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `12px`, lg `16px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 4px 16px rgb(var(--ds-text-rgb) / .16)`; sobreposição `0 4px 16px rgb(var(--ds-text-rgb) / .16)`
- **Seção:** `64px` (no celular `40px`); largura máxima `1200px`; margem lateral `clamp(16px, 3vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `600ms`, entrada `850ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `12px 20px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 20px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `8px 16px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `8px 0` | `none` |

## Faça

- uma pílula preta por tela; o resto em cinza de chip ou branco.
- títulos 700 em sentença comum, sem tracking.
- faixas pretas no meio da página para virar o ritmo.

## Não faça

- segunda cor de marca (laranja, azul, verde) na interface.
- sombra em todo cartão; plano é o padrão.
- caixa alta em título, rótulo de botão em 700.

## Tom de voz

Direta e funcional: imperativo, frases curtas, nada de adjetivo. Títulos de três a seis palavras em sentença comum ("Vá para onde quiser", "Ganhe no seu horário"). Números concretos e locais ("em 4 min", "R$ 18,90", "24 h por dia"). Botões de uma ou duas palavras: "Começar", "Ver preços", "Cadastrar". Nenhum slogan da marca de referência.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="uber" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=uber&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=uber&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/uber/DESIGN.md (licença MIT). Usado: papéis de cor (preto, branco, cinzas de chip e de toque, cinzas de texto, azul de link), hierarquia tipográfica, a pílula como forma única, raios, espaçamento, os três níveis de sombra, faixas pretas, cartão de pedido e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

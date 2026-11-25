# Sentry (`sentry`)

> Violeta meia-noite com a palavra-chave marcada em verde-limão, display gorducho e botões em caixa alta. Um céu estrelado discreto no hero e um rabisco limão entre seções.

**Estilo de marca.** Este sistema recria o visual da marca Sentry como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Sentry) |
| Família | Tecnologia |
| Tags | escuro, violeta, limão, sans, software, irreverente |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Cor de destaque |
| Fontes | Bricolage Grotesque (display; pesos 600, 700); Rubik (body; pesos 400, 500, 700) |

## Caráter

Sentry. Console de depuração de jaqueta de couro. Violeta meia-noite, a palavra-chave marcada em verde-limão como realce de sintaxe, display gorducho, botões em caixa alta e um céu estrelado no hero.

- **Palavras-chave:** irreverente, técnico, noturno, direto
- **Parece com:** ferramenta de observabilidade com personalidade, página de produto para quem lê stack trace, revista de cultura dev
- **Nunca parece com:** SaaS corporativo azul, landing pastel, painel neon genérico

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#1F1633` | a meia-noite violeta do hero e das páginas de produto. É também a tinta do texto no modo claro. |
| surface | `--ds-surface` | `#150F23` | cartões, blocos de código e o plano em destaque, um passo mais fundo que o fundo. **surface-2 `#422082`**: o violeta profundo dos cartões de destaque e dos selos. |
| surface-2 | `--ds-surface-2` | `#422082` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | 17,2:1. **text-muted `#BDB8C0`**: legendas e valores de tabela no escuro, 8,8:1. |
| text-muted | `--ds-text-muted` | `#BDB8C0` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FFFFFF` | no escuro, o botão principal é branco com rótulo meia-noite (17,2:1) e um halo de meia-noite em volta. A faixa final da página fica branca. |
| on-accent | `--ds-on-accent` | `#1F1633` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFFFFF` | links em branco com sublinhado; a mudança de cor não é o sinal, o sublinhado é. |
| focus | `--ds-focus` | `#9DC1F5` | o único azul do sistema, só no foco. |
| line | `--ds-line` | `#362D59` | fio de cartão no escuro. **line-strong `#79628C`**: o violeta médio da referência, 3,2:1, na borda de campo. |
| line-strong | `--ds-line-strong` | `#79628C` | Bordas de campos e controles. |
| success | `--ds-success` | `#C2EF4E` | Sucesso. |
| danger | `--ds-danger` | `#FA7FAA` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#C2EF4E` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FA7FAA` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#9DC1F5` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#6A5FC1` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#BDB8C0` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | Fundo da página. |
| surface | `--ds-surface` | `#FFFFFF` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#F0F0F0` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#1F1633` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#79628C` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#150F23` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#6A5FC1` | Links e destaque em texto. |
| focus | `--ds-focus` | `#3B82F6` | Anel de foco do teclado. |
| line | `--ds-line` | `#E5E7EB` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#94949D` | Bordas de campos e controles. |
| success | `--ds-success` | `#7C9932` | Sucesso. |
| danger | `--ds-danger` | `#D66D91` | Erro. |
| warning | `--ds-warning` | `#ce8509` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#7C9932` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D66D91` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#3B82F6` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#6A5FC1` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#79628C` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Bricolage Grotesque | `clamp(2.75rem, 1.2rem + 5.4vw, 5.5rem)` | 700 | 1.08 | -0.01em | none |
| Título de seção (`headline`) | Bricolage Grotesque | `clamp(2rem, 1.3rem + 2.6vw, 3.75rem)` | 600 | 1.1 | -0.005em | none |
| Título (`title`) | Rubik | `clamp(1.25rem, 1.1rem + 0.6vw, 1.5rem)` | 500 | 1.25 | normal | none |
| Corpo (`body`) | Rubik | `1rem` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Rubik | `0.875rem` | 400 | 1.43 | normal | none |
| Rótulo (`label`) | Rubik | `0.8125rem` | 500 | 1.4 | 0.04em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 10px 15px -3px rgb(0 0 0 / .1), 0 4px 6px -4px rgb(0 0 0 / .1)`; sobreposição `0 8px 24px rgb(0 0 0 / .18)`
- **Seção:** `96px` (no celular `48px`); largura máxima `1152px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `220ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `12px 18px` | `0 0 8px 6px rgb(var(--ds-surface-rgb) / 1)` |
| Botão secundário | `rgb(var(--ds-text-rgb) / .14)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `12px 18px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-xs)` | `4px 8px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `8px 0` | `1px solid var(--ds-line)` |

## Faça

- uma palavra-chave por título no chip limão.
- botões e eyebrows em caixa alta com tracking leve.
- o plano em destaque invertido para a meia-noite.
- o rabisco limão no lugar do fio entre seções.

## Não faça

- limão em fundo de botão ou em texto corrido, um terceiro acento (laranja, amarelo, verde-água), sombra em cartão no escuro, botão principal em violeta.

## Tom de voz

Irreverente e técnica, como um dev sênior explicando um bug: frases curtas, de 5 a 12 palavras, com uma ponta de humor seco e sem exclamação em excesso. A palavra que importa vai para o chip. Números exatos, em algarismos ("3 erros por minuto", "p95 de 240 ms"). CTAs em caixa alta, curtos: "COMEÇAR", "VER DEMO", "FALAR COM VENDAS".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="sentry" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700&family=Rubik:wght@400;500;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=sentry&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=sentry&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/sentry/DESIGN.md (licença MIT). Usado: paleta (meia-noite, violetas, limão, rosa, fios, foco), hierarquia tipográfica com Rubik e substitutas de display, raios, espaçamento, elevação, componentes, o realce em limão, o céu estrelado, o rabisco do rodapé e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

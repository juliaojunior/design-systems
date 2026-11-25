# Supabase (`supabase`)

> Quase preto neutro e um verde esmeralda único, com rótulo escuro no botão. Sans geométrica de peso médio e a segunda linha do título em verde.

**Estilo de marca.** Este sistema recria o visual da marca Supabase como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Supabase) |
| Família | Tecnologia |
| Tags | escuro, verde, sans, software, banco de dados |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Cor de destaque |
| Fontes | Figtree (display; pesos 400, 500) |

## Caráter

Supabase. Banco de dados para desenvolvedores em quase preto neutro, um verde esmeralda único na ação com rótulo escuro, sans geométrica humanista de peso médio e painéis de produto empilhados.

- **Palavras-chave:** técnico, limpo, aberto, direto
- **Parece com:** documentação de banco de dados, painel de projeto, página de produto para desenvolvedores
- **Nunca parece com:** landing com gradiente atmosférico, página editorial com serifa, varejo colorido

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#1C1C1C` | os dois tons noturnos da referência. **surface-2 `#2A2A2A`** e **line `#2E2E2E`**: **valores derivados**, um e dois passos acima no mesmo cinza neutro, porque a referência não traz fio escuro. |
| surface | `--ds-surface` | `#202020` | os dois tons noturnos da referência. **surface-2 `#2A2A2A`** e **line `#2E2E2E`**: **valores derivados**, um e dois passos acima no mesmo cinza neutro, porque a referência não traz fio escuro. |
| surface-2 | `--ds-surface-2` | `#2A2A2A` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | 17,0:1. **text-muted `#9A9A9A`**: o cinza terciário da referência, 6,1:1 no fundo e 5,8:1 em surface. |
| text-muted | `--ds-text-muted` | `#9A9A9A` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#3ECF8E` | a esmeralda, com rótulo `#171717` a 9,0:1. **accent-text** e **focus** também na esmeralda (8,5:1). |
| on-accent | `--ds-on-accent` | `#171717` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#3ECF8E` | Links e destaque em texto. |
| focus | `--ds-focus` | `#3ECF8E` | Anel de foco do teclado. |
| line | `--ds-line` | `#2E2E2E` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#707070` | o cinza de apoio da referência, 3,4:1 no fundo, nas bordas de campo. |
| success | `--ds-success` | `#3ECF8E` | Sucesso. |
| danger | `--ds-danger` | `#FF2201` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#24B47E` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FFDB13` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#6D59C4` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#CA0B84` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FF2201` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | Fundo da página. |
| surface | `--ds-surface` | `#FAFAFA` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#EDEDED` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#171717` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#707070` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#3ECF8E` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#171717` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#278259` | Links e destaque em texto. |
| focus | `--ds-focus` | `#278259` | Anel de foco do teclado. |
| line | `--ds-line` | `#DFDFDF` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#949494` | Bordas de campos e controles. |
| success | `--ds-success` | `#278259` | Sucesso. |
| danger | `--ds-danger` | `#E2005A` | Erro. |
| warning | `--ds-warning` | `#c98208` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#31A470` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#A78F0C` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#644FC1` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#C7007E` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FF2201` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Figtree | `clamp(2.75rem, 1.5rem + 4.2vw, 4rem)` | 500 | 1.1 | -0.03em | none |
| Título de seção (`headline`) | Figtree | `clamp(2rem, 1.4rem + 2vw, 3rem)` | 500 | 1.1 | -0.03em | none |
| Título (`title`) | Figtree | `clamp(1.25rem, 1.1rem + 0.5vw, 1.375rem)` | 500 | 1.2 | -0.01em | none |
| Corpo (`body`) | Figtree | `clamp(1rem, 0.97rem + 0.12vw, 1.0625rem)` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Figtree | `0.875rem` | 400 | 1.45 | normal | none |
| Rótulo (`label`) | Figtree | `0.8125rem` | 500 | 1.3 | 0.01em | none |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `6px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 8px 24px rgb(0 0 0 / .16)`; sobreposição `0 16px 48px rgb(0 0 0 / .24)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `10px 16px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 16px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `rgb(var(--ds-accent-rgb) / .16)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `3px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .9)` | `var(--ds-text)` | - | `8px 0` | `1px solid var(--ds-line)` |

## Faça

- esmeralda só no botão, no selo de novidade e na palavra em destaque.
- rótulo escuro no botão verde, sempre.
- título em 500 com tracking negativo.
- o produto como imagem, em painéis empilhados de 12 px.

## Não faça

- verde como fundo de seção, segundo acento de sistema, botão em pílula, título em 600, gradiente atmosférico no hero, texto branco no verde.

## Tom de voz

Direta e técnica, frases de 6 a 14 palavras. Títulos em duas linhas curtas, a primeira com o que o usuário faz hoje e a segunda, em verde, com até onde aquilo chega; as palavras são sempre do usuário. Números em algarismos ("500 MB", "50.000 usuários"). CTAs: "Começar projeto", "Ver documentação", "Falar com vendas".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="supabase" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Figtree:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=supabase&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=supabase&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/supabase/DESIGN.md (licença MIT). Usado: paleta (esmeralda, escala de cinzas, superfícies noturnas e claras, acentos de gráfico), hierarquia tipográfica, raios, espaçamento, elevação, componentes e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

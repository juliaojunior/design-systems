# Airbnb (`airbnb`)

> Branco generoso, tinta quase preta e um rosa-coral só nas ações; sans geométrica amigável em pesos modestos, cantos de 14 px e uma sombra leve e única.

**Estilo de marca.** Este sistema recria o visual da marca Airbnb como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Airbnb) |
| Família | Minimalista |
| Tags | sans, claro, viagem, coral, fotografia |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Figtree (display; pesos 400, 600, 700) |

## Caráter

Airbnb. Mercado de viagem generoso em branco, tinta #222 e um único rosa-coral nas ações; sans geométrica amigável em pesos modestos, cantos macios e uma única sombra leve.

- **Palavras-chave:** acolhedor, generoso, confiável
- **Parece com:** página de reserva, guia de hospedagem, vitrine de experiências
- **Nunca parece com:** painel técnico escuro, página de banco, cartaz de liquidação

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | a marca não tem modo escuro na web pública; cartão é branco sobre branco, separado pelo fio e pela sombra. |
| surface | `--ds-surface` | `#FFFFFF` | a marca não tem modo escuro na web pública; cartão é branco sobre branco, separado pelo fio e pela sombra. |
| surface-2 | `--ds-surface-2` | `#F7F7F7` | o cinza mais leve, para faixas de filtro, campos desativados e fundos de ícone. |
| text | `--ds-text` | `#222222` | a tinta de títulos, corpo, links de navegação e até das estrelas de avaliação (nunca amarelas). 15,9:1. |
| text-muted | `--ds-text-muted` | `#6A6A6A` | subtítulos, abas inativas, metadados. 5,4:1. |
| accent | `--ds-accent` | `#E00B41` | o coral da marca, `#FF385C`, mede só 3,52:1 com rótulo branco. O sistema usa o tom que a própria referência dá ao estado pressionado, `#E00B41`: 4,89:1 com branco, folga que o passo mínimo (`#E8154A`, 4,53:1) não dava. Como texto (`accent-text`) é o mesmo tom. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#E00B41` | Links e destaque em texto. |
| focus | `--ds-focus` | `#222222` | Anel de foco do teclado. |
| line | `--ds-line` | `#DDDDDD` | o fio padrão de cartões e divisores; o cinza mais forte da referência (`#929292`, 3,1:1) desenha borda de campo. O `#C1C1C1` da referência não chega a 3:1. |
| line-strong | `--ds-line-strong` | `#929292` | o fio padrão de cartões e divisores; o cinza mais forte da referência (`#929292`, 3,1:1) desenha borda de campo. O `#C1C1C1` da referência não chega a 3:1. |
| success | `--ds-success` | `#008304` | Sucesso. |
| danger | `--ds-danger` | `#C13515` | o vermelho de erro da referência, distinto do coral, 5,5:1. |
| warning | `--ds-warning` | `#ce8509` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#FF385C` | o coral original volta inteiro onde só precisa de 3:1, como série principal de gráfico e marca de mapa. Seguem tinta `#222222`, o roxo `#460479` e o azul `#428BFF` da referência e um verde `#008304` (fora da referência, que não documenta gráficos nem sucesso), que também é `success`. |
| data-2 | `--ds-data-2` | `#222222` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#460479` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#428BFF` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#008304` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Figtree | `clamp(2.5rem, 1.6rem + 3.2vw, 4rem)` | 700 | 1.08 | -0.02em | none |
| Título de seção (`headline`) | Figtree | `clamp(1.75rem, 1.4rem + 1.2vw, 2.25rem)` | 700 | 1.2 | -0.01em | none |
| Título (`title`) | Figtree | `clamp(1.125rem, 1.05rem + 0.3vw, 1.25rem)` | 600 | 1.2 | -0.009em | none |
| Corpo (`body`) | Figtree | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Figtree | `0.875rem` | 400 | 1.43 | normal | none |
| Rótulo (`label`) | Figtree | `0.75rem` | 600 | 1.33 | 0 | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `14px`, lg `20px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px rgb(0 0 0 / .02), 0 2px 6px rgb(0 0 0 / .04), 0 4px 8px rgb(0 0 0 / .1)`; sobreposição `0 0 0 1px rgb(0 0 0 / .02), 0 2px 6px rgb(0 0 0 / .04), 0 4px 8px rgb(0 0 0 / .1)`
- **Seção:** `64px` (no celular `48px`); largura máxima `1280px`; margem lateral `clamp(24px, 5vw, 80px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.2,0,0,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `14px 24px` | - |
| Botão secundário | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 23px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 12px` | `1px solid var(--ds-line)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `14px 0` | `1px solid var(--ds-line)` |

## Faça

- deixe nove partes de branco e tinta para cada parte de coral.
- arredonde tudo o que se toca; use a sombra única em cartões e menus, e nenhuma outra.
- estrelas e notas em tinta, nunca em amarelo.

## Não faça

- coral em ícone decorativo, em mais de um botão por tela ou em fundo grande; a única área coral é a faixa final de chamada, uma por página.
- pesos 800 ou 900, títulos gritando; a foto carrega o peso.
- roxo e magenta das submarcas como acento da página.

## Tom de voz

Tom de anfitrião: frases curtas e calorosas, segunda pessoa, verbos de convite ("Encontre", "Reserve", "Conheça"). Títulos em sentença comum, sem ponto final. Números concretos e locais ("4,9 de 5", "a 3 km da praia", "R$ 420 por noite"), preço sempre com período. Sem jargão, sem exclamação em série. CTAs: "Reservar", "Ver disponibilidade", "Falar com o anfitrião". Nenhum slogan da marca de referência.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="airbnb" data-mw-mode="light" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=airbnb&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=airbnb&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/airbnb/DESIGN.md (licença MIT). Usado: papéis de cor (branco, tinta, cinzas, fios, o coral e seus tons, roxo e magenta das submarcas, azul jurídico, vermelho de erro), hierarquia tipográfica, raios, espaçamento, a sombra única e a anatomia dos componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

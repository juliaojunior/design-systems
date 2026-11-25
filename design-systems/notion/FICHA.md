# Notion (`notion`)

> Branco limpo, tinta quase preta e Inter seminegrito; botão roxo retangular e notas coloridas soltas em volta do produto.

**Estilo de marca.** Este sistema recria o visual da marca Notion como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Notion) |
| Família | Minimalista |
| Tags | claro, sans, produtividade, roxo, pastel |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Inter (display; pesos 400, 500, 600) |

## Caráter

Notion. Espaço de trabalho claro e sóbrio, tinta quase preta sobre branco, botão roxo retangular, cartões de 12 px com fio fino e notas coloridas espalhadas em volta do produto.

- **Palavras-chave:** sóbrio, organizado, gentil
- **Parece com:** página de produto de ferramenta de notas, central de modelos, documentação com capricho
- **Nunca parece com:** landing de cassino, painel neon, revista de luxo

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | branco puro, a tela da referência. |
| surface | `--ds-surface` | `#F6F5F4` | cinzas quentes para faixas de seção, tabela de preços e o plano em destaque. Os cartões continuam brancos, com fio. |
| surface-2 | `--ds-surface-2` | `#F0EEEC` | cinzas quentes para faixas de seção, tabela de preços e o plano em destaque. Os cartões continuam brancos, com fio. |
| text | `--ds-text` | `#1A1A1A` | a tinta dos títulos e do corpo, 17,4:1 no branco. |
| text-muted | `--ds-text-muted` | `#5D5B54` | o "slate" da referência, para apoio e legendas, 6,8:1. |
| accent | `--ds-accent` | `#5645D4` | o roxo do botão principal, com rótulo branco a 6,6:1. Só no botão, no plano recomendado e no ponto do gráfico; nunca em texto corrido nem em fundo grande. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#006FD1` | a referência separa o roxo do botão do azul dos links (`#0075DE`). O azul fica para links, rótulos de seção e ícones; ele mede 4,2:1 sobre `surface`, então desci um passo, para `#006FD1` (4,6:1). |
| focus | `--ds-focus` | `#5645D4` | Anel de foco do teclado. |
| line | `--ds-line` | `#E5E3DF` | fio de cartões e divisores. |
| line-strong | `--ds-line-strong` | `#96928B` | borda de campos e do botão secundário. O valor da referência (`#C8C4BE`) mede 1,7:1 no branco; escureci para o primeiro tom da mesma família que passa de 3:1 (3,1:1). |
| success | `--ds-success` | `#16A535` | o verde `#1AAE39` da referência mede 2,9:1 no branco; desci um passo para 3,3:1. **danger `#E03131`** é o da referência. |
| danger | `--ds-danger` | `#E03131` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0075DE` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#DD5B00` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2A9D99` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#A02E6D` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7B3FF2` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0A1530` | Fundo da página. |
| surface | `--ds-surface` | `#1A2A52` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#24366A` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#B3B0A8` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#5645D4` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#4DA3FF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#8F84F2` | Anel de foco do teclado. |
| line | `--ds-line` | `#24366A` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6B7699` | Bordas de campos e controles. |
| success | `--ds-success` | `#1AAE39` | Sucesso. |
| danger | `--ds-danger` | `#FF6B6B` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#4DA3FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FF8A3D` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#3CC2BC` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#FF64C8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#A983FF` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Inter | `clamp(2.5rem, 1.2rem + 4.4vw, 5rem)` | 600 | 1.05 | -0.025em | none |
| Título de seção (`headline`) | Inter | `clamp(2rem, 1.4rem + 2vw, 3rem)` | 600 | 1.15 | -0.012em | none |
| Título (`title`) | Inter | `clamp(1.25rem, 1.15rem + 0.4vw, 1.375rem)` | 600 | 1.3 | normal | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.55 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Inter | `0.875rem` | 500 | 1.3 | 0 | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 24px 48px -8px rgb(15 15 15 / .2)`; sobreposição `0 16px 48px -8px rgb(15 15 15 / .16)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `10px 18px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 18px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `#E6E0F5` | `#391C57` | `var(--ds-radius-sm)` | `3px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- um botão roxo por tela, sempre retangular, e um secundário de fio ao lado.
- cartões brancos com fio fino; os pastel entram em grade, alternando tons.
- notas coloridas pequenas e fios finos em volta da tela do produto, nunca atrás do texto.
- a página leva o nome e a marca do usuário. Nunca o nome, o logotipo, o emblema, a mascote, os slogans, as fotos de produto ou os ícones da marca de referência.

## Não faça

- botões em pílula, roxo em texto corrido, roxo em fundo de seção.
- azul e roxo no mesmo papel: azul é link, roxo é ação.
- sombras grandes em cartões comuns; a sombra funda é só da tela do produto.
- tela de login, de pagamento ou de credenciais que imite a marca de referência.

## Tom de voz

Frases curtas e claras, de 8 a 16 palavras, em tom de colega organizado: "Tudo da sua equipe num lugar só", "Comece com um modelo". Verbos no imperativo nos botões ("Comece grátis", "Agende uma demonstração"). Números por extenso até dez em texto corrido e em algarismos nos dados ("3 planos", "R$ 49,90/mês"). Nada de exclamação nem de gíria.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="notion" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=notion&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=notion&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/notion/DESIGN.md (licença MIT). Usado: paleta (roxo, azul de link, marinho, tons pastel e neutros quentes), hierarquia tipográfica, raios, sombras e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

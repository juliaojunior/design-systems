# Raycast (`raycast`)

> Preto quase puro, fios de 1 px e um botão branco como única ação. Três faixas vermelhas diagonais no topo do hero e Inter com o g alternativo.

**Estilo de marca.** Este sistema recria o visual da marca Raycast como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Raycast) |
| Família | Produto escuro |
| Tags | escuro, produto, vermelho, sans, software |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Inter (display; pesos 400, 500, 600) |

## Caráter

Raycast. A página como extensão da paleta de comandos. Preto quase puro, fios de 1 px, Inter com o g alternativo, um botão branco como única ação e três faixas vermelhas diagonais no topo.

- **Palavras-chave:** rápido, escuro, nativo, preciso
- **Parece com:** página de app para macOS, loja de extensões, lançador de comandos
- **Nunca parece com:** landing clara de consultoria, página editorial com serifa, painel com gradiente roxo

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#07080A` | a tela, preto quase puro e contínuo do hero ao rodapé. |
| surface | `--ds-surface` | `#0D0D0D` | cartões de recurso, de preço e da loja. **surface-2 `#121212`**: o degrau seguinte, para teclas, ícones de app e linha selecionada da paleta. A referência ainda tem `#101111` para campos e o plano em destaque. |
| surface-2 | `--ds-surface-2` | `#121212` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F4F4F6` | títulos, branco levemente acinzentado, 18,2:1. |
| text-muted | `--ds-text-muted` | `#9C9C9D` | metadados, descrições, links do rodapé, 7,3:1 na tela e 7,1:1 em surface. |
| accent | `--ds-accent` | `#FFFFFF` | o botão branco é a ação, com rótulo preto a 21:1. A faixa final da página fica branca com texto preto. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFFFFF` | links e destaques em branco, sublinhados; a marca não tinge texto de interface. |
| focus | `--ds-focus` | `#57C1FF` | o azul informativo da referência no anel de foco. |
| line | `--ds-line` | `#242728` | o fio universal de cartão. O fio translúcido de 16 % contorna o botão secundário. |
| line-strong | `--ds-line-strong` | `#5C5D5E` | borda de campo. **Valor movido**: o fio forte da referência (branco a 16 %) mede 1,6:1 na tela; clareei até o primeiro passo que dá 3:1. |
| success | `--ds-success` | `#59D499` | Sucesso. |
| danger | `--ds-danger` | `#FF6161` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#57C1FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FF6161` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#59D499` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#FFC533` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#9C9C9D` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Inter | `clamp(2.75rem, 1.6rem + 4vw, 4rem)` | 600 | 1.1 | 0 | none |
| Título de seção (`headline`) | Inter | `clamp(2rem, 1.3rem + 2.6vw, 3.5rem)` | 500 | 1.17 | 0.004em | none |
| Título (`title`) | Inter | `clamp(1.125rem, 1rem + 0.5vw, 1.25rem)` | 500 | 1.4 | 0.01em | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | Inter | `0.8125rem` | 500 | 1.4 | 0.02em | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `10px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px rgb(var(--ds-accent-rgb) / .08), 0 12px 32px -12px rgb(var(--ds-on-accent-rgb) / .8)`; sobreposição `0 0 0 1px rgb(var(--ds-accent-rgb) / .1), 0 32px 80px -20px rgb(var(--ds-on-accent-rgb) / .9)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1240px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `150ms`, toque `100ms`, revelação `560ms`, entrada `800ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `10px 18px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 18px` | `1px solid rgb(var(--ds-accent-rgb) / .16)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `#101111` | `var(--ds-text)` | `var(--ds-radius-md)` | `9px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text-muted)` | `var(--ds-radius-xs)` | `3px 8px` | `1px solid var(--ds-line)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `6px 0` | `1px solid var(--ds-line)` |

## Faça

- página inteira no escuro contínuo, com a escada de superfícies para elevar.
- o botão branco em toda ação principal; nenhuma outra cor de ação.
- ligue o ss03 da Inter na página.
- as três faixas vermelhas uma vez, no topo do hero.

## Não faça

- modo claro, sombra em cartão, faixa vermelha repetida mais abaixo, acento de categoria em botão ou texto de interface, padding de 32 px ou mais em cartão.

## Tom de voz

Frases curtas, de 5 a 12 palavras, registro de ferramenta de produtividade: verbo no começo, sem exclamação. Números em algarismos com unidade ("3 teclas", "200 ms", "1.500 extensões"). Atalhos escritos como teclas ("⌘ K"), nunca por extenso. CTAs de uma ou duas palavras: "Baixar", "Instalar", "Ver planos".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="raycast" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=raycast&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=raycast&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/raycast/DESIGN.md (licença MIT). Usado: paleta (escada de superfícies, fios, tintas, acentos de categoria, gradiente das faixas e das teclas), hierarquia tipográfica com o conjunto ss03, raios, espaçamento, componentes e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

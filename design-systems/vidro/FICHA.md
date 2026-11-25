# Vidro (`vidro`)

> Folhas de vidro fosco empilhadas sobre um campo de luz. Leveza de camadas translúcidas.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Profundidade |
| Tags | vidro, camadas, claro, translúcido, app |
| Modos | padrão claro; alternativo escuro |
| Material | Vidro fosco: desfoque do que está atrás; vira sólido com transparência reduzida |
| Movimento | Calmo |
| Destaque nos títulos | Cor de destaque |
| Fontes | Plus Jakarta Sans (display; pesos 400, 600, 800) |

## Caráter

Vidro. Folhas de vidro fosco empilhadas sobre um campo de luz pastel. Profundidade por camadas e contraste resolvido por conta, para apps, produtos digitais e lançamentos que querem parecer leves sem perder a leitura.

- **Palavras-chave:** translúcido, leve, exato
- **Parece com:** app de finanças pessoais calmo, assistente de IA de bolso, lançamento de aplicativo, produto de bem-estar digital
- **Nunca parece com:** o vidro de 2020 (branco a 10 % sobre gradiente roxo saturado, texto que some), painel escuro de neon, cartão cinza sobre fundo liso

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F1F0F7` | porcelana fria, a base debaixo do campo. Sozinha ela nunca aparece: o campo vem sempre por cima. |
| surface | `--ds-surface` | `#FCFBFF` | a cor da folha. No vidro ela entra a 58 % de opacidade (66 % quando a folha leva texto); é também a reserva opaca quando o desfoque falta. |
| surface-2 | `--ds-surface-2` | `#E7E4F2` | poços e campos rebaixados dentro de uma folha, badges, rodapé. |
| text | `--ds-text` | `#17152A` | tinta com um toque de violeta. 15,8:1 na porcelana e 12,9:1 na folha sobre a mancha mais escura do campo. |
| text-muted | `--ds-text-muted` | `#4D4966` | legendas e apoio, 6,2:1 no pior ponto do vidro. Nunca sobre foto. |
| accent | `--ds-accent` | `#A21C7C` | orquídea profunda, a cor do vitral. Botão principal com rótulo branco (7,0:1) e, como texto, links e a palavra em destaque. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#A21C7C` | Links e destaque em texto. |
| focus | `--ds-focus` | `#5B3FD0` | Anel de foco do teclado. |
| line | `--ds-line` | `#DCD8EA` | `line` separa linhas dentro de uma folha; `line-strong` é o fio de contato dos controles, 3,1:1 ou mais sobre o vidro composto. |
| line-strong | `--ds-line-strong` | `#7C7796` | `line` separa linhas dentro de uma folha; `line-strong` é o fio de contato dos controles, 3,1:1 ou mais sobre o vidro composto. |
| success | `--ds-success` | `#1D7A4B` | Sucesso. |
| danger | `--ds-danger` | `#C0283F` | Erro. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#5B3FD0` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#0E7383` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#A21C7C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#9A5800` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#2F64C8` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#110F1B` | Fundo da página. |
| surface | `--ds-surface` | `#1D1A2B` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#28243A` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F2F0FA` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#ADA8C6` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#F08BD0` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#2A0A22` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#F08BD0` | Links e destaque em texto. |
| focus | `--ds-focus` | `#B7A6FF` | Anel de foco do teclado. |
| line | `--ds-line` | `#2F2B42` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7F79A2` | Bordas de campos e controles. |
| success | `--ds-success` | `#5FD39A` | Sucesso. |
| danger | `--ds-danger` | `#FF8597` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#B9A4FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#4FCFD9` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#F08BD0` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F0B45A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#5CB8FF` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Plus Jakarta Sans | `clamp(2.75rem, 1.3rem + 5.6vw, 6rem)` | 800 | 0.96 | -0.045em | none |
| Título de seção (`headline`) | Plus Jakarta Sans | `clamp(2rem, 1.3rem + 2.4vw, 3.25rem)` | 800 | 1.04 | -0.035em | none |
| Título (`title`) | Plus Jakarta Sans | `clamp(1.2rem, 1.05rem + 0.6vw, 1.5rem)` | 600 | 1.25 | -0.015em | none |
| Corpo (`body`) | Plus Jakarta Sans | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.62 | normal | none |
| Corpo pequeno (`body-sm`) | Plus Jakarta Sans | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Plus Jakarta Sans | `0.75rem` | 600 | 1.3 | 0.18em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `10px`, md `22px`, lg `30px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 2px 4px rgb(20 16 48 / .07), 0 14px 34px rgb(20 16 48 / .12)`; sobreposição `0 3px 6px rgb(20 16 48 / .09), 0 26px 60px rgb(20 16 48 / .18)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1180px`; margem lateral `clamp(16px, 5vw, 40px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 28px` | - |
| Botão secundário | `rgb(var(--ds-surface-rgb) / .58)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 26px` | `1px solid var(--ds-line-strong)` |
| Cartão | `rgb(var(--ds-surface-rgb) / .66)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `none` |
| Campo | `rgb(var(--ds-surface-rgb) / .82)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 12px` | - |
| Navegação | `rgb(var(--ds-surface-rgb) / .66)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `10px 12px 10px 22px` | `1px solid var(--ds-line)` |

## Faça

- ponha sempre o campo atrás do vidro. Vidro sobre cor lisa é só um cartão cinza.
- resolva o contraste contra o pior pixel atrás da folha, não contra `background`.
- deixe a sobreposição visível em pelo menos um ponto da página.

## Não faça

- texto direto sobre o campo, sem folha (eyebrows e intros incluídos).
- animar o raio do desfoque, animar o campo, empilhar mais de três folhas.
- texto secundário sobre foto, ou um rótulo debaixo de outra folha.
- texto em gradiente, neon, brilho pulsante.

## Tom de voz

Leve e direta, frases curtas, segunda pessoa. Sem exclamação. CTAs: "Experimentar grátis", "Ver como funciona", "Baixar o app".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="vidro" data-mw-mode="light" data-mw-material="glass" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=vidro&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=vidro&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

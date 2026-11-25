# Tesla (`tesla`)

> Branco de vitrine, um azul elétrico só nos botões de 4 px e títulos de peso médio sem tracking. Um horizonte de estúdio faz o papel da foto.

**Estilo de marca.** Este sistema recria o visual da marca Tesla como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Tesla) |
| Família | Minimalista |
| Tags | branco, azul, automotivo, subtração, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Figtree (display; pesos 400, 500) |

## Caráter

Tesla. Vitrine branca de subtração radical. Um único azul elétrico nos botões de 4 px, títulos de peso médio sem tracking e um horizonte de estúdio no lugar da foto do carro.

- **Palavras-chave:** subtração, precisão, silêncio
- **Parece com:** showroom de carro elétrico, página de produto de hardware premium, configurador limpo
- **Nunca parece com:** landing com gradiente decorativo, painel de SaaS com cartões sombreados, varejo cheio de selos

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o branco puro é a moldura. A marca não tinge o fundo. |
| surface | `--ds-surface` | `#F4F4F4` | a mudança quase imperceptível que separa uma seção da outra, e o fundo do botão secundário. Sem borda. |
| surface-2 | `--ds-surface-2` | `#EEEEEE` | a mudança quase imperceptível que separa uma seção da outra, e o fundo do botão secundário. Sem borda. |
| text | `--ds-text` | `#171A20` | carbono com fundo azulado, 17,4:1 no branco. Títulos, navegação e nomes de produto. |
| text-muted | `--ds-text-muted` | `#5C5E62` | estanho, para links terciários e notas (6,5:1). O corpo de texto da marca é o grafite `#393C41`, usado como rótulo do botão secundário. |
| accent | `--ds-accent` | `#3E6AE1` | o azul elétrico do botão de pedido, com rótulo branco a 4,82:1. Um botão azul por tela, no máximo. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#3C68DE` | o mesmo azul como texto. O valor da marca mede 4,39:1 sobre `#F4F4F4`; escureci um passo (ΔE2000 1,2, invisível) para chegar a 4,52:1. |
| focus | `--ds-focus` | `#3E6AE1` | Anel de foco do teclado. |
| line | `--ds-line` | `#EEEEEE` | a marca separa por espaço, não por fio; o fio forte fica só nos campos de formulário. |
| line-strong | `--ds-line-strong` | `#8E8E8E` | a marca separa por espaço, não por fio; o fio forte fica só nos campos de formulário. |
| success | `--ds-success` | `#1E8E4E` | a marca usa o padrão do navegador; aqui, os dois foram medidos acima de 3:1. |
| danger | `--ds-danger` | `#D23B2F` | a marca usa o padrão do navegador; aqui, os dois foram medidos acima de 3:1. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#3E6AE1` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#171A20` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#0E8A96` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7A7C80` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C8352E` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Figtree | `clamp(1.75rem, 1.3rem + 1.6vw, 2.5rem)` | 500 | 1.2 | normal | none |
| Título de seção (`headline`) | Figtree | `clamp(1.5rem, 1.25rem + 0.9vw, 2rem)` | 500 | 1.2 | normal | none |
| Título (`title`) | Figtree | `1.0625rem` | 500 | 1.18 | normal | none |
| Corpo (`body`) | Figtree | `clamp(0.9375rem, 0.92rem + 0.1vw, 1rem)` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Figtree | `0.875rem` | 400 | 1.43 | normal | none |
| Rótulo (`label`) | Figtree | `0.875rem` | 500 | 1.2 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `12px`, lg `12px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 2px rgb(0 0 0 / .05)`; sobreposição `0 24px 64px -16px rgb(var(--ds-text-rgb) / .18)`
- **Seção:** `168px` (no celular `88px`); largura máxima `1380px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.5,0,0,.75)`
- **Durações:** hover `330ms`, toque `100ms`, revelação `800ms`, entrada `1100ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `12px 40px` | `none` |
| Botão secundário | `var(--ds-surface)` | `#393C41` | `var(--ds-radius-sm)` | `12px 40px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `4px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .75)` | `var(--ds-text)` | - | `12px 0` | `none` |

## Faça

- deixe a imagem do produto do usuário dominar cada tela; a interface sai da frente.
- use o azul só no botão principal e no máximo dois botões por tela.
- mantenha títulos em 500, tracking normal e no máximo 40 px; o raio de 4 px em tudo que é clicável.
- transições de cor em 0,33 s; nada de escala ou deslocamento no hover.

## Não faça

- sombra, borda em cartão, gradiente decorativo, padrão de fundo, caixa alta.
- botões em pílula, um segundo acento cromático, texto acima de 40 px.

## Tom de voz

Frases curtas, de 4 a 10 palavras, registro neutro e confiante, sem exclamação e sem adjetivo de venda. O título nomeia a coisa; o apoio dá um fato. Números em algarismos com unidade colada ao valor e separador brasileiro ("até 500 km", "0 a 100 em 3,7 s", "R$ 289.900"). CTAs de duas palavras no infinitivo ou no imperativo: "Encomendar agora", "Ver estoque", "Agendar visita".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="tesla" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Figtree:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=tesla&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=tesla&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/tesla/DESIGN.md (licença MIT). Usado: paleta (azul elétrico, carbono, grafite, estanho, cinzas), hierarquia tipográfica (40 px, pesos 400 e 500, tracking normal, sem caixa alta), raios de 4 e 12 px, tempo de 0,33 s e curva de transição, regras de subtração

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

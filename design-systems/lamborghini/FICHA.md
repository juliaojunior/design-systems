# Lamborghini (`lamborghini`)

> Preto absoluto, títulos gigantes em caixa alta de terminais angulados e um ouro aceso só no botão reto. Hexágonos de fio emolduram o produto.

**Estilo de marca.** Este sistema recria o visual da marca Lamborghini como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Lamborghini) |
| Família | Luxo |
| Tags | preto, ouro, caixa-alta, hexágono, escuro |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Cor de destaque |
| Fontes | Chakra Petch (display; pesos 400, 500) |

## Caráter

Lamborghini. Catedral de preto absoluto. Títulos enormes em caixa alta com terminais angulados e entrelinha de 0,92, um ouro que acende só no botão reto e a geometria hexagonal da marca como moldura.

- **Palavras-chave:** noturno, agressivo, teatral
- **Parece com:** lançamento de supercarro à noite, evento de pista, vitrine de relógio esportivo
- **Nunca parece com:** luxo dourado clássico com serifa, landing colorida, painel de SaaS arredondado

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | preto absoluto. A marca nunca troca por cinza escuro. |
| surface | `--ds-surface` | `#202020` | o "degradê de escuridão" que sobe o cartão sem sombra: preto, `#181818`, `#202020`. |
| surface-2 | `--ds-surface-2` | `#181818` | o "degradê de escuridão" que sobe o cartão sem sombra: preto, `#181818`, `#202020`. |
| text | `--ds-text` | `#FFFFFF` | títulos, corpo e navegação. |
| text-muted | `--ds-text-muted` | `#878787` | o cinza de corpo da marca, `#7D7D7D`, mede 3,96:1 sobre o cartão `#202020`; clareei até `#878787` (4,54:1), o primeiro cinza que passa. |
| accent | `--ds-accent` | `#FFC000` | o botão principal, com rótulo preto a 12,8:1. A única cor cromática da página. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFCE3E` | o ouro de texto da marca, para rótulos em destaque e a palavra do título. |
| focus | `--ds-focus` | `#29ABE2` | o ciano interativo da marca, 8:1 no preto. |
| line | `--ds-line` | `#202020` | o fio de 1 px que separa seções e o cinza das bordas de campo (5,1:1). |
| line-strong | `--ds-line-strong` | `#7D7D7D` | o fio de 1 px que separa seções e o cinza das bordas de campo (5,1:1). |
| success | `--ds-success` | `#3DBE6E` | derivados; a referência não tem semânticos. |
| danger | `--ds-danger` | `#F0503C` | derivados; a referência não tem semânticos. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FFC000` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FFFFFF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#29ABE2` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#878787` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#917300` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Chakra Petch | `clamp(3rem, 1rem + 7vw, 7.5rem)` | 400 | 0.92 | 0 | uppercase |
| Título de seção (`headline`) | Chakra Petch | `clamp(2.25rem, 1.4rem + 2.6vw, 3.375rem)` | 400 | 1.12 | 0 | uppercase |
| Título (`title`) | Chakra Petch | `clamp(1.375rem, 1.25rem + 0.5vw, 1.6875rem)` | 400 | 1.25 | 0 | uppercase |
| Corpo (`body`) | Chakra Petch | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.56 | 0.01em | none |
| Corpo pequeno (`body-sm`) | Chakra Petch | `0.875rem` | 400 | 1.5 | 0.01em | none |
| Rótulo (`label`) | Chakra Petch | `0.75rem` | 500 | 1.5 | 0.08em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `20px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 30px 80px rgb(var(--ds-background-rgb) / .7)`
- **Seção:** `112px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 3vw, 40px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1200ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `0px` | `20px 32px` | `none` |
| Botão secundário | `transparent` | `var(--ds-text)` | `0px` | `19px 31px` | `1px solid rgb(var(--ds-text-rgb) / .5)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `#969696` | `var(--ds-surface)` | `var(--ds-radius-xs)` | `6px 10px` | - |
| Navegação | `transparent` | `var(--ds-text)` | - | `16px 0` | `none` |

## Faça

- preto absoluto de fundo, sempre; ouro só no botão principal e na palavra em destaque.
- título em caixa alta com entrelinha de 0,92 a 1,19; canto vivo em botão e cartão.
- hexágono em fio para molduras e controles; elevação por cinza mais claro, nunca por sombra.

## Não faça

- uma segunda cor de acento, gradiente em botão ou superfície, raio em botão ou cartão.
- itálico, título em caixa baixa, hover com escala ou deslocamento, layout cheio de elementos pequenos.

## Tom de voz

Frases curtas e imperativas, de 2 a 6 palavras no título, em tom de comando; caixa alta faz o resto. Sem adjetivos de luxo nem exclamação. Números em algarismos com unidade colada ("1.015 cv", "0 a 100 em 2,7 s", "350 km/h"). CTAs de uma ou duas palavras: "Descobrir", "Garantir ingresso", "Configurar".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="lamborghini" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=lamborghini&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=lamborghini&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/lamborghini/DESIGN.md (licença MIT). Usado: paleta (preto absoluto, carvões #202020 e #181818, ouro #FFC000 e seus tons, ciano, cinzas de texto), hierarquia tipográfica (120/80/54/27 px em caixa alta a 400, entrelinha 0,92 a 1,19, rótulos de 12 px com 0,96 px), raio zero, botão fantasma com contorno a 50 %, selo metálico, motivo hexagonal e barra de progresso do hero

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

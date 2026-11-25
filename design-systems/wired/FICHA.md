# WIRED (`wired`)

> Revista de tecnologia em preto sobre branco. Serifa alta e estreita nos títulos, rótulos em caixa alta e botões de canto reto.

**Estilo de marca.** Este sistema recria o visual da marca WIRED como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (WIRED) |
| Família | Editorial |
| Tags | serifa, preto-e-branco, revista, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Itálico |
| Fontes | Instrument Serif (display; pesos 400; itálico); Source Serif 4 (body; pesos 400); DM Sans (label; pesos 400, 700) |

## Caráter

WIRED. Revista de tecnologia impressa na tela. Preto puro sobre branco, uma serifa alta e estreita nos títulos, serifa de leitura no texto, rótulos em grotesca negrita e botões de canto reto.

- **Palavras-chave:** impresso, seco, tipográfico
- **Parece com:** capa de revista mensal, grade de reportagens, edição especial sobre tecnologia
- **Nunca parece com:** 

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | a página. Branco puro, sem creme. |
| surface | `--ds-surface` | `#F5F5F5` | o cinza raro da área de comentários e do hover de lista; aqui pinta rodapé, faixas alternadas e o fundo dos badges claros. **surface-2 `#E0E0E0`**: o mesmo tom do fio, usado como preenchimento de estado pressionado. |
| surface-2 | `--ds-surface-2` | `#E0E0E0` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#000000` | títulos, texto corrido e rótulos. 21:1 no branco. |
| text-muted | `--ds-text-muted` | `#707070` | linha fina, data, legenda. A referência usa `#757575`, que mede 4,23:1 no `#F5F5F5`; o cinza escureceu um passo (2 ΔE) para `#707070` e passa nas duas superfícies. |
| accent | `--ds-accent` | `#000000` | o preto é a única "cor de destaque" da marca; botão principal, badge e faixa final. **accent-text** é o mesmo preto: link e rótulo de seção ficam em tinta, sublinhados. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | o preto é a única "cor de destaque" da marca; botão principal, badge e faixa final. **accent-text** é o mesmo preto: link e rótulo de seção ficam em tinta, sublinhados. |
| accent-text | `--ds-accent-text` | `#000000` | Links e destaque em texto. |
| focus | `--ds-focus` | `#057DBC` | o azul de link da referência, 4,5:1 no branco, aplicado no anel de foco. |
| line | `--ds-line` | `#E0E0E0` | o fio entre linhas de reportagem e a borda dos cartões. **line-strong `#000000`**: borda de campo e botão contornado, em tinta. |
| line-strong | `--ds-line-strong` | `#000000` | Bordas de campos e controles. |
| success | `--ds-success` | `#2B7A3D` | a referência não tem paleta de estado (a validação usa preto e cinza); estes dois existem só para formulário e alerta, nunca como enfeite. |
| danger | `--ds-danger` | `#C8102E` | a referência não tem paleta de estado (a validação usa preto e cinza); estes dois existem só para formulário e alerta, nunca como enfeite. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#057DBC` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#000000` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#707070` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#034A70` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#3A3A3A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Instrument Serif | `clamp(2.75rem, 1.4rem + 5vw, 5.75rem)` | 400 | 0.93 | -0.01em | none |
| Título de seção (`headline`) | Instrument Serif | `clamp(2.125rem, 1.4rem + 2.2vw, 3.25rem)` | 400 | 1.04 | -0.008em | none |
| Título (`title`) | DM Sans | `clamp(1.125rem, 1.05rem + 0.3vw, 1.25rem)` | 700 | 1.2 | -0.014em | none |
| Corpo (`body`) | Source Serif 4 | `clamp(1rem, 0.95rem + 0.25vw, 1.1875rem)` | 400 | 1.47 | 0.006em | none |
| Corpo pequeno (`body-sm`) | DM Sans | `0.875rem` | 400 | 1.3 | 0.028em | none |
| Rótulo (`label`) | DM Sans | `0.8125rem` | 700 | 1.3 | 0.04em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 0 0 2px var(--ds-text)`
- **Seção:** `96px` (no celular `56px`); largura máxima `1400px`; margem lateral `clamp(16px, 3.5vw, 40px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `12px 20px` | - |
| Botão secundário | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 20px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-text)` |
| Selo | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-sm)` | `4px 8px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-text)` |

## Faça

- mantenha o duo preto e branco; o preto é a cor de destaque.
- títulos sempre na serifa estreita em peso 400, e rótulos sempre na grotesca negrita.
- separe reportagens com fio de 1 px e seções com o fio preto de 2 px.
- a página leva o nome e a marca do usuário, com o nome dele no cabeçalho e no rodapé.

## Não faça

- canto arredondado em botão, campo ou cartão.
- sombra suave, gradiente ou uma segunda cor de marca.
- negrito na serifa de display.

## Tom de voz

Tom de reportagem de revista: frases de 12 a 20 palavras, verbo forte no começo, registro culto sem jargão de marketing. Títulos afirmativos e curtos, linha fina explicando o que muda para o leitor. Números com algarismos e unidade ("R$ 84 mil", "18%", "90 dias"), datas por extenso no texto corrido. Rótulos de editoria em uma palavra. Exemplos de CTA: "Ler a reportagem", "Assinar a newsletter", "Ver todos os planos".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="wired" data-mw-mode="light" data-mw-material="flat" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Instrument+Serif:ital,wght@0,400;1,400&family=Source+Serif+4:wght@400&family=DM+Sans:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=wired&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=wired&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/wired/DESIGN.md (licença MIT). Usado: papéis de cor, hierarquia tipográfica (tamanhos, pesos, entrelinhas, tracking), raio zero, componentes, faixa de cabeçalho e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

# Figma (`figma`)

> Preto no branco com títulos enormes em peso leve, botões em pílula preta e blocos pastel de lilás e lima do tamanho de uma seção.

**Estilo de marca.** Este sistema recria o visual da marca Figma como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Figma) |
| Família | Editorial |
| Tags | claro, monocromo, pastel, pílula, design |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Sem destaque |
| Fontes | Albert Sans (display; pesos 300, 400, 500, 700); Geist Mono (mono; pesos 400) |

## Caráter

Figma. Moldura editorial em preto e branco, títulos enormes em peso leve, botões em pílula preta e blocos de cor pastel do tamanho de uma seção, como notas gigantes numa mesa limpa.

- **Palavras-chave:** técnico, alegre, editorial
- **Parece com:** ferramenta de criação, estúdio de produto, evento de design
- **Nunca parece com:** banco tradicional, painel escuro de desenvolvedor, loja de luxo

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | preto puro sobre branco puro, 21:1. A referência é explícita: o texto é sempre preto. |
| surface | `--ds-surface` | `#F7F7F5` | o cinza quase branco dos blocos de modelo e dos botões de ícone. |
| surface-2 | `--ds-surface-2` | `#F1F1F1` | o cinza quase branco dos blocos de modelo e dos botões de ícone. |
| text | `--ds-text` | `#000000` | preto puro sobre branco puro, 21:1. A referência é explícita: o texto é sempre preto. |
| text-muted | `--ds-text-muted` | `#000000` | não existe cinza de apoio neste sistema; o texto secundário é preto, em peso menor (300) ou corpo menor. É uma decisão de marca, não um descuido. |
| accent | `--ds-accent` | `#000000` | a ação é preta. O foco também é preto, 2 px a 3 px de distância. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | a ação é preta. O foco também é preto, 2 px a 3 px de distância. |
| accent-text | `--ds-accent-text` | `#000000` | a ação é preta. O foco também é preto, 2 px a 3 px de distância. |
| focus | `--ds-focus` | `#000000` | Anel de foco do teclado. |
| line | `--ds-line` | `#E6E6E6` | fio de campos, cartões de preço e tabelas. **line-strong `#949494`**: a referência só tem o fio claro, que mede 1,2:1; para bordas de campo usei o primeiro cinza que passa de 3:1. |
| line-strong | `--ds-line-strong` | `#949494` | Bordas de campos e controles. |
| success | `--ds-success` | `#1EA64A` | Sucesso. |
| danger | `--ds-danger` | `#E5484D` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#000000` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FF3D8B` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#1B9F47` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7B5CE0` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C94F26` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Albert Sans | `clamp(2.75rem, 1.2rem + 5.3vw, 5.375rem)` | 300 | 1 | -0.02em | none |
| Título de seção (`headline`) | Albert Sans | `clamp(2.25rem, 1.4rem + 3vw, 4rem)` | 300 | 1.1 | -0.015em | none |
| Título (`title`) | Albert Sans | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 700 | 1.3 | normal | none |
| Corpo (`body`) | Albert Sans | `clamp(1rem, 0.95rem + 0.25vw, 1.125rem)` | 300 | 1.45 | -0.01em | none |
| Corpo pequeno (`body-sm`) | Albert Sans | `1rem` | 400 | 1.45 | -0.008em | none |
| Rótulo (`label`) | Albert Sans | `1rem` | 500 | 1.3 | -0.005em | none |
| Mono (`mono`) | Geist Mono | `0.8125rem` | 400 | 1.3 | 0.04em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `24px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 4px 16px rgb(var(--ds-text-rgb) / .06)`; sobreposição `0 24px 64px rgb(var(--ds-text-rgb) / .18)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(20px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `10px 22px` | - |
| Botão secundário | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `10px 20px` | `none` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `#C5B0F4` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 14px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `1px solid var(--ds-line)` |

## Faça

- escolha uma cor de bloco por seção e deixe o branco voltar entre dois blocos.
- título grande e leve; peso, não cinza, separa o principal do secundário.
- a página leva o nome e a marca do usuário. Nunca o nome, o logotipo, o emblema, a mascote, os slogans, as fotos de produto ou os ícones da marca de referência.

## Não faça

- texto cinza, sombras em blocos de cor, gradientes.
- uma cor de destaque nova fora dos blocos pastel e do magenta; o magenta aparece uma vez por página, no máximo.
- botão quadrado ou mono em parágrafo.
- tela de login, de pagamento ou de credenciais que imite a marca de referência.

## Tom de voz

Frases diretas e otimistas, de 6 a 14 palavras, segunda pessoa: "Do rascunho ao produto, no mesmo lugar". Títulos curtos em caixa de frase; etiquetas em caixa alta mono com uma ou duas palavras ("RECURSOS", "PREÇOS"). Números em algarismos com unidade junto ("3 planos", "R$ 49,90"). Sem exclamação.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="figma" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Albert+Sans:wght@300;400;500;700&family=Geist+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=figma&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=figma&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/figma/DESIGN.md (licença MIT). Usado: paleta monocromática e blocos pastel, hierarquia tipográfica (pesos leves, tracking negativo, mono em caixa alta), raios, componentes e o ritmo de blocos de cor

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

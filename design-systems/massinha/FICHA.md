# Massinha (`massinha`)

> Argila macia em tons pastel, cartões fofos que dá vontade de apertar. Volume e carinho em cada bloco.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Lúdico |
| Tags | argila, pastel, volume, arredondado, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Massinha: volumes macios, com sombras internas |
| Movimento | Elástico |
| Destaque nos títulos | Marca-texto |
| Fontes | Fredoka (display; pesos 500, 600); Nunito (body; pesos 400, 700) |

## Caráter

Massinha. Argila macia em tons pastel. Cartões fofos que parecem apertáveis, lavanda e pêssego, volume sem peso. Para apps, educação, produtos infantis e marcas de cuidado com jeito de brinquedo.

- **Palavras-chave:** macio, tátil, pastel, acolhedor
- **Parece com:** app de rotina infantil, plataforma de aulas para crianças, marca de lanche saudável, onboarding de app de bem-estar
- **Nunca parece com:** neumorfismo cinza sem contraste, painel corporativo, festa barulhenta

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F2EDFF` | lavanda clarinha, a mesa onde a massinha descansa. |
| surface | `--ds-surface` | `#FBF9FF` | a massinha branca dos cartões, mais clara que o fundo para o volume ler. **surface-2 `#E7E0FA`**: campos e áreas afundadas. |
| surface-2 | `--ds-surface-2` | `#E7E0FA` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#2B2545` | ameixa escura, 12,6:1 no fundo. Também é o anel de foco, que assim nunca se confunde com o violeta. |
| text-muted | `--ds-text-muted` | `#5E5680` | lavanda escura para apoio. |
| accent | `--ds-accent` | `#8A4FE0` | violeta-uva, o único preenchimento de ação. Rótulo branco a 4,9:1. Como texto, `accent-text #7339CF`. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#7339CF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#2B2545` | Anel de foco do teclado. |
| line | `--ds-line` | `#E0D8F5` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#857BAA` | Bordas de campos e controles. |
| success | `--ds-success` | `#14806A` | Sucesso. |
| danger | `--ds-danger` | `#CF3F35` | Erro. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#8A4FE0` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D5583A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#148F7B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#3780D6` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#D8508F` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Fredoka | `clamp(2.75rem, 1.5rem + 5.2vw, 6rem)` | 600 | 0.98 | -0.02em | none |
| Título de seção (`headline`) | Fredoka | `clamp(2rem, 1.3rem + 2.6vw, 3.5rem)` | 600 | 1.04 | -0.015em | none |
| Título (`title`) | Fredoka | `clamp(1.3rem, 1.12rem + 0.6vw, 1.7rem)` | 500 | 1.18 | normal | none |
| Corpo (`body`) | Nunito | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.65 | normal | none |
| Corpo pequeno (`body-sm`) | Nunito | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Nunito | `0.8125rem` | 700 | 1.25 | 0.08em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `16px`, md `28px`, lg `40px`, pílula `999px`
- **Borda:** `2px`
- **Sombras:** elevada `0 30px 60px -20px rgb(91 66 168 / .36), inset 6px 6px 14px rgb(var(--ds-on-accent-rgb) / .9), inset -8px -8px 18px rgb(91 66 168 / .14)`; sobreposição `0 40px 90px -24px rgb(var(--ds-text-rgb) / .40)`
- **Seção:** `128px` (no celular `76px`); largura máxima `1160px`; margem lateral `clamp(18px, 5vw, 56px)`; vão entre cartões `28px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `260ms`, toque `100ms`, revelação `800ms`, entrada `1000ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `17px 32px` | `0 12px 24px -10px rgb(var(--ds-accent-rgb) / .55), inset 0 3px 0 rgb(var(--ds-on-accent-rgb) / .28), inset 0 -4px 0 rgb(var(--ds-text-rgb) / .18)` |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `16px 30px` | `2px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `0 22px 44px -18px rgb(91 66 168 / .30), inset 6px 6px 14px rgb(var(--ds-on-accent-rgb) / .9), inset -8px -8px 18px rgb(91 66 168 / .12)` |
| Campo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `15px 18px` | `2px solid var(--ds-line-strong)` |
| Selo | `#FFE3DA` | `var(--ds-text)` | `var(--ds-radius-pill)` | `6px 14px` | - |
| Navegação | `rgb(var(--ds-surface-rgb) / .9)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 24px` | - |

## Faça

- sombra externa com a matiz do fundo; duas sombras internas; poucos cartões grandes.
- ilustração 3D fosca de argila ou plástico macio, com luz de estúdio suave.

## Não faça

- sombra cinza neutra, cartão sem sombra interna, mais de dois níveis de volume.
- texto secundário sobre as massinhas de enfeite; ele cai abaixo de 4,5:1.
- cantos vivos, linhas de 1 px, gradiente metálico.

## Tom de voz

Calorosa e paciente, frases curtas em segunda pessoa, sem pressa nem gritos. Exemplos de CTA: "Começar com calma", "Experimentar 7 dias grátis", "Quero conhecer o app".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="massinha" data-mw-mode="light" data-mw-material="clay" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600&family=Nunito:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=massinha&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=massinha&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

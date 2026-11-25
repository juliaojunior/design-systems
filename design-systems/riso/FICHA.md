# Riso (`riso`)

> Risografia em duas tintas, petróleo e rosa fluorescente com registro fora do lugar. Cara de zine bem impresso, com o grão da tinta.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Retrô |
| Tags | impressão, duas-tintas, retícula, grão, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Familjen Grotesk (display; pesos 400, 700; itálico); Spline Sans Mono (mono; pesos 500) |

## Caráter

Riso. Impressão de risografia em duas tintas. Petróleo e rosa fluorescente sobre papel offset, registro fora do lugar, retícula e grão de estêncil. Para estúdios criativos, editoras independentes, eventos culturais e lojas de zine.

- **Palavras-chave:** impresso, independente, gráfico, imperfeito de propósito
- **Parece com:** zine de estúdio de ilustração, cartaz de festival de cinema, editora pequena, café com lojinha de impressos
- **Nunca parece com:** textura de "grunge" digital, glitch de computador, neon de tela

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F4EFE6` | papel offset sem branqueador. **surface `#FAF7F1`**: folha mais clara para cartões. **surface-2 `#FCDDEB`**: retícula de rosa a 18 %, para faixas e selos. |
| surface | `--ds-surface` | `#FAF7F1` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#FCDDEB` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#1A1A1A` | tinta preta, 15:1 no papel. Todo texto é preto ou petróleo; nenhuma tinta clara vira texto. |
| text-muted | `--ds-text-muted` | `#55524C` | preto a 70 % de retícula. |
| accent | `--ds-accent` | `#007A80` | petróleo, a tinta A. Botão principal, links (`accent-text #006A70`) e a camada fria das imagens. Rótulo branco a 5,1:1. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#006A70` | Links e destaque em texto. |
| focus | `--ds-focus` | `#E0157F` | rosa fundo, 4:1, distinto do petróleo. |
| line | `--ds-line` | `#E3DACB` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8A8174` | Bordas de campos e controles. |
| success | `--ds-success` | `#2E7D4F` | Sucesso. |
| danger | `--ds-danger` | `#C8322B` | Erro. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#007A80` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E0287F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2F5DB8` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#E2551C` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7A3E9D` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Familjen Grotesk | `clamp(3rem, 1.3rem + 7vw, 8rem)` | 700 | 0.9 | -0.045em | none |
| Título de seção (`headline`) | Familjen Grotesk | `clamp(2.1rem, 1.3rem + 3.2vw, 4rem)` | 700 | 0.98 | -0.035em | none |
| Título (`title`) | Familjen Grotesk | `clamp(1.25rem, 1.1rem + 0.6vw, 1.625rem)` | 700 | 1.15 | -0.015em | none |
| Corpo (`body`) | Familjen Grotesk | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.55 | normal | none |
| Corpo pequeno (`body-sm`) | Familjen Grotesk | `0.9375rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Spline Sans Mono | `0.75rem` | 500 | 1.3 | 0.06em | uppercase |
| Mono (`mono`) | Spline Sans Mono | `0.8125rem` | 500 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `4px`, lg `8px`, pílula `999px`
- **Borda:** `2px`
- **Sombras:** elevada `4px 4px 0 #FF48B0`; sobreposição `8px 8px 0 var(--ds-accent)`
- **Seção:** `120px` (no celular `72px`); largura máxima `1240px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.2,.8,.2,1)`; entrada e saída `cubic-bezier(.7,0,.3,1)`
- **Durações:** hover `120ms`, toque `100ms`, revelação `520ms`, entrada `800ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `15px 26px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 24px` | `2px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `28px` | `2px solid var(--ds-text)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 16px` | `2px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `14px 0` | `2px solid var(--ds-text)` |

## Faça

- imagens em duotom petróleo e rosa com registro deslocado; grão em tudo; títulos que encostam na margem.
- fotografia de alto contraste, que aguenta virar retícula.

## Não faça

- rosa fluorescente em texto, em ícone pequeno ou em série de gráfico.
- sombra com desfoque, gradiente suave, vidro, cantos arredondados grandes.
- um terceiro par de tintas na mesma página; amarelo `#FFE800` só como terceira tinta de enfeite, em áreas grandes.

## Tom de voz

Independente e bem-humorada, frases curtas de cartaz, números concretos (tiragem, data, lugar). Exemplos de CTA: "Garantir meu ingresso", "Ver a tiragem", "Encomendar a edição".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="riso" data-mw-mode="light" data-mw-material="paper" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Familjen+Grotesk:ital,wght@0,400;0,700;1,400&family=Spline+Sans+Mono:wght@500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=riso&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=riso&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

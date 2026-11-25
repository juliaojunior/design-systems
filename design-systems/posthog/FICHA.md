# PostHog (`posthog`)

> Creme de ponta a ponta, tinta oliva e IBM Plex Sans em pesos fortes, com cartões brancos de fio oliva. Um amarelo-laranja só na ação e rabiscos de caderno na margem.

**Estilo de marca.** Este sistema recria o visual da marca PostHog como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (PostHog) |
| Família | Lúdico |
| Tags | sans, claro, creme, amarelo, caderno |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Sem destaque |
| Fontes | IBM Plex Sans (body; pesos 400, 600, 700); Source Code Pro (mono; pesos 500) |

## Caráter

PostHog. Ferramenta séria de análise de produto com cara de caderno de engenharia. Fundo creme #EEEFE9 de ponta a ponta, tinta oliva, IBM Plex Sans em pesos fortes, cartões brancos com fio oliva e um único amarelo-laranja #F7A501 na ação.

- **Palavras-chave:** amigável, técnico, bem-humorado
- **Parece com:** blog de engenharia, ferramenta de análise para quem programa, documentação de produto de código aberto
- **Nunca parece com:** 

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#EEEFE9` | o creme é a marca; nunca branco puro como fundo de página. **surface `#FFFFFF`**: cartões e blocos brancos sobre o creme. **surface-2 `#E5E7E0`**: botão secundário, faixa de submenu, código em linha. |
| surface | `--ds-surface` | `#FFFFFF` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E5E7E0` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#23251D` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#4D4F46` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#F7A501` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#23251D` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#986000` | Links e destaque em texto. |
| focus | `--ds-focus` | `#2C84E0` | o azul de dica, 3,31:1. |
| line | `--ds-line` | `#BFC1B7` | o fio oliva de todo cartão. **line-strong `#898A80`**: borda de campo; o `#9B9C92` da referência media 2,4:1 e escureceu até 3,02:1. |
| line-strong | `--ds-line-strong` | `#898A80` | Bordas de campos e controles. |
| success | `--ds-success` | `#2C8C66` | Sucesso. |
| danger | `--ds-danger` | `#CD4239` | Erro. |
| warning | `--ds-warning` | `#bc7a08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#2C84E0` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#CD4239` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2C8C66` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7C44A6` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#B17816` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | IBM Plex Sans | `clamp(1.75rem, 1.4rem + 1.4vw, 2.25rem)` | 700 | 1.5 | 0 | none |
| Título de seção (`headline`) | IBM Plex Sans | `clamp(1.375rem, 1.25rem + 0.5vw, 1.5rem)` | 700 | 1.33 | -0.025em | none |
| Título (`title`) | IBM Plex Sans | `1.125rem` | 600 | 1.56 | normal | none |
| Corpo (`body`) | IBM Plex Sans | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | IBM Plex Sans | `0.9375rem` | 400 | 1.71 | normal | none |
| Rótulo (`label`) | IBM Plex Sans | `0.75rem` | 700 | 1.33 | normal | uppercase |
| Mono (`mono`) | Source Code Pro | `0.875rem` | 500 | 1.43 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `6px`, lg `8px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px var(--ds-line)`; sobreposição `0 0 0 1px var(--ds-line), 0 16px 32px -12px rgb(var(--ds-text-rgb) / .22)`
- **Seção:** `80px` (no celular `48px`); largura máxima `1280px`; margem lateral `clamp(16px, 3vw, 24px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `8px 16px` | - |
| Botão secundário | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-md)` | `8px 16px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `8px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `#DCEAF6` | `#1D4ED8` | `var(--ds-radius-pill)` | `2px 8px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `8px 0` | `1px solid var(--ds-line)` |

## Faça

- creme de cima a baixo, sem faixas de outra cor entre as seções.
- um amarelo-laranja por dobra, no botão principal.
- anotações a traço na margem (sublinhado, seta, círculo) para dar a voz de caderno.

## Não faça

- sombras em cartões, gradientes, faixas escuras de hero, fundo branco puro na página.
- pastéis dos avisos como fundo de cartão de marketing; caixa alta fora de rótulos.

## Tom de voz

Direto, informal e com humor seco, como um engenheiro explicando para outro: frases curtas, primeira pessoa do plural, honestidade sobre limites ("ainda não fazemos isso"). Números em algarismos e preços abertos ("1 milhão de eventos grátis por mês", "R$ 0,00031 por evento"). CTAs sem rodeio: "Começar grátis", "Ler a documentação", "Falar com uma pessoa".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="posthog" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&family=Source+Code+Pro:wght@500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=posthog&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=posthog&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/posthog/DESIGN.md (licença MIT). Usado: papéis de cor, hierarquia tipográfica, raios, espaçamento, elevação, anatomia dos componentes e a ideia das anotações de margem (sem o mascote)

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

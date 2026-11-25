# Shopify (`shopify`)

> Comércio em tom de cinema. Preto absoluto, títulos enormes em grotesca fina e pílulas com contorno branco; no modo claro, creme com verde-aloé.

**Estilo de marca.** Este sistema recria o visual da marca Shopify como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Shopify) |
| Família | Cinematográfico |
| Tags | escuro, grotesca-fina, pílula, cinema, aloé |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Itálico |
| Fontes | Archivo (display; pesos 300, 500; itálico); Inter (body; pesos 400, 500) |

## Caráter

Shopify. Comércio com luz de cinema. Preto absoluto, grotesca fina e enorme nos títulos, pílulas com contorno branco e fotografia de lojista sangrando a tela; o modo claro é a trilha de preços, em creme com verde-aloé.

- **Palavras-chave:** cinematográfico, silencioso, confiante
- **Parece com:** abertura de documentário sobre empreendedores, revista de moda impressa, página de preços limpa
- **Nunca parece com:** 

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | Fundo da página. |
| surface | `--ds-surface` | `#0A0A0A` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#1E2C31` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A1A1AA` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FFFFFF` | no escuro, o branco é a cor da ação; pinta o contorno do botão, a faixa final, a barra do mês atual e o link. **accent-text** e **focus** também brancos. |
| on-accent | `--ds-on-accent` | `#000000` | no escuro, o branco é a cor da ação; pinta o contorno do botão, a faixa final, a barra do mês atual e o link. **accent-text** e **focus** também brancos. |
| accent-text | `--ds-accent-text` | `#FFFFFF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFFFFF` | Anel de foco do teclado. |
| line | `--ds-line` | `#1E2C31` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#71717A` | Bordas de campos e controles. |
| success | `--ds-success` | `#C1FBD4` | Sucesso. |
| danger | `--ds-danger` | `#F87171` | a referência não traz cor de erro; este vermelho segue a escala de cinzas da própria paleta e serve só para formulário. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FFFFFF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#C1FBD4` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#99B3AD` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#71717A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#9797A2` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FBFBF5` | Fundo da página. |
| surface | `--ds-surface` | `#FFFFFF` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#C1FBD4` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#000000` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#71717A` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#000000` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#000000` | Links e destaque em texto. |
| focus | `--ds-focus` | `#000000` | Anel de foco do teclado. |
| line | `--ds-line` | `#E4E4E7` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#71717A` | Bordas de campos e controles. |
| success | `--ds-success` | `#2F6B4A` | Sucesso. |
| danger | `--ds-danger` | `#DC2626` | Erro. |
| warning | `--ds-warning` | `#c98208` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#000000` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#779A82` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#71717A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#1E2C31` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#2F6B4A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Archivo | `clamp(3rem, 1.2rem + 5.6vw, 6rem)` | 300 | 1 | 0.02em | none |
| Título de seção (`headline`) | Archivo | `clamp(2.25rem, 1.5rem + 2.4vw, 3.4375rem)` | 300 | 1.16 | 0em | none |
| Título (`title`) | Archivo | `clamp(1.25rem, 1.05rem + 0.7vw, 1.75rem)` | 500 | 1.28 | 0.015em | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 500 | 1.49 | 0.02em | none |
| Rótulo (`label`) | Inter | `0.75rem` | 400 | 1.2 | 0.06em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `12px`, lg `20px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px rgb(var(--ds-text-rgb) / .08), 0 5px 10px rgb(var(--ds-background-rgb) / .2)`; sobreposição `0 25px 50px -12px rgb(var(--ds-background-rgb) / .25)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1440px`; margem lateral `clamp(20px, 4vw, 64px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `240ms`, toque `100ms`, revelação `1000ms`, entrada `1400ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 24px` | `2px solid var(--ds-text)` |
| Botão secundário | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 24px` | `2px solid var(--ds-surface-2)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- escolha uma trilha por página, cinema ou preços, e não misture as duas no mesmo trecho.
- título sempre no peso 300, grande, com ar; uma ação por faixa.
- fotografia de gente e de loja de verdade sangrando a tela, sem texto em cima.
- a página leva o nome e a marca do usuário, com o nome dele na navegação e no rodapé.

## Não faça

- aloé ou pistache atrás de texto na trilha de cinema; terceira cor de fundo; botão retangular.
- sombra em cartão escuro além do brilho de 1 px.

## Tom de voz

Tom de quem acredita no pequeno empreendedor: frases de 6 a 14 palavras, verbos no imperativo gentil, uma ideia por frase. Títulos curtos que parecem manchete de revista. Preço com período e condição ("R$ 129,90/mês", "3 dias grátis"), números redondos em prova social ("milhões de vendas"). Exemplos de CTA: "Comece grátis", "Veja os planos", "Crie sua loja".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="shopify" data-mw-mode="dark" data-mw-material="flat" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Archivo:ital,wght@0,300;0,500;1,300&family=Inter:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=shopify&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=shopify&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/shopify/DESIGN.md (licença MIT). Usado: papéis de cor das duas trilhas (cinema e preços), escala de cinzas, aloé e pistache, hierarquia tipográfica, escala de raios, espaçamento, componentes (pílulas, cartões, selo, campo, navegação), elevação e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

# Revolut (`revolut`)

> Preto absoluto alternado com branco, títulos enormes e apertados e o botão em pílula branca. O cobalto fica para o plano em destaque.

**Estilo de marca.** Este sistema recria o visual da marca Revolut como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Revolut) |
| Família | Finanças |
| Tags | preto, cobalto, títulos-gigantes, app, conta |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Sem destaque |
| Fontes | Manrope (display; pesos 500); Inter (body; pesos 400, 600) |

## Caráter

Revolut. O estilo visual da Revolut. Preto absoluto alternado com faixas brancas, títulos enormes de peso 500 com entrelinha 1,0, botão em pílula branca sobre o preto e um azul-cobalto guardado para o plano em destaque.

- **Palavras-chave:** confiante, gráfico, direto
- **Parece com:** app de conta global, cartão multimoeda, revista com páginas espelhadas
- **Nunca parece com:** banco de agência, página lúdica com ilustração colorida, painel técnico denso

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | preto puro. A marca não usa quase-preto. |
| surface | `--ds-surface` | `#16181A` | o cartão de plano e o cartão de recurso no escuro, um degrau só acima do preto. **surface-2 `#3A3D40`**: selos e pílulas de submenu. |
| surface-2 | `--ds-surface-2` | `#3A3D40` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | o branco a 72 % da referência, em valor sólido (10,6:1 no preto, 9,0:1 no cartão). |
| text-muted | `--ds-text-muted` | `#B8B8B8` | o branco a 72 % da referência, em valor sólido (10,6:1 no preto, 9,0:1 no cartão). |
| accent | `--ds-accent` | `#494FDF` | o cobalto, com rótulo branco a 6,1:1. No preto ele mede 3,5:1, então como texto usa o gêmeo claro `#6371FF` (5,3:1), o menor passo que passa no preto e no cartão. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#6371FF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#6371FF` | Anel de foco do teclado. |
| line | `--ds-line` | `rgb(255 255 255 / .12)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8D969E` | Bordas de campos e controles. |
| success | `--ds-success` | `#428619` | os semânticos da referência. |
| danger | `--ds-danger` | `#E23B4A` | os semânticos da referência. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#4F55F1` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#00A87E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#E61E49` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#EC7E00` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#007BC2` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | Fundo da página. |
| surface | `--ds-surface` | `#F4F4F4` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E2E2E7` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#191C1F` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#505A63` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#494FDF` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#494FDF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#494FDF` | Anel de foco do teclado. |
| line | `--ds-line` | `#E2E2E7` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8B949C` | Bordas de campos e controles. |
| success | `--ds-success` | `#428619` | Sucesso. |
| danger | `--ds-danger` | `#E23B4A` | Erro. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#494FDF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#009F76` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#E61E49` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#DB6E00` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#007BC2` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Manrope | `clamp(3rem, 0.6rem + 8.4vw, 8.5rem)` | 500 | 1 | -0.02em | none |
| Título de seção (`headline`) | Manrope | `clamp(2.25rem, 0.9rem + 4.4vw, 5rem)` | 500 | 1 | -0.01em | none |
| Título (`title`) | Manrope | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 500 | 1.33 | normal | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.5 | 0.015em | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.43 | normal | none |
| Rótulo (`label`) | Inter | `0.875rem` | 600 | 1.43 | 0.015em | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `12px`, lg `20px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 30px 80px -15px rgb(var(--ds-background-rgb) / .6)`
- **Seção:** `120px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-pill)` | `14px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `13px 27px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `none` |

## Faça

- alterne faixas pretas e brancas em cortes secos; o ritmo das duas é a marca.
- a pílula branca como ação principal em todo hero escuro.
- títulos de 80 a 136 px em 500 com entrelinha 1,0.
- mostre o produto do usuário (aparelho, cartão, terminal) sangrando na faixa preta.

## Não faça

- cobalto como tema. Mais de um elemento cobalto por tela já é demais.
- as cores de produto (verde-azulado, rosa, laranja) em botão ou fundo de faixa.
- sombra em cartão, quase-preto no lugar do preto, uma segunda cor de marca.

## Tom de voz

Frases curtas, afirmativas, quase slogans, em segunda pessoa. Títulos de três a seis palavras. Números grandes com algarismos e unidade, abreviados quando passam de milhão ("2,4 mi de clientes", "38 países", "R$ 0 de anuidade"). CTAs de duas palavras: "Abrir conta", "Escolher plano", "Baixar o app".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="revolut" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Manrope:wght@500&family=Inter:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=revolut&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=revolut&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/revolut/DESIGN.md (licença MIT). Usado: paleta (preto, branco, cobalto, superfícies, cinzas e a paleta de produto), hierarquia tipográfica (display 500 de 48 a 136 px, entrelinha 1,0, tracking negativo; corpo com tracking positivo), raios, espaçamento, ausência de sombras e descrição dos componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

# Giz de Cera (`giz-de-cera`)

> Livro ilustrado em giz de cera, pastel com textura e contornos que tremem de leve. Calma para aprender e contar histórias.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Infantil |
| Tags | infantil, pastel, textura, livro-ilustrado, claro, escuro |
| Modos | padrão claro; alternativo escuro |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Sublinhado |
| Fontes | Sniglet (display; pesos 400, 800); Andika (body; pesos 400, 700) |

## Caráter

Giz de Cera. Livro ilustrado em giz de cera. Papel creme, cores pastel com textura de cera e contornos que tremem de leve. Para educação infantil, literatura, terapia e marcas que ensinam com calma.

- **Palavras-chave:** calmo, tátil, ilustrado, gentil
- **Parece com:** livro infantil premiado, escola com pedagogia de projetos, consultório de psicologia infantil, coleção de histórias para dormir
- **Nunca parece com:** parquinho barulhento, papelaria neon, rabisco de criança sem direção de arte

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FBF3E6` | cartolina creme. **surface `#FFFDF8`**: papel de desenho. **surface-2 `#F3E6D2`**: kraft claro para seções alternadas. |
| surface | `--ds-surface` | `#FFFDF8` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#F3E6D2` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#3D405B` | ardósia, um azul-acinzentado que substitui o preto como a tinta de um livro antigo. 9,1:1 no fundo. |
| text-muted | `--ds-text-muted` | `#626379` | ardósia clara. |
| accent | `--ds-accent` | `#2F7A4C` | verde-folha de giz, o único preenchimento de ação. Rótulo creme a 5,1:1. É a mesma cor como texto e link. |
| on-accent | `--ds-on-accent` | `#FFFDF8` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#2F7A4C` | Links e destaque em texto. |
| focus | `--ds-focus` | `#B6492F` | terracota, para o anel não se confundir com o verde. |
| line | `--ds-line` | `#EADCC6` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#85819A` | Bordas de campos e controles. |
| success | `--ds-success` | `#2F7A4C` | Sucesso. |
| danger | `--ds-danger` | `#C0392B` | Erro. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#3E8A5C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D0603F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#4A72B8` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#B07A1E` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#9A5B92` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#24253A` | Fundo da página. |
| surface | `--ds-surface` | `#2E3048` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#3A3C57` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FBF3E6` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#C9C5D6` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#7FC79A` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#1E2033` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#9AD8AF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#F2CC8F` | Anel de foco do teclado. |
| line | `--ds-line` | `#3E4060` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8A88A8` | Bordas de campos e controles. |
| success | `--ds-success` | `#86C99C` | Sucesso. |
| danger | `--ds-danger` | `#F08A6C` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#86C99C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#F08A6C` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#8FB4F0` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F2CC8F` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C9A2E0` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Sniglet | `clamp(2.75rem, 1.6rem + 4.8vw, 5.75rem)` | 800 | 1.02 | -0.01em | none |
| Título de seção (`headline`) | Sniglet | `clamp(2rem, 1.4rem + 2.4vw, 3.4rem)` | 800 | 1.08 | normal | none |
| Título (`title`) | Sniglet | `clamp(1.3rem, 1.15rem + 0.6vw, 1.7rem)` | 400 | 1.2 | normal | none |
| Corpo (`body`) | Andika | `clamp(1.0625rem, 1rem + 0.25vw, 1.1875rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | Andika | `0.96875rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | Andika | `0.8125rem` | 700 | 1.3 | 0.08em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `10px`, md `18px`, lg `28px`, pílula `999px`
- **Borda:** `2px`
- **Sombras:** elevada `0 16px 36px -16px rgb(40 42 62 / .24)`; sobreposição `0 30px 70px -20px rgb(40 42 62 / .32)`
- **Seção:** `136px` (no celular `80px`); largura máxima `1120px`; margem lateral `clamp(18px, 5vw, 64px)`; vão entre cartões `28px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `240ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 30px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `13px 28px` | `2px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `30px` | `2px solid var(--ds-line-strong)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 18px` | `2px solid var(--ds-line-strong)` |
| Selo | `rgb(var(--ds-data-4-rgb) / .22)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 14px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `18px 0` | - |

## Faça

- uma ideia por seção; manchas de giz atrás das imagens; textura só em áreas grandes.
- ilustração autoral em giz, lápis de cor ou guache, com o mesmo papel creme do fundo.

## Não faça

- textura de cera atrás de texto pequeno; o risco irregular baixa o contraste.
- tremor em campos, botões pequenos ou ícones; cores saturadas de parquinho.
- clip-art de criança, fontes de quadrinho, preto puro.

## Tom de voz

Calma e acolhedora, frases curtas e concretas, como quem lê uma história em voz alta. Pode começar por uma pergunta. Exemplos de CTA: "Começar a história", "Conhecer a coleção", "Agendar uma conversa".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="giz-de-cera" data-mw-mode="light" data-mw-material="paper" data-mw-em="underline">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Sniglet:wght@400;800&family=Andika:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=giz-de-cera&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=giz-de-cera&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

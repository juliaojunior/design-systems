# NVIDIA (`nvidia`)

> Capítulos pretos, corpo branco e um verde saturado em toda ação. Sans em negrito, raio de 2 px e um quadradinho verde no canto de cada cartão.

**Estilo de marca.** Este sistema recria o visual da marca NVIDIA como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (NVIDIA) |
| Família | Tecnologia |
| Tags | verde, preto, técnico, angular, escuro |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Archivo (display; pesos 400, 700) |

## Caráter

NVIDIA. Documentação de engenharia que aprendeu design gráfico. Capítulos pretos e corpo branco, um verde quase violento em toda ação, raio de 2 px em tudo, sans em negrito e o quadradinho verde no canto de cada cartão.

- **Palavras-chave:** técnico, angular, denso
- **Parece com:** portal de hardware e computação, documentação de plataforma, página de produto de chip
- **Nunca parece com:** SaaS pastel arredondado, landing com gradiente atmosférico, luxo minimalista

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | o capítulo preto do hero, do rodapé e da navegação. **surface `#1A1A1A` e surface-2 `#242424`**: painéis aninhados no preto. |
| surface | `--ds-surface` | `#1A1A1A` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#242424` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#B3B3B3` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#76B900` | todo botão principal, aba ativa e quadrado de canto, com rótulo preto a 8,71:1. Um verde cheio por dobra; o segundo vira contorno. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#76B900` | Links e destaque em texto. |
| focus | `--ds-focus` | `#76B900` | o verde como link e anel de foco no preto. |
| line | `--ds-line` | `#5E5E5E` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#5E5E5E` | o fio de 1 px sobre o preto, que contorna cartões e separa colunas (3,24:1). |
| success | `--ds-success` | `#3F8500` | Sucesso. |
| danger | `--ds-danger` | `#E52020` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#76B900` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FFFFFF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#EF9100` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#9B35CC` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#5E9BFF` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | Fundo da página. |
| surface | `--ds-surface` | `#F7F7F7` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#EEEEEE` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#000000` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#717171` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#76B900` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#3D8100` | Links e destaque em texto. |
| focus | `--ds-focus` | `#3F8500` | Anel de foco do teclado. |
| line | `--ds-line` | `#CCCCCC` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#898989` | Bordas de campos e controles. |
| success | `--ds-success` | `#3F8500` | Sucesso. |
| danger | `--ds-danger` | `#E52020` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#3F8500` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#000000` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#952FC6` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#DF6500` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#0046A4` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Archivo | `clamp(2rem, 1.4rem + 2vw, 3rem)` | 700 | 1.25 | 0 | none |
| Título de seção (`headline`) | Archivo | `clamp(1.75rem, 1.45rem + 1vw, 2.25rem)` | 700 | 1.25 | 0 | none |
| Título (`title`) | Archivo | `1.25rem` | 700 | 1.25 | 0 | none |
| Corpo (`body`) | Archivo | `1rem` | 400 | 1.5 | 0 | none |
| Corpo pequeno (`body-sm`) | Archivo | `0.9375rem` | 400 | 1.67 | 0 | none |
| Rótulo (`label`) | Archivo | `0.875rem` | 700 | 1.43 | 0 | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `2px`, lg `2px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 5px 0 rgb(var(--ds-background-rgb) / .3)`; sobreposição `0 12px 40px rgb(var(--ds-background-rgb) / .45)`
- **Seção:** `64px` (no celular `40px`); largura máxima `1280px`; margem lateral `clamp(16px, 3vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `150ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `11px 24px` | `none` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `9px 22px` | `2px solid var(--ds-accent)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `4px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `none` |

## Faça

- verde em toda ação principal, aba ativa e quadrado de canto; o resto preto, branco e cinza.
- alterne capítulos pretos e corpo branco num ritmo previsível de 64 px.
- 2 px de raio em tudo que é clicável; hierarquia por peso, não por cor.
- par de ações com botão verde cheio e contorno verde de 2 px.

## Não faça

- sombra em cartão, segunda cor de acento, pílula, raio acima de 4 px, gradiente decorativo.
- azul de link fora de parágrafo; verde claro ou profundo no lugar do verde de ação.

## Tom de voz

Tom de documentação de engenharia: frases declarativas de 8 a 16 palavras, termos técnicos precisos, sem exclamação. Título com o resultado; apoio com o mecanismo. Números com multiplicador e percentual em algarismos ("4× mais rápido", "60 % menos custo", "1,8 TB/s"). CTAs de duas ou três palavras: "Comece agora", "Ler a documentação", "Comparar planos".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="nvidia" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Archivo:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=nvidia&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=nvidia&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/nvidia/DESIGN.md (licença MIT). Usado: paleta (verde #76B900 e seu tom pressionado, preto, branco, superfícies, fios, cinzas de texto, branco a 70 %, azul de link, laranjas, roxo, verde profundo, vermelho), hierarquia tipográfica (48/36/24/20 px a 700, entrelinha 1,25, rótulos em caixa alta), raio de 2 px, ritmo de 64 px, botão de contorno verde de 2 px, cartão de fio, quadrado verde de canto, alternância de capítulos pretos e corpo branco

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

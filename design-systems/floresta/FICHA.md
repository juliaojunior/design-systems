# Floresta (`floresta`)

> Mata ao entardecer, verde-musgo e brasa de fogueira. Natureza escura, morna e mapeada.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Orgânico |
| Tags | verde, escuro, natureza, topografia, outdoor |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Cor de destaque |
| Fontes | Young Serif (display; pesos 400); Work Sans (body; pesos 400, 600) |

## Caráter

Floresta. Mata ao entardecer, escura e morna. Verde-musgo, brasa e curvas de nível para turismo de natureza, outdoor, agroflorestas, cafés especiais e marcas de território.

- **Palavras-chave:** territorial, acolhedor, explorador
- **Parece com:** guia de parque nacional, rótulo de café de altitude, cabana na serra
- **Nunca parece com:** militar camuflado, marca de energético, painel de jogo

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#232A2E` | sombra de copa, um cinza-azulado com verde. É o fundo mais escuro da paleta de origem. |
| surface | `--ds-surface` | `#2D353B` | clareiras, para cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#343F44` | clareiras, para cartões e painéis. |
| text | `--ds-text` | `#D3C6AA` | pergaminho, 8,6:1 no fundo e 6,4:1 em surface-2. O sistema é deliberadamente mais suave que um branco sobre preto, como leitura à luz de lampião. |
| text-muted | `--ds-text-muted` | `#9DA9A0` | líquen, 6,0:1 no fundo e 5,1:1 nos cartões. |
| accent | `--ds-accent` | `#A7C080` | musgo iluminado. Botão com rótulo em `#232A2E` (7,3:1); como texto, a mesma cor (7,3:1). |
| on-accent | `--ds-on-accent` | `#232A2E` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#A7C080` | Links e destaque em texto. |
| focus | `--ds-focus` | `#DBBC7F` | luz de lanterna, 8,0:1. |
| line | `--ds-line` | `#3D484D` | curvas de nível. **line-strong `#7A8478`**: bordas de campo, 3,7:1. |
| line-strong | `--ds-line-strong` | `#7A8478` | Bordas de campos e controles. |
| success | `--ds-success` | `#83C092` | Sucesso. |
| danger | `--ds-danger` | `#E67E80` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#A7C080` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E69875` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#7FBBB3` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#D699B6` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#DBBC7F` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FDF6E3` | Fundo da página. |
| surface | `--ds-surface` | `#F4F0D9` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#EFEBD4` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#3F4B52` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#56636B` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#5C6B0E` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FDF6E3` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#5C6B0E` | Links e destaque em texto. |
| focus | `--ds-focus` | `#2F82B0` | Anel de foco do teclado. |
| line | `--ds-line` | `#E6E2CC` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#758474` | Bordas de campos e controles. |
| success | `--ds-success` | `#2E8A66` | Sucesso. |
| danger | `--ds-danger` | `#D63E3B` | Erro. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#73850A` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#C9601A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2F82B0` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#C2519F` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#A87600` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Young Serif | `clamp(2.75rem, 1.4rem + 5.4vw, 6.25rem)` | 400 | 1 | -0.025em | none |
| Título de seção (`headline`) | Young Serif | `clamp(1.9rem, 1.3rem + 2.4vw, 3.25rem)` | 400 | 1.08 | -0.015em | none |
| Título (`title`) | Young Serif | `clamp(1.25rem, 1.1rem + 0.6vw, 1.6rem)` | 400 | 1.22 | -0.005em | none |
| Corpo (`body`) | Work Sans | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.65 | normal | none |
| Corpo pequeno (`body-sm`) | Work Sans | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Work Sans | `0.75rem` | 600 | 1.3 | 0.14em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `8px`, lg `16px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 24px 60px -20px rgb(10 14 16 / .55)`; sobreposição `0 36px 90px -20px rgb(10 14 16 / .7)`
- **Seção:** `128px` (no celular `76px`); largura máxima `1200px`; margem lateral `clamp(18px, 5vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `240ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `15px 26px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-md)` | `14px 25px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .88)` | `var(--ds-text)` | - | `18px 0` | `1px solid var(--ds-line)` |

## Faça

- fotografia de hora dourada e azul, com névoa e luz rasante.
- use a brasa para dados e marcadores, o musgo para ação.

## Não faça

- verde-neon, padrão camuflado, ícones de folha clichê em tudo.
- texto branco puro; o pergaminho é a cor do texto.
- curvas de nível atrás de parágrafos longos (só em áreas de título).

## Tom de voz

Convite à jornada, concreto e sem exagero. Fala de lugar, altitude, tempo de caminhada. CTAs: "Reservar minha vaga na trilha", "Ver o roteiro completo", "Conhecer a fazenda".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="floresta" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Young+Serif:wght@400&family=Work+Sans:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=floresta&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=floresta&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- Everforest, de sainnhe (github.com/sainnhe/everforest) (licença MIT). Usado: fundos, primeiro plano, cinzas e acentos da paleta escura medium; no modo claro, a paleta clara medium com acentos escurecidos para 3:1

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

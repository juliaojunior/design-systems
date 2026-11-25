# Rosé (`rose`)

> Violeta noturno, rosa antigo e luz de vela. Romance com sobriedade.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Luxo |
| Tags | romântico, escuro, rosa, violeta, serifa |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Brilho |
| Fontes | Spectral (display; pesos 300, 400; itálico); Inter (body; pesos 400, 600) |

## Caráter

Rosé. Noite romântica à luz de vela, violeta profundo e rosa antigo. Intimidade e delicadeza para casamentos, perfumaria, vinhos, literatura, música e experiências a dois.

- **Palavras-chave:** íntimo, literário, noturno
- **Parece com:** convite de casamento à noite, carta de vinhos de bistrô, capa de livro de poemas
- **Nunca parece com:** dia dos namorados de loja, rosa-choque, balada

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#232136` | violeta de meia-noite. |
| surface | `--ds-surface` | `#2A273F` | veludo, um e dois tons acima. |
| surface-2 | `--ds-surface-2` | `#393552` | veludo, um e dois tons acima. |
| text | `--ds-text` | `#E0DEF4` | lavanda pálida, 11,9:1. Branco puro nunca. |
| text-muted | `--ds-text-muted` | `#A9A5C4` | 6,6:1 no fundo e 6,1:1 nos cartões. É mais claro que o cinza da paleta de origem, que media 4,3:1 nos cartões. |
| accent | `--ds-accent` | `#EA9A97` | rosa antigo, a cor da ação e da vela. Rótulo em violeta `#232136` (7,1:1); como texto, a mesma cor (7,1:1). |
| on-accent | `--ds-on-accent` | `#232136` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#EA9A97` | Links e destaque em texto. |
| focus | `--ds-focus` | `#C4A7E7` | íris, 7,5:1, para o anel se separar do botão rosa. |
| line | `--ds-line` | `#44415A` | divisores. **line-strong `#7A7694`**: bordas de campo, 3,6:1. |
| line-strong | `--ds-line-strong` | `#7A7694` | Bordas de campos e controles. |
| success | `--ds-success` | `#9CCFD8` | Sucesso. |
| danger | `--ds-danger` | `#EB6F92` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#EA9A97` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#F6C177` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#9CCFD8` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#C4A7E7` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#3E8FB0` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FAF4ED` | Fundo da página. |
| surface | `--ds-surface` | `#FFFAF3` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#F2E9E1` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#575279` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#6A6585` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#A2566C` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFAF3` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#96506A` | Links e destaque em texto. |
| focus | `--ds-focus` | `#286983` | Anel de foco do teclado. |
| line | `--ds-line` | `#DFDAD9` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7E7996` | Bordas de campos e controles. |
| success | `--ds-success` | `#3D8A80` | Sucesso. |
| danger | `--ds-danger` | `#B4425E` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#B35F5C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#B0701A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#286983` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8C74A6` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#3D8A80` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Spectral | `clamp(2.9rem, 1.4rem + 5.8vw, 6.75rem)` | 300 | 1 | -0.025em | none |
| Título de seção (`headline`) | Spectral | `clamp(2rem, 1.35rem + 2.6vw, 3.5rem)` | 300 | 1.08 | -0.015em | none |
| Título (`title`) | Spectral | `clamp(1.3rem, 1.12rem + 0.7vw, 1.7rem)` | 400 | 1.25 | -0.005em | none |
| Corpo (`body`) | Spectral | `clamp(1.0625rem, 1rem + 0.3vw, 1.1875rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Inter | `0.72rem` | 600 | 1.3 | 0.15em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `16px`, lg `28px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 30px 80px -24px rgb(10 8 20 / .6), 0 0 60px -10px rgb(var(--ds-accent-rgb) / .16)`; sobreposição `0 40px 120px -20px rgb(10 8 20 / .75)`
- **Seção:** `136px` (no celular `80px`); largura máxima `1160px`; margem lateral `clamp(18px, 5vw, 56px)`; vão entre cartões `28px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `320ms`, toque `100ms`, revelação `950ms`, entrada `1250ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 30px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 29px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `36px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `14px 18px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 14px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .85)` | `var(--ds-text)` | - | `18px 0` | `1px solid var(--ds-line)` |

## Faça

- um único halo de vela por dobra.
- fotografia com luz quente pontual (vela, abajur) e sombras profundas.

## Não faça

- rosa-choque, corações, brilho estrelado, script manuscrita.
- texto sobre o centro do halo, nem halo atrás de parágrafos longos.
- Inter em títulos; a serifa carrega a voz.

## Tom de voz

Íntima e cuidadosa, quase uma carta. Sem exclamação. CTAs: "Reservar nossa noite", "Receber o convite", "Conhecer a coleção".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="rose" data-mw-mode="dark" data-mw-material="flat" data-mw-em="glow">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Spectral:ital,wght@0,300;0,400;1,300&family=Inter:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=rose&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=rose&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- Rosé Pine, de mvllow (github.com/rose-pine/rose-pine-palette) (licença MIT). Usado: variante Moon no modo escuro e Dawn no claro: fundos, texto e acentos; cinzas e alguns acentos ajustados para 4,5:1 e 3:1

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

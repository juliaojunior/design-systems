# Neon Noir (`neon-noir`)

> Cidade molhada à noite, preto com amarelo de advertência e sombras duras. Impacto sem pedir licença.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Neon |
| Tags | cyberpunk, amarelo, brutal, escuro, alerta |
| Modos | padrão escuro; alternativo claro |
| Material | Brutalista: bordas grossas, sombra dura deslocada, nada de desfoque |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Chakra Petch (display; pesos 400, 600, 700); Share Tech Mono (mono; pesos 400) |

## Caráter

Neon Noir. Cidade molhada à noite, preto com amarelo de advertência, faixas listradas e sombras duras. Para games, eventos, streetwear, segurança, tecnologia de borda e lançamentos que querem impacto.

- **Palavras-chave:** urgente, cru, noturno
- **Parece com:** cartaz de evento de rua, interface de game de ação, coleção de roupa urbana, sinalização de obra à noite
- **Nunca parece com:** synthwave com sol e rosa, painel de vidro, terminal verde

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0C0C0E` | asfalto molhado, preto com um fio de azul. |
| surface | `--ds-surface` | `#151518` | placas e linhas de tabela, sempre com contorno de 2 px. |
| surface-2 | `--ds-surface-2` | `#1E1E23` | placas e linhas de tabela, sempre com contorno de 2 px. |
| text | `--ds-text` | `#F0F0EC` | branco de giz, 17,1:1 no fundo e 14,5:1 na surface-2. |
| text-muted | `--ds-text-muted` | `#A9A9B2` | 8,4:1 no fundo e 7,1:1 na surface-2. |
| accent | `--ds-accent` | `#FFD400` | amarelo de advertência. Botão e etiquetas com texto `#0C0C0E` (13,7:1); como texto, o mesmo amarelo (13,7:1), só em palavras curtas e links, nunca em parágrafo. |
| on-accent | `--ds-on-accent` | `#0C0C0E` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFD400` | Links e destaque em texto. |
| focus | `--ds-focus` | `#00E8F5` | ciano de letreiro, 12,9:1; também é a sombra deslocada do botão principal. |
| line | `--ds-line` | `#2A2A31` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6E6E78` | contornos de campo, 3,9:1. |
| success | `--ds-success` | `#3DFF9A` | Sucesso. |
| danger | `--ds-danger` | `#FF3D6E` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FFD400` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#00E8F5` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FF3D6E` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#E9E9E4` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#B26BFF` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFD400` | Fundo da página. |
| surface | `--ds-surface` | `#FFE14D` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#F0C800` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0C0C0E` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#3D3820` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0C0C0E` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFD400` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0C0C0E` | Links e destaque em texto. |
| focus | `--ds-focus` | `#0C0C0E` | Anel de foco do teclado. |
| line | `--ds-line` | `#D4B200` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#5C5000` | Bordas de campos e controles. |
| success | `--ds-success` | `#006A4E` | Sucesso. |
| danger | `--ds-danger` | `#B0002E` | Erro. |
| warning | `--ds-warning` | `#a66c07` | Atenção. |
| info | `--ds-info` | `#1c78e1` | Informação. |
| data-1 | `--ds-data-1` | `#0C0C0E` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#B0002E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#0040D0` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7A1FA8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#006A4E` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Chakra Petch | `clamp(2.75rem, 1.35rem + 5.6vw, 6rem)` | 700 | 0.94 | -0.01em | uppercase |
| Título de seção (`headline`) | Chakra Petch | `clamp(2rem, 1.3rem + 2.7vw, 3.5rem)` | 700 | 1 | 0em | uppercase |
| Título (`title`) | Chakra Petch | `clamp(1.1875rem, 1.05rem + 0.55vw, 1.5rem)` | 600 | 1.2 | 0.01em | none |
| Corpo (`body`) | Chakra Petch | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Chakra Petch | `0.9375rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Share Tech Mono | `0.8125rem` | 400 | 1.3 | 0.1em | uppercase |
| Mono (`mono`) | Share Tech Mono | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `0px`
- **Borda:** `2px`
- **Sombras:** elevada `6px 6px 0 var(--ds-accent)`; sobreposição `8px 8px 0 var(--ds-focus), 0 30px 80px -20px rgb(0 0 0 / .5)`
- **Seção:** `112px` (no celular `64px`); largura máxima `1240px`; margem lateral `clamp(16px, 4vw, 56px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.3,0,0,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `120ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `15px 26px` | `4px 4px 0 var(--ds-focus)` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 24px` | `2px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `2px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 16px` | `2px solid var(--ds-line-strong)` |
| Selo | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `3px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `14px 0` | `2px solid var(--ds-accent)` |

## Faça

- use amarelo em blocos (botão, etiqueta, faixa), não em parágrafo.
- alinhe as sombras deslocadas sempre para a direita e para baixo.
- escreva rótulos como etiquetas de inventário, curtos e com código.

## Não faça

- sol listrado, rosa, grade em perspectiva (isso é Synthwave).
- glitch contínuo, texto tremendo, piscar.
- faixa de advertência atrás de texto ou em mais de duas faixas por página.

## Tom de voz

Curta, imperativa, com urgência. Frases de cartaz, números de lote, sem exclamação em excesso (uma por página). Exemplos de CTA: "Garantir acesso", "Entrar no lote 1", "Ver o drop".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="neon-noir" data-mw-mode="dark" data-mw-material="brutal" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@400;600;700&family=Share+Tech+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=neon-noir&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=neon-noir&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

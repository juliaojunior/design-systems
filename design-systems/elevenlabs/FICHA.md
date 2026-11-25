# ElevenLabs (`elevenlabs`)

> Branco acinzentado de revista, serifa leve de peso 300 nos títulos e pílula de tinta nas ações. Orbes pastel difusas são a única cor.

**Estilo de marca.** Este sistema recria o visual da marca ElevenLabs como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (ElevenLabs) |
| Família | Minimalista |
| Tags | claro, serifa, pastel, pílula, editorial |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Newsreader (display; pesos 300); Inter (body; pesos 400, 500, 600) |

## Caráter

ElevenLabs. Branco acinzentado de revista, títulos numa serifa leve de peso 300, botão em pílula de tinta e orbes pastel difusas (menta, pêssego, lavanda, céu) como a única cor da página.

- **Palavras-chave:** editorial, sereno, sonoro
- **Parece com:** revista de design impressa em papel fosco, estúdio de áudio silencioso, catálogo de vozes
- **Nunca parece com:** painel escuro de desenvolvedor, landing com botão laranja, página com gradiente saturado

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#f5f5f5` | o branco acinzentado da página. **surface `#ffffff`**: cartões brancos sobre ele. **surface-2 `#f0efed`**: a pedra clara de selos e placas de ícone de voz. |
| surface | `--ds-surface` | `#ffffff` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#f0efed` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0c0a09` | tinta quente, 18,1:1. **text-muted `#756f67`**: o "muted" da referência (`#777169`) mede 4,43:1 na página e escureceu ΔE 0,8 até 4,56:1. |
| text-muted | `--ds-text-muted` | `#756f67` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#292524` | a pílula de tinta, rótulo branco a 15,2:1; link e foco na mesma tinta. A marca não tem cor de ação. |
| on-accent | `--ds-on-accent` | `#ffffff` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#292524` | Links e destaque em texto. |
| focus | `--ds-focus` | `#292524` | Anel de foco do teclado. |
| line | `--ds-line` | `#e7e5e4` | o fio padrão. **line-strong `#938d89`**: o "muted soft" (`#a8a29e`) mede 2,3:1 e desceu ΔE 6,7 até 3:1, para bordas de campo. O contorno do botão secundário segue no `#d6d3d1` da referência. |
| line-strong | `--ds-line-strong` | `#938d89` | Bordas de campos e controles. |
| success | `--ds-success` | `#16a34a` | os da referência. |
| danger | `--ds-danger` | `#dc2626` | os da referência. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#7391b0` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#5d9989` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#9787ad` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#b08569` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#af828e` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0c0a09` | Fundo da página. |
| surface | `--ds-surface` | `#1c1917` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#292524` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#ffffff` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#a8a29e` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#ffffff` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#0c0a09` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#ffffff` | Links e destaque em texto. |
| focus | `--ds-focus` | `#ffffff` | Anel de foco do teclado. |
| line | `--ds-line` | `#292524` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#777169` | Bordas de campos e controles. |
| success | `--ds-success` | `#16a34a` | Sucesso. |
| danger | `--ds-danger` | `#dc2626` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#a8c8e8` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#a7e5d3` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#c8b8e0` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#f4c5a8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#e8b8c4` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Newsreader | `clamp(2.5rem, 1.4rem + 3.6vw, 4rem)` | 300 | 1.05 | -0.03em | none |
| Título de seção (`headline`) | Newsreader | `clamp(2rem, 1.5rem + 1.6vw, 3rem)` | 300 | 1.08 | -0.02em | none |
| Título (`title`) | Inter | `1.25rem` | 500 | 1.35 | 0 | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.5 | 0.01em | none |
| Corpo pequeno (`body-sm`) | Inter | `0.9375rem` | 400 | 1.47 | 0.01em | none |
| Rótulo (`label`) | Inter | `0.75rem` | 600 | 1.4 | 0.08em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `16px`, lg `24px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 4px 16px rgb(0 0 0 / .04)`; sobreposição `0 24px 64px -16px rgb(var(--ds-text-rgb) / .18)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `220ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `10px 20px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `9px 19px` | `1px solid #d6d3d1` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `none` |

## Faça

- serifa 300 em todo título de destaque; Inter 400 e 500 no resto, com tracking levemente aberto.
- pílula de tinta como única ação cheia; orbes pastel como única cor.
- muito espaço entre bandas; conteúdo pequeno e preciso.

## Não faça

- cor de ação saturada, negrito na serifa, orbe como fundo de botão, de texto ou de cartão.
- canto vivo em ação, corpo em peso 300.

## Tom de voz

Frases calmas e completas, de tamanho médio, em registro de revista: descreve antes de prometer, sem exclamação e sem superlativo. Títulos curtos e sensoriais. Números em algarismos com unidade nos dados ("32 idiomas", "R$ 84.210"), por extenso na prosa até dez. Chamadas suaves: "Experimentar grátis", "Ouvir um exemplo", "Falar com a equipe".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="elevenlabs" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Newsreader:wght@300&family=Inter:wght@400;500;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=elevenlabs&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=elevenlabs&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/elevenlabs/DESIGN.md (licença MIT). Usado: papéis de cor (branco acinzentado, tinta quente, cinzas de pedra, superfícies escuras e os cinco pastéis das orbes), hierarquia tipográfica (serifa de display em 300 e Inter), raios, espaçamento, elevação e anatomia dos componentes; as orbes pastel do motivo

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

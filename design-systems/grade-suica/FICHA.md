# Grade Suíça (`grade-suica`)

> Grade modular visível, grotesca alinhada à esquerda, numerais grandes e um vermelho de sinal.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Minimalista |
| Tags | grotesca, grade, objetivo, vermelho, claro, escuro |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Archivo (display; pesos 400, 600, 700) |

## Caráter

Grade Suíça. Estilo tipográfico internacional. Grade modular visível, texto alinhado à esquerda, uma grotesca em pesos contrastantes, numerais grandes e um vermelho de sinal; clareza objetiva para consultorias, arquitetura, engenharia, educação técnica e produtos B2B.

- **Palavras-chave:** objetivo, racional, preciso
- **Parece com:** cartaz de exposição de design, relatório de engenharia bem diagramado, sinalização de aeroporto
- **Nunca parece com:** revista pop, página com textura, interface com cantos arredondados e sombras

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | papel offset branco. **surface `#F0F0F0`** e **surface-2 `#E4E4E4`**: módulos cinza da grade, sem borda. |
| surface | `--ds-surface` | `#F0F0F0` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E4E4E4` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0A0A0A` | 19,8:1. **text-muted `#555555`**: 7,5:1 no branco e 6,5:1 no cinza. |
| text-muted | `--ds-text-muted` | `#555555` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#D9000D` | vermelho de sinal, puro e mais claro que um vermelho de carimbo. Botão com rótulo branco (5,3:1), selo e o quadrado marcador. **accent-text `#C4000F`**: o vermelho como texto, 6,3:1 no branco e 5,5:1 no cinza. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#C4000F` | Links e destaque em texto. |
| focus | `--ds-focus` | `#0A0A0A` | anel preto, 19,8:1. |
| line | `--ds-line` | `#DADADA` | régua da grade e separadores. **line-strong `#7A7A7A`**: 4,3:1; campos usam fio preto. |
| line-strong | `--ds-line-strong` | `#7A7A7A` | Bordas de campos e controles. |
| success | `--ds-success` | `#1F7A4D` | Sucesso. |
| danger | `--ds-danger` | `#D9000D` | Erro. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#D9000D` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#0A0A0A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#6E6E6E` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#1E5AA8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#1F7A4D` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#101010` | Fundo da página. |
| surface | `--ds-surface` | `#1B1B1B` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#262626` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F4F4F2` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A8A8A8` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#E3000F` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FF4A4A` | Links e destaque em texto. |
| focus | `--ds-focus` | `#F4F4F2` | Anel de foco do teclado. |
| line | `--ds-line` | `#2E2E2E` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7A7A7A` | Bordas de campos e controles. |
| success | `--ds-success` | `#3FBF7F` | Sucesso. |
| danger | `--ds-danger` | `#FF4A4A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FF3B3B` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#F4F4F2` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#8E8E8E` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#5B9BEF` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#3FBF7F` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Archivo | `clamp(3.25rem, 0.9rem + 9.4vw, 10rem)` | 700 | 0.88 | -0.045em | none |
| Título de seção (`headline`) | Archivo | `clamp(2rem, 1.3rem + 2.8vw, 3.75rem)` | 700 | 0.98 | -0.035em | none |
| Título (`title`) | Archivo | `clamp(1.125rem, 1.05rem + 0.35vw, 1.375rem)` | 600 | 1.25 | -0.012em | none |
| Corpo (`body`) | Archivo | `clamp(1rem, 0.97rem + 0.15vw, 1.0625rem)` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Archivo | `0.875rem` | 400 | 1.45 | normal | none |
| Rótulo (`label`) | Archivo | `0.8125rem` | 600 | 1.25 | 0em | lowercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px var(--ds-text)`; sobreposição `0 0 0 1px var(--ds-text), 0 24px 64px -24px rgb(0 0 0 / .3)`
- **Seção:** `120px` (no celular `64px`); largura máxima `1440px`; margem lateral `clamp(16px, 2.5vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.2,.9,.1,1)`; entrada e saída `cubic-bezier(.7,0,.2,1)`
- **Durações:** hover `150ms`, toque `100ms`, revelação `600ms`, entrada `850ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `16px 20px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `15px 19px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-text)` |
| Selo | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `3px 8px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `16px 0` | `1px solid var(--ds-text)` |

## Faça

- alinhe tudo à esquerda e às colunas; deixe a grade aparecer.
- ordene com numerais; use o vermelho só para sinalizar.
- fotografia em preto e branco, recortes justos.

## Não faça

- centralizar texto, arredondar cantos, sombrear cartões.
- mais de um peso no mesmo título além do destaque; ilustração fofa; gradiente.

## Tom de voz

Objetiva e informativa. Frases curtas, números concretos, nenhum adjetivo de sobra. CTAs: "Começar agora", "Ver o programa", "Falar com a equipe".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="grade-suica" data-mw-mode="light" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=grade-suica&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=grade-suica&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

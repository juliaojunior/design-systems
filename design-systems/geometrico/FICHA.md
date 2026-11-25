# Geométrico (`geometrico`)

> Círculo, quadrado e triângulo nas cores primárias. Rigor de escola de design com humor.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Minimalista |
| Tags | geométrico, primárias, grade, modernismo, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sublinhado |
| Fontes | Outfit (display; pesos 400, 600, 800) |

## Caráter

Geométrico. Rigor lúdico do modernismo de escola de design dos anos 1920. Círculo, quadrado e triângulo nas cores primárias, grade à vista e uma geométrica pesada. Para escolas, arquitetura, eventos de design, brinquedos educativos e marcas que gostam de ordem com humor.

- **Palavras-chave:** construído, primário, lúdico
- **Parece com:** cartaz de exposição de design, escola de arquitetura, brinquedo educativo de madeira, festival de tipografia, editora de livros de arte
- **Nunca parece com:** corporativo frio, luxo, natureza, retrô de pôster vendido em loja de decoração

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F2EEE3` | papel de cartaz, cru. **surface `#E8E3D5`** e **surface-2 `#DCD5C3`**: cartolina, para cartões e faixas. |
| surface | `--ds-surface` | `#E8E3D5` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#DCD5C3` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#111111` | preto de impressão, 16,3:1. **text-muted `#48443C`**: 8,4:1. |
| text-muted | `--ds-text-muted` | `#48443C` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#3A3AF0` | ultramar elétrico. Botão, link, o quadrado da composição, realce de gráfico. Rótulo em papel (5,9:1); como texto, a mesma cor (5,9:1 no papel, 5,4:1 na cartolina). |
| on-accent | `--ds-on-accent` | `#F2EEE3` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#3A3AF0` | Links e destaque em texto. |
| focus | `--ds-focus` | `#111111` | anel preto de 3 px com afastamento de 3 px. |
| line | `--ds-line` | `#D1CAB8` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6D675B` | Bordas de campos e controles. |
| success | `--ds-success` | `#1F7A55` | Sucesso. |
| danger | `--ds-danger` | `#C4231A` | Erro. |
| warning | `--ds-warning` | `#b37407` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#3A3AF0` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D42A1E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#111111` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8F6A00` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#1F7A55` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#141414` | Fundo da página. |
| surface | `--ds-surface` | `#1E1E1E` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#2A2A2A` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F2EEE3` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#B4AFA3` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#6E6EFF` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#0B0B0B` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#9A9AFF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#F2B705` | Anel de foco do teclado. |
| line | `--ds-line` | `#2F2F2F` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7A766C` | Bordas de campos e controles. |
| success | `--ds-success` | `#3FBF8A` | Sucesso. |
| danger | `--ds-danger` | `#FF5A4A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#8A8AFF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FF5A4A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#F2EEE3` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F2B705` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#3FBF8A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Outfit | `clamp(3rem, 1.35rem + 7vw, 8.25rem)` | 800 | 0.9 | -0.045em | none |
| Título de seção (`headline`) | Outfit | `clamp(2.1rem, 1.35rem + 3vw, 3.9rem)` | 800 | 0.98 | -0.035em | none |
| Título (`title`) | Outfit | `clamp(1.25rem, 1.1rem + 0.6vw, 1.6rem)` | 600 | 1.18 | -0.015em | none |
| Corpo (`body`) | Outfit | `clamp(1.0625rem, 1rem + 0.25vw, 1.1875rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Outfit | `0.9375rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Outfit | `0.75rem` | 600 | 1.3 | 0.18em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `999px`
- **Borda:** `2px`
- **Sombras:** elevada `0 20px 40px -24px rgb(0 0 0 / .3)`; sobreposição `0 32px 72px -24px rgb(0 0 0 / .36)`
- **Seção:** `120px` (no celular `64px`); largura máxima `1240px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `16px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 26px` | `2px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `2px solid var(--ds-text)` |
| Selo | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `18px 0` | `2px solid var(--ds-text)` |

## Faça

- componha com no máximo três formas grandes por tela, todas no módulo.
- use cada primária com papel: ultramar para ação, vermelho para dado e forma, amarelo para forma.
- deixe a grade aparecer onde a página fala de método.

## Não faça

- amarelo como texto; formas pequenas espalhadas como confete.
- raio intermediário, sombra em cartão, gradiente, ilustração realista.
- copiar cartaz histórico ou obra de artista; a composição é sempre nova.

## Tom de voz

Clara, didática e com humor seco. Frases curtas e declarativas, como legenda de exposição. Exemplos de CTA: "Inscrever-me no curso", "Ver o programa", "Montar o meu kit".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="geometrico" data-mw-mode="light" data-mw-material="flat" data-mw-em="underline">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;800&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=geometrico&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=geometrico&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

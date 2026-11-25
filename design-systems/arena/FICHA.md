# Arena (`arena`)

> Estádio à noite, verde-volt e condensada em itálico. Energia de campanha esportiva.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Cinematográfico |
| Tags | esporte, condensada, itálico, volt, escuro |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Barlow Condensed (display; pesos 800; itálico); Barlow (body; pesos 400, 600) |

## Caráter

Arena. Energia de campanha esportiva. Estádio à noite, verde-volt só onde há ação, condensada em itálico e cortes diagonais. Para academias, corridas, eventos esportivos, assessorias e produtos de performance.

- **Palavras-chave:** veloz, frontal, competitivo
- **Parece com:** inscrição de maratona, academia de alta performance, lançamento de tênis de corrida, placar de transmissão
- **Nunca parece com:** fitness em tom pastel, academia de bairro com clip-art, chama, raio e halteres de banco de imagem

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0D0F0E` | estádio à noite, um preto com um fio de verde. **surface `#171A18`** e **surface-2 `#222622`**: arquibancada e túnel. |
| surface | `--ds-surface` | `#171A18` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#222622` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F4F6F2` | branco de giz de quadra, nunca branco puro; 17,7:1. **text-muted `#A3A9A1`**: 8,0:1. |
| text-muted | `--ds-text-muted` | `#A3A9A1` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#C8FF2E` | verde-volt. Botão, número em destaque, barra de progresso, faixa diagonal, o líder no gráfico. Rótulo em preto de estádio (16,3:1). No escuro, o volt também é texto (16,3:1). |
| on-accent | `--ds-on-accent` | `#0D0F0E` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#C8FF2E` | Links e destaque em texto. |
| focus | `--ds-focus` | `#C8FF2E` | anel volt de 2 px com afastamento de 3 px. |
| line | `--ds-line` | `#2B2F2C` | campos e controles (4,0:1). |
| line-strong | `--ds-line-strong` | `#6E746F` | campos e controles (4,0:1). |
| success | `--ds-success` | `#3DDC84` | Sucesso. |
| danger | `--ds-danger` | `#FF4B3E` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#C8FF2E` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FF5A1F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2EC8FF` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F4F6F2` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FF4FB8` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F2F3EF` | Fundo da página. |
| surface | `--ds-surface` | `#E6E8E2` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#D9DCD4` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0D0F0E` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#4A4F4B` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0D0F0E` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#C8FF2E` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#3B5C00` | Links e destaque em texto. |
| focus | `--ds-focus` | `#3B5C00` | Anel de foco do teclado. |
| line | `--ds-line` | `#D0D3CB` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6E746F` | Bordas de campos e controles. |
| success | `--ds-success` | `#2E7D4A` | Sucesso. |
| danger | `--ds-danger` | `#C8261B` | Erro. |
| warning | `--ds-warning` | `#b57508` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0D0F0E` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D9420B` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#0B6FB0` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#4E7A00` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C2187A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Barlow Condensed | `clamp(3.5rem, 1.3rem + 9vw, 10.5rem)` | 800 | 0.84 | -0.01em | uppercase |
| Título de seção (`headline`) | Barlow Condensed | `clamp(2.4rem, 1.4rem + 4vw, 5rem)` | 800 | 0.9 | -0.005em | uppercase |
| Título (`title`) | Barlow Condensed | `clamp(1.4rem, 1.2rem + 0.8vw, 1.9rem)` | 800 | 1.05 | 0.01em | uppercase |
| Corpo (`body`) | Barlow | `clamp(1rem, 0.96rem + 0.22vw, 1.125rem)` | 400 | 1.55 | normal | none |
| Corpo pequeno (`body-sm`) | Barlow | `0.9375rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Barlow | `0.75rem` | 600 | 1.3 | 0.14em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `4px`, lg `6px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 24px 60px -20px rgb(0 0 0 / .6)`; sobreposição `0 40px 100px -20px rgb(0 0 0 / .72)`
- **Seção:** `120px` (no celular `64px`); largura máxima `1320px`; margem lateral `clamp(16px, 4vw, 56px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.12,.9,.2,1)`; entrada e saída `cubic-bezier(.85,0,.15,1)`
- **Durações:** hover `140ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `16px 30px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `15px 28px` | `2px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `4px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .88)` | `var(--ds-text)` | - | `14px 0` | `1px solid var(--ds-line)` |

## Faça

- use o volt pouco e onde há ação; o escuro é o palco.
- mostre gente em movimento, de corpo inteiro, com luz dura lateral.
- escreva números de resultado reais e específicos.

## Não faça

- volt em área grande atrás de texto corrido; volt sobre fundo claro.
- chama, raio, halter, punho cerrado, frase motivacional genérica.
- cantos arredondados grandes, sombra colorida, gradiente neon.

## Tom de voz

Frases curtas, verbos no imperativo, números concretos, segunda pessoa. Sem exclamação e sem bordão motivacional. Exemplos de CTA: "Garantir minha vaga", "Começar o treino", "Ver o percurso".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="arena" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,800;1,800&family=Barlow:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=arena&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=arena&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

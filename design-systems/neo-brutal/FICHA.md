# Neo-Brutal (`neo-brutal`)

> Contorno grosso, sombra dura e cor chapada. Barulhento de propósito.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Brutalista |
| Tags | contorno, sombra-dura, cor-chapada, divertido, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Brutalista: bordas grossas, sombra dura deslocada, nada de desfoque |
| Movimento | Elástico |
| Destaque nos títulos | Marca-texto |
| Fontes | Space Grotesk (display; pesos 400, 700); Space Mono (mono; pesos 400, 700) |

## Caráter

Neo-Brutal. Contorno preto grosso, sombra dura deslocada e cor chapada. Barulhento de propósito, para produtos digitais, criadores, newsletters e lançamentos que querem ser lembrados.

- **Palavras-chave:** chapado, tátil, atrevido
- **Parece com:** landing de app independente, zine digital, plataforma de criador, curso de design para iniciantes, newsletter com personalidade
- **Nunca parece com:** banco, luxo, saúde, sóbrio corporativo, nada com gradiente ou desfoque

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFF8E6` | papel creme, para o preto e as cores chapadas vibrarem sem o branco estourar. |
| surface | `--ds-surface` | `#FFFFFF` | cartões e campos, brancos e contornados. **surface-2 `#E4DBFF`**: lilás pastel para selos e blocos alternados. |
| surface-2 | `--ds-surface-2` | `#E4DBFF` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0A0A0A` | preto de nanquim, 18,7:1 no creme. **text-muted `#3B3B3B`**: 10,6:1. O secundário continua escuro; aqui nada sussurra. |
| text-muted | `--ds-text-muted` | `#3B3B3B` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FFE03D` | amarelo-limão de marca-texto. Botão principal, realce de link no hover, destaque de preço. Rótulo preto (15,1:1). **Não vira texto**: no creme, o amarelo some. |
| on-accent | `--ds-on-accent` | `#0A0A0A` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0A0A0A` | links são pretos, sublinhados de 2 px; o amarelo aparece atrás deles no hover. |
| focus | `--ds-focus` | `#3B4BFF` | azul elétrico, 5,5:1, o único lugar onde o azul aparece fora de gráfico. |
| line | `--ds-line` | `rgb(10 10 10 / .16)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#0A0A0A` | Bordas de campos e controles. |
| success | `--ds-success` | `#138A4B` | Sucesso. |
| danger | `--ds-danger` | `#D7263D` | Erro. |
| warning | `--ds-warning` | `#c68108` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#3B4BFF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E8337A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#138A4B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#E2541B` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#0A0A0A` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#131313` | Fundo da página. |
| surface | `--ds-surface` | `#1E1E1E` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#2A2540` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFF8E6` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#C9C4B5` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FFE03D` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#0A0A0A` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFE03D` | Links e destaque em texto. |
| focus | `--ds-focus` | `#8C95FF` | Anel de foco do teclado. |
| line | `--ds-line` | `rgb(255 248 230 / .18)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#FFF8E6` | Bordas de campos e controles. |
| success | `--ds-success` | `#4CD38A` | Sucesso. |
| danger | `--ds-danger` | `#FF5C6C` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#8C95FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FF6FA6` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#4CD38A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#FF8A4C` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FFF8E6` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Space Grotesk | `clamp(3rem, 1.5rem + 6.4vw, 7rem)` | 700 | 0.92 | -0.045em | none |
| Título de seção (`headline`) | Space Grotesk | `clamp(2.1rem, 1.3rem + 3vw, 3.75rem)` | 700 | 1 | -0.035em | none |
| Título (`title`) | Space Grotesk | `clamp(1.25rem, 1.08rem + 0.7vw, 1.75rem)` | 700 | 1.15 | -0.02em | none |
| Corpo (`body`) | Space Grotesk | `clamp(1rem, 0.96rem + 0.22vw, 1.125rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Space Grotesk | `0.9375rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Space Mono | `0.75rem` | 700 | 1.3 | 0.06em | uppercase |
| Mono (`mono`) | Space Mono | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `10px`, lg `16px`, pílula `999px`
- **Borda:** `3px`
- **Sombras:** elevada `10px 10px 0 var(--ds-text)`; sobreposição `14px 14px 0 var(--ds-text)`
- **Seção:** `112px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 40px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `16px 26px` | `3px solid var(--ds-text)` |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `16px 26px` | `3px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `3px solid var(--ds-text)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `3px solid var(--ds-text)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | `2px solid var(--ds-text)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `16px 0` | `3px solid var(--ds-text)` |

## Faça

- mantenha a sombra sempre no mesmo ângulo e tamanho por nível.
- use os quatro pastéis para cartões e o amarelo só para ação e realce.
- deixe o texto preto em tudo, inclusive sobre cor.

## Não faça

- desfoque, gradiente, vidro, sombra suave, contorno cinza.
- amarelo como cor de texto no fundo claro.
- mais de dois elementos girados por tela; a bagunça precisa parecer de propósito.

## Tom de voz

Direta, divertida, um pouco convencida. Frases curtas, primeira pessoa do plural, humor sem piada interna. Exemplos de CTA: "Quero o meu agora", "Bora testar de graça", "Me manda a newsletter".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="neo-brutal" data-mw-mode="light" data-mw-material="brutal" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;700&family=Space+Mono:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=neo-brutal&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=neo-brutal&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

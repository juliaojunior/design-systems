# Champagne (`champagne`)

> Cetim rosado sob vidro fosco e uma didone delicada. Beleza que respira.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Luxo |
| Tags | vidro, claro, rosé, beleza, delicado |
| Modos | padrão claro; não tem modo alternativo |
| Material | Vidro fosco: desfoque do que está atrás; vira sólido com transparência reduzida |
| Movimento | Calmo |
| Destaque nos títulos | Degradê |
| Fontes | Italiana (display; pesos 400); Lato (body; pesos 400, 700) |

## Caráter

Champagne. Cetim rosado sob vidro fosco. Leve, arejado e feminino para estética, beleza, spa, joalheria delicada, casamentos e cosméticos.

- **Palavras-chave:** arejado, sedoso, gentil
- **Parece com:** clínica de estética de alto padrão, perfumaria de nicho, convite de casamento moderno
- **Nunca parece com:** farmácia, rosa-chiclete infantil, promoção de cosmético com estrelas piscando

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F9F1EC` | marfim rosado. É a pele do sistema. |
| surface | `--ds-surface` | `#FFFBF8` | a cor do vidro. Em cartões entra com 58 % de opacidade (`material.tint`), desfoque de 22 px e saturação de 1,6. |
| surface-2 | `--ds-surface-2` | `#F2E6DE` | cetim liso para badges, tabelas e o fundo sólido do vidro quando não há `backdrop-filter`. |
| text | `--ds-text` | `#3A2A26` | cacau, 12,2:1. Nunca preto. |
| text-muted | `--ds-text-muted` | `#75605A` | 5,3:1 no fundo e 5,5:1 no vidro sobre o fundo liso. |
| accent | `--ds-accent` | `#984F62` | rosé antigo, a cor de um batom de cetim. Botões e um marcador por seção. Rótulo marfim, 5,5:1. Como texto, `accent-text #8E4A5C` (5,7:1). |
| on-accent | `--ds-on-accent` | `#FFF8F4` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#8E4A5C` | Links e destaque em texto. |
| focus | `--ds-focus` | `#7A5BA0` | lilás, 4,9:1, distinto do rosé para o foco nunca se confundir com o botão. |
| line | `--ds-line` | `#EBDCD3` | divisores. **line-strong `#9A7D72`**: borda de campos, 3,4:1. |
| line-strong | `--ds-line-strong` | `#9A7D72` | Bordas de campos e controles. |
| success | `--ds-success` | `#4E8063` | Sucesso. |
| danger | `--ds-danger` | `#B0413E` | Erro. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#984F62` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#9A7A3E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#8A6E9E` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#4F8580` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#5A3F37` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Italiana | `clamp(3rem, 1.3rem + 6.4vw, 7.25rem)` | 400 | 1 | 0.005em | none |
| Título de seção (`headline`) | Italiana | `clamp(2.1rem, 1.4rem + 2.8vw, 3.75rem)` | 400 | 1.08 | 0.01em | none |
| Título (`title`) | Italiana | `clamp(1.45rem, 1.25rem + 0.8vw, 1.95rem)` | 400 | 1.2 | 0.02em | none |
| Corpo (`body`) | Lato | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | Lato | `0.9375rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | Lato | `0.72rem` | 700 | 1.3 | 0.17em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `10px`, md `22px`, lg `36px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 30px 80px -30px rgb(90 50 60 / .32)`; sobreposição `0 40px 120px -30px rgb(var(--ds-text-rgb) / .38)`
- **Seção:** `136px` (no celular `80px`); largura máxima `1200px`; margem lateral `clamp(18px, 5vw, 64px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `280ms`, toque `100ms`, revelação `950ms`, entrada `1200ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 30px` | - |
| Botão secundário | `rgb(var(--ds-surface-rgb) / .6)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 28px` | `1px solid rgb(255 255 255 / .85)` |
| Cartão | `rgb(var(--ds-surface-rgb) / .58)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `36px` | `1px solid rgb(255 255 255 / .7)` |
| Campo | `rgb(var(--ds-surface-rgb) / .72)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 18px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 14px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .7)` | `var(--ds-text)` | - | `18px 0` | `1px solid rgb(255 255 255 / .6)` |

## Faça

- vidro sempre sobre cetim, foto ou halo; nunca sobre a cor lisa.
- fotografia de pele real, luz suave, tons quentes.

## Não faça

- rosa saturado, glitter, brilho neon, texto sobre o vidro sem medir no pixel mais claro do fundo.
- Italiana abaixo de 23 px ou em caixa alta longa.
- mais de três painéis desfocados visíveis ao mesmo tempo.

## Tom de voz

Calorosa e cuidadosa, em segunda pessoa, sem promessas de milagre. CTAs: "Agendar minha avaliação", "Conhecer os tratamentos", "Reservar meu horário".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="champagne" data-mw-mode="light" data-mw-material="glass" data-mw-em="gradient">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Italiana:wght@400&family=Lato:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=champagne&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=champagne&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

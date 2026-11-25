# Lovable (`lovable`)

> Creme de pergaminho, sans humanista seminegrita e apertada e botão escuro de 6 px com relevo interno. Um amanhecer difuso em azul, rosa e laranja atrás do hero.

**Estilo de marca.** Este sistema recria o visual da marca Lovable como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Lovable) |
| Família | Minimalista |
| Tags | creme, sans, quente, gradiente, ferramenta |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Figtree (display; pesos 400, 600) |

## Caráter

Lovable. Creme de pergaminho, sans humanista seminegrita e apertada, cinzas tirados de um único carvão e botão escuro de 6 px com relevo interno; um amanhecer difuso em azul, rosa e laranja atrás do hero.

- **Palavras-chave:** acolhedor, artesanal, calmo
- **Parece com:** caderno de capa dura, estúdio pequeno de software, ferramenta que dá vontade de abrir
- **Nunca parece com:** painel escuro de desenvolvedor, landing com acento saturado, site corporativo em branco puro

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#f7f4ed` | o mesmo creme na página e nos cartões, como a referência manda; o cartão se separa pelo fio. **surface-2 `#eeebe5`**: o carvão a 4 % sobre o creme, para hover e abas. |
| surface | `--ds-surface` | `#f7f4ed` | o mesmo creme na página e nos cartões, como a referência manda; o cartão se separa pelo fio. **surface-2 `#eeebe5`**: o carvão a 4 % sobre o creme, para hover e abas. |
| surface-2 | `--ds-surface-2` | `#eeebe5` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#1c1c1c` | o carvão, 15,5:1. **text-muted `#5f5f5d`**: o cinza de apoio da referência, 5,8:1. |
| text-muted | `--ds-text-muted` | `#5f5f5d` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#1c1c1c` | o botão escuro, 16,5:1. Links também em carvão, com sublinhado. |
| on-accent | `--ds-on-accent` | `#fcfbf8` | o botão escuro, 16,5:1. Links também em carvão, com sublinhado. |
| accent-text | `--ds-accent-text` | `#1c1c1c` | Links e destaque em texto. |
| focus | `--ds-focus` | `#3b82f6` | o azul do anel de foco da referência, sólido (3,35:1). |
| line | `--ds-line` | `#eceae4` | o fio morno de cartões, imagens e divisores. **line-strong `#8f8d88`**: a borda interativa da referência é o carvão a 40 % (cerca de `#a4a29d` no creme, 2,3:1); para borda de campo ela desceu ΔE 6,8 até 3:1. O contorno do botão secundário segue em carvão a 40 %. |
| line-strong | `--ds-line-strong` | `#8f8d88` | Bordas de campos e controles. |
| success | `--ds-success` | `#2f9e58` | escolhidos para ler no creme; a referência não tem paleta semântica. |
| danger | `--ds-danger` | `#d93838` | escolhidos para ler no creme; a referência não tem paleta semântica. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#3b6fe0` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#e94e8a` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#ea6432` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8b5cf6` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#5f5f5d` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Figtree | `clamp(2.5rem, 1.5rem + 3.2vw, 3.75rem)` | 600 | 1.05 | -0.025em | none |
| Título de seção (`headline`) | Figtree | `clamp(2rem, 1.5rem + 1.6vw, 3rem)` | 600 | 1.05 | -0.025em | none |
| Título (`title`) | Figtree | `1.25rem` | 400 | 1.25 | 0 | none |
| Corpo (`body`) | Figtree | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Figtree | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Figtree | `0.875rem` | 400 | 1.5 | 0 | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `12px`, lg `16px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 4px 12px rgb(0 0 0 / .1)`; sobreposição `0 24px 60px -12px rgb(var(--ds-text-rgb) / .25)`
- **Seção:** `128px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 40px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1100ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `8px 16px` | `inset 0 .5px 0 rgb(255 255 255 / .2), inset 0 0 0 .5px rgb(0 0 0 / .2), 0 1px 2px rgb(0 0 0 / .05)` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `8px 16px` | `1px solid rgb(var(--ds-text-rgb) / .4)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | `1px solid var(--ds-line)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `none` |

## Faça

- creme `#f7f4ed` como base de tudo; branco puro está fora.
- cinzas como opacidades do carvão; fio morno no lugar de sombra.
- o relevo interno no botão escuro; é o detalhe que mais identifica a marca.
- títulos em 600 apertados; corpo, botões e títulos pequenos em 400.

## Não faça

- acento saturado na interface, negrito 700, sombra pesada em cartão, pílula em botão retangular, tracking aberto em título.

## Tom de voz

Frases curtas e calorosas, em segunda pessoa, com um toque de entusiasmo sem exclamação em série. Títulos que convidam a fazer, com verbo no começo ("Monte seu painel numa tarde"). Números redondos e em algarismos nas estatísticas ("2 mil projetos", "10 minutos"). Chamadas simples: "Começar a construir", "Ver exemplos", "Entrar".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="lovable" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Figtree:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=lovable&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=lovable&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/lovable/DESIGN.md (licença MIT). Usado: papéis de cor (creme, carvão e a escala de cinzas por opacidade, fios mornos, anel de foco), hierarquia tipográfica, raios, espaçamento, sombra interna do botão e anatomia dos componentes; o amanhecer difuso do hero no motivo

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

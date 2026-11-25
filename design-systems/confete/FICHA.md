# Confete (`confete`)

> Festa em cores de bala, com blocos redondos e confete espalhado. Alegria que vende sem virar bagunça.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Lúdico |
| Tags | festa, multicolor, redondo, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Sublinhado |
| Fontes | Bricolage Grotesque (display; pesos 400, 600, 800) |

## Caráter

Confete. Festa em cores de bala. Blocos redondos, confete geométrico espalhado e um rosa-chiclete que chama para a ação. Para doces, festas, eventos, presentes e marcas que vendem alegria.

- **Palavras-chave:** festivo, redondo, multicolor, generoso
- **Parece com:** convite de aniversário de um estúdio de design, confeitaria artesanal, loja de presentes, app de eventos
- **Nunca parece com:** papelaria infantil com fonte de quadrinho, landing de cassino, painel corporativo, template com gradiente roxo

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFF8EC` | creme de glacê. O branco puro fica para os cartões, que assim saltam do fundo sem sombra. |
| surface | `--ds-surface` | `#FFFFFF` | cartão branco e faixa de baunilha para alternar seções. |
| surface-2 | `--ds-surface-2` | `#FFEFD6` | cartão branco e faixa de baunilha para alternar seções. |
| text | `--ds-text` | `#1E1B4B` | anil profundo, 15:1 no creme. É também o rótulo do botão rosa. |
| text-muted | `--ds-text-muted` | `#57527E` | anil acinzentado para apoio e legendas. |
| accent | `--ds-accent` | `#F2508A` | rosa-chiclete. Um elemento preenchido por seção: o botão principal ou um adesivo. O rótulo é anil (4,8:1), porque branco nesse rosa mede só 3,3:1. Como texto e link, o rosa escurece para framboesa `accent-text #C21A5B`. |
| on-accent | `--ds-on-accent` | `#1E1B4B` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#C21A5B` | Links e destaque em texto. |
| focus | `--ds-focus` | `#5B45E0` | violeta, distinto do rosa para o anel de foco nunca sumir num botão. |
| line | `--ds-line` | `#F0E2CC` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#847DAA` | Bordas de campos e controles. |
| success | `--ds-success` | `#0E8A5F` | Sucesso. |
| danger | `--ds-danger` | `#D7322B` | Erro. |
| warning | `--ds-warning` | `#c68108` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#E5427F` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#7457E8` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#0E9467` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#C27A00` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#1B88D0` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#17143A` | Fundo da página. |
| surface | `--ds-surface` | `#221E4D` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#2D2860` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFF4E6` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#C9C1E6` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FF6B9A` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#1E1B4B` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FF8FB3` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFC94D` | Anel de foco do teclado. |
| line | `--ds-line` | `#353069` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7D74B8` | Bordas de campos e controles. |
| success | `--ds-success` | `#43D9A3` | Sucesso. |
| danger | `--ds-danger` | `#FF7A6B` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FF7BA6` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#A894FF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#43D9A3` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#FFC23D` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#5BB8FF` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Bricolage Grotesque | `clamp(3rem, 1.5rem + 6.2vw, 7rem)` | 800 | 0.92 | -0.045em | none |
| Título de seção (`headline`) | Bricolage Grotesque | `clamp(2.1rem, 1.3rem + 3vw, 3.75rem)` | 800 | 1 | -0.035em | none |
| Título (`title`) | Bricolage Grotesque | `clamp(1.3rem, 1.1rem + 0.7vw, 1.75rem)` | 800 | 1.12 | -0.02em | none |
| Corpo (`body`) | Bricolage Grotesque | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Bricolage Grotesque | `0.9375rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Bricolage Grotesque | `0.8125rem` | 600 | 1.2 | 0.06em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `12px`, md `22px`, lg `32px`, pílula `999px`
- **Borda:** `2px`
- **Sombras:** elevada `0 14px 36px -14px rgb(16 12 48 / .24)`; sobreposição `0 28px 72px -18px rgb(16 12 48 / .34)`
- **Seção:** `120px` (no celular `72px`); largura máxima `1200px`; margem lateral `clamp(16px, 4.5vw, 56px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `950ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `16px 30px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 28px` | `2px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 18px` | `2px solid var(--ds-line-strong)` |
| Selo | `rgb(var(--ds-accent-rgb) / .16)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 14px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `16px 0` | - |

## Faça

- alterne as tintas; deixe o confete nas bordas; use o rosa uma vez por seção.
- fotografia de produto sobre fundo de cor chapada, numa das tintas.

## Não faça

- texto sobre confete, confete animado em loop contínuo, mais de 12 peças por tela.
- gradiente arco-íris, sombra em cartão, rótulo branco no botão rosa.
- misturar uma segunda família tipográfica "divertida"; a festa está nas formas, não em fontes de quadrinho.

## Tom de voz

Alegre e direto, frases curtas, verbo no começo. Uma exclamação por página, no máximo, e nunca em CTA. Exemplos de CTA: "Quero montar minha festa", "Escolher os sabores", "Ver o kit completo".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="confete" data-mw-mode="light" data-mw-material="flat" data-mw-em="underline">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;600;800&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=confete&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=confete&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

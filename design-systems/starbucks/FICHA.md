# Starbucks (`starbucks`)

> Creme quente de café, verde de avental nas ações e verde-escuro de casa nas faixas; sans amigável com tracking apertado, pílulas e cartões de 12 px.

**Estilo de marca.** Este sistema recria o visual da marca Starbucks como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Starbucks) |
| Família | Orgânico |
| Tags | sans, claro, café, verde, creme |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Cor de destaque |
| Fontes | Nunito Sans (display; pesos 400, 600) |

## Caráter

Starbucks. Café de rua em creme quente com quatro verdes de papéis definidos, sans amigável de tracking apertado, pílulas verdes e faixas verde-escuras que fecham a página.

- **Palavras-chave:** acolhedor, legível, confiante
- **Parece com:** cardápio de cafeteria, programa de fidelidade, página de produto de bebida
- **Nunca parece com:** página fria em branco puro, editorial de moda, painel técnico

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F2F0EB` | o creme quente de guardanapo e parede de loja. Branco puro como fundo quebra a temperatura. |
| surface | `--ds-surface` | `#FFFFFF` | cartões e modais brancos; a cerâmica separa zonas e lava faixas suaves. |
| surface-2 | `--ds-surface-2` | `#EDEBE9` | cartões e modais brancos; a cerâmica separa zonas e lava faixas suaves. |
| text | `--ds-text` | `#1F1F1F` | o preto a 87 % da referência, composto sobre o creme. 14,5:1. Nunca preto puro. |
| text-muted | `--ds-text-muted` | `#666563` | o preto a 58 %, composto sobre o creme; 5,11:1 no creme e 5,82:1 no branco. |
| accent | `--ds-accent` | `#00754A` | o verde de ação, com rótulo branco a 5,76:1. Como texto (`accent-text`) entra o verde de marca `#006241`, o dos títulos, 6,53:1 no creme. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#006241` | Links e destaque em texto. |
| focus | `--ds-focus` | `#00754A` | Anel de foco do teclado. |
| line | `--ds-line` | `#D6DBDE` | o fio de campo da referência é `#D6DBDE` (decorativo, não chega a 3:1); a borda de campo e o contorno do botão escuro usam a tinta a 58 %. |
| line-strong | `--ds-line-strong` | `#666563` | o fio de campo da referência é `#D6DBDE` (decorativo, não chega a 3:1); a borda de campo e o contorno do botão escuro usam a tinta a 58 %. |
| success | `--ds-success` | `#00754A` | o verde de ação e o vermelho de erro da referência. |
| danger | `--ds-danger` | `#C82014` | o verde de ação e o vermelho de erro da referência. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#00754A` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#1E3932` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#AC8439` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#C82014` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#666563` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Nunito Sans | `clamp(2.5rem, 1.5rem + 3.6vw, 5rem)` | 600 | 1.12 | -0.01em | none |
| Título de seção (`headline`) | Nunito Sans | `clamp(1.75rem, 1.3rem + 1.6vw, 2.8125rem)` | 600 | 1.2 | -0.01em | none |
| Título (`title`) | Nunito Sans | `1.5rem` | 600 | 1.5 | -0.01em | none |
| Corpo (`body`) | Nunito Sans | `1rem` | 400 | 1.5 | -0.01em | none |
| Corpo pequeno (`body-sm`) | Nunito Sans | `0.875rem` | 400 | 1.5 | -0.01em | none |
| Rótulo (`label`) | Nunito Sans | `0.8125rem` | 600 | 1.5 | 0.1em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `12px`, lg `12px`, pílula `50px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 6px rgb(0 0 0 / .24), 0 8px 12px rgb(0 0 0 / .14)`; sobreposição `0 0 6px rgb(0 0 0 / .24), 0 8px 12px rgb(0 0 0 / .14)`
- **Seção:** `64px` (no celular `40px`); largura máxima `1280px`; margem lateral `clamp(16px, 3vw, 40px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.25,.46,.45,.94)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `900ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `8px 18px` | `1px solid var(--ds-accent)` |
| Botão secundário | `transparent` | `var(--ds-accent)` | `var(--ds-radius-pill)` | `8px 18px` | `1px solid var(--ds-accent)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `none` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px` | `1px solid var(--ds-line-strong)` |
| Selo | `#D4E9E2` | `var(--ds-data-2)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-surface)` | `var(--ds-text)` | - | `16px 0` | `none` |

## Faça

- fundo creme ou cerâmica, nunca branco puro; branco é cartão.
- cada verde no seu papel (marca nos títulos, ação nos botões, casa nas faixas, claro nos estados).
- pílula em todo botão, encolhendo a 95 % ao toque; sombras leves empilhadas.

## Não faça

- gradiente, sombra única pesada, botão de canto reto.
- dourado fora de recompensa; serifa ou manuscrita no fluxo de compra.
- texto em preto puro.

## Tom de voz

Calorosa e direta, como atendente que conhece o cliente: frases curtas, segunda pessoa, verbos de convite ("Experimente", "Peça", "Junte pontos"). Títulos em sentença comum, sem ponto. Números concretos ("Grande, 473 ml", "140 calorias", "200 pontos"). Uma pitada de afeto, nunca exagero, sem exclamação em série. Nenhum slogan da marca de referência.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="starbucks" data-mw-mode="light" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=starbucks&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=starbucks&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/starbucks/DESIGN.md (licença MIT). Usado: papéis de cor (creme e cerâmica, os quatro verdes e o verde-claro, o dourado, tintas a 87 % e 58 %, vermelho), hierarquia tipográfica e tracking, raios, espaçamento, sombras em camadas, faixa verde-escura e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

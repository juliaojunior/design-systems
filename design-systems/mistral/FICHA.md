# Mistral AI (`mistral`)

> Branco com cartões creme-amarelo, serifa fina nos títulos e laranja saturado nas ações. Montanhas ao pôr do sol no hero e listras de pôr do sol fechando a página.

**Estilo de marca.** Este sistema recria o visual da marca Mistral AI como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Mistral AI) |
| Família | Editorial |
| Tags | serifa, claro, laranja, creme, pôr do sol |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Instrument Serif (display; pesos 400); Inter (body; pesos 400, 500, 600); JetBrains Mono (mono; pesos 400) |

## Caráter

Mistral AI. Branco com cartões creme-amarelo, títulos numa serifa fina de display e laranja saturado nas ações; montanhas ao pôr do sol no hero e a faixa de listras de pôr do sol fechando a página.

- **Palavras-chave:** editorial, ensolarado, sóbrio
- **Parece com:** revista de viagem bem diagramada, relatório europeu de tecnologia, página de produto com luz de fim de tarde
- **Nunca parece com:** painel escuro de desenvolvedor, landing com botões em pílula, site com gradiente roxo

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#ffffff` | o branco da página. O creme fica nos cartões, nos painéis e na faixa de rodapé. |
| surface | `--ds-surface` | `#fff8e0` | o creme-amarelo dos cartões e formulários e o creme mais carregado dos selos. Cartão creme leva fio bege `#e6d5a8`. |
| surface-2 | `--ds-surface-2` | `#fff0c2` | o creme-amarelo dos cartões e formulários e o creme mais carregado dos selos. Cartão creme leva fio bege `#e6d5a8`. |
| text | `--ds-text` | `#1f1f1f` | a tinta, 16,5:1 no branco. **text-muted `#4a4a4a`**: o "slate" da referência, 8,3:1 no creme. |
| text-muted | `--ds-text-muted` | `#4a4a4a` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#d64200` | o laranja da Mistral é `#fa520f`, e o rótulo branco nele mede 3,34:1. O laranja desceu o menor passo de luminosidade em OKLCH (ΔE 8,5) até o branco medir 4,53:1. É o preenchimento do botão, da faixa final e da barra do mês corrente. |
| on-accent | `--ds-on-accent` | `#ffffff` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#cc3a05` | o "orange deep" da própria referência, 5,0:1 no branco e 4,7:1 no creme; link, rótulo de seção e números de destaque. |
| focus | `--ds-focus` | `#fa520f` | o laranja original, intacto, no anel de foco (3,34:1). |
| line | `--ds-line` | `#e5e5e5` | o fio da referência e, para borda de campo, o cinza "stone" (`#8a8a8a`, 3,45:1); o "hairline strong" `#c7c7c7` da referência mede 1,7:1 e fica só no contorno do botão secundário. |
| line-strong | `--ds-line-strong` | `#8a8a8a` | o fio da referência e, para borda de campo, o cinza "stone" (`#8a8a8a`, 3,45:1); o "hairline strong" `#c7c7c7` da referência mede 1,7:1 e fica só no contorno do botão secundário. |
| success | `--ds-success` | `#2e7d32` | a referência não tem paleta semântica; o verde é neutro e o erro reaproveita o laranja escuro. |
| danger | `--ds-danger` | `#cc3a05` | a referência não tem paleta semântica; o verde é neutro e o erro reaproveita o laranja escuro. |
| warning | `--ds-warning` | `#c68108` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#cb7f07` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#fa520f` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#1f1f1f` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8f2a05` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#6a6a6a` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Instrument Serif | `clamp(2.75rem, 1.2rem + 5vw, 5.25rem)` | 400 | 1.05 | -0.018em | none |
| Título de seção (`headline`) | Instrument Serif | `clamp(2.25rem, 1.6rem + 2vw, 3.25rem)` | 400 | 1.12 | -0.01em | none |
| Título (`title`) | Inter | `clamp(1.125rem, 1.05rem + 0.35vw, 1.375rem)` | 500 | 1.3 | 0 | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.55 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Inter | `0.6875rem` | 600 | 1.4 | 0.09em | uppercase |
| Mono (`mono`) | JetBrains Mono | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `12px`, lg `16px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 4px 12px rgb(0 0 0 / .04)`; sobreposição `0 16px 48px -8px rgb(0 0 0 / .12)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `800ms`, entrada `1100ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `10px 20px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 20px` | `1px solid #c7c7c7` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `1px solid #e6d5a8` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid #ededed` |

## Faça

- feche toda página com a faixa de pôr do sol, de borda a borda.
- serifa fina no hero e nos números de destaque; Inter em todo o resto.
- creme-amarelo em painéis, cartões e rodapé; laranja só em ação e estado ativo.
- 8 px em botões e 12 px em cartões, sempre.

## Não faça

- pílula em botão, sombra pesada em cartão, cor fora da paleta laranja, amarelo e creme.
- entrelinha do hero acima de 1,05.

## Tom de voz

Frases curtas e confiantes, de tom europeu e sóbrio, sem exclamação. Títulos de duas partes com ponto final ("Previsão de caixa. Toda segunda-feira."). Números em algarismos com unidade nas estatísticas ("75%", "3x"), por extenso na prosa até dez. Chamadas diretas: "Começar agora", "Falar com a equipe", "Ver os planos".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="mistral" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Instrument+Serif:wght@400&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=mistral&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=mistral&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/mistral.ai/DESIGN.md (licença MIT). Usado: papéis de cor (branco, cremes, laranja, tons de pôr do sol e cinzas), hierarquia tipográfica (serifa de display e Inter), raios, espaçamento, elevação e anatomia dos componentes; a faixa de pôr do sol e o hero de montanha do motivo

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

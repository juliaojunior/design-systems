# Cal.com (`cal`)

> Branco, títulos em Cal Sans apertada e botão quase preto de 8 px. Cartões cinza-claro sem borda e a agenda do produto à mostra.

**Estilo de marca.** Este sistema recria o visual da marca Cal.com como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Cal.com) |
| Família | Minimalista |
| Tags | sans, claro, monocromático, agenda, produto |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Cal Sans (display; pesos 400); Inter (body; pesos 400, 500, 600); JetBrains Mono (mono; pesos 400) |

## Caráter

Cal.com. Software de agenda com cara de produto pronto. Tela branca, títulos em Cal Sans apertada, botão quase preto de 8 px, cartões cinza-claro sem borda e a própria interface do produto mostrada dentro dos cartões.

- **Palavras-chave:** amigável, direto, organizado
- **Parece com:** SaaS de agendamento, ferramenta de produtividade, produto de código aberto bem cuidado
- **Nunca parece com:** 

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | Fundo da página. |
| surface | `--ds-surface` | `#F5F5F5` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#F8F9FA` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#111111` | títulos, corpo de destaque e o botão, 18,9:1 no branco. |
| text-muted | `--ds-text-muted` | `#686F7D` | o cinza secundário da referência (`#6B7280`) escurecido um passo mínimo, porque media 4,43:1 sobre os cartões `#F5F5F5`; agora mede 5,05:1 no branco e 4,63:1 no cartão. O cinza de corpo `#374151` continua disponível para parágrafos longos. |
| accent | `--ds-accent` | `#111111` | a ação é monocromática. Botão, faixa final e plano em destaque usam o quase preto; **on-accent** é branco (18,9:1). **accent-text** também é `#111111`: links ficam em tinta, sublinhados. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#111111` | Links e destaque em texto. |
| focus | `--ds-focus` | `#3B82F6` | o azul de destaque da referência, 3,68:1, usado no anel de foco e nos horários do calendário. |
| line | `--ds-line` | `#E5E7EB` | fios, campos em repouso, contorno das janelas do produto. **line-strong `#898989`**: borda de campo, 3,5:1. |
| line-strong | `--ds-line-strong` | `#898989` | Bordas de campos e controles. |
| success | `--ds-success` | `#00A972` | Sucesso. |
| danger | `--ds-danger` | `#EF4444` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#3B82F6` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#8B5CF6` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#EC4899` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#D87208` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#00A16A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Cal Sans | `clamp(2.25rem, 1.3rem + 3.8vw, 4rem)` | 400 | 1.05 | -0.01em | none |
| Título de seção (`headline`) | Cal Sans | `clamp(1.875rem, 1.35rem + 2vw, 3rem)` | 400 | 1.1 | -0.008em | none |
| Título (`title`) | Inter | `clamp(1.125rem, 1rem + 0.5vw, 1.375rem)` | 600 | 1.3 | -0.012em | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Inter | `0.8125rem` | 600 | 1.4 | normal | none |
| Mono (`mono`) | JetBrains Mono | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 2px rgb(0 0 0 / .05), 0 4px 12px rgb(0 0 0 / .08)`; sobreposição `0 16px 48px -12px rgb(0 0 0 / .18)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `650ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `12px 20px` | - |
| Botão secundário | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 20px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- Cal Sans em todo título e Inter em todo o resto.
- mostre a interface real do produto do usuário dentro de janelas brancas.
- alterne faixas brancas e cinza e feche a página no rodapé escuro.

## Não faça

- botão colorido; a ação é quase preta, e os pastéis ficam em avatar, etiqueta e dado.
- cartões com raio acima de 16 px, display em negrito sintético ou sombra pesada.

## Tom de voz

Amigável e objetiva: frases médias, segunda pessoa, verbos concretos ("agende", "compartilhe", "conecte"). Explica o ganho em tempo e em passos, sem exagero. Números em algarismos, horários no formato brasileiro ("14h30", "30 minutos", "5 integrações"). CTAs curtos: "Criar conta grátis", "Ver como funciona".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="cal" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Cal+Sans:wght@400&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=cal&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=cal&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/cal/DESIGN.md (licença MIT). Usado: papéis de cor, hierarquia tipográfica, raios, espaçamento, elevação e anatomia dos componentes; a grade de calendário do motivo

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

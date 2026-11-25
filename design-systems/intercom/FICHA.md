# Intercom (`intercom`)

> Creme quente com cartões brancos de fio fino, tinta carvão e botões retangulares de 8 px; um laranja vivo só no selo e na série de destaque.

**Estilo de marca.** Este sistema recria o visual da marca Intercom como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Intercom) |
| Família | Editorial |
| Tags | creme, carvão, produto, atendimento, laranja |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Rethink Sans (display; pesos 400, 500); JetBrains Mono (mono; pesos 400) |

## Caráter

Intercom. Publicação de produto sobre creme quente, cartões brancos flutuantes com fio fino, tinta carvão, botões retangulares de 8 px e um laranja vivo reservado ao selo e à série de destaque.

- **Palavras-chave:** editorial, contido, orientado a produto
- **Parece com:** plataforma de atendimento ao cliente, software de suporte com IA, documentação de produto bem escrita
- **Nunca parece com:** painel neon, marca infantil, landing de gradiente

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F5F1EC` | o creme que define a marca. Nunca branco puro como fundo de página. |
| surface | `--ds-surface` | `#FFFFFF` | cartões, telas do produto, campos e o botão secundário. Hierarquia é a troca do creme para o branco. |
| surface-2 | `--ds-surface-2` | `#EBE7E1` | um creme mais escuro para faixas de desconto e linhas alternadas. |
| text | `--ds-text` | `#111111` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#626260` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#111111` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#111111` | Links e destaque em texto. |
| focus | `--ds-focus` | `#111111` | Anel de foco do teclado. |
| line | `--ds-line` | `#D3CEC6` | fio dos cartões. **line-strong `#7B7B78`**: o "ink-subtle" da referência, 3,8:1, para bordas de campo. |
| line-strong | `--ds-line-strong` | `#7B7B78` | Bordas de campos e controles. |
| success | `--ds-success` | `#0A9A3A` | Sucesso. |
| danger | `--ds-danger` | `#C41C1C` | Erro. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#F55200` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FF2067` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#00869A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#0A9A3A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#0007CB` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Rethink Sans | `clamp(2.5rem, 1.4rem + 3.8vw, 4.5rem)` | 500 | 1.05 | -0.028em | none |
| Título de seção (`headline`) | Rethink Sans | `clamp(2.125rem, 1.5rem + 2vw, 3.5rem)` | 500 | 1.1 | -0.025em | none |
| Título (`title`) | Rethink Sans | `clamp(1.25rem, 1.15rem + 0.4vw, 1.375rem)` | 500 | 1.25 | -0.014em | none |
| Corpo (`body`) | Rethink Sans | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.5 | -0.004em | none |
| Corpo pequeno (`body-sm`) | Rethink Sans | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Rethink Sans | `0.875rem` | 500 | 1.3 | normal | none |
| Mono (`mono`) | JetBrains Mono | `0.8125rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 2px rgb(var(--ds-text-rgb) / .06), 0 8px 24px -8px rgb(var(--ds-text-rgb) / .12)`; sobreposição `0 24px 64px -16px rgb(var(--ds-text-rgb) / .25)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `750ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `10px 18px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 18px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `#FF5600` | `var(--ds-text)` | `var(--ds-radius-sm)` | `3px 8px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `10px 0` | `none` |

## Faça

- creme no chão, branco nos cartões; a tela do produto no centro de cada seção.
- laranja só no selo, na série principal do gráfico e na ação de IA.
- a página leva o nome e a marca do usuário. Nunca o nome, o logotipo, o emblema, a mascote, os slogans, as fotos de produto ou os ícones da marca de referência.

## Não faça

- fundo de página branco puro, sombra em cartões, gradientes.
- botão em pílula, etiqueta em caixa alta espaçada, segunda família de display.
- botão laranja e botão carvão na mesma tela; laranja como fundo de seção.
- tela de login, de pagamento ou de credenciais que imite a marca de referência.

## Tom de voz

Tom de publicação de produto: frases claras de 10 a 18 palavras, afirmativas, sem jargão ("Respostas imediatas para os clientes, menos fila para a equipe"). Etiquetas em caixa de frase. Números em algarismos com contexto ("67 % das conversas resolvidas", "R$ 0,99 por resolução"). Sem exclamação.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="intercom" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Rethink+Sans:wght@400;500&family=JetBrains+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=intercom&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=intercom&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/intercom/DESIGN.md (licença MIT). Usado: paleta (creme, carvão, laranja de IA, paleta de relatórios), hierarquia tipográfica, raios, elevação por troca de superfície e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

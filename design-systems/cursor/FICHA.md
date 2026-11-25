# Cursor (`cursor`)

> Creme quente, tinta quase preta e um laranja só na ação. Grotesca em peso 400 com tracking negativo e uma linha do tempo em tons pastel.

**Estilo de marca.** Este sistema recria o visual da marca Cursor como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Cursor) |
| Família | Editorial |
| Tags | claro, creme, laranja, sans, mono, software |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Libre Franklin (display; pesos 400, 500); JetBrains Mono (mono; pesos 400) |

## Caráter

Cursor. Ferramenta de código com calma de revista. Fundo creme, tinta quente, grotesca em peso 400 com tracking negativo e um laranja único guardado para a ação.

- **Palavras-chave:** calmo, editorial, preciso, quente
- **Parece com:** revista de tecnologia impressa, página de produto de editor de código, ensaio técnico
- **Nunca parece com:** painel neon escuro, landing com gradiente roxo, página de varejo

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F7F7F4` | o creme quente da página. Nunca branco puro. |
| surface | `--ds-surface` | `#FFFFFF` | cartões e painéis brancos sobre o creme; o contraste leve do branco no creme é a elevação. |
| surface-2 | `--ds-surface-2` | `#E6E5E0` | selos e etiquetas. |
| text | `--ds-text` | `#26251E` | tinta quente, 14,3:1 no creme. **text-muted `#5A5852`**: texto corrido e descrições, 6,6:1. |
| text-muted | `--ds-text-muted` | `#5A5852` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#D04200` | o laranja da marca no preenchimento. **Valor movido**: o laranja base `#F54E00` com rótulo branco mede 3,5:1; uso o tom pressionado da própria referência, `#D04200`, que leva o rótulo branco a 4,7:1. O `#F54E00` continua na linha do tempo do motivo e pode aparecer em ilustração, sem texto em cima. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#CC4100` | o laranja como texto ou link, um passo abaixo do preenchimento para dar 4,5:1 no creme. |
| focus | `--ds-focus` | `#CC4100` | anel de foco no mesmo laranja de texto. |
| line | `--ds-line` | `#E6E5E0` | fio de 1 px. O fio mais forte da referência (`#CFCDC4`) contorna o botão secundário. |
| line-strong | `--ds-line-strong` | `#918F89` | borda de campo. **Valor movido**: `#CFCDC4` mede 1,5:1 no creme; escureci até o primeiro passo que dá 3:1. |
| success | `--ds-success` | `#1F8A65` | Sucesso. |
| danger | `--ds-danger` | `#CF2D56` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#7B91AE` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#B08571` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#779779` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#9B87B2` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#BD8331` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Libre Franklin | `clamp(2.75rem, 1.5rem + 4.2vw, 4.5rem)` | 400 | 1.1 | -0.03em | none |
| Título de seção (`headline`) | Libre Franklin | `clamp(1.875rem, 1.5rem + 1.3vw, 2.25rem)` | 400 | 1.2 | -0.02em | none |
| Título (`title`) | Libre Franklin | `clamp(1.25rem, 1.15rem + 0.4vw, 1.375rem)` | 400 | 1.3 | -0.005em | none |
| Corpo (`body`) | Libre Franklin | `1rem` | 400 | 1.5 | 0.005em | none |
| Corpo pequeno (`body-sm`) | Libre Franklin | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Libre Franklin | `0.6875rem` | 500 | 1.4 | 0.08em | uppercase |
| Mono (`mono`) | JetBrains Mono | `0.8125rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 0 var(--ds-surface-2), 0 12px 32px -16px rgb(var(--ds-text-rgb) / .18)`; sobreposição `0 24px 64px -24px rgb(var(--ds-text-rgb) / .28)`
- **Seção:** `96px` (no celular `56px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 40px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `11px 18px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 17px` | `1px solid #CFCDC4` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .9)` | `var(--ds-text)` | - | `10px 0` | `1px solid var(--ds-line)` |

## Faça

- mantenha o creme no fundo e o título em peso 400.
- laranja só no botão principal e em um destaque raro.
- todo código em JetBrains Mono, dentro de painel branco com fio.
- os pastéis só na linha do tempo do produto.

## Não faça

- sombra em cartão, segundo laranja de ação, título em negrito, pastel como cor de botão ou de seção.
- fundo escuro de IDE na página inteira.

## Tom de voz

Tom de ensaio técnico, sem exagero. Frases de 10 a 20 palavras, completas, sem exclamação. Títulos curtos em caixa de frase. Números em algarismos e com unidade ("3 × mais rápido", "40 min por dia"). CTAs diretos: "Baixar agora", "Ver os planos", "Ler a documentação".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="cursor" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;500&family=JetBrains+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=cursor&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=cursor&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/cursor/DESIGN.md (licença MIT). Usado: paleta (creme, tintas quentes, laranja, fios, pastéis da linha do tempo, verde e vermelho semânticos), hierarquia tipográfica, raios, espaçamento, componentes e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

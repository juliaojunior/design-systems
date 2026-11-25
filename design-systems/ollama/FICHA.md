# Ollama (`ollama`)

> Branco de papel, preto puro na ação e títulos pequenos numa sans arredondada. Tudo que se clica é pílula, e o comando de instalação em mono é a peça principal.

**Estilo de marca.** Este sistema recria o visual da marca Ollama como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Ollama) |
| Família | Minimalista |
| Tags | claro, monocromático, arredondado, mono, documentação, software |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Parado |
| Destaque nos títulos | Sem destaque |
| Fontes | Nunito (display; pesos 500); Inter (body; pesos 400, 500); JetBrains Mono (mono; pesos 400) |

## Caráter

Ollama. A página como um README bem renderizado. Branco de papel de ponta a ponta, preto puro na ação, títulos pequenos numa sans arredondada, tudo que se clica em pílula e o comando de instalação como peça principal.

- **Palavras-chave:** mínimo, documental, honesto, direto
- **Parece com:** README de projeto aberto, página de ferramenta de linha de comando, documentação de uma coluna
- **Nunca parece com:** landing de marketing com gradiente, página de produto com fotografia, SaaS colorido

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | a folha inteira, sem alternância de seção. **surface `#FFFFFF`**: cartões, só com fio. **surface-2 `#FAFAFA`**: a pílula do comando de instalação, a busca, chips. |
| surface | `--ds-surface` | `#FFFFFF` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#FAFAFA` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#000000` | preto puro em títulos, links da navegação e preços, 21:1. |
| text-muted | `--ds-text-muted` | `#737373` | o cinza de corpo mais usado da página (parágrafos, respostas do FAQ, links do rodapé), 4,7:1. |
| accent | `--ds-accent` | `#000000` | o preto é a marca. Botão em pílula preta com rótulo branco (21:1), faixa final preta. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#000000` | links pretos sublinhados. **focus `#3B82F6`**: o anel azul do navegador, o único azul do sistema, 3,7:1. |
| focus | `--ds-focus` | `#3B82F6` | Anel de foco do teclado. |
| line | `--ds-line` | `#E5E5E5` | fio de 1 px de cartão, FAQ e rodapé. O fio mais forte (`#D4D4D4`) contorna o botão secundário. |
| line-strong | `--ds-line-strong` | `#949494` | borda de campo. **Valor movido**: `#D4D4D4` mede 1,5:1 no branco; escureci até o primeiro passo que dá 3:1. |
| success | `--ds-success` | `#20A734` | a marca quase não tem estados semânticos no marketing; estes ficam para formulários. |
| danger | `--ds-danger` | `#F75C53` | a marca quase não tem estados semânticos no marketing; estes ficam para formulários. |
| warning | `--ds-warning` | `#ce8509` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#737373` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#3B82F6` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#20A734` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F75C53` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#B98921` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Nunito | `clamp(2rem, 1.75rem + 1vw, 2.25rem)` | 500 | 1.11 | 0 | none |
| Título de seção (`headline`) | Nunito | `clamp(1.625rem, 1.45rem + 0.7vw, 1.875rem)` | 500 | 1.2 | 0 | none |
| Título (`title`) | Inter | `1.25rem` | 500 | 1.4 | normal | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.43 | normal | none |
| Rótulo (`label`) | Inter | `0.875rem` | 500 | 1.43 | normal | none |
| Mono (`mono`) | JetBrains Mono | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 0 0 1px var(--ds-line), 0 12px 32px rgb(var(--ds-text-rgb) / .08)`
- **Seção:** `88px` (no celular `56px`); largura máxima `960px`; margem lateral `clamp(16px, 4vw, 24px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `150ms`, toque `100ms`, revelação `400ms`, entrada `600ms`, escalonamento `30ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `10px 20px` | - |
| Botão secundário | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `10px 20px` | `1px solid #D4D4D4` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `10px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | `1px solid var(--ds-line)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `6px 0` | `none` |

## Faça

- uma coluna de leitura, muito branco entre seções, nenhum divisor decorativo.
- pílula preta em toda ação; pílula em tudo que se clica.
- comandos e exemplos de linha de comando em mono, dentro da pílula de instalação ou da janela de terminal.
- a inversão preta uma vez só.

## Não faça

- gradiente, sombra, fundo atmosférico, cor de marca, títulos grandes demais, cartão em pílula, botão de 8 px.

## Tom de voz

Seca e útil, como documentação: frases de 6 a 14 palavras, sem adjetivo de marketing, sem exclamação. Títulos que dizem o que a coisa faz. Números em algarismos ("R$ 0", "R$ 100 por mês", "8 GB de memória"). Comandos escritos exatamente como se digitam. CTAs de uma palavra ou duas: "Baixar", "Entrar", "Ver modelos".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="ollama" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Nunito:wght@500&family=Inter:wght@400;500&family=JetBrains+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=ollama&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=ollama&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/ollama/DESIGN.md (licença MIT). Usado: paleta (preto, branco, cinzas, fios, cores das bolinhas de terminal e o foco), hierarquia tipográfica e as substitutas indicadas, raios, espaçamento, componentes e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

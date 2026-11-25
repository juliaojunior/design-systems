# Warp (`warp`)

> Carvão amarronzado de ponta a ponta, off-white no texto e no botão, sans leve. Um itálico serifado na palavra em destaque e o cursor de terminal no fim do título.

**Estilo de marca.** Este sistema recria o visual da marca Warp como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Warp) |
| Família | Produto escuro |
| Tags | escuro, quente, terminal, sans, serifa, mono, software |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Cor de destaque |
| Fontes | Inter Tight (display; pesos 400, 500); DM Mono (mono; pesos 400); Instrument Serif (accent; pesos 400; itálico) |

## Caráter

Warp. Terminal com calor. Carvão amarronzado de ponta a ponta, off-white como texto e como botão, sans em peso 400, um itálico serifado nos momentos editoriais e botões de cantos quase retos.

- **Palavras-chave:** quente, contido, técnico, legível
- **Parece com:** modo de leitura de um editor, página de terminal moderno, documentação com bom gosto
- **Nunca parece com:** painel neon, landing com gradiente, preto puro de vitrine

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#2B2622` | o carvão quente da referência (`oklch(22 % 0.004 84.6)`). Nunca preto puro, nunca cinza neutro. |
| surface | `--ds-surface` | `#383330` | cartões, molduras de terminal, blocos de logo e de download. |
| surface-2 | `--ds-surface-2` | `#423C38` | um degrau acima, para selos e o plano em destaque. **Valor derivado**: a referência tem só dois tons de superfície; este é o passo seguinte no mesmo matiz. |
| text | `--ds-text` | `#F7F5F0` | off-white quente, 13,7:1. **text-muted `#C9C0AD`**: texto de apoio e linhas da imprensa, 8,3:1 no fundo e 6,9:1 em surface. A referência ainda tem `#DAD2C1` (ênfase média) e `#AEA69C` (data e rodapé). |
| text-muted | `--ds-text-muted` | `#C9C0AD` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#F7F5F0` | o mesmo off-white do texto é o preenchimento do botão, com rótulo em carvão a 13,7:1. **accent-text** e **focus** também ficam no off-white: a marca não tem acento cromático. |
| on-accent | `--ds-on-accent` | `#2B2622` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#F7F5F0` | Links e destaque em texto. |
| focus | `--ds-focus` | `#F7F5F0` | Anel de foco do teclado. |
| line | `--ds-line` | `#3F3A36` | fio de 1 px. |
| line-strong | `--ds-line-strong` | `#736F6C` | borda de campo. **Valor movido**: o fio da referência mede 1,2:1 no fundo; clareei no mesmo matiz até 3:1. |
| success | `--ds-success` | `#8FBF8F` | Sucesso. |
| danger | `--ds-danger` | `#E07B6E` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#AEA69C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E0A458` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#8FBF8F` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8DB0D6` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#D9918A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Inter Tight | `clamp(2.75rem, 1.5rem + 4.2vw, 4rem)` | 400 | 1.1 | -0.012em | none |
| Título de seção (`headline`) | Inter Tight | `clamp(2rem, 1.4rem + 2vw, 3rem)` | 400 | 1.1 | -0.01em | none |
| Título (`title`) | Inter Tight | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 500 | 1.33 | -0.005em | none |
| Corpo (`body`) | Inter Tight | `1rem` | 400 | 1.5 | 0.012em | none |
| Corpo pequeno (`body-sm`) | Inter Tight | `0.875rem` | 400 | 1.43 | 0.012em | none |
| Rótulo (`label`) | Inter Tight | `0.8125rem` | 500 | 1.4 | 0.012em | none |
| Mono (`mono`) | DM Mono | `0.8125rem` | 400 | 1.45 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `3px`, md `4px`, lg `6px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px rgb(var(--ds-text-rgb) / .06), 0 14px 32px -14px rgb(18 15 13 / .7)`; sobreposição `0 0 0 1px rgb(var(--ds-text-rgb) / .08), 0 30px 80px -20px rgb(18 15 13 / .8)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 24px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `10px 16px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 16px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text-muted)` | `var(--ds-radius-pill)` | `3px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `6px 0` | `1px solid var(--ds-line)` |

## Faça

- mantenha o carvão quente em toda a página.
- off-white no texto e no botão, sem acento cromático.
- título em peso 400 com a palavra em destaque em serifa itálica.
- DM Mono em todo terminal e comando.

## Não faça

- preto puro, cinza neutro, botão em pílula, título em 700, sombra suave em cartão, gradiente.

## Tom de voz

Tom contido e confiante, frases de 8 a 16 palavras, sem exclamação. Títulos descritivos em caixa de frase. Números em algarismos e comandos em mono, escritos como se digitam. CTAs diretos: "Baixar para Mac", "Ver a documentação", "Começar agora".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="warp" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500&family=DM+Mono:wght@400&family=Instrument+Serif:ital,wght@0,400;1,400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=warp&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=warp&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/warp/DESIGN.md (licença MIT). Usado: paleta (carvão quente, superfície, fio, off-white e as três tintas de texto), hierarquia tipográfica com Inter, DM Mono e Instrument Serif, raios, espaçamento, componentes e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

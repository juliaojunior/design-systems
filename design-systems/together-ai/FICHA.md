# Together AI (`together-ai`)

> Azul-marinho quase preto com uma fita de gradiente laranja, magenta e lavanda no hero. Sans geométrica apertada nos títulos e botões de 4 px em mono caixa alta.

**Estilo de marca.** Este sistema recria o visual da marca Together AI como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Together AI) |
| Família | Tecnologia |
| Tags | escuro, sans, mono, gradiente, infraestrutura |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Jost (display; pesos 400, 500); DM Mono (mono; pesos 400, 500) |

## Caráter

Together AI. Hero em azul-marinho quase preto com uma fita de gradiente laranja, magenta e lavanda, títulos numa sans geométrica apertada e todo rótulo e botão em mono caixa alta; o miolo técnico alterna para branco.

- **Palavras-chave:** técnico, noturno, preciso
- **Parece com:** página de nuvem para desenvolvedores, tabela de preços de infraestrutura, laboratório de modelos abertos
- **Nunca parece com:** landing pastel de app de consumo, site com botões em pílula, página de agência com fotografia de banco

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#010120` | o azul-marinho quase preto do hero e das faixas de pesquisa, modo nativo deste sistema. |
| surface | `--ds-surface` | `#0c0c2b` | o cartão de pesquisa da referência é o próprio marinho com fio translúcido; a superfície sobe 4 % em direção ao branco para o cartão se separar sem perder o tom. **surface-2 `#313641`**: o cinza-azulado dos botões fantasmas e selos sobre o escuro. |
| surface-2 | `--ds-surface-2` | `#313641` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#ffffff` | branco e o cinza de corpo da referência (6,8:1 no marinho). |
| text-muted | `--ds-text-muted` | `#959494` | branco e o cinza de corpo da referência (6,8:1 no marinho). |
| accent | `--ds-accent` | `#c8f6f9` | no hero escuro a ação é a pílula menta da referência, com rótulo preto (18:1). O link fica branco (**accent-text `#ffffff`**). |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#ffffff` | Links e destaque em texto. |
| focus | `--ds-focus` | `#bdbbff` | a lavanda do gradiente, 11,4:1 no marinho. |
| line | `--ds-line` | `#26263a` | o fio branco a 12 % já misturado no marinho. **line-strong `#595970`**: o mesmo fio subiu o menor passo (ΔE 16,9) até 3:1, para bordas de campo. |
| line-strong | `--ds-line-strong` | `#595970` | Bordas de campos e controles. |
| success | `--ds-success` | `#22c55e` | a referência não tem paleta semântica e manda usar o padrão do framework; estes são os do Tailwind. |
| danger | `--ds-danger` | `#ef4444` | a referência não tem paleta semântica e manda usar o padrão do framework; estes são os do Tailwind. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#bdbbff` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#fc4c02` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#ef2cc1` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#c8f6f9` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#959494` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#ffffff` | Fundo da página. |
| surface | `--ds-surface` | `#ffffff` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#ebebeb` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#000000` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#777676` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#000000` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#ffffff` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#000000` | Links e destaque em texto. |
| focus | `--ds-focus` | `#000000` | Anel de foco do teclado. |
| line | `--ds-line` | `#ebebeb` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#959494` | Bordas de campos e controles. |
| success | `--ds-success` | `#16a34a` | Sucesso. |
| danger | `--ds-danger` | `#dc2626` | Erro. |
| warning | `--ds-warning` | `#ce8509` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#918ecf` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#fc4c02` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#ef2cc1` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#719c9f` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#777676` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Jost | `clamp(2.75rem, 1.6rem + 3.6vw, 4rem)` | 500 | 1.1 | -0.03em | none |
| Título de seção (`headline`) | Jost | `clamp(2rem, 1.6rem + 1.4vw, 2.5rem)` | 500 | 1.2 | -0.02em | none |
| Título (`title`) | Jost | `clamp(1.25rem, 1.1rem + 0.5vw, 1.375rem)` | 500 | 1.15 | -0.01em | none |
| Corpo (`body`) | Jost | `1.0625rem` | 400 | 1.35 | -0.01em | none |
| Corpo pequeno (`body-sm`) | Jost | `0.9375rem` | 400 | 1.4 | normal | none |
| Rótulo (`label`) | DM Mono | `0.75rem` | 500 | 1.3 | 0.05em | uppercase |
| Mono (`mono`) | DM Mono | `0.8125rem` | 400 | 1.4 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `4px`, lg `8px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 4px 10px rgb(var(--ds-background-rgb) / .1)`; sobreposição `0 24px 64px rgb(var(--ds-background-rgb) / .35)`
- **Seção:** `80px` (no celular `56px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `12px 22px` | - |
| Botão secundário | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 22px` | `none` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `3px 8px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `14px 0` | `none` |

## Faça

- um botão preto (ou menta, no escuro) por tela; essa constância é a história de conversão da marca.
- todo rótulo e botão em mono caixa alta, todo título em sans de caixa normal.
- a fita em escala de hero, com as três cores na ordem fixa; nada de um quarto tom.
- alterne faixas marinho e branco; 4 px em todo raio.

## Não faça

- pílula no botão, sombra em cartão claro, parágrafo em mono, gradiente reduzido a ícone ou a uma cor só.
- centralizar texto corrido sob título alinhado à esquerda.

## Tom de voz

Frases curtas, técnicas e afirmativas, sem exclamação; o título promete, o lead explica em uma frase. Termos de produto em caixa alta mono nos rótulos ("INFERÊNCIA", "GPU", "SOB DEMANDA"). Números em algarismos com unidade e precisão ("R$ 0,20 por milhão de tokens", "99,9%"). Chamadas em duas ou três palavras: "Começar agora", "Falar com vendas", "Ver preços".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="together-ai" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Jost:wght@400;500&family=DM+Mono:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=together-ai&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=together-ai&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/together.ai/DESIGN.md (licença MIT). Usado: papéis de cor (marinho quase preto, branco, cinzas, preto de ação, menta e as três cores do gradiente), hierarquia tipográfica (sans geométrica 500 e mono caixa alta), raios, espaçamento e anatomia dos componentes; a fita de gradiente do motivo

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

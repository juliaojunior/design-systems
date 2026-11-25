# Papel & Tinta (`papel-e-tinta`)

> Editorial quente, tinta sobre papel. Autoridade calma para quem vende pelo argumento.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Editorial |
| Tags | serifa, quente, leitura, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Itálico |
| Fontes | Fraunces (display; pesos 600; itálico); Hanken Grotesk (body; pesos 400, 600); JetBrains Mono (mono; pesos 500) |

## Caráter

Papel & Tinta. Editorial quente, tinta sobre papel. Autoridade calma para conteúdo longo, cursos, consultorias e marcas que vendem pelo argumento.

- **Palavras-chave:** editorial, quente, deliberado
- **Parece com:** ensaio de revista cultural, catálogo de editora, relatório anual bem diagramado
- **Nunca parece com:** painel de SaaS, landing de cassino, template com gradiente roxo

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFCF0` | papel. Nunca branco puro; o creme é o que tira a frieza. |
| surface | `--ds-surface` | `#F2F0E5` | cartões, citações e tabelas, sempre com fio de 1 px em `line`, sem sombra. |
| surface-2 | `--ds-surface-2` | `#E6E4D9` | cartões, citações e tabelas, sempre com fio de 1 px em `line`, sem sombra. |
| text | `--ds-text` | `#100F0F` | tinta. 19:1 no papel. |
| text-muted | `--ds-text-muted` | `#575653` | legendas, metadados, notas. Nunca abaixo disso. |
| accent | `--ds-accent` | `#AF3029` | vermelho de carimbo. Um elemento preenchido por seção, no máximo: o botão principal ou um marcador. Como texto (links, palavra em destaque) usa `accent-text`, a mesma cor. |
| on-accent | `--ds-on-accent` | `#FFFCF0` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#AF3029` | Links e destaque em texto. |
| focus | `--ds-focus` | `#205EA6` | Anel de foco do teclado. |
| line | `--ds-line` | `#DAD8CE` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#878580` | Bordas de campos e controles. |
| success | `--ds-success` | `#66800B` | Sucesso. |
| danger | `--ds-danger` | `#AF3029` | Erro. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#205EA6` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#AF3029` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#24837B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#AD8301` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#5E409D` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#100F0F` | Fundo da página. |
| surface | `--ds-surface` | `#1C1B1A` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#282726` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#E6E4D9` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#9F9D96` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#AF3029` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFCF0` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#E8705F` | Links e destaque em texto. |
| focus | `--ds-focus` | `#4385BE` | Anel de foco do teclado. |
| line | `--ds-line` | `#343331` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6F6E69` | Bordas de campos e controles. |
| success | `--ds-success` | `#879A39` | Sucesso. |
| danger | `--ds-danger` | `#E8705F` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#4385BE` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E8705F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#3AA99F` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#D0A215` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#8B7EC8` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Fraunces | `clamp(2.75rem, 1.4rem + 5vw, 5.75rem)` | 600 | 0.98 | -0.035em | none |
| Título de seção (`headline`) | Fraunces | `clamp(2rem, 1.3rem + 2.6vw, 3.5rem)` | 600 | 1.04 | -0.025em | none |
| Título (`title`) | Fraunces | `clamp(1.25rem, 1.1rem + 0.6vw, 1.625rem)` | 600 | 1.2 | -0.01em | none |
| Corpo (`body`) | Hanken Grotesk | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.65 | normal | none |
| Corpo pequeno (`body-sm`) | Hanken Grotesk | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Hanken Grotesk | `0.75rem` | 600 | 1.3 | 0.16em | uppercase |
| Mono (`mono`) | JetBrains Mono | `0.8125rem` | 500 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `3px`, md `6px`, lg `14px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 0 var(--ds-line), 0 18px 40px -18px rgb(var(--ds-text-rgb) / .18)`; sobreposição `0 30px 80px -20px rgb(var(--ds-text-rgb) / .28)`
- **Seção:** `136px` (no celular `76px`); largura máxima `1180px`; margem lateral `clamp(18px, 5vw, 56px)`; vão entre cartões `28px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `220ms`, toque `100ms`, revelação `900ms`, entrada `1150ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 26px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `18px 0` | `1px solid var(--ds-line)` |

## Faça

- deixe o texto respirar; use fios em vez de caixas; mantenha o vermelho raro.
- use fotografia natural, de luz quente, ou ilustração a traço.

## Não faça

- gradientes, brilho, vidro, neon, sombras grandes em cartões.
- dois elementos vermelhos preenchidos na mesma seção.
- títulos em caixa alta inteira; a serifa perde a voz.

## Tom de voz

Frases completas, tom de ensaio, sem exclamação. Exemplos de CTA: "Quero começar a leitura", "Ver o programa completo", "Falar com a equipe".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="papel-e-tinta" data-mw-mode="light" data-mw-material="paper" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,600;1,600&family=Hanken+Grotesk:wght@400;600&family=JetBrains+Mono:wght@500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=papel-e-tinta&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=papel-e-tinta&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- Flexoki, de Steph Ango (github.com/kepano/flexoki) (licença MIT). Usado: matizes da paleta

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.

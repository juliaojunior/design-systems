# Eclipse (`eclipse`)

> O instante da totalidade, um disco negro com coroa champanhe sobre céu violeta. Festival com data marcada.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Neon |
| Tags | festival, evento, cósmico, escuro, vidro |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Vidro fosco: desfoque do que está atrás; vira sólido com transparência reduzida |
| Movimento | Cinematográfico |
| Destaque nos títulos | Brilho |
| Fontes | Syne (display; pesos 700, 800); Albert Sans (body; pesos 400, 500) |

## Caráter

Eclipse. Festival cósmico no instante da totalidade, céu violeta-escuro, um disco negro com coroa de luz champanhe e painéis de vidro fosco. Para festivais, shows, eventos, lançamentos com data marcada e experiências imersivas.

- **Palavras-chave:** cerimonial, cósmico, festivo
- **Parece com:** pôster de festival de música eletrônica, planetário à noite, convite de lançamento com contagem regressiva
- **Nunca parece com:** synthwave com sol listrado, aurora colorida atrás de vidro, painel corporativo

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0A0A12` | céu da totalidade, preto com violeta. O disco é pintado nesta mesma cor, por isso ele "some" no céu e só a coroa aparece. |
| surface | `--ds-surface` | `rgb(26 26 40 / .74)` | o vidro fosco; sobre o fundo liso compõem `#161622` e `#212031`. |
| surface-2 | `--ds-surface-2` | `rgb(38 37 56 / .82)` | o vidro fosco; sobre o fundo liso compõem `#161622` e `#212031`. |
| text | `--ds-text` | `#ECEAF2` | branco de luar, 16,5:1 no fundo e, no pior caso (vidro sobre o pico da coroa), 10,6:1. |
| text-muted | `--ds-text-muted` | `#A9A6BC` | 8,3:1 no fundo e 5,3:1 no pior caso sobre vidro; nunca sobre a coroa sem vidro. |
| accent | `--ds-accent` | `#F7E3B5` | champanhe da coroa. Botão com rótulo `#0A0A12` (15,6:1); como texto, a mesma cor (15,6:1), em palavras curtas. |
| on-accent | `--ds-on-accent` | `#0A0A12` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#F7E3B5` | Links e destaque em texto. |
| focus | `--ds-focus` | `#5EE6FF` | ciano do céu na borda da sombra, 13,4:1. |
| line | `--ds-line` | `rgb(236 234 242 / .12)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6F6C86` | Bordas de campos e controles. |
| success | `--ds-success` | `#6EE7A8` | Sucesso. |
| danger | `--ds-danger` | `#FF6F7D` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FFC44D` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#5EE6FF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#CDB4FF` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#FF8F70` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#E4E6F0` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Syne | `clamp(2.75rem, 1.3rem + 5.6vw, 6.25rem)` | 800 | 0.95 | -0.02em | none |
| Título de seção (`headline`) | Syne | `clamp(2rem, 1.3rem + 2.7vw, 3.5rem)` | 700 | 1.02 | -0.01em | none |
| Título (`title`) | Syne | `clamp(1.25rem, 1.1rem + 0.6vw, 1.625rem)` | 700 | 1.15 | 0em | none |
| Corpo (`body`) | Albert Sans | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.65 | normal | none |
| Corpo pequeno (`body-sm`) | Albert Sans | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Albert Sans | `0.75rem` | 500 | 1.3 | 0.22em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `10px`, md `18px`, lg `28px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `inset 0 1px 0 rgb(255 255 255 / .1), 0 30px 80px -24px rgb(0 0 0 / .7), 0 0 48px -12px rgb(var(--ds-data-1-rgb) / .3)`; sobreposição `inset 0 1px 0 rgb(255 255 255 / .1), 0 40px 120px -20px rgb(0 0 0 / .8)`
- **Seção:** `136px` (no celular `76px`); largura máxima `1240px`; margem lateral `clamp(16px, 4vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `240ms`, toque `100ms`, revelação `950ms`, entrada `1250ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 30px` | `0 0 0 1px rgb(var(--ds-accent-rgb) / .4), 0 0 32px -4px rgb(var(--ds-data-1-rgb) / .55)` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 28px` | `1px solid rgb(var(--ds-text-rgb) / .28)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `28px` | `1px solid rgb(var(--ds-text-rgb) / .12)` |
| Campo | `rgb(var(--ds-background-rgb) / .6)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 18px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `5px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .7)` | `var(--ds-text)` | - | `16px 0` | `1px solid rgb(var(--ds-text-rgb) / .10)` |

## Faça

- um disco com coroa por tela, sempre como ponto focal.
- escreva datas e horários com precisão; o sistema vende um momento.
- mantenha o vidro sobre o céu, nunca sobre o centro da coroa.

## Não faça

- sol listrado, grade em perspectiva, néon rosa.
- texto secundário sobre a coroa sem vidro.
- champanhe em parágrafo; ele é para o botão, a palavra em destaque e os detalhes.

## Tom de voz

Cerimonial e convidativa, com senso de ocasião. Frases curtas que falam do momento e da data. Exemplos de CTA: "Garantir meu ingresso", "Ver a programação", "Entrar na lista do próximo lote".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="eclipse" data-mw-mode="dark" data-mw-material="glass" data-mw-em="glow">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Albert+Sans:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=eclipse&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=eclipse&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
